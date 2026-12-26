
import chromadb
from pathlib import Path
from uuid import uuid4

# Persistent local database
DB_PATH = Path(__file__).resolve().parents[2] / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))

# Create or load collection
collection = client.get_or_create_collection(
    name="test_failure_knowledge",
    metadata={"hnsw:space": "cosine"}
)


def store_failure(
    test_name: str,
    failed_step: str,
    root_cause: str,
    suggested_fix: str
):
    """
    Store a previous test failure in ChromaDB.
    """

    document = f"""
    Test: {test_name}
    Failed Step: {failed_step}
    Root Cause: {root_cause}
    Suggested Fix: {suggested_fix}
    """

    collection.add(
        ids=[str(uuid4())],
        documents=[document],
        metadatas=[{
            "test_name": test_name,
            "failed_step": failed_step,
            "root_cause": root_cause,
            "suggested_fix": suggested_fix
        }]
    )

    return True


def search_similar_failures(query: str, limit: int = 3):
    """
    Retrieve similar failures from ChromaDB.
    """

    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[query],
        n_results=min(limit, collection.count())
    )

    similar_failures = []

    for metadata, document in zip(
        results["metadatas"][0],
        results["documents"][0]
    ):
        similar_failures.append({
            "document": document,
            "metadata": metadata
        })

    return similar_failures
