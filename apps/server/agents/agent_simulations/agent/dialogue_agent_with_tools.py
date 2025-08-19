import asyncio
from typing import List, Optional
from langchain_community.llms import Ollama
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.schema import AIMessage

# -------------------------------
# System message
# -------------------------------
system_message = "You are a helpful LLaMA 3 AI assistant."

# -------------------------------
# Minimal tools
# -------------------------------
class ConvoOutputParser:
    def parse(self, text):
        # Simple pass-through parser
        return text

def get_tools(names):
    return [
        {"name": "echo", "func": lambda x: x, "description": "Echo input"}
    ]

# -------------------------------
# DialogueAgentWithTools class using dict-style agent
# -------------------------------
class DialogueAgentWithTools:
    def __init__(
        self,
        tools: Optional[List] = None,
        model: Optional[Ollama] = None,
        memory_dir: str = "./chroma_db"
    ):
        self.model = model or Ollama(model="llama3")
        self.tools = tools or get_tools(["echo"])
        self.message_history = []

        # Initialize ChromaDB memory with HuggingFace embeddings
        self.memory = Chroma(
            embedding_function=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2"),
            collection_name="conversational_memory",
            persist_directory=memory_dir
        )

        # Dict-style agent components
        self.agent = {
            "llm": self.model,
            "tools": self.tools,
            "system_message": system_message,
            "output_parser": ConvoOutputParser(),
            "max_iterations": 5,
        }

    async def ask(self, user_input: str) -> str:
        # Store user input in Chroma memory
        self.memory.add_texts([user_input])

        # Build prompt from message history
        context = "\n".join(self.message_history)
        prompt = f"{context}\nUser: {user_input}"

        # Generate response using the model directly
        response_obj = self.agent["llm"].generate([prompt])
        response_text = response_obj.generations[0][0].text

        # Add response to history and memory
        self.message_history.append(user_input)
        self.message_history.append(response_text)
        self.memory.add_texts([response_text])

        # Wrap in AIMessage (optional)
        return AIMessage(content=response_text).content

# -------------------------------
# Local test run
# -------------------------------
async def main():
    agent = DialogueAgentWithTools()

    test_inputs = [
        "Hello, how are you?",
        "What is 2 + 2?",
        "Tell me a joke."
    ]

    for user_input in test_inputs:
        response = await agent.ask(user_input)
        print(f"User: {user_input}")
        print(f"AI: {response}")
        print("-" * 50)

if __name__ == "__main__":
    asyncio.run(main())