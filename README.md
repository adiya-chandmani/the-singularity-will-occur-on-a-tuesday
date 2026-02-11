# the-singularity-will-occur-on-a-tuesday

**Trend:** The Singularity will occur on a Tuesday

- Source: hackernews
- Link: https://campedersen.com/singularity

## Goal

Build a tiny app inspired by: The Singularity will occur on a Tuesday

## Core features

- Trend card (title + source link)
- Quick notes stored locally (SQLite)
- Export notes as JSON

## Scope cuts

- No auth
- No payments
- No complex infra

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
./run.sh
```

Then open: http://127.0.0.1:8000
