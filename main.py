"""make.fun entry: a Wi-Fi router's one-line excuse for dropping your call."""

import os

LINE = ("Per my Terms of Service, section 3.2, I may drop your call "
        "at any time, for any reason, or for no reason at all.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="ascii") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
