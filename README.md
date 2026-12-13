# Company Knowledge Agent (RAG)

An AI-powered knowledge assistant that allows employees to query internal company documents using Retrieval-Augmented Generation (RAG), semantic search, and an LLM orchestrated with LangGraph.

> **Project status:** In development  
> **Initial scope:** Educational MVP  
> **Primary language:** Python

## 1. Overview

Companies often store important information across multiple documents, including HR policies, employee handbooks, IT guides, and internal procedures.

Finding specific information in these documents manually can be time-consuming.

The Company Knowledge Agent aims to solve this problem by allowing employees to ask natural-language questions and receive answers grounded in relevant company documents.

Instead of relying only on an LLM's pretrained knowledge, the system retrieves relevant document sections and provides them as context to the LLM before generating an answer.

### Example

**Employee question:**

"How many annual vacation days do employees receive?"

**Expected system behavior:**

1. Convert the question into an embedding.
2. Search the ChromaDB vector database.
3. Retrieve relevant document chunks.
4. Provide the retrieved context to the LLM.
5. Generate an answer based on the available evidence.
6. Return the answer with its source document and page reference.

**Example response:**

"According to the Employee Handbook, employees receive 20 annual leave days."

Sources:
- `employee_handbook.pdf`
- Page 12

*The example answer and document are illustrative. Actual answers must come from the documents provided to the application.*

---

## 2. Project Objectives

The main objectives are to:

- Build a document-based RAG application using Python.
- Extract and process information from PDF documents.
- Implement document chunking and embedding generation.
- Store document embeddings and metadata in ChromaDB.
- Implement semantic retrieval to find relevant information.
- Build an AI agent using LangGraph.
- Integrate a document-search tool through Tool Calling.
- Generate context-aware answers grounded in retrieved documents.
- Provide source references for generated answers.
- Handle questions when the available documents do not contain sufficient information.
- Test retrieval quality and answer reliability.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | Agent workflow orchestration |
| LangChain integrations | Model, embedding and document interfaces |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| Embedding Model | Convert text into vector representations |
| LLM | Generate natural-language answers |
| Tool Calling | Allow the agent to search company documents |
| Pytest | Automated testing |
| python-dotenv | Environment variable management |

The LLM and embedding provider will be configured separately so that the model integration can be changed without redesigning the entire application.

---

## 4. System Architecture

The application consists of two main workflows.

### A. Document Indexing Pipeline

This pipeline prepares company documents before users start asking questions.

```text
PDF Documents
      |
      v
Document Loading
      |
      v
Text Extraction
      |
      v
Text Cleaning
      |
      v
Document Chunking
      |
      v
Embedding Generation
      |
      v
ChromaDB
```

#### Indexing responsibilities

**1. Document Loading**

Read PDF files from the documents directory.

**2. Text Extraction**

Extract textual content from each PDF while preserving useful document information, such as page numbers.

**3. Text Cleaning**

Remove unnecessary formatting and unwanted characters where appropriate.

**4. Chunking**

Split documents into smaller, meaningful text sections.

Each chunk should preserve enough context to be understandable independently.

**5. Embedding Generation**

Convert each text chunk into a numerical vector representing its semantic meaning.

**6. Vector Storage**

Store the following information in ChromaDB:

- Unique chunk ID
- Original text
- Embedding vector
- Source document
- Page number
- Additional metadata when useful

### B. Question Answering Pipeline

This workflow runs whenever an employee asks a question.

```text
Employee Question
       |
       v
LangGraph Agent
       |
       v
Tool Calling
       |
       v
search_company_docs
       |
       v
Question Embedding
       |
       v
ChromaDB Similarity Search
       |
       v
Relevant Document Chunks
       |
       v
LLM Generation
       |
       v
Answer + Source References
```

#### Agent responsibilities

**1. Receive Question**

Accept a natural-language question from the employee.

**2. Decide Whether to Search**

The agent uses its available document-search tool when company documentation is needed.

