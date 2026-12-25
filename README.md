<div align="center">

# 🦜🔗 Learning LangChain

**From a first chat model to RAG and AI agents, with code and notes**

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C?logo=langchain&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)

</div>

This repository is my record of learning LangChain. I followed the [CampusX LangChain playlist](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) by Nitish Singh, wrote the code and made notes along the way.

## 🗺️ Learning path

```mermaid
flowchart LR
    A[Basics<br/>01-02] --> B[Models and prompts<br/>03-04]
    B --> C[Outputs<br/>05-06]
    C --> D[Chains and runnables<br/>07-08]
    D --> E[RAG<br/>09-14]
    E --> F[Tools and agents<br/>15-17]
```

## 📚 Contents

| # | Topic | What you will find | Notes |
|---|---|---|---|
| 01 | [Introduction](01_langchain_intro) | What LangChain is and why it is used | [Read](01_langchain_intro/intro.md) |
| 02 | [Components](02_langchain_components) | Models, prompts, chains, indexes, memory, agents | [Read](02_langchain_components/components.md) |
| 03 | [Models](03_langchain_models) | Chat models, LLMs and embeddings | |
| 04 | [Prompts](04_langchain_prompts) | Templates, messages and a chatbot | [Read](04_langchain_prompts/prompts.md) |
| 05 | [Structured output](05_structured_output) | TypedDict, Pydantic and JSON Schema | [Read](05_structured_output/structure_output.md) |
| 06 | [Output parsers](06_output_parsers) | String, JSON, structured and Pydantic parsers | |
| 07 | [Chains](07_chains) | Simple, sequential, parallel and conditional | [Read](07_chains/Chains.md) |
| 08 | [Runnables](08_runnables) | Sequence, parallel, branch, lambda, passthrough | [Read](08_runnables/Runnables.md) |
| 09 | [Document loaders](09_document_loaders) | Text, PDF, CSV, web and directory loaders | [Read](09_document_loaders/docsloader.md) |
| 10 | [Text splitters](10_text_splitters) | Length, structure and meaning based splitting | [Read](10_text_splitters/textSplitting.md) |
| 11 | [Vector stores](11_vector_stores) | Embedding search with Chroma | [Read](11_vector_stores/vectorStores.md) |
| 12 | [Retrievers](12_retrievers) | Vector, MMR, multi-query, compression, Wikipedia | [Read](12_retrievers/Retrievers.md) |
| 13 | [RAG](13_rag) | The theory of Retrieval-Augmented Generation | [Read](13_rag/Rag.md) |
| 14 | [RAG with LangChain](14_rag_using_langchain) | Project: ask questions about a YouTube video | [Read](14_rag_using_langchain/notes.md) |
| 15 | [Tools](15_tools) | Built-in tools, custom tools and toolkits | [Read](15_tools/tools.md) |
| 16 | [Tool calling](16_tool_calling) | Binding, calling and executing tools | [Read](16_tool_calling/toolcalls.md) |
| 17 | [Agents](17_agents_using_langchain) | ReAct, agent loop and a weather and search agent | [Read](17_agents_using_langchain/agents.md) |

## ⭐ Highlight: chat with a YouTube video

```mermaid
flowchart LR
    V[Video transcript] --> S[Split into chunks]
    S --> E[Create embeddings]
    E --> DB[(Vector store)]
    Q[Question] --> R[Retrieve matching chunks]
    DB --> R
    R --> L[LLM]
    L --> A[Answer]
```

Open the [notebook](14_rag_using_langchain/rag-using-langchain.ipynb) to try it.

## ⚙️ Getting started

```bash
git clone https://github.com/amit-0333/langchain.git
cd langchain
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS or Linux
pip install -r requirements.txt
```

Some examples may need extra packages. If you see `ModuleNotFoundError`, install the missing one with `pip`.

## 🔑 API keys

Different examples use different providers, so you only need the keys for the ones you run. Put them in a `.env` file:

```env
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
GOOGLE_API_KEY=your_key
NVIDIA_API_KEY=your_key
HF_TOKEN=your_token
WEATHERSTACK_API_KEY=your_key
EXCHANGE_RATE_API_KEY=your_key
```

`.env` is listed in `.gitignore`. Never commit real keys.

## 🛠️ Tech used

LangChain, LangGraph, OpenAI, Anthropic, Google Gemini, NVIDIA, Hugging Face, Chroma and Jupyter.

## 🙏 Acknowledgement

Thank you to **Nitish Singh** and **CampusX** for teaching each concept so clearly.

## 👤 Author

**Amit Kumar** · [GitHub](https://github.com/amit-0333)

If this repository helps you, consider giving it a ⭐