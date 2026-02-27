"""
SiliconFlow API 客户端模块
"""

from openai import OpenAI
import config

# API 超时设置（秒）
REQUEST_TIMEOUT = 60


class SiliconAPIClient:
    """SiliconFlow API 客户端"""

    def __init__(self, api_key: str = None, base_url: str = None, timeout: int = REQUEST_TIMEOUT):
        """
        初始化客户端

        Args:
            api_key: API 密钥，默认使用配置中的值
            base_url: API 基础 URL，默认使用配置中的值
            timeout: 请求超时时间（秒）
        """
        self.api_key = api_key or config.API_KEY
        self.base_url = base_url or config.API_BASE_URL
        self.timeout = timeout
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            timeout=self.timeout
        )

    def optimize(self, text: str, model: str) -> str:
        """
        优化提示词

        Args:
            text: 待优化的文本
            model: 使用的模型名称

        Returns:
            优化后的文本

        Raises:
            Exception: API 调用失败时抛出
        """
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": config.SYSTEM_PROMPT},
                    {"role": "user", "content": f"用户输入：{text}"}
                ],
                temperature=0.7,
                timeout=self.timeout,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise Exception(f"SiliconFlow API 错误: {str(e)}")

    def get_error_message(self, error: Exception) -> str:
        """
        解析 API 错误信息

        Args:
            error: 异常对象

        Returns:
            用户友好的错误信息
        """
        error_msg = str(error)
        if "401" in error_msg or "验证" in error_msg:
            return "API Key 验证失败，请检查配置"
        elif "429" in error_msg or "限额" in error_msg:
            return "API 调用次数超限"
        elif "timeout" in error_msg.lower() or "超时" in error_msg or "timed out" in error_msg.lower():
            return "请求超时，请重试"
        return f"错误: {error_msg}"
