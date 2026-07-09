import chromadb

client = chromadb.PersistentClient(path="./rag/chroma_db")

style_collection = client.get_or_create_collection(name="styles")

remotion_collection = client.get_or_create_collection(name="remotion_docs")


def retrieve_style(query):

    try:

        results = style_collection.query(
            query_texts=[query],
            n_results=1
        )

        if (
            "documents" in results
            and results["documents"]
            and len(results["documents"][0]) > 0
        ):
            return results["documents"][0][0]

    except Exception:
        pass

    return "Use a cinematic visual storytelling style with smooth transitions and emotional captions."


def retrieve_remotion(query):

    try:

        results = remotion_collection.query(
            query_texts=[query],
            n_results=2
        )

        if (
            "documents" in results
            and results["documents"]
            and len(results["documents"][0]) > 0
        ):
            return "\n".join(results["documents"][0])

    except Exception:
        pass

    return "Use Sequence, Img, Text and interpolate components from Remotion."