# LLM
# Streaming
# Tool = Google Search Tool
# Agent 
# Memory
# Web Interface

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_cloro import CloroGoogleSearch
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver  # Stores conversation checkpoints in memory.
from langchain_core.tools import tool
import streamlit as st

llm = ChatGroq(model="openai/gpt-oss-120b", streaming= True)
search = CloroGoogleSearch()

@tool
def google_search(query: str) -> str:
    """Search Google for information about a given query."""
    return search.run(query)

tools = [google_search]

if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.history=[]

agent = create_agent(
    model = llm,
    tools = tools,
    checkpointer = st.session_state.memory,
    system_prompt = "you are ai agent and can search on google as well"
)

# Building Web Interface
st.subheader("QNA BOT")

for message in st.session_state.history:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("ASK ANYTHING ?")
if query:
    st.chat_message("user").markdown(query)
    st.session_state.history.append({"role": "ai", "content": query})

    response = agent.invoke(
        {"messages": [{"role": "user", "content": query}]},
        config={"configurable": {"thread_id":"1"}},
        stream_mode="messages"
    )
    
    ai_container = st.chat_message("ai")
    with ai_container:
        space = st.empty()
        
        message = ""
        
        for chunk in response:
            message = message + chunk[0].text
            space.write(message)
            
        st.session_state.history.append({"role": "ai", "content": message})
