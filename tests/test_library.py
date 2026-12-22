"""Tests for ``learn.library`` through its public interface.

Each test writes a small course into a temporary folder and loads it.
"""


def test_loads_topics_in_display_order():
    """``topics()`` lists every topic folder, in the order the content gives."""
    raise NotImplementedError


def test_shared_prerequisite_is_one_node():
    """Two topics that need group theory point to the same node."""
    raise NotImplementedError


def test_rejects_cycle():
    """A cycle in the graph raises ``ContentError`` naming the topic file."""
    raise NotImplementedError


def test_rejects_edge_to_unknown_node():
    """An edge to an id that does not exist raises ``ContentError``."""
    raise NotImplementedError


def test_rejects_module_without_problem():
    """A lesson file missing its Problem section raises ``ContentError``."""
    raise NotImplementedError


def test_lesson_recall_comes_from_incoming_edges():
    """Each incoming edge gives one recall question, built from what it carries."""
    raise NotImplementedError


def test_unknown_id_raises_unknown_node():
    """``graph`` and ``lesson`` raise ``UnknownNode`` for ids that do not exist."""
    raise NotImplementedError
