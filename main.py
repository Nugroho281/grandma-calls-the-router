"""The Funniest 2030 Prediction in One Line (pure stdlib)."""
import os

LINE = (
    "In 2030, Grandma will video-call the router first, "
    "just to check it is feeling well enough for Sunday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
