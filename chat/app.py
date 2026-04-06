import streamlit as st

from drivers.ollama_driver import OllamaDriver
from views.chat_view import ChatView


def main():
    st.set_page_config(page_title="Rocket Chat", page_icon=":rocket:", layout="centered")

    if "ollama_driver" not in st.session_state:
        st.session_state.ollama_driver = OllamaDriver()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    chat_view = ChatView(st.session_state.ollama_driver)
    chat_view.render()


if __name__ == "__main__":
    main()
