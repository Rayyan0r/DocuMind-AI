import faiss
import numpy as np

def create_vector_store(embeddings):

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index 

def search_vector_store(index, query_embeddings, k=3):

    query_embedding = np.array(query_embeddings).astype("float32")

    distance, indices = index.search(query_embeddings, k)

    return distance , indices
