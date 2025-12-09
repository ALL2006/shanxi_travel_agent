"""
现代化UI样式库
山西文旅智能助手 - 界面优化模块
"""

import streamlit as st
from typing import Dict, Optional


class ModernStyles:
    """现代化UI样式管理类"""

    def __init__(self):
        self.colors = {
            # 主色调
            "primary": "#667eea",
            "primary_dark": "#5a67d8",
            "secondary": "#764ba2",

            # 渐变色
            "gradient_primary": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "gradient_success": "linear-gradient(135deg, #48bb78 0%, #38a169 100%)",
            "gradient_warning": "linear-gradient(135deg, #f6ad55 0%, #ed8936 100%)",
            "gradient_danger": "linear-gradient(135deg, #fc8181 0%, #f56565 100%)",
            "gradient_online": "linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%)",
            "gradient_offline": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",

            # 中性色
            "gray_50": "#f9fafb",
            "gray_100": "#f3f4f6",
            "gray_200": "#e5e7eb",
            "gray_300": "#d1d5db",
            "gray_400": "#9ca3af",
            "gray_500": "#6b7280",
            "gray_600": "#4b5563",
            "gray_700": "#374151",
            "gray_800": "#1f2937",
            "gray_900": "#111827",

            # 状态色
            "success": "#10b981",
            "warning": "#f59e0b",
            "error": "#ef4444",
            "info": "#3b82f6",

            # 背景色
            "bg_primary": "#ffffff",
            "bg_secondary": "#f8fafc",
            "bg_tertiary": "#f1f5f9",

            # 深色主题
            "dark_bg_primary": "#1a202c",
            "dark_bg_secondary": "#2d3748",
            "dark_bg_tertiary": "#4a5568",
            "dark_text_primary": "#f7fafc",
            "dark_text_secondary": "#e2e8f0",
            "dark_text_tertiary": "#cbd5e0",
        }

        self.shadows = {
            "sm": "0 1px 2px 0 rgba(0, 0, 0, 0.05)",
            "md": "0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
            "lg": "0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)",
            "xl": "0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)",
            "glow": "0 0 20px rgba(102, 126, 234, 0.4)",
        }

        self.border_radius = {
            "sm": "4px",
            "md": "8px",
            "lg": "12px",
            "xl": "16px",
            "full": "9999px",
        }

    def get_base_styles(self) -> str:
        """获取基础样式"""
        return f"""
        /* 全局样式重置 */
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        /* 滚动条样式 */
        ::-webkit-scrollbar {{
            width: 8px;
            height: 8px;
        }}

        ::-webkit-scrollbar-track {{
            background: {self.colors['gray_100']};
            border-radius: {self.border_radius['sm']};
        }}

        ::-webkit-scrollbar-thumb {{
            background: {self.colors['gray_300']};
            border-radius: {self.border_radius['sm']};
        }}

        ::-webkit-scrollbar-thumb:hover {{
            background: {self.colors['gray_400']};
        }}

        /* 主体样式 */
        .stApp {{
            background: {self.colors['bg_secondary']};
            color: {self.colors['gray_800']};
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
        }}

        /* 标题样式 */
        h1, h2, h3, h4, h5, h6 {{
            font-weight: 600;
            color: {self.colors['gray_900']};
            margin-bottom: 0.5rem;
        }}

        /* 卡片基础样式 */
        .card {{
            background: {self.colors['bg_primary']};
            border-radius: {self.border_radius['lg']};
            padding: 1.5rem;
            box-shadow: {self.shadows['md']};
            transition: all 0.3s ease;
        }}

        .card:hover {{
            box-shadow: {self.shadows['lg']};
            transform: translateY(-2px);
        }}

        /* 玻璃拟态效果 */
        .glass {{
            background: rgba(255, 255, 255, 0.7);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }}

        /* 渐变文字 */
        .gradient-text {{
            background: {self.colors['gradient_primary']};
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        /* 动画效果 */
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        @keyframes pulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.7; }}
        }}

        @keyframes slideIn {{
            from {{ transform: translateX(-100%); }}
            to {{ transform: translateX(0); }}
        }}

        .animate-fade-in {{
            animation: fadeIn 0.5s ease-out;
        }}

        .animate-pulse {{
            animation: pulse 2s infinite;
        }}

        .animate-slide-in {{
            animation: slideIn 0.3s ease-out;
        }}
        """

    def get_chat_styles(self) -> str:
        """获取聊天界面样式"""
        return f"""
        /* 聊天容器 */
        .chat-container {{
            display: flex;
            flex-direction: column;
            height: 100vh;
            max-height: 800px;
        }}

        /* 消息列表 */
        .message-list {{
            flex: 1;
            overflow-y: auto;
            padding: 1rem;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }}

        /* 消息气泡 */
        .message {{
            max-width: 70%;
            padding: 1rem 1.5rem;
            border-radius: {self.border_radius['xl']};
            position: relative;
            word-wrap: break-word;
            box-shadow: {self.shadows['sm']};
            transition: all 0.3s ease;
        }}

        .message.user {{
            background: {self.colors['gradient_primary']};
            color: white;
            align-self: flex-end;
            margin-left: auto;
        }}

        .message.assistant {{
            background: {self.colors['bg_primary']};
            color: {self.colors['gray_800']};
            align-self: flex-start;
            border: 1px solid {self.colors['gray_200']};
        }}

        .message:hover {{
            transform: translateY(-1px);
            box-shadow: {self.shadows['md']};
        }}

        /* 消息元信息 */
        .message-meta {{
            font-size: 0.75rem;
            opacity: 0.7;
            margin-top: 0.5rem;
        }}

        /* 输入区域 */
        .input-container {{
            padding: 1rem;
            background: {self.colors['bg_primary']};
            border-top: 1px solid {self.colors['gray_200']};
            display: flex;
            gap: 0.5rem;
            align-items: flex-end;
        }}

        .input-box {{
            flex: 1;
            border: 2px solid {self.colors['gray_200']};
            border-radius: {self.border_radius['xl']};
            padding: 0.75rem 1rem;
            font-size: 1rem;
            transition: all 0.3s ease;
            background: {self.colors['bg_primary']};
        }}

        .input-box:focus {{
            outline: none;
            border-color: {self.colors['primary']};
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}

        /* 发送按钮 */
        .send-button {{
            background: {self.colors['gradient_primary']};
            color: white;
            border: none;
            border-radius: {self.border_radius['full']};
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            min-width: 80px;
        }}

        .send-button:hover {{
            transform: translateY(-2px);
            box-shadow: {self.shadows['lg']};
        }}

        .send-button:active {{
            transform: translateY(0);
        }}

        /* 打字指示器 */
        .typing-indicator {{
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 1rem;
            color: {self.colors['gray_500']};
        }}

        .typing-dots {{
            display: flex;
            gap: 0.25rem;
        }}

        .typing-dot {{
            width: 8px;
            height: 8px;
            border-radius: {self.border_radius['full']};
            background: {self.colors['gray_400']};
            animation: typing 1.4s infinite;
        }}

        .typing-dot:nth-child(2) {{ animation-delay: 0.2s; }}
        .typing-dot:nth-child(3) {{ animation-delay: 0.4s; }}

        @keyframes typing {{
            0%, 60%, 100% {{ transform: translateY(0); }}
            30% {{ transform: translateY(-10px); }}
        }}

        /* 快捷操作按钮 */
        .quick-actions {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin: 1rem 0;
        }}

        .quick-action-btn {{
            background: {self.colors['bg_primary']};
            border: 1px solid {self.colors['gray_300']};
            border-radius: {self.border_radius['full']};
            padding: 0.5rem 1rem;
            font-size: 0.875rem;
            color: {self.colors['gray_700']};
            cursor: pointer;
            transition: all 0.3s ease;
        }}

        .quick-action-btn:hover {{
            background: {self.colors['primary']};
            color: white;
            border-color: {self.colors['primary']};
            transform: translateY(-1px);
        }}
        """

    def get_sidebar_styles(self) -> str:
        """获取侧边栏样式"""
        return f"""
        /* 侧边栏样式 */
        .sidebar {{
            background: {self.colors['bg_primary']};
            padding: 1.5rem;
            border-right: 1px solid {self.colors['gray_200']};
            height: 100vh;
            overflow-y: auto;
        }}

        /* 用户信息卡片 */
        .user-card {{
            text-align: center;
            padding: 1.5rem;
            background: {self.colors['gradient_primary']};
            color: white;
            border-radius: {self.border_radius['lg']};
            margin-bottom: 1.5rem;
        }}

        .user-avatar {{
            width: 80px;
            height: 80px;
            border-radius: {self.border_radius['full']};
            background: white;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1rem;
            font-size: 2rem;
        }}

        /* 统计卡片 */
        .stats-container {{
            display: grid;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }}

        .stat-card {{
            background: {self.colors['bg_tertiary']};
            padding: 1rem;
            border-radius: {self.border_radius['md']};
            text-align: center;
            transition: all 0.3s ease;
        }}

        .stat-card:hover {{
            background: {self.colors['gradient_primary']};
            color: white;
            transform: translateY(-2px);
        }}

        .stat-number {{
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
        }}

        .stat-label {{
            font-size: 0.875rem;
            opacity: 0.8;
        }}

        /* 菜单项 */
        .menu-item {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.75rem 1rem;
            margin: 0.25rem 0;
            border-radius: {self.border_radius['md']};
            color: {self.colors['gray_700']};
            text-decoration: none;
            transition: all 0.3s ease;
            cursor: pointer;
        }}

        .menu-item:hover {{
            background: {self.colors['primary']};
            color: white;
            transform: translateX(4px);
        }}

        .menu-item.active {{
            background: {self.colors['gradient_primary']};
            color: white;
        }}

        /* 历史记录 */
        .history-container {{
            margin-top: 1.5rem;
        }}

        .history-item {{
            padding: 0.75rem;
            margin: 0.5rem 0;
            background: {self.colors['bg_tertiary']};
            border-radius: {self.border_radius['md']};
            cursor: pointer;
            transition: all 0.3s ease;
            border-left: 3px solid transparent;
        }}

        .history-item:hover {{
            background: {self.colors['bg_secondary']};
            border-left-color: {self.colors['primary']};
        }}

        .history-title {{
            font-weight: 600;
            margin-bottom: 0.25rem;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }}

        .history-time {{
            font-size: 0.75rem;
            color: {self.colors['gray_500']};
        }}
        """

    def get_dark_theme_styles(self) -> str:
        """获取深色主题样式"""
        return f"""
        /* 深色主题样式 */
        .stApp[data-theme="dark"] {{
            background: {self.colors['dark_bg_secondary']};
            color: {self.colors['dark_text_secondary']};
        }}

        .stApp[data-theme="dark"] .card {{
            background: {self.colors['dark_bg_primary']};
            color: {self.colors['dark_text_primary']};
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .stApp[data-theme="dark"] .message.assistant {{
            background: {self.colors['dark_bg_primary']};
            color: {self.colors['dark_text_primary']};
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .stApp[data-theme="dark"] .input-box {{
            background: {self.colors['dark_bg_primary']};
            color: {self.colors['dark_text_primary']};
            border-color: rgba(255, 255, 255, 0.1);
        }}

        .stApp[data-theme="dark"] .sidebar {{
            background: {self.colors['dark_bg_primary']};
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .stApp[data-theme="dark"] .stat-card {{
            background: {self.colors['dark_bg_tertiary']};
            color: {self.colors['dark_text_secondary']};
        }}

        .stApp[data-theme="dark"] .menu-item {{
            color: {self.colors['dark_text_secondary']};
        }}

        .stApp[data-theme="dark"] .menu-item:hover {{
            background: {self.colors['primary']};
            color: white;
        }}

        .stApp[data-theme="dark"] .history-item {{
            background: {self.colors['dark_bg_tertiary']};
            color: {self.colors['dark_text_secondary']};
        }}

        .stApp[data-theme="dark"] .history-item:hover {{
            background: {self.colors['dark_bg_secondary']};
        }}

        .stApp[data-theme="dark"] .input-container {{
            background: {self.colors['dark_bg_primary']};
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }}
        """

    def apply_theme(self, theme: str = "light"):
        """应用主题"""
        if theme == "dark":
            st.markdown("""
            <script>
                document.querySelector('.stApp').setAttribute('data-theme', 'dark');
            </script>
            """, unsafe_allow_html=True)

    def render_custom_css(self):
        """渲染自定义CSS"""
        css = self.get_base_styles()
        css += self.get_chat_styles()
        css += self.get_sidebar_styles()
        css += self.get_dark_theme_styles()

        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# 创建全局样式实例
styles = ModernStyles()