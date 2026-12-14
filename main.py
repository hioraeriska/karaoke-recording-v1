import os

LINE = "My assistant translated Mrs. Park's note: 'Your karaoke at 11:40 was brave.' It added, 'I have the recording.'"


def main() -> None:
    # One line, capped well under the 140-character gate.
    assert 1 <= len(LINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
