import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json


class ShanxiTravelAgentV1:
    """
    山西文旅智能体版本1.0 - 基于相似度检索
    """

    def __init__(self, qa_data):
        self.qa_data = qa_data

        try:
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
        except Exception:
            self.model = None

        # 预计算所有问题的嵌入向量
        self.questions = [item['question'] for item in qa_data]

        if self.model:
            self.question_embeddings = self.model.encode(self.questions)
        else:
            self.question_embeddings = None

        print(f"智能体V1.0初始化完成，已加载 {len(self.questions)} 个问答对")

    def simple_text_similarity(self, text1, text2):
        """
        简单的文本相似度计算（基于共同词汇）
        """
        # 将文本转换为小写并分词
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())

        if not words1 or not words2:
            return 0.0

        # 计算Jaccard相似度
        intersection = len(words1.intersection(words2))
        union = len(words1.union(words2))

        return intersection / union if union > 0 else 0.0

    def find_most_similar(self, user_question, top_k=3):
        """
        找到与用户问题最相似的问题
        """
        if self.model and self.question_embeddings is not None:
            # 使用模型计算相似度
            user_embedding = self.model.encode([user_question])
            similarities = cosine_similarity(user_embedding, self.question_embeddings)
            top_indices = np.argsort(similarities[0])[-top_k:][::-1]
        else:
            # 使用简单文本匹配
            similarities = []
            for i, question in enumerate(self.questions):
                similarity = self.simple_text_similarity(user_question, question)
                similarities.append(similarity)
            top_indices = np.argsort(similarities)[-top_k:][::-1]
            similarities = [np.array(similarities)]  # 转换为类似cosine_similarity的输出格式

        results = []
        for idx in top_indices:
            similarity_score = similarities[0][idx] if self.model else similarities[idx]
            results.append({
                'question': self.questions[idx],
                'answer': self.qa_data[idx]['answer'],
                'similarity': float(similarity_score),
                'category': self.qa_data[idx].get('category', '未知')
            })
        return results

    def answer_question(self, user_question, similarity_threshold=0.3):
        """
        回答用户问题
        """
        if not self.qa_data:
            return "知识库为空，请先添加问答数据。"

        similar_qa = self.find_most_similar(user_question)
        best_match = similar_qa[0]

        print(f"用户问题: '{user_question}'")
        print(f"最相似问题: '{best_match['question']}' (相似度: {best_match['similarity']:.3f})")

        if best_match['similarity'] > similarity_threshold:
            return best_match['answer']
        else:
            # 提供一些建议问题
            sample_questions = [q['question'] for q in self.qa_data[:3]]
            suggestion_text = "；".join(sample_questions)
            return f"抱歉，我暂时无法准确回答这个问题。您可以尝试询问：{suggestion_text}"


def test_v1_agent():
    """测试V1.0智能体"""
    # 测试数据
    test_data = [
        {
            "question": "平遥古城有什么好玩的？",
            "answer": "测试回答：平遥古城有很多好玩的地方，包括古城墙、日升昌票号等。",
            "category": "测试",
            "difficulty": "初级"
        }
    ]

    print("=== 测试V1.0智能体 ===")
    agent = ShanxiTravelAgentV1(test_data)
    result = agent.answer_question("平遥有什么景点？")
    print("测试结果:", result)


if __name__ == "__main__":
    test_v1_agent()
