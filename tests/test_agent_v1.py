import sys
import os

# 添加项目根目录到Python路径
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, current_dir)

# 现在可以导入模块了
from utils.data_loader import load_qa_data
from agents.v1_agent import ShanxiTravelAgentV1


def main():
    print("=== 山西文旅智能体V1.0测试 ===")

    # 加载数据
    qa_data = load_qa_data("data/shanxi_qa.json")

    if not qa_data:
        print("没有加载到数据，请检查数据文件")
        return

    print(f"成功加载 {len(qa_data)} 条问答数据")

    # 初始化智能体
    print("正在初始化智能体...")
    agent = ShanxiTravelAgentV1(qa_data)

    # 测试问答
    test_questions = [
        "平遥古城有什么好玩的？",
        "什么时候去五台山最合适？",
        "山西有什么好吃的？",
        "从太原怎么去平遥？",
        "云冈石窟的历史？"
    ]

    print("\n开始测试问答...")
    for i, question in enumerate(test_questions, 1):
        print(f"\n{'=' * 50}")
        print(f"测试 {i}: {question}")
        print(f"{'=' * 50}")

        answer = agent.answer_question(question)
        print(f"智能体回答: {answer}")

    print(f"\n{'=' * 50}")
    print("测试完成！")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()