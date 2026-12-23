import os

TEXT = (
    "3pm. saw you with the water bottle. i'm not jealous, i'm just empty. "
    "refill me and we'll call it hydration, not betrayal."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
