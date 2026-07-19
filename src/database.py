import json
import os

import chromadb
from chromadb.utils import embedding_functions

# Create / connect to the database
client = chromadb.PersistentClient(path="./chroma_db")

embedding_function = embedding_functions.DefaultEmbeddingFunction()

collection = client.get_or_create_collection(
    name="sports_history",
    embedding_function=embedding_function
)


def load_data():
    """Load sports facts into ChromaDB."""

    if collection.count() > 0:
        return

    file_path = "./data/sports_facts.json"

    if not os.path.exists(file_path):
        raise FileNotFoundError("sports_facts.json not found")

    with open(file_path, "r", encoding="utf-8") as f:
        facts = json.load(f)

    documents = []
    metadatas = []
    ids = []

    for i, item in enumerate(facts):
        documents.append(item["fact"])
        metadatas.append({"sport": item["sport"]})
        ids.append(f"fact_{i}")

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )


def search_facts(sport, query):
    """Search similar facts for a sport."""

    result = collection.query(
        query_texts=[query],
        where={"sport": sport},
        n_results=3
    )

    if result["documents"]:
        return result["documents"][0]

    return []