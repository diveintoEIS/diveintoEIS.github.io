# -*- coding: utf-8 -*-
"""把大文件上传到 GitHub Release，asset 名与 build_site.asset_name() 一致。

读 tools/big_files.json；已存在的 asset 跳过，失败自动重试，可反复运行（断点续传）。
"""
import os
import json
import time
import ssl
import mimetypes
import http.client
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "diveintoEIS/diveintoEIS.github.io"
TAG = "textbooks"
WORKERS = 2
TIMEOUT = 1800
TRIES = 4
STATE = os.path.join(HERE, "upload_state.json")
MANIFEST = os.path.join(HERE, "big_files.json")


def token():
    return subprocess.run(["gh", "auth", "token"], capture_output=True,
                          text=True, check=True).stdout.strip()


def api_get(tok, path):
    conn = http.client.HTTPSConnection("api.github.com", timeout=60,
                                       context=ssl.create_default_context())
    conn.request("GET", path, headers={
        "Authorization": "Bearer " + tok,
        "Accept": "application/vnd.github+json",
        "User-Agent": "eis-uploader",
    })
    resp = conn.getresponse()
    data = json.loads(resp.read().decode("utf-8"))
    conn.close()
    return resp.status, data


def once(tok, release_id, item):
    ctype = mimetypes.guess_type(item["asset"])[0] or "application/octet-stream"
    path = "/repos/%s/releases/%s/assets?name=%s" % (REPO, release_id, item["asset"])
    conn = http.client.HTTPSConnection("uploads.github.com", timeout=TIMEOUT,
                                       context=ssl.create_default_context())
    try:
        with open(item["src"], "rb") as fh:
            conn.request("POST", path, body=fh, headers={
                "Authorization": "Bearer " + tok,
                "Content-Type": ctype,
                "Content-Length": str(item["size"]),
                "Accept": "application/vnd.github+json",
                "User-Agent": "eis-uploader",
            })
        resp = conn.getresponse()
        body = resp.read().decode("utf-8", "replace")
        if resp.status in (200, 201):
            return True, ""
        if resp.status == 422 and "already_exists" in body:
            return True, ""
        return False, "HTTP %d %s" % (resp.status, body[:160])
    except Exception as e:
        return False, str(e)[:160]
    finally:
        conn.close()


def upload(tok, release_id, item):
    t = time.time()
    msg = ""
    for i in range(TRIES):
        ok, msg = once(tok, release_id, item)
        if ok:
            print("OK   %7.1f MB %5.0fs %s" % (item["size"] / 1048576,
                                               time.time() - t, item["asset"]), flush=True)
            return True, item["asset"]
        print("  retry %d %s %s" % (i + 1, item["asset"], msg), flush=True)
        time.sleep(5 * (i + 1))
    print("FAIL %7.1f MB %5.0fs %s %s" % (item["size"] / 1048576,
                                          time.time() - t, item["asset"], msg), flush=True)
    return False, item["asset"]


def main():
    rows = json.load(open(MANIFEST, encoding="utf-8"))
    tok = token()
    status, rel = api_get(tok, "/repos/%s/releases/tags/%s" % (REPO, TAG))
    if status != 200:
        print("Release 不存在:", status)
        return
    release_id = rel["id"]
    done = set()
    page = 1
    while True:
        status, assets = api_get(tok, "/repos/%s/releases/%s/assets?per_page=100&page=%d"
                                 % (REPO, release_id, page))
        if status != 200 or not assets:
            break
        # 只把真正上传完成的 asset 视为已完成；state=starter 的占位仍会 404，需重传
        done |= {a["name"] for a in assets if a.get("state") == "uploaded"}
        page += 1
    todo = [r for r in rows if r["asset"] not in done]
    todo.sort(key=lambda x: x["size"])
    print("共 %d / %.1f MB，已有 %d，待传 %d / %.1f MB" %
          (len(rows), sum(r["size"] for r in rows) / 1048576,
           len(rows) - len(todo), len(todo),
           sum(r["size"] for r in todo) / 1048576), flush=True)
    ok = failed = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = [ex.submit(upload, tok, release_id, r) for r in todo]
        for f in as_completed(futs):
            success, asset = f.result()
            if success:
                ok += 1
                done.add(asset)
                json.dump(sorted(done), open(STATE, "w", encoding="utf-8"))
            else:
                failed += 1
    print("本轮完成 %d，失败 %d，累计 asset %d / %d" %
          (ok, failed, len(done), len(rows)), flush=True)


if __name__ == "__main__":
    main()
