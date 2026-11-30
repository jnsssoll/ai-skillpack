#!/usr/bin/env python3
"""설치 주소와 저장소 이름 바꾸기.  사용: python tools/rename_site.py my-name.vercel.app 계정/저장소"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ("src", "site", "tools", "tests", "catalog", "docs", "README.md", "install.sh", "install.ps1")


def current():
    text = (ROOT / "tools" / "make_site.py").read_text(encoding="utf-8")
    site = re.search(r'^SITE = "https://([^"]+)"', text, re.M).group(1)
    repo = re.search(r'^REPO = "([^"]+)"', text, re.M).group(1)
    return site, repo


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"[a-z0-9.-]+\.[a-z]+", sys.argv[1]) or not re.fullmatch(r"[\w.-]+/[\w.-]+", sys.argv[2]):
        sys.exit(__doc__)
    (old_host, old_repo), new_host, new_repo = current(), sys.argv[1], sys.argv[2]
    changed = 0
    for src in SOURCES:
        p = ROOT / src
        for f in [p] if p.is_file() else p.rglob("*"):
            if not f.is_file() or f.suffix in (".png", ".pyc"):
                continue
            data = f.read_bytes()
            new = data.replace(old_host.encode(), new_host.encode()).replace(old_repo.encode(), new_repo.encode())
            if new != data:
                f.write_bytes(new)
                changed += 1
    print(f"{old_host} -> {new_host}, {old_repo} -> {new_repo} : {changed}개 파일")
    print("이어서 실행: python tools/make_site.py  그리고  python tools/check.py")


if __name__ == "__main__":
    main()
