import os
import importlib

def test_deepseek_key_not_hardcoded(monkeypatch):
    monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)
    from config import config as cfg
    importlib.reload(cfg)
    assert not cfg.DEEPSEEK_API_KEY
