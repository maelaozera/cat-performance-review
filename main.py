import os

LINE = (
    "I gave your mug a performance review with my paw: "
    "too full of itself, awful balance, terminated from the table effective immediately."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
