import importlib

def test_v1_fallback_similarity(monkeypatch):
    from agents import v1_agent as v1
    class FailingModel:
        def __init__(self, *args, **kwargs):
            raise Exception("fail")
    monkeypatch.setattr(v1, "SentenceTransformer", FailingModel)
    qa_data = [{"question": "平遥古城有什么好玩的？", "answer": "平遥古城有古城墙等", "category": "景点"}]
    agent = v1.ShanxiTravelAgentV1(qa_data)
    assert agent.model is None
    assert agent.question_embeddings is None
    ans = agent.answer_question("平遥有什么景点？")
    assert isinstance(ans, str) and len(ans) > 0
