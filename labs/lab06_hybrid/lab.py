"""Starter for lab06_hybrid. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
DOCS = [('pay', 'public', 'Error PAY-4012 means the bank declined the payment'), ('veg', 'public', 'Report rotten vegetables or damaged produce for a refund'), ('slot', 'public', 'Delivery slots can be changed before packing'), ('fraud', 'staff', 'Staff guide to payment fraud and declined cards')]

def rrf(rankings: list, k: int=60) -> list:
    raise NotImplementedError('your task')

def search(question: str, role: str='public', top: int=3) -> list:
    raise NotImplementedError('your task')

def recall_at_k(found: list, relevant: set, k: int) -> float:
    raise NotImplementedError('your task')
if __name__ == '__main__':
    for q in ['PAY-4012', 'my veggies are rotting', 'payment fraud']:
        print(q, '->', search(q))
