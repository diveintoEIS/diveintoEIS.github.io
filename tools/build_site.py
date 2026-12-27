# -*- coding: utf-8 -*-
"""本地索引：课内课程 + new_learn 全部文件，本地 file:// 链接打开。"""
import os
import json
import hashlib
import shutil
import urllib.parse
from collections import defaultdict

SRC = r"D:\Desktop\Desktop\课内课程"
SRC2 = r"D:\Desktop\new_learn"
SOURCES = [(SRC, ""), (SRC2, "new_learn/")]
BIG = 1 * 1024 * 1024
RELEASE_BASE = "https://github.com/diveintoEIS/diveintoEIS.github.io/releases/download/textbooks/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "c")
DST = os.path.join(ROOT, "courses")
STAGE = os.path.join(ROOT, "courses_stage")
import time as _time
STAMP = _time.strftime("%Y%m%d_%H%M%S")

SKIP_DIRS = {".git", ".screenshots", ".tmp", "__pycache__", ".vscode"}
# LaTeX / 编译中间产物：只在站点前端过滤，不动源文件与仓库历史
SKIP_EXT = {".aux", ".out", ".log", ".toc", ".lof", ".lot", ".bbl", ".blg", ".fls",
            ".fdb_latexmk", ".synctex", ".synctex.gz", ".run.xml", ".bcf", ".nav",
            ".snm", ".vrb", ".xdv", ".dvi", ".idx", ".ind", ".ilg", ".glo", ".gls",
            ".glg", ".lol", ".mtc", ".maf", ".brf", ".spl", ".ent", ".upa", ".upb",
            ".xdy", ".bcf", ".gaux", ".synctex(busy)"}
SKIP_FILE = {"desktop.ini", "thumbs.db", ".ds_store"}


def is_junk_path(parts):
    """站点不收录：任何层级的 .workbuddy 工作目录、浏览器「网页另存为」的 _files 资源目录、
    以及知乎网页快照（xxx - 知乎.html）。"""
    for part in parts:
        low = part.lower()
        if low == ".workbuddy":
            return True
        if low.endswith("_files") and os.sep not in part:
            return True
    name = parts[-1]
    if name.lower().endswith((".html", ".htm")) and "知乎" in name:
        return True
    return False


def is_intermediate(name):
    low = name.lower()
    if low in SKIP_FILE:
        return True
    return any(low.endswith(e) for e in SKIP_EXT)

# 顶层「课程」排除项：散文件/临时/整理目录，不作为课程列出
SKIP_COURSE = {"lessons.md", "tmp", "output", "desktop.ini", "电信生存手册_再開.md",
               "计算机学院", "Projects"}

# 课程名规范化：去掉数字前缀、统一别名
import re


def norm_course(name):
    name = re.sub(r"^\d{2}[_\- ]", "", name)  # 去掉 "01_" / "02-" / "03 " 前缀
    name = re.sub(r"^\d[_\- ]", "", name)      # 去掉 "1 " / "9 " 单数字前缀
    if name == "c++PPT":
        name = "C++"
    return name


def longpath(p):
    return "\\\\?\\" + os.path.abspath(p)


def asset_name(key):
    h = hashlib.md5(key.replace("\\", "/").encode("utf-8")).hexdigest()[:12]
    return "f" + h + os.path.splitext(key)[1].lower()


def fmt_size(n):
    if n >= 1024 * 1024:
        return f"{n/1024/1024:.1f} MB"
    return f"{max(1, n//1024)} KB"


def file_url(abs_path):
    return "file:///" + urllib.parse.quote(abs_path.replace("\\", "/"), safe="/:")


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def rel_parts(p):
    return p.split(os.sep)


