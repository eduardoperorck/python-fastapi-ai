import streamlit as st

class ChatView:
    def __init__(self, ollama_driver):
        """
        Initializes the view with the Ollama driver
        """
        self.ollama_driver = ollama_driver

    def render(self):
        """
        Renders all visual components of the chat
        """
        # Chat title
        st.title("🚀 Rocket Chat")

        # Input field and submit button
        self._render_input_area()

        # Message display area
        self._render_messages()

    def _render_messages(self):
        """
        Renders the chat message history
        """
        # Messages container
        chat_container = st.container()

        with chat_container:
            for message in st.session_state.messages:
                # User message
                if message['role'] == 'user':
                    with st.chat_message("user"):
                        st.write(message['content'])
                # LLM response
                elif message['role'] == 'assistant':
                    with st.chat_message("assistant"):
                        st.write(message['content'])

    def _render_input_area(self):
        """
        Renders the text input field and submit button
        """
        # Form for prompt input
        with st.form(key='chat_form', clear_on_submit=True):
            # Text field for the prompt
            user_input = st.text_input(
                "Type your message:",
                placeholder="Write your prompt here...",
                key="user_input"
            )

            # Submit button
            submit_button = st.form_submit_button("Send")

            # Processing on submit
            if submit_button and user_input:
                self._handle_submit(user_input)

    def _handle_submit(self, user_input):
        """
        Processes the prompt submission to the LLM
        """
        # Add user message to history
        st.session_state.messages.append({
            'role': 'user',
            'content': user_input
        })

        # Send prompt to Ollama and get response
        response = self.ollama_driver.send_prompt(user_input)

        # Add LLM response to history
        st.session_state.messages.append({
            'role': 'assistant',
            'content': response
        })

        # Force interface refresh
        st.rerun()