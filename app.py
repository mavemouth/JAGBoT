import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_groq import ChatGroq
import gradio as gr

load_dotenv()

# Load PDFs
loader1 = PyPDFLoader("armyrules1954.pdf")
loader2 = PyPDFLoader("armyact1950.pdf")
documents = loader1.load() + loader2.load()

# Chunk documents
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.split_documents(documents)

# Embedding + VectorDB
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(chunks, embeddings)

# Groq LLM
llm = ChatGroq(
    temperature=0.3,
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="groq/compound"
)

# Retrieval-based QA
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=vectorstore.as_retriever(),
    return_source_documents=False
)

# Gradio UI function
def respond(message, history):
    result = qa_chain.run(message)
    return result

# Launch Gradio chatbot
gr.ChatInterface(fn=respond, title="🪖 JAGBot – Military Law Assistant").launch()
