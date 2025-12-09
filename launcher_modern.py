"""
山西文旅智能助手 - 现代化启动器
支持滑动选择的横向卡片式设计
"""

import streamlit as st
import subprocess
import sys
import os
from pathlib import Path


def render_modern_launcher():
    """渲染现代化启动器界面"""
    # 设置页面配置
    st.set_page_config(
        page_title="山西文旅智能助手",
        page_icon="🌄",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    # 现代化CSS - 横向卡片设计
    st.markdown("""
    <style>
        /* 全局样式重置 */
        .main .block-container {
            padding-top: 0;
        }

        .stApp > div:first-child {
            background: linear-gradient(135deg, #f5f7fa 0%, #e9ecef 100%);
            min-height: 100vh;
            padding: 0;
        }

        /* 横向滚动容器 */
        .horizontal-scroll {
            display: flex;
            gap: 2rem;
            padding: 1rem 2rem;
            overflow-x: auto;
            scroll-behavior: smooth;
            -webkit-overflow-scrolling: touch;
            scrollbar-width: 6px;
            scrollbar-height: 6px;
            scrollbar-track: #f1f1f1;
            scrollbar-thumb: #c1c1c1;
            border-radius: 3px;
        }

        /* 横向滚动条样式 */
        .horizontal-scroll::-webkit-scrollbar {
            height: 6px;
        }

        .horizontal-scroll::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 3px;
        }

        .horizontal-scroll::-webkit-scrollbar-thumb {
            background: #c1c1c1;
            border-radius: 3px;
        }

        /* 卡片容器 */
        .cards-wrapper {
            display: flex;
            gap: 1.5rem;
            padding: 0 1rem;
            min-height: calc(100vh - 200px);
        }

        /* 主标题区域 */
        .hero-section {
            background: linear-gradient(135deg, #4f46e5 0%, #772648 100%);
            color: white;
            text-align: center;
            padding: 3rem 2rem;
            margin: -2rem -2rem 0 -2rem;
            border-radius: 0 0 16px 16px;
            position: relative;
        }

        .hero-section::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><defs><linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color: rgba(255,255,255,0.1)"/><stop offset="100%" style="stop-color: rgba(255,255,255,0.05)"/></linearGradient></defs><path fill="url(#grad1)" d="M200 200 Q263 100 Q290 40 Q340 100 Q400 200"/></path></svg>') center/cover;
            opacity: 0.1;
        }

        .hero-title {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            position: relative;
            z-index: 1;
        }

        .hero-subtitle {
            font-size: 1.1rem;
            opacity: 0.9;
            margin: 0;
            position: relative;
            z-index: 1;
        }

        /* 卡片样式 - 现代设计 */
        .modern-card {
            background: white;
            border-radius: 20px;
            padding: 0;
            box-shadow: 0 10px 40px rgba(0,0,0,0.08);
            border: 1px solid rgba(0,0,0,0.08);
            position: relative;
            overflow: hidden;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            min-height: 400px;
            display: flex;
            flex-direction: column;
        }

        /* 悬停效果 */
        .modern-card:hover {
            transform: translateY(-10px) scale(1.02);
            box-shadow: 0 20px 60px rgba(0,0,0,0.12);
        }

        /* 在线版卡片 */
        .online-card:hover {
            border-color: rgba(255, 107, 107, 0.3);
        }

        .online-card:hover::after {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 100%;
            background: linear-gradient(135deg, rgba(255,107, 107, 0.1) 0%, rgba(255, 107, 107, 0.05) 100%);
            border-radius: 20px;
        }

        .online-card .card-icon {
            background: linear-gradient(135deg, #ff6b6b 0%, #4ecdc4 100%);
        }

        /* 离线版卡片 */
        .offline-card:hover {
            border-color: rgba(102, 126, 234, 0.3);
        }

        .offline-card:hover::after {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 100%;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(102, 126, 234, 0.05) 100%);
            border-radius: 20px;
        }

        .offline-card .card-icon {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }

        /* 卡片内容区域 */
        .card-content {
            padding: 2rem;
            flex: 1;
            display: flex;
            flex-direction: column;
        }

        .card-icon {
            width: 80px;
            height: 80px;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2.2rem;
            margin-bottom: 1.5rem;
            transition: all 0.3s ease;
        }

        .card-title {
            font-size: 1.75rem;
            font-weight: 700;
            color: #24292e;
            margin-bottom: 0.5rem;
        }

        .card-subtitle {
            color: #586069;
            margin-bottom: 1rem;
            line-height: 1.6;
            flex: 1;
        }

        .feature-list {
            list-style: none;
            padding: 0;
            margin: 0;
        }

        .feature-list li {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            color: #586069;
            padding: 0.5rem 0;
            border-radius: 8px;
            background: #f6f8fa;
            transition: all 0.2s ease;
        }

        .feature-list li::before {
            content: "✓";
            color: #28a745;
            font-weight: 600;
        }

        .modern-card:hover .feature-list li {
            background: #f0f9ff;
            transform: translateX(4px);
        }

        .online-card:hover .feature-list li {
            background: rgba(255, 107, 107, 0.1);
            color: #c92a2b;
        }

        .offline-card:hover .feature-list li {
            background: rgba(102, 126, 234, 0.1);
            color: #764ba2;
        }

        /* 启动按钮区域 */
        .card-action {
            margin-top: auto;
            padding: 0 2rem;
        }

        .launch-button {
            width: 100%;
            padding: 1rem;
            border: none;
            border-radius: 12px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .launch-button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
            transition: left 0.3s ease;
        }

        .launch-button:hover::before {
            left: 100%;
        }

        /* 在线版按钮 */
        .online-card .launch-button {
            color: #24292e;
            background: white;
            border: 2px solid #e1e4e8;
        }

        .online-card .launch-button:hover {
            color: white;
            background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%);
            border-color: transparent;
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(255, 107, 107, 0.3);
        }

        /* 离线版按钮 */
        .offline-card .launch-button {
            color: #24292e;
            background: white;
            border: 2px solid #e1e4e8;
        }

        .offline-card .launch-button:hover {
            color: white;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-color: transparent;
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        }

        /* 侧边栏 */
        .sidebar-content {
            padding: 1.5rem;
        }

        .quick-actions {
            display: grid;
            gap: 0.75rem;
        }

        .quick-btn {
            padding: 0.75rem 1rem;
            border: 1px solid #e1e4e8;
            background: white;
            border-radius: 8px;
            font-size: 0.9rem;
            text-align: center;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .quick-btn:hover {
            background: #f6f8fa;
        }

        /* 快捷按钮悬停效果 */
        .online-card .quick-btn:hover {
            background: rgba(255, 107, 107, 0.1);
            color: #c92a2b;
        }

        .offline-card .quick-btn:hover {
            background: rgba(102, 126, 234, 0.1);
            color: #764ba2;
        }

        /* 响应式设计 */
        @media (max-width: 1200px) {
            .cards-wrapper {
                flex-direction: column;
                align-items: center;
                padding: 1rem;
            }

            .modern-card {
                width: 100%;
                max-width: 500px;
            }

            .feature-list {
                grid-template-columns: 1fr;
            }

            .quick-actions {
                grid-template-columns: 1fr 1fr;
            }
        }

        @media (max-width: 768px) {
            .hero-section {
                padding: 2rem 1.5rem;
            }

            .hero-title {
                font-size: 2rem;
            }

            .card-content {
                padding: 1.5rem;
            }

            .card-icon {
                width: 60px;
                height: 60px;
                font-size: 1.8rem;
                margin-bottom: 1rem;
            }
        }

        /* 滚动选择器 */
        .scroll-indicator {
            display: flex;
            justify-content: center;
            gap: 1rem;
            padding: 1rem 0;
            opacity: 0.6;
            font-size: 0.9rem;
            color: #586069;
        }

        .scroll-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #dee2e6;
            transition: all 0.3s ease;
        }

        .scroll-dot.active {
            background: #4ECDC4;
            transform: scale(1.5);
        }

        .scroll-dot:nth-child(2) {
            background: #764ba2;
        }

        /* 动画效果 */
        @keyframes floatAnimation {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
            100% { transform: translateY(0px); }
        }

        .modern-card:hover {
            animation: floatAnimation 0.6s ease-in-out;
        }
    </style>
    """, unsafe_allow_html=True)

    # 渲染主标题
    st.markdown("""
    <div class="hero-section">
        <div class="hero-title">🌄 山西文旅智能助手</div>
        <div class="hero-subtitle">选择适合您的版本开始智能问答</div>
    </div>
    """, unsafe_allow_html=True)

    # 滚动指示器
    st.markdown("""
    <div class="scroll-indicator">
        <div class="scroll-dot active"></div>
        <div class="scroll-dot"></div>
        <div class="scroll-dot"></div>
        <span>滑动查看更多选项</span>
    </div>
    """, unsafe_allow_html=True)

    # 横向滚动容器
    st.markdown("""
    <div class="horizontal-scroll">
        <div class="cards-wrapper">
            <div class="modern-card online-card">
                <div class="card-content">
                    <div class="card-icon">🌐</div>
                    <div class="card-title">在线版</div>
                    <div class="card-subtitle">DeepSeek AI智能回答，高质量回答</div>
                    <ul class="feature-list">
                        <li>• 使用 DeepSeek 大语言模型</li>
                        <li>智能理解和生成回答</li>
                        <li>API失败自动回退本地知识库</li>
                        <li>需要网络连接</li>
                    </ul>
                </div>
                <div class="card-action">
                    <button class="launch-button" onclick="launchApp('online')">
                        启动在线版
                    </button>
                </div>
            </div>

            <div class="modern-card offline-card">
                <div class="card-content">
                    <div class="card-icon">📚</div>
                    <div class="card-title">离线版</div>
                    <div class="card-subtitle">本地知识库搜索，稳定可靠</div>
                    <ul class="feature-list">
                        <li>• 完全离线运行</li>
                        <li>TF-IDF 智能检索</li>
                        <li>快速本地搜索</li>
                        <li>无需网络连接</li>
                    </ul>
                </div>
                <div class="card-action">
                    <button class="launch-button" onclick="launchApp('offline')">
                        启动离线版
                    </button>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # 快捷操作侧边栏
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-content">
            <h3>⚡ 快捷操作</h3>
            <div class="quick-actions">
                <button class="quick-btn" onclick="launchApp('online')">
                    🌐 在线版
                </button>
                <button class="quick-btn" onclick="launchApp('offline')">
                    📚 离线版
                </button>
            </div>

            <div class="requirements-section">
                <h4>📋 快速了解</h4>
                <div class="req-card">
                    <h5>在线版</h5>
                    <p>• DeepSeek AI智能问答</p>
                    <p>• 网络连接必需</p>
                </div>
                <div class="req-card">
                    <h5>离线版</h5>
                    <p>• 本地知识库搜索</p>
                    <p>• 无需网络连接</p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # JavaScript实现滑动功能
    st.markdown("""
    <script>
        // 滚动功能实现
        const scrollContainer = document.querySelector('.horizontal-scroll');
        const scrollDots = document.querySelectorAll('.scroll-dot');
        const cards = document.querySelectorAll('.modern-card');
        let currentCard = 0;

        // 滚动事件监听
        scrollContainer.addEventListener('scroll', () => {
            const scrollLeft = scrollContainer.scrollLeft;
            const cardWidth = cards[0].offsetWidth + 64; // 64px = gap

            // 计算当前应该在哪个卡片
            const cardIndex = Math.round(scrollLeft / cardWidth);

            // 更新指示器
            scrollDots.forEach((dot, index) => {
                dot.classList.remove('active');
            });
            scrollDots[cardIndex]?.classList.add('active');

            currentCard = cardIndex;
        });

        // 指示器点击事件
        scrollDots.forEach((dot, index) => {
            dot.addEventListener('click', () => {
                const targetCard = cards[index];
                targetCard.scrollIntoView({
                    behavior: 'smooth',
                    block: 'nearest'
                });

                // 更新指示器
                scrollDots.forEach((d, i) => {
                    d.classList.remove('active');
                });
                dot.classList.add('active');
                currentCard = index;
            });
        });

        // 卡片点击事件
        cards.forEach((card, index) => {
            card.addEventListener('mouseenter', () => {
                currentCard = index;
            });
        });
    </script>
    """, unsafe_allow_html=True)


def launch_app(app_type):
    """启动指定类型的应用"""
    try:
        # 获取当前脚本目录
        current_dir = Path(__file__).parent

        if app_type == "online":
            app_file = current_dir / "apps" / "online_app.py"
            port = 8503
            app_name = "在线版"
        elif app_type == "offline":
            app_file = current_dir / "apps" / "offline_app.py"
            port = 8504
            app_name = "离线版"
        else:
            st.error("未知的应用类型")
            return

        # 检查文件是否存在
        if not app_file.exists():
            st.error(f"应用文件不存在: {app_file}")
            return

        # 启动应用
        st.info(f"正在启动{app_name}应用...")
        st.write(f"应用地址: http://localhost:{port}")
        st.write("如果浏览器没有自动打开，请手动访问上述地址")

        # 使用 subprocess 启动新的 Streamlit 应用
        command = [
            sys.executable, "-m", "streamlit", "run",
            str(app_file),
            "--server.port", str(port),
            "--server.address", "0.0.0.0"
        ]

        # 在新进程中启动应用
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        # 等待一秒让应用启动
        import time
        time.sleep(2)

        # 检查进程是否还在运行
        if process.poll() is None:
            st.success(f"✅ {app_name}启动成功！")
            st.markdown(f"[点击此处打开应用](http://localhost:{port})")

            # 显示启动日志
            with st.expander("查看启动日志"):
                st.code(f"启动命令: {' '.join(command)}")
                st.info("应用正在后台运行...")
        else:
            # 如果进程已结束，显示错误信息
            stdout, stderr = process.communicate()
            st.error(f"❌ {app_name}启动失败")
            if stderr:
                st.error(f"错误信息: {stderr}")

    except Exception as e:
        st.error(f"启动应用时发生错误: {str(e)}")


def main():
    """主函数"""
    # 主要内容区域
    render_modern_launcher()

    # 折叠式环境检查
    with st.expander("🔍 环境检查", expanded=False):
        st.subheader("运行环境检查")

        import sys
        try:
            import streamlit
            st.write(f"✅ Streamlit: {streamlit.__version__}")
        except:
            st.write("❌ Streamlit: 未安装")

        try:
            import requests
            st.write(f"✅ Requests: {requests.__version__}")
        except:
            st.write("❌ Requests: 未安装")

        try:
            import sklearn
            st.write(f"✅ Scikit-learn: {sklearn.__version__}")
        except:
            st.write("❌ Scikit-learn: 未安装")

        try:
            import numpy
            st.write(f"✅ NumPy: {numpy.__version__}")
        except:
            st.write("❌ NumPy: 未安装")

        # 检查数据文件
        data_file = Path("data/shanxi_qa.json")
        if data_file.exists():
            import json
            with open(data_file, 'r', encoding='utf-8') as f:
                qa_data = json.load(f)
            st.write(f"✅ 知识库文件: {len(qa_data)} 条")
        else:
            st.error("❌ 知识库文件不存在")

        # 检查环境变量
        from dotenv import load_dotenv
        load_dotenv()

        if os.getenv("DEEPSEEK_API_KEY"):
            st.success("✅ DeepSeek API 密钥已配置")
        else:
            st.warning("⚠️ DeepSeek API 密钥未配置（在线版需要）")

    # 折叠式使用说明
    with st.expander("📖 使用说明", expanded=False):
        st.markdown("""
        **快速开始:**
        1. 使用鼠标滑动或点击选择卡片
        2. 点击"启动"按钮
        3. 在新窗口中开始使用

        **版本对比:**
        - **在线版**: DeepSeek API，需要网络
        - **离线版**: 本地知识库，无需网络

        **技术要求:**
        - Python 3.8+
        - Chrome/Edge/Firefox浏览器
        - 稳定的网络（在线版）

        **提示:**
        - 环境检查可查看详细依赖
        - 使用说明可获取更多帮助
        """)

    # 底部信息
    st.markdown("""
    <div style='text-align: center; color: #6c757d; margin-top: 3rem;'>
        <p>🌄 山西文旅智能助手 v2.0 | RAG架构智能问答系统</p>
        <p>选择适合您的版本，开启智能问答之旅</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()