class XAgentAdapter:
    def __init__(self):
        # Initialize any internal state if needed
        self.message_history = []

    def run(self, query: str) -> str:
        # Save query to history
        self.message_history.append(query)

        # Simple prompt-based responses
        if "hello" in query.lower() or "how are you" in query.lower():
            response = "Hi! I'm a demo AI. I'm doing well!"
        elif "2 + 2" in query:
            response = "2 + 2 equals 4."
        elif "joke" in query.lower():
            response = "Why did the scarecrow win an award? Because he was outstanding in his field!"
        else:
            response = "This is a sample response from XAgentAdapter."

        # Save response to history
        self.message_history.append(response)
        return response


# -------------------------------
# Test block
# -------------------------------
if __name__ == "__main__":
    adapter = XAgentAdapter()

    test_queries = [
        "Hello, how are you?",
        "What is 2 + 2?",
        "Tell me a joke.",
        "Something random"
    ]

    for q in test_queries:
        response = adapter.run(q)
        print(f"User: {q}")
        print(f"AI: {response}")
        print("-" * 40)