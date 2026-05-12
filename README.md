# 🔨 RejectForge

智能拒绝理由生成器 - Intelligent Rejection Reason Generator

一个强大而有趣的CLI工具，帮助你在各种场景下生成得体的拒绝理由。

## ✨ 功能特性

- 🌍 **多语言支持** - 简体中文、繁体中文、English
- 🎭 **多种语气** - 礼貌委婉、幽默风趣、直接明了、专业正式、同理心
- 📂 **场景分类** - 工作、社交、约会、财务、邀请等多种场景
- 🖥️ **交互式TUI** - 美观的终端界面，操作简单
- 📤 **多格式导出** - 支持 Text、JSON、Markdown、YAML
- 🚀 **API服务** - 可选的 FastAPI 服务接口
- 🧪 **完整测试** - 单元测试覆盖核心功能

## 🚀 快速开始

### 安装

```bash
pip install rejectforge
```

### 基本使用

```bash
# 交互式模式
rejectforge interactive

# 快速生成
rejectforge quick work --tone polite

# 完整参数生成
rejectforge generate --language zh_cn --tone humorous --category date --count 5

# 查看演示
rejectforge demo
```

## 📖 详细文档

详见项目文档。

## 📄 许可证

MIT License
