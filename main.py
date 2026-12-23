import os

LINE = (
    "I stopped between 6 and 7 because the man in squeaking shoes pressed 9 "
    "with a chicken wing, and I refuse to deliver grease to the penthouse again."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
