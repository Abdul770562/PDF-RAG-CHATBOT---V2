from fastapi import FastAPI, UploadFile
import os
import shutil

from modules.embeddings import get_embeddings
from modules.loader import load_and_split_pdf
from modules.vectorstore import create_vectorstore, load_vectorstore
from modules.retriever import merge_retrievers
from modules.llm import get_llm_chain

app = FastAPI()

# -----------------------------
# CONFIG
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

BASE_PDF_PATH = os.path.join(BASE_DIR, "..", "base_data", "base.pdf")
BASE_DB_DIR = os.path.join(BASE_DIR, "..", "vectorstores", "base_chroma")

embeddings = get_embeddings()
llm_chain = get_llm_chain()

user_vectorstore = None


# -----------------------------
# LOAD OR CREATE BASE VECTORSTORE
# -----------------------------
def initialize_base_vectorstore():
    if not os.path.exists(BASE_DB_DIR) or not os.listdir(BASE_DB_DIR):
        print("🔹 First run detected: embedding base PDF...")

        docs = load_and_split_pdf(BASE_PDF_PATH)
        vectorstore = create_vectorstore(
            docs,
            embeddings,
            persist_dir=BASE_DB_DIR
        )

        vectorstore.persist()
        print("✅ Base PDF embedded and stored")

    else:
        print("✅ Base embeddings already exist, loading...")

        vectorstore = load_vectorstore(
            embeddings,
            persist_dir=BASE_DB_DIR
        )

    return vectorstore


base_vectorstore = initialize_base_vectorstore()


# -----------------------------
# ASK QUESTION
# -----------------------------
@app.post("/ask")
async def ask_question(question: str):
    retriever = merge_retrievers(
        base_vs=base_vectorstore,
        user_vs=user_vectorstore
    )

    docs = retriever(question)
    context = "\n\n".join(doc.page_content for doc in docs)

    answer = llm_chain.run(
        context=context,
        question=question
    )

    return {"answer": answer}


# -----------------------------
# UPLOAD NEW PDF (TEMP CONTEXT)
# -----------------------------
@app.post("/upload")
async def upload_pdf(file: UploadFile):
    global user_vectorstore

    temp_path = f"temp_{file.filename}"

    with open(temp_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    docs = load_and_split_pdf(temp_path)
    user_vectorstore = create_vectorstore(docs, embeddings)

    os.remove(temp_path)

    return {
        "status": "New PDF uploaded. It will now be used together with base knowledge."
    }
