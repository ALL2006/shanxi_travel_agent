import requests
import json
import time
from typing import List, Dict, Optional
from config.config import (
    OPENAI_API_KEY, OPENAI_BASE_URL, API_TIMEOUT,
    PROXY_URL, CACHE_ENABLED, CACHE_DURATION,
    DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL
)
from api.deepseek_api import DeepSeekAPI, DeepSeekAPIError
from agents.offline_agent import OfflineShanxiTravelAgent
from utils.error_handler import error_handler, create_agent_error, create_network_error, create_api_error, create_config_error


class ShanxiTravelAgentV2:
    """
    山西文旅智能体版本2.0 - RAG架构：本地知识库 + DeepSeek API
    """

    def __init__(self, qa_data=None):
        self.qa_data = qa_data or []
        self.api_timeout = API_TIMEOUT
        self.cache = {}
        self.cache_enabled = CACHE_ENABLED
        
        # 设置代理
        self.proxies = {
            'http': PROXY_URL,
            'https': PROXY_URL
        } if PROXY_URL else None
        
        # 初始化AI模型选择
        self.use_deepseek = True  # 默认使用DeepSeek
        self.use_openai = False   # 默认不使用OpenAI
        
        # 初始化DeepSeek API客户端
        self.deepseek_client = None
        self._init_deepseek_client()

        # 离线回退智能体
        self.offline_fallback = OfflineShanxiTravelAgent(self.qa_data) if self.qa_data else None

        print(f"智能体V2.0初始化完成，RAG架构：本地知识库 + DeepSeek API")

    def _init_deepseek_client(self):
        """初始化DeepSeek API客户端"""
        try:
            if DEEPSEEK_API_KEY and DEEPSEEK_API_KEY.strip():
                self.deepseek_client = DeepSeekAPI(
                    api_key=DEEPSEEK_API_KEY,
                    base_url=DEEPSEEK_BASE_URL,
                    model=DEEPSEEK_MODEL
                )
                print("DeepSeek API客户端初始化成功")
            else:
                print("未配置有效的DeepSeek API密钥")
                self.deepseek_client = None
                return
        except Exception as e:
            print(f"DeepSeek API客户端初始化失败: {str(e)}")
            self.deepseek_client = None
            return

    def call_deepseek_api(self, prompt: str, system_message: str = None) -> Optional[str]:
        """调用DeepSeek API"""
        if not self.deepseek_client:
            print("DeepSeek客户端未初始化，检查API密钥配置")
            return None

        cache_key = f"deepseek_{hash(prompt + (system_message or ''))}"
        cached_result = self._get_cached_result(cache_key)
        if cached_result:
            print("使用缓存DeepSeek结果")
            return cached_result

        try:
            # 创建消息列表并直接调用chat_completion方法
            messages = []
            if system_message:
                messages.append({'role': 'system', 'content': system_message})
            messages.append({'role': 'user', 'content': prompt})
            
            print(f"调用DeepSeek API，消息长度: {len(prompt)}")
            
            # 直接调用完整接口并提取文本
            full_response = self.deepseek_client.chat_completion(messages)
            response_text = self.deepseek_client.get_response_text(full_response)
            
            if response_text and response_text.strip():
                print(f"DeepSeek API调用成功，回答长度: {len(response_text)}")
                self._set_cache_result(cache_key, response_text)
                return response_text
            else:
                print("DeepSeek API返回空内容")
                return None
        except Exception as e:
            print(f"DeepSeek API调用异常: {str(e)}")
            return None

    def _make_request(self, url: str, headers: Dict = None, data: Dict = None, method: str = 'GET', params: Dict = None) -> Optional[Dict]:
        """通用的网络请求方法"""
        if not self.enable_network:
            return None

        try:
            headers = headers or {}
            
            # 添加默认超时设置
            timeout = (self.network_timeout, self.network_timeout)
            
            if method.upper() == 'GET':
                response = requests.get(
                    url,
                    headers=headers,
                    params=params,
                    timeout=timeout,
                    proxies=self.proxies
                )
            else:
                response = requests.post(
                    url,
                    headers=headers,
                    json=data,
                    timeout=timeout,
                    proxies=self.proxies
                )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"网络请求失败: {response.status_code} - {response.text}")
                
                # 根据状态码分类错误
                if response.status_code >= 500:
                    raise create_network_error(
                        f"服务器错误: {response.status_code}",
                        details={
                            "url": url,
                            "status_code": response.status_code,
                            "response_text": response.text[:500]
                        }
                    )
                elif response.status_code >= 400:
                    raise create_network_error(
                        f"客户端错误: {response.status_code}",
                        details={
                            "url": url,
                            "status_code": response.status_code,
                            "response_text": response.text[:500]
                        }
                    )
                else:
                    raise create_network_error(
                        f"网络请求失败: {response.status_code}",
                        details={
                            "url": url,
                            "status_code": response.status_code,
                            "response_text": response.text[:500]
                        }
                    )
                
        except requests.exceptions.Timeout:
            raise create_network_error(
                "网络请求超时",
                details={"url": url, "timeout": self.network_timeout}
            )
        except requests.exceptions.ConnectionError:
            raise create_network_error(
                "网络连接错误",
                details={"url": url}
            )
        except Exception as e:
            raise create_network_error(
                f"网络请求异常: {str(e)}",
                original_error=e,
                details={"url": url}
            )

    def _get_cached_result(self, key: str) -> Optional[Dict]:
        """获取缓存结果"""
        if not self.cache_enabled:
            return None
            
        if key in self.cache:
            cached_data = self.cache[key]
            # 检查缓存是否过期
            if time.time() - cached_data['timestamp'] < CACHE_DURATION:
                return cached_data['data']
            else:
                del self.cache[key]
        return None

    def _set_cache_result(self, key: str, data: Dict):
        """设置缓存结果"""
        if self.cache_enabled:
            self.cache[key] = {
                'data': data,
                'timestamp': time.time()
            }

  
    def call_openai_api(self, prompt: str) -> Optional[str]:
        """调用OpenAI API"""
        if not OPENAI_API_KEY or OPENAI_API_KEY == "你的API密钥":
            print("未配置OpenAI API密钥")
            return None

        cache_key = f"openai_{hash(prompt)}"
        cached_result = self._get_cached_result(cache_key)
        if cached_result:
            print("使用缓存OpenAI结果")
            return cached_result

        headers = {
            'Authorization': f'Bearer {OPENAI_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': 'gpt-3.5-turbo',
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': 500,
            'temperature': 0.7
        }

        result = self._make_request(
            f"{OPENAI_BASE_URL}/chat/completions",
            headers=headers,
            data=data,
            method='POST'
        )

        if result and 'choices' in result:
            response_text = result['choices'][0]['message']['content']
            self._set_cache_result(cache_key, response_text)
            return response_text
        
        return None

    def get_weather_info(self, location: str) -> Optional[Dict]:
        """获取天气信息（示例网络API调用）"""
        # 这里可以集成天气API
        # 示例：返回模拟天气数据
        return {
            'location': location,
            'temperature': '25°C',
            'weather': '晴朗',
            'humidity': '60%',
            'source': '模拟天气API'
        }

    def answer_question(self, user_question: str, similarity_threshold: float = 0.3) -> str:
        """智能问答接口 - 兼容V1智能体接口"""
        return self.answer_question_with_network(user_question)

    def answer_question_with_network(self, user_question: str) -> str:
        """RAG智能问答：本地知识库 + DeepSeek API"""
        print(f"\n========= 新的问题处理开始 =========")
        print(f"用户问题: '{user_question}'")
        print(f"DeepSeek客户端状态: {'已初始化' if self.deepseek_client else '未初始化'}")

        # 1. 首先尝试使用本地知识库
        if self.qa_data:
            # 简单的关键词匹配（实际应该使用更复杂的相似度算法）
            for item in self.qa_data:
                if any(keyword in user_question for keyword in item['question'].split()[:3]):
                    print("从本地知识库找到答案")
                    return item['answer']

        # 2. 优先使用DeepSeek API
        if self.use_deepseek and self.deepseek_client:
            print("开始尝试调用DeepSeek API...")
            system_message = "你是一个专业的山西旅游助手，请用中文回答关于山西旅游的问题。"

            print("正在调用DeepSeek API...")
            deepseek_response = self.call_deepseek_api(user_question, system_message)

            if deepseek_response and deepseek_response.strip():
                print(f"DeepSeek API调用成功! 获得响应长度: {len(deepseek_response)} 字符")
                print(f"DeepSeek响应内容: {deepseek_response[:100]}..." if len(deepseek_response) > 100 else f"DeepSeek响应内容: {deepseek_response}")
                return deepseek_response
            else:
                print("DeepSeek API未返回有效响应或响应为空")
                if self.offline_fallback:
                    print("使用离线智能体回退生成回答")
                    return self.offline_fallback.answer_question(user_question)

        # 3. 如果DeepSeek不可用且配置了OpenAI，尝试OpenAI API
        if self.use_openai and OPENAI_API_KEY and OPENAI_API_KEY != "你的API密钥":
            print("尝试使用OpenAI API...")
            print("正在调用OpenAI API...")
            openai_response = self.call_openai_api(user_question)

            if openai_response and openai_response.strip():
                print(f"OpenAI API调用成功! 获得响应长度: {len(openai_response)} 字符")
                return openai_response
            else:
                print("OpenAI API未返回有效响应或响应为空")

        # 4. 如果所有API都失败，使用离线智能体回退
        print("所有API都失败，使用离线智能体回退")
        print("========= 问题处理结束 =========")
        if self.offline_fallback:
            return self.offline_fallback.answer_question(user_question)
        return "抱歉，我暂时无法回答这个问题。您可以尝试重新提问。"

    def set_ai_model_preference(self, use_deepseek: bool, use_openai: bool = False):
        """设置AI模型偏好"""
        self.use_deepseek = use_deepseek
        self.use_openai = use_openai
        print(f"AI模型选择: DeepSeek={'启用' if use_deepseek else '禁用'}, OpenAI={'启用' if use_openai else '禁用'}")


def test_v2_agent():
    """测试V2.0智能体"""
    print("=== 测试V2.0智能体（RAG版） ===")

    # 测试数据
    test_data = [
        {
            "question": "平遥古城有什么好玩的？",
            "answer": "平遥古城有很多好玩的地方，包括古城墙、日升昌票号等。",
            "category": "景点"
        }
    ]

    agent = ShanxiTravelAgentV2(test_data)

    # 测试RAG功能
    result = agent.answer_question_with_network("平遥古城有什么特色？")
    print(f"测试结果: {result}")


if __name__ == "__main__":
    test_v2_agent()
