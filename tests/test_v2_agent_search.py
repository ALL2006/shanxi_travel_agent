import importlib

def test_search_mock_when_no_key(monkeypatch):
    from config import config as cfg
    monkeypatch.setenv("SEARCH_API_KEY", "")
    importlib.reload(cfg)
    from agents.v2_agent import ShanxiTravelAgentV2
    agent = ShanxiTravelAgentV2(qa_data=[])
    agent.toggle_network_access(True)
    results = agent.search_web("太原天气")
    assert isinstance(results, list) and len(results) >= 1

def test_real_search_calls_get_with_params(monkeypatch):
    from config import config as cfg
    monkeypatch.setenv("SEARCH_API_KEY", "key")
    monkeypatch.setenv("SEARCH_ENGINE", "engine")
    importlib.reload(cfg)
    from agents import v2_agent as v2
    class DummyAgent(v2.ShanxiTravelAgentV2):
        def _make_request(self, url, headers=None, data=None, method='GET', params=None):
            assert method == 'GET'
            assert params and params.get('q')
            return {"items": [{"title": "t", "snippet": "s", "link": "u"}]}
    agent = DummyAgent(qa_data=[])
    agent.toggle_network_access(True)
    results = agent._real_search("太原天气")
    assert isinstance(results, list) and len(results) == 1
