
XAgent Integration with LLaMA 3 – Modified L3AGI Framework

Overview

This repository contains a modified version of the L3AGI framework where the original LangChain REACT Agent has been replaced with XAgent using LLaMA 3. The modifications include:
	•	Replacement of REACT Agent with a dict-style or class-based XAgentAdapter.
	•	Memory management using ChromaDB with HuggingFace embeddings instead of ZepMemory.
	•	Simplified conversational agents (conversational.py and dialogue_agents_with_tools.py) for asynchronous or synchronous interaction.
	•	Local dataset testing (test.py) and prompt-based demonstration (xagent_adapter.py).

⸻

✅ Modified Features

File: dialogue_agents_with_tools.py
Original: Used LangChain REACT Agent, ZepMemory, initialize_agent
Modified: Replaced with dict-style agent holding LLaMA 3, tools, system message, output parser, ChromaDB memory

File: conversational.py
Original: Used REACT Agent with streaming events, ZepMemory, callbacks
Modified: Replaced with XAgent conversational class using LLaMA 3 and local message history; memory stored in ChromaDB

File: test.py
Original: Tested dataset using ChatOpenAI
Modified: Uses agent_factory to create dict-style XAgent, runs local dataset queries, extracts responses directly from LLaMA 3

File: xagent_adapter.py
Original: N/A
Modified: Provides XAgentAdapter class with .run(query) method for prompt-based responses and history tracking

File: test_conversational_xagent.py
Original: N/A
Modified: Contains errorless test scripts calling XAgentAdapter.run() for multiple sample prompts

Key Enhancements:
	•	REACT Agent removed entirely
	•	ChromaDB + HuggingFace embeddings used for free, persistent memory
	•	Async-friendly conversational agent
	•	Prompt-based testing and demo queries
	•	Message history maintained for context

⸻

🛠 Installation Steps
	1.	Clone the repository

git clone <your_repo_url>
cd team-of-ai-agents

	2.	Create a virtual environment

python3 -m venv venv
source venv/bin/activate    # macOS/Linux
# venv\Scripts\activate     # Windows

	3.	Upgrade pip and install dependencies

pip install --upgrade pip
pip install -r requirements.txt

Dependencies include:
	•	langchain
	•	langchain-ollama (for Ollama LLaMA 3)
	•	langchain-huggingface (for HuggingFace embeddings)
	•	chromadb (for local vector store memory)
	•	asyncio (Python standard library)
	•	Any additional project-specific packages listed in requirements.txt

⚠️ Make sure sentence-transformers is installed for HuggingFace embeddings:

pip install sentence-transformers


⸻

🚀 Running the Code

1. Run the Adapter Demo

python xagent_adapter.py

	•	Demonstrates prompt-based responses using XAgentAdapter.run()
	•	Prints user queries and AI responses

2. Run the Conversational Agent Demo

python apps/server/agents/conversational/conversational.py

	•	Uses XAgentConversationalAgent
	•	Async conversation simulation with message history

3. Run the Test Script

python test_adapter.py

	•	Runs predefined prompts and assertions
	•	Checks that output contains expected responses
	•	Prints “Test passed” messages

4. Run Local Dataset Evaluation

python apps/server/test.py

	•	Uses agent_factory() with dict-style agent
	•	Generates responses for each local dataset query

5. Run Dialog Agent With Tools

python apps/server/agents/agent_simulations/agent/dialogue_agent_with_tools.py
     
	•	Initializes a dict-style XAgent with tools, system message, and output parser.
	•	Maintains message history for conversational context.
	•	Generates responses via .run() or .ask() method depending on implementation.


⚡ Notes
	•	The framework no longer depends on LangChain REACT Agent.
	•	Memory storage is free via Chroma + HuggingFace embeddings.
	•	Designed to be modular: you can replace tools, models, or memory backend easily.
	•	Async-compatible: conversational.py allows await agent.ask(user_input).

⸻
