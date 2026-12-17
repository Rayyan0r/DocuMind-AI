import faiss
import numpy as np


# Create FAISS Vector Store
def create_vector_store(embeddings):

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


# Search Similar Embeddings
def search_vector_store(index, query_embedding, k=3):

    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, k)

    return distances, indices