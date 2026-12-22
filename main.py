"""Start the Learn app.

Builds the concept graph from ``content/``, opens the learner's progress file,
and serves the three pages (topics, topic graph, lesson) on localhost.
"""

from pathlib import Path

CONTENT_DIR = Path(__file__).parent / "content"
PROGRESS_FILE = Path(__file__).parent / "progress.json"


def main() -> None:
    """Load the library and progress, then serve the web app until stopped.

    Fails at start-up, with a message naming the broken file, if the course
    content is invalid, so a broken course never reaches a page.
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
