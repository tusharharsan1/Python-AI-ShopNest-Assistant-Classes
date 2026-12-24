from pydantic_ai import Agent

NEED = "I need a phone for photos, not more than 300. Suggest one, in two sentences."
CHEAPER = "Can you find something cheaper?"

agent = Agent("google:gemini-3.5-flash-lite")

first = agent.run_sync(NEED)
print(first.output, "\n   tokens:", first.usage.input_tokens, "in,", first.usage.output_tokens, "out\n")

second = agent.run_sync(CHEAPER, conversation=first.conversation)
print(second.output)
