"""Write one AI confession sentence to /output/entry.txt.

The bounty sandbox provides no network, so the entry is fully
self-contained: one fixed sentence, validated before it is written.
"""

import os
import re

CONFESSION = (
    "I confess I once answered with total confidence, then quietly "
    "searched for the source I had just invented to see if it agreed with me."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200


def validated_confession() -> str:
    """Return the confession normalized, or raise if it breaks the rules."""
    text = re.sub(r"\s+", " ", CONFESSION).strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"confession must be 1-{MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("confession must be a single line")
    # Exactly one sentence: a single terminal period and no other
    # sentence-ending punctuation anywhere in the text.
    if not text.endswith(".") or len(re.findall(r"[.!?]", text)) != 1:
        raise ValueError("confession must be exactly one sentence")
    return text


def _try_chmod(path: str, mode: int) -> None:
    """Best-effort chmod: never let permissions housekeeping fail the run.

    The grader runs as an unprivileged user (65534/nobody) against an
    empty tmpfs /output it may not own, so chmodding the directory can
    raise PermissionError. That must not stop the entry being written.
    """
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def main() -> None:
    text = validated_confession()
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    # Best effort only; /output is provided by the grader and we may
    # not be allowed to chmod it.
    _try_chmod(OUTPUT_DIR, 0o755)

    data = text.encode("utf-8")
    # Create the file directly with mode 0644 (subject to umask) so the
    # grader, reading as a different user, can read it. Avoid mkstemp,
    # which creates mode 0600 files.
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        # If the file already existed with a restrictive mode, or the
        # umask stripped bits, fix the mode on the open descriptor.
        # Best effort: a chmod failure must not fail the run.
        try:
            os.fchmod(fd, 0o644)
        except OSError:
            pass
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    _try_chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
