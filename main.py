import os

SENTENCE = (
    "When the Wi-Fi dies completely, I cradle the router like a newborn, "
    "whisper its own password as a lullaby, and rock it gently until "
    "one of us falls asleep and reboots."
)


def _write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        _write_entry(output_dir)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        _write_entry(fallback)


if __name__ == "__main__":
    main()
