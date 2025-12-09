import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


class OfflineShanxiTravelAgent:
    """
    完全离线的山西文旅智能体 - 使用TF-IDF和余弦相似度
    """

    def __init__(self, qa_data):
        self.qa_data = qa_data
        self.questions = [item['question'] for item in qa_data]
        self.answers = [item['answer'] for item in qa_data]

        print("正在初始化离线智能体...")

        # 创建TF-IDF向量器
        self.vectorizer = TfidfVectorizer(
            tokenizer=self.simple_tokenizer,
            lowercase=True,
            max_features=1000
        )

        # 训练TF-IDF模型
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

        print(f"离线智能体初始化完成，已加载 {len(self.questions)} 个问答对")

    def simple_tokenizer(self, text):
        """简单的中文分词器（按字符分割）"""
        # 移除标点符号，按字符分割
        text = re.sub(r'[^\w\s]', ' ', text)
        return [char for char in text if char.strip()]

    def find_most_similar(self, user_question, top_k=3):
        """找到最相似的问题"""
        try:
            # 将用户问题转换为TF-IDF向量
            user_vector = self.vectorizer.transform([user_question])

            # 计算余弦相似度
            similarities = cosine_similarity(user_vector, self.question_vectors)

            # 获取最相似的top_k个问题
            top_indices = np.argsort(similarities[0])[-top_k:][::-1]

            results = []
            for idx in top_indices:
                results.append({
                    'question': self.questions[idx],
                    'answer': self.answers[idx],
                    'similarity': float(similarities[0][idx]),
                    'category': self.qa_data[idx].get('category', '未知')
                })
            return results
        except Exception as e:
            print(f"相似度计算错误: {e}")
            # 如果TF-IDF失败，使用简单的文本匹配
            return self.fallback_similarity(user_question, top_k)

    def fallback_similarity(self, user_question, top_k=3):
        """备用的简单文本相似度计算"""
        user_words = set(user_question.lower())
        results = []

        for i, question in enumerate(self.questions):
            question_words = set(question.lower())
            common_chars = len(user_words.intersection(question_words))
            total_chars = len(user_words.union(question_words))
            similarity = common_chars / total_chars if total_chars > 0 else 0

            results.append({
                'question': question,
                'answer': self.answers[i],
                'similarity': similarity,
                'category': self.qa_data[i].get('category', '未知')
            })

        # 按相似度排序并返回前top_k个
        results.sort(key=lambda x: x['similarity'], reverse=True)
        return results[:top_k]

    def answer_question(self, user_question, similarity_threshold=0.1):
        """回答用户问题"""
        if not self.qa_data:
            return "知识库为空，请先添加问答数据。"

        similar_qa = self.find_most_similar(user_question)
        best_match = similar_qa[0]

        print(f"用户问题: '{user_question}'")
        print(f"最相似问题: '{best_match['question']}' (相似度: {best_match['similarity']:.3f})")

        if best_match['similarity'] > similarity_threshold:
            return best_match['answer']
        else:
            sample_questions = [q['question'] for q in self.qa_data[:3]]
            suggestion_text = "；".join(sample_questions)
            return f"抱歉，我暂时无法准确回答这个问题。您可以尝试询问：{suggestion_text}"


def test_offline_agent():
    """测试离线智能体"""
    test_data = [
        {
            "question": "平遥古城有什么好玩的？",
            "answer": "测试回答：平遥古城有很多好玩的地方。",
            "category": "测试",
            "difficulty": "初级"
        }
    ]

    print("=== 测试离线智能体 ===")
    agent = OfflineShanxiTravelAgent(test_data)
    result = agent.answer_question("平遥有什么景点？")
    print("测试结果:", result)


if __name__ == "__main__":
    test_offline_agent()