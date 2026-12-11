
import os

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizableTextQuery

load_dotenv()

# Initialize Azure AI Search client
search_client = SearchClient(
    endpoint=os.environ["AZURE_SEARCH_ENDPOINT"],
    index_name=os.environ["AZURE_SEARCH_INDEX_NAME"],
    credential=AzureKeyCredential(
        os.environ["AZURE_SEARCH_API_KEY"]
    )
)


def retrieve_documents(question: str, top_k: int = 5) -> list[dict]:

    # Generate query embeddings using Azure's integrated vectorizer
    vector_query = VectorizableTextQuery(
        text=question,
        k_nearest_neighbors=50,
        fields="snippet_vector"
    )

    # Perform hybrid search with semantic reranking
    results = search_client.search(
        search_text=question,
        vector_queries=[vector_query],
        query_type="semantic",
        semantic_configuration_name=os.environ[
            "AZURE_SEARCH_SEMANTIC_CONFIG"
        ],
        select=[
            "uid",
            "snippet",
            "blob_url",
            "snippet_parent_id"
        ],
        top=top_k
    )

    # Structure retrieved documents
    documents = []

    for result in results:
        documents.append({
            "id": result["uid"],
            "content": result["snippet"],
            "source": result["blob_url"],
            "parent_id": result["snippet_parent_id"],
            "search_score": result.get("@search.score"),
            "reranker_score": result.get("@search.reranker_score")
        })

    return documents


# Test retrieval independently
if __name__ == "__main__":

    question = "Why does Saturn have rings?"

    documents = retrieve_documents(
        question,
        top_k=int(os.getenv("TOP_K", "5"))
    )

    for i, doc in enumerate(documents, start=1):
        print(f"\n--- Result {i} ---")
        print(f"Source: {doc['source']}")
        print(f"Search score: {doc['search_score']}")
        print(f"Reranker score: {doc['reranker_score']}")
        print(f"Content: {doc['content'][:500]}")
