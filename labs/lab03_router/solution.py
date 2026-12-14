"""Lab 3: a learned router with scikit-learn, with safety rules around it."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

RISKY = (
    "allergy",
    "allergic",
    "charged",
    "fraud",
    "legal",
    "money",
    "refund",
    "sick",
)

TRAIN = [
    ("where is my order", "small"),
    ("track my order", "small"),
    ("what time do slots open", "small"),
    ("delivery timing today", "small"),
    ("is my order on the way", "small"),
    ("show order status", "small"),
    ("how do i change my delivery address for tomorrow", "medium"),
    ("can i swap an item before dispatch", "medium"),
    ("explain how membership renewal works", "medium"),
    ("why did my coupon not apply to this basket", "medium"),
    ("help me change the slot after paying", "medium"),
    ("compare the two membership plans", "medium"),
    ("i was charged twice", "large"),
    ("my child fell sick after eating this", "large"),
    ("i will take legal action", "large"),
    ("someone used my card fraud", "large"),
    ("allergic reaction to the snack", "large"),
    ("my money is gone", "large"),
]


def train(data=TRAIN):
    texts, labels = zip(*data)
    model = make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
        LogisticRegression(C=5, max_iter=1000),
    )
    return model.fit(texts, labels)


def route(model, question: str, floor: float = 0.5) -> str:
    q = question.lower()
    if any(word in q for word in RISKY):
        return "large"
    probs = model.predict_proba([q])[0]
    best = int(probs.argmax())
    label = model.classes_[best]
    if probs[best] < floor and label == "small":
        return "medium"
    return str(label)


def report(model, cases: list) -> dict:
    rank = {"small": 0, "medium": 1, "large": 2}
    right, under = 0, []
    for question, need in cases:
        got = route(model, question)
        right += got == need
        if rank[got] < rank[need]:
            under.append(question)
    return {"accuracy": right / len(cases), "under_routed": under}


if __name__ == "__main__":
    held_out = [
        ("wher is my ordr", "small"),
        ("charged two times!", "large"),
        ("can you change my address", "medium"),
    ]
    print(report(train(), held_out))
