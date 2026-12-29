
# Day 8 – Chat with Your Documents

## What I Learned

- **Document:** LangChain stores document content in `page_content` and additional information in `metadata`.
- **Metadata:** Contains details such as file name, source and page number.
- **Document Loaders:** Used to load PDF files, text files and webpages.
- **Context Window:** LLMs have limits on how much text they can process in one request.
- **Stuff Method:** Combines the available text and sends it to the LLM in one prompt. Suitable for shorter documents.
- **Map-Reduce Method:** Splits long documents into chunks, summarises each chunk and combines the summaries.

## Tasks Completed

1. Loaded a PDF using `PyPDFLoader`.
2. Loaded a text file using `TextLoader`.
3. Loaded a Wikipedia webpage using `WebBaseLoader`.
4. Printed document counts and metadata.
5. Summarised the webpage using the Stuff method.
6. Summarised Chapter 1 of the PDF using Map-Reduce.

## Results

- PDF: 185 pages loaded.
- Text file: 1 document loaded.
- Webpage: 1 document loaded.
- PDF Chapter 1: 9 pages selected and split into 17 chunks.
- Stuff summarisation took approximately 41.54 seconds in one run using Ollama.

## Stuff vs Map-Reduce

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Process | Sends text in one prompt | Summarises chunks separately and combines them |
| Best for | Short documents | Long documents |
| Speed | One LLM call | Multiple LLM calls |
| Completeness | Can preserve context when the text fits | May lose details during chunk summarisation |

Map-Reduce was not timed separately in this exercise. Both methods can miss information or generate inaccurate details, so summaries should be checked against the original document.

## StudyBuddy Project Update

- Created `studybuddy/loaders.py` to load PDF and TXT files from the data folder.
- Added `summarise_chain` to `studybuddy/chains.py`.
- Added a **Summarise my notes** button to the Streamlit app.
- Successfully tested document summarisation with my LLM notes.

## Key Takeaway

I learned how to load documents, access their content and metadata, and use Stuff and Map-Reduce summarisation to work with documents of different lengths.
