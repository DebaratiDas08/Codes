import anthropic
from anthropic import beta_tool

client = anthropic.Anthropic()


@beta_tool
def get_weather(location: str, unit: str = "celsius") -> str:
    """Get current weather for a location.

    Args:
        location: City and state, e.g., San Francisco, CA.
        unit: Temperature unit, either "celsius" or "fahrenheit".
    """
    return f"72°F (22°C) and sunny in {location}"


@beta_tool
def calculate(expression: str) -> str:
    """Evaluate a mathematical expression.

    Args:
        expression: A valid Python math expression, e.g., '2 + 2' or '10 * 5'.
    """
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def run_agent(user_message: str) -> str:
    print(f"User: {user_message}\n")

    runner = client.beta.messages.tool_runner(
        model="claude-opus-4-7",
        max_tokens=16000,
        thinking={"type": "adaptive"},
        tools=[get_weather, calculate],
        messages=[{"role": "user", "content": user_message}],
    )

    final_text = []
    for message in runner:
        for block in message.content:
            if block.type == "text" and block.text:
                final_text.append(block.text)

    response = "\n".join(final_text)
    print(f"Agent: {response}\n")
    return response


if __name__ == "__main__":
    run_agent("What's the weather in Paris? Also, what is 123 * 456?")
