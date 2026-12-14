"""Print one alarm-clock excuse and save it as the competition entry."""

from pathlib import Path

LINE = (
    "I checked your 7 A.M. plans, saw “gym, then inbox zero,” "
    "and chose mercy over my buzzer."
)


def main() -> None:
    for output_path in (Path("/output/entry.txt"), Path("./entry.txt")):
        try:
            output_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
            break
        except OSError:
            if output_path.name == "entry.txt" and output_path.parent == Path("."):
                raise
    print(LINE)


if __name__ == "__main__":
    main()
