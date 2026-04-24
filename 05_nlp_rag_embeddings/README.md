# 📝 Module 5 — NLP, RAG & Embeddings

> From document embeddings to full retrieval-augmented generation (RAG) pipelines — this module demonstrates modern NLP and Generative AI tooling using LangChain, watsonx, and vector stores.

---

## 📓 Notebooks & Scripts

| File | Type | Description |
|------|------|-------------|
| `m05_n01_embed_documents_with_watsonx_s_embedding.ipynb` | Notebook | Loading and parsing PDFs, web pages, and text files with LangChain loaders |
| `m05_n02_langchain_document_loader.ipynb` | Notebook | Building FAISS / Chroma vector stores from document chunks |
| `m05_n03_langchain_retriever.ipynb` | Notebook | Similarity search, MMR retrieval, self-querying retrievers |
| `m05_n04_langchain_vector_store.ipynb` | Notebook | Enterprise-grade embeddings via IBM watsonx API |
| `qabot.py` | Script | End-to-end QA chatbot — document ingestion → embedding → retrieval → LLM answer |

---

## 🧠 Skills Covered

### LangChain Ecosystem
- **Document Loaders** — `PyPDFLoader`, `WebBaseLoader`, `TextLoader`, metadata extraction
- **Text Splitters** — `RecursiveCharacterTextSplitter`, chunk size & overlap tuning
- **Embeddings** — OpenAI, HuggingFace, and watsonx embedding models
- **Vector Stores** — FAISS (in-memory) and Chroma (persistent) index creation and querying
- **Retrievers** — similarity search, MMR (Maximum Marginal Relevance), contextual compression

### RAG Architecture
- **Indexing pipeline**: Load → Split → Embed → Store
- **Retrieval pipeline**: Query → Embed → Search → Retrieve top-k chunks
- **Generation**: Retrieved context + LLM prompt → grounded answer
- **Prompt engineering** for QA chains: `RetrievalQA`, `ConversationalRetrievalChain`

### Enterprise AI Integration
- **IBM watsonx embeddings** — production API usage, model selection, token management
- **API key management** — secure environment variable patterns

### QA Bot (`qabot.py`)
```
📄 Documents
    ↓ (load & split)
🔢 Embeddings
    ↓ (store)
🗄️  Vector Store
    ↓ (retrieve on query)
🤖 LLM → Answer
```

---

## 💡 Key Insight

> RAG is the most practical way to give LLMs access to private or up-to-date knowledge without fine-tuning. Understanding the chunking and retrieval quality bottlenecks is what separates toy demos from production systems.

---

## 🔗 Related Modules

- [Transformers & ViT](../03_transformers_and_vit/) — transformer backbone behind embedding models
- [Capstone Projects](../07_capstone_business_projects/) — applying NLP in business contexts
