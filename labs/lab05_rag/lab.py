"""Starter for lab05_rag. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
DOCS = {'refund.md': 'Refunds for damaged items are issued within 5 working days. Report damage within 24 hours.', 'delivery.md': 'Delivery slots run from 7 am to 11 pm. You can change the address until the order is packed.', 'plus.md': 'QuickKart Plus members get free delivery on orders above 199 rupees.'}

def chunk(docs: dict) -> list:
    raise NotImplementedError('your task')

class Index:

    def __init__(self, docs: dict=DOCS):
        self.chunks = chunk(docs)
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.matrix = self.vectorizer.fit_transform((text for _, text in self.chunks))

    def search(self, question: str, k: int=2, threshold: float=0.15) -> list:
        raise NotImplementedError('your task')

    def answer(self, question: str) -> str:
        raise NotImplementedError('your task')
if __name__ == '__main__':
    index = Index()
    for q in ['When are refunds issued?', 'Do you sell car insurance?']:
        print(q, '->', index.answer(q))
