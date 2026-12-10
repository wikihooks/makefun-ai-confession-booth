"""Write one AI confession sentence to /output/entry.txt.

The bounty sandbox provides no network, so the entry is fully
self-contained: one fixed sentence, validated before it is written.
"""

import os
import re
import tempfile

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


def main() -> None:
    text = validated_confession()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # The grader reads the entry as a different user, so the output
    # directory and file must be world-readable/executable.
    os.chmod(OUTPUT_DIR, 0o755)
    # Write to a temp file in the same directory, then rename, so a
    # partial write can never leave a truncated entry behind.
    # mkstemp creates the file mode 0600, so chmod it to 0644 before
    # the rename or the grader cannot read the final entry.
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
        os.chmod(OUTPUT_PATH, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
