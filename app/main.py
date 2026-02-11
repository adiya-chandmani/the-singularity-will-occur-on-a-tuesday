from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, JSONResponse
import sqlite3
from pathlib import Path

APP_TITLE = "Daily App: the-singularity-will-occur-on-a-tuesday"
TREND_TITLE = "The Singularity will occur on a Tuesday"
SOURCE = "hackernews"
SOURCE_URL = "https://campedersen.com/singularity"

DB_PATH = Path(__file__).parent / "app.db"

app = FastAPI(title=APP_TITLE)


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        text TEXT NOT NULL
        )"""
    )
    return conn


@app.get("/", response_class=HTMLResponse)
def home():
    conn = db()
    rows = conn.execute("SELECT id, created_at, text FROM notes ORDER BY id DESC LIMIT 50").fetchall()
    conn.close()

    items = "\n".join(
        f"<li><code>{row[1]}</code> — {row[2]}</li>" for row in rows
    ) or "<li><i>No notes yet</i></li>"

    return f"""<!doctype html>
<html>
<head>
  <meta charset='utf-8'/>
  <meta name='viewport' content='width=device-width, initial-scale=1'/>
  <title>{APP_TITLE}</title>
  <style>
    body {{ font-family: ui-sans-serif, system-ui, -apple-system; max-width: 800px; margin: 40px auto; padding: 0 16px; }}
    .card {{ border: 1px solid #ddd; border-radius: 12px; padding: 16px; }}
    input[type=text] {{ width: 100%; padding: 10px; border-radius: 10px; border: 1px solid #ccc; }}
    button {{ padding: 10px 14px; border-radius: 10px; border: 1px solid #333; background: #111; color: #fff; }}
    a {{ color: #0b63ce; }}
  </style>
</head>
<body>
  <h1>{APP_TITLE}</h1>
  <div class='card'>
    <h2>Trend</h2>
    <p><b>{TREND_TITLE}</b></p>
    <p>Source: {SOURCE} — <a href='{SOURCE_URL}' target='_blank' rel='noreferrer'>open link</a></p>
  </div>

  <h2>Quick notes</h2>
  <form method='post' action='/notes'>
    <input type='text' name='text' placeholder='Add a note…' required />
    <p style='margin-top:10px;'><button type='submit'>Save</button>
    <a style='margin-left:12px;' href='/export'>Export JSON</a></p>
  </form>

  <h3>Latest</h3>
  <ul>
    {items}
  </ul>
</body>
</html>"""


@app.post("/notes")
def add_note(text: str = Form(...)):
    text = (text or "").strip()
    if not text:
        return JSONResponse({"ok": False, "error": "empty"}, status_code=400)
    conn = db()
    conn.execute("INSERT INTO notes (text) VALUES (?)", (text,))
    conn.commit()
    conn.close()
    return {"ok": True}


@app.get("/export")
def export():
    conn = db()
    rows = conn.execute("SELECT id, created_at, text FROM notes ORDER BY id ASC").fetchall()
    conn.close()
    return {
        "trend": {
            "title": TREND_TITLE,
            "source": SOURCE,
            "url": SOURCE_URL,
        },
        "notes": [
            {"id": row[0], "created_at": row[1], "text": row[2]} for row in rows
        ],
    }
