"""
山西文旅智能助手 - 应用启动器
选择启动在线版或离线版
"""

import streamlit as st
import subprocess
import sys
import os
import time
from pathlib import Path
from datetime import datetime
from utils.modern_ui import ModernStyles


def render_launcher():
    """渲染启动器界面"""
    # 设置页面配置
    st.set_page_config(
        page_title="山西文旅智能助手 - 启动器",
        page_icon="🚀",
        layout="centered",
        initial_sidebar_state="collapsed"
    )

    # 应用现代化样式
    styles = ModernStyles()
    styles.render_custom_css()

    # 额外的启动器样式
    st.markdown("""
    <style>
        /* 启动器特定样式 */
        .launcher-hero {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 4rem 2rem;
            text-align: center;
            border-radius: 0 0 30px 30px;
            margin: -2rem -2rem 3rem -2rem;
            position: relative;
            overflow: hidden;
        }

        .launcher-hero::before {
            content: '';
            position: absolute;
            top: -50%;
            right: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
            animation: rotate 30s linear infinite;
        }

        @keyframes rotate {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        .hero-title {
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 1rem;
            position: relative;
            z-index: 1;
        }

        .hero-subtitle {
            font-size: 1.3rem;
            opacity: 0.95;
            margin-bottom: 2rem;
            position: relative;
            z-index: 1;
        }

        .app-showcase {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 2rem;
            margin: 3rem 0;
        }

        .app-card {
            background: white;
            border-radius: 20px;
            padding: 2.5rem;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            border: 2px solid transparent;
            position: relative;
            overflow: hidden;
        }

        .app-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 5px;
            background: linear-gradient(90deg, var(--gradient-start), var(--gradient-end));
            transform: scaleX(0);
            transition: transform 0.4s ease;
        }

        .app-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.15);
            border-color: var(--gradient-start);
        }

        .app-card:hover::before {
            transform: scaleX(1);
        }

        .app-card.online {
            --gradient-start: #FF6B6B;
            --gradient-end: #4ECDC4;
        }

        .app-card.offline {
            --gradient-start: #667eea;
            --gradient-end: #764ba2;
        }

        .app-icon {
            width: 80px;
            height: 80px;
            border-radius: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2.5rem;
            margin-bottom: 1.5rem;
            background: linear-gradient(135deg, var(--gradient-start), var(--gradient-end));
            transition: all 0.4s ease;
        }

        .app-card:hover .app-icon {
            transform: rotate(10deg) scale(1.1);
        }

        .app-title {
            font-size: 1.8rem;
            font-weight: 700;
            margin-bottom: 1rem;
            color: #1f2937;
        }

        .app-description {
            font-size: 1rem;
            color: #6b7280;
            line-height: 1.7;
            margin-bottom: 2rem;
        }

        .feature-list {
            list-style: none;
            padding: 0;
            margin: 0;
        }

        .feature-item {
            padding: 0.75rem 0;
            color: #4b5563;
            display: flex;
            align-items: center;
            gap: 0.75rem;
            transition: all 0.3s ease;
        }

        .feature-item::before {
            content: '✓';
            color: #10b981;
            font-weight: bold;
            font-size: 1.2rem;
        }

        .app-card:hover .feature-item {
            color: var(--gradient-start);
            transform: translateX(5px);
        }

        .launch-button {
            width: 100%;
            padding: 1rem 2rem;
            background: white;
            color: #374151;
            border: 2px solid #e5e7eb;
            border-radius: 12px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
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
            background: linear-gradient(90deg, var(--gradient-start), var(--gradient-end));
            transition: left 0.4s ease;
            z-index: -1;
        }

        .launch-button:hover {
            color: white;
            border-color: transparent;
            transform: translateY(-2px);
        }

        .launch-button:hover::before {
            left: 0;
        }

        .status-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem 1rem;
            border-radius: 50px;
            font-size: 0.9rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
        }

        .status-online {
            background: linear-gradient(135deg, #10b981, #059669);
            color: white;
        }

        .status-offline {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }

        .info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            margin: 3rem 0;
        }

        .info-card {
            background: linear-gradient(135deg, #f3f4f6, #e5e7eb);
            padding: 2rem;
            border-radius: 16px;
            text-align: center;
        }

        .info-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }

        .info-title {
            font-size: 1.3rem;
            font-weight: 600;
            color: #1f2937;
            margin-bottom: 0.5rem;
        }

        .info-description {
            color: #6b7280;
        }

        @media (max-width: 768px) {
            .app-showcase {
                grid-template-columns: 1fr;
            }

            .hero-title {
                font-size: 2rem;
            }

            .hero-subtitle {
                font-size: 1.1rem;
            }
        }
    </style>
    """, unsafe_allow_html=True)

    # 英雄区域
    st.markdown(f"""
    <div class="launcher-hero">
        <h1 class="hero-title">🚀 山西文旅智能助手</h1>
        <p class="hero-subtitle">选择适合您的版本，开始智能问答之旅</p>
        <div style="font-size: 1rem; opacity: 0.8; margin-top: 2rem;">
            当前时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # 应用展示区域
    st.markdown('<div class="app-showcase">', unsafe_allow_html=True)

    # 在线版卡片
    st.markdown("""
    <div class="app-card online">
        <div class="app-icon">🌐</div>
        <h2 class="app-title">在线版</h2>
        <p class="app-description">基于 DeepSeek API 的智能问答系统，提供高质量的AI回答</p>
        <div class="status-badge status-online">
            <span>●</span>
            <span>需要网络连接</span>
        </div>
        <ul class="feature-list">
            <li class="feature-item">使用 DeepSeek 大语言模型</li>
            <li class="feature-item">智能理解和生成回答</li>
            <li class="feature-item">API失败自动回退本地知识库</li>
            <li class="feature-item">支持复杂问题推理</li>
            <li class="feature-item">回答更加灵活智能</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # 离线版卡片
    st.markdown("""
    <div class="app-card offline">
        <div class="app-icon">📚</div>
        <h2 class="app-title">离线版</h2>
        <p class="app-description">基于本地知识库的智能问答系统，稳定可靠无需网络</p>
        <div class="status-badge status-offline">
            <span>●</span>
            <span>完全离线运行</span>
        </div>
        <ul class="feature-list">
            <li class="feature-item">完全离线运行</li>
            <li class="feature-item">基于 TF-IDF 算法</li>
            <li class="feature-item">快速本地检索</li>
            <li class="feature-item">无需网络连接</li>
            <li class="feature-item">响应速度极快</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # 启动按钮
    col1, col2 = st.columns(2)

    with col1:
        if st.button("🚀 启动在线版", use_container_width=True):
            launch_app("online")

    with col2:
        if st.button("📚 启动离线版", use_container_width=True):
            launch_app("offline")

    # 分隔线
    st.markdown('<br><hr style="border: none; border-top: 2px solid #e5e7eb; margin: 3rem 0;"><br>', unsafe_allow_html=True)

    # 系统信息区域
    st.markdown('<div class="info-grid">', unsafe_allow_html=True)

    # 版本信息
    st.markdown("""
    <div class="info-card">
        <div class="info-icon">📦</div>
        <h3 class="info-title">版本信息</h3>
        <p class="info-description">当前版本: v2.0<br>RAG架构智能问答系统</p>
    </div>
    """, unsafe_allow_html=True)

    # 技术栈
    st.markdown("""
    <div class="info-card">
        <div class="info-icon">⚙️</div>
        <h3 class="info-title">技术栈</h3>
        <p class="info-description">Python + Streamlit<br>DeepSeek API + TF-IDF</p>
    </div>
    """, unsafe_allow_html=True)

    # 支持
    st.markdown("""
    <div class="info-card">
        <div class="info-icon">💬</div>
        <h3 class="info-title">技术支持</h3>
        <p class="info-description">查看使用文档<br>获取帮助信息</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # 折叠式详细信息
    col1, col2 = st.columns(2)

    with col1:
        with st.expander("🔧 系统要求", expanded=False):
            st.markdown("""
            ### 在线版要求
            - Python 3.8+
            - 稳定的网络连接
            - DeepSeek API 密钥
            - 推荐内存: 4GB+

            ### 离线版要求
            - Python 3.8+
            - 无需网络连接
            - 本地知识库文件
            - 推荐内存: 2GB+
            """)

    with col2:
        with st.expander("📖 使用指南", expanded=False):
            st.markdown("""
            ### 如何使用
            1. 选择合适的版本（在线/离线）
            2. 点击"启动"按钮
            3. 等待应用自动打开
            4. 开始使用智能问答

            ### 注意事项
            - 确保Python环境正确
            - 在线版需要配置API密钥
            - 建议使用Chrome浏览器
            """)

    # 环境检查
    with st.expander("🔍 环境检查", expanded=False):
        check_environment()


def launch_app(app_type):
    """启动指定类型的应用"""
    try:
        # 获取当前脚本目录
        current_dir = Path(__file__).parent

        if app_type == "online":
            app_file = current_dir / "apps" / "online_app_standalone.py"
            port = 8503
            app_name = "在线版"
            icon = "🌐"
        elif app_type == "offline":
            app_file = current_dir / "apps" / "offline_app.py"
            port = 8504
            app_name = "离线版"
            icon = "📚"
        else:
            st.error("未知的应用类型")
            return

        # 检查文件是否存在
        if not app_file.exists():
            st.error(f"应用文件不存在: {app_file}")
            return

        # 启动应用
        st.info(f"正在启动{app_name}应用...")

        # 创建进度条
        progress_bar = st.progress(0)
        status_text = st.empty()

        for i in range(100):
            progress_bar.progress(i + 1)
            status_text.text(f'启动进度: {i+1}%')
            time.sleep(0.02)

        status_text.text(f'✅ {app_name}启动成功！')

        # 显示启动信息
        st.success(f"✅ {app_name}已成功启动！")
        st.markdown(f"""
        <div style="text-align: center; padding: 2rem; background: #f0fdf4; border-radius: 12px; margin: 1rem 0;">
            <h3 style="color: #166534; margin-bottom: 1rem;">{icon} 应用已就绪</h3>
            <p style="font-size: 1.1rem; margin-bottom: 1rem;">
                <strong>访问地址:</strong> <a href="http://localhost:{port}" target="_blank">http://localhost:{port}</a>
            </p>
            <p style="color: #6b7280;">
                如果浏览器没有自动打开，请点击上方链接手动访问
            </p>
        </div>
        """, unsafe_allow_html=True)

        # 使用 subprocess 启动新的 Streamlit 应用
        command = [
            sys.executable, "-m", "streamlit", "run",
            str(app_file),
            "--server.port", str(port),
            "--server.address", "localhost",
            "--server.headless", "false"  # 改为false，让浏览器自动打开
        ]

        # 设置环境变量和工作目录
        env = os.environ.copy()
        # 确保新进程能找到项目根目录
        env['PYTHONPATH'] = str(current_dir)
        # 确保.env文件路径正确
        env['DOTENV_PATH'] = str(current_dir / '.env')

        # 在新进程中启动应用
        process = None
        try:
            if os.name == 'nt':
                # Windows下使用start命令在新窗口启动
                start_cmd = f'start "山西文旅助手 - {app_name}" /D "{current_dir}" {sys.executable} -m streamlit run "{app_file}" --server.port {port} --server.address localhost --server.headless false'
                os.system(start_cmd)
                process = None  # Windows下无法获取进程引用
            else:
                # Unix系统直接启动
                process = subprocess.Popen(
                    command,
                    env=env,
                    cwd=str(current_dir),  # 设置工作目录
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
        except Exception as e:
            st.error(f"启动命令执行失败: {str(e)}")
            return

        # 等待一秒让应用启动
        time.sleep(2)

        # 检查进程是否还在运行（仅限Unix系统）
        if process is not None:
            if process.poll() is None:
                # 应用正在运行
                pass
            else:
                # 如果进程已结束，显示错误信息
                stdout, stderr = process.communicate()
                st.error(f"❌ {app_name}启动失败")
                if stderr:
                    with st.expander("查看错误详情"):
                        st.code(stderr)

    except Exception as e:
        st.error(f"启动应用时发生错误: {str(e)}")
        with st.expander("错误详情"):
            st.code(str(e))


def check_environment():
    """检查环境状态"""
    from dotenv import load_dotenv
    load_dotenv()

    # Python版本
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    st.write(f"🐍 **Python版本**: {python_version}")

    # 依赖包检查
    dependencies = {
        "Streamlit": "streamlit",
        "Requests": "requests",
        "Scikit-learn": "sklearn",
        "NumPy": "numpy",
        "Pandas": "pandas"
    }

    st.write("\n📦 **依赖包状态**:")
    all_installed = True
    for name, package in dependencies.items():
        try:
            __import__(package)
            st.write(f"   ✅ {name}")
        except ImportError:
            st.write(f"   ❌ {name} - 未安装")
            all_installed = False

    # API配置
    st.write("\n🔑 **API配置**:")
    if os.getenv("DEEPSEEK_API_KEY"):
        st.write("   ✅ DeepSeek API密钥已配置")
    else:
        st.write("   ⚠️ DeepSeek API密钥未配置（在线版需要）")

    # 数据文件检查
    data_file = Path("data/shanxi_qa.json")
    st.write("\n📚 **数据文件**:")
    if data_file.exists():
        import json
        with open(data_file, 'r', encoding='utf-8') as f:
            qa_data = json.load(f)
        st.write(f"   ✅ 知识库文件存在 ({len(qa_data)} 条问答对)")
    else:
        st.write("   ⚠️ 知识库文件不存在")

    # 总体状态
    st.write("\n📊 **总体状态**:")
    if all_installed and data_file.exists():
        st.success("   ✅ 环境配置完整，可以正常运行")
    else:
        st.warning("   ⚠️ 环境配置不完整，请检查上述项目")


def main():
    """主函数"""
    render_launcher()

    # 页脚
    st.markdown("""
    <div style="text-align: center; margin-top: 4rem; padding: 2rem; color: #9ca3af; border-top: 1px solid #e5e7eb;">
        <p>🌄 山西文旅智能助手 v2.0 | RAG架构智能问答系统</p>
        <p style="font-size: 0.875rem; margin-top: 0.5rem;">
            为您的山西之旅提供智能向导服务
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()