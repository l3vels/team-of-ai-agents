import asyncio
from langchain_community.llms import Ollama

# -------------------------------
# System message and output parser
# -------------------------------
system_message = "You are a helpful LLaMA 3 AI assistant."

class ConvoOutputParser:
    def parse(self, text):
        # Simple pass-through parser
        return text

# -------------------------------
# Minimal tools
# -------------------------------
def get_tools(names):
    return [
        {"name": "echo", "func": lambda x: x, "description": "Echo input"}
    ]

# -------------------------------
# Agent Factory using XAgent
# -------------------------------
def agent_factory():
    llm = Ollama(model="llama3")  # XAgent LLaMA 3

    agent = {
        "llm": llm,
        "tools": get_tools(["echo"]),
        "system_message": system_message,
        "output_parser": ConvoOutputParser(),
        "max_iterations": 5,
    }
    return agent

# -------------------------------
# Standalone Conversational Agent
# -------------------------------
class XAgentConversationalAgent:
    def __init__(self):
        self.agent = agent_factory()
        self.message_history = []

    async def ask(self, user_input: str):
        # Preserve conversation history
        self.message_history.append(user_input)
        prompt = "\n".join(self.message_history)

        # Generate response from XAgent
        response_obj = self.agent["llm"].generate([prompt])
        response_text = response_obj.generations[0][0].text

        # Add AI response to history
        self.message_history.append(response_text)
        return response_text

# -------------------------------
# Local test run
# -------------------------------
async def main():
    agent = XAgentConversationalAgent()

    test_inputs = [
        "Hello, how are you?",
        "What is 2 + 2?",
        "Tell me a joke."
    ]

    for user_input in test_inputs:
        response = await agent.ask(user_input)
        print(f"User: {user_input}")
        print(f"AI: {response}")
        print("-" * 40)

if __name__ == "__main__":
    asyncio.run(main())