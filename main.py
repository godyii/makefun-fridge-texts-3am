from pathlib import Path

ENTRY = "3:07 AM - It's the cheesecake. The salad is asleep. This is our moment; bring a fork and act casual."

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
