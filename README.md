# Bobby — AI Career Assistant

## Main Idea

Bobby is an AI-powered career assistant for international
university students in the UK, focusing on financial
services career opportunities.

The application uses Retrieval-Augmented Generation (RAG)
to provide relevant, source-based career guidance.

## Objectives

- Simplify career research.
- Explain employer eligibility requirements.
- Provide relevant application guidance.
- Generate source-based answers using RAG.

## Key Features

- Natural language question answering.
- Semantic search.
- Career opportunity recommendations.
- Source references.
- Interactive chat interface.
- Session-based chat history.

## Dataset

The initial knowledge base contains 15 structured documents
stored in JSON format.

The dataset covers four main categories:

- Finance internships and spring insight programmes.
- UK student and graduate visa requirements.
- CV preparation and application guidance.
- Interview preparation and commercial awareness.

Each document contains an ID, category, title,
content and source reference.

The dataset combines employer information,
government guidance and AI-generated general career guidance.

## Technical Stack

- Python
- ChromaDB
- Sentence Transformers (all-MiniLM-L6-v2)
- Google Gemini API (Gemini 3.1 Flash-Lite)
- OpenAI Python SDK
- Streamlit
- Python-dotenv
- JSON

## System Architecture

User Input → Embeddings → Vector Search →
Retrieved Context + Question → LLM → Response

The user question is converted into a 384-dimensional
embedding. ChromaDB retrieves up to four relevant documents
using cosine similarity.

The retrieved context and original question are passed
to Gemini to generate a source-based response.

## Requirements

- Local persistent vector database.
- Semantic document retrieval.
- LLM integration.
- User-friendly web interface.
- Source-based responses.

## Installation and Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file using `.env.example` as a template.
Configure your API credentials.

### 3. Populate the vector database

```bash
python ingest.py
```

### 4. Launch Bobby

```bash
python -m streamlit run app.py
```

The application will be available at:
http://localhost:8501

## Current Implementation

- 15 annotated knowledge base documents.
- 384-dimensional text embeddings.
- Persistent ChromaDB vector database.
- Cosine similarity search.
- Top-4 document retrieval.
- Gemini 3.1 Flash-Lite.
- Streamlit chat interface.
- Source references.
- Session-based chat history.

## Limitations

- The initial knowledge base is limited and static.
- Internship deadlines and visa regulations may change.
- Retrieved documents may not always be relevant.
- AI-generated responses may contain inaccuracies.
- Previous chat messages are displayed but are not
  passed to the LLM.
- The application requires an internet connection
  for LLM generation.
- No automatic job applications.
- Bobby does not provide legal immigration advice.

## Future Improvements

- Expand the knowledge base.
- Automate internship information updates.
- Introduce personalised career recommendations.
- Add conversational memory.
- Develop CV analysis and application tracking features.

## Video Demonstration

Coming soon.
