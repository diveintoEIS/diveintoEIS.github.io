# -*- coding: utf-8 -*-
"""从 D:\\Desktop\\Desktop\\课内课程 生成课程资料库静态站点（CS106L 版式）。"""
import os
import json
import shutil
import urllib.parse
from collections import defaultdict

SRC = r"D:\Desktop\Desktop\课内课程"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.join(ROOT, "courses")
PAGES = os.path.join(ROOT, "c")

DOC_EXT = {".pdf", ".ppt", ".pptx", ".doc", ".docx", ".md", ".py",
           ".txt", ".c", ".h", ".cpp", ".ino", ".sh", ".m", ".java", ".js", ".csv"}

# 这两门课只保留：PPT 的 PDF、两个英文标题 PDF、习题集、往年题
RESTRICTED = {"通信原理", "数字信号处理"}
RESTRICT_HINTS = ("往年", "试卷", "真题", "题汇编", "复盘", "答疑", "第12题", "习题")
RESTRICT_FILES = {"digital-signal-processing.pdf", "principle-of-communication.pdf"}
ARC_EXT = {".zip", ".rar", ".7z"}
ARC_MAX = 3 * 1024 * 1024
DOC_MAX = 3 * 1024 * 1024
FILE_MAX = 100 * 1024 * 1024
RELEASE_URL = "https://github.com/diveintoEIS/diveintoEIS.github.io/releases/tag/textbooks"
SKIP_DIRS = {".screenshots", ".git", ".tmp", "tmp", ".vscode", "__pycache__"}
SKIP_PARTS = ("安装包", "_tmp")
ALIAS = {
    "c++PPT": "数据结构与程序设计（C++）",
    "大数据分析与处理_桂志鹏": "大数据分析与处理",
    "模式识别_王玲玲": "模式识别",
}
MISC = "其他"
COMPILED = "综合整理资料"
TERM_ORDER = ["大一上", "大一下", "大二上", "大二下", "大三上", "跨专业选修"]
TERM_MAP = {"大一上学期": "大一上", "大一下学期": "大一下",
            "大二上学期": "大二上", "大二下学期": "大二下",
            "大三上学期": "大三上", "数理基础课": "跨专业选修",
            "跨专业选修参考": "跨专业选修", "其他": "其他"}
FIXED_TERM = {"工程随机数学": "大二上", "数学物理方法": "大二上",
              "线性代数": "大一上", "电磁场理论": "大二下"}


def term_key(t):
    return (TERM_ORDER.index(t) if t in TERM_ORDER else len(TERM_ORDER), t)


def term_of(course, name, default):
    if course in FIXED_TERM:
        return FIXED_TERM[course]
    if course == "高等数学":
        return "大一上" if "上" in name else "大一下"
    if course == "大学物理":
        return "大一下" if "上" in name else "大二上"
    return TERM_MAP.get(default, default)


def longpath(p):
    return "\\\\?\\" + os.path.abspath(p)


def excluded(rel, size, ext):
    if any(p.lower() in SKIP_DIRS for p in rel.split(os.sep)):
        return "临时目录"
    if any(s in rel for s in SKIP_PARTS):
        return "安装包 / 临时文件"
    base = os.path.basename(rel)
    if base.startswith("~$") or base.startswith(".") or base.lower() == "desktop.ini":
        return "系统 / 临时文件"
    if size >= FILE_MAX:
        return "Releases"
    if ext in ARC_EXT:
        return None if size < ARC_MAX else "Releases"
    if ext not in DOC_EXT:
        return "非文档 / 源码"
    if size >= DOC_MAX:
        return "Releases"
    return None


def is_intermediate(f):
    low = f.lower()
    ext = os.path.splitext(low)[1]
    if ext in {".content", ".json", ".csv"}:
        return True
    if low.startswith(("extract_", "build_", "compile_", "check_", "refine_",
                       "inspect_", "finalize_", "fix_", "restore_", "make_",
                       "extra_", "zh_try", "zhihu_", "figures.")):
        return True
    return False