**3. Retrieve Information**

The retrieval tool searches ChromaDB and returns relevant chunks with their metadata.

**4. Generate Answer**

The LLM receives the question and retrieved context and generates a response.

**5. Provide Evidence**

The final response includes references to the source documents and page numbers when available.

**6. Handle Missing Information**

If the retrieved documents do not contain sufficient evidence, the agent should clearly state that it cannot find the answer in the available documentation.

---

## 5. Tool Calling

The project will expose a document-search function to the agent.

### Tool: `search_company_docs`

**Purpose:**

Search the company's indexed documents and return relevant information.

**Input:**

- User question
- Optional retrieval configuration

**Output:**

- Relevant document chunks
- Source document names
- Page numbers
- Retrieval metadata

The agent can use this tool to retrieve information before generating an answer.

The tool should only perform document retrieval. It should not generate the final answer itself.

---

## 6. Project Structure

The planned directory structure is:

```text
company-knowledge-agent/
│
├── data/
│   ├── documents/
│   │   ├── employee_handbook.pdf
│   │   ├── hr_policies.pdf
│   │   └── it_guide.pdf
│   │
│   └── chroma_db/
│
├── src/
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── processor.py
│   │   ├── chunker.py
│   │   └── indexer.py
│   │
│   ├── retrieval/
│   │   └── retriever.py
│   │
│   ├── tools/
│   │   └── document_search.py
│   │
│   ├── agent/
│   │   ├── state.py
│   │   ├── nodes.py
│   │   └── graph.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_loader.py
│   ├── test_chunker.py
│   ├── test_retrieval.py
│   └── test_agent.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

The structure may evolve as implementation progresses. Each module should have one clear responsibility.

---

## 7. Implementation Roadmap

The project will be developed incrementally.

### Phase 1 — Project Setup

**Objectives:**

- Create the Python project.
- Set up a virtual environment.
- Install the required dependencies.
- Create the initial directory structure.
- Configure environment variables.
- Prepare sample PDF documents.

**Expected result:**

A clean project structure ready for development.

### Phase 2 — Document Processing

**Objectives:**

- Load PDF documents.
- Extract text.
- Preserve source and page metadata.
- Clean extracted text.
- Split documents into meaningful chunks.

**Expected result:**

A collection of document chunks with their associated metadata.

### Phase 3 — Embeddings and ChromaDB

**Objectives:**

- Select and configure an embedding model.
- Generate embeddings for document chunks.
- Create a ChromaDB collection.
- Store document chunks, embeddings and metadata.
- Verify that the stored records can be retrieved.

**Expected result:**

An indexed document collection ready for semantic search.

### Phase 4 — Semantic Retrieval

**Objectives:**

- Accept a natural-language question.
- Generate its query embedding.
- Search ChromaDB for similar document chunks.
- Configure the number of retrieved results.
- Return the original text and source metadata.
- Inspect whether the returned chunks are relevant.

**Expected result:**

A working retrieval component that finds relevant information from company documents.

### Phase 5 — RAG Answer Generation

**Objectives:**

- Connect an LLM.
- Build a prompt containing the user question and retrieved context.
- Generate answers based on the supplied documents.
- Require the model to avoid unsupported claims.
- Return source references.
- Handle questions without sufficient supporting information.

**Expected result:**

A basic RAG question-answering system.

### Phase 6 — LangGraph Agent and Tool Calling

**Objectives:**

- Define the agent's state.
- Create the document-search tool.
- Connect the tool to the agent.
- Implement the graph workflow.
- Allow the agent to invoke the search tool.
- Pass retrieved information to the answer-generation step.
- Handle tool and model errors.

**Expected result:**

A LangGraph-powered agent that can search company documents and generate grounded answers.

### Phase 7 — Testing and Evaluation

**Objectives:**

- Test PDF loading and text extraction.
- Test chunk generation.
- Test vector storage and retrieval.
- Test the agent's tool-calling behavior.
- Evaluate answer relevance.
- Verify source references.
- Test questions that cannot be answered using the documents.

**Expected result:**

A tested prototype with documented limitations and known failure cases.

---

## 8. Evaluation Scenarios

The application should be evaluated using different question types.

| Scenario | Expected behavior |
|---|---|
| Answer exists in documents | Return a relevant answer with sources |
| Question uses different wording | Retrieve semantically relevant chunks |
| Question is unrelated to documents | Explain that the information is unavailable |
| Retrieval returns irrelevant chunks | Avoid presenting unsupported information as fact |
| Multiple documents contain relevant information | Use the available evidence and cite the relevant sources |
| PDF contains missing or unreadable text | Report or handle the extraction limitation |

### Important evaluation criteria

- Retrieval relevance
- Answer correctness
- Source accuracy
- Groundedness
- Handling of missing information
- Error handling

A response that sounds convincing is not necessarily correct. The retrieved sources must support the generated answer.

---

## 9. Configuration and Environment Variables

Sensitive credentials should be stored in environment variables, not hardcoded in source files.

Example `.env.example`:

```env
LLM_API_KEY=your_api_key
LLM_MODEL=your_chat_model

