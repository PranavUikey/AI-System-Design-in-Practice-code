"""Lab 6: BM25 plus character n-grams, rank fusion, permissions and recall."""
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = [
    ("pay", "public", "Error PAY-4012 means the bank declined the payment"),
    ("veg", "public", "Report rotten vegetables or damaged produce for a refund"),
    ("slot", "public", "Delivery slots can be changed before packing"),
    ("fraud", "staff", "Staff guide to payment fraud and declined cards"),
]


def rrf(rankings: list, k: int = 60) -> list:
    scores = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, 1):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)
    return sorted(scores, key=lambda d: (-scores[d], d))


def search(question: str, role: str = "public", top: int = 3) -> list:
    docs = [d for d in DOCS if role == "staff" or d[1] == "public"]
    ids = [d[0] for d in docs]
    bm25 = BM25Okapi([d[2].lower().split() for d in docs])
    keyword = bm25.get_scores(question.lower().split())
    vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
    matrix = vec.fit_transform(d[2] for d in docs)
    chars = cosine_similarity(vec.transform([question]), matrix)[0]
    rankings = [
        [i for s, i in sorted(zip(scores, ids), reverse=True) if s > 0]
        for scores in (keyword, chars)
    ]
    return rrf(rankings)[:top]


def recall_at_k(found: list, relevant: set, k: int) -> float:
    return len(set(found[:k]) & relevant) / len(relevant)


if __name__ == "__main__":
    for q in ["PAY-4012", "my veggies are rotting", "payment fraud"]:
        print(q, "->", search(q))
