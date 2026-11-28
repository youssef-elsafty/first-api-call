# Week 3 Assignment: Your First API Call

One Python script that sends a system prompt and a user prompt to a chat-completion
endpoint, prints the answer, the token counts, and the estimated cost of the call.

## Files

| File | What it is |
| --- | --- |
| `first_api_call.py` | The script |
| `.env.example` | Template for the key file (the real `.env` is never committed) |
| `.gitignore` | Keeps `.env` and the virtual environment out of Git |
| `output.txt` | A saved copy of the script's output |

## How to run

```bash
python -m venv venv
# Windows: venv\Scripts\activate    |  Mac/Linux: source venv/bin/activate
pip install openai python-dotenv
copy .env.example .env               # Mac/Linux: cp .env.example .env
# open .env and paste your real key
python first_api_call.py
```

## Switching provider or model

Everything is in one block at the top of the script. Change `PROVIDER`, or pass the
provider name on the command line:

```bash
python first_api_call.py gemini          # gemini-3.1-flash-lite
python first_api_call.py gemini_compare  # gemini-3.5-flash-lite, for the cost comparison
```

## Cost formula

```
cost = (input_tokens × input_price + output_tokens × output_price) / 1,000,000
```

Prices are per 1 million tokens, taken from the providers' pricing pages (24 Oct 2026).

## Output

See `output.txt`.

## Model comparison

| Model | Input tokens | Output tokens | Estimated cost |
| --- | --- | --- | --- |
| gemini-3.1-flash-lite | 46 | 85 | $0.000139 (about $0.14 per 1,000 calls) |
| gemini-3.5-flash-lite | 46 | 120 | $0.000314 (about $0.31 per 1,000 calls) |

Both calls used the same prompt, so the input tokens are the same (46).
Gemini 3.5 Flash-Lite wrote a longer answer (120 output tokens instead of 85) and
its prices are higher, so the same question cost about 2.3 times more.
Most of the cost comes from the output tokens, because output is priced much higher
than input. I used the free tier, so my real cost was $0; these are the paid-tier estimates.
