"""Starter for lab02_tokens. Complete the functions that raise NotImplementedError.
See the book for the task list. The reference solution is in solution.py."""
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
CORPUS = ['where is my order', 'my order is late', 'refund for damaged order', 'delivery slots run from seven to eleven', 'damaged items can be refunded'] * 20

def train_tokenizer(texts=CORPUS, vocab_size=120) -> Tokenizer:
    tok = Tokenizer(models.BPE(unk_token='[UNK]'))
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    trainer = trainers.BpeTrainer(vocab_size=vocab_size, special_tokens=['[UNK]'], show_progress=False)
    tok.train_from_iterator(texts, trainer)
    return tok

def count(tok: Tokenizer, text: str) -> int:
    return len(tok.encode(text).ids)

def call_cost(tokens_in: int, tokens_out: int, price_in: float, price_out: float) -> float:
    raise NotImplementedError('your task')

def fit_to_budget(tok, system: str, turns: list, budget: int) -> list:
    raise NotImplementedError('your task')

class SpendGuard:

    def __init__(self, daily_limit: float):
        self.limit, self.spent = (daily_limit, 0.0)

    def charge(self, cost: float) -> bool:
        raise NotImplementedError('your task')
if __name__ == '__main__':
    tok = train_tokenizer()
    for text in ['where is my order', 'zyx unfamiliar words']:
        print(count(tok, text), tok.encode(text).tokens)
    print(f'Rs {call_cost(2000, 300, 50, 150):.3f} per call')
