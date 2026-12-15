# Inspect AI practice repo

A minimal local setup for running evals with [Inspect AI](https://inspect.aisi.org.uk/).
`hello_eval.py` defines one tiny task (`hello_arithmetic`, 3 arithmetic questions) that shows
the three parts of every Inspect task: **dataset → solver → scorer**.

Tested with: macOS, uv 0.13, Python 3.12 (managed by uv), inspect-ai 0.3.297.

## 1. One-time setup

```bash
brew install uv
```

```bash
uv sync
```

`uv sync` creates `.venv/` and installs the exact versions pinned in `uv.lock`.

## 2. Add your API key (locally, never committed)

```bash
cp .env.example .env
```

Open `.env` in an editor and paste your key after `ANTHROPIC_API_KEY=` (or `OPENAI_API_KEY=`).
Inspect reads `.env` from the current folder automatically. `.env` is in `.gitignore`;
confirm with:

```bash
git check-ignore -v .env
```

## 3. Run one sample

Free, no key needed (Inspect's built-in fake model, good for checking the pipeline):

```bash
uv run inspect eval hello_eval.py --model mockllm/model --limit 1
```

Accuracy is 0 here by design: the mock model always answers "Default output from mockllm/model".

With a real, cheap model:

```bash
uv run inspect eval hello_eval.py --model anthropic/claude-haiku-4-5 --limit 1
```

```bash
uv run inspect eval hello_eval.py --model openai/gpt-4o-mini --limit 1
```

Drop `--limit 1` to run all 3 samples. Each run writes a `.eval` log into `logs/` (gitignored).

## 4. Open the log viewer

```bash
uv run inspect view --log-dir logs
```

Then open http://127.0.0.1:7575 . Click a sample to see the input, target, model answer,
score, and the full message transcript. Stop the viewer with Ctrl+C.

## Notes

- The mock model uses `tiktoken`, which downloads a tokenizer file the first time (needs internet once).
- If an Anthropic run fails with a connection or auth error, check that `ANTHROPIC_BASE_URL`
  is not set in your shell (`echo $ANTHROPIC_BASE_URL` should print nothing). A key exported in your
  shell (`ANTHROPIC_API_KEY`) overrides the one in `.env`.
- First real run (2026-12-14): `claude-haiku-4-5`, 1 sample, 33 tokens, accuracy 1.0.
