import os

TEXT = (
    "So sorry — my alarm went off, I negotiated with it, "
    "and apparently I lost. On my way now, coffee's on me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
