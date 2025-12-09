# 配置文件
import os
from dotenv import load_dotenv

load_dotenv()

# 数据文件路径
QA_DATA_PATH = "data/shanxi_qa.json"

# 大模型配置
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

# DeepSeek API配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")


# 智能体配置
SIMILARITY_THRESHOLD = 0.5  # 相似度阈值
TOP_K_RESULTS = 3  # 返回最相似的几个结果

# 模型配置
MODEL_NAME = 'paraphrase-multilingual-MiniLM-L12-v2'

# API请求配置
API_TIMEOUT = 60  # API请求超时时间（秒）

# 代理配置（可选）
PROXY_URL = os.getenv("PROXY_URL", "")  # 代理服务器地址

# 缓存配置
CACHE_ENABLED = True  # 是否启用缓存
CACHE_DURATION = 3600  # 缓存持续时间（秒）
