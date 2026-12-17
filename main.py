
from src.llm import generate_response
from src.pdf_loaders import extract_text
from src.text_splitter import split_text
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store, search_vector_store

if __name__ == "__main__":

    print("Starting DocuMind AI...")

    pdf_text, total_pages = extract_text("data/sample.pdf")

    chunks = split_text(pdf_text)

    embeddings = generate_embeddings(chunks)

    question = "What is my educational qualification?"

    vector_db = create_vector_store(embeddings)

    query_embeddings = generate_embeddings([question])

    distances, indices = search_vector_store(vector_db,query_embeddings,k=1)

    print("\nRetrieved Chunks:")

    for i, index in enumerate(indices[0]):
     print(f"\nChunk {i+1}")
     print("Distance:", distances[0][i])
     print("Content:", chunks[index])

    context = "\n".join([chunks[i] for i in indices[0]])

    answer = generate_response(question,context)

    print("\n AI Answer")
    print(answer)

    # print("\nRelevant Results:")

    # for i in indices[0]:
    #  print("\n", chunks[i])


    # print ("total pages:", total_pages)

    # print ("total chunks:", len(chunks))

    # print ("Embeddings Shape:", embeddings.shape)

    # print ("total vector stored:", vector_db.ntotal)

    # print ("first Embedding:", embeddings[0])

    # for i, chunk in enumerate(chunks):

    #     print(f"\nchunk {i+1}:")

    #     print(chunks)


