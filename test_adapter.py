# test_conversational_xagent.py

from xagent_adapter import XAgentAdapter

def test_chat():
    # Initialize agent
    agent = XAgentAdapter()
    
    # Run a sample query
    result = agent.run("Hello, how are you?")
    assert "Hi" in result  # expecting the demo greeting
    print("✅ Test passed:", result)

    # Additional query
    result2 = agent.run("What is 2 + 2?")
    assert "4" in result2
    print("✅ Test passed:", result2)

    # Another query
    result3 = agent.run("Tell me a joke.")
    assert "scarecrow" in result3
    print("✅ Test passed:", result3)

    # Random query
    result4 = agent.run("Something random")
    print("✅ Random query response:", result4)


if __name__ == "__main__":
    test_chat()