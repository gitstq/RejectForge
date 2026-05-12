<div align="center">

# 🔨 RejectForge

**智能拒绝理由生成器** | **Intelligent Rejection Reason Generator**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.0-orange)](https://github.com/gitstq/RejectForge/releases)

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

RejectForge 是一个强大而有趣的 CLI 工具，帮助你在各种场景下生成**得体、优雅、有创意**的拒绝理由。

生活中总有些时刻，我们需要说"不"：
- 😅 不想参加的聚会，但不想伤害朋友感情
- 💼 工作负担已满，却不好意思拒绝新任务
- 💰 朋友借钱，但自己也不宽裕
- 💔 不想接受的约会，需要委婉表达
- 🎪 各种不想去的活动邀请

**RejectForge 帮你解决这些尴尬！** 我们提供多种语气、多种场景的拒绝理由，让你既能维护自己的边界，又能保持人际关系的和谐。

#### ✨ 自研差异化亮点

相比同类产品，RejectForge 具有以下独特优势：

1. **🌍 真正的多语言支持** - 简体中文、繁体中文、English 三种语言完整覆盖
2. **🎭 5种语气类型** - 从礼貌委婉到幽默风趣，满足不同关系需求
3. **📂 8大场景分类** - 工作、社交、约会、财务等全面覆盖
4. **🖥️ 精美TUI界面** - 基于 Rich 库打造的交互式终端体验
5. **📤 多格式导出** - Text、JSON、Markdown、YAML 一键导出
6. **🚀 API服务模式** - 可选 FastAPI 服务，支持远程调用
7. **💡 智能替代建议** - 拒绝的同时提供建设性的替代方案

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🌐 **多语言** | 支持简体中文、繁体中文、English |
| 🎭 **多语气** | 礼貌、幽默、直接、专业、同理心 |
| 📂 **多场景** | 工作、社交、约会、财务、邀请、请求、求助、其他 |
| 🖥️ **交互式TUI** | 美观的终端界面，操作简单直观 |
| 📤 **多格式导出** | 支持 Text、JSON、Markdown、YAML |
| 🚀 **API服务** | 内置 FastAPI 服务，支持 HTTP 调用 |
| 🧪 **完整测试** | 单元测试覆盖核心功能 |
| 📦 **易于安装** | pip 一键安装，开箱即用 |

### 🚀 快速开始

#### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

#### 安装

```bash
pip install rejectforge
```

#### 快速使用

```bash
# 启动交互式界面
rejectforge interactive

# 快速生成一个拒绝理由
rejectforge quick work --tone polite

# 生成多个理由并导出
rejectforge generate --category date --tone humorous --count 5 --export markdown

# 查看所有选项
rejectforge list

# 运行演示
rejectforge demo
```

### 📖 详细使用指南

#### 命令行参数

```bash
rejectforge generate [OPTIONS]

选项:
  -l, --language [zh_cn|zh_tw|en]     语言 (默认: zh_cn)
  -t, --tone [polite|humorous|direct|professional|empathetic]
                                      语气 (默认: polite)
  -c, --category [work|social|date|money|invitation|request|favor|other]
                                      场景 (默认: other)
  -n, --count INTEGER                 生成数量 1-10 (默认: 3)
  -x, --context TEXT                  自定义上下文
  --no-alternatives                   不包含替代建议
  -e, --export [text|json|markdown|yaml]
                                      导出格式
  -o, --output PATH                   输出文件路径
```

#### 使用示例

**场景1：礼貌拒绝工作请求**
```bash
rejectforge generate --category work --tone polite --count 3
```

**场景2：幽默拒绝社交邀请**
```bash
rejectforge generate --category social --tone humorous --count 5 --export markdown --output party.md
```

**场景3：直接拒绝借钱**
```bash
rejectforge quick money --tone direct
```

**场景4：带上下文的拒绝**
```bash
rejectforge generate --category request --tone empathetic --context "对方是我最好的朋友"
```

#### API 服务使用

启动服务：
```bash
python -m rejectforge.server
# 或使用 uvicorn
uvicorn rejectforge.server:app --reload
```

API 调用示例：
```bash
# 获取分类列表
curl http://localhost:8000/categories?language=zh_cn

# 生成拒绝理由
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"language":"zh_cn","tone":"polite","category":"work","count":3}'

# 随机生成
curl http://localhost:8000/random?language=zh_cn
```

### 💡 设计思路与迭代规划

#### 设计理念

RejectForge 的设计遵循以下原则：

1. **尊重与边界并存** - 拒绝不是伤害，而是对自己和他人负责
2. **情境适配** - 不同关系、不同场合需要不同的表达方式
3. **建设性拒绝** - 在说不的同时，提供替代方案或建议
4. **优雅与幽默** - 让尴尬的拒绝变得轻松一些

#### 技术选型

- **Python 3.8+** - 成熟稳定，生态丰富
- **Click** - 强大的 CLI 框架
- **Rich** - 现代化的终端美化库
- **Pydantic** - 数据验证和序列化
- **FastAPI** - 高性能的 API 框架
- **YAML** - 人类友好的数据格式

#### 后续迭代计划

- [ ] 添加更多语言支持（日语、韩语、西班牙语）
- [ ] 集成 AI 模型，支持自定义生成
- [ ] 添加 Web 界面
- [ ] 支持用户自定义理由库
- [ ] 添加历史记录功能
- [ ] 支持批量生成和模板

### 📦 打包与部署指南

#### 本地开发安装

```bash
git clone https://github.com/gitstq/RejectForge.git
cd RejectForge
pip install -e .
```

#### 运行测试

```bash
pytest tests/ -v
```

#### 构建分发包

```bash
python -m build
```

#### Docker 部署（可选）

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . /app
RUN pip install -e .

EXPOSE 8000
CMD ["uvicorn", "rejectforge.server:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

**提交规范：**
- 使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范
- 类型包括：`feat:`、`fix:`、`docs:`、`refactor:`、`test:`、`chore:`

**代码风格：**
- 遵循 PEP 8
- 使用 Black 格式化代码
- 添加适当的注释和文档字符串

### 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 繁體中文

### 🎉 項目介紹

RejectForge 是一個強大而有趣的 CLI 工具，幫助你在各種場景下生成**得體、優雅、有創意**的拒絕理由。

生活中總有些時刻，我們需要說「不」：
- 😅 不想參加的聚會，但不想傷害朋友感情
- 💼 工作負擔已滿，卻不好意思拒絕新任務
- 💰 朋友借錢，但自己也不寬裕
- 💔 不想接受的約會，需要委婉表達
- 🎪 各種不想去的活動邀請

**RejectForge 幫你解決這些尷尬！**

### ✨ 核心特性

- 🌐 **多語言支援** - 簡體中文、繁體中文、English
- 🎭 **多種語氣** - 禮貌委婉、幽默風趣、直接明了、專業正式、同理心
- 📂 **八大場景** - 工作、社交、約會、財務、邀請、請求、求助、其他
- 🖥️ **互動式TUI** - 美觀的終端介面
- 📤 **多格式匯出** - Text、JSON、Markdown、YAML

### 🚀 快速開始

```bash
# 安裝
pip install rejectforge

# 互動式介面
rejectforge interactive

# 快速生成
rejectforge quick work --tone polite

# 完整參數生成
rejectforge generate --language zh_tw --category date --tone humorous --count 5
```

### 📖 詳細使用指南

請參考上方簡體中文版本的完整文檔。

### 📄 開源協議

[MIT License](LICENSE)

---

## English

### 🎉 Introduction

RejectForge is a powerful and fun CLI tool that helps you generate **appropriate, elegant, and creative** rejection reasons for various scenarios.

There are moments in life when we need to say "no":
- 😅 Parties you don't want to attend but don't want to hurt friends' feelings
- 💼 Workload is full but feel embarrassed to refuse new tasks
- 💰 Friends asking to borrow money but you're not well-off either
- 💔 Unwanted dates that need to be declined gracefully
- 🎪 Various event invitations you want to skip

**RejectForge helps you solve these awkward situations!**

### ✨ Key Features

- 🌐 **Multi-language** - Simplified Chinese, Traditional Chinese, English
- 🎭 **Multiple Tones** - Polite, Humorous, Direct, Professional, Empathetic
- 📂 **8 Categories** - Work, Social, Dating, Money, Invitation, Request, Favor, Other
- 🖥️ **Interactive TUI** - Beautiful terminal interface
- 📤 **Multi-format Export** - Text, JSON, Markdown, YAML
- 🚀 **API Service** - Built-in FastAPI server

### 🚀 Quick Start

```bash
# Install
pip install rejectforge

# Interactive mode
rejectforge interactive

# Quick generate
rejectforge quick work --tone polite

# Full options
rejectforge generate --language en --category date --tone humorous --count 5
```

### 📖 Usage Guide

#### CLI Options

```bash
rejectforge generate [OPTIONS]

Options:
  -l, --language [zh_cn|zh_tw|en]     Language (default: zh_cn)
  -t, --tone [polite|humorous|direct|professional|empathetic]
                                      Tone (default: polite)
  -c, --category [work|social|date|money|invitation|request|favor|other]
                                      Category (default: other)
  -n, --count INTEGER                 Count 1-10 (default: 3)
  -x, --context TEXT                  Custom context
  -e, --export [text|json|markdown|yaml]
                                      Export format
```

#### API Usage

Start server:
```bash
uvicorn rejectforge.server:app --reload
```

API call:
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"language":"en","tone":"polite","category":"work","count":3}'
```

### 📄 License

[MIT License](LICENSE)

---

<div align="center">

Made with ❤️ by [gitstq](https://github.com/gitstq)

⭐ Star us on GitHub — it motivates us a lot!

</div>
