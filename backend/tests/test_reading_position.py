"""Saved progress is 0-based for PDF pages; spoiler limits are 1-based."""
from __future__ import annotations

from types import SimpleNamespace

from app.services.achievements_service import _book_finished
from app.services.reading_position import saved_limit, unit_for

PDF = SimpleNamespace(file_type="pdf", total_pages=100)
EPUB = SimpleNamespace(file_type="epub", total_pages=None)


def progress(page=None, chapter=None, percent=None):
    return SimpleNamespace(current_page=page, current_chapter=chapter, percent_complete=percent)


def test_pdf_saved_page_becomes_the_page_on_screen():
    # "p. 0" saved = page 1 on screen; 57 saved = page 58 on screen.
    assert saved_limit(PDF, progress(page=0)) == 1
    assert saved_limit(PDF, progress(page=57)) == 58


def test_epub_chapter_passes_through():
    assert saved_limit(EPUB, progress(chapter=3)) == 3


def test_nothing_saved_means_no_limit():
    assert saved_limit(PDF, None) is None
    assert saved_limit(PDF, progress()) is None
    assert saved_limit(EPUB, progress()) is None


def test_unit_for():
    assert unit_for(PDF) == "page"
    assert unit_for(EPUB) == "chapter"


def test_last_pdf_page_counts_as_finished_without_percent():
    assert _book_finished(PDF, progress(page=99)) is True
    assert _book_finished(PDF, progress(page=98)) is False
