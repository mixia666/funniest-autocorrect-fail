import os

LINE = (
    "As principal, I emailed all 400 parents: 'Please applaud Emma for winning "
    "the pubic speaking contest!' I meant PUBLIC speaking - and I'd attached "
    "a photo of her holding the trophy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
