# PurposeForgeAI

**2026 Prototype — machine-learning upgrade in progress**

PurposeForgeAI is an experimental, local-first conversational assistant prototype. Version 0.3.0 adds a small, dependency-free Multinomial Naive Bayes classifier that learns to sort example messages into intent categories.

> **Honest capability note:** the classifier is genuine machine learning, trained on labelled example sentences included in the source code. It classifies intent and selects response handlers through a dictionary-based registry (not an if/elif/else response chain); the handlers currently return fixed templates; it is not a generative language model (LLM) and does not have GPT-style open-ended language generation.

## Features

- Interactive command-line chat
- Per-session conversation history
- Naive Bayes intent classification trained from labelled examples
- Confidence threshold and honest fallback for unfamiliar messages
- Current date/time response
- Automated tests using Python's standard library
- No API key, payment card, or third-party package required

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run

From the repository root:

```bash
python app.py
```

Type `/help` for capabilities and `/quit` to exit.

## Test

```bash
python -m unittest discover -s tests -v
```

## How the machine-learning part works

1. The project stores labelled example sentences such as greetings and help requests.
2. The Naive Bayes learner counts words for each intent during training.
3. For a new message, it calculates which intent is most probable.
4. If confidence is too low, it uses an honest fallback instead of pretending to understand.

The model is small and its training examples are limited. It can make mistakes and should be evaluated with new test sentences before being described as reliable.

## Project layout

```
purpose_forge/
  __init__.py
  core.py
  memory.py
  ml_intent.py
app.py
tests/
  test_core.py
  test_ml_intent.py
README.md
LICENSE
```

## Roadmap

1. Expand and evaluate the labelled training dataset.
2. Add a controlled way to collect and review new training examples.
3. Explore a small neural language model as a separate future step.
4. Add a browser interface after the core is reliable.

## Release record

Version 0.3.0 is being developed on a feature branch. It is not yet merged into the main branch or declared a stable release.
