# ATTRIBUTION.md — 拿来说明

本文件说明 learn-buddy 项目中借鉴、参考、复用的外部资源，符合 Elite20 拿来主义原则。

---

## 1. Skill 指令结构

**参考来源：** Anthropic 官方 Prompt Engineering 文档
**链接：** https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview
**借鉴内容：** Skill 的角色定义方式（身份 → 能力 → 行为准则）
**修改情况：** 根据"学习助手"场景重新设计了所有内容，仅沿用了结构框架

---

## 2. README 模板结构

**参考来源：** Elite20 C5 挑战文档（C5.pdf）提供的标准 README 模板
**借鉴内容：** README 的必需章节（一句话描述、解决什么问题、快速开始、项目结构、技术栈）
**修改情况：** 填充了所有具体内容，增加了 Badge、示例对话等实际内容

---

## 3. Python API 示例代码

**参考来源：** Anthropic Python SDK 官方文档
**链接：** https://github.com/anthropics/anthropic-sdk-python
**借鉴内容：** `client.messages.create()` 的调用方式
**修改情况：** 加入了读取 SKILL.md 的文件操作逻辑

---

## 4. .gitignore 配置

**参考来源：** GitHub 官方 Python .gitignore 模板
**链接：** https://github.com/github/gitignore/blob/main/Python.gitignore
**借鉴内容：** Python 项目标准忽略配置
**修改情况：** 精简保留了常用部分，去掉了不相关条目

---

## 声明

本项目所有核心内容（Skill 指令逻辑、模式设计、示例对话）均为原创开发，
上述借鉴均已注明来源。如有遗漏，欢迎提 Issue 指出。
