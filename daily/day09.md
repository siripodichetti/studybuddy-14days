# Day 9 – Text Splitting and Embeddings

## 1. Objective
Learn how to split documents into smaller chunks, convert sentences into numerical vectors (embeddings), and compare their semantic similarity using cosine similarity.

## 2. Text Splitting

Used `RecursiveCharacterTextSplitter` to experiment with three chunk sizes.

| Chunk Size | Chunk Overlap | Total Chunks |
|---|---|---:|
| 300 | 200 | 3,723 |
| 1000 | 200 | 522 |
| 2000 | 200 | 285 |

### Observations
- **300:** Creates many small chunks. Some sentences get split.
- **1000:** Provides a practical balance between chunk size and context.
- **2000:** Creates fewer, larger chunks.

Selected **1000 characters with 200 overlap** as the default for StudyBuddy.

## 3. Embeddings

Used FastEmbed with the `BAAI/bge-small-en-v1.5` model to convert six test sentences into numerical vectors.

- Number of sentences: 6
- Vector dimensions: 384
- Total pairwise comparisons: 15
- Backend: ONNX Runtime

FastEmbed was used because PyTorch was blocked by Windows Application Control in the development environment.

## 4. Cosine Similarity

Cosine similarity compares the direction of two embedding vectors to estimate how semantically similar their sentences are.

Some observed results:

| Sentence Pair | Similarity |
|---|---:|
| LLM training vs chatbot usage | 0.8463 |
| LLM training vs next-token prediction | 0.7462 |
| Next-token prediction vs chatbot usage | 0.7163 |
| LLM training vs football | 0.4351 |
| Chatbot usage vs vegetables | 0.3952 |

The LLM-related sentences generally showed higher similarity than unrelated sentences. Similarity scores are estimates, not proof that two sentences have the same meaning.

## 5. StudyBuddy Knowledge Base

Created `studybuddy/kb.py` with two functions:

- `split_docs(docs)`: Splits documents into chunks using a default chunk size of 1000 and overlap of 200.
- `get_embeddings()`: Loads the FastEmbed embedding model.

Both functions were tested successfully.

## 6. Key Learnings

- Chunking breaks large documents into manageable pieces.
- Chunk overlap helps preserve context between consecutive chunks.
- Embeddings represent text as numerical vectors.
- Cosine similarity helps compare semantic similarity.
- Different chunk sizes affect the number and content of chunks.
- Embeddings are useful for semantic search and Retrieval-Augmented Generation (RAG).

## 7. Result

Successfully completed the Day 9 experiments, generated six sentence embeddings, calculated all 15 pairwise cosine similarities, and implemented the StudyBuddy knowledge base utility functions.