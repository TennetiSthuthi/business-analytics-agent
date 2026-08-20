print("Starting...")

from agent import agent

print("Agent loaded.")

result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Which product generated the most profit?"
        }
    ]
})

print("Response received:")
print(result["messages"][-1].content)