def course_of(rel):
    parts = rel.split(os.sep)
    if len(parts) == 1:
        return MISC, "其他"
    if len(parts) == 2:
        return MISC, parts[0]
    name = ALIAS.get(parts[1], parts[1])
    if parts[1] == "output":
        name = COMPILED
    return name, parts[0]


def restricted_keep(rel):
    base = os.path.basename(rel)
    if base.lower().endswith("_tmp版.pdf"):
        return False
    if not base.lower().endswith(".pdf"):
        return False
    if base in RESTRICT_FILES:
        return True
    if any(h in base for h in RESTRICT_HINTS):
        return True
    if "PPT" in rel or "课件" in rel:
        return True
    return False


def group_of(rel):
    parts = rel.split(os.sep)
    return os.sep.join(parts[2:-1]) if len(parts) > 2 else ""


def kind_of(rel, ext):
    name = os.path.basename(rel)
    if ext in ARC_EXT:
        return "往年题"
    if ext in {".py", ".tex", ".c", ".h", ".cpp", ".ino", ".sh", ".m", ".java", ".js"}:
        return "源码"
    if ext in {".ppt", ".pptx"}:
        return "PPT"
    if any(k in name for k in ("教材", "基础", "第6版", "第五版", "第二版", "引论", "导论", "Z-Library", "z-lib")):
        return "教材"
    if any(k in rel for k in ("往年", "试卷", "期末", "真题", "题汇编")):
        return "往年题"
    return "笔记"


def url_of(rel):
    return "courses/" + "/".join(urllib.parse.quote(p, safe="") for p in rel.split(os.sep))


def fmt_size(n):
    return f"{n/1024/1024:.1f} MB" if n >= 1024 * 1024 else f"{max(1, n//1024)} KB"


STYLE = r'''
@font-face{font-family:'PT Sans';font-style:normal;font-weight:400;font-display:swap;src:url(__ROOT__assets/fonts/ptsans-400.woff2) format('woff2')}
@font-face{font-family:'PT Sans';font-style:normal;font-weight:700;font-display:swap;src:url(__ROOT__assets/fonts/ptsans-700.woff2) format('woff2')}
@font-face{font-family:'Heldane';font-style:normal;font-weight:300 400;font-display:swap;src:url(__ROOT__assets/fonts/HeldaneTextRegular.otf) format('opentype')}
:root{--cardinal:#8c1515;--cardinal-dark:#6f1010;--ink:#2e2d29;--muted:#646464;--line:#d9d9d9;--wash:#f4f4f4;--link:#1750a0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:var(--ink);font-family:"PT Sans","Source Han Sans SC","PingFang SC","Microsoft YaHei",sans-serif;font-size:16px;line-height:1.6}
a{color:var(--link);text-decoration:none}
a:hover{text-decoration:underline}
.sidebar{position:fixed;top:0;left:0;bottom:0;width:20%;background:var(--cardinal);color:#fff;padding:24px 30px;overflow-y:auto}
.sidebar .brand{display:block;font-family:'Heldane',Georgia,serif;font-weight:400;font-size:34px;letter-spacing:.01em;word-spacing:.14em;line-height:1.15;color:#fff;text-decoration:none;white-space:nowrap}
.sidebar .brand:hover{text-decoration:none;color:#fff}
.sidebar .tagline{font-size:13px;color:#fff;margin-top:6px;line-height:1.4}
.sidebar .meta{font-size:13px;color:#f3d9d9;margin-top:16px}
.sidebar nav{margin-top:26px}
.sidebar .grp{font-size:12px;color:#f0c9c9;margin:18px 0 4px}
.sidebar a{display:block;color:#fff;font-size:15px;padding:3px 0 3px 2px;line-height:1.35}
.sidebar a:hover{text-decoration:underline}
.sidebar a.on{font-weight:700}
.main{margin-left:20%;padding:26px 40px 70px}
h1{font-family:"FangSong","仿宋",STFangsong,"Heldane",serif;font-size:31px;font-weight:700;text-align:right;margin:0 0 18px}
h2{font-size:18px;font-weight:700;margin:30px 0 12px}
p{margin:0 0 12px}
table{width:100%;border-collapse:collapse;font-size:15px}
th{text-align:left;font-weight:700;background:var(--wash);border:1px solid var(--line);padding:8px 10px}
td{border:1px solid var(--line);padding:8px 10px;vertical-align:top}
.num{text-align:right;white-space:nowrap;color:var(--muted)}
.t2{white-space:nowrap;color:var(--muted)}
.tree{font-size:15px}
.tree details{margin:1px 0}
.tree summary{cursor:pointer;padding:5px 0;list-style:none}
.tree summary::-webkit-details-marker{display:none}
.tree summary .fn{font-weight:700}
.tree summary .fn::before{content:"▸";display:inline-block;width:16px;color:var(--muted);font-weight:400}
.tree details[open]>summary .fn::before{content:"▾"}
.tree .cnt{color:var(--muted);font-size:12px;margin-left:8px;font-weight:400}
.tree .kids{padding-left:16px;border-left:1px solid #eee;margin-left:6px}
.tree a.file{display:flex;justify-content:space-between;gap:16px;padding:5px 0;border-bottom:1px solid #f5f5f5}
.tree a.file:hover{background:var(--wash)}
.tree a.file .fn{font-weight:400;color:var(--link)}
.tree a.file .sz{color:var(--muted);font-size:13px;white-space:nowrap}
.tree .file.off .fn{color:#9aa0a6}
.tree .file.off .sz{color:#9aa0a6;font-size:13px;white-space:nowrap}
@media(max-width:760px){.sidebar{position:static;width:auto;bottom:auto}.main{margin-left:0;padding:20px 16px 50px}}
'''

