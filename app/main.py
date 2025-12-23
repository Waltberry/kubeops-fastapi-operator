from fastapi import FastAPI
from pydantic import BaseModel
from .db import get_conn
from .migrations import migrate

app = FastAPI(title="KubeOps App", version="0.1.0")

class NoteIn(BaseModel):
    message: str

@app.on_event("startup")
def startup():
    # Run simple migration on app startup (operator also triggers migration job-like behavior)
    migrate()

@app.get("/healthz")
def healthz():
    return {"ok": True}

@app.get("/readyz")
def readyz():
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()
        return {"ready": True}
    except Exception as e:
        return {"ready": False, "error": str(e)}

@app.post("/notes")
def create_note(note: NoteIn):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO notes(message) VALUES(%s) RETURNING id;", (note.message,))
            new_id = cur.fetchone()["id"]
        conn.commit()
    return {"id": new_id, "message": note.message}

@app.get("/notes")
def list_notes():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, message, created_at FROM notes ORDER BY id DESC LIMIT 50;")
            rows = cur.fetchall()
    return {"items": rows}
