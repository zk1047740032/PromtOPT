"""
主窗口模块 - PromptOPT
"""

import os
import pyperclip
import keyboard
import config
from api.client import SiliconAPIClient
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTextEdit, QPushButton,
    QLabel, QHBoxLayout, QComboBox, QFrame, QListView,
    QSystemTrayIcon, QMenu, QApplication
)
from PyQt6.QtCore import Qt, QTimer, QPoint, QThread, pyqtSignal
from PyQt6.QtGui import QCursor, QAction, QIcon
from .title_bar import TitleBar
from .styles import (
    get_container_style, get_text_edit_style, get_optimize_button_style,
    get_reset_button_style, get_label_secondary_style, get_label_muted_style,
    get_model_combo_style
)


class OptimizeWorker(QThread):
    """优化提示词的后台工作线程"""

    finished = pyqtSignal(str)  # 成功信号，返回优化结果
    error = pyqtSignal(str)      # 错误信号，返回错误信息

    def __init__(self, client: SiliconAPIClient, text: str, model: str):
        super().__init__()
        self.client = client
        self.text = text
        self.model = model

    def run(self):
        """在后台线程中执行优化"""
        try:
            result = self.client.optimize(self.text, self.model)
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(self.client.get_error_message(e))


class PromptOptimizer(QWidget):
    """PromptOPT 主窗口"""

    def __init__(self):
        super().__init__()
        # 初始化组件
        self.api_client = SiliconAPIClient()
        self.hide_timer = QTimer()
        self.hide_timer.timeout.connect(self.hide_window)
        self.hide_timer.setSingleShot(True)

        # 工作线程
        self.worker = None

        # 标题栏组件
        self.title_bar = TitleBar(self)

        # UI 组件
        self._init_ui()
        self._setup_hotkey()
        self._setup_tray()

    def _init_ui(self):
        """初始化 UI"""
        # 窗口设置
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(520, 380)

        # 主布局
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 内容容器（圆角背景）
        container = QFrame()
        container.setStyleSheet(get_container_style())
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        container_layout.setSpacing(0)

        # 标题栏
        container_layout.addWidget(self.title_bar)

        # 内容区域
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(16, 12, 16, 16)
        content_layout.setSpacing(12)

        # 模型选择区域
        content_layout.addLayout(self._create_model_layout())

        # 文本编辑区
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("输入或粘贴需要优化的提示词...")
        self.text_edit.setStyleSheet(get_text_edit_style())
        content_layout.addWidget(self.text_edit)

        # 按钮区域
        content_layout.addLayout(self._create_button_layout())

        # 状态提示
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet(get_label_muted_style())
        content_layout.addWidget(self.status_label)

        container_layout.addLayout(content_layout)
        main_layout.addWidget(container)

    def _create_model_layout(self) -> QHBoxLayout:
        """创建模型选择布局"""
        model_layout = QHBoxLayout()

        # 模型标签
        model_label = QLabel("模型:")
        model_label.setStyleSheet(get_label_secondary_style())
        model_layout.addWidget(model_label)

        # 模型下拉框
        self.model_combo = QComboBox()
        self.model_combo.addItems(config.MODELS)
        self.model_combo.setCurrentText(config.DEFAULT_MODEL)

        # 解决下拉框透明背景问题
        list_view = QListView()
        self.model_combo.setView(list_view)
        popup_window = self.model_combo.view().window()
        popup_window.setWindowFlags(
            Qt.WindowType.Popup |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.NoDropShadowWindowHint
        )
        popup_window.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        popup_window.setObjectName("ComboPopupContainer")
        popup_window.setStyleSheet("#ComboPopupContainer { background-color: transparent; border: none; }")
        self.model_combo.setStyleSheet(get_model_combo_style())

        model_layout.addWidget(self.model_combo)
        model_layout.addStretch()

        # 快捷键提示
        hotkey_label = QLabel(f"快捷键: {config.HOTKEY.upper()}")
        hotkey_label.setStyleSheet(get_label_muted_style())
        model_layout.addWidget(hotkey_label)

        return model_layout

    def _create_button_layout(self) -> QHBoxLayout:
        """创建按钮布局"""
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        # 优化按钮
        self.optimize_btn = QPushButton("优化")
        self.optimize_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.optimize_btn.setMinimumHeight(38)
        self.optimize_btn.setStyleSheet(get_optimize_button_style())
        self.optimize_btn.clicked.connect(self.optimize_prompt)
        btn_layout.addWidget(self.optimize_btn)

        # 复制按钮
        self.copy_btn = QPushButton("复制")
        self.copy_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.copy_btn.setMinimumHeight(38)
        self.copy_btn.setStyleSheet(get_optimize_button_style())
        self.copy_btn.clicked.connect(self.copy_result)
        self.copy_btn.setEnabled(False)
        btn_layout.addWidget(self.copy_btn)

        # 重置按钮
        self.reload_btn = QPushButton("重置")
        self.reload_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.reload_btn.setFixedSize(70, 38)
        self.reload_btn.setStyleSheet(get_reset_button_style())
        self.reload_btn.clicked.connect(self.reset_content)
        btn_layout.addWidget(self.reload_btn)

        return btn_layout

    def _setup_hotkey(self):
        """设置全局快捷键"""
        keyboard.add_hotkey(config.HOTKEY, self.trigger_hotkey)

    def _setup_tray(self):
        """设置系统托盘图标"""
        # 创建托盘图标
        self.tray_icon = QSystemTrayIcon(self)

        # 尝试加载自定义图标
        icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "resources", "app_icon.ico")
        if os.path.exists(icon_path):
            icon = QIcon(icon_path)
        else:
            from PyQt6.QtWidgets import QStyle
            icon = self.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)

        self.tray_icon.setIcon(icon)

        # 设置提示文本
        self.tray_icon.setToolTip(f"PromptOPT - {config.HOTKEY.upper()} 唤醒")

        # 创建右键菜单
        tray_menu = QMenu()

        # 显示/隐藏窗口
        self.show_hide_action = QAction("显示窗口", self)
        self.show_hide_action.triggered.connect(self.toggle_window)
        tray_menu.addAction(self.show_hide_action)

        tray_menu.addSeparator()

        # 退出程序
        quit_action = QAction("退出程序", self)
        quit_action.triggered.connect(QApplication.instance().quit)
        tray_menu.addAction(quit_action)

        self.tray_icon.setContextMenu(tray_menu)

        # 左键点击显示窗口
        self.tray_icon.activated.connect(self.on_tray_activated)

        # 显示托盘图标
        self.tray_icon.show()

        # 更新菜单状态
        self._update_tray_menu()

    def on_tray_activated(self, reason):
        """托盘图标激活事件"""
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.toggle_window()

    def toggle_window(self):
        """切换窗口显示/隐藏"""
        if self.isVisible():
            self.hide()
        else:
            self.show_window()

    def _update_tray_menu(self):
        """更新托盘菜单状态"""
        if self.isVisible():
            self.show_hide_action.setText("隐藏窗口")
        else:
            self.show_hide_action.setText("显示窗口")

    def showEvent(self, event):
        """窗口显示事件"""
        super().showEvent(event)
        self._update_tray_menu()

    def hideEvent(self, event):
        """窗口隐藏事件"""
        super().hideEvent(event)
        self._update_tray_menu()

    def trigger_hotkey(self):
        """触发快捷键"""
        QTimer.singleShot(0, self.show_window)

    def show_window(self):
        """显示窗口"""
        # 取消自动隐藏
        self.hide_timer.stop()

        # 显示窗口（居中）
        screen = self.screen().availableGeometry()
        self.move(
            screen.center().x() - self.width() // 2,
            screen.center().y() - self.height() // 2
        )
        self.show()
        self.activateWindow()
        self.text_edit.setFocus()

    def reset_content(self):
        """重置内容"""
        self.text_edit.clear()
        self.status_label.setText("")
        self.optimize_btn.setEnabled(True)
        self.optimize_btn.setText("优化")
        self.copy_btn.setEnabled(False)
        self.text_edit.setFocus()

    def _on_optimize_finished(self, result: str):
        """优化完成回调"""
        self.text_edit.setText(result)

        # 成功状态
        self.optimize_btn.setText("优化完成")
        self.status_label.setText("优化完成，点击复制按钮复制结果")

        # 启用复制按钮
        self.copy_btn.setEnabled(True)

        # 恢复优化按钮状态
        self.optimize_btn.setEnabled(True)

    def copy_result(self):
        """复制结果到剪贴板"""
        result = self.text_edit.toPlainText()
        if result:
            pyperclip.copy(result)
            self.status_label.setText("已复制到剪贴板")

            # 延迟自动隐藏
            self.hide_timer.start(config.AUTO_HIDE_DELAY)

    def _on_optimize_error(self, error_msg: str):
        """优化失败回调"""
        self.status_label.setText(error_msg)
        self.optimize_btn.setText("重试")
        self.optimize_btn.setEnabled(True)

    def optimize_prompt(self):
        """优化提示词"""
        text = self.text_edit.toPlainText().strip()
        if not text:
            self.status_label.setText("请输入需要优化的文本")
            return

        # 如果有正在运行的工作线程，先结束它
        if self.worker and self.worker.isRunning():
            self.worker.terminate()
            self.worker.wait()

        # 更新状态
        model = self.model_combo.currentText()
        self.optimize_btn.setEnabled(False)
        self.optimize_btn.setText("优化中...")
        self.status_label.setText(f"正在使用 {model} 进行优化...")
        QApplication.processEvents()

        # 创建并启动后台工作线程
        self.worker = OptimizeWorker(self.api_client, text, model)
        self.worker.finished.connect(self._on_optimize_finished)
        self.worker.error.connect(self._on_optimize_error)
        self.worker.start()

    def hide_window(self):
        """隐藏窗口"""
        self.hide()
        self.optimize_btn.setText("优化")
        self.status_label.setText("")

    def keyPressEvent(self, event):
        """键盘事件"""
        # ESC 隐藏窗口
        if event.key() == Qt.Key.Key_Escape:
            self.hide()
        # Ctrl+Enter 触发优化
        elif event.modifiers() & Qt.KeyboardModifier.ControlModifier and event.key() == Qt.Key.Key_Return:
            self.optimize_prompt()

    def closeEvent(self, event):
        """窗口关闭事件"""
        # 确保工作线程被正确清理
        if self.worker and self.worker.isRunning():
            self.worker.terminate()
            self.worker.wait()
        event.accept()
