# 💪 心情打气机 (Positivity Pump)

一个在屏幕上随机位置持续弹出激励语的 Python 桌面应用程序，帮助你在工作或学习时保持积极心态。

## ✨ 功能特点

- 🎨 **随机亮色背景**：每个弹窗都有独特的鲜艳背景色
- 📝 **高对比度文字**：自动计算最佳文字颜色，确保清晰可读
- 📍 **随机位置显示**：弹窗在屏幕不同位置出现，避免遮挡
- 📜 **自定义激励语**：支持自定义激励语列表（JSON格式）
- 🎯 **简单易用**：关闭任意弹窗即可退出程序
- 🔧 **可配置**：可调整弹窗间隔时间

## 🚀 快速开始

### 安装依赖

本项目使用标准 Python 库，无需额外安装依赖：

```bash
# Python 3.10+ required
python --version
```

### 运行程序

#### 方法 1: 直接运行

```bash
python main.py
```

#### 方法 2: 使用 uv 运行

```bash
uv run positivitypump
```

#### 方法 3: 安装为命令行工具

```bash
pip install .
positivitypump
```

## 📖 使用说明

### 基本使用

1. 运行程序后，会在屏幕随机位置弹出激励语窗口
2. 每隔 0.4 秒（可配置）会生成一个新的弹窗
3. **关闭任意一个弹窗即可退出整个程序**

### 自定义配置

在 `main.py` 的 `main()` 函数中修改参数：

```python
def main():
    app = PositivityPumpApp(
        quotes_file="quotes.json",      # 激励语文件路径
        popup_interval=400              # 弹窗间隔时间（毫秒）
    )
    app.run()
```

### 自定义激励语

编辑 `quotes.json` 文件，添加你自己的激励语：

```json
[
  "你比你想象的更强大！",
  "每一天都是新的开始！",
  "相信自己，你能做到！"
]
```

## 🏗️ 项目结构

```
PositivityPump/
├── main.py              # 主程序入口
├── popup_window.py      # 弹窗显示模块
├── color_generator.py   # 颜色生成模块
├── quotes.json          # 激励语数据
├── pyproject.toml       # 项目配置
└── README.md           # 说明文档
```

## 📦 模块说明

### `main.py` - 主程序

- `PositivityPumpApp`: 应用主类，管理整个程序生命周期
- `load_quotes()`: 从 JSON 文件加载激励语
- `create_random_popup()`: 创建随机激励语弹窗
- `start_infinite_popups()`: 启动无限弹窗循环

### `popup_window.py` - 弹窗显示

- `MotivationalPopup`: 单个激励语弹窗类
    - 随机位置显示
    - 自动调整大小
    - 置顶显示
- `PopupManager`: 弹窗管理器
    - 管理多个弹窗
    - 追踪活动弹窗数量

### `color_generator.py` - 颜色生成

- `generate_bright_color()`: 生成随机亮色
- `calculate_luminance()`: 计算颜色亮度
- `get_contrasting_text_color()`: 生成高对比度文字颜色
- `generate_color_pair()`: 生成背景+文字颜色配对

## 🎨 配色原理

程序使用 HSV 颜色空间生成鲜艳的背景色：

- **色相 (H)**: 随机 (0-360°)
- **饱和度 (S)**: 0.5-1.0 (高饱和度)
- **明度 (V)**: 0.7-1.0 (亮色)

文字颜色根据背景亮度自动选择：

- 亮色背景 → 黑色文字
- 暗色背景 → 白色文字

## 🔧 高级配置

### 调整弹窗样式

在 `popup_window.py` 中修改：

```python
# 字体设置
custom_font = tkfont.Font(family="Microsoft YaHei UI", size=14, weight="bold")

# 文本换行宽度
wraplength = 280

# 内边距
frame.pack(padx=20, pady=20)
```

### 调整随机位置范围

在 `MotivationalPopup._get_random_position()` 中修改边界值：

```python
max_x = max(0, screen_width - window_width - 50)
max_y = max(0, screen_height - window_height - 100)
```

## 🐛 常见问题

### Q: 程序运行后没有反应？

A: 检查是否安装了 Python 3.10+，确保 tkinter 可用（通常随 Python 一起安装）。

### Q: 弹窗被其他窗口遮挡？

A: 程序已设置 `'-topmost'` 属性，弹窗会置顶显示。如果仍被遮挡，请检查系统设置。

### Q: 如何快速退出程序？

A: 关闭任意一个弹窗窗口即可退出整个程序。

### Q: 想要更慢/更快的弹窗速度？

A: 修改 `main.py` 中的 `popup_interval` 参数（单位：毫秒）。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

```
MIT License

Copyright (c) 2025 yuniyouguan (niyouguanyu@gmail.com)

Permission is hereby granted, free of charge, to any person obtaining a copy...
```

## 💬 反馈

如果有任何问题或建议，请提交 Issue。

---

**Made with 💖 and ☕ | © 2025 yuniyouguan**

