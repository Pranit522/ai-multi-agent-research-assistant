import streamlit as st
from graph.workflow import run_workflow

st.title("AI Multi-Agent Research Assistant")

query = st.text_input("Enter your query")

if st.button("Run"):
    result = run_workflow(query)
    st.write(result)