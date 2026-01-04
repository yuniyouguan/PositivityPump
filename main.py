"""
心情打气机主程序

一个在屏幕上随机位置持续弹出激励语的应用程序。
每个弹窗都有随机的亮色背景和高对比度文字。
关闭任意一个弹窗即可终止程序。
"""

import json
import random
import tkinter as tk
from pathlib import Path

from popup_window import PopupManager


def load_quotes(file_path: str | Path = "quotes.json") -> list[str]:
    """
    从JSON文件加载激励语列表。

    :param file_path: JSON文件路径，默认为"quotes.json"
    :type file_path: str | Path
    :return: 激励语字符串列表
    :rtype: list[str]
    :raises FileNotFoundError: 当文件不存在时抛出
    :raises json.JSONDecodeError: 当JSON格式无效时抛出

    .. note::
        JSON文件应该包含一个字符串数组。

    示例::

        >>> quotes = load_quotes("quotes.json")
        >>> print(f"加载了 {len(quotes)} 条激励语")
        加载了 100 条激励语
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"找不到文件: {file_path}")

    with open(file_path, 'r', encoding='utf-8') as f:
        quotes = json.load(f)

    if not isinstance(quotes, list):
        raise ValueError("JSON文件应该包含一个数组")

    return quotes


class PositivityPumpApp:
    """
    心情打气机应用主类。

    管理整个应用程序的生命周期，包括窗口初始化、
    激励语加载和无限弹窗创建。

    :ivar root: tkinter根窗口
    :type root: tk.Tk
    :ivar popup_manager: 弹窗管理器
    :type popup_manager: PopupManager
    :ivar quotes: 激励语列表
    :type quotes: list[str]
    :ivar popup_interval: 弹窗间隔时间（毫秒）
    :type popup_interval: int
    :ivar is_running: 程序是否正在运行
    :type is_running: bool

    示例::

        >>> app = PositivityPumpApp()
        >>> app.run()
    """

    def __init__(self, quotes_file: str = "quotes.json", popup_interval: int = 1000):
        """
        初始化心情打气机应用。

        :param quotes_file: 激励语JSON文件路径
        :type quotes_file: str
        :param popup_interval: 弹窗间隔时间（毫秒），默认1000ms
        :type popup_interval: int
        """
        self.popup_interval = popup_interval
        self.is_running = True

        # 创建隐藏的主窗口
        self.root = tk.Tk()
        self.root.withdraw()  # 隐藏主窗口

        # 设置应用图标和标题
        self.root.title("心情打气机")

        # 加载激励语
        try:
            self.quotes = load_quotes(quotes_file)
            print(f"✓ 成功加载 {len(self.quotes)} 条激励语")
        except Exception as e:
            print(f"✗ 加载激励语失败: {e}")
            self.quotes = ["保持微笑，你很棒！"]  # 默认消息

        # 创建弹窗管理器，关闭任意弹窗时退出程序
        self.popup_manager = PopupManager(self.root)

        # 设置窗口关闭处理
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def create_random_popup(self) -> None:
        """
        创建一个随机激励语弹窗。

        从激励语列表中随机选择一条，创建弹窗并显示。

        :return: None
        """
        if not self.is_running:
            return

        # 随机选择一条激励语
        quote = random.choice(self.quotes)

        # 创建弹窗，并传入关闭时退出程序的回调
        def on_popup_close():
            print("\n👋 检测到弹窗关闭，程序退出")
            self.on_closing()

        from popup_window import MotivationalPopup
        popup = MotivationalPopup(self.root, quote, on_popup_close)
        popup.show()

    def start_infinite_popups(self) -> None:
        """
        启动无限弹窗循环。

        持续创建新的激励语弹窗，直到程序被关闭。

        :return: None
        """
        if not self.is_running:
            return

        # 创建一个新弹窗
        self.create_random_popup()

        # 安排下一次弹窗
        self.root.after(self.popup_interval, self.start_infinite_popups)

    def on_closing(self) -> None:
        """
        处理应用关闭事件。

        停止创建新弹窗并退出程序。

        :return: None
        """
        self.is_running = False
        self.root.quit()
        self.root.destroy()

    def run(self) -> None:
        """
        运行应用主循环。

        :return: None

        .. note::
            此方法会阻塞直到关闭任意一个弹窗。
        """
        print("💪 心情打气机启动中...")
        print(f"📢 将每隔 {self.popup_interval / 1000:.1f} 秒弹出一条激励语")
        print("💡 提示: 关闭任意一个弹窗即可退出程序")

        # 启动无限弹窗循环
        self.start_infinite_popups()

        # 运行主循环
        self.root.mainloop()


def main():
    """
    程序入口函数。

    创建并运行心情打气机应用。

    :return: None
    """
    # 可以在这里修改参数
    # popup_interval: 弹窗间隔时间（毫秒），例如 1000 = 1秒，500 = 0.5秒
    app = PositivityPumpApp(
        quotes_file="quotes.json",
        popup_interval=400  # 弹窗间隔时间（毫秒）
    )
    app.run()


if __name__ == "__main__":
    main()
