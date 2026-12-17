import os

LINE = (
    "I just need one more: a package that deletes unused "
    "dependencies, once its 212 helper packages finish installing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
