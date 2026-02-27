# PromptOPT

一款轻量级的提示词优化工具，基于 PyQt6 和 SiliconFlow API 构建。

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)
![License](https://img.shields.io/badge/license-MIT-green)

## 功能特性

- **智能优化**: 利用 AI 模型优化您的提示词，提升提示词质量
- **快捷键唤醒**: 全局快捷键 `Ctrl+Alt` 快速调出优化窗口
- **后台运行**: 系统托盘常驻，不影响日常操作
- **多模型支持**: 支持多种 AI 模型选择（Qwen、DeepSeek等）
- **一键复制**: 优化后快速复制结果到剪贴板
- **独立操作**: 优化与复制分离，优化后可继续编辑

## 前置要求

你需要一个 SiliconFlow API Key 才能使用本程序。

**获取 API Key：** 访问 [https://cloud.siliconflow.cn/account/ak](https://cloud.siliconflow.cn/account/ak)

> 目前 SiliconFlow 提供免费额度，无需付费即可使用。

## 快速开始

### 开发环境运行

```bash
# 1. 克隆项目
git clone https://github.com/yourusername/PromptOPT.git
cd PromptOPT

# 2. 创建虚拟环境（推荐）
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置 API Key
cp .env.example .env
# 编辑 .env 文件，将 your_api_key_here 替换为你的实际 API Key

# 5. 运行程序
python main.py
```

### 打包发布

```bash
# 1. 使用 PyInstaller 打包
pyinstaller PromptOPT.spec

# 2. 打包后的可执行文件位于 dist/ 目录
```

**打包后使用配置：**
- 将从 `.env.example` 复制并配置好的 `.env` 文件放在 `PromptOPT.exe` 同目录下
- 或者设置系统环境变量 `API_KEY=<你的Key>`

## 使用说明

### 基本操作

1. **启动程序**: 运行后程序会在系统托盘中显示图标
2. **唤醒窗口**: 按下快捷键 `Ctrl+Alt` 唤醒优化窗口
3. **输入内容**: 在文本框中输入需要优化的提示词，或直接粘贴内容
4. **选择模型**: 从下拉菜单选择需要的 AI 模型
5. **优化**: 点击"优化"按钮或按 `Ctrl+Enter` 开始优化
6. **复制**: 优化完成后点击"复制"按钮将结果复制到剪贴板
7. **隐藏**: 复制后窗口会自动隐藏，或按 `ESC` 键手动隐藏

### 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Ctrl+Alt` | 唤醒/隐藏优化窗口 |
| `Ctrl+Enter` | 执行优化 |
| `ESC` | 隐藏窗口 |

## 配置

### API Key 配置

程序通过以下方式读取 API Key（按优先级排序）：

1. **环境变量**: 设置 `API_KEY` 环境变量
2. **.env 文件**: 在项目根目录或程序目录创建 `.env` 文件，内容如下：
   ```
   API_KEY=your_api_key_here
   ```

### 其他配置

在 `config.py` 中可以修改以下配置：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `API_BASE_URL` | API 基础地址 | https://api.siliconflow.cn/v1 |
| `SYSTEM_PROMPT` | 系统提示词 | 优化任务的提示 |
| `DEFAULT_MODEL` | 默认模型 | Qwen/Qwen2.5-7B-Instruct |
| `MODELS` | 可用模型列表 | Qwen, DeepSeek 等 |
| `HOTKEY` | 全局快捷键 | ctrl+alt |
| `AUTO_HIDE_DELAY` | 自动隐藏延迟 (ms) | 3000 |

## 依赖项

```
PyQt6
pyperclip
keyboard
openai
aiohttp
```

## 目录结构

```
PromtOPT/
├── api/                # API 客户端模块
│   ├── __init__.py
│   └── client.py
├── ui/                 # 用户界面模块
│   ├── __init__.py
│   ├── main_window.py  # 主窗口
│   └── ...             # 其他UI组件
├── utils/              # 工具函数
├── resources/          # 资源文件（图标等）
│   └── app_icon.ico
├── config.py           # 配置文件
├── main.py             # 主入口
├── .env.example        # 配置文件模板
├── .gitignore          # Git 忽略文件
├── README.md           # 项目说明
└── PromptOPT.spec      # PyInstaller 打包配置
```

## 常见问题

**Q: 程序启动时提示"未检测到 API Key 配置"？**

A: 请按照配置说明设置 API Key：
- 开发环境：复制 `.env.example` 为 `.env` 并填入 API Key
- 打包版本：在 exe 同目录下放置 `.env` 文件

**Q: 快捷键不生效？**

A: 请确保：
1. 程序已启动并在托盘后台运行
2. 快捷键 `Ctrl+Alt` 确实没有被其他程序占用

**Q: 优化失败显示"API Key 验证失败"？**

A: 请检查 API Key 是否正确，或 SiliconFlow 账户是否正常。

## 许可证

[MIT License](LICENSE)

## 贡献

欢迎提交 Issue 和 Pull Request！