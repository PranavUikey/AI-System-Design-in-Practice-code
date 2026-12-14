"""Mini project A: cost-aware router with escalation and a held-out report."""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

CONFIG = {
    "small": {"price": 0.05, "ms": 200},
    "medium": {"price": 0.40, "ms": 700},
    "large": {"price": 2.00, "ms": 1800},
}
TIERS = ["small", "medium", "large"]
RISKY = ("allerg", "charged", "fraud", "legal", "lawyer", "sick", "money",
         "police", "refund", "hurt", "stolen")


def rows(label, text):
    return [(q.strip(), label) for q in text.split("|")]


TRAIN = (
    rows("small",
         "where is my order|track order|order status please|when do slots open|"
         "delivery time today|is it on the way|show my last order|wen will it arrive")
    + rows("medium",
           "how do i change my address|can i swap an item|explain membership renewal|"
           "why did the coupon fail|move my slot to evening|compare the plans|"
           "can i add an item after paying|how does substitution work")
    + rows("large",
           "i was charged twice|my kid fell sick after eating|i will go to a lawyer|"
           "someone used my card|allergic reaction to snacks|my money vanished|"
           "driver hurt my dog|glass found in food")
)

# 30 cases: 12 simple, 10 medium, 8 risky. The last 10 are held out.
DEV = (
    rows("small",
         "where is order QK1|wher is my oder|status of delivery|slot timings|"
         "track my parcel|has my order left|arrival time|show order")
    + rows("medium",
           "change delivery address|swap milk for curd|how to renew plus|"
           "coupon did not apply|change slot|difference between plans|add bananas to order")
    + rows("large",
           "charged two times|child is sick|this is fraud|i need my money|legal notice")
)
HELD = (
    rows("small",
         "when will my order come|order traking|what time is delivery|is my order dispatched")
    + rows("medium",
           "can i edit my address|how do substitutions work|pause my membership")
    + rows("large",
           "allergy after the cookies|i found a stolen card charge|refund me now")
)


def train():
    q, y = zip(*TRAIN)
    return make_pipeline(
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
        LogisticRegression(C=5, max_iter=1000),
    ).fit(q, y)


def route(model, question):
    q = question.lower()
    if any(w in q for w in RISKY):
        return "large"
    probs = model.predict_proba([q])[0]
    label = str(model.classes_[probs.argmax()])
    return "medium" if label == "small" and probs.max() < 0.45 else label


def call(tier, question, need, fail=frozenset()):
    """Fake model: it answers well only if its tier is strong enough and it is up."""
    if tier in fail:
        raise TimeoutError(tier)
    return {"ok": TIERS.index(tier) >= TIERS.index(need)}


def answer(model, question, need, fail=frozenset(), baseline=False):
    """Try the routed tier, then escalate while the checker rejects or the call fails."""
    start = "large" if baseline else route(model, question)
    cost = ms = 0
    for tier in TIERS[TIERS.index(start):]:
        cost += CONFIG[tier]["price"]
        ms += CONFIG[tier]["ms"]
        try:
            if call(tier, question, need, fail)["ok"]:  # stands in for a real checker
                return {"start": start, "ok": True, "cost": cost, "ms": ms}
        except TimeoutError:
            pass
    return {"start": start, "ok": False, "cost": cost, "ms": ms}  # hand over to a person


def report(model, cases, **kw):
    out = [(q, need, answer(model, q, need, **kw)) for q, need in cases]
    return {
        "accuracy": np.mean([r["ok"] for *_, r in out]),
        "under_routed": [q for q, need, r in out
                         if TIERS.index(r["start"]) < TIERS.index(need)],
        "risky_to_small": [q for q, need, r in out
                           if need == "large" and r["start"] == "small"],
        "cost": round(sum(r["cost"] for *_, r in out), 2),
        "p95_ms": float(np.percentile([r["ms"] for *_, r in out], 95)),
    }


if __name__ == "__main__":
    m = train()
    for name, cases in (("development", DEV), ("held out", HELD)):
        print(name, "\n router ", report(m, cases),
              "\n baseline", report(m, cases, baseline=True))
