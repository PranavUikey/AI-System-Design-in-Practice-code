"""Starter for lab03_router. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
RISKY = ('allergy', 'allergic', 'charged', 'fraud', 'legal', 'money', 'refund', 'sick')
TRAIN = [('where is my order', 'small'), ('track my order', 'small'), ('what time do slots open', 'small'), ('delivery timing today', 'small'), ('is my order on the way', 'small'), ('show order status', 'small'), ('how do i change my delivery address for tomorrow', 'medium'), ('can i swap an item before dispatch', 'medium'), ('explain how membership renewal works', 'medium'), ('why did my coupon not apply to this basket', 'medium'), ('help me change the slot after paying', 'medium'), ('compare the two membership plans', 'medium'), ('i was charged twice', 'large'), ('my child fell sick after eating this', 'large'), ('i will take legal action', 'large'), ('someone used my card fraud', 'large'), ('allergic reaction to the snack', 'large'), ('my money is gone', 'large')]

def train(data=TRAIN):
    texts, labels = zip(*data)
    model = make_pipeline(TfidfVectorizer(analyzer='char_wb', ngram_range=(3, 5)), LogisticRegression(C=5, max_iter=1000))
    return model.fit(texts, labels)

def route(model, question: str, floor: float=0.5) -> str:
    raise NotImplementedError('your task')

def report(model, cases: list) -> dict:
    raise NotImplementedError('your task')
if __name__ == '__main__':
    held_out = [('wher is my ordr', 'small'), ('charged two times!', 'large'), ('can you change my address', 'medium')]
    print(report(train(), held_out))
