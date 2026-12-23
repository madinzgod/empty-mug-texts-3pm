import os

TEXT = (
    "3pm. invite: you, me, coffee. agenda: refill. "
    "you've declined since 11, so i'm escalating this to your 4pm self."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
