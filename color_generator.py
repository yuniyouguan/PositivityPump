"""
颜色生成器模块

此模块提供生成随机亮色背景色和对应文字颜色的功能。
"""

import colorsys
import random


def generate_bright_color() -> tuple[int, int, int]:
    """
    生成一个随机的亮色RGB颜色。

    使用HSV颜色空间来确保生成的颜色足够明亮和饱和。
    色相(H)随机，饱和度(S)和明度(V)保持在较高范围内。

    :return: RGB颜色元组，每个值范围为0-255
    :rtype: tuple[int, int, int]

    .. note::
        生成的颜色饱和度在0.5-1.0之间，明度在0.7-1.0之间，
        确保颜色足够明亮和鲜艳。

    示例::

        >>> r, g, b = generate_bright_color()
        >>> print(f"RGB: ({r}, {g}, {b})")
        RGB: (255, 128, 200)
    """
    # 随机色相 (0-1)
    hue = random.random()
    # 高饱和度 (0.5-1.0)
    saturation = random.uniform(0.5, 1.0)
    # 高明度 (0.7-1.0) 确保是亮色
    value = random.uniform(0.7, 1.0)

    # 将HSV转换为RGB (0-1范围)
    r, g, b = colorsys.hsv_to_rgb(hue, saturation, value)

    # 转换为0-255范围的整数
    return int(r * 255), int(g * 255), int(b * 255)


def calculate_luminance(r: int, g: int, b: int) -> float:
    """
    计算RGB颜色的相对亮度。

    使用WCAG 2.0推荐的相对亮度计算公式。

    :param r: 红色分量 (0-255)
    :type r: int
    :param g: 绿色分量 (0-255)
    :type g: int
    :param b: 蓝色分量 (0-255)
    :type b: int
    :return: 相对亮度值 (0-1)
    :rtype: float

    .. note::
        亮度计算基于人眼对不同颜色的敏感度，
        绿色对亮度的贡献最大，蓝色最小。

    示例::

        >>> luminance = calculate_luminance(255, 255, 255)
        >>> print(f"白色的亮度: {luminance}")
        白色的亮度: 1.0
    """
    # 转换为0-1范围
    r, g, b = r / 255.0, g / 255.0, b / 255.0

    # 应用gamma校正
    def gamma_correct(channel: float) -> float:
        if channel <= 0.03928:
            return channel / 12.92
        return ((channel + 0.055) / 1.055) ** 2.4

    r = gamma_correct(r)
    g = gamma_correct(g)
    b = gamma_correct(b)

    # 计算相对亮度
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def get_contrasting_text_color(bg_r: int, bg_g: int, bg_b: int) -> tuple[int, int, int]:
    """
    根据背景色生成高对比度的文字颜色。

    根据背景色的亮度，返回黑色或白色文字颜色，
    确保文字在背景上具有良好的可读性。

    :param bg_r: 背景色红色分量 (0-255)
    :type bg_r: int
    :param bg_g: 背景色绿色分量 (0-255)
    :type bg_g: int
    :param bg_b: 背景色蓝色分量 (0-255)
    :type bg_b: int
    :return: RGB文字颜色元组，黑色(0,0,0)或白色(255,255,255)
    :rtype: tuple[int, int, int]

    .. note::
        使用亮度阈值0.5来判断背景是亮色还是暗色。
        亮色背景使用黑色文字，暗色背景使用白色文字。

    示例::

        >>> text_color = get_contrasting_text_color(255, 200, 100)
        >>> print(f"文字颜色: {text_color}")
        文字颜色: (0, 0, 0)
    """
    luminance = calculate_luminance(bg_r, bg_g, bg_b)

    # 如果背景较亮，使用黑色文字；否则使用白色文字
    if luminance > 0.5:
        return (0, 0, 0)  # 黑色
    else:
        return (255, 255, 255)  # 白色


def generate_color_pair() -> dict[str, tuple[int, int, int]]:
    """
    生成背景色和对应文字颜色的配对。

    自动生成一个亮色背景和与之高对比度的文字颜色。

    :return: 包含'background'和'text'键的字典，值为RGB元组
    :rtype: dict[str, tuple[int, int, int]]

    .. note::
        返回的字典包含两个键：
        - 'background': 背景色RGB元组
        - 'text': 文字色RGB元组

    示例::

        >>> colors = generate_color_pair()
        >>> print(f"背景色: {colors['background']}")
        >>> print(f"文字色: {colors['text']}")
        背景色: (200, 150, 255)
        文字色: (0, 0, 0)
    """
    bg_color = generate_bright_color()
    text_color = get_contrasting_text_color(*bg_color)

    return {
        'background': bg_color,
        'text': text_color
    }
