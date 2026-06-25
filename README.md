# 🤖 AI Search Agent

An intelligent conversational AI agent built using **LangChain v1**, **Groq**, and **Streamlit**. The application dynamically selects the appropriate search tool (Wikipedia or DuckDuckGo) using **LLM-powered Tool Calling** while maintaining conversational chat history.

---

## ✨ Features

- 🧠 Conversational AI Agent using LangChain v1
- 🔧 Dynamic Tool Calling
- 🌍 Wikipedia Integration
- 🔎 DuckDuckGo Web Search
- 💬 Multi-turn Conversation with Chat History
- ⚡ Groq LLM Integration
- 🎨 Interactive Streamlit Chat Interface
- 📌 Session-based Memory Management
- 🛠 Easily Extensible Tool Architecture

---

# 🏗 System Architecture

```text
                           User
                             │
                             ▼
                    Streamlit Chat UI
                             │
                             ▼
                   LangChain AI Agent
                             │
                ┌────────────┴────────────┐
                │                         │
                ▼                         ▼
        Wikipedia Tool          DuckDuckGo Tool
                │                         │
                └────────────┬────────────┘
                             ▼
                         Groq LLM
                             │
                             ▼
                      Final Response
```

---

# 🔄 Complete Workflow

## Step 1 — User Interaction

The user enters a question through the Streamlit chat interface.

Example:

```text
Who is Elon Musk?
```

---

## Step 2 — Store Conversation

The user message is stored inside **Streamlit Session State** to preserve chat history.

```python
st.session_state.messages.append(
    {
        "role": "user",
        "content": prompt
    }
)
```

---

## Step 3 — Pass Conversation to Agent

The complete conversation history is passed to the LangChain Agent.

```python
response = agent.invoke(
    {
        "messages": st.session_state.messages
    }
)
```

This allows the agent to generate context-aware responses.

---

## Step 4 — Agent Reasoning

The LangChain Agent analyzes the user query.

It decides:

- Can the LLM answer directly?
- Is external information required?
- Which tool should be called?

---

## Step 5 — Tool Calling

If external information is required, the agent automatically invokes the appropriate tool.

### Example 1

```
Question:
Who is Elon Musk?

↓

Agent

↓

Wikipedia Tool

↓

Wikipedia Result

↓

Groq LLM

↓

Final Answer
```

---

### Example 2

```
Question:
Latest AI News

↓

Agent

↓

DuckDuckGo Search

↓

Search Results

↓

Groq LLM

↓

Final Answer
```

---

### Example 3

```
Question:
Hello

↓

Agent

↓

No Tool Required

↓

Groq LLM

↓

Response
```

---

## Step 6 — Display Response

The generated answer is displayed inside the Streamlit chat interface.

```python
with st.chat_message("assistant"):
    st.write(answer)
```

---

## Step 7 — Save Assistant Response

The assistant response is stored in Session State.

```python
st.session_state.messages.append(
    {
        "role": "assistant",
        "content": answer
    }
)
```

This enables multi-turn conversations.

---

# 🧠 Tool Calling

The project demonstrates **LLM-powered Tool Calling**.

Instead of manually selecting a tool, the LLM reasons about the user's query and decides which tool should be executed.

Example:

| User Query | Tool Selected |
|------------|---------------|
| Who is Elon Musk? | Wikipedia |
| Latest AI News | DuckDuckGo |
| Weather Today | DuckDuckGo |
| Hello | No Tool |

---

# 💬 Conversation Memory

The application maintains conversation history using **Streamlit Session State**.

```python
st.session_state.messages
```

Each interaction is stored as:

```python
{
    "role": "user",
    "content": "What is LangChain?"
}
```

or

```python
{
    "role": "assistant",
    "content": "LangChain is..."
}
```

The complete history is passed to the agent during every request.

---

# 📂 Project Structure

```
AI-Search-Agent
│
├── app.py
├── requirements.txt
├── .env
├── README.md
└── screenshots/
```

---

# 🛠 Tech Stack

- Python
- LangChain v1
- LangGraph Agent Runtime
- Groq API
- Streamlit
- DuckDuckGo Search
- Wikipedia API
- python-dotenv

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/kriisshnaaa/langchain-ai-search-agent.git
```

Move inside the project

```bash
cd langchain-ai-search-agent
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

Run the application

```bash
streamlit run app.py
```

---


# 🔮 Future Improvements

- Response Streaming
- Multi-Agent Architecture
- Arxiv Tool Integration
- Tavily Search Integration
- Source Citations
- Persistent Memory
- Conversation Export
- Tool Usage Visualization
- Response Evaluation

---

# 📚 Learning Outcomes

Through this project, I learned:

- LangChain v1 Agent Architecture
- LLM-powered Tool Calling
- Streamlit Chat Applications
- Session State Management
- Multi-turn Conversations
- External Tool Integration
- Groq API Integration
- Agent-based Reasoning

---

# 📄 License

This project is licensed under the MIT License.
