"""
山西文旅智能助手 - 离线版
基于本地知识库的智能问答系统
"""

import streamlit as st
import sys
import time
from pathlib import Path
from datetime import datetime

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from agents.offline_agent import OfflineShanxiTravelAgent
from utils.data_loader import load_qa_data, get_categories
from utils.modern_ui import ModernStyles


def init_session_state():
    """初始化会话状态"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'qa_data' not in st.session_state:
        st.session_state.qa_data = load_qa_data("data/shanxi_qa.json")
    if 'search_stats' not in st.session_state:
        st.session_state.search_stats = {
            'total_searches': 0,
            'successful_matches': 0,
            'no_matches': 0,
            'avg_similarity': 0.0
        }
    if 'theme' not in st.session_state:
        st.session_state.theme = 'light'


def render_modern_header():
    """渲染现代化页面头部"""
    st.set_page_config(
        page_title="山西文旅智能助手 - 离线版",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 应用自定义样式
    styles = ModernStyles()
    styles.render_custom_css()

    # 应用主题
    if st.session_state.theme == 'dark':
        styles.apply_theme('dark')

    # 现代化头部设计 - 使用紫色渐变
    st.markdown("""
    <div class="animate-fade-in">
        <div class="card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; padding: 2rem;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h1 style="margin: 0; font-size: 2.5rem; font-weight: 700;">📚 山西文旅智能助手</h1>
                    <p style="margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9;">基于本地知识库的智能问答系统</p>
                </div>
                <div style="text-align: right;">
                    <div class="glass" style="padding: 0.5rem 1rem; border-radius: 20px; background: rgba(255,255,255,0.2);">
                        <span style="font-size: 1rem; font-weight: 600;">🔵 离线模式</span>
                    </div>
                    <div style="margin-top: 0.5rem;">
                        <span id="current-time" style="font-size: 0.9rem; opacity: 0.8;"></span>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // 更新当前时间
        function updateTime() {
            const now = new Date();
            const timeString = now.toLocaleString('zh-CN', {
                year: 'numeric',
                month: '2-digit',
                day: '2-digit',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
            const timeElement = document.getElementById('current-time');
            if (timeElement) {
                timeElement.textContent = timeString;
            }
        }
        updateTime();
        setInterval(updateTime, 1000);
    </script>
    """, unsafe_allow_html=True)


def render_modern_sidebar():
    """渲染现代化侧边栏"""
    with st.sidebar:
        styles = ModernStyles()

        # 用户信息卡片
        st.markdown("""
        <div class="user-card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
            <div class="user-avatar">
                📚
            </div>
            <h3 style="margin: 0;">离线助手</h3>
            <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">本地知识库专家</p>
        </div>
        """, unsafe_allow_html=True)

        # 系统状态
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">🔌 系统状态</h3>', unsafe_allow_html=True)

        st.markdown("""
        <div class="stat-card" style="border-left: 4px solid #10b981;">
            <div style="color: #10b981; font-weight: 600;">✅ 完全离线</div>
            <div style="font-size: 0.875rem; color: #6b7280; margin-top: 0.25rem;">无需网络连接</div>
        </div>
        """, unsafe_allow_html=True)

        # 知识库状态
        if st.session_state.qa_data:
            st.markdown(f"""
            <div class="card" style="margin-top: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                <div style="display: flex; align-items: center; gap: 0.5rem;">
                    <span style="font-size: 1.5rem;">📚</span>
                    <div>
                        <div style="font-weight: 600;">本地知识库</div>
                        <div style="font-size: 0.875rem; opacity: 0.9;">{len(st.session_state.qa_data)} 条问答对</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # 知识库分类统计
            categories = get_categories("data/shanxi_qa.json")
            if categories:
                st.markdown('<h4 style="margin: 1rem 0 0.5rem 0; font-size: 0.875rem; color: #6b7280;">知识库分类</h4>', unsafe_allow_html=True)
                for category in categories[:5]:  # 显示前5个分类
                    count = sum(1 for item in st.session_state.qa_data if item.get('category') == category)
                    st.markdown(f"""
                    <div style="display: flex; justify-content: space-between; padding: 0.25rem 0; font-size: 0.875rem;">
                        <span>{category}</span>
                        <span style="color: #667eea; font-weight: 600;">{count}</span>
                    </div>
                    """, unsafe_allow_html=True)

        # 搜索统计
        stats = st.session_state.search_stats
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">📊 搜索统计</h3>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{stats['total_searches']}</div>
                <div class="stat-label">总搜索次数</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            match_rate = (stats['successful_matches'] / max(stats['total_searches'], 1)) * 100
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{match_rate:.1f}%</div>
                <div class="stat-label">匹配成功率</div>
            </div>
            """, unsafe_allow_html=True)

        # 主题切换
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">🎨 主题设置</h3>', unsafe_allow_html=True)

        theme_col1, theme_col2 = st.columns(2)
        with theme_col1:
            if st.button("☀️ 浅色", key="light_theme_offline", use_container_width=True,
                        type="secondary" if st.session_state.theme == 'light' else "primary"):
                st.session_state.theme = 'light'
                st.rerun()
        with theme_col2:
            if st.button("🌙 深色", key="dark_theme_offline", use_container_width=True,
                        type="secondary" if st.session_state.theme == 'dark' else "primary"):
                st.session_state.theme = 'dark'
                st.rerun()

        # 快捷操作
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">⚡ 快捷操作</h3>', unsafe_allow_html=True)

        if st.button("🔄 清空对话", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        if st.button("📊 查看统计详情", use_container_width=True):
            with st.expander("详细统计", expanded=True):
                st.write(f"总搜索: {stats['total_searches']}")
                st.write(f"成功匹配: {stats['successful_matches']}")
                st.write(f"无匹配: {stats['no_matches']}")
                st.write(f"平均相似度: {stats['avg_similarity']:.3f}")

        # 搜索设置
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">⚙️ 搜索设置</h3>', unsafe_allow_html=True)

        similarity_threshold = st.slider(
            "相似度阈值",
            min_value=0.0,
            max_value=1.0,
            value=0.3,
            step=0.05,
            help="调整匹配的严格程度，值越高要求越严格"
        )

        st.session_state.similarity_threshold = similarity_threshold


def render_modern_chat():
    """渲染现代化聊天界面"""
    # 主聊天区域
    chat_container = st.container()

    with chat_container:
        # 聊天标题栏
        st.markdown("""
        <div class="card" style="margin-bottom: 1rem; padding: 1rem 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <h2 style="margin: 0; color: #1f2937;">💬 智能对话</h2>
                <div style="display: flex; gap: 0.5rem; align-items: center;">
                    <span style="color: #10b981;">●</span>
                    <span style="font-size: 0.875rem; color: #6b7280;">本地搜索</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # 消息列表容器
        message_container = st.container()

        with message_container:
            # 显示消息历史
            for i, message in enumerate(st.session_state.messages):
                if message["role"] == "user":
                    st.markdown(f"""
                    <div class="animate-fade-in" style="display: flex; justify-content: flex-end; margin: 1rem 0;">
                        <div class="message user">
                            <div>{message["content"]}</div>
                            <div class="message-meta">用户 • {get_message_time(message)}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    similarity = message.get("similarity", 0)
                    similarity_text = f"• 相似度: {similarity:.2%}" if similarity > 0 else ""

                    st.markdown(f"""
                    <div class="animate-fade-in" style="display: flex; justify-content: flex-start; margin: 1rem 0;">
                        <div class="message assistant">
                            <div>{message["content"]}</div>
                            <div class="message-meta">
                                离线助手 • {get_message_time(message)} {similarity_text}
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            # 如果没有消息，显示欢迎界面
            if not st.session_state.messages:
                st.markdown("""
                <div style="text-align: center; padding: 4rem 2rem;">
                    <div style="font-size: 4rem; margin-bottom: 1rem;">📚</div>
                    <h2 style="color: #1f2937; margin-bottom: 1rem;">欢迎使用山西文旅智能助手（离线版）</h2>
                    <p style="color: #6b7280; font-size: 1.1rem; margin-bottom: 2rem;">
                        我是基于本地知识库的智能问答系统，无需网络连接，为您提供快速的山西旅游信息查询
                    </p>
                    <div class="quick-actions" style="justify-content: center;">
                        <button class="quick-action-btn" onclick="setInput('平遥古城有什么特色？')">
                            🏛️ 平遥古城
                        </button>
                        <button class="quick-action-btn" onclick="setInput('山西有什么特色美食？')">
                            🍜 特色美食
                        </button>
                        <button class="quick-action-btn" onclick="setInput('五台山怎么去？')">
                            🏔️ 五台山
                        </button>
                    </div>
                </div>

                <script>
                    function setInput(value) {
                        const input = window.parent.document.querySelector('textarea[data-testid="stChatInput"]');
                        if (input) {
                            input.value = value;
                            input.dispatchEvent(new Event('input', { bubbles: true }));
                        }
                    }
                </script>
                """, unsafe_allow_html=True)


def get_message_time(message):
    """获取消息时间"""
    if 'timestamp' in message:
        return datetime.fromtimestamp(message['timestamp']).strftime('%H:%M')
    return datetime.now().strftime('%H:%M')


def render_modern_input():
    """渲染现代化输入区域"""
    # 输入提示
    if not st.session_state.messages:
        placeholder = "例如：平遥古城有哪些必看的景点？"
    else:
        placeholder = "继续提问吧，我在本地知识库中为您查找..."

    # 创建输入区域
    col1, col2 = st.columns([4, 1])

    with col1:
        user_input = st.chat_input(placeholder, key="offline_input")

    with col2:
        # 快速清空按钮
        if st.session_state.messages and st.button("🗑️", help="清空对话", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    # 处理用户输入
    if user_input:
        # 添加用户消息
        user_message = {
            "role": "user",
            "content": user_input,
            "timestamp": time.time()
        }
        st.session_state.messages.append(user_message)

        # 显示处理状态
        with st.spinner("🔍 正在搜索本地知识库..."):
            try:
                # 初始化智能体
                if not st.session_state.agent:
                    with st.spinner("正在初始化离线智能体..."):
                        st.session_state.agent = OfflineShanxiTravelAgent(st.session_state.qa_data)

                # 获取相似度阈值
                threshold = st.session_state.get('similarity_threshold', 0.3)

                # 记录搜索开始
                start_time = time.time()
                st.session_state.search_stats['total_searches'] += 1

                # 搜索相似问题
                similar_qa = st.session_state.agent.find_most_similar(user_input)
                best_match = similar_qa[0] if similar_qa else None

                # 计算响应时间
                search_time = time.time() - start_time

                if best_match and best_match['similarity'] > threshold:
                    # 找到匹配
                    response = best_match['answer']
                    similarity = best_match['similarity']

                    # 更新统计
                    st.session_state.search_stats['successful_matches'] += 1
                    st.session_state.search_stats['avg_similarity'] = (
                        (st.session_state.search_stats['avg_similarity'] * (st.session_state.search_stats['successful_matches'] - 1) + similarity) /
                        st.session_state.search_stats['successful_matches']
                    )

                    # 添加AI回复
                    ai_message = {
                        "role": "assistant",
                        "content": response,
                        "timestamp": time.time(),
                        "similarity": similarity,
                        "search_time": search_time,
                        "matched_question": best_match['question']
                    }
                    st.session_state.messages.append(ai_message)

                else:
                    # 没有找到匹配
                    st.session_state.search_stats['no_matches'] += 1

                    # 提供建议
                    sample_questions = [q['question'] for q in st.session_state.qa_data[:3]]
                    suggestion_text = "；".join(sample_questions)

                    no_match_response = f"抱歉，我在知识库中没有找到相关信息。您可以尝试询问：{suggestion_text}"

                    # 添加AI回复
                    ai_message = {
                        "role": "assistant",
                        "content": no_match_response,
                        "timestamp": time.time(),
                        "similarity": 0,
                        "search_time": search_time
                    }
                    st.session_state.messages.append(ai_message)

            except Exception as e:
                # 处理错误
                error_message = {
                    "role": "assistant",
                    "content": f"搜索时出现错误：{str(e)}",
                    "timestamp": time.time(),
                    "is_error": True
                }
                st.session_state.messages.append(error_message)

        # 刷新页面显示新消息
        st.rerun()


def render_knowledge_browser():
    """渲染知识库浏览器"""
    st.markdown('<h3 style="margin-bottom: 1rem;">📖 知识库浏览</h3>', unsafe_allow_html=True)

    # 搜索框
    search_query = st.text_input("🔍 搜索知识库", placeholder="输入关键词搜索...")

    if search_query:
        # 过滤知识库
        filtered_qa = [
            qa for qa in st.session_state.qa_data
            if search_query.lower() in qa['question'].lower() or search_query.lower() in qa['answer'].lower()
        ]

        if filtered_qa:
            st.write(f"找到 {len(filtered_qa)} 条相关内容")

            for qa in filtered_qa[:5]:  # 只显示前5条
                with st.expander(f"Q: {qa['question'][:50]}...", expanded=False):
                    st.write(f"**分类**: {qa.get('category', '未分类')}")
                    st.write(f"**难度**: {qa.get('difficulty', '未知')}")
                    st.write(f"**答案**: {qa['answer']}")
        else:
            st.info("没有找到相关内容")
    else:
        # 显示随机知识
        import random
        sample_qa = random.sample(st.session_state.qa_data, min(5, len(st.session_state.qa_data)))

        st.write("💡 随机展示一些知识库内容：")

        for qa in sample_qa:
            with st.expander(f"Q: {qa['question']}", expanded=False):
                st.write(f"**分类**: {qa.get('category', '未分类')}")
                st.write(f"**答案**: {qa['answer']}")


def main():
    """主函数"""
    # 初始化
    init_session_state()

    # 渲染界面
    render_modern_header()

    # 侧边栏和主内容
    with st.sidebar:
        render_modern_sidebar()

    # 主内容区域
    render_modern_chat()
    render_modern_input()

    # 底部知识库浏览
    st.markdown('<br>', unsafe_allow_html=True)

    with st.expander("📖 浏览知识库", expanded=False):
        render_knowledge_browser()

    # 页脚
    st.markdown("""
    <div style="text-align: center; margin-top: 3rem; padding: 2rem; color: #9ca3af; border-top: 1px solid #e5e7eb;">
        <p>🌄 山西文旅智能助手 v2.0 | 离线版</p>
        <p style="font-size: 0.875rem; margin-top: 0.5rem;">
            基于本地知识库 | TF-IDF算法 | 无需网络连接
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()