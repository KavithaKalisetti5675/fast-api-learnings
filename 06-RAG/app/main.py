from fastapi import FastAPI
from routes.query import router as query_router

app = FastAPI(
    title="RAG API",
    description="This API allows you to perform retrieval-augmented generation (RAG) using a vector store and a language model.",
    version="1.0.0",
)

app.include_router(query_router)