from llm.openrouter import OpenRouterLLM

llm = OpenRouterLLM()

response = llm.generate(
    "What is Python?"
)

print(response)