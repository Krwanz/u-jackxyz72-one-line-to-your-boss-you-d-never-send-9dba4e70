import os

LINE = (
    "Your 2:13am 'quick q?' isn't urgent, it's a hostage note from "
    "your insomnia \u2014 yes, I read it, and no, I'm not negotiating."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
