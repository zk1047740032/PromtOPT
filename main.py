"""
PromptOPT - 主入口
"""

import sys
import config
from PyQt6.QtCore import Qt, QSharedMemory
from PyQt6.QtWidgets import QApplication, QMessageBox
from ui.main_window import PromptOptimizer


def print_banner():
    """打印启动横幅"""
    print("=" * 50)
    print(" PromptOPT 已启动")
    print(f" 快捷键: {config.HOTKEY.upper()}")
    print(f" 默认模型: {config.DEFAULT_MODEL}")
    print(" 程序将在后台运行...")
    print("=" * 50)


def check_single_instance():
    """
    检测是否已有实例在运行

    Returns:
        SharedMemory: 返回共享内存对象，如果已存在返回None
    """
    shared_memory = QSharedMemory("PromptOPT_Single_Instance")

    # 尝试创建共享内存
    if shared_memory.create(1):
        # 创建成功，说明是第一个实例
        return shared_memory
    else:
        # 创建失败，说明已有实例在运行
        return None


def show_startup_notice(window):
    """
    显示程序启动提示

    Args:
        window: 主窗口对象
    """
    # 延迟显示，确保托盘图标已创建
    from PyQt6.QtCore import QTimer

    def show():
        window.tray_icon.showMessage(
            "PromptOPT",
            f"程序已启动！\n按 {config.HOTKEY.upper()} 唤醒窗口",
            window.tray_icon.MessageIcon.Information,
            3000
        )

    QTimer.singleShot(500, show)


def main():
    """主函数"""
    # 解决高分屏模糊问题
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    # 检查 API Key 是否配置
    if not config.API_KEY or config.API_KEY == 'your_api_key_here':
        app = QApplication(sys.argv)
        msg = QMessageBox()
        msg.setWindowTitle("PromptOPT - 配置提示")
        msg.setText("未检测到 API Key 配置！")
        msg.setInformativeText(
            "请按以下步骤配置：\n"
            "1. 复制 .env.example 文件为 .env\n"
            "2. 在 .env 文件中填入你的 SiliconFlow API Key\n"
            "3. 重新启动程序\n\n"
            "API Key 获取地址: https://cloud.siliconflow.cn/account/ak"
        )
        msg.setIcon(QMessageBox.Icon.Warning)
        msg.setDetailedText("如果在开发环境，也可以直接设置环境变量 API_KEY=<你的Key>")
        msg.setStandardButtons(QMessageBox.StandardButton.Close)
        msg.exec()
        sys.exit(1)

    # 检查单例
    shared_mem = check_single_instance()
    if shared_mem is None:
        # 已有实例在运行，显示提示
        app = QApplication(sys.argv)
        msg = QMessageBox()
        msg.setWindowTitle("PromptOPT")
        msg.setText("程序已在运行中！")
        msg.setInformativeText(f"请使用 {config.HOTKEY.upper()} 快捷键唤醒窗口")
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()
        sys.exit(0)

    # 创建应用
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setStyle('Fusion')

    # 创建并显示主窗口
    window = PromptOptimizer()

    # 显示启动提示
    show_startup_notice(window)

    # 打印启动信息
    print_banner()

    # 启动事件循环
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
