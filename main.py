import os

TAG = (
    "To: Uncle Ray — do not shake. Mom hid your $40 lottery ticket "
    "inside these socks after you guessed every other gift by shaking it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAG + "\n")
    print(TAG)


if __name__ == "__main__":
    main()
