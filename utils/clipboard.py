"""
剪贴板工具模块 - PromptOPT
"""

import pyperclip


def paste() -> str:
    """
    从剪贴板读取文本

    Returns:
        剪贴板中的文本内容
    """
    return pyperclip.paste()


def copy(text: str) -> bool:
    """
    复制文本到剪贴板

    Args:
        text: 要复制的文本

    Returns:
        是否成功复制
    """
    try:
        pyperclip.copy(text)
        return True
    except Exception:
        return False


def clear() -> bool:
    """
    清空剪贴板

    Returns:
        是否成功清空
    """
    return copy("")
