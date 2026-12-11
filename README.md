# AI & LLM Training Exercises

This repository contains the assignments, practical implementations, experiments, and outputs completed during a four-day AI and Large Language Model (LLM) training program.

The training covers Groq API integration, Support Ticket Classification, Retrieval-Augmented Generation (RAG), Tool Calling, and Model Context Protocol (MCP) using Python and open-source AI models.

## Folder Structure

```text
python-and-Ai/
│
├── Day-01/
│   └── Groq API exercises
│
├── Day-02/
│   └── Support Ticket Classification
│
├── Day-03/
│   ├── sessions-3-rag.ipynb
│   └── README.md
│
├── Day-04/
│   ├── day04_tool_calling_mcp.ipynb
│   └── README.md
│
└── README.md
```

---

## DAY-01: Introduction to LLMs & Groq API

Explored Large Language Models and learned how to interact with cloud-based AI models using the Groq API.

### Topics Covered

- Introduction to Large Language Models (LLMs).
- Groq API Integration.
- API Requests using Python.
- System Prompts and User Prompts.
- Independent API Calls.
- LLM Chat Completion.

### Practical Implementation

- Connected to Groq using API authentication.
- Implemented basic chat interactions.
- Created independent API calls.
- Explored different ways of sending prompts to LLMs.
- Practiced handling model responses using Python.

### Technologies Used

- Python
- Groq API
- Requests Library

---

## DAY-02: AI-Based Support Ticket Classification

Explored how LLMs can be used to understand and classify customer support tickets into appropriate categories.

### Topics Covered

- Text Classification.
- Customer Support Automation.
- Prompt-Based Classification.
- JSON Output Generation.
- Classification Evaluation.

### Practical Implementation

- Developed a support ticket classification system.
- Classified customer queries into categories.
- Implemented structured JSON output.
- Tested multiple customer support tickets.
- Evaluated classification results.

### Technologies Used

- Python
- Groq API
- JSON
- Large Language Models

---

## DAY-03: Retrieval-Augmented Generation (RAG)

Explored Retrieval-Augmented Generation (RAG), a technique that connects LLMs with external knowledge sources to generate context-based responses.

### Topics Covered

- Introduction to RAG.
- Document Processing.
- Text Chunking.
- Embeddings.
- Semantic Search.
- Keyword Retrieval.
- Vector Retrieval.
- Top-K Retrieval.
- Context Grounding.

### Practical Implementation

- Implemented a RAG workflow using policy documents and sample customer support tickets.
- Compared keyword-based and vector-based retrieval.
- Experimented with different Top-K settings.
- Generated answers using retrieved policy information.
- Evaluated retrieval accuracy and response quality.

### Technologies Used

- Python
- Jupyter Notebook
- Hugging Face Transformers
- Qwen2.5 Instruct
- Sentence Transformers
- MiniLM

---

## DAY-04: Tool Calling & Model Context Protocol (MCP)

Explored how Python applications interact with external tools and services using Function Calling and Model Context Protocol (MCP).

### Topics Covered

- Tool Calling.
- Function Calling.
- Model Context Protocol (MCP).
- MCP Server Creation.
- MCP Client.
- Tool Discovery.
- Tool Execution.

### Practical Implementation

- Implemented direct function calling using Python.
- Created customer refund status lookup functionality.
- Created customer account status lookup functionality.
- Built an MCP server.
- Registered Python functions as MCP tools.
- Explored MCP client tool discovery.
- Executed MCP tools using customer IDs.
- Tested different customer scenarios.

### Technologies Used

- Python
- Jupyter Notebook
- MCP Python SDK

---

## Technologies & Tools

- **Programming Language:** Python
- **LLM Platform:** Groq
- **AI Models:** Qwen2.5 Instruct
- **Libraries:** Requests, Hugging Face Transformers, Sentence Transformers, MCP
- **AI Concepts:** LLMs, Text Classification, RAG, Tool Calling, MCP
- **Development Environment:** VS Code, Jupyter Notebook, Kaggle
- **Version Control:** Git and GitHub

---

## Repository Purpose

This repository documents the practical exercises, experiments, and implementations completed during the AI and LLM training program. It demonstrates hands-on learning in LLM integration, customer support automation, information retrieval, and AI tool interaction.