from deepagents import create_deep_agent

def weather(city: str):
    return f"Sunny in {city}"

agent = create_deep_agent(
    model="google_genai:gemini-3.5-flash",
    tools=[weather],
    system_prompt="You are a helpful assistant",
)

print(agent.invoke({"messages": [{"role": "user", "content": "weather in SF"}]}))