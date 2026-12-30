from pathlib import Path

# One sentence, in the bus's own voice, no excuses about traffic.
SENTENCE = (
    "Yeah, I'm your 7:40 Route 12 and I saw you waving at Elm Street, "
    "I just didn't feel like stopping for one guy holding a gas station coffee."
)


def main():
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(SENTENCE + "\n", encoding="utf-8")
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)
    print(f"({len(SENTENCE)} characters -> {target})")


if __name__ == "__main__":
    main()