def scan(src, tag):
    """返回 {course: [ {name, abs, size, sizeText, tree} ]}，按目录结构归类。"""
    by_course = defaultdict(list)
    for root, dirs, files in os.walk(src):
        # 跳过隐藏/临时目录，以及任何「安装包」目录
        dirs[:] = [d for d in dirs
                   if d not in SKIP_DIRS and "安装包" not in d
                   and d.lower() != ".workbuddy"
                   and not d.lower().endswith("_files")]
        for f in files:
            if is_intermediate(f):
                continue
            if is_junk_path(rel_parts(os.path.relpath(os.path.join(root, f), src))):
                continue
            abs_p = os.path.join(root, f)
            try:
                size = os.path.getsize(abs_p)
            except OSError:
                continue
            rel = os.path.relpath(abs_p, src)
            parts = rel.split(os.sep)
            if len(parts) < 2:
                continue
            if parts[0] in SKIP_COURSE:  # 排除顶层散目录/文件
                continue
            course = parts[1]
            if course in SKIP_COURSE:
                continue
            course = norm_course(course)
            tree = parts[2:-1]  # 不含文件名，只保留父目录层级
            by_course[course].append({
                "name": f, "abs": abs_p, "size": size,
                "src_rel": rel, "asset": asset_name(tag + rel),
                "sizeText": fmt_size(size), "tree": tree,
            })
    return by_course


