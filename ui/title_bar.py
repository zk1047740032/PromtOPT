"""
可拖动标题栏组件 - PromptOPT
"""

from PyQt6.QtWidgets import QWidget, QLabel, QHBoxLayout, QPushButton
from PyQt6.QtCore import Qt
from .styles import get_close_button_style, get_title_label_style


class TitleBar(QWidget):
    """可拖动的标题栏"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(36)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 5, 0)
        layout.setSpacing(0)

        # 标题
        title_label = QLabel("  PromptOPT")
        title_label.setStyleSheet(get_title_label_style())
        layout.addWidget(title_label)

        layout.addStretch()

        # 关闭按钮
        close_btn = QPushButton("×")
        close_btn.setFixedSize(32, 32)
        close_btn.setStyleSheet(get_close_button_style())
        close_btn.clicked.connect(parent.hide)
        layout.addWidget(close_btn)

    def mousePressEvent(self, event):
        """鼠标按下事件 - 支持拖动窗口"""
        if event.button() == Qt.MouseButton.LeftButton:
            # 获取真正的顶层 QWindow 句柄
            window_handle = self.window().windowHandle()
            if window_handle:
                # 触发系统级拖动，操作系统会完全接管后续的移动和释放事件
                window_handle.startSystemMove()
            event.accept()
