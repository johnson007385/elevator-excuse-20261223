import os

ENTRY = (
    "I stopped between 7 and 8 because the man in 8B jabs my CLOSE DOOR "
    "button forty times every morning like it owes him money, and today "
    "I am collecting."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
