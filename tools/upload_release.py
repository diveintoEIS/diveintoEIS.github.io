# -*- coding: utf-8 -*-
"""把大于 3MB 的资料并发上传到 GitHub Release。

用法：python tools/upload_release.py
网络慢时可调小 WORKERS。
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_site as b

REPO = "diveintoEIS/diveintoEIS.github.io"
TAG = "textbooks"
WORKERS = 4


def collect():
    rows = []
    for root, dirs, files in os.walk(b.SRC):
        dirs[:] = [d for d in dirs if d.lower() not in b.SKIP_DIRS and "安装包" not in d]
        for f in files:
            p = os.path.join(root, f)
            try:
                sz = os.path.getsize(p)
            except OSError:
                continue
            rel = os.path.relpath(p, b.SRC)
            ext = os.path.splitext(f)[1].lower()
            if ext == ".mp4" or b.is_intermediate(f):
                continue
            course, _ = b.course_of(rel)
            if course in (b.MISC, b.COMPILED):
                continue
            if course in b.RESTRICTED and not b.restricted_keep(rel):
                continue
            if b.excluded(rel, sz, ext) == "Releases":
                rows.append((sz, p))
    rows.sort(reverse=True)
    return rows


def upload(item):
    sz, p = item
    r = subprocess.run(["gh", "release", "upload", TAG, p, "--clobber", "--repo", REPO],
                       capture_output=True, text=True)
    ok = r.returncode == 0
    print(("OK   " if ok else "FAIL ") + f"{sz/1024/1024:6.1f}MB {os.path.basename(p)[:60]}",
          flush=True)
    return ok


def main():
    subprocess.run(["gh", "release", "view", TAG, "--repo", REPO],
                   capture_output=True)
    rows = collect()
    print(f"待上传 {len(rows)} 个文件，共 {sum(r[0] for r in rows)/1024/1024:.1f} MB", flush=True)
    ok = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        for f in as_completed([ex.submit(upload, r) for r in rows]):
            ok += 1 if f.result() else 0
    print(f"完成 {ok}/{len(rows)}")


if __name__ == "__main__":
    main()
