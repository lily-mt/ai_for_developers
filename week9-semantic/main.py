from embeddings import cosine_similarity, get_embeddings
from search import semantic_search

while True:
    query = input("რას ეძებთ? ").strip()

    if query.lower() == "exit":
        print("ძიება დასრულდა.")
        break

    if not query:
        continue

    results = semantic_search(query, limit=3)

    print("საუკეთესო 3 შედეგი:")
    for item in results:
        p = item["product"]
        score = item["score"]
        print(f"- {p['name']} (ქულა: {score:.3f})")
        print(f"  {p['description']}")