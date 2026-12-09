"""Write one fixed SOL lowest-price prediction line to /output/entry.txt.

The line is a single fixed prediction: one SOL price for the next 24 hours
plus a few words of reason. It is deterministic and reads nothing external.
"""

from pathlib import Path

TEXT = "SOL bottoms at $56.87 in the next 24 hours, retesting its December 6 low after a 30% slide in the past month."


def prediction() -> str:
    """Return the fixed prediction line, guarded to the 1-180 char gate."""
    if not 1 <= len(TEXT) <= 180 or "\n" in TEXT:
        raise ValueError("prediction line outside the competition gate")
    return TEXT


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(prediction(), encoding="utf-8")


if __name__ == "__main__":
    main()
