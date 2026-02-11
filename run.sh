#!/usr/bin/env bash
set -euo pipefail
exec uvicorn app.main:app --reload --port 8000
