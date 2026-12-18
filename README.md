# Production RAG App

A small Retrieval-Augmented Generation (RAG) application that retrieves relevant text from a local knowledge base and asks an OpenAI model to answer questions using that context.

## Features

- Persistent local vector storage with ChromaDB
- Sentence-transformer embeddings using `all-MiniLM-L6-v2`
- Fixed-size text chunking with overlap
- Optional category filtering
- Simple keyword-based reranking
- OpenAI GPT-4o responses
- Source filenames appended to every answer
- Retrieval logging in `logs/retrieval.log`

## How It Works

1. Text files in `knowledge/` are split into overlapping chunks.
2. `ingest.py` creates embeddings and stores chunks in the `knowledge_base` Chroma collection.
3. `retriever.py` embeds the user's question and searches for matching chunks.
4. Optional category filtering uses the source filename without its `.txt` extension.
5. `reranker.py` ranks matches by the number of query words found in each chunk.
6. `main.py` sends the retrieved context to GPT-4o and prints the answer and source filenames.

## Requirements

- Python 3.11
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key

## Setup

From the project directory:

```powershell
uv sync
```

Create or update `.env` in the project root:

```dotenv
OPENAI_API_KEY=your-openai-api-key
```

The first embedding operation downloads the `all-MiniLM-L6-v2` model from Hugging Face.

## Add Knowledge

Place plain-text `.txt` files in `knowledge/`.

For example:

```text
knowledge/
  rag.txt
  memory.txt
  agents.txt
```

The category name is the filename stem. For `rag.txt`, the category is `rag`.

## Ingest Documents

Build or refresh the local vector database:

```powershell
uv run ingest.py
```

This creates a persistent ChromaDB database in `chroma_db/`.

To rebuild the database from a clean state, stop the application and remove `chroma_db/` before running the ingestion command again.

## Run the Application

Start the interactive question-answering loop:

```powershell
uv run main.py
```

Example:

```text
Question: What does RAG combine?
Answer:
RAG combines external knowledge retrieval with LLM generation.

Sources:
- rag.txt

Question: exit
```

Type `exit` to stop the application.

## Category Filtering

The Python API accepts an optional category:

```python
from main import ask_rag

answer = ask_rag(
    "What is long-term memory?",
    category="memory",
)

print(answer)
```

Valid categories depend on the filenames in `knowledge/`.

## Project Structure

```text
production-RAG-App/
  knowledge/       Source text files
  chroma_db/       Persistent ChromaDB data
  logs/            Retrieval logs
  chunker.py       Text splitting with overlap
  ingest.py        Knowledge-base ingestion
  retriever.py     Vector search and context retrieval
  reranker.py      Lightweight keyword reranking
  llm.py           OpenAI client wrapper
  prompts.py       System prompt
  main.py          Interactive RAG application
  pyproject.toml   Project metadata and dependencies
```

## Configuration

| Setting | Location | Default |
|---|---|---|
| OpenAI API key | `.env` / `OPENAI_API_KEY` | Required |
| Embedding model | `ingest.py` and `retriever.py` | `all-MiniLM-L6-v2` |
| LLM model | `llm.py` | `gpt-4o` |
| Vector database path | `ingest.py` and `retriever.py` | `./chroma_db` |
| Collection name | `ingest.py` and `retriever.py` | `knowledge_base` |
| Chunk size | `chunker.py` | `500` characters |
| Chunk overlap | `chunker.py` | `100` characters |
| Retrieved results | `retriever.py` | `5` |

## Notes

- Answers are generated only from the retrieved context according to the system prompt.
- If the knowledge base does not contain enough information, the model is instructed to report that it cannot find an answer.
- `retrieval.log` records the query and reranked results for troubleshooting.