"""
弹窗显示模块

此模块提供在屏幕随机位置显示激励语的弹窗功能。
"""

import random
import tkinter as tk
from tkinter import font as tkfont
from typing import Callable

from color_generator import generate_color_pair


class MotivationalPopup:
    """
    激励语弹窗类。

    创建一个在屏幕随机位置显示激励语的弹窗，
    具有随机的亮色背景和高对比度文字。

    :ivar window: tkinter顶级窗口对象
    :type window: tk.Toplevel
    :ivar message: 要显示的激励语文本
    :type message: str
    :ivar on_close_callback: 窗口关闭时的回调函数
    :type on_close_callback: Callable[[], None] | None

    .. note::
        窗口会在屏幕的随机位置显示，避免所有弹窗堆叠在一起。
        窗口大小会根据文本内容自动调整。

    示例::

        >>> popup = MotivationalPopup(root, "你真棒！")
        >>> popup.show()
    """

    def __init__(
            self,
            parent: tk.Tk | tk.Toplevel,
            message: str,
            on_close_callback: Callable[[], None] | None = None
    ):
        """
        初始化激励语弹窗。

        :param parent: 父窗口对象
        :type parent: tk.Tk | tk.Toplevel
        :param message: 要显示的激励语文本
        :type message: str
        :param on_close_callback: 窗口关闭时的回调函数，可选
        :type on_close_callback: Callable[[], None] | None
        """
        self.window = tk.Toplevel(parent)
        self.message = message
        self.on_close_callback = on_close_callback

        # 生成随机配色
        colors = generate_color_pair()
        self.bg_color = self._rgb_to_hex(*colors['background'])
        self.text_color = self._rgb_to_hex(*colors['text'])

        self._setup_window()
        self._create_widgets()

    def _rgb_to_hex(self, r: int, g: int, b: int) -> str:
        """
        将RGB颜色转换为十六进制颜色字符串。

        :param r: 红色分量 (0-255)
        :type r: int
        :param g: 绿色分量 (0-255)
        :type g: int
        :param b: 蓝色分量 (0-255)
        :type b: int
        :return: 十六进制颜色字符串，格式为'#RRGGBB'
        :rtype: str

        示例::

            >>> popup._rgb_to_hex(255, 128, 64)
            '#FF8040'
        """
        return f'#{r:02x}{g:02x}{b:02x}'

    def _setup_window(self) -> None:
        """
        设置窗口的基本属性。

        包括标题、背景色、窗口位置、边框样式等。
        窗口会在屏幕的随机位置显示。

        :return: None
        """
        self.window.title("💪 心情打气机")
        self.window.configure(bg=self.bg_color)

        # 设置窗口属性
        self.window.attributes('-topmost', True)  # 置顶显示
        self.window.resizable(False, False)  # 禁止调整大小

        # 绑定关闭事件
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)

    def _create_widgets(self) -> None:
        """
        创建窗口内的UI组件。

        只包括显示激励语的标签，没有按钮。
        使用适中的字体和内边距确保良好的视觉效果。

        :return: None
        """
        # 创建主框架
        frame = tk.Frame(self.window, bg=self.bg_color)
        frame.pack(padx=20, pady=20)

        # 创建文本标签
        custom_font = tkfont.Font(family="Microsoft YaHei UI", size=14, weight="bold")
        label = tk.Label(
            frame,
            text=self.message,
            font=custom_font,
            bg=self.bg_color,
            fg=self.text_color,
            wraplength=280,  # 文本换行宽度
            justify=tk.CENTER
        )
        label.pack()

    def _get_random_position(self) -> tuple[int, int]:
        """
        计算窗口的随机显示位置。

        在屏幕范围内随机选择一个位置，确保窗口完全可见。

        :return: (x, y) 坐标元组，表示窗口左上角的位置
        :rtype: tuple[int, int]

        .. note::
            考虑了窗口大小，确保窗口不会超出屏幕边界。
        """
        # 更新窗口以获取实际大小
        self.window.update_idletasks()

        # 获取屏幕尺寸
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        # 获取窗口尺寸
        window_width = self.window.winfo_reqwidth()
        window_height = self.window.winfo_reqheight()

        # 计算可用的位置范围
        max_x = max(0, screen_width - window_width - 50)
        max_y = max(0, screen_height - window_height - 100)

        # 生成随机位置
        x = random.randint(50, max_x) if max_x > 50 else 50
        y = random.randint(50, max_y) if max_y > 50 else 50

        return x, y

    def show(self) -> None:
        """
        显示弹窗。

        在屏幕随机位置显示弹窗，并设置窗口获得焦点。

        :return: None

        示例::

            >>> popup = MotivationalPopup(root, "加油！")
            >>> popup.show()
        """
        # 设置随机位置
        x, y = self._get_random_position()
        self.window.geometry(f"+{x}+{y}")

        # 显示窗口
        self.window.deiconify()
        self.window.focus_force()

    def _on_close(self) -> None:
        """
        处理窗口关闭事件。

        销毁窗口并调用回调函数（如果提供）。

        :return: None
        """
        self.window.destroy()
        if self.on_close_callback:
            self.on_close_callback()


class PopupManager:
    """
    弹窗管理器类。

    管理多个激励语弹窗的创建和显示。

    :ivar root: tkinter根窗口对象
    :type root: tk.Tk
    :ivar active_popups: 当前活动的弹窗列表
    :type active_popups: list[MotivationalPopup]

    示例::

        >>> root = tk.Tk()
        >>> manager = PopupManager(root)
        >>> manager.create_popup("你很棒！")
        >>> root.mainloop()
    """

    def __init__(self, root: tk.Tk):
        """
        初始化弹窗管理器。

        :param root: tkinter根窗口对象
        :type root: tk.Tk
        """
        self.root = root
        self.active_popups: list[MotivationalPopup] = []

    def create_popup(self, message: str) -> MotivationalPopup:
        """
        创建并显示一个新的激励语弹窗。

        :param message: 要显示的激励语文本
        :type message: str
        :return: 创建的弹窗对象
        :rtype: MotivationalPopup

        .. note::
            创建的弹窗会自动添加到活动弹窗列表中，
            关闭时会自动从列表中移除。

        示例::

            >>> manager = PopupManager(root)
            >>> popup = manager.create_popup("坚持就是胜利！")
        """

        def on_close():
            if popup in self.active_popups:
                self.active_popups.remove(popup)

        popup = MotivationalPopup(self.root, message, on_close)
        self.active_popups.append(popup)
        popup.show()

        return popup

    def close_all(self) -> None:
        """
        关闭所有活动的弹窗。

        :return: None

        示例::

            >>> manager.close_all()
        """
        for popup in self.active_popups[:]:  # 使用副本遍历
            popup._on_close()
        self.active_popups.clear()

    def get_active_count(self) -> int:
        """
        获取当前活动弹窗的数量。

        :return: 活动弹窗数量
        :rtype: int

        示例::

            >>> count = manager.get_active_count()
            >>> print(f"当前有 {count} 个弹窗")
            当前有 3 个弹窗
        """
        return len(self.active_popups)
