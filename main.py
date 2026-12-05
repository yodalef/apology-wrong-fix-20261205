# The Apology After the Wrong Fix - make.fun entry
# The entry is the funniest one-line apology an AI sends after
# confidently fixing the wrong bug. Running this program writes the
# line to /output/entry.txt.
# The laugh has to come from the overconfidence, so the apology
# reports the fix like a victory first.
import os

TEXT = (
    "Good news: I fixed the bug. Bad news: it was the wrong bug, "
    "in the wrong service, and the real one just sent its regards."
)
LIMIT = 200


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main() -> None:
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
