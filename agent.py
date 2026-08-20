from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import AIMessage
from langgraph.prebuilt import ToolNode, tools_condition

from tools import analyze_sales_data


# Connect to our local Llama model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Give the LLM access to our business tool
tools = [analyze_sales_data]
llm_with_tools = llm.bind_tools(tools, tool_choice="auto")


# LLM node
def chatbot(state: MessagesState):
    # If the last message is a tool result,
    # return the tool result directly.
    if state["messages"][-1].type == "tool":
        return {
            "messages": [
                AIMessage(content=state["messages"][-1].content)
            ]
        }

    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


# Create LangGraph
graph = StateGraph(MessagesState)

# Add nodes
graph.add_node("chatbot", chatbot)
graph.add_node("tools", ToolNode(tools))

# Start → chatbot
graph.add_edge(START, "chatbot")

# Decide: use tool or finish
graph.add_conditional_edges(
    "chatbot",
    tools_condition
)

# Tool → chatbot
graph.add_edge("tools", END)

# Compile
agent = graph.compile()