"""Write the 2 A.M. bank-text one-liner to /output/entry.txt."""

import os

LINE = (
    "2:07 AM: $249.99 haunted doll approved, arriving Thursday. "
    "Balance $6.47, rent due in six hours. "
    "I flagged it as fraud. It was you. "
    "I'm not mad, I'm itemized."
)


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