SIDEBAR = r'''<aside class="sidebar">
<a class="brand" href="__HOME__">Dive Into EIS</a>
</aside>'''

HOME = r'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DiveIntoEIS</title><style>__STYLE__</style></head><body>
__SIDEBAR__
<main class="main">
<h1>课程</h1>
<table><thead><tr><th style="width:52%">课程</th><th>学期</th><th class="num">文件</th><th class="num">大小</th></tr></thead>
<tbody>__ROWS__</tbody></table>
</main></body></html>'''

COURSE = r'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__CNAME__</title><style>__STYLE__</style></head><body>
__SIDEBAR__
<main class="main">
<h1>__CNAME__</h1>
<div class="tree">__TREE__</div>
</main></body></html>'''


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def count_files(node):
    return len(node.get("__files__", [])) + sum(count_files(v) for k, v in node.items() if k != "__files__")


def render_tree(node):
    out = []
    for name in sorted(k for k in node if k != "__files__"):
        child = node[name]
        out.append('<details><summary><span class="fn">%s</span><span class="cnt">%d</span></summary>'
                   '<div class="kids">%s</div></details>' % (esc(name), count_files(child), render_tree(child)))
    for f in sorted(node.get("__files__", []), key=lambda x: x["name"]):
        if f.get("url"):
            out.append('<a class="file" href="%s" target="_blank" rel="noopener">'
                       '<span class="fn">%s</span><span class="sz">%s</span></a>'
                       % (f["url"], esc(f["name"]), f["sizeText"]))
        else:
            out.append('<span class="file off"><span class="fn">%s</span>'
                       '<span class="sz">%s</span></span>'
                       % (esc(f["name"]), f["sizeText"]))
    return "".join(out)


