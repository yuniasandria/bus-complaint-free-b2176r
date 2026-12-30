import os
from pathlib import Path

SENTENCE = (
    "My driver, Eddie, gets his custody weekends back if he finishes this "
    "route without a complaint, and you looked ready to file one."
)

# Sanity checks: non-empty, one sentence, fits in a tweet.
if not SENTENCE.strip():
    raise ValueError("entry sentence is empty; refusing to write a blank entry")
assert SENTENCE.count(". ") <= 1 and SENTENCE.endswith("."), "must be one sentence"
assert len(SENTENCE) <= 280, "must be at most 280 characters"


def resolve_out() -> Path:
    env = os.environ.get("ENTRY_OUT")
    base = Path(env) if env else Path("/output")
    if base.is_dir() or (env and env.endswith(os.sep)):
        return base / "entry.txt"
    return base


def main() -> None:
    out = resolve_out()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE + "\n", encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()