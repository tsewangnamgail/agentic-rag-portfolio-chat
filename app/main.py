# Import system libraries to modify Python path
import sys
import os

# Add the project root directory to Python's module search path
# This allows us to import modules like 'core.orchestrator'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Import Streamlit for building the web UI
import streamlit as st

# Import the Orchestrator class (our AI backend controller)
from core.orchestrator import Orchestrator


# Set the browser tab title
st.set_page_config(page_title="Portfolio AI Assistant")

# Display the main title on the page
st.title("🤖 Portfolio AI Assistant")


# Create the Orchestrator only once and store it in session memory
# This prevents recreating it every time Streamlit reruns
if "orchestrator" not in st.session_state:
    st.session_state.orchestrator = Orchestrator()


# Initialize chat message history if it doesn't exist yet
# This stores all user and assistant messages
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display all previous chat messages from session memory
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# Create a chat input box and wait for user input
if prompt := st.chat_input("Ask a question..."):

    # Save the user's message to session history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display the user's message in the chat interface
    with st.chat_message("user"):
        st.markdown(prompt)

    # Send the user's input to the Orchestrator (AI backend)
    response = st.session_state.orchestrator.run(prompt)

    # Save the assistant's response to session history
    st.session_state.messages.append({"role": "assistant", "content": response})

    # Display the assistant's response in the chat interface
    with st.chat_message("assistant"):
        st.markdown(response)
