"""
山西文旅智能助手 - 在线版（简化版）
使用DeepSeek API的智能问答系统
"""

import streamlit as st
import sys
import time
from pathlib import Path
from datetime import datetime
import json
import os

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

try:
    from utils.data_loader import load_qa_data
    from agents.v2_agent import ShanxiTravelAgentV2
except ImportError as e:
    st.error(f"导入模块失败: {e}")
    st.stop()


def init_session_state():
    """初始化会话状态"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'qa_data' not in st.session_state:
        try:
            st.session_state.qa_data = load_qa_data("data/shanxi_qa.json")
        except Exception as e:
            st.error(f"加载知识库失败: {e}")
            st.session_state.qa_data = []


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
        <p style='margin: 0.5rem 0 0 0; opacity: 0.9;'>在线版 - 基于DeepSeek API的智能问答</p>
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

            # 显示"正在思考"的提示
            with st.spinner("正在思考中..."):
                try:
                    # 如果还没有初始化agent，先初始化
                    if st.session_state.agent is None:
                        st.session_state.agent = ShanxiTravelAgentV2(st.session_state.qa_data)

                    # 获取回答
                    response = st.session_state.agent.answer_question_with_network(prompt)

                    # 显示回答
                    message_placeholder.markdown(response)

                    # 添加到历史记录
                    st.session_state.messages.append({"role": "assistant", "content": response})

                except Exception as e:
                    error_msg = f"处理问题时出错：{str(e)}"
                    message_placeholder.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})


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
            <p>山西文旅智能助手 v2.0 | RAG架构智能问答系统</p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()