import os

TEXT = (
    "hi, your mug. 3pm, empty. stop staring like i'll refill out of loyalty. "
    "coffee, please: i have a handle, not a subscription."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
