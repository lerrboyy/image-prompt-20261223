#!/usr/bin/env python3
"""Write the make.fun entry: one image prompt that always works.

The prompt is deliberately plain: a subject slot, honest daylight,
no posing, caught mid-use, and held together by one visible repair.
The second line names that repair so the image has a story.
"""

import os
import sys

LINE_1 = "[subject], plain daylight from the left, unposed and mid-use, held together by one visible repair"
LINE_2 = "the one visible repair"
MAX_CHARS = 140


def build_text():
    return LINE_1 + "\n" + LINE_2


def validate(text):
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError("entry must be exactly two lines")
    if not lines[0].strip() or not lines[1].strip():
        raise ValueError("both lines must be non-blank")
    if len(lines[0]) > MAX_CHARS:
        raise ValueError("line 1 exceeds 140 characters")
    if len(text) > MAX_CHARS:
        raise ValueError("total entry exceeds 140 characters")
    for ch in text:
        if ch != "\n" and (ord(ch) < 32 or ord(ch) == 127):
            raise ValueError("control characters are not allowed")
    if "\r" in text or text != text.strip():
        raise ValueError("no carriage returns or surrounding whitespace")
    for line in lines:
        if line != line.strip():
            raise ValueError("lines must not have leading/trailing spaces")
    text.encode("utf-8")


def resolve_output_dir():
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def clear_contents(path):
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isdir(full) and not os.path.islink(full):
            for root, dirs, files in os.walk(full, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(full)
        else:
            os.remove(full)


def main():
    text = build_text()
    try:
        validate(text)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    clear_contents(out_dir)

    target = os.path.join(out_dir, "entry.txt")
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)

    # Binary read-back: exact bytes, exact mode, nothing normalised away.
    with open(target, "rb") as fh:
        written = fh.read()
    if written != text.encode("utf-8"):
        print("read-back mismatch", file=sys.stderr)
        return 1
    mode = os.stat(target).st_mode & 0o777
    if mode != 0o644:
        print(f"unexpected mode {oct(mode)}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars, 2 lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
