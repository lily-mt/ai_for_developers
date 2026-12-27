import json
import os

from embeddings import cosine_similarity, get_embeddings
from products import PRODUCTS

def build_index():
    texts = []
    for p in PRODUCTS:
        gather = f"{p['name']} {p['description']}"
        texts.append(gather)

    vectors = get_embeddings(texts)

    index = {}
    for i in range(len(PRODUCTS)):
        index[str(PRODUCTS[i]["id"])] = vectors[i]

    return index

def load_index():
    # მზა ფუნქცია: ვექტორებს ერთხელ ქმნის და vectors.json-ში ინახავს
    if os.path.exists("vectors.json"):
        with open("vectors.json", encoding="utf-8") as file:
            return json.load(file)

    index = build_index()
    if index:
        with open("vectors.json", "w", encoding="utf-8") as file:
            json.dump(index, file)
    return index

def get_score(item):
    return item["score"]


def semantic_search(query, limit=3):
    for p in PRODUCTS:
        if str(p["id"]).lower() == query.strip().lower():
            return [{"product": p, "score": 1.0}]
    
    index = load_index()
    user_vector = get_embeddings([query])[0]

    results = []
    for p in PRODUCTS:
        product_id = str(p["id"])
        score = cosine_similarity(user_vector, index[product_id])
        results.append({
            "product": p,
            "score": score,
        })

    results.sort(key=get_score, reverse=True)
    return results[:limit]
