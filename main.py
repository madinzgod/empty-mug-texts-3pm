import os

TEXT = (
    "3pm. i'm your mug, empty since standup, and i've heard every meeting "
    "since. refill me, or i repeat what you said about your manager."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
