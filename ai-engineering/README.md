# 🦾 AI Engineering

> Build applications powered by LLMs and modern AI.

## 🎯 Overview

AI Engineering focuses on building production applications using large language models (LLMs) — prompt engineering, retrieval-augmented generation (RAG), agents, and AI system design. It's one of the fastest-growing Python career paths.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + ML Basics] --> B[LLM Fundamentals]
    B --> C[Prompt Engineering]
    C --> D[OpenAI / LLM APIs]
    D --> E[Embeddings & Vector DBs]
    E --> F[RAG]
    F --> G[LangChain / Orchestration]
    G --> H[AI Agents]
    H --> I[MCP & Tooling]
    I --> J[AI System Design]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | LLM concepts, prompting, calling APIs |
| Intermediate | Embeddings, vector search, RAG pipelines |
| Advanced | Agents, tool use, MCP, evaluation, production AI systems |

## 🧠 Required Skills

- Python & API integration
- Understanding of LLMs & embeddings
- Vector databases & retrieval
- Prompt design & evaluation
- System design for AI apps

## 📚 Topic Notes

### LLM Basics
Large Language Models predict the next token from context. Key concepts: tokens, context window, temperature, prompting, hallucination, fine-tuning vs prompting.

### Prompt Engineering
Crafting effective prompts: clear instructions, examples (few-shot), role/system prompts, chain-of-thought, output formatting, and guardrails.

### RAG (Retrieval-Augmented Generation)
Augment an LLM with external knowledge: embed documents → store in a vector DB → retrieve relevant chunks → inject into the prompt. Reduces hallucination and adds up-to-date/private data.

```mermaid
flowchart LR
    Q[User Query] --> E[Embed]
    E --> V[(Vector DB)]
    V --> R[Top-k Chunks]
    R --> P[Prompt + Context]
    P --> L[LLM]
    L --> A[Answer]
```

### Vector Databases
Store embeddings for similarity search: Pinecone, Weaviate, Qdrant, Chroma, FAISS, pgvector. Enable semantic retrieval.

### LangChain
Framework for composing LLM apps: chains, prompts, retrievers, memory, agents, and integrations. Alternatives: LlamaIndex, Haystack.

### OpenAI APIs
Chat completions, embeddings, function/tool calling, structured outputs, streaming. Manage keys, rate limits, and costs.

### AI Agents
LLMs that reason and act using tools (search, code, APIs) in a loop (ReAct pattern). Handle planning, tool selection, and memory.

### MCP (Model Context Protocol)
An open protocol for connecting LLMs/agents to external tools and data sources in a standardized way, enabling interoperable tool servers.

### AI System Design
Design reliable AI apps: retrieval quality, prompt/version management, caching, evaluation, observability, cost/latency control, and safety/guardrails.

## 🛠️ Recommended Projects

- RAG chatbot over your own documents
- AI agent that uses tools (search + calculator)
- Semantic search engine
- LLM-powered summarizer/classifier with evaluation

## 🎤 Interview Topics

- How LLMs and embeddings work
- RAG architecture & retrieval quality
- Prompt engineering techniques
- Agent design & tool calling
- Evaluating, monitoring & reducing hallucination
- Cost, latency, and safety considerations

## 📦 Best Libraries

`openai`, `langchain`, `llama-index`, `chromadb`, `faiss`, `sentence-transformers`, `pydantic`, `tiktoken`, `instructor`.

## ✅ Best Practices

- Ground responses with retrieval (RAG) to reduce hallucination.
- Validate/parse LLM output (Pydantic, structured outputs).
- Evaluate systematically; log prompts & responses.
- Control cost with caching, smaller models, and prompt efficiency.
- Add guardrails and handle prompt injection.

---

[⬅️ Back to main README](../README.md)
