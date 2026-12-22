"""Serve the topics page, the topic graph page and the lesson pages.

Pages only turn the answers of ``Library`` and ``Progress`` into HTML; they
hold no course logic and no unlock rules. The web framework is a detail of
this module and can change without touching ``library`` or ``progress``.

Routes:
    GET  /                          topics page
    GET  /topics/<topic_id>         topic graph page
    GET  /lessons/<module_id>       lesson page
    POST /lessons/<module_id>/attempt
    POST /lessons/<module_id>/hint
"""

from __future__ import annotations

from learn.library import Library
from learn.progress import Progress


def serve(library: Library, progress: Progress, port: int = 8000) -> None:
    """Serve the app on localhost at ``port`` until stopped.

    Unknown topic or module ids give a 404 page, not an error trace.
    """
    raise NotImplementedError


def topics_page(library: Library) -> str:
    """Render the first page: every topic, each linking to its graph."""
    raise NotImplementedError


def graph_page(library: Library, progress: Progress, topic_id: str) -> str:
    """Render a topic's dependency graph.

    Prerequisites, modules and follow-on topics are drawn as a diagram; each
    module links to its lesson, and modules with an attempt are marked done.
    """
    raise NotImplementedError


def lesson_page(progress: Progress, module_id: str) -> str:
    """Render a lesson from ``progress.view``: recall questions, then the problem.

    Shows the hints revealed so far, a button for the next one, a box for an
    attempt, and the outline and Lean steps only once they are unlocked.
    """
    raise NotImplementedError


def submit_attempt(progress: Progress, module_id: str, text: str) -> str:
    """Record an attempt and return the lesson page, now showing the outline."""
    raise NotImplementedError


def reveal_hint(progress: Progress, module_id: str) -> str:
    """Reveal the next hint and return the lesson page."""
    raise NotImplementedError
