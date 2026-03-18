# F1 Model Battle 🏎️

Compare how different LLMs answer Formula 1 technical questions using the [OpenRouter](https://openrouter.ai/) unified API.

Built as an extension of the learning project from [openrouter-api](https://github.com/carvalhocaio/openrouter-api), going beyond a single tutorial to explore the real value of OpenRouter: querying multiple models through one interface.

## What It Does

Sends the same F1 question to multiple models simultaneously and displays:

- 🤖 Each model's answer
- ⏱️ Response time
- 🔢 Token usage (prompt / completion / total)
- 📊 A summary comparing speed and verbosity

## Models Used

| Model | Provider |
|-------|----------|
| `google/gemini-flash-1.5` | Google |
| `meta-llama/llama-3.1-8b-instruct` | Meta |
| `mistralai/mistral-7b-instruct` | Mistral AI |
| `anthropic/claude-haiku` | Anthropic |

You can add or swap models by editing `models.py`.

## Questions Available

| # | Topic |
|---|-------|
| 1 | Pit Stop Strategy (undercut vs overcut) |
| 2 | Aerodynamics (dirty air effect) |
| 3 | Safety Car Rules (DRS restriction) |
| 4 | Tyre Compounds (soft / medium / hard) |
| 5 | Points System (current format) |

You can add your own questions in `questions.py`.

## Project Structure

```
f1-model-battle/
├── main.py          # entry point — pick a question and run the battle
├── battle.py        # queries each model via OpenRouter
├── display.py       # formats and prints results in the terminal
├── models.py        # list of models to include in the battle
├── questions.py     # bank of F1 questions
├── pyproject.toml
└── .env             # your API key (not committed)
```

## Quick Start

```bash
# install dependencies
uv sync

# create environment file
printf "OPENROUTER_API_KEY=your_openrouter_api_key_here\n" > .env

# run
uv run python main.py
```

If you prefer `pip`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install requests python-decouple
python main.py
```

## Example Output

```
======================================================================
  🏎️  F1 MODEL BATTLE — Question #1: Pit Stop Strategy
======================================================================

❓ Explain the difference between undercut and overcut pit stop strategies...

----------------------------------------------------------------------
⏳ Querying Gemini Flash 1.5...
⏳ Querying Llama 3.1 8B...
⏳ Querying Mistral 7B...
⏳ Querying Claude Haiku...

🤖 Gemini Flash 1.5
   ⏱️  1.83s  |  🔢 312 tokens total (45 prompt / 267 completion)

   The undercut involves pitting earlier than your rival to gain track
   position via fresher, faster tyres...

----------------------------------------------------------------------

📊 BATTLE SUMMARY
======================================================================

  ⚡ Fastest response : Mistral 7B (1.21s)
  📝 Most verbose     : Claude Haiku (398 tokens)
  🪶 Most concise     : Llama 3.1 8B (201 tokens)
```

## Dependencies

- Python 3.10+
- `requests`
- `python-decouple`
- OpenRouter API key (`OPENROUTER_API_KEY`)

## Reference

- [openrouter-api](https://github.com/carvalhocaio/openrouter-api) — base learning project
- [Real Python: How to Use the OpenRouter API](https://realpython.com/openrouter-api/)
- [OpenRouter Docs](https://openrouter.ai/docs)
