#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build-pages.py — 把内容预渲染成真正的静态页（Tangguo Candy Studio）

产物：
- index.html 的若干 <!-- OC:name:start -->…<!-- OC:name:end --> 区域：
  links（links.json）/ projects（projects.json）/ games（games.json）/
  posts（posts.json）/ about（site.json）/ facts（自动计数）
- p/<slug>/index.html：每篇文章的完整静态页（无 JS 也能读）
- p/index.html：文章归档列表
- sitemap.xml

刻意保持纯本地、确定性、幂等：不用模板引擎、不联网、不含时间戳随机数。
运行顺序：先 build-data.py 再 build-pages.py。
"""
import datetime
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://liu-tangguo.github.io"
SITE_NAME = "Tangguo的Blog"
SITE_BIRTH = "2026.09.26"


# ============================================================================
# 基础工具
# ============================================================================
def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def read_json(name, default):
    p = ROOT / name
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))


def write_text(path, text):
    """UTF-8、LF；内容未变就不写文件（保持幂等）。"""
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return True


# ============================================================================
# 一个够用的 Markdown 子集（标题 / 段落 / 列表 / 引用 / 代码 / 强调 / 链接 / 图片）
# ============================================================================
def md_inline(s):
    stash = []

    def put(html_piece):
        stash.append(html_piece)
        return "\x00%d\x00" % (len(stash) - 1)

    def image(m):
        alt, url, title = m.group(1), m.group(2), m.group(3) or ""
        t = ' title="%s"' % esc(title) if title else ""
        return put('<img src="%s" alt="%s"%s loading="lazy" decoding="async">' % (esc(url), esc(alt), t))

    def code(m):
        return put("<code>%s</code>" % esc(m.group(1)))

    def link(m):
        label, url, title = m.group(1), m.group(2), m.group(3) or ""
        t = ' title="%s"' % esc(title) if title else ""
        ext = ' target="_blank" rel="noopener"' if re.match(r"^https?://", url) else ""
        return put('<a href="%s"%s%s>%s</a>' % (esc(url), t, ext, esc(label)))

    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"([^\"]*)\")?\)", image, s)
    s = re.sub(r"`([^`]+)`", code, s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+\"([^\"]*)\")?\)", link, s)
    s = esc(s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], s)
    return s


def md_to_html(md):
    lines = (md or "").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out, para, i = [], [], 0
    special = re.compile(r"^(#{1,6})\s+|^```|^>\s?|^[-*+]\s+|^\d+[.)]\s+|^---+$|^!\[[^\]]*\]\([^)]+\)$")

    def flush_para():
        if para:
            out.append("<p>" + "<br>\n".join(md_inline(x.strip()) for x in para) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            flush_para()
            i += 1
            continue
        if line.startswith("```"):
            flush_para()
            lang = line[3:].strip()
            buf, i = [], i + 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            attr = ' class="language-%s"' % esc(lang) if lang else ""
            out.append("<pre><code%s>%s</code></pre>" % (attr, esc("\n".join(buf))))
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            flush_para()
            lv = min(len(m.group(1)) + 1, 6)  # 文章标题已是 h1，正文标题从 h2 开始
            out.append("<h%d>%s</h%d>" % (lv, md_inline(m.group(2).strip()), lv))
            i += 1
            continue
        if re.match(r"^---+$", line.strip()):
            flush_para()
            out.append("<hr>")
            i += 1
            continue
        if line.startswith(">"):
            flush_para()
            buf = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + md_to_html("\n".join(buf)) + "</blockquote>")
            continue
        if re.match(r"^[-*+]\s+", line):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^\s*[-*+]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*+]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ul>" + "".join("<li>%s</li>" % md_inline(x) for x in items) + "</ul>")
            continue
        if re.match(r"^\d+[.)]\s+", line):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^\s*\d+[.)]\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+[.)]\s+", "", lines[i]).strip())
                i += 1
            out.append("<ol>" + "".join("<li>%s</li>" % md_inline(x) for x in items) + "</ol>")
            continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"([^\"]*)\")?\)$", line.strip())
        if m:
            flush_para()
            alt, url, title = m.group(1), m.group(2), m.group(3) or ""
            t = ' title="%s"' % esc(title) if title else ""
            out.append('<figure><img src="%s" alt="%s"%s loading="lazy" decoding="async"></figure>' % (esc(url), esc(alt), t))
            i += 1
            continue
        if not special.match(line):
            para.append(line)
            i += 1
            continue
        # 其他行（例如表格语法）先当普通段落保留，避免内容丢失
        para.append(line)
        i += 1
        flush_para()
    flush_para()
    return "\n".join(out)


def excerpt(post, limit=92):
    s = (post.get("summary") or "").strip()
    if not s:
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", post.get("body", ""))
        s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
        s = re.sub(r"[#>*_`~\[\]()!-]", "", s)
        s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= limit else s[: limit - 1] + "…"


def display_date(d):
    d = (d or "")[:10]
    return d.replace("-", ".")


def attr_date(d):
    return (d or "")[:10]


# ============================================================================
# 首页：快捷入口
# ============================================================================
LINK_ICONS = {
    "focus": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13.5" r="7.6"/><path d="M12 9.4v4.4l2.6 1.7M9.2 2.8h5.6M12 2.8v2.6"/></svg>',
    "copy": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8.2" y="8.2" width="11.4" height="12.2" rx="2.6"/><path d="M15.8 8.2V6.4a2.4 2.4 0 0 0-2.4-2.4H6.8a2.4 2.4 0 0 0-2.4 2.4v8.2a2.4 2.4 0 0 0 2.4 2.4h1.4"/><path d="m10.7 14.5 1.8 1.8 3.4-3.8"/></svg>',
    "github": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6.2" cy="5.4" r="2.2"/><circle cx="6.2" cy="18.6" r="2.2"/><circle cx="17.8" cy="8.2" r="2.2"/><path d="M6.2 7.6v8.8M17.8 10.4c0 4.3-6.2 3.1-11.6 4.4"/></svg>',
    "gamepad": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.2 7.8h9.6a4.4 4.4 0 0 1 4.2 5.7l-1 3.3a2.3 2.3 0 0 1-4 .8l-1.3-1.5h-8l-1.3 1.5a2.3 2.3 0 0 1-4-.8l-1-3.3a4.4 4.4 0 0 1 4.2-5.7Z"/><path d="M7.4 11.4h3.4M9.1 9.7v3.4"/><circle cx="15.4" cy="11" r=".9" fill="currentColor" stroke="none"/><circle cx="17.4" cy="13" r=".9" fill="currentColor" stroke="none"/></svg>',
    "code": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8.2 7.4-4.8 4.6 4.8 4.6M15.8 7.4l4.8 4.6-4.8 4.6M13.4 5.2l-2.8 13.6"/></svg>',
    "link": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.2 13.8a4.2 4.2 0 0 0 6 0l3-3a4.2 4.2 0 0 0-6-6l-1.5 1.5"/><path d="M13.8 10.2a4.2 4.2 0 0 0-6 0l-3 3a4.2 4.2 0 0 0 6 6l1.5-1.5"/></svg>',
}
LINK_TONES = {"focus": "orange", "copy": "mint", "github": "sky", "gamepad": "honey", "code": "berry"}


def render_links():
    links = read_json("links.json", [])
    parts = []
    for l in links:
        name = esc(l.get("name", ""))
        url = str(l.get("url", "#")).strip()
        icon = l.get("icon") if l.get("icon") in LINK_ICONS else "link"
        tone = LINK_TONES.get(icon, "orange")
        if not re.match(r"^(https?://|#|/|mailto:)", url):
            print("  ! links.json 跳过不安全的链接：%r" % url)
            continue
        ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        parts.append(
            '<a class="ql tone-%s" href="%s"%s><span class="ql-ic">%s</span><span>%s</span></a>'
            % (tone, esc(url), ext, LINK_ICONS[icon], name)
        )
    return "\n".join(parts) if parts else '<span class="empty">还没有快捷入口，先在 links.json 里添一条吧。</span>'


# ============================================================================
# 首页：项目卡片
# ============================================================================
PROJECT_ICONS = {
    "palette": '''<svg viewBox="0 0 140 140" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="pi-pal-a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FFE3A6"/></linearGradient>
    <linearGradient id="pi-pal-b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFD36B"/><stop offset="1" stop-color="#FF9B78"/></linearGradient>
    <linearGradient id="pi-pal-c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B5EEDD"/><stop offset="1" stop-color="#74C2F2"/></linearGradient>
  </defs>
  <circle cx="70" cy="72" r="58" fill="#FFFFFF" opacity=".4"/>
  <g transform="rotate(-10 70 72)"><rect x="26" y="30" width="88" height="88" rx="27" fill="url(#pi-pal-a)" stroke="#FFFFFF" stroke-opacity=".85" stroke-width="2.5"/></g>
  <g transform="rotate(8 70 72)">
    <circle cx="58" cy="67" r="25" fill="url(#pi-pal-b)" opacity=".93"/>
    <circle cx="86" cy="75" r="25" fill="url(#pi-pal-c)" opacity=".9"/>
    <circle cx="51" cy="60" r="9" fill="#FFFFFF" opacity=".35"/>
    <path d="M96 47 Q99 57 109 60 Q99 63 96 73 Q93 63 83 60 Q93 57 96 47Z" fill="#FFFFFF" opacity=".92"/>
  </g>
</svg>''',
    "whale": '''<svg viewBox="0 0 140 140" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="pi-whale-sea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4FCFF"/><stop offset="1" stop-color="#B7E4FC"/></linearGradient>
    <linearGradient id="pi-whale-body" x1="28" y1="46" x2="114" y2="96" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#6BC9F4"/><stop offset="1" stop-color="#2D8AD4"/></linearGradient>
  </defs>
  <circle cx="70" cy="72" r="58" fill="#FFFFFF" opacity=".42"/>
  <circle cx="70" cy="70" r="48" fill="url(#pi-whale-sea)"/>
  <path d="M72 40 C72 32 68 27 62 21 M72 40 C73 32 78 26 85 21" fill="none" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round"/>
  <circle cx="58" cy="21" r="3.4" fill="#FFFFFF"/><circle cx="88" cy="19" r="3" fill="#FFFFFF"/>
  <path d="M23 78 C23 61 40 47 65 47 C90 47 103 60 109 73 C117 65 123 55 123 43 C128 51 128 62 122 73 C128 73 132 77 134 83 C126 87 117 85 109 81 C103 92 86 98 63 98 C37 98 23 91 23 78 Z" fill="url(#pi-whale-body)"/>
  <path d="M31 84 C44 92 74 95 98 86 C90 94 77 98 63 98 C48 98 37 94 31 84Z" fill="#E8F8FF" opacity=".55"/>
  <ellipse cx="52" cy="72" rx="4.2" ry="5.2" fill="#164773"/>
  <circle cx="53.3" cy="70.4" r="1.4" fill="#FFFFFF"/>
  <ellipse cx="61" cy="80" rx="6" ry="3.5" fill="#FF9DBB" opacity=".6"/>
  <path d="M37 80 C41 82 45 82 49 80" fill="none" stroke="#1C6DAF" stroke-opacity=".5" stroke-width="2.4" stroke-linecap="round"/>
</svg>''',
}
PROJECT_TONES = ("orange", "mint", "sky", "berry", "honey")


def status_class(status):
    if "上线" in status or "开源" in status:
        return "status-live"
    if "归档" in status:
        return "status-archived"
    return "status-self"


def render_projects():
    projects = read_json("projects.json", [])
    parts = []
    for idx, p in enumerate(projects):
        name = esc(p.get("name") or p.get("slug") or "未命名项目")
        summary = esc(p.get("summary") or excerpt(p))
        status = esc(p.get("status") or "进行中")
        tone = p.get("tone") if p.get("tone") in PROJECT_TONES else PROJECT_TONES[idx % len(PROJECT_TONES)]
        cover = str(p.get("cover") or "").strip()
        index = "%02d" % (idx + 1)
        if cover:
            alt = esc(p.get("coverAlt") or (p.get("name") or "项目") + " 的预览图")
            actions = []
            link = str(p.get("link") or "").strip()
            repo = str(p.get("repo") or "").strip()
            if link.startswith("http"):
                actions.append('<a class="btn btn-primary" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">↗</span></a>' % (esc(link), esc(p.get("linkLabel") or "去看看")))
            if repo.startswith("http"):
                cls = "btn btn-ghost" if link else "btn btn-primary"
                actions.append('<a class="%s" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">↗</span></a>' % (cls, esc(repo), esc(p.get("repoLabel") or "源码")))
            actions_html = ('<div class="pcard-actions">%s</div>' % "".join(actions)) if actions else ""
            parts.append(
                '''<article class="pcard pcard-big tone-%s">
  <div class="pcard-media"><img src="%s" alt="%s" loading="lazy" decoding="async"></div>
  <div class="pcard-body">
    <div class="pcard-top"><span class="status %s"><i aria-hidden="true"></i>%s</span><span class="pindex">%s</span></div>
    <h3>%s</h3>
    <p>%s</p>
    %s
  </div>
</article>''' % (tone, esc(cover), alt, status_class(status), status, index, name, summary, actions_html)
            )
        else:
            icon = str(p.get("icon") or "")
            art = PROJECT_ICONS.get(icon) or '<span class="mini-glyph">%s</span>' % esc((p.get("name") or "?")[:1])
            parts.append(
                '''<article class="pcard pcard-mini tone-%s">
  <div class="mini-art">%s</div>
  <div class="pcard-body">
    <div class="pcard-top"><span class="status %s"><i aria-hidden="true"></i>%s</span><span class="pindex">%s</span></div>
    <h3>%s</h3>
    <p>%s</p>
  </div>
</article>''' % (tone, art, status_class(status), status, index, name, summary)
            )
    return "\n".join(parts) if parts else '<p class="empty">项目卡片还在打磨中。</p>'


# ============================================================================
# 首页：摸鱼导航
# ============================================================================
GAME_CATEGORIES = [
    ("脑洞与模拟", "🧪", "orange"),
    ("反应与脑力", "⚡", "mint"),
    ("多人一起玩", "🎉", "berry"),
    ("游戏大杂烩", "🎮", "sky"),
]
GAME_FALLBACK = ("其他", "✨", "honey")


def render_games():
    games = read_json("games.json", [])
    groups = {}
    for g in games:
        if not isinstance(g, dict):
            continue
        cat = str(g.get("cat") or GAME_FALLBACK[0])
        groups.setdefault(cat, []).append(g)
    order = list(GAME_CATEGORIES) + [GAME_FALLBACK]
    known = {c[0] for c in order}
    for cat in groups:
        if cat not in known:
            order.append((cat, "🎲", "honey"))
    parts = []
    for cat, glyph, tone in order:
        items = groups.get(cat) or []
        if not items:
            continue
        cards = []
        for g in items:
            name = esc(g.get("name") or "未命名")
            url = str(g.get("url") or "").strip()
            desc = esc(g.get("desc") or "")
            icon = esc(g.get("icon") or name[:1])
            if not re.match(r"^https?://", url):
                print("  ! games.json 跳过不安全的链接：%r" % url)
                continue
            cards.append(
                '''      <a class="game-card" href="%s" target="_blank" rel="noopener" aria-label="%s（新窗口打开）">
        <span class="game-icon" aria-hidden="true">%s</span>
        <span class="game-text"><b>%s</b><small>%s</small></span>
        <span class="game-go" aria-hidden="true">↗</span>
      </a>''' % (esc(url), name, icon, name, desc)
            )
        if not cards:
            continue
        parts.append(
            '''<section class="game-group tone-%s" aria-label="%s">
  <div class="group-head">
    <span class="group-glyph" aria-hidden="true">%s</span>
    <h3>%s</h3>
    <span class="count">%d 个</span>
  </div>
  <div class="game-grid">
%s
  </div>
</section>''' % (tone, esc(cat), glyph, esc(cat), len(cards), "\n".join(cards))
        )
    return "\n".join(parts) if parts else '<p class="empty">摸鱼清单正在整理，先认真工作吧。</p>'


# ============================================================================
# 首页：便签文章卡片 / 关于本站
# ============================================================================
def render_posts(posts):
    parts = []
    for p in posts:
        slug = p.get("slug", "")
        title = esc(p.get("title") or slug)
        date = esc(display_date(p.get("date", "")))
        cat = esc(p.get("category") or "随笔")
        summary = esc(excerpt(p, 80))
        parts.append(
            '''<a class="note-card" href="/p/%s/">
  <span class="note-top"><span class="note-date">%s</span><span class="note-cat">%s</span></span>
  <h3>%s</h3>
  <p>%s</p>
  <span class="note-more">读这篇 <span aria-hidden="true">→</span></span>
</a>''' % (esc(slug), date, cat, title, summary)
        )
    return "\n".join(parts) if parts else '<p class="empty">还没写东西，先留个空位。</p>'


def render_about(site):
    heading = esc(site.get("aboutHeading") or "关于本站")
    body = md_to_html(site.get("aboutBody") or "")
    return '<h2>%s</h2>\n<div class="about-body">%s</div>' % (heading, body)


def render_facts(projects, games):
    facts = [
        (SITE_BIRTH, "建站"),
        ("%02d" % len(projects), "个项目"),
        ("%02d" % len(games), "个摸鱼站点"),
    ]
    return "\n".join('<li><b>%s</b><span>%s</span></li>' % (esc(n), esc(label)) for n, label in facts)


def render_region(text, name, content):
    pat = re.compile(r"(<!-- OC:%s:start -->).*?(<!-- OC:%s:end -->)" % (re.escape(name), re.escape(name)), re.S)
    if not pat.search(text):
        print("  ! index.html 缺少区域标记 OC:%s" % name)
        return text
    return pat.sub(lambda m: m.group(1) + "\n" + content + "\n" + m.group(2), text, count=1)


def render_home(posts, site):
    path = ROOT / "index.html"
    text = path.read_text(encoding="utf-8")
    projects = read_json("projects.json", [])
    games = read_json("games.json", [])
    regions = {
        "links": render_links(),
        "projects": render_projects(),
        "games": render_games(),
        "posts": render_posts(posts),
        "about": render_about(site),
        "facts": render_facts(projects, games),
    }
    for name, content in regions.items():
        text = render_region(text, name, content)
    changed = write_text(path, text)
    print("  index.html        %s (%d links, %d projects, %d games, %d posts)" % (
        "updated" if changed else "unchanged", len(read_json("links.json", [])), len(projects), len(games), len(posts)))


# ============================================================================
# 文章静态页
# ============================================================================
def og_image(post):
    slug = post.get("slug", "")
    if (ROOT / "media" / "og" / (slug + ".png")).exists():
        return "/media/og/" + slug + ".png"
    return "/media/og-default.png"


def head_block(post):
    title = post.get("title") or post.get("slug") or "文章"
    desc = excerpt(post, 120)
    url = "%s/p/%s/" % (SITE, post.get("slug", ""))
    image = SITE + og_image(post)
    published = attr_date(post.get("date", ""))
    ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": title,
        "datePublished": published,
        "description": desc,
        "url": url,
        "image": image,
        "author": {"@type": "Person", "name": "Tangguo", "alternateName": "小寻"},
        "publisher": {"@type": "Organization", "name": SITE_NAME},
        "inLanguage": "zh-CN",
    }
    return "\n".join([
        "<title>%s · %s</title>" % (esc(title), SITE_NAME),
        '<meta name="description" content="%s">' % esc(desc),
        '<meta name="theme-color" content="#FFF8F0">',
        '<link rel="canonical" href="%s">' % esc(url),
        '<meta property="og:type" content="article">',
        '<meta property="og:site_name" content="%s">' % SITE_NAME,
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:url" content="%s">' % esc(url),
        '<meta property="og:image" content="%s">' % esc(image),
        '<meta property="article:published_time" content="%s">' % esc(published),
        '<meta name="twitter:card" content="summary_large_image">',
        '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
    ])


def article_block(post):
    title = esc(post.get("title") or post.get("slug") or "文章")
    date_raw = attr_date(post.get("date", ""))
    date_show = esc(display_date(post.get("date", "")))
    cat = esc(post.get("category") or "随笔")
    summary = post.get("summary") or ""
    summary_html = '<p class="post-summary">%s</p>' % esc(summary) if summary else ""
    body = md_to_html(post.get("body") or "")
    return '''<article class="post">
  <header class="post-head">
    <p class="post-meta"><span class="post-cat">%s</span><time datetime="%s">%s</time></p>
    <h1 class="post-title">%s</h1>
    %s
  </header>
  <div class="prose">
%s
  </div>
  <div class="article-footer">
    <a class="back-link" href="/"><span aria-hidden="true">←</span> 回首页看看</a>
    <button class="copy-link" type="button" data-copy>复制链接</button>
    <span class="copy-tip" role="status" aria-live="polite" hidden>链接已复制，去分享给朋友吧</span>
  </div>
</article>''' % (cat, esc(date_raw), date_show, title, summary_html, body)


def render_post(post, template):
    slug = post.get("slug", "")
    page = template.replace("<!-- OC:HEAD -->", head_block(post)).replace("<!-- OC:ARTICLE -->", article_block(post))
    if "<!-- OC:HEAD -->" in page or "<!-- OC:ARTICLE -->" in page:
        raise RuntimeError("文章模板占位符没有被替换：" + slug)
    changed = write_text(ROOT / "p" / slug / "index.html", page)
    print("  p/%s/index.html  %s" % (slug, "updated" if changed else "unchanged"))


def p_list(posts):
    items = []
    for p in posts:
        items.append(
            '<li><a href="/p/%s/"><time>%s</time><span>%s</span><em>%s</em></a></li>'
            % (esc(p.get("slug", "")), esc(display_date(p.get("date", ""))), esc(p.get("title") or ""), esc(p.get("category") or "随笔"))
        )
    rows = "\n".join(items) or "<li>还没有文章</li>"
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>全部小记 · Tangguo的Blog</title>
<meta name="robots" content="noindex,follow">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="/media/favicon.svg" type="image/svg+xml">
<style>
:root{--paper:#FFF8F0;--surface:#FFFFFF;--ink:#2B1C16;--ink-2:#684F44;--line:rgba(80,40,20,.10);--orange:#B4431D;--flame:#C2410C;--soft:#FFEADB}
@media (prefers-color-scheme:dark){:root{--paper:#161015;--surface:#241920;--ink:#FFF2E8;--ink-2:#D8C1B4;--line:rgba(255,224,198,.12);--orange:#FFA27C;--flame:#FF8559;--soft:rgba(255,138,92,.12)}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;line-height:1.65;padding:48px 22px 60px}
.wrap{max-width:720px;margin:0 auto}.brand{display:inline-flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:18px}.brand img{width:38px;height:38px}
h1{font-size:clamp(2rem,6vw,2.8rem);font-weight:850;letter-spacing:-.035em;margin:30px 0 8px}p.note{color:var(--ink-2);margin:0 0 28px}
ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}li a{display:flex;align-items:center;gap:14px;flex-wrap:wrap;padding:20px 22px;border-radius:22px;background:var(--surface);border:1px solid var(--line);color:var(--ink);text-decoration:none;transition:transform .2s,box-shadow .2s}li a:hover{transform:translateY(-3px);box-shadow:0 16px 32px -22px rgba(120,60,30,.4)}
time{font-size:13px;font-weight:700;letter-spacing:.06em;color:var(--ink-2);font-variant-numeric:tabular-nums}span{font-weight:750;flex:1;min-width:180px}em{font-style:normal;font-size:12px;font-weight:750;padding:4px 10px;border-radius:999px;background:var(--soft);color:var(--orange)}
.back{display:inline-flex;margin-top:30px;color:var(--orange);font-weight:700;text-decoration:none}a:focus-visible{outline:2.5px solid var(--flame);outline-offset:3px}
</style>
</head>
<body>
<main class="wrap">
<a class="brand" href="/"><img src="/media/logo.svg" alt="">Tangguo的Blog</a>
<h1>全部小记</h1>
<p class="note">一共 %d 篇。不写长文，几句话记一下。</p>
<ul>
%s
</ul>
<a class="back" href="/">← 回首页</a>
</main>
</body>
</html>
''' % (len(posts), rows)


def sitemap(posts, site):
    last = esc(site.get("updatedAt") or datetime.date.today().isoformat())
    urls = ['  <url><loc>%s/</loc><lastmod>%s</lastmod></url>' % (SITE, last)]
    for p in posts:
        urls.append("  <url><loc>%s/p/%s/</loc><lastmod>%s</lastmod></url>" % (SITE, esc(p.get("slug", "")), esc(attr_date(p.get("date", "")))))
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % "\n".join(urls)


def main():
    print("build-pages:")
    posts = read_json("posts.json", [])
    site = read_json("site.json", {})
    projects = read_json("projects.json", [])
    games = read_json("games.json", [])

    render_home(posts, site)

    template_path = ROOT / ".github" / "scripts" / "template-post.html"
    template = template_path.read_text(encoding="utf-8")
    for post in posts:
        render_post(post, template)

    changed = write_text(ROOT / "p" / "index.html", p_list(posts))
    print("  p/index.html      %s" % ("updated" if changed else "unchanged"))
    changed = write_text(ROOT / "sitemap.xml", sitemap(posts, site))
    print("  sitemap.xml       %s" % ("updated" if changed else "unchanged"))
    print("  done: %d posts, %d projects, %d games" % (len(posts), len(projects), len(games)))


if __name__ == "__main__":
    main()
