import os
import streamlit as st

from dotenv import load_dotenv
from google import genai

from graph.knowledge_graph import (
    build_knowledge_graph,
    retrieve_context
)

load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

# Initialize Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY is missing from the .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

# Build knowledge graph
knowledge_graph = build_knowledge_graph()


def generate_answer(question):
    # Step 1: Retrieve graph context
    context = retrieve_context(
        knowledge_graph,
        question
    )

    # Step 2: Prepare prompt
    prompt = f"""
You are a helpful AI assistant using GraphRAG.

Answer the user's question using the knowledge graph context below.

Knowledge Graph Context:
{context}

User Question:
{question}

Instructions:
- Use the retrieved graph information.
- Explain relationships clearly.
- Do not invent facts that are not supported by the context.
- If the context is insufficient, mention that.
"""

    # Step 3: Generate answer using Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return context, response.text


# Streamlit interface
st.set_page_config(
    page_title="GraphRAG Knowledge Assistant",
    page_icon="🕸️",
    layout="wide"
)

st.title("🕸️ GraphRAG Knowledge Assistant")

st.caption(
    "Knowledge graph-based retrieval with Google Gemini"
)

st.divider()

st.subheader("Ask a Question")

question = st.text_input(
    "Enter your question",
    placeholder="How are Deep Learning and Neural Networks related?"
)

if st.button("Generate Answer", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Retrieving graph context and generating answer..."):

            try:
                context, answer = generate_answer(question)

                st.subheader("Retrieved Knowledge Graph Context")
                st.code(context)

                st.subheader("AI Generated Answer")
                st.markdown(answer)

            except Exception as error:
                st.error(f"Error: {error}")

# Graph information
st.divider()

st.subheader("Knowledge Graph Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Entities",
        knowledge_graph.number_of_nodes()
    )

with col2:
    st.metric(
        "Total Relationships",
        knowledge_graph.number_of_edges()
    )

st.caption("Powered by NetworkX and Google Gemini")