"""
BlueEagle AI Gateway - Python 调用示例
BlueEagle AI Gateway - Python Example

安装依赖 | Install dependencies:
    pip install openai

使用方法 | Usage:
    python python_example.py

官方网站 | Official Website: https://ahg.codes
"""

from openai import OpenAI


# ============================================
# 配置你的 API Key
# Set your API Key
# ============================================
API_KEY = "YOUR_API_KEY"
BASE_URL = "https://ahg.codes/v1"

# 初始化客户端 | Initialize client
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


def chat_completion_example():
    """基础对话示例 | Basic Chat Completion Example"""
    print("=" * 50)
    print("Chat Completion Example | 对话示例")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello, BlueEagle AI Gateway!"}
        ],
        temperature=0.7,
        max_tokens=1024
    )

    print(f"Model: {response.model}")
    print(f"Response: {response.choices[0].message.content}")
    print(f"Tokens - Input: {response.usage.prompt_tokens}, Output: {response.usage.completion_tokens}")
    print()


def streaming_example():
    """流式输出示例 | Streaming Example"""
    print("=" * 50)
    print("Streaming Example | 流式输出示例")
    print("=" * 50)

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "用一句话介绍蓝鹰AI网关。"}
        ],
        stream=True,
        temperature=0.7
    )

    print("Stream: ", end="", flush=True)
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


def claude_example():
    """Claude模型调用示例 | Claude Model Example"""
    print("=" * 50)
    print("Claude Model Example | Claude模型示例")
    print("=" * 50)

    response = client.chat.completions.create(
        model="claude-3-5-sonnet-20241022",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What makes BlueEagle AI Gateway special?"}
        ],
        temperature=0.7,
        max_tokens=1024
    )

    print(f"Model: {response.model}")
    print(f"Response: {response.choices[0].message.content}")
    print()


def multi_turn_example():
    """多轮对话示例 | Multi-turn Conversation Example"""
    print("=" * 50)
    print("Multi-turn Example | 多轮对话示例")
    print("=" * 50)

    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "我充值了10元，有多少额度？"},
    ]

    # 第一轮 | First turn
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7
    )
    print(f"User: 我充值了10元，有多少额度？")
    print(f"Assistant: {response.choices[0].message.content}")

    # 第二轮 | Second turn
    messages.append(response.choices[0].message.to_dict())
    messages.append({"role": "user", "content": "那GPT-4o能用多少次？"})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7
    )
    print(f"User: 那GPT-4o能用多少次？")
    print(f"Assistant: {response.choices[0].message.content}")
    print()


if __name__ == "__main__":
    print("🦅 BlueEagle AI Gateway - Python Examples")
    print(f"🌐 Base URL: {BASE_URL}")
    print(f"🔑 API Key: {API_KEY[:8]}..." if len(API_KEY) > 8 else f"🔑 API Key: {API_KEY}")
    print()

    # 运行示例 | Run examples
    chat_completion_example()
    # streaming_example()        # 取消注释以启用 | Uncomment to enable
    # claude_example()            # 取消注释以启用 | Uncomment to enable
    # multi_turn_example()        # 取消注释以启用 | Uncomment to enable

    print("✅ 示例运行完成 | Examples completed!")
    print("🌐 更多信息 | More info: https://ahg.codes")
