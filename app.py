import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.agents import create_agent

from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun

load_dotenv()

# ---------------- Sidebar ---------------- #

st.sidebar.title("Settings")
api_key = st.sidebar.text_input(
    "Enter your Groq API Key",
    type="password"
)

# ---------------- Title ---------------- #

st.title("LangChain - Chat With Search")

# ---------------- Tools ---------------- #

wiki_wrapper = WikipediaAPIWrapper(
    top_k_results=1,
    doc_content_chars_max=300
)

wiki = WikipediaQueryRun(api_wrapper=wiki_wrapper)
search = DuckDuckGoSearchRun(name="Internet_Search")

tools = [wiki,search]

# ---------------- LLM ---------------- #

if api_key:

    llm = ChatGroq(
        groq_api_key=api_key,
        model="qwen/qwen3-32b",
        streaming=True
    )

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""
            You are a helpful AI assistant.

            You have access to these tools:
            - wikipedia: Use for factual encyclopedia information.
            - Internet_Search: Use for current or web information.

            Use tools only when they are helpful.
            If a tool cannot answer the question, answer from your own knowledge if you are confident.
            If you are not confident, say "I don't know."
            """
    )

    # ---------------- Chat History ---------------- #

    if "messages" not in st.session_state:

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hi! How can I help you?"
            }
        ]

    # Display previous messages

    for msg in st.session_state.messages:

        st.chat_message(msg["role"]).write(msg["content"]) ##chat_message ek bubble type ka animation bnata hai aur role us hisab se animation bnata hai aur usme content likhne ke liye .write hota hai

    # User Input
    prompt=st.chat_input("Ask anything...")
    if prompt:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        st.chat_message("user").write(prompt)

        with st.chat_message("assistant"):
            try:
                response = agent.invoke(
                    {
                        "messages": st.session_state.messages
                    }
                )
                answer = response["messages"][-1].content

                st.write(answer)
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )
            except Exception as e:
                st.exception(e)
                print(e)
else:

    st.info("Please enter your Groq API key.")