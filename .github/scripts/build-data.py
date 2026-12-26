#!/usr/bin/env python3
# 从 content/ 下的 Markdown 生成站点数据：posts.json / projects.json / site.json
#
# 设计要点：
# - 只输出由内容决定的结果，不放构建时间戳/提交哈希，避免机器人每次空提交。
# - 只白名单输出字段：没列出来的 frontmatter 一律不进公开 JSON（包括历史遗留字段）。
# - site.json 的 updatedAt 取全部文章里最新的一天；没有文章时才退回提交日期。
# - 不联网：站点已改为纯静态个人展示页，不再抓 GitHub 贡献，也不统计访客。
import datetime
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def git(args, default=""):
    try:
        return subprocess.check_output(["git"] + args, cwd=str(ROOT), text=True).strip()
    except Exception:
        return default


def parse_front_matter(text):
    fm, body = {}, text
    if text.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
        if m:
            body = m.group(2).strip()
            for line in m.group(1).splitlines():
                if ":" not in line:
                    continue
                k, v = line.split(":", 1)
                k, v = k.strip(), v.strip().strip("\"'")
                if k:
                    fm[k] = v
    return fm, body


def load(folder, keep):
    out = []
    d = ROOT / "content" / folder
    if not d.exists():
        return out
    for f in sorted(d.glob("*.md")):
        if f.name.lower() == "readme.md":
            continue
        fm, body = parse_front_matter(f.read_text(encoding="utf-8"))
        item = {"slug": f.stem, "filename": f.name}
        for k in keep:
            item[k] = fm.get(k, "")
        item["body"] = body
        out.append(item)
    return out


def write_json(name, data):
    (ROOT / name).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("  %-16s %s" % (name, len(data) if isinstance(data, list) else "1 object"))


# ---------- 文章 ----------
posts = load("posts", ["title", "date", "category", "cover", "summary"])
for p in posts:
    p["title"] = p["title"] or p["slug"]
    p["category"] = p["category"] or "未分类"
posts.sort(key=lambda x: (x["date"], x["slug"]), reverse=True)

# ---------- 站点设置（content/site 下只应有一个文件） ----------
# 注意：load() 只读取这里列出的字段——新增站点设置字段时必须同步加进来；
# 没列出来的字段（例如以前误放的令牌）不会输出到公开的 site.json。
settings = load("site", ["aboutHeading"])
about = settings[0] if settings else {}
if len(settings) > 1:
    print("  ! content/site 下有 %d 个文件，只用第一个：%s" % (len(settings), settings[0]["filename"]))

# ---------- 站点信息（纯公开字段白名单） ----------
content_dates = [x.get("date", "") for x in posts]
content_dates = [d for d in content_dates if d]
site_updated = max(content_dates) if content_dates else (
    git(["log", "-1", "--format=%cs"]) or datetime.date.today().isoformat()
)

site = {
    "updatedAt": site_updated,
    "posts": len(posts),
    "aboutHeading": about.get("aboutHeading", "") or "关于本站",
    "aboutBody": about.get("body", "") or "",
}

# ---------- 项目卡片（按 order 排，越小越靠前） ----------
projects = load("projects", [
    "name", "summary", "status", "cover", "coverAlt",
    "link", "linkLabel", "repo", "icon", "tone", "order",
])
for i, p in enumerate(projects):
    p["name"] = p["name"] or p["slug"]
    try:
        p["_order"] = int(p.get("order") or 999)
    except ValueError:
        p["_order"] = 999
projects.sort(key=lambda x: (x["_order"], x["name"]))
for p in projects:
    p.pop("_order", None)

# ---------- 输出 ----------
print("build-data:")
write_json("posts.json", posts)
write_json("projects.json", projects)
write_json("site.json", site)
print("  posts=%d projects=%d updatedAt=%s" % (len(posts), len(projects), site_updated))
