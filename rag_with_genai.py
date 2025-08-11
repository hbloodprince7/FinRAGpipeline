# rag_with_genai.py
"""
RAG pipeline using google-generativeai (no Vertex AI)
- Embeds document chunks with models/embedding-001
- Stores embeddings in Qdrant
- Retrieves relevant chunks for a query
- Uses gemini-pro to extract financial entities and summarize
"""

import os
import google.generativeai as genai
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance

# Load API key from environment
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")
genai.configure(api_key=api_key)

# Qdrant configuration
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))
COLLECTION_NAME = "financial_docs"

# Model names
EMBEDDING_MODEL = "models/embedding-001"
LLM_MODEL = "models/gemini-1.5-flash"

# Entities to extract
REQUIRED_ENTITIES = [
    "Counterparty", "Initial Valuation Date", "Notional", "Valuation Date",
    "Maturity", "Underlying", "Coupon", "Barrier", "Calendar", "ISIN", "Bid",
    "Offer", "PaymentFrequency"
]

# Initialize Qdrant client
qdrant = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)


def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Get embeddings from Gemini API for a list of texts
    """
    embeddings = []
    for text in texts:
        resp = genai.embed_content(model=EMBEDDING_MODEL, content=text)
        embeddings.append(resp["embedding"])
    return embeddings


def upsert_to_qdrant(chunks: list[str]):
    """
    Store document chunks and their embeddings in Qdrant
    """
    vectors = embed_texts(chunks)
    # Create/recreate collection
    qdrant.recreate_collection(
        COLLECTION_NAME,
        vectors_config=VectorParams(size=len(vectors[0]), distance=Distance.COSINE)
    )
    # Upsert points
    points = [
        {"id": i, "vector": vectors[i], "payload": {"text": chunks[i]}}
        for i in range(len(chunks))
    ]
    qdrant.upsert(collection_name=COLLECTION_NAME, points=points)


def query_rag(chunks: list[str], query: str) -> str:
    """
    RAG search: store chunks, search with query embedding, and run Gemini LLM
    """
    # Store chunks
    upsert_to_qdrant(chunks)

    # Embed query
    qvec = embed_texts([query])[0]

    # Search in Qdrant
    hits = qdrant.search(collection_name=COLLECTION_NAME, query_vector=qvec, limit=5)
    retrieved_text = "\n---\n".join(hit.payload["text"] for hit in hits)

    # Create LLM prompt
    prompt = f"""
    Extract the following financial entities from the provided text if present:
    {', '.join(REQUIRED_ENTITIES)}.
    Also provide a short 3-line summary of the document content.
    Return the result as JSON with keys 'entities' and 'summary'.

    Text:
    {retrieved_text}
    """

    # Call Gemini Pro
    model = genai.GenerativeModel(model_name=LLM_MODEL)
    response = model.generate_content(prompt)

    return response.text
