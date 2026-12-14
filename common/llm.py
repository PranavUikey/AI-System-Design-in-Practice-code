"""Optional connection to a real model.

Default provider is "fake": an offline stand-in that always gives an
unhelpful reply, so the labs run with no key and no network.

    LLM_PROVIDER=ollama LLM_MODEL=llama3.2:1b python common/llm.py

Supported in this copy: fake, ollama. See Appendix D of the book.
"""
import os

import httpx


def _fake(prompt: str) -> str:
    # Deliberately unhelpful, like the demo in Chapter 1: fails validation.
    return "Sure! The intent is refund."


def ask(prompt: str) -> str:
    provider = os.environ.get("LLM_PROVIDER", "fake")
    if provider == "fake":
        return _fake(prompt)
    if provider == "ollama":
        url = os.environ.get("OLLAMA_URL", "http://localhost:11434") + "/api/generate"
        body = {
            "model": os.environ.get("LLM_MODEL", "llama3.2:1b"),
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0},
        }
        reply = httpx.post(url, json=body, timeout=60)
        reply.raise_for_status()
        return reply.json()["response"]
    raise ValueError(f"unsupported LLM_PROVIDER={provider!r} in this copy")


if __name__ == "__main__":
    print(ask("Reply with JSON: {\"intent\": \"refund\"}"))
