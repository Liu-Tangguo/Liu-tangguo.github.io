# Tangguo的Blog

Tangguo 的个人小站：几篇小记、自己在用的小东西，还有一堆摸鱼好去处。
纯静态、零外部依赖，托管在 GitHub Pages。

视觉方向是 **Tangguo Candy Studio**：奶油暖纸、圆润卡片、糖橙色强调，以及一颗原创的「害羞糖果星球」。设计约定与设计令牌见 [`DESIGN.md`](DESIGN.md)。

## 页面

| 地址 | 是什么 |
| --- | --- |
| `/` | 首页：自我介绍、快捷入口、项目、摸鱼导航、小记、关于本站 |
| `/p/` | 全部小记（旧的 `/p/?slug=…` 会跳到文章新地址） |
| `/p/<slug>/` | 一篇小记（静态生成，Markdown 也能直接读） |
| `/post.html?post=<slug>` | 旧文章链接的兼容跳转 |
| `/404.html` | 这块糖滚丢了时的可爱兜底页 |

站点不加载任何第三方脚本、统计、字体或图片；主题偏好只存在浏览器本地（`localStorage` 的 `oc-theme`）。

## 怎么更新

### 在 Pages CMS 里改（推荐日常使用）

仓库里的 `.pages.yml` 已配置好：

- **小记**：`content/posts/*.md`
- **项目**：`content/projects/*.md`
- **站点设置**：「关于本站」的标题和正文，`content/site/site.md`
- **摸鱼导航**：直接编辑 `games.json`
- **快捷入口**：直接编辑 `links.json`

保存到 `main` 后，GitHub Actions（`.github/workflows/build-posts.yml`）会自动重建并提交生成文件。旧的通知公告、最新动态和 Cloudflare 访客统计已经下线，不再需要配置任何密钥或令牌。

### 小记字段

```yaml
---
title: 标题
date: 2026-10-18
category: 项目            # 随笔 / 项目 / 站务 …
summary: 一句摘要，出现在首页便签和分享描述里
cover: /media/xxx.png     # 可选，只用于分享卡片
---
正文用 Markdown，支持标题、列表、引用、代码、链接、图片。
```

### 项目字段

```yaml
---
name: 项目名称
summary: 一句话说明
status: 已上线           # 已上线 / 已开源 / 本机自用 / 已归档
tone: orange             # orange / mint / honey / berry / sky / cocoa
order: 1                 # 首页排序，小的在前
cover: /media/xxx.png    # 可选：有封面 = 大卡片；没有 = 小卡片
coverAlt: 截图说明
icon: palette            # 小卡片图标：palette / whale
link: https://…          # 可选：在线体验
linkLabel: 在线体验      # 可选：主按钮文字
repo: https://…          # 可选：源码
---
```

### 摸鱼导航 `games.json`

每条是一个对象：

```json
{ "name": "2048", "url": "https://play2048.co/", "desc": "合并数字，凑出 2048", "cat": "反应与脑力", "icon": "🔢" }
```

`cat` 用四个分类之一：`脑洞与模拟`、`反应与脑力`、`多人一起玩`、`游戏大杂烩`（其他值会归到「其他」）。
外链会在新标签页打开，并带上 `rel="noopener noreferrer"`。

### 快捷入口 `links.json`

```json
[{ "name": "FocusDesk", "url": "https://…", "icon": "focus" }]
```

`icon` 支持：`focus`、`copy`、`github`、`gamepad`、`code`（其他值会显示通用链接图标）。

## 本地预览与构建

只依赖 Python 3 标准库，不需要安装任何包。

```powershell
# 1. 从内容生成数据（posts.json / projects.json / site.json）
python .github/scripts/build-data.py

# 2. 把数据预渲染进首页、文章页、归档页和 sitemap
python .github/scripts/build-pages.py

# 3. 本地预览（不要直接双击 index.html，绝对路径资源需要 HTTP 服务）
python -m http.server 8000
# 打开 http://localhost:8000/?theme=light 或 ?theme=dark 可直接切主题
```

注意：第 1 步会重写 `posts.json` 等生成文件，第 2 步会重写 `index.html`、`p/` 下的文章页、`p/index.html` 和 `sitemap.xml`。**请不要手动改这些生成物**，改内容源或模板（`.github/scripts/template-post.html`、`.github/scripts/build-pages.py`、`assets/site.js`）后再跑一遍。

## 目录结构

```text
.
├── index.html                     # 首页（CSS/JS 内联；动态清单由构建脚本预渲染）
├── assets/site.js                 # 首页与文章页共用：只负责三态主题切换
├── 404.html                       # 自定义 404
├── games.json / links.json        # 摸鱼导航 / 快捷入口
├── media/                         # logo、favicon、文章配图、分享图
├── content/
│   ├── posts/                     # 小记（Markdown + frontmatter）
│   ├── projects/                  # 项目卡片数据
│   └── site/site.md               # 「关于本站」标题与正文
├── p/<slug>/index.html            # 静态生成的文章页（勿手改）
├── p/index.html                   # 静态生成的归档页（勿手改）
├── posts.json / projects.json / site.json / sitemap.xml   # 生成物（勿手改）
├── DESIGN.md                      # 设计系统：颜色、排版、组件、动效约定
├── .pages.yml                     # Pages CMS 配置
└── .github/
    ├── workflows/build-posts.yml  # 自动构建
    └── scripts/
        ├── build-data.py          # Markdown/JSON → 数据（输出字段白名单）
        ├── build-pages.py         # 数据 + 模板 → 静态页面
        └── template-post.html     # 文章页模板（含 OC:HEAD / OC:ARTICLE 占位）
```

## 设计备忘

- **颜色**：暖纸底 `#FFF8F0`、墨色文字 `#2B1C16`、主按钮 `#C2410C`（白字对比度 ≈ 5.2:1），正文次级墨色 `#684F44`；暗色底 `#161015`、卡片 `#241920`、文字 `#FFF2E8`。
- **字体**：只用系统字体栈，中文优先 PingFang SC / 微软雅黑，英文用 SF Pro / Segoe UI。
- **形状**：大圆角（卡片 36–40px、按钮 999px）、细描边、柔和大阴影；不用紫蓝霓虹与玻璃拟态堆叠。
- **动效**：糖果星球缓慢漂浮、星星闪烁、卡片悬停上浮 4px；所有动效尊重 `prefers-reduced-motion`。
- **克制**：首页数字（项目数、摸鱼站点数）都是构建时从真实数据算出来的，不写死、不造假。

改完设计后可以跑 Google design-md 校验（本机已装）：

```powershell
node "D:\liuta\Documents\deepseek-harness\default-workspace\tools\designmd\node_modules\@google\design.md\dist\index.js" lint --format json ".\DESIGN.md"
```
