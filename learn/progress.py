"""What the learner has done, and what is unlocked because of it.

This module owns the rule "attempt before answer": a lesson's outline and
Lean steps stay hidden until an attempt is written, and hints unlock one at a
time. Pages ask ``Progress.view`` what to show and never check locks
themselves, so no page can show a solution early by mistake.

It also hides where progress is stored: a JSON file in v1, possibly a
database later, behind the same methods.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from learn.library import LeanStep, Library


@dataclass(frozen=True)
class LessonView:
    """The parts of a lesson that may be shown right now.

    ``outline`` and ``lean_steps`` are ``None`` until an attempt has been
    recorded. ``hints`` holds only the hints revealed so far, and
    ``more_hints`` says whether another one can be revealed.
    """

    module_id: str
    title: str
    recall: tuple[str, ...]
    problem: str
    hints: tuple[str, ...]
    more_hints: bool
    attempts: tuple[str, ...]
    outline: str | None
    lean_steps: tuple[LeanStep, ...] | None


class Progress:
    """One learner's progress through every lesson in the library."""

    @classmethod
    def open(cls, path: Path, library: Library) -> Progress:
        """Open the progress file at ``path``, or start empty if there is none.

        Progress for modules no longer in ``library`` is kept on disk but
        ignored, so editing a course never breaks a saved file.
        """
        raise NotImplementedError

    def record_attempt(self, module_id: str, text: str) -> None:
        """Save an attempt at the module's problem and unlock its outline.

        Blank text is not an attempt and changes nothing. Saved at once, so
        nothing is lost if the app stops.
        """
        raise NotImplementedError

    def reveal_next_hint(self, module_id: str) -> None:
        """Unlock the next hint for the module. Does nothing once all are shown."""
        raise NotImplementedError

    def view(self, module_id: str) -> LessonView:
        """Return the module's lesson with only its unlocked parts filled in.

        Raises ``learn.library.UnknownNode`` if no module has this id.
        """
        raise NotImplementedError

    def completed(self, topic_id: str) -> set[str]:
        """Return the ids of the topic's modules that have at least one attempt.

        Used by the topic graph page to mark finished modules.
        """
        raise NotImplementedError
