# 🤖 QNA Chatbot Using LangChain

An AI-powered Question Answering Chatbot built using **LangChain, Groq, Google Search, LangGraph, and Streamlit**.

This project demonstrates how to build an AI agent that can answer questions, search Google for external information, maintain conversation context, and interact with users through a web-based chat interface.

## ✨ Features

- **LLM Integration:** Uses Groq's `openai/gpt-oss-120b` model.
- **Google Search Tool:** Enables the agent to search Google for relevant information.
- **AI Agent:** Built using LangChain's `create_agent()` function.
- **Conversation Memory:** Uses LangGraph's `MemorySaver` to maintain conversation state.
- **Interactive Web Interface:** Developed using Streamlit.
- **Chat History:** Stores user and assistant messages using Streamlit session state.
- **Streaming Configuration:** Configured to support streaming responses from the LLM.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and agent creation |
| Groq | LLM inference |
| Google Search | External information retrieval |
| LangGraph | Agent workflow and memory |
| Streamlit | Web interface |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
QNA-CHATBOT-USING-LANGCHAIN/
│
├── QNA_CHATBOT.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Prashu945414/QNA-CHATBOT-USING-LANGCHAIN.git
```

Navigate to the project directory:

```bash
cd QNA-CHATBOT-USING-LANGCHAIN
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

Activate the virtual environment on Windows:

```bash
env\Scripts\activate
```

### 3. Install Dependencies

Install the required packages using the provided requirements file:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Configure any additional credentials required by your Google Search package.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run QNA_CHATBOT.py
```

The chatbot will open in your web browser.

## 🧠 How It Works

The chatbot follows an agent-based workflow:

1. The user enters a question through the Streamlit chat interface.
2. The question is passed to the LangChain agent.
3. The Groq LLM processes the question.
4. If external information is required, the agent can use the Google Search tool.
5. Google Search returns relevant information to the agent.
6. The LLM generates a response.
7. LangGraph maintains the conversation state using a thread ID.
8. The response is displayed in the Streamlit chat interface.

## 🔍 Google Search Integration

The project uses a custom LangChain tool to integrate Google Search with the AI agent.

```python
@tool
def google_search(query: str) -> str:
    """Search Google for information about a given query."""
    return search.run(query)
```

This allows the agent to retrieve external information when needed instead of relying only on the model's training knowledge.

## 💾 Conversation Memory

The chatbot uses LangGraph's `MemorySaver` to maintain conversation checkpoints.

```python
memory = MemorySaver()
```

A thread ID is used to identify the conversation:

```python
config = {
    "configurable": {
        "thread_id": "1"
    }
}
```

This allows the agent to retain context across multiple questions in the same conversation.

**Note:** `MemorySaver` stores conversation state in memory. The saved state is not permanent and may be lost when the application restarts.

## 🌐 Web Interface

The user interface is built using Streamlit and provides:

- Chat input for asking questions
- User and assistant message display
- Conversation history
- Interactive question-answering experience

## 🚀 Future Improvements

- Implement complete token-by-token streaming in the chat interface.
- Add persistent conversation storage using PostgreSQL.
- Support multiple conversation threads.
- Add a clear chat history option.
- Display Google Search sources and citations.
- Improve error handling and loading indicators.
- Deploy the application online.

## 📚 Learning Outcomes

Through this project, I explored:

- Working with Large Language Models
- Building AI agents using LangChain
- Creating custom tools for agents
- Integrating Google Search with an LLM
- Managing conversation state using LangGraph
- Building interactive AI applications using Streamlit
- Managing API keys using environment variables

## 👨‍💻 Author

**Prashu Tiwari**

GitHub: [@Prashu945414](https://github.com/Prashu945414)

This project was developed as a learning project to explore AI agents, LLM integration, tool calling, memory, and interactive AI applications.
