# -*- coding: utf-8 -*-
"""
码云分支管理初始化脚本
帮助团队成员快速创建和管理分支
"""

import subprocess
import sys
import os

TEAM_MEMBERS = {
    'zhangsan': '张三',
    'lisi': '李四',
    'wangwu': '王五',
    'zhaoliu': '赵六'
}

MODULE_MAPPING = {
    'zhangsan': 'online-app',
    'lisi': 'offline-app',
    'wangwu': 'launcher',
    'zhaoliu': 'core-api'
}

def run_git_command(cmd, check=True):
    """执行Git命令"""
    print(f"执行: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if check and result.returncode != 0:
        print(f"错误: {result.stderr}")
        return False
    return True

def setup_initial_branches():
    """设置初始分支结构"""
    print("=" * 60)
    print("初始化码云分支结构")
    print("=" * 60)

    # 1. 创建develop分支
    print("\n[1/2] 创建develop分支...")
    run_git_command("git checkout -b develop")
    run_git_command("git push -u origin develop")

    # 2. 切换回main
    run_git_command("git checkout main")

    print("\n✅ 初始分支创建完成！")

def create_personal_branch(username):
    """创建个人分支"""
    if username not in TEAM_MEMBERS:
        print(f"错误: 用户名 {username} 不在团队列表中")
        print(f"可选用户: {', '.join(TEAM_MEMBERS.keys())}")
        return False

    # 获取中文名和模块
    chinese_name = TEAM_MEMBERS[username]
    module = MODULE_MAPPING[username]
    branch_name = f"feature/{username}-{module}"

    print(f"\n为 {chinese_name}({username}) 创建分支...")
    print(f"负责模块: {module}")
    print(f"分支名称: {branch_name}")

    # 确保在main分支
    run_git_command("git checkout main")

    # 从最新代码创建分支
    run_git_command("git pull origin main")
    run_git_command(f"git checkout -b {branch_name}")

    # 推送到远程
    run_git_command(f"git push -u origin {branch_name}")

    print(f"\n✅ 分支 {branch_name} 创建成功！")
    print(f"\n后续工作流：")
    print(f"1. 切换到分支: git checkout {branch_name}")
    print(f"2. 开发完成后提交: git push origin {branch_name}")
    print(f"3. 在码云创建PR合并到develop分支")

    return True

def sync_branches():
    """同步所有远程分支"""
    print("\n同步远程分支...")
    run_git_command("git fetch origin")
    run_git_command("git remote prune origin")
    print("✅ 分支同步完成！")

def show_branch_status():
    """显示分支状态"""
    print("\n当前分支状态：")
    run_git_command("git branch -a")

    print("\n最近提交：")
    run_git_command("git log --oneline -5")

def create_gitignore():
    """创建.gitignore文件"""
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
.env
.venv
env/
venv/
ENV/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# Testing
.pytest_cache/
.coverage
htmlcov/

# Environment variables
.env
.env.local
.env.production

# Logs
*.log
logs/

# API Keys and secrets
config/secrets.py
secrets.json

# OS
.DS_Store
Thumbs.db

# Project specific
test_reports/
temp/
*.tmp
"""

    with open('.gitignore', 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    print("✅ .gitignore 文件已创建！")

def main():
    """主函数"""
    print("=" * 60)
    print("山西文旅智能助手 - 码云分支管理工具")
    print("=" * 60)

    if len(sys.argv) < 2:
        print("\n使用方法：")
        print("1. 初始化仓库: python setup_gitee_branches.py init")
        print("2. 创建个人分支: python setup_gitee_branches.py create <username>")
        print("3. 同步分支: python setup_gitee_branches.py sync")
        print("4. 查看状态: python setup_gitee_branches.py status")
        print("\n用户列表：")
        for user, name in TEAM_MEMBERS.items():
            print(f"  {user}: {name}")
        return

    command = sys.argv[1]

    # 创建.gitignore
    if not os.path.exists('.gitignore'):
        create_gitignore()

    if command == 'init':
        setup_initial_branches()
    elif command == 'create':
        if len(sys.argv) < 3:
            print("错误: 请提供用户名")
            print("使用方法: python setup_gitee_branches.py create <username>")
            return
        username = sys.argv[2]
        create_personal_branch(username)
    elif command == 'sync':
        sync_branches()
    elif command == 'status':
        show_branch_status()
    else:
        print(f"错误: 未知命令 {command}")

if __name__ == "__main__":
    main()