STYLE = r"""
@font-face{font-family:'PT Sans';font-style:normal;font-weight:400;font-display:swap;src:url(__ROOT__assets/fonts/ptsans-400.woff2) format('woff2')}
@font-face{font-family:'PT Sans';font-style:normal;font-weight:700;font-display:swap;src:url(__ROOT__assets/fonts/ptsans-700.woff2) format('woff2')}
@font-face{font-family:'Heldane';font-style:normal;font-weight:300 400;font-display:swap;src:url(__ROOT__assets/fonts/HeldaneTextRegular.otf) format('opentype')}
:root{--topbar:82px;--cardinal:#8c1515;--ink:#2e2d29;--muted:#646464;--line:#d9d9d9;--wash:#f4f4f4;--link:#1750a0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:var(--ink);font-family:"Heldane","PT Sans","Source Han Sans SC","PingFang SC","Microsoft YaHei",sans-serif;font-size:16px;line-height:1.6}
a{color:var(--link);text-decoration:none}
a:hover{text-decoration:underline}
.sidebar{position:fixed;top:0;left:0;bottom:0;width:20%;background:var(--cardinal);color:#fff;padding:24px 30px;overflow-y:auto;display:flex;flex-direction:column}
.topbar{position:fixed;top:0;left:20%;right:0;height:var(--topbar);background:var(--cardinal);z-index:6}
.divider{position:fixed;top:0;bottom:0;left:20%;width:1px;background:#fff;z-index:7;pointer-events:none}
.sidebar .brand{display:block;line-height:0;padding:0}
.sidebar .brand:hover{text-decoration:none;color:#fff}
.sidebar .brand img{display:block;height:36px;width:auto;margin-left:auto}
.search{margin:calc(var(--topbar) - 60px) -30px 0}
.search input{display:block;width:100%;border:0;border-radius:0;-webkit-appearance:none;appearance:none;background:#fff;color:var(--ink);font:inherit;font-size:15px;line-height:1.4;padding:9px 30px;outline:none;margin:0}
.search input::placeholder{color:#8a8a8a}
.search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none}
.sidebar nav{margin-top:22px;display:flex;flex-direction:column}
.sidebar a{display:block;color:#fff;font-size:15px;padding:3px 0 3px 2px;line-height:1.35}
.sidebar a:hover{text-decoration:underline}
.sidebar a.on{font-weight:700}
.sidebar details.grp{margin-top:8px}
.sidebar details.grp:first-child{margin-top:0}
.sidebar details.grp > summary{list-style:none;cursor:pointer;font-size:15px;padding:3px 0 3px 2px;line-height:1.35;display:flex;align-items:center;gap:6px;user-select:none}
.sidebar details.grp > summary::-webkit-details-marker{display:none}
.sidebar details.grp > summary .ar{display:inline-block;font-size:13px;line-height:1;transition:transform .18s ease}
.sidebar details.grp[open] > summary .ar{transform:rotate(90deg)}
.sidebar details.grp .grp-list{padding-left:14px;display:flex;flex-direction:column}
.side-foot{margin-top:auto;padding-top:32px;display:flex;align-items:center;justify-content:space-between}
.side-foot a{display:inline-flex;align-items:center;padding:0;font-size:14px}
.side-foot .gh{color:#fff;opacity:.85}
.side-foot .gh:hover{opacity:1;text-decoration:none}
.side-foot .gh svg{width:22px;height:22px;fill:currentColor;display:block}
.main{margin-left:20%;padding:calc(var(--topbar) + 26px) 40px 70px}
h1{font-family:"Heldane","FangSong","仿宋",STFangsong,serif;font-size:31px;font-weight:700;text-align:right;margin:0 0 18px}
.content{position:relative;margin-top:34px}
.content-body{transition:opacity .25s ease}
.content.searching .content-body{opacity:0;pointer-events:none}
.search-results{position:absolute;top:0;left:0;right:0;opacity:0;visibility:hidden;transition:opacity .28s ease,visibility 0s linear .28s;pointer-events:none}
.search-results.show{opacity:1;visibility:visible;transition:opacity .28s ease;pointer-events:auto}
.sr-meta-head{font-size:13px;color:var(--muted);margin-bottom:6px}
.sr-item{display:flex;justify-content:space-between;align-items:baseline;gap:22px;padding:7px 2px;border-bottom:1px solid #eee;color:var(--link)}
.sr-item:hover{background:var(--wash);text-decoration:none}
.sr-item .sr-name{word-break:break-all}
.sr-item .sr-meta{color:var(--muted);font-size:13px;white-space:nowrap}
table{width:100%;border-collapse:collapse;font-size:15px}
th{text-align:left;font-weight:700;background:var(--wash);border:1px solid var(--line);padding:8px 10px}
td{border:1px solid var(--line);padding:8px 10px;vertical-align:top}
.num{text-align:right;white-space:nowrap;color:var(--muted)}
.t2{white-space:nowrap;color:var(--muted)}
.ftree,.ftree ul{list-style:none;margin:0;padding:0}
.ftree{font-size:15px}
.ftree ul{margin-left:6px}
.ftree li{position:relative}
.ftree li{padding-left:22px}
.ftree li::before{content:"";position:absolute;left:0;top:0;bottom:0;border-left:1px solid #d2d2d2}
.ftree li:last-child::before{bottom:auto;height:16px}
.ftree li::after{content:"";position:absolute;left:0;top:16px;width:14px;border-top:1px solid #d2d2d2}
.ftree details{margin:0}
.ftree summary{display:block;cursor:pointer;list-style:none;padding:5px 0}
.ftree summary::-webkit-details-marker{display:none}
.ftree summary .fn{font-weight:700;color:var(--ink)}
.ftree summary .fn::before{content:"\25B8";display:inline-block;width:16px;color:var(--muted);font-weight:400}
.ftree details[open]>summary .fn::before{content:"\25BE"}
.ftree .cnt{color:var(--muted);font-size:12px;margin-left:8px;font-weight:400}
.ftree a.file{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:5px 0;border-bottom:1px solid #f5f5f5}
.ftree a.file:hover{background:var(--wash);text-decoration:none}
.ftree a.file .fn{color:var(--link);word-break:break-all}
.ftree a.file .sz{color:var(--muted);font-size:13px;white-space:nowrap}
.flist{list-style:none;margin:0;padding:0;text-align:right}
.flist li{padding:6px 0}
.flist a{font-size:16px}
.flist .furl{font-size:14px}
h1.sub{font-size:31px;margin:40px 0 18px}
.qr-block{position:fixed;right:40px;bottom:30px;text-align:right;z-index:5}
.qr-block h1.sub{margin:0 0 10px}
.qr-block img{display:block;width:170px;height:auto;margin-left:auto}
@media(max-width:760px){.sidebar{position:static;width:auto;bottom:auto}.topbar{position:static;height:56px}.divider{display:none}.main{margin-left:0;padding:20px 16px 50px}.content{margin-top:0}.qr-block{position:static;margin-top:36px}}
"""

