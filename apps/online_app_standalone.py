"""
山西文旅智能助手 - 在线版（独立版）
完全独立的在线应用，不依赖外部配置文件
"""

import streamlit as st
import sys
import time
import json
import os
from pathlib import Path
from datetime import datetime

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 加载环境变量
from dotenv import load_dotenv
env_file = project_root / '.env'
load_dotenv(env_file)

# 尝试导入基本模块
try:
    from utils.data_loader import load_qa_data
except ImportError:
    # 如果导入失败，提供一个简单的加载函数
    def load_qa_data(file_path):
        """加载问答数据"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []


def init_session_state():
    """初始化会话状态"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'qa_data' not in st.session_state:
        st.session_state.qa_data = load_qa_data("data/shanxi_qa.json")


def render_header():
    """渲染页面头部"""
    st.set_page_config(
        page_title="山西文旅智能助手 - 在线版",
        page_icon="🌐",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 页面标题
    st.markdown("""
    <div style='padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white; border-radius: 10px; margin-bottom: 2rem; text-align: center;'>
        <h1 style='margin: 0; font-size: 2.5rem;'>🌐 山西文旅智能助手</h1>
        <p style='margin: 0.5rem 0 0 0; opacity: 0.9;'>在线版 - 智能问答系统</p>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        st.markdown("### 📊 应用状态")

        # 显示API配置状态
        api_key = os.getenv("DEEPSEEK_API_KEY")
        if api_key:
            st.success("✅ API密钥已配置")
        else:
            st.warning("⚠️ 未配置API密钥")
            st.info("请设置环境变量 DEEPSEEK_API_KEY")

        st.markdown("---")

        # 知识库状态
        if st.session_state.qa_data:
            st.success(f"✅ 知识库已加载 ({len(st.session_state.qa_data)} 条)")
        else:
            st.error("❌ 知识库未加载")

        st.markdown("---")

        # 清除对话按钮
        if st.button("🗑️ 清除对话历史", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.markdown("---")

        # 使用说明
        st.markdown("### 📖 使用说明")
        st.markdown("""
        1. 输入关于山西旅游的问题
        2. 系统会先查询本地知识库
        3. 如需更多信息，调用AI生成回答
        4. 支持复杂问题的智能推理

        **示例问题：**
        - 平遥古城有什么特色？
        - 山西有什么特色美食？
        - 推荐一条山西旅游路线
        """)


def search_local_knowledge(question, qa_data):
    """在本地知识库中搜索相关答案"""
    if not qa_data:
        return None

    # 简单的关键词匹配
    question_lower = question.lower()
    best_match = None
    best_score = 0

    for item in qa_data:
        # 检查问题中的关键词
        q_lower = item.get('question', '').lower()
        # 简单的匹配分数
        score = sum(1 for word in question_lower.split() if word in q_lower)

        if score > best_score:
            best_score = score
            best_match = item

    # 如果有较好的匹配，返回答案
    if best_score >= 1 and best_match:
        return best_match.get('answer', '未找到相关信息')

    return None


def generate_ai_response(question, api_key):
    """调用DeepSeek API生成回答"""
    if not api_key:
        return "请先配置DeepSeek API密钥才能使用AI功能。请在.env文件中设置DEEPSEEK_API_KEY。"

    try:
        # 导入DeepSeek API
        sys.path.insert(0, str(Path(__file__).parent.parent))
        from api.deepseek_api import create_deepseek_client

        # 创建API客户端
        client = create_deepseek_client()

        # 构建系统提示词
        system_message = """你是一个专业的山西旅游向导，具备丰富的山西文化、历史和旅游知识。
请用友好、专业的语调回答用户关于山西旅游的问题。
回答要准确、详细，并包含实用的建议。
如果问题超出山西旅游范围，请礼貌地说明你的专长领域。"""

        # 调用API
        response = client.simple_chat(question, system_message)
        return response

    except Exception as e:
        # 如果API调用失败，返回友好的错误信息
        error_msg = str(e)
        if "API" in error_msg or "网络" in error_msg:
            return "抱歉，网络连接出现问题，暂时无法使用AI功能。请稍后再试，或使用离线知识库查询。"
        else:
            return f"AI服务暂时不可用：{error_msg}"


def render_chat_interface():
    """渲染聊天界面"""
    # 显示聊天历史
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 聊天输入
    if prompt := st.chat_input("请输入您的问题..."):
        # 添加用户消息
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 生成助手回复
        with st.chat_message("assistant"):
            message_placeholder = st.empty()

            # 首先尝试从本地知识库查找
            local_answer = search_local_knowledge(prompt, st.session_state.qa_data)

            if local_answer:
                response = f"（本地知识库）{local_answer}"
            else:
                # 使用预设的AI回答
                api_key = os.getenv("DEEPSEEK_API_KEY")
                response = generate_ai_response(prompt, api_key)

            message_placeholder.markdown(response)

            # 添加到历史记录
            st.session_state.messages.append({"role": "assistant", "content": response})


def main():
    """主函数"""
    # 初始化会话状态
    init_session_state()

    # 渲染页面
    render_header()
    render_sidebar()
    render_chat_interface()

    # 页脚
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; padding: 1rem;'>
            <p>山西文旅智能助手 v2.0 | 独立版</p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()