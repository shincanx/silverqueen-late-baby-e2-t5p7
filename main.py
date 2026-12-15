import os
from pathlib import Path

TEXT = "Sorry, ten minutes out: my neighbour asked me to hold her baby 'for one second,' and the baby and I have now seen things."


def output_path() -> Path:
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented fallback.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured or "/output") / "entry.txt"


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise ValueError("entry text must be 1-140 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
