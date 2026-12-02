import os
import sys
from pathlib import Path

# Add project root directory to sys.path dynamically
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

import streamlit as st
from src.agent import run_agentic_query
from src.database import get_db_schema

st.set_page_config(
    page_title="Agentic AI Analytics Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Agentic AI Analytics Assistant")
st.markdown("Ask business questions in plain English. The agent will inspect the schema, formulate SQL, execute queries, and present actionable insights.")

# Sidebar - Schema Viewer
with st.sidebar:
    st.header("🗄️ Database Schema")
    if st.button("Load Warehouse Schema"):
        schema = get_db_schema()
        st.code(schema, language="sql")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display prior chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Process User Input
if prompt := st.chat_input("e.g., Which product category generated the highest net revenue?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🤖 Agent thinking & querying database..."):
            response = run_agentic_query(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})