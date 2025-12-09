# 山西文旅智能助手 - RAG版

基于本地知识库和DeepSeek API的智能问答系统，专注于山西文旅信息导览。

## 🎯 项目概述

本项目是一个采用RAG（Retrieval-Augmented Generation）架构的智能问答系统，专门为山西旅游和文化信息提供智能导览服务。系统结合本地知识库快速检索和DeepSeek大语言模型的生成能力，为用户提供准确、及时的山西旅游相关信息。

### 核心特性

- **🏛️ 专业领域**：专注山西文旅，深度覆盖旅游景点、历史文化、特色美食等
- **🔍 智能检索**：本地知识库快速匹配，提供基础信息保障
- **🤖 AI增强**：DeepSeek API提供高质量生成回答，处理复杂问题
- **🔄 智能回退**：API失败时自动使用本地知识库，确保服务高可用
- **⚡ 快速响应**：缓存机制优化，减少重复请求延迟
- **🛡️ 安全可靠**：完善的错误处理和异常保护机制

## 📁 项目结构

```
shanxi_travel_agent/
├── agents/                    # 智能体模块
│   ├── __init__.py            # 智能体模块初始化
│   ├── offline_agent.py       # 离线智能体（TF-IDF算法）
│   └── v2_agent.py            # RAG智能体（本地+DeepSeek）
├── api/                       # API接口模块
│   └── deepseek_api.py        # DeepSeek API封装客户端
├── apps/                      # 应用入口
│   ├── online_app.py         # 🌐 在线版应用（DeepSeek API）
│   ├── offline_app.py        # 📚 离线版应用（本地知识库）
│   └── vue_integration.py    # Vue.js前端集成（可选）
├── launcher.py               # 🚀 Python启动器（图形化选择）
├── start_app.bat             # 🚀 Windows批处理启动器
├── config/                    # 配置管理
│   └── config.py             # 统一配置文件
├── data/                      # 数据存储
│   └── shanxi_qa.json        # 山西文旅问答知识库
├── utils/                     # 工具模块
│   ├── __init__.py           # 工具模块初始化
│   ├── data_loader.py        # 数据加载和管理工具
│   └── error_handler.py      # 统一错误处理工具
├── vue_app/                   # Vue.js前端文件（可选）
│   ├── index.html            # Vue应用入口页面
│   ├── app.js                # Vue应用主逻辑
│   ├── styles.css            # 样式文件
│   └── components.js         # Vue组件定义
├── tests/                     # 测试目录
│   └── [测试文件]
├── .env                       # 环境变量配置（需要创建）
├── .env.example              # 环境变量示例文件
├── .gitignore                # Git忽略文件配置
├── requirements.txt          # Python依赖包列表
└── README.md                 # 项目说明文档（本文件）
```

## 🚀 快速开始

### 环境要求

- Python 3.8+
- 稳定的网络连接（调用DeepSeek API需要）

### 安装步骤

1. **克隆项目**
   ```bash
   git clone [项目地址]
   cd shanxi_travel_agent
   ```

2. **创建虚拟环境**
   ```bash
   python -m venv venv

   Windows:
   venv\Scripts\activate

   Linux/Mac:
   source venv/bin/activate
   ```

3. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

4. **配置环境变量**

   复制环境变量示例文件：
   ```bash
   cp .env.example .env
   ```

   编辑 `.env` 文件，配置必要的API密钥：
   ```env
   # DeepSeek API配置（必需）
   DEEPSEEK_API_KEY=your_deepseek_api_key_here
   DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
   DEEPSEEK_MODEL=deepseek-chat

   # 可选配置
   PROXY_URL=http://127.0.0.1:7890  # 代理设置（如需要）
   ```

### 启动应用

#### 方法一：使用启动器（推荐）

**Windows用户：**
```bash
# 双击运行或命令行执行
start_app.bat
```

**Python启动器：**
```bash
streamlit run launcher.py --server.port 8505
```

启动器会显示图形界面，让您选择启动在线版或离线版。

#### 方法二：直接启动应用

**启动在线版：**
```bash
streamlit run apps/online_app.py --server.port 8503 --server.address 0.0.0.0
```

**启动离线版：**
```bash
streamlit run apps/offline_app.py --server.port 8504 --server.address 0.0.0.0
```

