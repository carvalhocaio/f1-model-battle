# F1 Model Battle

Compare how different LLMs answer Formula 1 technical questions using the [OpenRouter](https://openrouter.ai/) unified API.

Built as an extension of the learning project from [openrouter-api](https://github.com/carvalhocaio/openrouter-api), going beyond a single tutorial to explore the real value of OpenRouter: querying multiple models through one interface.

## What It Does

Sends the same F1 question to each model and displays:

- Each model's answer (rendered as Markdown)
- Response time
- Token usage (prompt / completion / total)
- A summary table comparing speed and verbosity

## Models Used

| Model | Provider |
|-------|----------|
| `meta-llama/llama-3.1-8b-instruct` | Meta |
| `stepfun/step-3.5-flash:free` | StepFun |
| `nvidia/nemotron-3-nano-30b-a3b:free` | NVIDIA |

You can add or swap models by editing `src/models.py`.

## Questions Available

| # | Topic |
|---|-------|
| 1 | Pit Stop Strategy (undercut vs overcut) |
| 2 | Aerodynamics (dirty air effect) |
| 3 | Safety Car Rules (DRS restriction) |
| 4 | Tyre Compounds (soft / medium / hard) |
| 5 | Points System (current format) |

You can add your own questions in `src/questions.py`.

## Project Structure

```
f1-model-battle/
├── main.py              # entry point — pick a question and run the battle
├── src/
│   ├── __init__.py      # package exports
│   ├── battle.py        # queries each model via OpenRouter
│   ├── display.py       # formats and prints results using Rich
│   ├── models.py        # list of models to include in the battle
│   └── questions.py     # bank of F1 questions
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── .env                 # your API key (not committed)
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

## Dependencies

- Python 3.10+
- `requests`
- `python-decouple`
- `rich`
- OpenRouter API key (`OPENROUTER_API_KEY`)

## Reference

- [openrouter-api](https://github.com/carvalhocaio/openrouter-api) — base learning project
- [Real Python: How to Use the OpenRouter API](https://realpython.com/openrouter-api/)
- [OpenRouter Docs](https://openrouter.ai/docs)
