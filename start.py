# -*- coding: utf-8 -*-
"""
山西文旅智能助手 - 统一启动入口
提供在线版和离线版应用的快速启动功能
"""

import sys
import os
import subprocess
import platform
from pathlib import Path
from datetime import datetime

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 8):
        print(f"[ERROR] Python版本过低: {sys.version}")
        print("请安装Python 3.8或更高版本")
        return False
    print(f"[INFO] Python版本: {sys.version}")
    return True

def check_dependencies():
    """检查依赖包"""
    required_packages = ['streamlit', 'requests', 'sklearn', 'numpy', 'pandas']
    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print(f"[WARNING] 缺少依赖包: {', '.join(missing_packages)}")
        print("正在安装依赖...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("[SUCCESS] 依赖安装完成")
    else:
        print("[SUCCESS] 所有依赖包已安装")

    return True

def check_env_file():
    """检查.env文件"""
    env_file = Path('.env')
    env_example = Path('.env.example')

    if not env_file.exists():
        if env_example.exists():
            print("[WARNING] .env文件不存在，正在从.env.example创建...")
            import shutil
            shutil.copy(env_example, env_file)
            print("[INFO] 已创建.env文件")
            print("[IMPORTANT] 请编辑.env文件并添加您的DeepSeek API密钥")
            return False
        else:
            print("[ERROR] .env和.env.example文件都不存在")
            return False
    else:
        # 检查API密钥是否配置
        from dotenv import load_dotenv
        load_dotenv()

        if not os.getenv('DEEPSEEK_API_KEY'):
            print("[WARNING] 未配置DeepSeek API密钥")
            print("[INFO] 在线版功能将受限，请编辑.env文件添加API密钥")
        else:
            print("[SUCCESS] DeepSeek API密钥已配置")

    return True

def check_data_file():
    """检查数据文件"""
    data_file = Path('data/shanxi_qa.json')
    if data_file.exists():
        print(f"[SUCCESS] 知识库文件存在: {data_file}")
        return True
    else:
        print(f"[WARNING] 知识库文件不存在: {data_file}")
        print("[INFO] 离线版功能将受限")
        return False

def launch_app(app_type='launcher'):
    """启动应用"""
    try:
        # 获取当前脚本目录
        current_dir = Path(__file__).parent

        if app_type == 'launcher':
            app_file = current_dir / 'launcher.py'
            port = 8505
            name = '启动器'
        elif app_type == 'online':
            app_file = current_dir / 'apps' / 'online_app_standalone.py'
            port = 8503
            name = '在线版'
        elif app_type == 'offline':
            app_file = current_dir / 'apps' / 'offline_app.py'
            port = 8504
            name = '离线版'
        else:
            print(f"[ERROR] 未知的应用类型: {app_type}")
            return False

        if not app_file.exists():
            print(f"[ERROR] 应用文件不存在: {app_file}")
            return False

        print(f"\n[INFO] 正在启动{name}...")
        print(f"[INFO] 访问地址: http://localhost:{port}")

        # 设置环境变量
        env = os.environ.copy()
        env['STREAMLIT_SERVER_ADDRESS'] = 'localhost'
        env['STREAMLIT_SERVER_PORT'] = str(port)

        # 启动Streamlit应用
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run',
            str(app_file),
            '--server.port', str(port),
            '--server.address', 'localhost',
            '--server.headless', 'false'
        ], env=env)

        return True

    except KeyboardInterrupt:
        print("\n[INFO] 应用已停止")
        return True
    except Exception as e:
        print(f"[ERROR] 启动失败: {str(e)}")
        return False

def main():
    """主函数"""
    print("=" * 60)
    print("           山西文旅智能助手 v2.0")
    print("        RAG架构智能问答系统")
    print("=" * 60)
    print(f"\n启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"操作系统: {platform.system()} {platform.release()}")
    print(f"Python版本: {sys.version.split()[0]}")

    # 环境检查
    print("\n" + "-" * 40)
    print("环境检查")
    print("-" * 40)

    if not check_python_version():
        sys.exit(1)

    check_dependencies()
    env_ok = check_env_file()
    data_ok = check_data_file()

    # 选择启动模式
    print("\n" + "-" * 40)
    print("选择启动模式")
    print("-" * 40)

    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
    else:
        print("\n1. 启动器 - 选择在线版或离线版")
        print("2. 在线版 - 直接启动在线版应用")
        print("3. 离线版 - 直接启动离线版应用")

        try:
            choice = input("\n请输入选项 (1-3): ").strip()
            mode_map = {
                '1': 'launcher',
                '2': 'online',
                '3': 'offline',
                'launcher': 'launcher',
                'online': 'online',
                'offline': 'offline'
            }
            mode = mode_map.get(choice, 'launcher')
        except (KeyboardInterrupt, EOFError):
            print("\n[INFO] 用户取消操作")
            sys.exit(0)

    # 启动应用
    print("\n" + "-" * 40)
    print(f"启动模式: {mode}")
    print("-" * 40)

    success = launch_app(mode)

    if success:
        print("\n[SUCCESS] 应用已成功退出")
    else:
        print("\n[ERROR] 应用启动失败")
        sys.exit(1)

if __name__ == "__main__":
    main()