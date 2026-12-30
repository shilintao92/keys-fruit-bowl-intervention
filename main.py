"""Write the keys' one-sentence excuse."""

from pathlib import Path

SENTENCE = (
    "We didn't lock you out — from the fruit bowl we staged an "
    "intervention: you and the milk can wait with the spare under "
    "the mat until you stop carrying every key you own."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
