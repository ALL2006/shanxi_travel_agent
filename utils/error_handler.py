"""
错误处理增强模块
提供统一的错误分类、重试机制、日志记录和降级策略
"""

import logging
import time
from typing import Optional, Callable, Any, Dict
from enum import Enum


class ErrorCategory(Enum):
    """错误分类枚举"""
    NETWORK_ERROR = "network_error"  # 网络相关错误
    API_ERROR = "api_error"          # API调用错误
    CONFIG_ERROR = "config_error"     # 配置错误
    DATA_ERROR = "data_error"         # 数据错误
    SYSTEM_ERROR = "system_error"     # 系统错误
    USER_ERROR = "user_error"         # 用户输入错误


class ErrorSeverity(Enum):
    """错误严重程度枚举"""
    LOW = "low"          # 低严重程度，不影响主要功能
    MEDIUM = "medium"     # 中等严重程度，部分功能受影响
    HIGH = "high"        # 高严重程度，主要功能受影响
    CRITICAL = "critical" # 严重程度，系统无法正常运行


class EnhancedError(Exception):
    """增强的错误类"""
    
    def __init__(self, 
                 message: str, 
                 category: ErrorCategory,
                 severity: ErrorSeverity,
                 error_code: str = None,
                 details: Dict[str, Any] = None,
                 original_error: Exception = None):
        self.message = message
        self.category = category
        self.severity = severity
        self.error_code = error_code
        self.details = details or {}
        self.original_error = original_error
        self.timestamp = time.time()
        
        super().__init__(self.message)
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            'message': self.message,
            'category': self.category.value,
            'severity': self.severity.value,
            'error_code': self.error_code,
            'details': self.details,
            'timestamp': self.timestamp,
            'original_error': str(self.original_error) if self.original_error else None
        }


class ErrorHandler:
    """错误处理器"""
    
    def __init__(self, logger_name: str = "shanxi_travel_agent"):
        self.logger = logging.getLogger(logger_name)
        self.setup_logging()
    
    def setup_logging(self):
        """设置日志记录"""
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
    
    def log_error(self, error: EnhancedError):
        """记录错误日志"""
        error_dict = error.to_dict()
        
        # 根据严重程度设置日志级别
        if error.severity == ErrorSeverity.CRITICAL:
            self.logger.error(f"严重错误: {error_dict}")
        elif error.severity == ErrorSeverity.HIGH:
            self.logger.error(f"高严重错误: {error_dict}")
        elif error.severity == ErrorSeverity.MEDIUM:
            self.logger.warning(f"中等严重错误: {error_dict}")
        else:
            self.logger.info(f"低严重错误: {error_dict}")
    
    def create_error(self, 
                    message: str, 
                    category: ErrorCategory,
                    severity: ErrorSeverity,
                    error_code: str = None,
                    details: Dict[str, Any] = None,
                    original_error: Exception = None) -> EnhancedError:
        """创建增强错误对象"""
        error = EnhancedError(
            message=message,
            category=category,
            severity=severity,
            error_code=error_code,
            details=details,
            original_error=original_error
        )
        
        # 记录错误
        self.log_error(error)
        
        return error
    
    def retry_with_backoff(self, 
                          func: Callable,
                          max_retries: int = 3,
                          base_delay: float = 1.0,
                          max_delay: float = 10.0,
                          retry_on: tuple = (Exception,)):
        """
        带指数退避的重试机制
        
        Args:
            func: 要重试的函数
            max_retries: 最大重试次数
            base_delay: 基础延迟时间（秒）
            max_delay: 最大延迟时间（秒）
            retry_on: 需要重试的异常类型
        
        Returns:
            函数执行结果
        
        Raises:
            EnhancedError: 重试次数用尽后抛出增强错误
        """
        last_error = None
        
        for attempt in range(max_retries + 1):
            try:
                return func()
            except retry_on as e:
                last_error = e
                
                if attempt < max_retries:
                    # 计算延迟时间（指数退避）
                    delay = min(base_delay * (2 ** attempt), max_delay)
                    
                    self.logger.warning(
                        f"函数 {func.__name__} 第 {attempt + 1} 次尝试失败，{delay}秒后重试。错误: {str(e)}"
                    )
                    
                    time.sleep(delay)
                else:
                    # 重试次数用尽
                    error_details = {
                        'function_name': func.__name__,
                        'attempts': attempt + 1,
                        'last_error': str(e)
                    }
                    
                    raise self.create_error(
                        message=f"函数 {func.__name__} 重试{max_retries}次后仍然失败",
                        category=ErrorCategory.SYSTEM_ERROR,
                        severity=ErrorSeverity.HIGH,
                        error_code="RETRY_EXHAUSTED",
                        details=error_details,
                        original_error=e
                    )
    
    def get_user_friendly_message(self, error: EnhancedError) -> str:
        """获取用户友好的错误消息"""
        
        # 根据错误分类和严重程度提供不同的用户消息
        if error.category == ErrorCategory.NETWORK_ERROR:
            if error.severity == ErrorSeverity.CRITICAL:
                return "网络连接严重故障，请检查网络连接后重试"
            else:
                return "网络连接不稳定，请稍后重试"
        
        elif error.category == ErrorCategory.API_ERROR:
            if error.severity == ErrorSeverity.CRITICAL:
                return "AI服务暂时不可用，已切换到离线模式"
            else:
                return "AI服务响应较慢，请稍后重试"
        
        elif error.category == ErrorCategory.CONFIG_ERROR:
            return "系统配置异常，请联系技术支持"
        
        elif error.category == ErrorCategory.DATA_ERROR:
            return "数据加载失败，部分功能可能受限"
        
        elif error.category == ErrorCategory.USER_ERROR:
            return "输入格式有误，请重新输入"
        
        else:
            return "系统遇到问题，请稍后重试"
    
    def should_fallback(self, error: EnhancedError) -> bool:
        """判断是否应该降级处理"""
        # 网络错误和API错误通常可以降级处理
        if error.category in [ErrorCategory.NETWORK_ERROR, ErrorCategory.API_ERROR]:
            return True
        
        # 配置错误和数据错误通常需要修复，不能简单降级
        if error.category in [ErrorCategory.CONFIG_ERROR, ErrorCategory.DATA_ERROR]:
            return False
        
        # 系统错误根据严重程度决定
        if error.category == ErrorCategory.SYSTEM_ERROR:
            return error.severity != ErrorSeverity.CRITICAL
        
        return False


