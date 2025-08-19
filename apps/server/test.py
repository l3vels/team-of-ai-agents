from langchain_community.llms import Ollama

# -------------------------------
# Agent Factory using LLaMA 3 (XAgent)
# -------------------------------
def agent_factory():
    llm = Ollama(model="llama3")  # updated class
    
    from langchain_community.llms import Ollama

# -------------------------------
# Define system message and output parser
# -------------------------------
system_message = "You are a helpful LLaMA 3 AI assistant."

class ConvoOutputParser:
    def parse(self, text):
        # Simple pass-through parser; customize if needed
        return text

# -------------------------------
# Define minimal tools
# -------------------------------
def get_tools(names):
    return [{"name": "echo", "func": lambda x: x, "description": "Echo input"}]

# -------------------------------
# Agent Factory using LLaMA 3 (XAgent)
# -------------------------------
def agent_factory():
    llm = Ollama(model="llama3")
    
    agent = {
        "llm": llm,
        "tools": get_tools(["echo"]),
        "system_message": system_message,
        "output_parser": ConvoOutputParser(),
        "max_iterations": 5,
    }
    return agent

# -------------------------------
# Local dataset evaluation
# -------------------------------
local_dataset = [
    {"input": "Hello, how are you?", "expected_output": "Hi! I'm good."},
    {"input": "What is 2 + 2?", "expected_output": "4"},
]

for example in local_dataset:
    agent = agent_factory()  # creates XAgent with LLaMA 3
    output = agent["llm"].generate([example["input"]])  # pass a list
    print("Output:", output.generations[0][0].text)  # extract the text from the response