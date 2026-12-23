import os

TEXT = (
    "3pm. i'm empty, you're rereading the same email, and we're both "
    "calling it productivity. refill me: one of us should work."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
