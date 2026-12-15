"""下载 freebsd-doc 中 accessibility 一书的 AsciiDoc 源，归档到 en/。

只读远端，不执行源内容；下载完成后打印版本钉与文件清单，供源审计使用。
"""

import json
import pathlib
import sys
import urllib.request

API = "https://api.github.com/repos/freebsd/freebsd-doc"
RAW = "https://raw.githubusercontent.com/freebsd/freebsd-doc"
PATH = "documentation/content/en/books/accessibility"

FILES = [
    "_index.adoc",
    "book.adoc",
    "parti.adoc",
    "partii.adoc",
    "preface/_index.adoc",
    "help/_index.adoc",
    "virtual-terminal/_index.adoc",
    "colors/_index.adoc",
    "lowvision/_index.adoc",
    "blindness/_index.adoc",
    "development/_index.adoc",
]


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "FreeBSD-Ask-accessibility"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def main() -> None:
    out = pathlib.Path("en")
    if len(sys.argv) > 1:
        sha = sys.argv[1]
        date = "（由参数指定）"
    else:
        meta = json.loads(get(f"{API}/commits?path={PATH}&per_page=1"))
        sha = meta[0]["sha"]
        date = meta[0]["commit"]["committer"]["date"]
    print(f"pin_commit={sha}")
    print(f"pin_date={date}")

    for name in FILES:
        url = f"{RAW}/{sha}/{PATH}/{name}"
        dest = out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = get(url)
        dest.write_bytes(data)
        print(f"{name}\t{len(data)}")


if __name__ == "__main__":
    main()
