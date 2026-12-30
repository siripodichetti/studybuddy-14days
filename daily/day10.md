# Day 10 – Vector Stores and Retrievers

## What I learned
- Vector stores save document embeddings for future searches.
- Chroma stores and retrieves document chunks.
- Semantic search finds information based on meaning.
- Retrievers return relevant chunks for a question.
- The k value controls the number of retrieved chunks.
- MMR retrieves diverse results to reduce repetition.

## Practical work

- Loaded 185 pages from the LLM PDF.
- Split the document into 521 chunks.
- Generated embeddings using FastEmbed.
- Stored the chunks in Chroma.
- Used semantic search to answer five questions.

## Search experiments

Tested these five questions:
1. What is an LLM?
2. What is the role of Transformers in LLMs?
3. What are the applications of LLMs?
4. What are the limitations of LLMs?
5. How are Large Language Models trained?

The retrieved results included:
- LLM definition: PDF page 23.
- Transformer-related attention explanation: PDF page 86.
- Applications chapter: PDF page 139.
- Ethical concerns and harmful content: PDF pages 176–177.
- LLM training: PDF page 89.

## k comparison

- k = 2: Retrieved two chunks.
- k = 6: Retrieved six chunks.
- Increasing k returned more information, but some results were less relevant.

## Similarity Search vs MMR

- Similarity search returned the most similar chunks.
- MMR returned more diverse chunks.
- MMR reduced repetition but did not guarantee that every result was relevant.

## Project updates

- Updated kb.py with FastEmbed adapter.
- Added build_index() to create and populate the Chroma index only when empty.
- Added get_retriever() to retrieve relevant document chunks.
- Added chroma_db/ to .gitignore.

## Key takeaway

Semantic search helps StudyBuddy find relevant information based on meaning rather than relying only on exact keyword matches.