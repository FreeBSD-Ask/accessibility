"""对比英文 AsciiDoc 源与中文译文的标题层级结构。

中文版每个 H2 节对应一个独立 .md 文件，层级比英文浅一级：
  AsciiDoc  ==   ->  Markdown 文件（H1，由 SUMMARY.md 同步）
  AsciiDoc  ===  ->  Markdown  ##
  AsciiDoc  ==== ->  Markdown  ###

用法：python script/compare_structure.py
差异数不为 0 时以退出码 1 结束。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "en"

# (英文源相对路径, 中文目录或文件列表)
PAIRS: list[tuple[str, str]] = [
    ("preface/_index.adoc", "qian-yan"),
    ("help/_index.adoc", "di-1-zhang-qiu-zhu"),
    ("virtual-terminal/_index.adoc", "di-2-zhang-xu-ni-zhong-duan"),
    ("colors/_index.adoc", "di-3-zhang-gao-dui-bi-du"),
    ("lowvision/_index.adoc", "di-4-zhang-di-shi-li"),
    ("blindness/_index.adoc", "di-5-zhang-shi-ming"),
    ("development/_index.adoc", "di-6-zhang-kai-fa"),
]

ADOC = re.compile(r"^(={2,4})\s+(\S.*)$")
MD = re.compile(r"^(#{2,3})\s+(\S.*)$")


def count_adoc(path: Path) -> tuple[int, int, int]:
    h2 = h3 = h4 = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ADOC.match(line)
        if not match:
            continue
        level = len(match.group(1))
        if level == 2:
            h2 += 1
        elif level == 3:
            h3 += 1
        elif level == 4:
            h4 += 1
    return h2, h3, h4


def count_md(folder: Path) -> tuple[int, int, int]:
    files = sorted(p for p in folder.glob("*.md"))
    h2 = h3 = 0
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            match = MD.match(line)
            if not match:
                continue
            if len(match.group(1)) == 2:
                h2 += 1
            else:
                h3 += 1
    return len(files), h2, h3


def main() -> int:
    print(f"{'章节':<34}{'英文 H2/H3/H4':<18}{'中文 文件/H2/H3':<18}结论")
    diffs = 0
    for en_rel, zh_dir in PAIRS:
        en_path = EN / en_rel
        zh_path = ROOT / zh_dir
        if not en_path.exists() or not zh_path.exists():
            print(f"{en_rel:<34}源或译文缺失")
            diffs += 1
            continue
        en_counts = count_adoc(en_path)
        zh_counts = count_md(zh_path)
        status = "一致" if en_counts == zh_counts else "不一致"
        if en_counts != zh_counts:
            diffs += 1
        print(f"{zh_dir:<34}{str(en_counts):<18}{str(zh_counts):<18}{status}")
    print(f"总差异数：{diffs}")
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
