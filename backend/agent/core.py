import json
from openai import OpenAI
from backend.config import OPENAI_API_KEY, MODEL, MAX_STEPS
from backend.agent.memory import memory
from backend.agent.tools import calculator, search
from backend.agent.schema import TOOLS_SCHEMA

client = OpenAI(api_key=OPENAI_API_KEY)

TOOLS_MAP = {
    "calculator": calculator,
    "search": search
}

SYSTEM_PROMPT = """
你是一个自主Agent，可以：
- 思考（Thought）
- 调用工具（Action）
- 根据结果继续思考

规则：
- 如果需要计算或查信息，必须调用工具
- 最终输出必须是 Final Answer
"""

def run_agent(user_input):
    memory.add("user", user_input)

    for step in range(MAX_STEPS):
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + memory.get(),
            tools=TOOLS_SCHEMA,
            tool_choice="auto"
        )

        msg = response.choices[0].message

        if msg.tool_calls:
            tool_call = msg.tool_calls[0]
            tool_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            result = TOOLS_MAP[tool_name](**args)

            memory.add("assistant", f"[调用工具]{tool_name}")
            memory.add("tool", result)
            continue

        content = msg.content or ""

        if "Final Answer" in content:
            return content

        memory.add("assistant", content)

    return "未在限定步骤内完成"
