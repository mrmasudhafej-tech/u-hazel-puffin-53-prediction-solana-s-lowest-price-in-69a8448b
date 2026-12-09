"""Write one fixed SOL lowest-price prediction line to /output/entry.txt."""

from pathlib import Path

TEXT = "SOL bottoms at $56.87 in the next 24 hours, retesting its December 6 low after a 30% slide in the past month."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
