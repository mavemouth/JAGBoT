# 🪖 JAGBoT — Military Law & Regulations Assistant

**JAGBoT** is an AI-powered Retrieval-Augmented Generation (RAG) chatbot designed to answer questions related to **military law, regulations, punishments, procedures, and disciplinary rules**.  
It provides **context-aware, accurate, and explainable responses** by combining large language models with a curated legal knowledge base.

---

## 📌 What does JAGBoT stand for?

**JAGBoT**  
**Judge Advocate General – Bot**

Inspired by the role of the *Judge Advocate General (JAG)* in military justice systems, JAGBoT acts as a virtual legal assistant for military-related queries.

---

## 🚀 Key Features

- 🔍 **Retrieval-Augmented Generation (RAG)**  
  Ensures answers are grounded in authoritative military law documents.

- 📚 **Legal Knowledge Base**  
  Uses embeddings and vector search to fetch the most relevant legal context before generating a response.

- 💬 **Conversational Chat Interface**  
  Built with **Gradio**, offering a simple and interactive chat experience.

- ⚡ **Fast Inference with Groq LLMs**  
  Leverages high-performance LLMs for low-latency responses.

- 🔐 **Secure by Design**  
  API keys are managed via environment variables, not hardcoded.

---

## 🧠 How It Works (Architecture)

1. User asks a question (direct or indirect)
2. Relevant legal documents are retrieved from the vector database
3. Retrieved context is passed to the LLM
4. The model generates a grounded, legally relevant answer
5. Response is shown in a chat-based UI

