import os
import sys

print("=== 诊断导入问题 ===")
print(f"当前工作目录: {os.getcwd()}")
print(f"Python 路径: {sys.executable}")

# 添加项目根目录到Python路径
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, current_dir)

print(f"添加到路径的目录: {current_dir}")
print(f"Python 路径列表: {sys.path}")

print("\n=== 检查目录结构 ===")
print(f"当前目录内容: {os.listdir(current_dir)}")

agents_dir = os.path.join(current_dir, 'agents')
if os.path.exists(agents_dir):
    print(f"agents 目录内容: {os.listdir(agents_dir)}")
else:
    print("❌ agents 目录不存在！")

utils_dir = os.path.join(current_dir, 'utils')
if os.path.exists(utils_dir):
    print(f"utils 目录内容: {os.listdir(utils_dir)}")
else:
    print("❌ utils 目录不存在！")

print("\n=== 尝试导入模块 ===")
try:
    import agents
    print("✅ agents 模块导入成功")
    print(f"agents 模块位置: {agents.__file__}")
except ImportError as e:
    print(f"❌ agents 模块导入失败: {e}")

try:
    from agents import v1_agent
    print("✅ agents.v1_agent 导入成功")
    print(f"v1_agent 模块位置: {v1_agent.__file__}")
except ImportError as e:
    print(f"❌ agents.v1_agent 导入失败: {e}")

try:
    from agents.v1_agent import ShanxiTravelAgentV1
    print("✅ ShanxiTravelAgentV1 类导入成功")
except ImportError as e:
    print(f"❌ ShanxiTravelAgentV1 类导入失败: {e}")

try:
    import utils.data_loader
    print("✅ utils.data_loader 导入成功")
except ImportError as e:
    print(f"❌ utils.data_loader 导入失败: {e}")