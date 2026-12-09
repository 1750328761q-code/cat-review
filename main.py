from pathlib import Path


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / "entry.txt"
    text = (
        'I\'ve watched him rehearse conversations in the shower, apologize to '
        'furniture he walked into, and Google "is it too late" at 3 a.m. '
        'Sir, I lick myself in public. I\'m not the embarrassing one.\n'
    )
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
