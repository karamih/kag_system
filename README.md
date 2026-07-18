A practical **Knowledge Augmented Generation (KAG)** system built with:

- FastAPI
- Neo4j Graph Database
- Chroma Vector Database
- Google Gemini LLM
- Local Embedding Model

This project demonstrates how to combine **structured knowledge** and **semantic knowledge retrieval** with Large Language Models to create a more reliable AI question-answering system.

---

# Project Overview

Large Language Models (LLMs) have powerful reasoning abilities, but they have some limitations:

- They may hallucinate information.
- Their knowledge can become outdated.
- They do not know private/custom data.

Knowledge Augmented Generation solves this problem by retrieving information from external knowledge sources before generating an answer.

This project uses two knowledge sources:

1. **Neo4j Graph Database**
   - Stores entities and relationships.
   - Handles structured questions.

2. **Chroma Vector Database**
   - Stores document embeddings.
   - Handles semantic similarity search.

The retrieved information is provided to Gemini LLM to generate the final answer.

---

# System Architecture

```
                    User Question

                         |
                         v

                    FastAPI API

                         |
                         v

                    KAG Service

                         |
                         v

                Hybrid Retriever

                  /              \

                 /                \

                v                  v

        Neo4j Graph DB       Chroma Vector DB


                \                  /

                 \                /

                  v              v

                 Retrieved Context

                         |
                         v

                 Prompt Builder

                         |
                         v

                    Gemini LLM

                         |
                         v

                    Final Answer

```

---

# Main Concepts

## Knowledge Graph Retrieval

Neo4j stores relationships between entities.

Example movie graph:

```
(Movie)
    |
    | DIRECTED_BY
    |
(Director)



(Movie)
    |
    | ACTED_IN
    |
(Actor)
```

Example question:

```
Who directed Interstellar?
```

Neo4j can directly answer:

```
Interstellar → DIRECTED_BY → Christopher Nolan
```

---

## Vector Retrieval

ChromaDB stores embeddings of documents.

Instead of searching exact keywords, vector search finds semantically similar information.

Example:

Question:

```
Find movies about space exploration.
```

The system can retrieve:

```
Interstellar
Avatar
The Matrix
```

even if the exact words are different.

---

# Technology Stack

## Backend

- Python
- FastAPI
- Pydantic

## Databases

- Neo4j
- ChromaDB

## Artificial Intelligence

- Google Gemini API
- Embedding Model

## Architecture

- Repository Pattern
- Service Layer
- Modular Design

---

# Project Structure

```
kag_system/

│
├── app/
│
│   ├── api/
│   │   └── routes.py
│
│   ├── core/
│   │   └── config.py
│
│   ├── data/
│   │   └── movies.json
│
│   ├── ingestion/
│   │
│   │   ├── pipeline.py
│   │   ├── dataset_loader.py
│   │   ├── graph_loader.py
│   │   └── vector_loader.py
│
│   ├── kag/
│   │
│   │   ├── retriever.py
│   │   ├── llm.py
│   │   └── prompt_builder.py
│
│   ├── repositories/
│   │
│   │   ├── graph_repository.py
│   │   └── vector_repository.py
│
│   ├── schemas/
│   │
│   │   └── ask_schema.py
│
│   ├── services/
│   │
│   │   └── kag_service.py
│
│   └── main.py
│
├── chroma_data/
│
├── requirements.txt
│
└── README.md

```

---

# Installation

Clone repository:

```bash
git clone <repository-url>

cd kag_system
```

---

## Create Virtual Environment

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac:

```bash
python -m venv venv

source venv/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# Environment Configuration

Create a file:

```
.env
```

Example:

```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo
NEO4J_PASS=pass


CHROMA_COLLECTION=movies
CHROMA_PATH=./chroma_data


GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-2.5-flash

