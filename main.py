import streamlit as st
from src.views.chat_view import ChatView
from src.drivers.ollama_driver import OllamaDriver

def main():
    """
    Initial setup and execution of the Rocket Chat system
    """
    # Page configuration
    st.set_page_config(
        page_title="Rocket Chat",
        page_icon="🚀",
        layout="centered"
    )

    # Ollama driver initialization
    if 'ollama_driver' not in st.session_state:
        st.session_state.ollama_driver = OllamaDriver()

    # Message history initialization
    if 'messages' not in st.session_state:
        st.session_state.messages = []

    # Chat view rendering
    chat_view = ChatView(st.session_state.ollama_driver)
    chat_view.render()

if __name__ == "__main__":
    main()
