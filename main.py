import os

# The tag speaks for the one present Uncle Rob has not shaken yet.
TAG = (
    "To: Uncle Rob, who shook every box since 2019. "
    "From: This one. I am socks, and I have told the others."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TAG + "\n")
    print(TAG)


if __name__ == "__main__":
    main()