def main():
    for d in (DST, PAGES):
        if os.path.isdir(longpath(d)):
            shutil.rmtree(longpath(d))
        os.makedirs(d, exist_ok=True)

    items, big = [], []
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS and "安装包" not in d]
        for f in files:
            src = os.path.join(root, f)
            try:
                size = os.path.getsize(src)
            except OSError:
                continue
            rel = os.path.relpath(src, SRC)
            ext = os.path.splitext(f)[1].lower()
            if is_intermediate(f):
                continue
            course, term = course_of(rel)
            if course in (MISC, COMPILED):
                continue
            if course in RESTRICTED and not restricted_keep(rel):
                continue
            term = term_of(course, f, term)
            why = excluded(rel, size, ext)
            if why:
                if why == "Releases":
                    big.append({"name": f, "course": course, "term": term, "size": size,
                                "sizeText": fmt_size(size), "url": None,
                                "path": rel.split(os.sep)[2:]})
                continue
            dst = os.path.join(DST, rel)
            os.makedirs(os.path.dirname(longpath(dst)), exist_ok=True)
            shutil.copy2(longpath(src), longpath(dst))
            items.append({"name": f, "path": rel, "url": url_of(rel), "size": size,
                          "sizeText": fmt_size(size), "ext": ext.lstrip(".").upper() or "FILE",
                          "kind": kind_of(rel, ext), "course": course, "term": term,
                          "group": group_of(rel)})

    by_course = defaultdict(list)
    for i in items:
        by_course[i["course"]].append(i)
    big_by_course = defaultdict(list)
    for b in big:
        big_by_course[b["course"]].append(b)

    def course_term(name):
        vals = [i["term"] for i in by_course[name]] + [b["term"] for b in big_by_course[name]]
        return " / ".join(sorted(set(vals), key=term_key))

    courses = []
    for name in sorted(set(by_course) | set(big_by_course),
                       key=lambda n: (term_key(course_term(n).split(" / ")[0]), n)):
        arr, bb = by_course[name], big_by_course[name]
        tot = sum(i["size"] for i in arr) + sum(b["size"] for b in bb)
        courses.append({"name": name, "term": course_term(name),
                        "count": len(arr) + len(bb), "size": fmt_size(tot),
                        "id": f"{len(courses)+1:02d}"})
        for i in arr:
            i["url"] = "../../" + i["url"]

    def sidebar_html(prefix):
        return SIDEBAR.replace("__HOME__", f"{prefix}index.html")

    # 首页
    rows = []
    for c in courses:
        rows.append(f'<tr><td><a href="c/{c["id"]}/index.html">{esc(c["name"])}</a></td>'
                    f'<td class="t2">{esc(c["term"])}</td>'
                    f'<td class="num">{c["count"]}</td><td class="num">{c["size"]}</td></tr>')
    home = (HOME.replace("__STYLE__", STYLE.replace("__ROOT__", ""))
            .replace("__SIDEBAR__", sidebar_html(""))
            .replace("__ROWS__", "".join(rows)))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(home)

    # 课程页
    for c in courses:
        tree = {}
        for i in by_course[c["name"]]:
            node = tree
            for part in i["path"].split(os.sep)[2:-1]:
                node = node.setdefault(part, {})
            node.setdefault("__files__", []).append(i)
        for b in big_by_course[c["name"]]:
            node = tree
            for part in b["path"][:-1]:
                node = node.setdefault(part, {})
            node.setdefault("__files__", []).append(b)
        page = (COURSE.replace("__STYLE__", STYLE.replace("__ROOT__", "../../"))
                .replace("__SIDEBAR__", sidebar_html("../../"))
                .replace("__CNAME__", esc(c["name"]))
                .replace("__HOME__", "../../index.html")
                .replace("__TREE__", render_tree(tree)))
        pdir = os.path.join(PAGES, c["id"])
        os.makedirs(pdir, exist_ok=True)
        with open(os.path.join(pdir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("# DiveIntoEIS\n\n课程资料库静态站点。\n\n"
                 "更新资料后运行 `python tools/build_site.py` 再提交。\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"生成完成：{len(courses)} 门课程，{len(items)} 个文件")
    for c in courses:
        print(f"  c/{c['id']}/  {c['name']}  {c['count']}")


if __name__ == "__main__":
    main()