SIDEBAR = r"""<aside class="sidebar">
<a class="brand" href="__HOME__" aria-label="dive into EIS"><img src="__PREFIX__assets/brand.png" alt="dive into EIS"></a>
<div class="search"><input id="q" type="search" placeholder="搜索课程…" autocomplete="off" spellcheck="false" aria-label="搜索课程"></div>
<nav>__NAV__</nav>
<div class="side-foot"><a href="__PREFIX__friends.html">友链</a><a class="gh" href="https://github.com/diveintoEIS/diveintoEIS.github.io" title="GitHub" aria-label="GitHub" target="_blank" rel="noopener"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg></a></div>
</aside>
<div class="divider"></div>"""

SEARCH_RESULTS = r"""<div class="search-results" id="search-results" aria-live="polite"><div class="sr-meta-head" id="sr-meta"></div><div id="sr-list"></div></div>"""

SEARCH_JS = r"""<script>
(function(){
var q=document.getElementById('q'),res=document.getElementById('search-results'),list=document.getElementById('sr-list'),meta=document.getElementById('sr-meta'),content=document.getElementById('content'),body=document.getElementById('content-body'),root=document.body.getAttribute('data-root')||'';
if(!q||!res||!content||!body)return;
var timer=null;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function render(){
 var v=q.value.trim().toLowerCase();
 if(!v){res.classList.remove('show');content.classList.remove('searching');content.style.minHeight='';list.innerHTML='';meta.textContent='';return;}
 var idx=window.SEARCH_INDEX||[],hit=[];
 for(var i=0;i<idx.length;i++){
  if(idx[i][0].toLowerCase().indexOf(v)>=0)hit.push(idx[i]);
 }
 hit.sort(function(a,b){return a[0].localeCompare(b[0]);});
 var n=hit.length;
 meta.textContent='找到 '+n+' 门课程';
 var h='';
 for(var j=0;j<n;j++){
  var x=hit[j];
  h+='<a class="sr-item" href="'+root+'c/'+x[1]+'/index.html"><span class="sr-name">'+esc(x[0])+'</span><span class="sr-meta">'+x[2]+' 个文件 · '+esc(x[3])+'</span></a>';
 }
 list.innerHTML=h;
 res.classList.add('show');content.classList.add('searching');
 content.style.minHeight=res.scrollHeight+'px';
}
q.addEventListener('input',function(){clearTimeout(timer);timer=setTimeout(render,90);});
q.addEventListener('search',function(){clearTimeout(timer);render();});
})();
</script>"""

HOME = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DiveIntoEIS</title><style>__STYLE__</style></head><body data-root="">
__SIDEBAR__
<main class="main">
<div class="topbar"></div>
<h1>课程</h1>
<div class="content" id="content">
<div class="content-body" id="content-body">
<table><thead><tr><th style="width:52%">课程</th><th class="num">文件</th><th class="num">大小</th></tr></thead>
<tbody>__ROWS__</tbody></table>
</div>
__SEARCH_RESULTS__
</div>
</main>
<script src="assets/search.js"></script>
__SEARCH_JS__
</body></html>"""

COURSE = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__CNAME__</title><style>__STYLE__</style></head><body data-root="../../">
__SIDEBAR__
<main class="main">
<div class="topbar"></div>
<h1>__CNAME__</h1>
<div class="content" id="content">
<div class="content-body" id="content-body">
<div class="ftree">__TREE__</div>
</div>
__SEARCH_RESULTS__
</div>
</main>
<script src="../../assets/search.js"></script>
__SEARCH_JS__
</body></html>"""

