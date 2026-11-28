"""
Week 3 - Your First API Call
Sends a system prompt + user prompt to a chat-completion endpoint,
prints the answer, the token counts, and the estimated cost.
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI, APIError

# ============================================================
# Settings: change this ONE block to switch provider / model
# Prices are USD per 1 million tokens (checked 24 Oct 2026).
# ============================================================
PROVIDER = "gemini"  # "openai" | "gemini" | "gemini_compare" | "ollama"
# You can also choose from the command line:  python first_api_call.py gemini_compare

PROVIDERS = {
    "openai": {
        "key_name": "OPENAI_API_KEY",
        "base_url": None,  # library default
        "model": "gpt-6-luna",
        "input_price": 0.10,
        "output_price": 0.50,
    },
    "gemini": {
        "key_name": "GEMINI_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "model": "gemini-3.1-flash-lite",
        "input_price": 0.25,
        "output_price": 1.50,
    },
    "gemini_compare": {          # second model, used to compare the cost
        "key_name": "GEMINI_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "model": "gemini-3.5-flash-lite",
        "input_price": 0.30,
        "output_price": 2.50,
    },
    "ollama": {
        "key_name": None,  # no real key needed
        "base_url": "http://localhost:11434/v1/",
        "model": "llama3.2",
        "input_price": 0.0,
        "output_price": 0.0,
    },
}

SYSTEM_PROMPT = (
    "You are a patient Discrete Mathematics teaching assistant for "
    "first-year engineering students. Explain simply, in at most 3 short "
    "sentences, with one tiny example."
)
USER_PROMPT = "What is the difference between an implication and a biconditional?"
# ============================================================


def get_api_key(key_name):
    """Read the key from .env; stop with a clear message if it is missing."""
    if key_name is None:          # Ollama: any text works as the key
        return "ollama"
    load_dotenv()
    key = os.getenv(key_name)
    if not key:
        sys.exit(f"Error: {key_name} was not found. "
                 f"Put it in a .env file next to this script.")
    return key


def estimate_cost(input_tokens, output_tokens, input_price, output_price):
    """Cost = (in x in_price + out x out_price) / 1,000,000"""
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


def main():
    provider = sys.argv[1] if len(sys.argv) > 1 else PROVIDER
    if provider not in PROVIDERS:
        sys.exit(f"Error: unknown provider '{provider}'. Choose one of: {', '.join(PROVIDERS)}")
    cfg = PROVIDERS[provider]
    client = OpenAI(api_key=get_api_key(cfg["key_name"]), base_url=cfg["base_url"])

    try:
        response = client.chat.completions.create(
            model=cfg["model"],
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": USER_PROMPT},
            ],
        )
    except APIError as err:   # wrong key (401), quota (429), wrong model name...
        sys.exit(f"API error from {cfg['model']}: {err}")

    # 1) The answer lives in the first choice
    print(response.choices[0].message.content)
    print()

    # 2) Token counts live in response.usage (some providers skip it)
    usage = response.usage
    if usage is None:
        print(f"Model:          {cfg['model']}")
        print("This provider/model did not return token counts. "
              "Try another model to get the token count and cost.")
        return

    cost = estimate_cost(usage.prompt_tokens, usage.completion_tokens,
                         cfg["input_price"], cfg["output_price"])

    print(f"Model:          {cfg['model']}")
    print(f"Input tokens:   {usage.prompt_tokens}")
    print(f"Output tokens:  {usage.completion_tokens}")
    print(f"Total tokens:   {usage.total_tokens}")
    print(f"Estimated cost: ${cost:.6f}   (about ${cost * 1000:.4f} per 1,000 calls)")


if __name__ == "__main__":
    main()
