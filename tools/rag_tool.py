def get_rag_data(query):
    # Temporary mock implementation without FAISS/Ollama
    try:
        with open("data/sample.txt", "r") as f:
            sample_data = f.read()
        return f"Retrieved data related to '{query}':\n{sample_data[:300]}..."
    except:
        return f"Sample RAG data for query: {query}"