# Entry program for a make.fun one-line contest.
import os

LINE = "My password manager forgot my password, so now we both stand outside my own account, pretending we live here."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("entry did not round-trip")


if __name__ == "__main__":
    main()
