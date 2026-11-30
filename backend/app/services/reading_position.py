"""The reader's saved place in a book, as a spoiler limit.

The Flutter reader saves `current_page` 0-based ("p. 0" is the first page)
while ingested text, /content and every spoiler limit number pages from 1.
So a PDF's saved page is shifted by one here. EPUB chapters are saved
1-based already and pass through unchanged.

Use this whenever a spoiler limit comes from *saved* progress. A position
sent with a request by the app (e.g. Ask AI's `reading_position`) is
already 1-based and must not go through it.
"""
from __future__ import annotations


def unit_for(book) -> str:
    """'page' for a PDF, 'chapter' for anything else (EPUB)."""
    return "page" if book.file_type == "pdf" else "chapter"


def saved_limit(book, progress) -> int | None:
    """How far the reader has got, as a 1-based page (PDF) or chapter
    (EPUB), from saved progress. None when nothing is saved."""
    if progress is None:
        return None
    if unit_for(book) == "page":
        saved = progress.current_page
        return saved + 1 if saved is not None else None
    return progress.current_chapter
