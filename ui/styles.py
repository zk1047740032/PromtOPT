"""
UI 样式常量模块
集中管理所有样式，方便统一修改
"""

# ==================== 颜色定义 ====================
class Colors:
    """颜色常量"""
    # 主题色
    PRIMARY_START = "#0e639c"
    PRIMARY_END = "#1078d1"
    PRIMARY_HOVER_START = "#1177bb"
    PRIMARY_HOVER_END = "#1a86d9"
    PRIMARY_PRESSED_START = "#0c5690"
    PRIMARY_PRESSED_END = "#0e639c"

    # 背景色
    BG_PRIMARY = "#1e1e1e"
    BG_SECONDARY = "#2d2d2d"
    BG_INPUT = "#0d0d0d"
    BG_TRANSPARENT = "transparent"

    # 文字色
    TEXT_PRIMARY = "#ffffff"
    TEXT_SECONDARY = "#d4d4d4"
    TEXT_DISABLED = "#888888"
    TEXT_MUTED = "#666666"

    # 边框色
    BORDER_DARK = "#3d3d3d"
    BORDER_LIGHT = "#4d4d4d"

    # 状态色
    DANGER_BG = "#e81123"
    DANGER_TEXT = "#ffffff"

    # 选择色
    SELECTION_BG = "#0e639c"


# ==================== 通用样式 ====================
def get_close_button_style() -> str:
    """关闭按钮样式"""
    return f"""
        QPushButton {{
            background-color: {Colors.BG_TRANSPARENT};
            color: {Colors.TEXT_DISABLED};
            font-size: 18px;
            font-weight: bold;
            border: none;
        }}
        QPushButton:hover {{
            background-color: {Colors.DANGER_BG};
            color: {Colors.DANGER_TEXT};
        }}
    """


def get_optimize_button_style() -> str:
    """优化按钮样式"""
    return f"""
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {Colors.PRIMARY_START}, stop:1 {Colors.PRIMARY_END});
            color: {Colors.TEXT_PRIMARY};
            border: none;
            border-radius: 8px;
            font-size: 13px;
            font-weight: 600;
        }}
        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {Colors.PRIMARY_HOVER_START}, stop:1 {Colors.PRIMARY_HOVER_END});
        }}
        QPushButton:pressed {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {Colors.PRIMARY_PRESSED_START}, stop:1 {Colors.PRIMARY_PRESSED_END});
        }}
        QPushButton:disabled {{
            background-color: {Colors.BORDER_DARK};
            color: {Colors.TEXT_DISABLED};
        }}
    """


def get_reset_button_style() -> str:
    """重置按钮样式"""
    return f"""
        QPushButton {{
            background-color: {Colors.BG_TRANSPARENT};
            color: {Colors.TEXT_DISABLED};
            border: 1px solid {Colors.BORDER_DARK};
            border-radius: 8px;
            font-size: 12px;
        }}
        QPushButton:hover {{
            background-color: {Colors.BG_SECONDARY};
            color: {Colors.TEXT_SECONDARY};
            border-color: {Colors.BORDER_LIGHT};
        }}
    """


def get_title_label_style() -> str:
    """标题标签样式"""
    return f"""
        QLabel {{
            color: {Colors.TEXT_PRIMARY};
            font-size: 13px;
            font-weight: bold;
        }}
    """


def get_container_style() -> str:
    """容器背景样式"""
    return f"""
        QFrame {{
            background-color: {Colors.BG_PRIMARY};
            border-radius: 12px;
            border: 1px solid {Colors.BORDER_DARK};
        }}
    """


def get_text_edit_style() -> str:
    """文本编辑框样式"""
    return f"""
        QTextEdit {{
            background-color: {Colors.BG_INPUT};
            color: {Colors.TEXT_SECONDARY};
            border: 1px solid {Colors.BORDER_DARK};
            border-radius: 8px;
            padding: 12px;
            font-size: 13px;
            font-family: 'Consolas', 'Monaco', monospace;
        }}
        QTextEdit:focus {{
            border: 1px solid {Colors.SELECTION_BG};
        }}
    """


def get_model_combo_style() -> str:
    """模型下拉框样式"""
    return f"""
        QComboBox {{
            background-color: {Colors.BG_SECONDARY};
            color: {Colors.TEXT_SECONDARY};
            border: 1px solid {Colors.BORDER_DARK};
            border-radius: 6px;
            padding: 6px 10px;
            font-size: 12px;
            min-width: 120px;
        }}
        QComboBox::drop-down {{
            border: none;
        }}
        QComboBox::down-arrow {{
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 5px solid {Colors.TEXT_DISABLED};
        }}
        QComboBox QAbstractItemView {{
            background-color: {Colors.BG_SECONDARY};
            color: {Colors.TEXT_SECONDARY};
            border: 1px solid {Colors.BORDER_DARK};
            border-radius: 6px;
            selection-background-color: {Colors.SELECTION_BG};
            outline: none;
            padding: 4px;
        }}
        QComboBox QAbstractItemView::item {{
            border-radius: 4px;
            min-height: 28px;
            padding-left: 5px;
        }}
    """


def get_label_secondary_style() -> str:
    """次要标签样式"""
    return f"color: {Colors.TEXT_DISABLED}; font-size: 12px;"


def get_label_muted_style() -> str:
    """静音标签样式"""
    return f"color: {Colors.TEXT_MUTED}; font-size: 11px;"
