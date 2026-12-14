"""Mini project B: measured search with fusion, permissions, refusal and deletion.

NOTE: the book's appendix elides the document and question tables. The data
below is a small replacement written for this repository. Replace it with a
full 30-document, 30-question set to reproduce the book's measurements.
"""
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# id|text. Ids starting with "stf" are staff-only.
RAW = """pay1|Error PAY-4012 means the bank declined your payment
ret1|Damaged items can be refunded within 5 working days after you report them
ret2|Report rotten vegetables or damaged produce within 24 hours for a refund
slot1|Delivery slots run from 7 am to 11 pm and can be changed before packing
plus1|QuickKart Plus members get free delivery on orders above 199 rupees
ord1|Order status shows packed, on the way or delivered.
stf1|Staff guide to payment fraud and declined cards"""

# kind|question|expected document id (blank means it must be refused)
Q = """code|What does PAY-4012 mean?|pay1
ord|How do I see order status?|ord1
ret|My veggies are rotten, what now?|ret2
ret|How long do damaged item refunds take?|ret1
none|Do you sell car insurance?|
none|What is the weather tomorrow?|
none|Can you write me a poem?|
acl|payment fraud guide|stf1"""

QUESTIONS = [tuple(line.split("|")) for line in Q.split("\n")]


def words(text):
    return [w.strip(".,:?") for w in text.lower().split() if w not in ENGLISH_STOP_WORDS]


class Engine:
    def __init__(self):
        self.docs = dict(line.split("|", 1) for line in RAW.split("\n"))

    def upsert(self, doc_id, text):
        self.docs[doc_id] = text

    def delete(self, doc_id):
        self.docs.pop(doc_id, None)

    def rank(self, question, ids, method):
        texts = [self.docs[i] for i in ids]
        if method == "keyword":
            scores = BM25Okapi([words(t) for t in texts]).get_scores(words(question))
            floor = 1.0
        else:
            vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 4))
            matrix = vec.fit_transform(texts)
            scores = cosine_similarity(vec.transform([question]), matrix)[0]
            floor = 0.18
        return [i for s, i in sorted(zip(scores, ids), reverse=True) if s >= floor]

    def search(self, question, staff=False, method="hybrid", k=3):
        # Permission filter runs first, so hidden text can never be ranked or returned.
        ids = [i for i in self.docs if staff or not i.startswith("stf")]
        if not ids:
            return []
        if method != "hybrid":
            return self.rank(question, ids, method)[:k]
        fused = {}
        for m in ("keyword", "chars"):
            for r, i in enumerate(self.rank(question, ids, m), 1):
                fused[i] = fused.get(i, 0) + 1 / (60 + r)
        return sorted(fused, key=lambda i: (-fused[i], i))[:k]


def evaluate(engine, method):
    hits, rr, refused, failures = [], [], [], []
    for kind, question, want in QUESTIONS:
        found = engine.search(question, staff=kind == "acl", method=method)
        if not want:
            refused.append(not found)
            ok = not found
        else:
            ok = want in found
        hits.append(ok)
        rr.append(1 / (found.index(want) + 1) if ok and want else 0)
        if not ok:
            failures.append((question, found))
    return {
        "recall@3": round(sum(hits) / len(hits), 2),
        "mrr": round(sum(rr) / len(rr), 2),
        "refusals": f"{sum(refused)}/{len(refused)}",
        "failures": failures,
    }


if __name__ == "__main__":
    engine = Engine()
    for method in ("keyword", "chars", "hybrid"):
        r = evaluate(engine, method)
        print(method, {k: v for k, v in r.items() if k != "failures"})
