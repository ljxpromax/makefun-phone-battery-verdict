import os

ENTRY = (
    "At 3% and still not charging: you treat me like your sleep schedule "
    "\u2014 ignored until it's an emergency."
)


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if len(ENTRY.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
