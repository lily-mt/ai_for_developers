import math
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



def get_embeddings(texts):
    """return list of vectors in text_veclist"""
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts,
    )
    text_veclist = []
    for item in response.data:
        text_veclist.append(item.embedding)
    return text_veclist


def cosine_similarity(a, b):
    sum_vec=0
    pow_a=0
    pow_b=0
    for i in range(len(a)):
        pow_a+=a[i]*a[i]
        pow_b+=b[i]*b[i]
        sum_vec+=a[i]*b[i]
    
    len_a=math.sqrt(pow_a)
    len_b=math.sqrt(pow_b)

    return sum_vec/(len_a * len_b)



