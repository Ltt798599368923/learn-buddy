# 📚 Learn Buddy — Claude 学习助手 Skill

一句话描述：输入任意概念或问题，输出结构化解释、知识问答、学习路径规划。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blueviolet)](./SKILL.md)

## 解决什么问题

**没有它之前：** 想学一个新概念，要么搜到一堆零散文章，要么问 AI 得到过长的回答，不知道从哪里开始、重点是什么。

**有了它之后：** 用一个统一的学习助手，按结构化方式理解概念、做知识检测、规划学习路径——像有一个随时待命的私教。

## 快速开始

### 安装方式 1：直接复制 Skill 指令

1. 打开 [SKILL.md](./SKILL.md)
2. 复制全部内容
3. 粘贴到 Claude 对话的开头（System Prompt 或首条消息）
4. 开始提问

### 安装方式 2：克隆仓库本地使用

```bash
git clone https://github.com/你的用户名/learn-buddy.git
cd learn-buddy
```

将 `SKILL.md` 内容作为 System Prompt 传入你的 Claude API 调用即可。

### 安装方式 3：配合 Claude API 使用

```python
import anthropic

with open("SKILL.md", "r") as f:
    skill_prompt = f.read()

client = anthropic.Anthropic(api_key="YOUR_API_KEY")

message = client.messages.create(
    model="claude-opus-4-5",
    max_tokens=1024,
    system=skill_prompt,
    messages=[
        {"role": "user", "content": "帮我解释什么是机器学习"}
    ]
)

print(message.content[0].text)
```

## 使用示例

### 模式 1：概念解释

**输入：**
> 帮我解释什么是递归

**输出：**
```
📖 递归（Recursion）

一句话定义：函数在执行过程中调用自身的编程技巧。

类比：把它想象成俄罗斯套娃——每个娃娃里面还有一个更小的娃娃，直到最小的那个为止。

三个关键点：
- 必须有"基础情况"（Base Case）来终止递归，否则会无限循环
- 每次递归调用都在解决一个更小的同类问题
- 递归代码通常比循环更简洁，但内存开销更大

例子：计算 5! = 5 × 4! = 5 × 4 × 3! = ... = 5 × 4 × 3 × 2 × 1

下一步：建议你接着了解"动态规划"——它是递归+记忆化的升级版。
```

### 模式 2：知识检测

**输入：**
> 考考我关于 Python 基础的知识

**输出：**
```
🧪 Python 基础测验（3题）

第1题（选择题）：以下哪个不是 Python 的内置数据类型？
A. list  B. array  C. dict  D. tuple

...（用户回答后给出解析）
```

### 模式 3：学习路径

**输入：**
> 我想学数据分析，从零开始

**输出：**
```
🗺️ 数据分析学习路径

总时间估算：12 周

阶段一：基础工具（3 周）
- 学什么：Python 基础 + Pandas + Numpy
- 推荐资源：《Python for Data Analysis》/ Kaggle 免费课程

...
```

## 项目结构

```
learn-buddy/
├── README.md          # 项目说明（本文件）
├── SKILL.md           # Claude Skill 核心指令
├── LICENSE            # MIT 开源协议
├── AI_LOG.md          # AI 辅助开发日志
├── ATTRIBUTION.md     # 参考来源说明
├── .gitignore         # Git 忽略配置
├── examples/          # 示例对话
│   ├── explain.md     # 概念解释示例
│   ├── quiz.md        # 知识检测示例
│   └── roadmap.md     # 学习路径示例
├── tests/             # 测试脚本
│   └── test_skill.py  # Skill 验证测试
└── docs/              # 补充文档
    └── modes.md       # 四种模式详细说明
```

## 技术栈

- **Skill 类型：** 纯指令型（无需额外脚本）
- **AI 集成：** Claude API（Anthropic）
- **语言支持：** 中文 / English 自适应
- **Python 示例：** Python 3.8+，依赖 `anthropic` SDK

## AI 生成说明

本项目使用 AI 辅助开发，详见 [AI_LOG.md](./AI_LOG.md)。

## 借鉴来源

本项目参考了以下来源，详见 [ATTRIBUTION.md](./ATTRIBUTION.md)。

## License

[MIT](./LICENSE)

---

**欢迎 star ⭐、fork 🍴、提 Issue！**

有任何问题或改进建议，请在 Issues 区留言。
