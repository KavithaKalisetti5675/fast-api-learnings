from fastapi import APIRouter
from langchain_huggingface import HuggingFaceEmbeddings, HuggingFacePipeline
from langchain_qdrant import QdrantVectorStore

router = APIRouter(
    prefix="/query",
    tags=["query"],
)

#Embedding the chunks using Hugging Face embeddings
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
)

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    collection_name="sample_collection",
    vector_name="dense-vector",
    url="http://localhost:6333",
)

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-1.5B-Instruct",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 256, "return_full_text": False},
)


@router.post("/")
def query(question: str):
    results = vector_db.similarity_search(question, k=4)
    context = " ".join(
        f"[Page {result.metadata.get('page', 0) + 1}: {result.page_content}]"
        for result in results
    )

    prompt = f"""<|im_start|>system
Answer the user's question using only the provided context. Cite the page number for each fact using the format [Page N]. If the context does not contain the answer, say "I don't know."<|im_end|>

<|im_start|>user
Context:
{context}

Question: {question}<|im_end|>
<|im_start|>assistant
"""
    answer = llm.invoke(prompt)
    return {"question": question, "answer": answer, "sources": [
        {
            "page": result.metadata.get("page", 0) + 1,
            "content": result.page_content,
        }
        for result in results
    ],}