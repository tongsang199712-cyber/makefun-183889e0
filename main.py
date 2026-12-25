"""Write the one-line 2030 prediction to /output/entry.txt."""

import os

ENTRY = (
    "In 2030, you'll ask your AI to apologize to your mom, her AI will accept, "
    "and you'll both find out at Sunday dinner what you did."
)


def main() -> None:
    # The apology lands by proxy; the discovery waits for Sunday dinner.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
