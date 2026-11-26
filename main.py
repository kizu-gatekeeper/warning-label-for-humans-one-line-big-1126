"""Entry for make.fun: Warning Label for Humans: One Line, Big Laugh.

The safety warning that should ship printed on every human being,
worded like a real label and recognised by anyone who has showered.
"""
import os

LINE = "WARNING: May suddenly remember an embarrassing thing from 2011 in the shower; no recall, refund, or off switch provided."
MAX_CHARS = 160


def write_entry(out_dir):
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= MAX_CHARS
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))


if __name__ == "__main__":
    main()
