# Day 03 – Retrieval-Augmented Generation (RAG)

## Overview
This project explores Retrieval-Augmented Generation (RAG) using Python and Large Language Models (LLMs).

## Topics Covered
1. Loading Qwen LLM.
2. Generating baseline answers without RAG.
3. Document chunking:
   - Naive fixed-size chunking
   - Section-aware chunking
4. Keyword-based retrieval.
5. Vector-based retrieval using Sentence Transformers.
6. Comparing RAG-generated answers.
7. Experimenting with different TOP_K values.
8. Understanding the impact of additional context.

## Tools & Technologies
- Python
- Kaggle Notebook
- Qwen 2.5 Instruct
- Hugging Face
- Sentence Transformers
- Vector Retrieval

## Experiments

### TOP_K = 1
- Keyword retrieval failed to identify the correct policy for duplicate-charge tickets.
- Vector retrieval successfully identified the expected policies for all three tickets.
- The LLM generated a correct response for the account-lockout ticket but did not consistently answer duplicate-charge questions.

### TOP_K = 2
- Keyword retrieval improved for Ticket 1.
- Keyword retrieval still failed to identify the correct policy for Ticket 2.
- Vector retrieval identified the expected policy for all three tickets.
- Increasing TOP_K did not consistently improve LLM-generated answers.

## Key Learning
- Keyword retrieval depends on matching words between the query and documents.
- Vector retrieval can identify semantically similar content even when different words are used.
- Retrieving relevant documents does not always guarantee a correct LLM answer.
- The quality of retrieved context affects RAG performance.

## Conclusion
This exercise helped demonstrate how document chunking, keyword retrieval, vector retrieval, and context selection influence Retrieval-Augmented Generation.