**访问地址：**
- 在线版：`http://localhost:8503`
- 离线版：`http://localhost:8504`
- 启动器：`http://localhost:8505`

## 🏗️ 系统架构

### RAG工作流程

```
用户提问
    ↓
本地知识库匹配 ─── 匹配成功 ───→ 返回本地答案
    ↓ 匹配失败
DeepSeek API调用
    ↓ 成功
返回AI生成答案
    ↓ 失败
离线智能体兜底 ───→ 返回本地最佳答案
```

### 核心组件

#### 1. RAG智能体 (`agents/v2_agent.py`)
- **本地检索**：关键词匹配本地知识库
- **API集成**：调用DeepSeek API生成高质量回答
- **智能回退**：API失败时自动使用离线智能体
- **缓存优化**：减少重复API调用

#### 2. 离线智能体 (`agents/offline_agent.py`)
- **TF-IDF算法**：文本向量化
- **余弦相似度**：计算问题相似性
- **完全离线**：无需网络连接

#### 3. API客户端 (`api/deepseek_api.py`)
- **统一接口**：封装DeepSeek API调用
- **错误处理**：完善的异常处理机制
- **响应解析**：兼容多种响应格式

## 📊 知识库管理

### 数据格式

知识库采用JSON格式，每个条目包含：

```json
{
  "question": "平遥古城有什么好玩的地方？",
  "answer": "平遥古城是中国保存最完整的明清古县城，主要景点包括：古城墙、日升昌票号、县衙、文庙、城隍庙等。古城墙是中国现存最完整的古城墙之一，可以徒步环绕；日升昌票号被誉为中国银行业的鼻祖。",
  "category": "景点介绍",
  "difficulty": "初级"
}
```

### 添加新知识

```python
from utils.data_loader import add_new_qa

# 添加新的问答条目
add_new_qa(
    file_path="data/shanxi_qa.json",
    question="云冈石窟什么时候建造的？",
    answer="云冈石窟始建于北魏文成帝和平年间（公元460-465年），主要工程完成于太和十八年（公元494年），历时30多年。整个石窟群现存洞窟254个，大小石像51000余尊。",
    category="历史文化",
    difficulty="中级"
)
```

### 知识库分类

当前知识库覆盖以下分类：
- **景点介绍**：山西著名景点信息
- **历史文化**：山西历史文化背景
- **特色美食**：山西地方美食介绍
- **交通指南**：旅游交通信息
- **住宿推荐**：住宿相关信息
- **门票价格**：景点门票信息

## 🔧 配置说明

### 核心配置项 (`config/config.py`)

```python
# API配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

# 系统配置
API_TIMEOUT = 60                    # API请求超时时间（秒）
CACHE_ENABLED = True               # 是否启用缓存
CACHE_DURATION = 3600             # 缓存持续时间（秒）

# 智能体配置
SIMILARITY_THRESHOLD = 0.5         # 相似度阈值
TOP_K_RESULTS = 3                  # 返回最相似的结果数量
```

### 环境变量说明

| 变量名 | 必需 | 说明 | 示例值 |
|--------|------|------|--------|
| `DEEPSEEK_API_KEY` | ✅ | DeepSeek API密钥 | `sk-xxxxxxxxxx` |
| `DEEPSEEK_BASE_URL` | ❌ | DeepSeek API地址 | `https://api.deepseek.com/v1` |
| `DEEPSEEK_MODEL` | ❌ | 使用的模型名称 | `deepseek-chat` |
| `PROXY_URL` | ❌ | 代理服务器地址 | `http://127.0.0.1:7890` |

## 🎮 使用指南

### Web界面操作

1. **访问系统**：打开浏览器访问 `http://localhost:8503`
2. **输入问题**：在聊天框中输入山西旅游相关问题
3. **查看回答**：系统会返回智能生成的回答
4. **历史对话**：所有对话记录会保留在侧边栏

### 示例问题

- **景点类**：
  - "平遥古城有什么特色？"
  - "云冈石窟的艺术价值是什么？"
  - "五台山是佛教圣地吗？"

- **美食类**：
  - "山西有什么特色面食？"
  - "太原有什么好吃的？"

- **文化类**：
  - "晋商文化有什么特点？"
  - "山西的历史名人有哪些？"

