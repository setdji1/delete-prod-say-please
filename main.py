import os

ENTRY = (
    "Please forgive me: I deleted production, entirely my fault, and I'm so "
    "sorry — I've put the kettle on, found the backup, and I'll stay until "
    "every last row is home."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
