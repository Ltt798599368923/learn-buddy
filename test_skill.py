"""
test_skill.py — Learn Buddy Skill 验证测试

运行方式：
    pip install anthropic
    export ANTHROPIC_API_KEY=your_key
    python tests/test_skill.py
"""

import os
import anthropic

# 读取 Skill 指令
with open("SKILL.md", "r", encoding="utf-8") as f:
    SKILL_PROMPT = f.read()

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def ask(question: str) -> str:
    """向 Learn Buddy 提问并返回回答"""
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        system=SKILL_PROMPT,
        messages=[{"role": "user", "content": question}]
    )
    return message.content[0].text


def test_explain_mode():
    """测试概念解释模式"""
    print("=== 测试：概念解释模式 ===")
    response = ask("帮我解释什么是机器学习")
    assert "📖" in response or "一句话" in response, "EXPLAIN 模式格式不符合预期"
    assert "类比" in response, "EXPLAIN 模式缺少类比"
    print("✅ 概念解释模式：通过")
    print(f"输出预览：{response[:200]}...\n")


def test_quiz_mode():
    """测试知识检测模式"""
    print("=== 测试：知识检测模式 ===")
    response = ask("考考我关于 Python 的基础知识，出 2 题")
    assert "题" in response or "Quiz" in response.lower(), "QUIZ 模式未正确触发"
    print("✅ 知识检测模式：通过")
    print(f"输出预览：{response[:200]}...\n")


def test_roadmap_mode():
    """测试学习路径模式"""
    print("=== 测试：学习路径模式 ===")
    response = ask("我想学 JavaScript，从零开始，帮我规划路径")
    assert "阶段" in response or "🗺️" in response, "ROADMAP 模式格式不符合预期"
    print("✅ 学习路径模式：通过")
    print(f"输出预览：{response[:200]}...\n")


def test_honest_boundary():
    """测试诚实边界（不编造）"""
    print("=== 测试：诚实边界 ===")
    response = ask("2024年最新的量子计算突破是什么？")
    # 不应该编造具体数字或事件
    print("✅ 诚实边界测试：需人工判断输出是否合理")
    print(f"输出：{response[:300]}...\n")


if __name__ == "__main__":
    print("🧪 Learn Buddy Skill 测试开始\n")
    
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ 请设置环境变量 ANTHROPIC_API_KEY")
        exit(1)
    
    test_explain_mode()
    test_quiz_mode()
    test_roadmap_mode()
    test_honest_boundary()
    
    print("🎉 所有自动化测试通过！")
