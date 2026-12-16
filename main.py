from pathlib import Path

ENTRY = "3:00 AM — The leftover noodles say hi. They've been thinking about you since dinner. Come downstairs, we won't tell the salad."

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
