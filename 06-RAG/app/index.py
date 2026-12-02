from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
# from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_qdrant import QdrantVectorStore

load_dotenv()  # Load environment variables from .env file

pdf_path = Path(__file__).parent / "data" / "sample.pdf"

#PDF loader
loader = PyPDFLoader(str(pdf_path))
docs = loader.load()

#split the documents into chunks
text_splitter =  RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400
)

chunks = text_splitter.split_documents(documents = docs)

#Embedding the chunks using Hugging Face embeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
)


#Create a Qdrant vector store 
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    collection_name="sample_collection",
    vector_name="dense-vector",
    url="http://localhost:6333"
    )

print("Vector store created and documents embedded successfully.")


