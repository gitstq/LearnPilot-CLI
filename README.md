<div align="center">

# 🧭 LearnPilot-CLI

**轻量级终端 AI 交互式编程学习引擎**
**Lightweight Terminal AI Interactive Programming Learning Engine**

[![PyPI](https://img.shields.io/badge/PyPI-v1.0.0-blue)](https://pypi.org/project/learnpilot-cli/)
[![Python](https://img.shields.io/badge/Python-3.10+-green)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Zero Deps](https://img.shields.io/badge/Core-零依赖-brightgreen)]()

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

> **LearnPilot-CLI** 是一款专为开发者打造的轻量级终端编程学习引擎。它将 AI 智能辅导与交互式编程练习融为一体，让你在命令行中即可高效学习 Python、JavaScript、SQL 和 Go 四种主流编程语言。

无论你是刚入门的编程新手，还是想要巩固基础知识的开发者，LearnPilot-CLI 都能为你提供**沉浸式、零配置、即开即用**的学习体验。无需浏览器，无需繁重的 IDE，打开终端就能开始学习之旅。

**核心亮点：**
- 🔋 **零核心依赖** —— 仅依赖 Python 标准库，安装即用，绝不拖泥带水
- 🤖 **AI 可选接入** —— 支持 OpenAI / Anthropic / 本地 LLM，不配置也能完整学习
- 🎮 **游戏化设计** —— 挑战模式、成就系统、技能图谱，让学习充满乐趣
- 🌐 **多语言界面** —— 支持简体中文、English、日本語三种界面语言

---

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📚 **内置多语言课程** | 覆盖 Python / JavaScript / SQL / Go 四大语言，共 **34 个精心设计的练习** |
| 🎯 **交互式代码练习** | 在终端中直接编写代码，提交后即时验证结果，获得实时反馈 |
| 🧠 **AI 智能提示** | 接入 OpenAI / Anthropic / 本地 LLM，在卡壳时获取个性化的解题思路 |
| 📊 **学习进度追踪** | 自动记录学习轨迹，可视化技能图谱，清晰掌握成长路径 |
| 🏆 **挑战模式与成就** | 随机挑战模式 + 成就徽章系统，激发持续学习的动力 |
| 📝 **代码片段收藏** | 一键收藏优秀代码片段，添加个人笔记，构建专属知识库 |
| 🌐 **多语言界面** | 简体中文 / English / 日本語，自由切换 |
| 🎨 **TUI 仪表盘** | 精美的终端 UI，Rich 风格美化，学习体验赏心悦目 |

---

### 🚀 快速开始

#### 📋 环境要求

| 依赖项 | 最低版本 | 说明 |
|--------|---------|------|
| **Python** | 3.10+ | 核心运行环境（必需） |
| **Node.js** | 16+ | JavaScript 练习（可选） |
| **sqlite3** | 任意版本 | SQL 练习（可选，Python 内置） |
| **Go** | 1.18+ | Go 练习（可选） |

> 💡 **提示：** AI 功能为可选项。如需使用 AI 提示，请额外安装 `openai` 或 `anthropic` SDK。

#### 📦 安装方式

**方式一：通过 PyPI 安装（推荐）**

```bash
pip install learnpilot-cli
```

**方式二：通过 pipx 安装（隔离环境）**

```bash
pipx install learnpilot-cli
```

**方式三：从源码安装**

```bash
git clone https://github.com/gitstq/LearnPilot-CLI.git
cd LearnPilot-CLI
pip install -e .
```

**安装 AI 可选依赖（按需）**

```bash
# 支持 OpenAI
pip install "learnpilot-cli[openai]"

# 支持 Anthropic
pip install "learnpilot-cli[anthropic]"

# 安装所有可选依赖
pip install "learnpilot-cli[all]"
```

#### 🏃 运行你的第一个命令

```bash
# 查看所有可用课程
learnpilot list

# 启动交互式学习（自动推荐课程）
learnpilot start

# 直接进入 Python 基础课程
learnpilot course python-basics
```

---

### 📖 详细使用指南

#### 🔧 CLI 命令一览

| 命令 | 说明 | 示例 |
|------|------|------|
| `learnpilot start` | 启动交互式学习引导 | `learnpilot start` |
| `learnpilot list` | 列出所有可用课程 | `learnpilot list` |
| `learnpilot course <name>` | 进入指定课程 | `learnpilot course python-basics` |
| `learnpilot challenge` | 随机挑战模式 | `learnpilot challenge` |
| `learnpilot progress` | 查看学习进度 | `learnpilot progress` |
| `learnpilot stats` | 学习统计仪表盘 | `learnpilot stats` |
| `learnpilot config` | 配置 AI 提供商 | `learnpilot config` |
| `learnpilot export` | 导出学习记录 | `learnpilot export --format json` |

#### 📚 课程列表

| 课程名称 | 语言 | 练习数量 | 难度 |
|---------|------|---------|------|
| `python-basics` | Python | 10 | ⭐ 入门 |
| `javascript-basics` | JavaScript | 8 | ⭐ 入门 |
| `sql-basics` | SQL | 8 | ⭐⭐ 基础 |
| `go-basics` | Go | 8 | ⭐⭐ 基础 |

> 📊 共计 **34 个练习**，覆盖编程基础到中级进阶。

#### 🧠 AI 配置

AI 功能为**完全可选**，不配置也能使用全部课程功能。如需启用 AI 智能提示：

```bash
# 使用 OpenAI
learnpilot config --set ai.provider openai --set ai.openai_api_key sk-xxxx

# 使用 Anthropic
learnpilot config --set ai.provider anthropic --set ai.anthropic_api_key sk-ant-xxxx

# 使用本地 LLM（兼容 OpenAI API 格式）
learnpilot config --set ai.provider openai --set ai.openai_base_url http://localhost:8080/v1
```

#### 🎯 进阶用法

```bash
# 挑战模式 —— 随机抽取练习，测试综合能力
learnpilot challenge

# 查看详细学习进度与技能图谱
learnpilot progress

# 打开学习统计仪表盘
learnpilot stats

# 导出学习记录为 JSON 格式
learnpilot export --format json --output my_progress.json

# 导出为 CSV 格式（可用 Excel 打开）
learnpilot export --format csv --output my_progress.csv
```

---

### 💡 设计思路与迭代规划

**设计哲学：**

- 🪶 **轻量至上** —— 零核心依赖，Python 标准库即可运行，安装包体积极小
- 🧩 **模块化架构** —— 课程引擎、代码执行器、验证器、AI 提供商各司其职，易于扩展
- 🔒 **安全沙箱** —— 代码执行设有超时与资源限制，杜绝恶意代码风险
- 🎮 **游戏化激励** —— 通过成就系统和挑战模式，让学习像闯关一样有趣

**迭代规划：**

- [x] v1.0.0 —— 核心功能发布（四语言课程 + AI 提示 + 进度追踪）
- [ ] v1.1.0 —— 新增 Rust / TypeScript 课程，社区课程支持
- [ ] v1.2.0 —— Web 仪表盘，学习数据可视化
- [ ] v2.0.0 —— 插件系统，自定义课程编辑器，多人排行榜

---

### 📦 打包与部署指南

#### 构建 Wheel 包

```bash
pip install build
python -m build
```

构建产物位于 `dist/` 目录下。

#### 发布到 PyPI

```bash
pip install twine
twine upload dist/*
```

#### Docker 部署（可选）

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -e ".[all]"
ENTRYPOINT ["learnpilot"]
```

```bash
docker build -t learnpilot-cli .
docker run -it learnpilot-cli start
```

---

### 🤝 贡献指南

我们欢迎并感谢每一位贡献者！无论是提交 Bug、改进文档，还是添加新课程，你的参与都让 LearnPilot 变得更好。

**贡献流程：**

1. 🍴 **Fork** 本仓库
2. 🌿 **Clone** 到本地并创建特性分支：`git checkout -b feature/my-feature`
3. 💻 **开发** 你的功能或修复
4. ✅ **测试** 确保通过所有测试：`pytest`
5. 📝 **提交** 并推送：`git push origin feature/my-feature`
6. 🔀 发起 **Pull Request**

**开发环境搭建：**

```bash
git clone https://github.com/gitstq/LearnPilot-CLI.git
cd LearnPilot-CLI
pip install -e ".[dev]"
pytest
```

**代码规范：**

- 使用 **Ruff** 进行代码格式化与 lint 检查
- 使用 **mypy** 进行类型检查
- 使用 **pytest** 编写单元测试
- 提交前请确保 `pytest` 和 `ruff check` 均通过

---

### 📄 开源协议

本项目基于 **MIT License** 开源，详见 [LICENSE](LICENSE) 文件。

> 自由使用、修改、分发，但请保留原始版权声明。

---

<div align="center">

**⭐ 如果 LearnPilot-CLI 对你有帮助，欢迎给个 Star！**

Made with ❤️ by [LearnPilot Team](https://github.com/gitstq/LearnPilot-CLI)

</div>

---

## 繁體中文

### 🎉 專案介紹

> **LearnPilot-CLI** 是一款專為開發者打造的輕量級終端程式設計學習引擎。它將 AI 智慧輔導與互動式程式設計練習融為一體，讓你在命令列中即可高效學習 Python、JavaScript、SQL 和 Go 四種主流程式語言。

無論你是剛入門的程式設計新手，還是想要鞏固基礎知識的開發者，LearnPilot-CLI 都能為你提供**沉浸式、零配置、即開即用**的學習體驗。無需瀏覽器，無需繁重的 IDE，打開終端就能開始學習之旅。

**核心亮點：**
- 🔋 **零核心依賴** —— 僅依賴 Python 標準庫，安裝即用，絕不拖泥帶水
- 🤖 **AI 可選接入** —— 支援 OpenAI / Anthropic / 本地 LLM，不配置也能完整學習
- 🎮 **遊戲化設計** —— 挑戰模式、成就系統、技能圖譜，讓學習充滿樂趣
- 🌐 **多語言介面** —— 支援簡體中文、English、日本語三種介面語言

---

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📚 **內建多語言課程** | 涵蓋 Python / JavaScript / SQL / Go 四大語言，共 **34 個精心設計的練習** |
| 🎯 **互動式程式碼練習** | 在終端中直接編寫程式碼，提交後即時驗證結果，獲得即時回饋 |
| 🧠 **AI 智慧提示** | 接入 OpenAI / Anthropic / 本地 LLM，在卡關時獲取個性化的解題思路 |
| 📊 **學習進度追蹤** | 自動記錄學習軌跡，視覺化技能圖譜，清晰掌握成長路徑 |
| 🏆 **挑戰模式與成就** | 隨機挑戰模式 + 成就徽章系統，激發持續學習的動力 |
| 📝 **程式碼片段收藏** | 一鍵收藏優秀程式碼片段，新增個人筆記，建構專屬知識庫 |
| 🌐 **多語言介面** | 簡體中文 / English / 日本語，自由切換 |
| 🎨 **TUI 儀表板** | 精美的終端 UI，Rich 風格美化，學習體驗賞心悅目 |

---

### 🚀 快速開始

#### 📋 環境需求

| 依賴項 | 最低版本 | 說明 |
|--------|---------|------|
| **Python** | 3.10+ | 核心執行環境（必需） |
| **Node.js** | 16+ | JavaScript 練習（可選） |
| **sqlite3** | 任意版本 | SQL 練習（可選，Python 內建） |
| **Go** | 1.18+ | Go 練習（可選） |

> 💡 **提示：** AI 功能為可選項。如需使用 AI 提示，請額外安裝 `openai` 或 `anthropic` SDK。

#### 📦 安裝方式

**方式一：透過 PyPI 安裝（推薦）**

```bash
pip install learnpilot-cli
```

**方式二：透過 pipx 安裝（隔離環境）**

```bash
pipx install learnpilot-cli
```

**方式三：從原始碼安裝**

```bash
git clone https://github.com/gitstq/LearnPilot-CLI.git
cd LearnPilot-CLI
pip install -e .
```

**安裝 AI 可選依賴（按需）**

```bash
# 支援 OpenAI
pip install "learnpilot-cli[openai]"

# 支援 Anthropic
pip install "learnpilot-cli[anthropic]"

# 安裝所有可選依賴
pip install "learnpilot-cli[all]"
```

#### 🏃 執行你的第一個命令

```bash
# 查看所有可用課程
learnpilot list

# 啟動互動式學習（自動推薦課程）
learnpilot start

# 直接進入 Python 基礎課程
learnpilot course python-basics
```

---

### 📖 詳細使用指南

#### 🔧 CLI 命令一覽

| 命令 | 說明 | 範例 |
|------|------|------|
| `learnpilot start` | 啟動互動式學習引導 | `learnpilot start` |
| `learnpilot list` | 列出所有可用課程 | `learnpilot list` |
| `learnpilot course <name>` | 進入指定課程 | `learnpilot course python-basics` |
| `learnpilot challenge` | 隨機挑戰模式 | `learnpilot challenge` |
| `learnpilot progress` | 查看學習進度 | `learnpilot progress` |
| `learnpilot stats` | 學習統計儀表板 | `learnpilot stats` |
| `learnpilot config` | 設定 AI 提供者 | `learnpilot config` |
| `learnpilot export` | 匯出學習記錄 | `learnpilot export --format json` |

#### 📚 課程列表

| 課程名稱 | 語言 | 練習數量 | 難度 |
|---------|------|---------|------|
| `python-basics` | Python | 10 | ⭐ 入門 |
| `javascript-basics` | JavaScript | 8 | ⭐ 入門 |
| `sql-basics` | SQL | 8 | ⭐⭐ 基礎 |
| `go-basics` | Go | 8 | ⭐⭐ 基礎 |

> 📊 共計 **34 個練習**，涵蓋程式設計基礎到中級進階。

#### 🧠 AI 設定

AI 功能為**完全可選**，不設定也能使用全部課程功能。如需啟用 AI 智慧提示：

```bash
# 使用 OpenAI
learnpilot config --set ai.provider openai --set ai.openai_api_key sk-xxxx

# 使用 Anthropic
learnpilot config --set ai.provider anthropic --set ai.anthropic_api_key sk-ant-xxxx

# 使用本地 LLM（相容 OpenAI API 格式）
learnpilot config --set ai.provider openai --set ai.openai_base_url http://localhost:8080/v1
```

#### 🎯 進階用法

```bash
# 挑戰模式 —— 隨機抽取練習，測試綜合能力
learnpilot challenge

# 查看詳細學習進度與技能圖譜
learnpilot progress

# 開啟學習統計儀表板
learnpilot stats

# 匯出學習記錄為 JSON 格式
learnpilot export --format json --output my_progress.json

# 匯出為 CSV 格式（可用 Excel 開啟）
learnpilot export --format csv --output my_progress.csv
```

---

### 💡 設計思路與迭代規劃

**設計哲學：**

- 🪶 **輕量至上** —— 零核心依賴，Python 標準庫即可執行，安裝包體積極小
- 🧩 **模組化架構** —— 課程引擎、程式碼執行器、驗證器、AI 提供者各司其職，易於擴充
- 🔒 **安全沙箱** —— 程式碼執行設有逾時與資源限制，杜絕惡意程式碼風險
- 🎮 **遊戲化激勵** —— 透過成就系統和挑戰模式，讓學習像闖關一樣有趣

**迭代規劃：**

- [x] v1.0.0 —— 核心功能發佈（四語言課程 + AI 提示 + 進度追蹤）
- [ ] v1.1.0 —— 新增 Rust / TypeScript 課程，社群課程支援
- [ ] v1.2.0 —— Web 儀表板，學習資料視覺化
- [ ] v2.0.0 —— 外掛系統，自訂課程編輯器，多人排行榜

---

### 📦 打包與部署指南

#### 建構 Wheel 套件

```bash
pip install build
python -m build
```

建構產物位於 `dist/` 目錄下。

#### 發佈到 PyPI

```bash
pip install twine
twine upload dist/*
```

#### Docker 部署（可選）

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -e ".[all]"
ENTRYPOINT ["learnpilot"]
```

```bash
docker build -t learnpilot-cli .
docker run -it learnpilot-cli start
```

---

### 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！無論是提交 Bug、改進文件，還是新增新課程，你的參與都讓 LearnPilot 變得更好。

**貢獻流程：**

1. 🍴 **Fork** 本倉庫
2. 🌿 **Clone** 到本地並建立特性分支：`git checkout -b feature/my-feature`
3. 💻 **開發** 你的功能或修復
4. ✅ **測試** 確保通過所有測試：`pytest`
5. 📝 **提交** 並推送：`git push origin feature/my-feature`
6. 🔀 發起 **Pull Request**

**開發環境搭建：**

```bash
git clone https://github.com/gitstq/LearnPilot-CLI.git
cd LearnPilot-CLI
pip install -e ".[dev]"
pytest
```

**程式碼規範：**

- 使用 **Ruff** 進行程式碼格式化與 lint 檢查
- 使用 **mypy** 進行型別檢查
- 使用 **pytest** 撰寫單元測試
- 提交前請確保 `pytest` 和 `ruff check` 均通過

---

### 📄 開源協議

本專案基於 **MIT License** 開源，詳見 [LICENSE](LICENSE) 檔案。

> 自由使用、修改、分發，但請保留原始版權聲明。

---

<div align="center">

**⭐ 如果 LearnPilot-CLI 對你有幫助，歡迎給個 Star！**

Made with ❤️ by [LearnPilot Team](https://github.com/gitstq/LearnPilot-CLI)

</div>

---

## English

### 🎉 Introduction

> **LearnPilot-CLI** is a lightweight terminal-based programming learning engine built for developers. It seamlessly integrates AI-powered tutoring with interactive coding exercises, enabling you to efficiently learn Python, JavaScript, SQL, and Go — all from the comfort of your command line.

Whether you're a complete beginner or an experienced developer looking to brush up on fundamentals, LearnPilot-CLI delivers an **immersive, zero-config, ready-to-use** learning experience. No browser needed, no heavy IDE required — just open your terminal and start your learning journey.

**Key Highlights:**
- 🔋 **Zero Core Dependencies** — Runs entirely on the Python standard library; install and go
- 🤖 **Optional AI Integration** — Supports OpenAI / Anthropic / Local LLMs; fully functional without AI
- 🎮 **Gamified Experience** — Challenge mode, achievement system, and skill maps make learning fun
- 🌐 **Multilingual UI** — Available in Simplified Chinese, English, and Japanese

---

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📚 **Built-in Multilingual Courses** | Covers Python / JavaScript / SQL / Go with **34 carefully crafted exercises** |
| 🎯 **Interactive Coding Exercises** | Write code directly in the terminal with instant validation and real-time feedback |
| 🧠 **AI-Powered Hints** | Connect OpenAI / Anthropic / Local LLMs for personalized hints when you're stuck |
| 📊 **Progress Tracking** | Automatically records your learning journey with visualizable skill maps |
| 🏆 **Challenge Mode & Achievements** | Random challenges + badge system to keep you motivated |
| 📝 **Code Snippet Collection** | Save your best code snippets, add personal notes, and build your knowledge base |
| 🌐 **Multilingual Interface** | Simplified Chinese / English / Japanese — switch freely |
| 🎨 **TUI Dashboard** | Beautiful terminal UI with Rich-style formatting for an enjoyable learning experience |

---

### 🚀 Quick Start

#### 📋 Requirements

| Dependency | Minimum Version | Notes |
|-----------|----------------|-------|
| **Python** | 3.10+ | Core runtime (required) |
| **Node.js** | 16+ | JavaScript exercises (optional) |
| **sqlite3** | Any | SQL exercises (optional, bundled with Python) |
| **Go** | 1.18+ | Go exercises (optional) |

> 💡 **Tip:** AI features are entirely optional. To use AI hints, install the `openai` or `anthropic` SDK separately.

#### 📦 Installation

**Option 1: Install via PyPI (Recommended)**

```bash
pip install learnpilot-cli
```

**Option 2: Install via pipx (Isolated Environment)**

```bash
pipx install learnpilot-cli
```

**Option 3: Install from Source**

```bash
git clone https://github.com/gitstq/LearnPilot-CLI.git
cd LearnPilot-CLI
pip install -e .
```

**Install Optional AI Dependencies (As Needed)**

```bash
# OpenAI support
pip install "learnpilot-cli[openai]"

# Anthropic support
pip install "learnpilot-cli[anthropic]"

# All optional dependencies
pip install "learnpilot-cli[all]"
```

#### 🏃 Run Your First Commands

```bash
# List all available courses
learnpilot list

# Start interactive learning (auto-recommends courses)
learnpilot start

# Jump directly into the Python basics course
learnpilot course python-basics
```

---

### 📖 Detailed Usage Guide

#### 🔧 CLI Commands Reference

| Command | Description | Example |
|---------|-------------|---------|
| `learnpilot start` | Launch interactive learning guide | `learnpilot start` |
| `learnpilot list` | List all available courses | `learnpilot list` |
| `learnpilot course <name>` | Enter a specific course | `learnpilot course python-basics` |
| `learnpilot challenge` | Random challenge mode | `learnpilot challenge` |
| `learnpilot progress` | View learning progress | `learnpilot progress` |
| `learnpilot stats` | Learning statistics dashboard | `learnpilot stats` |
| `learnpilot config` | Configure AI provider | `learnpilot config` |
| `learnpilot export` | Export learning records | `learnpilot export --format json` |

#### 📚 Course List

| Course Name | Language | Exercises | Difficulty |
|------------|----------|-----------|------------|
| `python-basics` | Python | 10 | ⭐ Beginner |
| `javascript-basics` | JavaScript | 8 | ⭐ Beginner |
| `sql-basics` | SQL | 8 | ⭐⭐ Intermediate |
| `go-basics` | Go | 8 | ⭐⭐ Intermediate |

> 📊 A total of **34 exercises** covering programming fundamentals through intermediate topics.

#### 🧠 AI Configuration

AI features are **completely optional** — all course functionality works without any AI setup. To enable AI-powered hints:

```bash
# Use OpenAI
learnpilot config --set ai.provider openai --set ai.openai_api_key sk-xxxx

# Use Anthropic
learnpilot config --set ai.provider anthropic --set ai.anthropic_api_key sk-ant-xxxx

# Use a local LLM (OpenAI API-compatible)
learnpilot config --set ai.provider openai --set ai.openai_base_url http://localhost:8080/v1
```

#### 🎯 Advanced Usage

```bash
# Challenge mode — randomly selected exercises to test your skills
learnpilot challenge

# View detailed progress and skill map
learnpilot progress

# Open the learning statistics dashboard
learnpilot stats

# Export learning records as JSON
learnpilot export --format json --output my_progress.json

# Export as CSV (openable in Excel)
learnpilot export --format csv --output my_progress.csv
```

---

### 💡 Design Philosophy & Roadmap

**Design Principles:**

- 🪶 **Lightweight First** — Zero core dependencies; runs on the Python standard library with a tiny footprint
- 🧩 **Modular Architecture** — Course engine, code executor, validator, and AI provider are cleanly separated and easily extensible
- 🔒 **Secure Sandbox** — Code execution is subject to timeout and resource limits to prevent malicious code risks
- 🎮 **Gamification** — Achievement systems and challenge modes make learning feel like a game

**Roadmap:**

- [x] v1.0.0 — Core release (4-language courses + AI hints + progress tracking)
- [ ] v1.1.0 — Add Rust / TypeScript courses; community course support
- [ ] v1.2.0 — Web dashboard; learning data visualization
- [ ] v2.0.0 — Plugin system; custom course editor; multiplayer leaderboard

---

### 📦 Packaging & Deployment Guide

#### Build a Wheel Package

```bash
pip install build
python -m build
```

Build artifacts are located in the `dist/` directory.

#### Publish to PyPI

```bash
pip install twine
twine upload dist/*
```

#### Docker Deployment (Optional)

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -e ".[all]"
ENTRYPOINT ["learnpilot"]
```

```bash
docker build -t learnpilot-cli .
docker run -it learnpilot-cli start
```

---

### 🤝 Contributing

We welcome and appreciate every contributor! Whether it's reporting bugs, improving documentation, or adding new courses, your involvement makes LearnPilot better.

**Contribution Workflow:**

1. 🍴 **Fork** this repository
2. 🌿 **Clone** locally and create a feature branch: `git checkout -b feature/my-feature`
3. 💻 **Develop** your feature or fix
4. ✅ **Test** to ensure all tests pass: `pytest`
5. 📝 **Commit** and push: `git push origin feature/my-feature`
6. 🔀 Open a **Pull Request**

**Development Setup:**

```bash
git clone https://github.com/gitstq/LearnPilot-CLI.git
cd LearnPilot-CLI
pip install -e ".[dev]"
pytest
```

**Code Standards:**

- Use **Ruff** for code formatting and linting
- Use **mypy** for type checking
- Use **pytest** for unit tests
- Ensure both `pytest` and `ruff check` pass before submitting

---

### 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

> Free to use, modify, and distribute — please retain the original copyright notice.

---

<div align="center">

**⭐ If LearnPilot-CLI helps you, consider giving it a Star!**

Made with ❤️ by [LearnPilot Team](https://github.com/gitstq/LearnPilot-CLI)

</div>
