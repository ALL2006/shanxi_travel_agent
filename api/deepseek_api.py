"""
DeepSeek API集成模块
提供DeepSeek API的安全调用、错误处理和响应解析功能
"""

import requests
import json
import time
from typing import Dict, Optional, List, Any
from config.config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL, API_TIMEOUT, PROXY_URL
from utils.error_handler import create_api_error, create_network_error, create_config_error, error_handler


class DeepSeekAPIError(Exception):
    """DeepSeek API异常基类"""
    def __init__(self, message: str, status_code: int = None, error_code: str = None):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(self.message)


class DeepSeekAPI:
    """
    DeepSeek API客户端
    提供完整的API调用封装，包含参数验证、错误处理和响应解析
    """
    
    def __init__(self, api_key: str = None, base_url: str = None, model: str = None):
        """
        初始化DeepSeek API客户端
        
        Args:
            api_key: DeepSeek API密钥，默认为配置文件中的密钥
            base_url: API基础URL，默认为配置文件中的URL
            model: 模型名称，默认为配置文件中的模型
        """
        self.api_key = api_key or DEEPSEEK_API_KEY
        self.base_url = base_url or DEEPSEEK_BASE_URL
        self.model = model or DEEPSEEK_MODEL
        self.timeout = API_TIMEOUT
        
        # 设置代理
        self.proxies = {
            'http': PROXY_URL,
            'https': PROXY_URL
        } if PROXY_URL else None
        
        # 验证配置
        self._validate_config()
    
    def _validate_config(self):
        """验证API配置"""
        # 检查API密钥是否有效（不为空且不是默认值）
        if not self.api_key:
            raise create_config_error(
                "未配置DeepSeek API密钥",
                details={"config_field": "DEEPSEEK_API_KEY"}
            )
        
        # 检查基础URL
        if not self.base_url:
            raise create_config_error(
                "未配置DeepSeek API基础URL",
                details={"config_field": "DEEPSEEK_BASE_URL"}
            )
        
        # 检查模型名称
        if not self.model:
            raise create_config_error(
                "未配置DeepSeek模型名称",
                details={"config_field": "DEEPSEEK_MODEL"}
            )
    
    def _make_request(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        发送API请求
        
        Args:
            endpoint: API端点路径
            data: 请求数据
            
        Returns:
            API响应数据
            
        Raises:
            DeepSeekAPIError: API调用失败时抛出异常
        """
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        try:
            response = requests.post(
                url,
                headers=headers,
                json=data,
                timeout=self.timeout,
                proxies=self.proxies
            )
            
            # 解析响应
            response_data = response.json()
            
            # 检查API错误
            if response.status_code != 200:
                error_message = response_data.get('error', {}).get('message', '未知错误')
                error_code = response_data.get('error', {}).get('code', 'unknown')
                
                # 根据状态码分类错误
                if response.status_code >= 500:
                    # 服务器端错误
                    raise create_api_error(
                        f"DeepSeek API服务器错误: {error_message}",
                        details={
                            "status_code": response.status_code,
                            "error_code": error_code,
                            "endpoint": endpoint
                        }
                    )
                elif response.status_code >= 400:
                    # 客户端错误
                    raise create_api_error(
                        f"DeepSeek API客户端错误: {error_message}",
                        details={
                            "status_code": response.status_code,
                            "error_code": error_code,
                            "endpoint": endpoint
                        }
                    )
                else:
                    # 其他错误
                    raise create_api_error(
                        f"DeepSeek API错误: {error_message}",
                        details={
                            "status_code": response.status_code,
                            "error_code": error_code,
                            "endpoint": endpoint
                        }
                    )
            
            return response_data
            
        except requests.exceptions.Timeout:
            raise create_network_error(
                "API请求超时",
                details={"timeout": self.timeout, "endpoint": endpoint}
            )
        except requests.exceptions.ConnectionError:
            raise create_network_error(
                "网络连接错误",
                details={"endpoint": endpoint}
            )
        except json.JSONDecodeError:
            raise create_api_error(
                "响应数据解析错误",
                details={"endpoint": endpoint, "response_text": response.text[:500] if response else "无响应"}
            )
        except Exception as e:
            raise create_api_error(
                f"API请求异常: {str(e)}",
                original_error=e,
                details={"endpoint": endpoint}
            )
    
    def chat_completion(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """
        聊天补全接口
        
        Args:
            messages: 消息列表
            **kwargs: 其他参数
            
        Returns:
            str: 模型生成的文本
        """
        # 验证消息格式
        if not messages or not isinstance(messages, list):
            raise create_api_error(
                "消息格式错误，应为非空列表",
                details={"messages_type": type(messages).__name__, "messages_length": len(messages) if messages else 0}
            )
        
        # 验证消息内容
        for i, message in enumerate(messages):
            if not isinstance(message, dict):
                raise create_api_error(
                    f"消息格式错误，第{i}条消息应为字典类型",
                    details={"message_index": i, "message_type": type(message).__name__}
                )
            if "role" not in message or "content" not in message:
                raise create_api_error(
                    f"消息格式错误，第{i}条消息缺少role或content字段",
                    details={"message_index": i, "message_keys": list(message.keys())}
                )
        
        # 构建请求数据
        data = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        
        # 添加可选参数
        data.update(kwargs)
        
        # 发送请求并返回完整响应
        response_data = self._make_request("chat/completions", data)
        return response_data
    
    def get_response_text(self, response: Dict[str, Any]) -> str:
        """
        从聊天补全响应中提取文本内容
        
        Args:
            response: 聊天补全API响应
            
        Returns:
            提取的文本内容
        """
        # 标准Chat格式
        if isinstance(response, dict) and 'choices' in response and response['choices']:
            choice = response['choices'][0]
            if isinstance(choice, dict):
                if 'message' in choice and isinstance(choice['message'], dict) and 'content' in choice['message']:
                    return str(choice['message']['content']).strip()
                if 'text' in choice:
                    return str(choice['text']).strip()
        # 直接文本字段（兼容不同实现）
        if isinstance(response, dict) and 'output_text' in response and response['output_text']:
            return str(response['output_text']).strip()
        # 嵌套data的兼容
        if isinstance(response, dict) and 'data' in response and isinstance(response['data'], dict):
            data = response['data']
            if 'choices' in data and data['choices']:
                choice = data['choices'][0]
                if 'message' in choice and 'content' in choice['message']:
                    return str(choice['message']['content']).strip()
                if 'text' in choice:
                    return str(choice['text']).strip()
            if 'output_text' in data and data['output_text']:
                return str(data['output_text']).strip()
        # 明确错误体
        if isinstance(response, dict) and 'error' in response:
            err = response.get('error') or {}
            raise DeepSeekAPIError(f"DeepSeek返回错误: {err.get('message', '未知错误')}")
        raise DeepSeekAPIError("响应格式错误，缺少可解析文本字段")
    
    def simple_chat(self, prompt: str, system_message: str = None) -> str:
        """
        简化聊天接口
        
        Args:
            prompt: 用户输入
            system_message: 系统消息（可选）
            
        Returns:
            AI回复内容
        """
        messages = []
        
        if system_message:
            messages.append({'role': 'system', 'content': system_message})
        
        messages.append({'role': 'user', 'content': prompt})
        
        try:
            response = self.chat_completion(messages)
            return self.get_response_text(response)
        except DeepSeekAPIError as e:
            return f"DeepSeek API调用失败: {e.message}"
    
    def get_usage_info(self, response: Dict[str, Any]) -> Dict[str, int]:
        """
        获取API使用情况信息
        
        Args:
            response: API响应
            
        Returns:
            使用情况信息，包含prompt_tokens, completion_tokens, total_tokens
        """
        if 'usage' not in response:
            return {}
        
        usage = response['usage']
        return {
            'prompt_tokens': usage.get('prompt_tokens', 0),
            'completion_tokens': usage.get('completion_tokens', 0),
            'total_tokens': usage.get('total_tokens', 0)
        }


def create_deepseek_client(api_key: str = None, base_url: str = None, model: str = None) -> DeepSeekAPI:
    """
    创建DeepSeek API客户端实例的便捷函数
    
    Args:
        api_key: API密钥
        base_url: 基础URL
        model: 模型名称
        
    Returns:
        DeepSeekAPI实例
    """
    return DeepSeekAPI(api_key, base_url, model)


# 示例使用函数
def test_deepseek_api():
    """测试DeepSeek API功能"""
    try:
        client = create_deepseek_client()
        
        # 测试简单聊天
        response = client.simple_chat("你好，请介绍一下你自己")
        print(f"DeepSeek回复: {response}")
        
        # 测试完整API调用
        messages = [
            {'role': 'user', 'content': '请用中文回答：什么是人工智能？'}
        ]
        
        full_response = client.chat_completion(messages)
        text_response = client.get_response_text(full_response)
        usage_info = client.get_usage_info(full_response)
        
        print(f"完整响应: {text_response}")
        print(f"使用情况: {usage_info}")
        
        return True
        
    except DeepSeekAPIError as e:
        print(f"API测试失败: {e.message}")
        return False


if __name__ == "__main__":
    print("开始测试DeepSeek API...")
    success = test_deepseek_api()
    if success:
        print("DeepSeek API测试成功！")
    else:
        print("DeepSeek API测试失败！")
