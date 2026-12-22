"""The concept graph and the course content behind it.

This module owns one decision: how courses are written down. It reads every
topic under ``content/`` (YAML for the graph, Markdown for lessons) and turns
it into a single concept graph shared by all topics, so a prerequisite such as
group theory is one node, whichever course needs it.

Callers never see files, folders or the YAML/Markdown format, and never see a
broken graph: the whole graph is checked once, in ``Library.load``.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


class ContentError(Exception):
    """The course content is invalid. The message names the file and the problem."""


class UnknownNode(KeyError):
    """No topic or module has the requested id."""


@dataclass(frozen=True)
class Topic:
    """A course listed on the first page, such as "Introductory vector spaces"."""

    id: str
    title: str
    summary: str


@dataclass(frozen=True)
class Node:
    """One piece of maths in a topic graph.

    ``kind`` is "prerequisite", "module" or "follow-on". Only modules have a
    lesson page, and ``order`` gives their position in the course (1 to 7 for
    vector spaces); it is ``None`` for the other kinds.
    """

    id: str
    title: str
    kind: str
    order: int | None


@dataclass(frozen=True)
class Edge:
    """A dependency: ``source`` is needed to learn ``target``.

    ``carries`` names the idea that crosses the link, for example
    "a subspace is a subgroup closed under scaling". It later becomes a
    recall question at the start of the target's lesson.
    """

    source: str
    target: str
    carries: str


@dataclass(frozen=True)
class TopicGraph:
    """Everything the topic graph page draws: the nodes and the edges between them."""

    topic: Topic
    nodes: tuple[Node, ...]
    edges: tuple[Edge, ...]


@dataclass(frozen=True)
class LeanStep:
    """One step of the Lean/Mathlib proof, as shown in a lesson.

    ``code`` is the Lean source; ``explanation`` says in words what it does.
    The step is checked by building the ``lean/`` project, not by the app.
    """

    explanation: str
    code: str


@dataclass(frozen=True)
class Lesson:
    """The full content of one module's lesson page, with nothing locked.

    Pages should not show this directly: ``Progress.view`` decides which parts
    may be shown now.
    """

    module_id: str
    title: str
    recall: tuple[str, ...]
    problem: str
    hints: tuple[str, ...]
    outline: str
    lean_steps: tuple[LeanStep, ...]


class Library:
    """All topics, joined into one concept graph."""

    @classmethod
    def load(cls, content_dir: Path) -> Library:
        """Read every topic under ``content_dir`` and check the whole graph.

        Checks that there are no cycles, that every edge points to a known
        node, and that every module has a lesson file with a problem, at least
        one hint, an outline and Lean steps.

        Raises ``ContentError`` naming the first broken file.
        """
        raise NotImplementedError

    def topics(self) -> list[Topic]:
        """Return the topics for the first page, in display order."""
        raise NotImplementedError

    def graph(self, topic_id: str) -> TopicGraph:
        """Return a topic's modules with their prerequisites and follow-on topics.

        Raises ``UnknownNode`` if no topic has this id.
        """
        raise NotImplementedError

    def lesson(self, module_id: str) -> Lesson:
        """Return the full lesson for a module.

        ``recall`` holds one question per incoming edge, built from what that
        edge carries. Raises ``UnknownNode`` if no module has this id.
        """
        raise NotImplementedError
