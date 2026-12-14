"""Lab 2: count tokens with a real tokenizer library and guard the budget."""
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

CORPUS = [
    "where is my order",
    "my order is late",
    "refund for damaged order",
    "delivery slots run from seven to eleven",
    "damaged items can be refunded",
] * 20


def train_tokenizer(texts=CORPUS, vocab_size=120) -> Tokenizer:
    tok = Tokenizer(models.BPE(unk_token="[UNK]"))
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    trainer = trainers.BpeTrainer(
        vocab_size=vocab_size, special_tokens=["[UNK]"], show_progress=False
    )
    tok.train_from_iterator(texts, trainer)
    return tok


def count(tok: Tokenizer, text: str) -> int:
    return len(tok.encode(text).ids)


def call_cost(
    tokens_in: int, tokens_out: int, price_in: float, price_out: float
) -> float:
    return (tokens_in * price_in + tokens_out * price_out) / 1_000_000


def fit_to_budget(tok, system: str, turns: list, budget: int) -> list:
    used = count(tok, system)
    if used > budget:
        raise ValueError("system text does not fit")
    kept = []
    for turn in reversed(turns):
        size = count(tok, turn)
        if used + size > budget:
            break
        kept.append(turn)
        used += size
    return [system] + kept[::-1]


class SpendGuard:
    def __init__(self, daily_limit: float):
        self.limit, self.spent = daily_limit, 0.0

    def charge(self, cost: float) -> bool:
        if cost < 0 or self.spent + cost > self.limit:
            return False
        self.spent += cost
        return True


if __name__ == "__main__":
    tok = train_tokenizer()
    for text in ["where is my order", "zyx unfamiliar words"]:
        print(count(tok, text), tok.encode(text).tokens)
    print(f"Rs {call_cost(2000, 300, 50, 150):.3f} per call")