## 🛠️ 开发指南

### 自定义智能体

```python
from agents.v2_agent import ShanxiTravelAgentV2
from utils.data_loader import load_qa_data

# 加载知识库
qa_data = load_qa_data("data/shanxi_qa.json")

# 创建智能体
agent = ShanxiTravelAgentV2(qa_data)

# 设置AI模型偏好
agent.set_ai_model_preference(use_deepseek=True, use_openai=False)

# 问答测试
response = agent.answer_question_with_network("山西有什么特产？")
print(response)
```

### 扩展API功能

```python
from api.deepseek_api import DeepSeekAPI

# 创建API客户端
client = DeepSeekAPI()

# 简单对话
response = client.simple_chat(
    prompt="介绍一下山西的历史",
    system_message="你是一个专业的山西旅游向导"
)
print(response)

# 完整API调用
messages = [
    {"role": "system", "content": "你是山西旅游专家"},
    {"role": "user", "content": "推荐一条山西旅游路线"}
]
full_response = client.chat_completion(messages)
text_response = client.get_response_text(full_response)
```

### 错误处理

系统提供完善的错误处理机制：

```python
from utils.error_handler import (
    create_api_error,
    create_network_error,
    create_config_error
)

try:
    # API调用代码
    pass
except Exception as e:
    # 自定义错误处理
    error = create_api_error(f"API调用失败: {str(e)}")
    print(error.message)
```

## 🐛 故障排除

### 常见问题

1. **DeepSeek API调用失败**
   - 检查API密钥是否正确配置
   - 验证网络连接是否正常
   - 确认API服务是否可用

2. **本地知识库匹配不准确**
   - 更新和扩充知识库内容
   - 调整相似度阈值参数
   - 优化问题的关键词

3. **系统启动失败**
   - 检查Python版本是否符合要求
   - 确认所有依赖包是否安装成功
   - 检查端口是否被占用

4. **响应速度慢**
   - 启用缓存机制
   - 调整API超时时间
   - 优化知识库大小

### 调试模式

启用详细日志输出：

```python
import logging

# 设置日志级别
logging.basicConfig(level=logging.DEBUG)

# 智能体调用会输出详细过程
agent = ShanxiTravelAgentV2(qa_data)
response = agent.answer_question_with_network("测试问题")
```

## 📈 性能优化

### 缓存策略

- **问答缓存**：相同问题直接返回缓存结果
- **API响应缓存**：减少重复API调用
- **配置可调**：缓存时间可根据需求调整

### 知识库优化

- **数据质量**：确保问答对准确性和完整性
- **分类管理**：按类别组织知识库便于维护
- **定期更新**：保持信息时效性

## 🚀 部署方案

### 本地部署

```bash
# 直接启动
streamlit run apps/main_app.py --server.port 8503
```

### Docker部署

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8503

CMD ["streamlit", "run", "apps/main_app.py", "--server.port=8503", "--server.address=0.0.0.0"]
```

### 云服务部署

支持部署到以下平台：
- **Streamlit Cloud**
- **Heroku**
- **AWS/阿里云**
- **Vercel**

## 🔐 安全注意事项

1. **API密钥安全**
   - 不要将API密钥提交到代码仓库
   - 使用环境变量管理敏感信息
   - 定期轮换API密钥

2. **数据保护**
   - 用户对话数据本地存储
   - 不记录敏感个人信息
   - 定期清理过期缓存

## 📝 更新日志

### v2.0.0 (2024-12)
- ✨ 全新的RAG架构设计
- 🔧 集成DeepSeek API
- 🗑️ 移除网络搜索功能
- 📦 优化项目结构和依赖
- 🛠️ 简化配置管理
- 📚 完善文档和示例

### v1.0.0
- 🎉 初始版本发布
- 📚 基础离线问答功能
- 🔍 TF-IDF相似度匹配

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进项目！

### 开发流程

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 代码规范

- 遵循PEP 8编码规范
- 添加必要的注释和文档
- 保持代码简洁和可读性

## 📄 许可证

本项目仅供学习和研究使用。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 📧 Email: [your-email@example.com]
- 🐛 Issues: [GitHub Issues页面]

---

**⭐ 如果这个项目对您有帮助，请给个Star支持一下！**