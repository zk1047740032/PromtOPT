"""
配置管理模块 - PromptOPT
"""
import os
from pathlib import Path

# ==================== 应用配置 ====================

# 优先从环境变量或 .env 文件读取 API Key
# 用户需要创建 .env 文件并写入: API_KEY=your_key_here
API_KEY = os.getenv('API_KEY', '')
if not API_KEY:
    # 尝试从项目根目录的 .env 文件读取
    env_file = Path(__file__).parent / '.env'
    if env_file.exists():
        with open(env_file, 'r', encoding='utf-8') as f:
            for line in f:
                if line.startswith('API_KEY='):
                    API_KEY = line.strip().split('=', 1)[1]
                    break

MODELS = [
    'Qwen/Qwen2.5-7B-Instruct',  # 免费
    'deepseek-ai/DeepSeek-V3',   # 性价比之选
    'Pro/deepseek-ai/DeepSeek-V3.2',  # 能力最强
]

DEFAULT_MODEL = MODELS[0]

HOTKEY = 'ctrl+alt'

AUTO_HIDE_DELAY = 3000  # 自动隐藏延迟(毫秒)

# ==================== API 配置 ====================
# SiliconFlow API endpoint
API_BASE_URL = "https://api.siliconflow.cn/v1"

# ==================== 系统提示词 ====================
SYSTEM_PROMPT = """你是一个专业的 Prompt 工程师。请将用户输入的简短或口语化文本，
优化为一个结构化、逻辑清晰、细节丰富的高质量大模型 Prompt。
要求：直接输出优化后的 Prompt 文本，不要有任何解释性的废话，不要包含 Markdown 代码块标记。"""


def get_config():
    """获取完整配置字典（兼容旧代码）"""
    return {
        'api_key': API_KEY,
        'models': MODELS,
        'default_model': DEFAULT_MODEL,
        'hotkey': HOTKEY,
        'auto_hide_delay': AUTO_HIDE_DELAY,
    }
