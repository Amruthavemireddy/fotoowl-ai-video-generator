import os

import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv

load_dotenv()

# Create Chroma client
client = chromadb.PersistentClient(path="./rag/chroma_db")

collection = client.get_or_create_collection(
    name="remotion_docs"
)


def ingest_documents(folder_path):
    """
    Reads all text files from a folder and stores them in ChromaDB.
    """

    ids = []
    documents = []

    for file in os.listdir(folder_path):

        if file.endswith(".txt"):

            with open(
                os.path.join(folder_path, file),
                "r",
                encoding="utf-8"
            ) as f:

                text = f.read()

                ids.append(file)

                documents.append(text)

    if documents:

        collection.add(
            ids=ids,
            documents=documents
        )

        print(f"Inserted {len(documents)} documents.")


if __name__ == "__main__":

    ingest_documents("data/styles")

    ingest_documents("data/remotion_docs")