EMBEDDING_API_KEY=your_embedding_api_key
EMBEDDING_MODEL=your_embedding_model

CHROMA_PERSIST_DIRECTORY=./data/chroma_db
DOCUMENTS_DIRECTORY=./data/documents
```

The actual variable names and provider configuration will be finalized when the model provider is selected.

Never commit a real `.env` file or API key to GitHub.

---

## 10. Initial MVP Acceptance Criteria

The first version will be considered complete when:

- [ ] The application can load multiple PDF documents.
- [ ] Text can be extracted from the PDFs.
- [ ] Document chunks retain source metadata.
- [ ] Embeddings can be generated.
- [ ] ChromaDB can store and retrieve document chunks.
- [ ] A user can submit a natural-language question.
- [ ] The retrieval component returns relevant chunks.
- [ ] The LangGraph agent can invoke the document-search tool.
- [ ] The LLM generates an answer using retrieved context.
- [ ] Answers include source references.
- [ ] The application handles questions without supporting evidence.
- [ ] Core components have automated tests.

---

## 11. Future Improvements

After the MVP works, possible improvements include:

- Hybrid search combining semantic and keyword retrieval.
- Reranking to improve retrieval relevance.
- More advanced chunking strategies.
- Support for additional document formats.
- Document update and deletion handling.
- Conversation history.
- FastAPI interface.
- User authentication and document access permissions.
- Retrieval and answer-quality monitoring.
- Evaluation datasets and regression tests.

These are future extensions, not requirements for the first version.

---

## 12. Learning Resources

The implementation should follow official documentation and verified technical references.

1. **LangChain / LangGraph**
   - [LangChain and LangGraph learning resources](https://docs.langchain.com/oss/python/learn)
   - [Thinking in LangGraph](https://docs.langchain.com/oss/javascript/langgraph/thinking-in-langgraph)

2. **ChromaDB**
   - [Official Chroma documentation](https://docs.trychroma.com/)

3. **Embeddings**
   - [OpenAI Embeddings Guide](https://developers.openai.com/api/docs/guides/embeddings)
   - [LangChain Embedding Model Integrations](https://docs.langchain.com/oss/python/integrations/embeddings)

4. **PDF Processing**
   - [PyPDF documentation](https://pypdf.readthedocs.io/)

5. **Testing**
   - [Pytest documentation](https://docs.pytest.org/)

---

## 13. Project Goal

The goal is to build a functional and understandable RAG-based company knowledge assistant using Python, LangGraph, ChromaDB, and Tool Calling.

The project prioritizes document-grounded answers, traceable sources, modular architecture, and reliable retrieval over unnecessary complexity.

**Final objective:** Build an AI agent that can search internal company documentation, retrieve relevant information, and answer employee questions with evidence from the original documents.