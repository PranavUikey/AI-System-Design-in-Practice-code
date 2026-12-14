"""Lab 5: retrieval with citations and an honest "I do not know"."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = {
    "refund.md": "Refunds for damaged items are issued within 5 working days. "
    "Report damage within 24 hours.",
    "delivery.md": "Delivery slots run from 7 am to 11 pm. "
    "You can change the address until the order is packed.",
    "plus.md": "QuickKart Plus members get free delivery on orders above 199 rupees.",
}


def chunk(docs: dict) -> list:
    return [
        (name, s.strip().rstrip(".") + ".")
        for name, text in docs.items()
        for s in text.split(". ")
        if s.strip()
    ]


class Index:
    def __init__(self, docs: dict = DOCS):
        self.chunks = chunk(docs)
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(text for _, text in self.chunks)

    def search(self, question: str, k: int = 2, threshold: float = 0.15) -> list:
        query = self.vectorizer.transform([question])
        scores = cosine_similarity(query, self.matrix)[0]
        order = scores.argsort()[::-1][:k]
        return [
            (float(scores[i]), *self.chunks[i])
            for i in order
            if scores[i] >= threshold
        ]

    def answer(self, question: str) -> str:
        hits = self.search(question, k=1)
        if not hits:
            return "I do not know. I will connect you to a teammate."
        _, doc, sentence = hits[0]
        return f"{sentence} [{doc}]"


if __name__ == "__main__":
    index = Index()
    for q in ["When are refunds issued?", "Do you sell car insurance?"]:
        print(q, "->", index.answer(q))