# 全局错误处理器实例
error_handler = ErrorHandler()


def create_network_error(message: str, original_error: Exception = None, details: Dict[str, Any] = None) -> EnhancedError:
    """创建网络错误"""
    return error_handler.create_error(
        message=message,
        category=ErrorCategory.NETWORK_ERROR,
        severity=ErrorSeverity.HIGH,
        error_code="NETWORK_ERROR",
        details=details,
        original_error=original_error
    )


def create_api_error(message: str, original_error: Exception = None, details: Dict[str, Any] = None) -> EnhancedError:
    """创建API错误"""
    return error_handler.create_error(
        message=message,
        category=ErrorCategory.API_ERROR,
        severity=ErrorSeverity.MEDIUM,
        error_code="API_ERROR",
        details=details,
        original_error=original_error
    )


def create_config_error(message: str, original_error: Exception = None, details: Dict[str, Any] = None) -> EnhancedError:
    """创建配置错误"""
    return error_handler.create_error(
        message=message,
        category=ErrorCategory.CONFIG_ERROR,
        severity=ErrorSeverity.HIGH,
        error_code="CONFIG_ERROR",
        details=details,
        original_error=original_error
    )


def create_data_error(message: str, original_error: Exception = None, details: Dict[str, Any] = None) -> EnhancedError:
    """创建数据错误"""
    return error_handler.create_error(
        message=message,
        category=ErrorCategory.DATA_ERROR,
        severity=ErrorSeverity.MEDIUM,
        error_code="DATA_ERROR",
        details=details,
        original_error=original_error
    )


def create_agent_error(message: str, original_error: Exception = None, details: Dict[str, Any] = None) -> EnhancedError:
    """创建智能体错误"""
    return error_handler.create_error(
        message=message,
        category=ErrorCategory.SYSTEM_ERROR,
        severity=ErrorSeverity.MEDIUM,
        error_code="AGENT_ERROR",
        details=details,
        original_error=original_error
    )