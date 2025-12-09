"""
山西文旅智能助手 - 在线版
使用DeepSeek API的智能问答系统
"""

import streamlit as st
import sys
import time
from pathlib import Path
from datetime import datetime
import json

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from config.config import (
    DEEPSEEK_API_KEY, DEEPSEEK_MODEL, API_TIMEOUT,
    PROXY_URL, CACHE_ENABLED, CACHE_DURATION
)
from agents.v2_agent import ShanxiTravelAgentV2
from utils.data_loader import load_qa_data, get_categories
from api.deepseek_api import DeepSeekAPI, DeepSeekAPIError
from utils.modern_ui import ModernStyles


def init_session_state():
    """初始化会话状态"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'qa_data' not in st.session_state:
        st.session_state.qa_data = load_qa_data("data/shanxi_qa.json")
    if 'api_stats' not in st.session_state:
        st.session_state.api_stats = {
            'total_calls': 0,
            'successful_calls': 0,
            'failed_calls': 0,
            'cache_hits': 0,
            'avg_response_time': 0.0
        }
    if 'theme' not in st.session_state:
        st.session_state.theme = 'light'


def render_modern_header():
    """渲染现代化页面头部"""
    st.set_page_config(
        page_title="山西文旅智能助手 - 在线版",
        page_icon="🌐",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 应用自定义样式
    styles = ModernStyles()
    styles.render_custom_css()

    # 应用主题
    if st.session_state.theme == 'dark':
        styles.apply_theme('dark')

    # 现代化头部设计
    st.markdown("""
    <div class="animate-fade-in">
        <div class="card" style="background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%); color: white; border: none; padding: 2rem;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h1 style="margin: 0; font-size: 2.5rem; font-weight: 700;">🌐 山西文旅智能助手</h1>
                    <p style="margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9;">基于 DeepSeek API 的智能问答系统</p>
                </div>
                <div style="text-align: right;">
                    <div class="glass" style="padding: 0.5rem 1rem; border-radius: 20px; background: rgba(255,255,255,0.2);">
                        <span style="font-size: 1rem; font-weight: 600;">🔵 在线模式</span>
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
        <div class="user-card">
            <div class="user-avatar">
                🤖
            </div>
            <h3 style="margin: 0;">AI 助手</h3>
            <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">山西文旅专家</p>
        </div>
        """, unsafe_allow_html=True)

        # API状态
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">🔗 服务状态</h3>', unsafe_allow_html=True)

        if DEEPSEEK_API_KEY:
            st.markdown("""
            <div class="stat-card" style="border-left: 4px solid #10b981;">
                <div style="color: #10b981; font-weight: 600;">✅ DeepSeek 已连接</div>
                <div style="font-size: 0.875rem; color: #6b7280; margin-top: 0.25rem;">API 服务正常</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="stat-card" style="border-left: 4px solid #ef4444;">
                <div style="color: #ef4444; font-weight: 600;">❌ API 未配置</div>
                <div style="font-size: 0.875rem; color: #6b7280; margin-top: 0.25rem;">请设置 API 密钥</div>
            </div>
            """, unsafe_allow_html=True)

        # 统计信息
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">📊 使用统计</h3>', unsafe_allow_html=True)

        stats = st.session_state.api_stats
        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{stats['total_calls']}</div>
                <div class="stat-label">总调用次数</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            success_rate = (stats['successful_calls'] / max(stats['total_calls'], 1)) * 100
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{success_rate:.1f}%</div>
                <div class="stat-label">成功率</div>
            </div>
            """, unsafe_allow_html=True)

        # 知识库信息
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

        # 主题切换
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">🎨 主题设置</h3>', unsafe_allow_html=True)

        theme_col1, theme_col2 = st.columns(2)
        with theme_col1:
            if st.button("☀️ 浅色", key="light_theme", use_container_width=True,
                        type="secondary" if st.session_state.theme == 'light' else "primary"):
                st.session_state.theme = 'light'
                st.rerun()
        with theme_col2:
            if st.button("🌙 深色", key="dark_theme", use_container_width=True,
                        type="secondary" if st.session_state.theme == 'dark' else "primary"):
                st.session_state.theme = 'dark'
                st.rerun()

        # 快捷操作
        st.markdown('<h3 style="margin: 1.5rem 0 1rem 0;">⚡ 快捷操作</h3>', unsafe_allow_html=True)

        if st.button("🔄 清空对话", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        if CACHE_ENABLED and st.session_state.agent:
            if st.button("🗑️ 清除缓存", use_container_width=True):
                if hasattr(st.session_state.agent, 'cache'):
                    st.session_state.agent.cache.clear()
                    st.success("缓存已清除!")
                    st.rerun()

        # 展开/折叠高级设置
        with st.expander("🔧 高级设置", expanded=False):
            st.markdown(f"""
            <div style="font-size: 0.875rem; color: #6b7280;">
                <p><strong>模型:</strong> {DEEPSEEK_MODEL}</p>
                <p><strong>超时:</strong> {API_TIMEOUT} 秒</p>
                <p><strong>代理:</strong> {'已配置' if PROXY_URL else '直连'}</p>
                <p><strong>缓存:</strong> {'已启用' if CACHE_ENABLED else '已禁用'}</p>
                {f'<p><strong>缓存时长:</strong> {CACHE_DURATION} 秒</p>' if CACHE_ENABLED else ''}
            </div>
            """, unsafe_allow_html=True)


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
                    <span class="animate-pulse" style="color: #10b981;">●</span>
                    <span style="font-size: 0.875rem; color: #6b7280;">在线</span>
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
                    is_error = message.get("is_error", False)
                    bg_color = "#fef2f2" if is_error else "#ffffff"
                    border_color = "#ef4444" if is_error else "#e5e7eb"

                    st.markdown(f"""
                    <div class="animate-fade-in" style="display: flex; justify-content: flex-start; margin: 1rem 0;">
                        <div class="message assistant" style="background-color: {bg_color}; border-color: {border_color};">
                            <div>{message["content"]}</div>
                            <div class="message-meta">
                                AI 助手 • {get_message_time(message)}
                                {f' • ⚠️ 错误' if is_error else ''}
                                {f' • ⏱️ {message.get("response_time", 0):.2f}秒' if not is_error else ''}
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            # 如果没有消息，显示欢迎界面
            if not st.session_state.messages:
                st.markdown("""
                <div style="text-align: center; padding: 4rem 2rem;">
                    <div style="font-size: 4rem; margin-bottom: 1rem;">👋</div>
                    <h2 style="color: #1f2937; margin-bottom: 1rem;">欢迎使用山西文旅智能助手</h2>
                    <p style="color: #6b7280; font-size: 1.1rem; margin-bottom: 2rem;">
                        我是您的专属山西旅游向导，基于先进的AI技术，为您提供准确、贴心的旅游咨询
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
        placeholder = "继续提问吧，我很乐意为您服务..."

    # 创建输入区域
    col1, col2 = st.columns([4, 1])

    with col1:
        user_input = st.chat_input(placeholder, key="main_input")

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
        with st.spinner("🤖 AI正在思考中..."):
            try:
                # 初始化智能体
                if not st.session_state.agent:
                    with st.spinner("正在初始化智能体..."):
                        st.session_state.agent = ShanxiTravelAgentV2(st.session_state.qa_data)

                # 记录API调用
                start_time = time.time()
                st.session_state.api_stats['total_calls'] += 1

                # 调用AI
                response = st.session_state.agent.answer_question_with_network(user_input)

                # 计算响应时间
                response_time = time.time() - start_time

                # 更新统计
                st.session_state.api_stats['successful_calls'] += 1
                st.session_state.api_stats['avg_response_time'] = (
                    (st.session_state.api_stats['avg_response_time'] * (st.session_state.api_stats['successful_calls'] - 1) + response_time) /
                    st.session_state.api_stats['successful_calls']
                )

                # 添加AI回复
                ai_message = {
                    "role": "assistant",
                    "content": response,
                    "timestamp": time.time(),
                    "response_time": response_time
                }
                st.session_state.messages.append(ai_message)

            except Exception as e:
                # 处理错误
                st.session_state.api_stats['failed_calls'] += 1

                error_message = {
                    "role": "assistant",
                    "content": f"抱歉，处理您的问题时出现了错误：{str(e)}",
                    "timestamp": time.time(),
                    "is_error": True
                }
                st.session_state.messages.append(error_message)

        # 刷新页面显示新消息
        st.rerun()


def render_quick_questions():
    """渲染快速问题面板"""
    st.markdown('<h3 style="margin-bottom: 1rem;">💡 想了解什么？</h3>', unsafe_allow_html=True)

    # 分类问题
    categories = {
        "景点": ["🏛️ 平遥古城有什么必看的景点？", "🗿 云冈石窟的历史价值是什么？", "🏔️ 五台山为什么是佛教圣地？"],
        "美食": ["🍜 山西有什么特色面食？", "🥟 太原有什么地方小吃？", "🍯 山西老陈醋哪里买正宗？"],
        "文化": ["🎭 晋商文化有什么特点？", "📚 山西的历史名人有哪些？", "🏮 山西的传统节日有哪些？"],
        "交通": ["🚗 从太原到平遥怎么走？", "🚄 山西有高铁吗？", "✈️ 山西有几个机场？"]
    }

    for category, questions in categories.items():
        with st.expander(f"📂 {category}", expanded=False):
            for question in questions:
                if st.button(question, key=f"quick_{question[:10]}", use_container_width=True):
                    st.session_state.temp_question = question
                    st.rerun()

    # 处理临时问题
    if 'temp_question' in st.session_state:
        question = st.session_state.pop('temp_question')
        st.session_state.messages.append({
            "role": "user",
            "content": question,
            "timestamp": time.time()
        })
        st.rerun()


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

    # 底部快速问题
    st.markdown('<br>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        render_quick_questions()

    # 页脚
    st.markdown("""
    <div style="text-align: center; margin-top: 3rem; padding: 2rem; color: #9ca3af; border-top: 1px solid #e5e7eb;">
        <p>🌄 山西文旅智能助手 v2.0 | RAG架构智能问答系统</p>
        <p style="font-size: 0.875rem; margin-top: 0.5rem;">
            基于 DeepSeek API + 本地知识库 | 为您的山西之旅保驾护航
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()