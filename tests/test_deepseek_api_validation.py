import importlib

def test_deepseek_api_raises_on_missing_key(monkeypatch):
    monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)
    from api import deepseek_api as ds
    importlib.reload(ds)
    from utils.error_handler import EnhancedError
    try:
        ds.DeepSeekAPI()
        raised = False
    except EnhancedError:
        raised = True
    assert raised

def test_deepseek_api_init_with_fake_key(monkeypatch):
    from api import deepseek_api as ds
    client = ds.DeepSeekAPI(api_key="sk_fake")
    assert client.api_key == "sk_fake"
