# GraphRAG Knowledge Assistant

## Overview

GraphRAG Knowledge Assistant is a basic Retrieval-Augmented Generation application that combines knowledge graph-based retrieval with Google's Gemini API.

It uses NetworkX to store entities and their relationships, retrieves relevant graph information based on user questions, and passes the retrieved context to Gemini to generate answers.

## Features

- **Knowledge Graph Creation:** Stores AI-related entities and relationships using NetworkX.
- **Graph-Based Retrieval:** Retrieves relevant entities and connected relationships.
- **Gemini Integration:** Uses Google's Gemini API to generate answers.
- **Context-Aware Responses:** Generates answers using retrieved knowledge graph context.
- **Graph Overview:** Displays the total number of entities and relationships.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| NetworkX | Knowledge graph creation and retrieval |
| Google Gemini API | AI answer generation |
| Google GenAI SDK | Gemini API integration |
| Streamlit | Interactive user interface |
| python-dotenv | Environment configuration |

## Project Structure

```text
GraphRAG_Knowledge_Assistant/
│
├── graph/
│   ├── __init__.py
│   └── knowledge_graph.py
│
├── data/
├── app.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nausheenali02/GraphRAG_Knowledge_Assistant
cd GraphRAG_Knowledge_Assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_google_api_key
```

Get your API key from Google AI Studio.

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the application at:

`http://localhost:8501`

## Example Questions

- How are Deep Learning and Neural Networks related?
- What is the relationship between Google and Gemini?
- How are Artificial Intelligence and Natural Language Processing connected?

## Knowledge Graph

The demonstration knowledge graph contains:

- 10 entities
- 10 relationships

It includes AI technologies, applications, and companies.

## How It Works

1. The user enters a question.
2. The application searches the knowledge graph for matching entities.
3. Relevant entities and their relationships are retrieved.
4. The retrieved context is passed to Gemini.
5. Gemini generates an answer based on the supplied context.

## Learning Outcomes

- Understanding GraphRAG concepts.
- Creating knowledge graphs using NetworkX.
- Retrieving connected entities and relationships.
- Integrating graph retrieval with an LLM.
- Generating context-aware AI responses.
- Building AI applications using Streamlit.

## Author

**Nausheen Ali**

GitHub: https://github.com/nausheenali02

Project: GraphRAG Knowledge Assistant