FRIENDS = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>友链 - DiveIntoEIS</title><style>__STYLE__</style></head><body data-root="">
__SIDEBAR__
<main class="main">
<div class="topbar"></div>
<h1>友链</h1>
<div class="content" id="content">
<div class="content-body" id="content-body">
<ul class="flist">
<li><a href="https://whu-eis-courseware.pages.dev/" target="_blank" rel="noopener">WHU EIS Courseware</a></li>
</ul>
<h1 class="sub">贡献者</h1>
<ul class="flist">
<li><a href="https://afterrain-2005.github.io/" target="_blank" rel="noopener">afterRain</a></li>
</ul>
<div class="qr-block"><h1 class="sub">QQ群</h1><img src="assets/qqqun.png" alt="QQ群二维码" width="170" height="170"></div>
</div>
__SEARCH_RESULTS__
</div>
</main>
<script src="assets/search.js"></script>
__SEARCH_JS__
</body></html>"""


def count_files(node):
    return len(node.get("__files__", [])) + sum(
        count_files(v) for k, v in node.items() if k != "__files__")


def render_tree(node, root=False):
    cls = ' class="ftree"' if root else ''
    out = ['<ul%s>' % cls]
    for name in sorted(k for k in node if k != "__files__"):
        child = node[name]
        out.append('<li class="dir"><details><summary><span class="fn">%s</span>'
                   '<span class="cnt">%d</span></summary>%s</details></li>'
                   % (esc(name), count_files(child), render_tree(child)))
    for f in sorted(node.get("__files__", []), key=lambda x: x["name"]):
        ext = os.path.splitext(f["name"])[1].lower()
        attr = "" if ext == ".pdf" else " download"
        out.append('<li class="fitem"><a class="file" href="%s" target="_blank"%s rel="noopener">'
                   '<span class="fn">%s</span><span class="sz">%s</span></a></li>'
                   % (esc(f["url"]), attr, esc(f["name"]), f["sizeText"]))
    out.append('</ul>')
    return "".join(out)


def is_other(name):
    """英文课程（不含中文）归入左栏「其他」；C++ 按课内课程处理。"""
    if name.strip() == "C++":
        return False
    return not re.search(r"[\u4e00-\u9fff]", name)


def main():
    # 先构建到临时目录，成功后再交换，绝不删除旧数据
    if os.path.isdir(STAGE):
        os.rename(STAGE, STAGE + "_old_" + STAMP)
    os.makedirs(STAGE, exist_ok=True)

    by1 = scan(SRC, "")
    by2 = scan(SRC2, "new_learn/")

    # 复制文件到 courses/<课程>/<原始子目录>/<文件>，避免课程间重名冲突
    # 记录每条目的站点内相对路径
    def copy_in(items):
        for it in items:
            if it["size"] >= BIG:
                it["url"] = RELEASE_BASE + it["asset"]
                it["big"] = True
                continue
            sub = os.path.join(*it["tree"]) if it["tree"] else ""
            dstdir = os.path.join(STAGE, it["course"], sub)
            os.makedirs(dstdir, exist_ok=True)
            dstfile = os.path.join(dstdir, it["name"])
            # 若重名，加序号
            n = 1
            base, ext = os.path.splitext(it["name"])
            while os.path.exists(dstfile):
                dstfile = os.path.join(dstdir, f"{base}_{n}{ext}")
                n += 1
            shutil.copy2(it["abs"], dstfile)
            it["rel"] = os.path.relpath(dstfile, STAGE).replace(os.sep, "/")

    for name, arr in by1.items():
        for it in arr:
            it["course"] = name
    for name, arr in by2.items():
        for it in arr:
            it["course"] = name

    merged = defaultdict(list)
    for name, arr in by1.items():
        merged[name].extend(arr)
    for name, arr in by2.items():
        merged[name].extend(arr)

    courses = []
    for name in sorted(merged):
        arr = merged[name]
        tot = sum(i["size"] for i in arr)
        courses.append({
            "name": name, "count": len(arr), "size": fmt_size(tot),
            "id": f"{len(courses)+1:02d}", "items": arr,
        })

    # 复制
    for c in courses:
        copy_in(c["items"])

    # 交换目录：旧 courses 改名保留，新目录就位
    if os.path.isdir(DST):
        old = DST + "_old_" + STAMP
        os.rename(DST, old)
        print(f"旧数据已保留：{old}")
    for _try in range(8):
        try:
            os.rename(STAGE, DST)
            break
        except PermissionError:
            import time as _t
            _t.sleep(1)
    else:
        os.rename(STAGE, DST)

    def sidebar_html(prefix, cur=None):
        normal, others = [], []
        for c in courses:
            cls = ' class="on"' if c["name"] == cur else ""
            a = f'<a href="{prefix}c/{c["id"]}/index.html"{cls}>{esc(c["name"])}</a>'
            (others if is_other(c["name"]) else normal).append((c, a))
        normal_links = "".join(a for _, a in normal)
        other_links = "".join(a for _, a in others)
        open_attr = " open" if any(c["name"] == cur for c, _ in others) else ""
        nav = ""
        if normal_links:
            nav += ('<details class="grp" open><summary>\u4e13\u4e1a\u8bfe<span class="ar">\u25B8</span></summary>'
                    '<div class="grp-list">%s</div></details>' % normal_links)
        if other_links:
            nav += ('<details class="grp"%s><summary>\u5176\u4ed6<span class="ar">\u25B8</span></summary>'
                    '<div class="grp-list">%s</div></details>' % (open_attr, other_links))
        return (SIDEBAR.replace("__HOME__", f"{prefix}index.html")
                .replace("__NAV__", nav)
                .replace("__PREFIX__", prefix))

    rows = []
    for c in courses:
        rows.append(f'<tr><td><a href="c/{c["id"]}/index.html">{esc(c["name"])}</a></td>'
                    f'<td class="num">{c["count"]}</td><td class="num">{c["size"]}</td></tr>')
    home = (HOME.replace("__STYLE__", STYLE.replace("__ROOT__", ""))
            .replace("__SIDEBAR__", sidebar_html(""))
            .replace("__ROWS__", "".join(rows))
            .replace("__SEARCH_RESULTS__", SEARCH_RESULTS)
            .replace("__SEARCH_JS__", SEARCH_JS))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(home)

    friends = (FRIENDS.replace("__STYLE__", STYLE.replace("__ROOT__", ""))
               .replace("__SIDEBAR__", sidebar_html(""))
               .replace("__SEARCH_RESULTS__", SEARCH_RESULTS)
               .replace("__SEARCH_JS__", SEARCH_JS))
    with open(os.path.join(ROOT, "friends.html"), "w", encoding="utf-8") as fh:
        fh.write(friends)

    if os.path.isdir(PAGES):
        os.rename(PAGES, PAGES + "_old_" + STAMP)
    os.makedirs(PAGES, exist_ok=True)
    for c in courses:
        tree = {}
        for i in c["items"]:
            node = tree
            for part in i["tree"]:
                node = node.setdefault(part, {})
            node.setdefault("__files__", []).append({
                "name": i["name"],
                "url": i["url"] if i.get("big") else "../../courses/" + i["rel"],
                "sizeText": i["sizeText"],
            })
        page = (COURSE.replace("__STYLE__", STYLE.replace("__ROOT__", "../../"))
                .replace("__SIDEBAR__", sidebar_html("../../", c["name"]))
                .replace("__CNAME__", esc(c["name"]))
                .replace("__HOME__", "../../index.html")
                .replace("__TREE__", render_tree(tree, True))
                .replace("__SEARCH_RESULTS__", SEARCH_RESULTS)
                .replace("__SEARCH_JS__", SEARCH_JS))
        pdir = os.path.join(PAGES, c["id"])
        os.makedirs(pdir, exist_ok=True)
        with open(os.path.join(pdir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)

    # 搜索索引：站点根相对路径（页面用 data-root 补前缀）
    index = [[c["name"], c["id"], c["count"], c["size"]] for c in courses]
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    with open(os.path.join(ROOT, "assets", "search.js"), "w", encoding="utf-8") as fh:
        fh.write("window.SEARCH_INDEX=")
        json.dump(index, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";")

    big_rows = [{"asset": i["asset"], "path": i["src_rel"], "size": i["size"], "src": i["abs"]}
                for c in courses for i in c["items"] if i.get("big")]
    big_rows.sort(key=lambda x: x["asset"])
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "big_files.json"), "w", encoding="utf-8") as fh:
        json.dump(big_rows, fh, ensure_ascii=False, indent=1)
    print(f"大文件：{len(big_rows)} 个 / {sum(r['size'] for r in big_rows)/1024/1024:.1f} MB")
    print(f"生成完成：{len(courses)} 门课程，{sum(c['count'] for c in courses)} 个文件")
    for c in courses:
        print(f"  c/{c['id']}/  {c['name']}  {c['count']}")


if __name__ == "__main__":
    main()
