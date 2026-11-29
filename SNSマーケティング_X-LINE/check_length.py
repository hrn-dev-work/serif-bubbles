# -*- coding: utf-8 -*-
"""Count characters in the post files and the LINE steps."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def posts(path, limit=140):
    text = path.read_text(encoding="utf-8")
    bad = []
    for match in re.finditer(r"### (\d+)\n\n(.*?)\n\n文字数: (\d+)", text, re.S):
        no, body, recorded = match.group(1), match.group(2), int(match.group(3))
        n = len(body)
        if n != recorded or n > limit:
            bad.append(f"{path.name} #{no}: actual {n}, recorded {recorded}")
    return bad


def line_steps(path):
    text = path.read_text(encoding="utf-8")
    bad = []
    parts = re.split(r"\n## ", text)[1:]
    for part in parts:
        title, _, rest = part.partition("\n")
        m = re.search(r"文字数: (\d+)\n\n(.*)\Z", rest, re.S)
        if not m:
            bad.append(f"missing body: {title}")
            continue
        recorded, body = int(m.group(1)), m.group(2).strip("\n")
        n = len(body)
        if n != recorded or not (400 <= n <= 600):
            bad.append(f"{title}: actual {n}, recorded {recorded}")
    return bad


def main():
    bad = []
    bad += posts(ROOT / "02_集客投稿30.md")
    bad += posts(ROOT / "06_販売投稿30.md")
    bad += line_steps(ROOT / "05_LINEステップ7通.md")
    if bad:
        print("\n".join(bad))
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
