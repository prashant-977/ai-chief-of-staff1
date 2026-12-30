import os
import pymupdf
import chromadb 
from sentence_transformers import SentenceTransformer

DOCS_PATH = os.getenv("DOCS_PATH", "./data/docs")
DB_PATH = os.getenv("VECTOR_DB_PATH", "./data/vector_db")

model = SentenceTransformer('all-MiniLM-L6-v2')

def read_pdf(path):
    """Read a PDF file and return its text content."""
    doc = pymupdf.open(path)
    try:
        return "".join(page.get_text() for page in doc)
    finally:
        doc.close()

def chunk_text(text, chunk_size=800):
    """Chunk text into smaller pieces."""
    words = text.split()
    
    return [' '.join(words[i:i + chunk_size]) for i in range(0, len(words), chunk_size)]

def ingest_documents():
    """Ingest documents from the DOCS_PATH and store them in a vector database."""
    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection("knowledge_base")

    doc_id = 0
    for filename in os.listdir(DOCS_PATH):
        path = os.path.join(DOCS_PATH, filename)
        if filename.endswith(".pdf"):
            text = read_pdf(path)
        elif filename.endswith(".txt"):
            with open(path, 'r', encoding='utf-8') as f:
                text = f.read()
        else:
            continue

        chunks = chunk_text(text)
        for chunk in chunks:
            embedding = model.encode(chunk).tolist()
            collection.add(
                ids = str(doc_id),
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{"source": filename}]
            )
            doc_id += 1

    print("Document ingestion completed. Total documents ingested:", doc_id)

if __name__ == "__main__":
    ingest_documents()