HUGGING_FACE_API_TOKEN=YOUR_HF_API_KEY
```

---

# Running Neo4j

Neo4j can run using Docker.

Example:

```bash
docker run \
-d \
--name neo \
-p 7474:7474 \
-p 7687:7687 \
-e NEO4J_AUTH=neo/pass \
neo4j
```

Neo4j Browser:

```
http://localhost:7474
```

---

# Data Ingestion

The ingestion pipeline is responsible for loading data into:

- Neo4j Graph Database
- Chroma Vector Database


The source dataset is:

```
app/data/movies.json
```

Example:

```json
[
 {
   "id":"interstellar",
   "title":"Interstellar",
   "year":2014,
   "director":"Christopher Nolan",
   "actors":[
      "Matthew McConaughey",
      "Anne Hathaway"
   ],
   "plot":"A team travels through a wormhole..."
 }
]
```

---

Run ingestion:

```bash
python -m app.ingestion.pipeline
```

After successful execution:

Neo4j contains:

```
Movies
Directors
Actors
Relationships
```

Chroma contains:

```
Documents
Embeddings
```

---

# Running API

Start FastAPI:

```bash
uvicorn app.main:app --reload
```

API documentation:

```
http://127.0.0.1:8000/docs
```

---

# API Usage

Endpoint:

```
POST /kag/ask
```

Request:

```json
{
    "query":"Who directed Interstellar?",
    "movie_title":"Interstellar"
}
```

Response:

```json
{
    "answer":"Interstellar was directed by Christopher Nolan."
}
```

---

# Changing The Knowledge Domain

This project currently uses the movie domain.

However, the architecture is domain independent.

You can convert it into:

- Medical Knowledge Assistant
- Academic Paper Assistant
- Product Recommendation System
- Legal Research Assistant
- Company Knowledge Base
- Educational Assistant


To change the domain:

---

## 1. Replace Dataset

Modify:

```
app/data/movies.json
```

Example for medical domain:

```json
[
 {
   "id":"diabetes",
   "name":"Diabetes",
   "symptoms":[
       "fatigue",
       "thirst"
   ],
   "description":
       "A chronic disease affecting blood sugar regulation."
 }
]
```

---

## 2. Modify Graph Structure

Update:

```
app/ingestion/graph_loader.py
```

The current graph:

```
Movie
 |
DIRECTED_BY
 |
Director
```

can become:

Medical:

```
Disease
 |
HAS_SYMPTOM
 |
Symptom
```

or:

Products:

```
Product
 |
BELONGS_TO
 |
Category
```

---

## 3. Modify Vector Document Creation

Update:

```
app/ingestion/vector_loader.py
```

The text used for embeddings strongly affects retrieval quality.

Example:

Movie:

```
Title:
Interstellar

Plot:
A team travels through space...
```

Medical:

```
Disease:
Diabetes

Symptoms:
Fatigue, thirst
```

---

# Customizing LLM Behavior

The generation behavior is controlled by:

```
app/kag/prompt_builder.py
```

Current prompt:

```
You are a movie expert.

Use the provided context.

Answer clearly.
```

---

For another domain, modify the prompt.

Example:

Medical:

```
You are a medical knowledge assistant.

Use only the provided context.

Do not create unsupported information.
```

Legal:

```
You are a legal research assistant.

Answer only from retrieved documents.
```

---

# Improving Retrieval

The retrieval logic exists in:

```
app/kag/retriever.py
```

Possible improvements:

- Add more graph queries.
- Increase vector search results.
- Add metadata filtering.
- Add query classification.
- Add multiple knowledge sources.

---

# Example Questions

## Graph Questions

```
Who directed Interstellar?
```

```
Which movies were directed by Christopher Nolan?
```

```
Which actors worked with Leonardo DiCaprio?
```

---

## Vector Questions

```
Find movies about space exploration.
```

```
Find movies about artificial intelligence.
```

---

## Hybrid Questions

```
Which actors worked in Christopher Nolan movies?
```

```
Find science fiction movies and tell me their directors.
```

---

# How The System Works Internally

Example:

Question:

```
Who directed Interstellar?
```

Flow:

```
User Question

        |

Hybrid Retriever

        |

Neo4j:
Interstellar
      |
DIRECTED_BY
      |
Christopher Nolan


Chroma:
Movie description


        |

Prompt Builder

        |

Gemini

        |

Answer
```

---

# Future Improvements

Possible extensions:

- Add frontend application.
- Add authentication.
- Add conversation memory.
- Add better embedding models.
- Add document ingestion.
- Add automatic graph extraction.
- Add evaluation metrics.
- Add graph-based query generation.

---

# Conclusion

This project demonstrates a practical Knowledge Augmented Generation architecture by combining:

- Graph databases for structured relationships.
- Vector databases for semantic retrieval.
- Large Language Models for reasoning and answer generation.

The modular architecture allows the system to be adapted to different knowledge domains by changing:

- Dataset
- Graph schema
- Vector documents
- Prompt instructions
