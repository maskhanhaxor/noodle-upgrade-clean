"""Write the instant noodle upgrade to the competition output file."""

from pathlib import Path

ENTRY = (
    "Bloom the spice oil with garlic and chili crisp, then crown the "
    "noodles with a jammy egg, scallions, and a squeeze of lime."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
