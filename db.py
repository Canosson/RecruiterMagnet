import sqlite3
from datetime import datetime, timezone

DB_PATH = "post_history.db"


def _get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with _get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS post_history (
                id                  INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at          TEXT    NOT NULL,
                topic               TEXT    NOT NULL,
                persona             TEXT,
                draft               TEXT    NOT NULL,
                hook_score          INTEGER NOT NULL,
                relevance_score     INTEGER NOT NULL,
                authenticity_score  INTEGER NOT NULL,
                cta_score           INTEGER NOT NULL,
                overall_score       INTEGER NOT NULL,
                iterations          INTEGER NOT NULL
            )
        """)


def save_run(
    topic: str,
    persona: str | None,
    draft: str,
    hook_score: int,
    relevance_score: int,
    authenticity_score: int,
    cta_score: int,
    overall_score: int,
    iterations: int,
) -> None:
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    with _get_conn() as conn:
        conn.execute(
            "INSERT INTO post_history "
            "(created_at, topic, persona, draft, "
            "hook_score, relevance_score, authenticity_score, "
            "cta_score, overall_score, iterations) "
            "VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                created_at, topic, persona or None, draft,
                hook_score, relevance_score, authenticity_score,
                cta_score, overall_score, iterations,
            ),
        )


def load_history(limit: int = 20) -> list:
    with _get_conn() as conn:
        return conn.execute(
            "SELECT * FROM post_history ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
