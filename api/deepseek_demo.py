"""
DeepSeek API演示示例
展示DeepSeek API的主要使用场景和功能
"""

import os
import sys

# 添加项目根目录到Python路径
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, current_dir)

from api.deepseek_api import DeepSeekAPI, DeepSeekAPIError


def demo_simple_chat():
    """演示简单聊天功能"""
    print("=== 演示1: 简单聊天功能 ===")
    
    try:
        client = DeepSeekAPI()
        
        # 基础对话
        response = client.simple_chat("你好，请介绍一下DeepSeek模型的特点")
        print(f"DeepSeek回复: {response}")
        
        # 带系统消息的对话
        system_msg = "你是一个专业的AI助手，请用中文回答所有问题。"
        response = client.simple_chat("什么是机器学习？", system_msg)
        print(f"带系统消息的回复: {response}")
        
    except DeepSeekAPIError as e:
        print(f"API调用失败: {e.message}")


def demo_complete_api():
    """演示完整API调用功能"""
    print("\n=== 演示2: 完整API调用 ===")
    
    try:
        client = DeepSeekAPI()
        
        # 构建完整的消息列表
        messages = [
            {"role": "system", "content": "你是一个专业的山西旅游助手。"},
            {"role": "user", "content": "请推荐几个山西必去的旅游景点"}
        ]
        
        # 调用完整API
        response = client.chat_completion(
            messages=messages,
            max_tokens=800,
            temperature=0.7
        )
        
        # 提取回复文本
        text_response = client.get_response_text(response)
        print(f"完整API回复: {text_response}")
        
        # 显示使用情况
        usage_info = client.get_usage_info(response)
        print(f"Token使用情况: {usage_info}")
        
    except DeepSeekAPIError as e:
        print(f"API调用失败: {e.message}")


def demo_error_handling():
    """演示错误处理功能"""
    print("\n=== 演示3: 错误处理演示 ===")
    
    # 测试无效API密钥
    try:
        client = DeepSeekAPI(api_key="invalid_key")
        response = client.simple_chat("测试消息")
        print(f"回复: {response}")
    except DeepSeekAPIError as e:
        print(f"预期错误: {e.message}")
    
    # 测试空消息
    try:
        client = DeepSeekAPI()
        response = client.chat_completion(messages=[])
    except DeepSeekAPIError as e:
        print(f"空消息错误: {e.message}")


def demo_shanxi_travel_scenario():
    """演示山西旅游场景应用"""
    print("\n=== 演示4: 山西旅游场景 ===")
    
    try:
        client = DeepSeekAPI()
        
        # 山西旅游相关问题
        questions = [
            "山西有哪些著名的古建筑？",
            "太原有什么特色美食？", 
            "平遥古城的历史背景是什么？",
            "山西的气候特点如何？适合什么季节旅游？"
        ]
        
        system_msg = """你是一个专业的山西旅游专家，请用中文详细回答关于山西旅游的问题。
        回答要准确、实用，包含具体景点、美食、交通等信息。"""
        
        for i, question in enumerate(questions, 1):
            print(f"\n问题{i}: {question}")
            response = client.simple_chat(question, system_msg)
            print(f"回答: {response}")
            print("-" * 50)
            
    except DeepSeekAPIError as e:
        print(f"API调用失败: {e.message}")


def main():
    """主演示函数"""
    print("DeepSeek API演示程序")
    print("=" * 60)
    
    # 检查API密钥配置
    api_key = os.getenv("DEEPSEEK_API_KEY", "sk-0448f0e74ca943c5858cea7bb0687292")
    if api_key == "sk-0448f0e74ca943c5858cea7bb0687292":
        print("警告: 使用默认API密钥，请确保密钥有效")
    else:
        print("使用配置的API密钥")
    
    # 运行演示
    demo_simple_chat()
    demo_complete_api()
    demo_error_handling()
    demo_shanxi_travel_scenario()
    
    print("\n演示完成！")


if __name__ == "__main__":
    main()