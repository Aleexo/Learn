"""Tests for ``learn.progress``: the "attempt before answer" rule and saving."""


def test_outline_hidden_before_attempt():
    """A fresh lesson view has the problem but no outline and no Lean steps."""
    raise NotImplementedError


def test_attempt_unlocks_outline_and_lean_steps():
    """After ``record_attempt``, ``view`` includes the outline and Lean steps."""
    raise NotImplementedError


def test_blank_attempt_unlocks_nothing():
    """Whitespace-only text is not an attempt."""
    raise NotImplementedError


def test_hints_unlock_one_at_a_time():
    """Each ``reveal_next_hint`` adds one hint; extra calls after the last do nothing."""
    raise NotImplementedError


def test_progress_survives_reopening():
    """Attempts and hints are still there after opening the same file again."""
    raise NotImplementedError


def test_progress_for_removed_module_is_ignored():
    """A saved module that is no longer in the library does not break ``open``."""
    raise NotImplementedError
