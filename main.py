"""One Brutally Honest Sentence - make.fun bounty entry.

Writes the entry line to /output/entry.txt (the grader sets
MAKEFUN_OUTPUT_DIR). Deterministic, standard library only.
"""

import os

LINE = "Senior AI engineer, self-taught, self-hosted, self-funded: every line I ship is just me paying rent on the server I live in."


MIN_CHARS = 1
MAX_CHARS = 280


def check_line(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(line)} outside {MIN_CHARS}-{MAX_CHARS} chars"
        )
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main():
    check_line(LINE)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, f".entry.txt.{os.getpid()}.tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, final_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
