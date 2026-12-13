#!/usr/bin/env python3
"""Nadri site builder. No dependencies: python3 build.py -> dist/

content/<lang>/<slug>.md   page source (front matter + markdown subset)
data/site.json             languages, navigation, UI strings
data/affiliates.json       affiliate links; empty url = not shown
data/deals.json            deals board entries
data/trending.json         'Trending now' slot (home + /shopping/): which trend page, headline fact, source
data/og.json               link-preview picture per page (static/og/<slug>.jpg, made by tools/og_cards.py)
static/                    copied as-is
"""
import html, json, os, re, shutil
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
SITE = json.loads((ROOT / "data/site.json").read_text(encoding="utf-8"))
AFF = json.loads((ROOT / "data/affiliates.json").read_text(encoding="utf-8"))
DEALS = json.loads((ROOT / "data/deals.json").read_text(encoding="utf-8"))
TREND = json.loads((ROOT / "data/trending.json").read_text(encoding="utf-8"))
LINKS = {k: v for k, v in json.loads((ROOT / "data/links.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
BASE = SITE["base_url"].rstrip("/")
OG = json.loads((ROOT / "data/og.json").read_text(encoding="utf-8"))["pages"]  # link-preview pictures (tools/og_cards.py)
OG_DEFAULT = json.loads((ROOT / "data/og.json").read_text(encoding="utf-8"))["default"]  # card for pages not in "pages"
CURRENT = ' aria-current="true"'


def seoul_today():
    """Today's date in Seoul (UTC+9, no daylight saving). The build server runs in UTC, so date.today() would lag
    up to 9 hours. NADRI_TODAY=YYYY-MM-DD overrides it for test builds."""
    if os.environ.get("NADRI_TODAY"):
        return date.fromisoformat(os.environ["NADRI_TODAY"])
    return (datetime.now(timezone.utc) + timedelta(hours=9)).date()


# ---------- markdown subset ----------
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)

    def link(m):
        text, url = m.group(1), m.group(2)
        ext = url.startswith("http")
        attrs = ' rel="noopener" target="_blank"' if ext else ""
        return f'<a href="{url}"{attrs}>{text}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def shortcode(line, lang):
    m = re.fullmatch(r"\{\{(\w+)(?::([\w-]+))?(?:\|(.+))?\}\}", line.strip())
    if not m:
        return None
    kind, key, label = m.groups()
    if kind == "deals":
        return deals_board(lang, limit=int(key) if key else None)
    if kind == "dealcards":
        return deal_cards(lang, int(key) if key else 3)
    if kind == "board":
        return countdown(lang, int(key) if key else 5)
    if kind == "guides":
        return guides_index(lang, only=key)  # {{guides:olive-young}} = only the group holding that page
    if kind == "codes":
        return codes_table(lang)
    if kind == "trending":
        return trending(lang, skip=1 if key == "rest" else 0)
    if kind == "hub":
        return hub(lang)
    if kind == "planpeek":
        return plan_peek(lang)
    if kind == "headline":
        return headline(lang)
    if kind == "fig":
        # {{fig:name|caption}} → static/fig/<lang>/<name>.svg (language text) or static/fig/<name>.svg (no text)
        for rel in [f"fig/{lang}/{key}.{ext}" for ext in ("svg", "webp", "jpg", "png")] + [f"fig/{key}.{ext}" for ext in ("svg", "webp", "jpg", "png")]:
            if (ROOT / "static" / rel).exists():
                cap = inline(label) if label else ""
                alt = html.escape(re.sub(r"\*\*|\[|\]\([^)]*\)", "", label or key))
                return (f'<figure class="fig"><img src="/static/{rel}" alt="{alt}" loading="lazy" decoding="async">'
                        + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>")
        raise SystemExit(f"missing figure: static/fig/{lang}/{key}.(svg|webp|jpg|png) (or static/fig/{key}.*)")
    if kind == "aff":
        a = AFF.get(key, {})
        if not a.get("url"):
            return ""  # not approved yet: render nothing
        return (f'<p class="aff"><a class="aff-btn" href="{a["url"]}" rel="sponsored noopener" '
                f'target="_blank">{inline(label or a.get("label", key))}</a>'
                f'<span class="aff-note">{SITE["ui"][lang]["aff_link"]}</span></p>')
    return None


def md(src, lang):
    out, para, lst, tbl = [], [], None, []

    def flush():
        nonlocal para, lst, tbl
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para = []
        if lst:
            tag, items = lst
            cls = ' class="steps"' if tag == "ol" else ""
            out.append(f"<{tag}{cls}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{tag}>")
            lst = None
        if tbl:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl
                    if not re.fullmatch(r"\|?[\s:|-]+\|?", r.strip())]
            head, body = rows[0], rows[1:]
            out.append('<div class="table"><table><thead><tr>'
                       + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table></div>")
            tbl = []

    for raw in src.splitlines():
        line = raw.rstrip()
        sc = shortcode(line, lang) if line.startswith("{{") else None
        if sc is not None:
            flush(); out.append(sc); continue
        if not line.strip():
            flush(); continue
        if line.lstrip().startswith("<"):  # raw HTML line (used by home pages)
            flush(); out.append(line); continue
        if line.startswith("|"):
            if para or lst: flush()
            tbl.append(line); continue
        elif tbl:
            flush()
        h = re.match(r"(#{2,3}) (.+)", line)
        if h:
            flush()
            lvl, text = len(h.group(1)), h.group(2)
            hid = re.sub(r"[^\w]+", "-", text.lower()).strip("-")
            out.append(f'<h{lvl} id="{hid}">{inline(text)}</h{lvl}>'); continue
        if line.startswith("> "):
            flush(); out.append(f'<aside class="note">{inline(line[2:])}</aside>'); continue
        ul, ol = re.match(r"- (.+)", line), re.match(r"\d+\. (.+)", line)
        if ul or ol:
            tag = "ul" if ul else "ol"
            if para: flush()
            if lst and lst[0] != tag: flush()
            if not lst: lst = (tag, [])
            lst[1].append((ul or ol).group(1)); continue
        if lst and raw.startswith("  "):
            lst[1][-1] += " " + line.strip(); continue
        if lst: flush()
        para.append(line.strip())
    flush()
    return "\n".join(out)


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        for l in fm.strip().splitlines():
            k, _, v = l.partition(":")
            meta[k.strip()] = v.strip()
    return meta, body


# ---------- deals board ----------
DEAL_UI = {
    "ko": {"all": "전체", "live": "진행 중", "soon": "곧 시작", "ends": "D-{n} 마감", "today": "오늘 마감",
           "starts": "{n}일 뒤 시작", "copy": "복사", "copied": "복사됨", "source": "출처", "until": "까지",
           "code": "코드", "filter": "분야"},
    "en": {"all": "All", "live": "On now", "soon": "Coming up", "ends": "{n} days left", "today": "Ends today",
           "starts": "Starts in {n} days", "copy": "Copy", "copied": "Copied", "source": "Source", "until": "until",
           "code": "Code", "filter": "Category"},
    "ja": {"all": "すべて", "live": "開催中", "soon": "まもなく", "ends": "残り{n}日", "today": "今日まで",
           "starts": "{n}日後に開始", "copy": "コピー", "copied": "コピーしました", "source": "出典", "until": "まで",
           "code": "コード", "filter": "カテゴリー"},
    "zh-tw": {"all": "全部", "live": "進行中", "soon": "即將開始", "ends": "剩 {n} 天", "today": "今天截止",
              "starts": "{n} 天後開始", "copy": "複製", "copied": "已複製", "source": "來源", "until": "截止",
              "code": "代碼", "filter": "分類"},
    "zh-cn": {"all": "全部", "live": "进行中", "soon": "即将开始", "ends": "剩 {n} 天", "today": "今天截止",
              "starts": "{n} 天后开始", "copy": "复制", "copied": "已复制", "source": "来源", "until": "截止",
              "code": "代码", "filter": "分类"},
}


def deal_dates(d, lang):
    s, e = date.fromisoformat(d["start"]), date.fromisoformat(d["end"])
    if lang == "en":
        f = lambda x: x.strftime("%b ") + str(x.day)
    else:
        f = lambda x: f"{x.month}/{x.day}"
    if d.get("open_start"):
        return (f"~ {f(e)}" if lang != "en" else f"Until {f(e)}")
    return f"{f(s)} – {f(e)}"


def deals_board(lang, limit=None):
    ui, du = SITE["ui"][lang], DEAL_UI[lang]
    today = seoul_today()
    items = [d for d in DEALS["items"] if lang in d.get("text", {}) and lang not in d.get("board_hide", [])
             and date.fromisoformat(d["end"]) >= today]
    live = sorted([d for d in items if date.fromisoformat(d["start"]) <= today], key=lambda d: d["end"])
    soon = sorted([d for d in items if date.fromisoformat(d["start"]) > today], key=lambda d: d["start"])
    items = live + soon
    if limit: items = items[:limit]
    if not items:
        return f'<p class="empty">{ui["deals_empty"]}</p>'
    cats = DEALS.get("categories", {})
    rows = []
    for d in items:
        t = d["text"][lang]
        ok = d.get("status", "confirmed" if d.get("confirmed") else "expected") == "confirmed"
        status = ui["deal_confirmed"] if ok else ui["deal_expected"]
        cat = cats.get(d.get("category", ""), {}).get(lang, "")
        s, e = date.fromisoformat(d["start"]), date.fromisoformat(d["end"])
        if s > today:
            dd = du["starts"].format(n=(s - today).days)
        else:
            n = (e - today).days
            dd = du["today"] if n == 0 else du["ends"].format(n=n)
        codes = ""
        for c in d.get("code", []):
            cn = c.get("note", {}).get(lang, "")
            codes += (f'<span class="deal-code"><span class="code-label">{du["code"]}{" · " + html.escape(cn) if cn else ""}</span>'
                      f'<code>{html.escape(c["value"])}</code><button type="button" class="copy" data-code="{html.escape(c["value"])}" '
                      f'data-done="{du["copied"]}">{du["copy"]}</button></span>')
        link = ""
        if d.get("aff") and AFF.get(d["aff"], {}).get("url"):
            link = f'<a class="deal-go" href="{AFF[d["aff"]]["url"]}" rel="sponsored noopener" target="_blank">{ui["deal_go"]}</a>'
        # official event page / official site (owner [7eb4ec94#4073]); 'checked' = we opened it on that date
        GO_L = {"event": {"ko": "행사 페이지", "en": "Event page", "ja": "イベントページ", "zh-tw": "活動頁面", "zh-cn": "活动页面"},
                "site": {"ko": "공식 사이트", "en": "Official site", "ja": "公式サイト", "zh-tw": "官方網站", "zh-cn": "官方网站"},
                "list": {"ko": "이벤트 목록", "en": "Events list", "ja": "イベント一覧", "zh-tw": "活動列表", "zh-cn": "活动列表"}}
        for g in d.get("go", []):
            lab = GO_L.get(g.get("kind"), GO_L["site"]).get(lang, "")
            if g.get("name"): lab = g["name"].get(lang, g["name"].get("en", "")) + " " + lab
            link += f'<a class="deal-go deal-official" href="{html.escape(g["url"])}" rel="noopener" target="_blank">{html.escape(lab)}</a>'
        src = d.get("source", {})
        src_html = (f'<a class="deal-src" href="{html.escape(src["url"])}" rel="noopener" target="_blank">{du["source"]}'
                    f'{("（" + src["date"] + "）" if lang.startswith("zh") else " (" + src["date"] + ")") if src.get("date") else ""}</a>') if src.get("url") else ""
        rows.append(
            f'<li class="deal {"ok" if ok else "tbc"}" data-cat="{d.get("category","")}" data-start="{d["start"]}" data-end="{d["end"]}">'
            f'<div class="deal-when">{deal_dates(d, lang)}<span class="deal-dday">{dd}</span>'
            f'<span class="deal-status">{status}{" · " + cat if cat else ""}</span></div>'
            f'<div class="deal-body"><strong>{inline(t["title"])}</strong><span class="deal-note">{inline(t["note"])}</span>'
            f'{"<div class=deal-codes>" + codes + "</div>" if codes else ""}'
            f'<span class="deal-links">{link}{src_html}</span></div></li>')
    chips = ""
    if not limit:
        used = [c for c in cats if any(d.get("category") == c for d in items)]
        chips = (f'<div class="deal-filter" role="group" aria-label="{du["filter"]}">'
                 f'<button type="button" class="chip" data-cat="" aria-pressed="true">{du["all"]}</button>'
                 + "".join(f'<button type="button" class="chip" data-cat="{c}" aria-pressed="false">{cats[c][lang]}</button>' for c in used)
                 + "</div>")
    script = '<script src="/static/deals.js" defer></script>'
    return (f'{chips}<ul class="deals" data-ends="{du["ends"]}" data-today="{du["today"]}" data-starts="{du["starts"]}">{"".join(rows)}</ul>'
            f'<p class="deals-checked">{ui["deals_checked"]}</p>{script}')




# ---------- official links: every thing we name gets a way to reach it ----------
def link_attrs(e):
    ios = f"https://apps.apple.com/app/{e['ios']}" if e.get("ios") else ""
    andr = f"https://play.google.com/store/apps/details?id={e['android']}" if e.get("android") else ""
    href = e.get("web") or ios or andr
    data = (f' data-ios="{ios}"' if ios else "") + (f' data-android="{andr}"' if andr else "")
    return f'class="go" href="{href}"{data} rel="noopener" target="_blank"'


def autolink(body):
    """Link the first plain-text mention of each registered name. Skips headings, existing links, code and buttons."""
    parts = re.split(r"(<[^>]+>)", body)
    skip, done = 0, set()
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)(a|h1|h2|h3|code|button|script)\b", part)
            if m:
                skip += -1 if m.group(1) else 1
            continue
        if skip > 0 or not part.strip():
            continue
        for key, e in LINKS.items():
            if key in done:
                continue
            for term in sorted(e["terms"], key=len, reverse=True):
                pos = part.find(term)
                if pos < 0:
                    continue
                if term.isascii() and ((pos > 0 and part[pos - 1].isalnum()) or (pos + len(term) < len(part) and part[pos + len(term)].isalnum())):
                    continue
                part = part[:pos] + f"<a {link_attrs(e)}>{term}</a>" + part[pos + len(term):]
                done.add(key)
                break
        parts[i] = part
    return "".join(parts)

# ---------- A-Z hub: every guide, grouped by the situation you are in ----------
# Same groups in every language: no split by who the reader is, only by what they need right now.
GUIDE_GROUPS = [
    (["essentials", "e-arrival-card", "money", "first-trip", "plan", "health"],
     {"en": "Before you go", "ko": "출발 전 준비", "ja": "出発前の準備", "zh-tw": "出發前準備", "zh-cn": "出发前准备"}),
    (["airport-to-seoul"],
     {"en": "Arriving", "ko": "도착했을 때", "ja": "到着したら", "zh-tw": "抵達時", "zh-cn": "抵达时"}),
    (["getting-around", "seoul-subway", "seoul-bus", "ktx-busan", "jeju"],
     {"en": "Getting around", "ko": "이동하기", "ja": "移動する", "zh-tw": "交通移動", "zh-cn": "交通出行"}),
    (["deals", "olive-young", "kbeauty-how-to-choose", "daiso", "christmas", "shopping-streets", "convenience-store", "tax-refund", "duty-free", "skin-clinic"],
     {"en": "Shopping and deals", "ko": "쇼핑과 할인", "ja": "買い物とセール", "zh-tw": "購物與特賣", "zh-cn": "购物与特卖"}),
    (["seoul-areas", "palaces", "food", "winter", "concert-trip", "everyday"],
     {"en": "Travelling in Korea", "ko": "한국 안에서 여행하기", "ja": "韓国を旅する", "zh-tw": "在韓國旅行", "zh-cn": "在韩国旅行"}),
    (["departure-day", "abroad-esim"],
     {"en": "Flying out of Korea", "ko": "한국에서 출국할 때", "ja": "韓国から出国するとき", "zh-tw": "從韓國出境時", "zh-cn": "从韩国出境时"}),
    (["emergency"],
     {"en": "Emergencies", "ko": "응급 상황", "ja": "緊急時", "zh-tw": "緊急狀況", "zh-cn": "紧急情况"}),
]
PAGES = {}


def guides_index(lang, only=None):
    pre, out = SITE["languages"][lang]["prefix"], []
    for slugs, label in GUIDE_GROUPS:
        if only and only not in slugs:
            continue
        items = [(s, PAGES[(lang, s)][0]) for s in slugs if (lang, s) in PAGES]
        if not items:
            continue
        lis = "".join(f'<li><a href="{pre}/{s}/">{inline(m.get("title", s))}</a><p>{inline(m.get("description", ""))}</p></li>' for s, m in items)
        out.append(f'<section class="az"><h3>{label[lang]}</h3><ol>{lis}</ol></section>')
    return "".join(out)

# ---------- home components (v7 design: numbers lead, a seal marks what we checked) ----------
HOME_UI = {
    "ko": {"seoul": "서울 지금", "phases": ["새벽", "낮", "저녁", "밤"], "count": "확인한 세일 {d}건 · 공개 코드 {c}개 · 가이드 {g}편", "count0": "확인한 세일 {d}건 · 가이드 {g}편",
           "board": "마감 시세표", "all": "전체", "left": "남은 날", "sale": "세일", "today": "오늘", "starts": "{n}일 뒤",
           "checked": "출처", "codes_h": "공개된 할인 코드", "codes_p": "브랜드나 언론이 공개한 것만, 조건 그대로",
           "cols": ["코드", "어디서", "조건", "마감", "출처"], "cards": "이번 주 꼭 볼 할인",
           "pct": "% 최대", "wd": "월화수목금토일"},
    "en": {"seoul": "Seoul now", "phases": ["dawn", "day", "evening", "night"], "count": "{d} sales checked · {c} public codes · {g} guides", "count0": "{d} sales checked · {g} guides",
           "board": "Ending soon", "all": "All", "left": "Left", "sale": "Sale", "today": "Today", "starts": "in {n}d",
           "checked": "Source", "codes_h": "Public discount codes", "codes_p": "Only codes a brand or the press published, conditions as stated",
           "cols": ["Code", "Where", "Conditions", "Ends", "Source"], "cards": "Worth a look this week",
           "pct": "% off, max", "wd": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]},
    "ja": {"seoul": "ソウル現在", "phases": ["夜明け", "昼", "夕方", "夜"], "count": "確認したセール{d}件 · 公開コード{c}個 · ガイド{g}本", "count0": "確認したセール{d}件 · ガイド{g}本",
           "board": "締切が近い順", "all": "すべて", "left": "残り", "sale": "セール", "today": "今日", "starts": "{n}日後",
           "checked": "出典", "codes_h": "公開されている割引コード", "codes_p": "ブランドや報道が公開したものだけ、条件もそのまま",
           "cols": ["コード", "どこで", "条件", "締切", "出典"], "cards": "今週見ておきたいセール",
           "pct": "% 最大オフ", "wd": "月火水木金土日"},
    "zh-tw": {"seoul": "首爾現在", "phases": ["清晨", "白天", "傍晚", "夜晚"], "count": "已確認特賣 {d} 檔 · 公開代碼 {c} 組 · 指南 {g} 篇", "count0": "已確認特賣 {d} 檔 · 指南 {g} 篇",
              "board": "即將截止", "all": "全部", "left": "剩餘", "sale": "特賣", "today": "今天", "starts": "{n} 天後",
              "checked": "來源", "codes_h": "公開的折扣代碼", "codes_p": "只收品牌或媒體公開的代碼，條件照原文",
              "cols": ["代碼", "哪裡用", "條件", "截止", "來源"], "cards": "這週值得看的特賣",
              "pct": "% 最高折扣", "wd": "一二三四五六日"},
    "zh-cn": {"seoul": "首尔现在", "phases": ["清晨", "白天", "傍晚", "夜晚"], "count": "已确认特卖 {d} 档 · 公开代码 {c} 组 · 指南 {g} 篇", "count0": "已确认特卖 {d} 档 · 指南 {g} 篇",
              "board": "即将截止", "all": "全部", "left": "剩余", "sale": "特卖", "today": "今天", "starts": "{n} 天后",
              "checked": "来源", "codes_h": "公开的折扣代码", "codes_p": "只收品牌或媒体公开的代码，条件照原文",
              "cols": ["代码", "在哪里用", "条件", "截止", "来源"], "cards": "这周值得看的特卖",
              "pct": "% 最高折扣", "wd": "一二三四五六日"},
}
COUNTS = {}


def seal(text="확인"):
    return f'<b class="seal-mark" aria-hidden="true">{text}</b>'


def live_items(lang):
    """Entries shown in this language: not ended, and not held off it ("board_hide": [langs], e.g. a visitor can't use it)."""
    today = seoul_today()
    return [d for d in DEALS["items"] if d.get("text", {}).get(lang, {}).get("title")
            and lang not in d.get("board_hide", []) and date.fromisoformat(d["end"]) >= today]


def home_items(lang):
    """live_items minus entries held off this language's home ("home_hide": [langs]); the deals board still lists them."""
    return [d for d in live_items(lang) if lang not in d.get("home_hide", [])]


def dday_html(d, lang):
    hu, today = HOME_UI[lang], seoul_today()
    s, e = date.fromisoformat(d["start"]), date.fromisoformat(d["end"])
    if s > today:
        return hu["starts"].format(n=(s - today).days), False
    n = (e - today).days
    return (hu["today"] if n == 0 else f"D-{n}"), n <= 2


def short_date(iso, lang):
    if not iso:
        return ""
    p = iso.split("-")
    return ".".join(p[1:]) if len(p) == 3 else iso


def stamp(d, lang):
    src = d.get("source", {})
    if not src.get("url"):
        return ""
    return (f'<a class="stamp" href="{html.escape(src["url"])}" rel="noopener" target="_blank">{seal()}'
            f'<span>{HOME_UI[lang]["checked"]} {short_date(src.get("date", ""), lang)}</span></a>')


def hero_html(d, lang):
    h = d["hero"]
    if h["kind"] == "pct":
        return f'{h["value"]}<small>{HOME_UI[lang]["pct"]}</small>'
    v = h["value"]  # krw
    big = {"ko": (f"{v // 10000}", "만 원"), "en": (f"₩{v // 1000}k", " off, max"),
           "ja": (f"{v // 10000}", "万ウォン"), "zh-tw": (f"{v // 10000}", "萬韓元"), "zh-cn": (f"{v // 10000}", "万韩元")}[lang]
    return f'{big[0]}<small>{big[1]}</small>'


def first_sentence(t):
    """First sentence that says more than the headline number (skips 'Up to 85%.')."""
    parts = [x for x in re.split(r"(?:(?<=[.!?])(?=\s|$)|(?<=。))\s*", t.strip()) if x]
    for x in parts:
        if len(re.sub(r"[\d%.,\s]", "", x)) >= 10:
            return x
    return parts[0] if parts else ""


def deal_cards(lang, n=3):
    today = seoul_today()
    pool = sorted([d for d in home_items(lang) if d.get("hero") and d.get("status") == "confirmed"
                   and date.fromisoformat(d["start"]) <= today], key=lambda d: d["end"])
    picked, cats = [], set()
    for d in pool:  # one per category, so three different reasons to look
        if d.get("category") in cats:
            continue
        picked.append(d); cats.add(d.get("category"))
        if len(picked) == n:
            break
    out = []
    for d in picked:
        t = d["text"][lang]
        dd, hot = dday_html(d, lang)
        out.append(f'<article class="dc" data-start="{d["start"]}" data-end="{d["end"]}">'
                   f'<div class="dc-top"><span>{inline(t["title"])}</span><span class="dday{" hot" if hot else ""}" data-today="{HOME_UI[lang]["today"]}">{dd}</span></div>'
                   f'<div class="num">{hero_html(d, lang)}</div>'
                   f'<p>{inline(first_sentence(t["note"]))}</p>{stamp(d, lang)}</article>')
    return f'<section class="deals3" aria-label="{HOME_UI[lang]["cards"]}">{"".join(out)}</section>' if out else ""


def countdown(lang, n=5):
    today, hu, L = seoul_today(), HOME_UI[lang], SITE["languages"][lang]
    items = sorted([d for d in home_items(lang) if date.fromisoformat(d["start"]) <= today], key=lambda d: d["end"])[:n]
    rows = ""
    for d in items:
        dd, hot = dday_html(d, lang)
        rows += (f'<tr data-start="{d["start"]}" data-end="{d["end"]}"><td class="d{" hot" if hot else ""}"><span class="dday" data-today="{hu["today"]}">{dd}</span></td>'
                 f'<td>{inline(d["text"][lang]["title"])}<small>{deal_dates(d, lang)}</small></td></tr>')
    return (f'<aside class="board"><h2><span>{hu["board"]}</span><a href="{L["prefix"]}/deals/">{hu["all"]}</a></h2>'
            f'<table><thead><tr><th>{hu["left"]}</th><th>{hu["sale"]}</th></tr></thead><tbody>{rows}</tbody></table></aside>')


# Home headline (2026-11-27): written from deals.json, never by hand, so it cannot outlive its sale.
# Candidates = confirmed home entries, soonest end first. The build shows the first one on today (Seoul);
# site.js re-picks by the Seoul date in the browser, so an ended sale is never the headline even between builds.
LEAD_UI = {
    "ko": {"k": "가장 먼저 끝나는 할인·행사", "all": "세일 전체 보기", "fb_k": "할인 상황판",
           "fb_h": "지금 진행 중인 세일은 할인 상황판에서 마감 순으로 보세요", "fb_p": "모든 항목에 기간과 출처를 붙였어요."},
    "en": {"k": "ENDING FIRST", "all": "See every sale", "fb_k": "DEALS BOARD",
           "fb_h": "Every sale on now, sorted by end date, is on the deals board", "fb_p": "Every entry has its dates and a source."},
    "ja": {"k": "いちばん早く終わるセール・イベント", "all": "セールをすべて見る", "fb_k": "セール情報",
           "fb_h": "開催中のセールは、セール情報で締切が近い順に", "fb_p": "どの項目にも期間と出典をつけています。"},
    "zh-tw": {"k": "最快結束的特賣・活動", "all": "看全部特賣", "fb_k": "優惠看板",
              "fb_h": "進行中的特賣，在優惠看板依截止日排好了", "fb_p": "每一項都附上期間和來源。"},
    "zh-cn": {"k": "最快结束的特卖・活动", "all": "看全部特卖", "fb_k": "优惠看板",
              "fb_h": "进行中的特卖，在优惠看板按截止日排好了", "fb_p": "每一项都附上期间和来源。"},
}


def headline(lang, n=12):
    today, lu, du, L = seoul_today(), LEAD_UI[lang], DEAL_UI[lang], SITE["languages"][lang]
    pool = sorted([d for d in home_items(lang) if d.get("status") == "confirmed"],
                  key=lambda d: (d["end"], d["start"]))[:n]
    shown = next((d for d in pool if date.fromisoformat(d["start"]) <= today), None)
    deals_url = f'{L["prefix"]}/deals/'
    out = []
    for d in pool:
        t, src = d["text"][lang], d.get("source", {})
        left = (date.fromisoformat(d["end"]) - today).days
        dd = du["today"] if left <= 0 else f"D-{left}"
        src_html = (f' · <a href="{html.escape(src["url"])}" rel="noopener" target="_blank">{du["source"]}'
                    f'{" " + html.escape(src["date"]) if src.get("date") else ""}</a>') if src.get("url") else ""
        out.append(f'<article class="lead" data-start="{d["start"]}" data-end="{d["end"]}"{"" if d is shown else " hidden"}>'
                   f'<span class="kicker">{lu["k"]}</span>'
                   f'<h2>{inline(t["title"])} <span class="dday" data-today="{du["today"]}">{dd}</span></h2>'
                   f'<p class="first">{inline(t["note"])}</p>'
                   f'<p class="src">{deal_dates(d, lang)}{src_html} · <a href="{deals_url}">{lu["all"]}</a></p></article>')
    out.append(f'<article class="lead lead-fallback"{" hidden" if shown else ""}><span class="kicker">{lu["fb_k"]}</span>'
               f'<h2>{lu["fb_h"]}</h2><p class="first">{lu["fb_p"]}</p>'
               f'<p class="src"><a href="{deals_url}">{lu["all"]}</a></p></article>')
    return "".join(out)


CREDIT_UI = {"en": ("Photos", "modified"), "ko": ("사진", "일부 수정"), "ja": ("写真", "一部加工"),
             "zh-tw": ("照片", "經過修改"), "zh-cn": ("照片", "经过修改")}


def license_url(lic):
    m = re.match(r"CC (BY(?:-SA)?) (\d\.\d)", lic or "")
    if m:
        return f"https://creativecommons.org/licenses/{m.group(1).lower()}/{m.group(2)}/"
    if (lic or "").startswith("CC0"):
        return "https://creativecommons.org/publicdomain/zero/1.0/"
    return ""


def photo_credits(lang, pairs):
    """'Photos: <label> — author, licence (link), Wikimedia Commons (link) (modified)' in the page language,
    one entry per photo, paired with what it shows (review 2026-12-02)."""
    photos = {x["file"].split("/")[-1].rsplit(".", 1)[0]: x for x in json.loads((ROOT / "data" / "photos.json").read_text(encoding="utf-8"))}
    word, mod = CREDIT_UI[lang]
    out, seen = [], set()
    for key, label in pairs:
        p = photos.get(key)
        if not p or key in seen:
            continue
        seen.add(key)
        lu = license_url(p.get("license"))
        lic = f'<a href="{lu}" rel="noopener" target="_blank">{html.escape(p["license"])}</a>' if lu else html.escape(p.get("license", ""))
        src = f'<a href="{html.escape(p["source_url"])}" rel="noopener" target="_blank">{html.escape(p.get("source_site", "Wikimedia Commons"))}</a>'
        out.append(f'{html.escape(label)} — {html.escape(p["author"])}, {lic}, {src}' + (f" ({mod})" if p.get("modifications") else ""))
    return f'{word}: ' + " · ".join(out)


PEEK_UI = {
    "en": (["How many days", "Who with", "Which visit", "What you like", "Places a day"], ["Most of what you like", "Less travel", "Something new"], "5 questions → 3 plans to compare"),
    "ko": (["며칠", "누구와", "몇 번째", "끌리는 것", "하루 몇 곳"], ["관심 가득", "이동 짧게", "새로운 것도"], "질문 5개 → 일정 3개 비교"),
    "ja": (["何日", "誰と", "何回目", "やりたいこと", "1日何か所"], ["好きなこと多め", "移動少なめ", "新しいことも"], "質問5つ → 旅程3つを比較"),
    "zh-tw": (["待幾天", "跟誰去", "第幾次", "想做什麼", "一天幾個地方"], ["喜歡的最多", "少移動", "也來點新的"], "5個問題 → 比較3種行程"),
    "zh-cn": (["待几天", "跟谁去", "第几次", "想做什么", "一天几个地方"], ["喜欢的最多", "少移动", "也来点新的"], "5个问题 → 比较3种行程"),
}
PEEK_ICONS = ["ic-calendar-days", "ic-users", "ic-route", "ic-sparkles", "ic-map-pin"]
PEEK_PHOTOS = ["palace-1", "bukchon-1", "food-1"]


def plan_peek(lang):
    qs, plans, cap = PEEK_UI[lang]
    return ('<div class="peek"><p class="peek-cap">' + cap + '</p><ol class="peek-q">'
            + "".join(f'<li><i class="ic {ic}" aria-hidden="true"></i>{q}</li>' for ic, q in zip(PEEK_ICONS, qs)) + '</ol><ul class="peek-plans">'
            + "".join(f'<li><img src="/static/photo/{p}.webp" alt="" loading="eager" decoding="async"><span>{n}</span></li>' for p, n in zip(PEEK_PHOTOS, plans))
            + f'</ul><p class="peek-credit">{photo_credits(lang, list(zip(PEEK_PHOTOS, plans)))}</p></div>')


# Home first screen ("hub"): Korea travel guides, trip planner, name tool and shopping side by side, so all four are seen
# without scrolling on a PC; on a phone a 2x2 quick panel comes first. Owner 2026-12-02 [7eb4ec94#8641][7eb4ec94#8657][7eb4ec94#8660].
HUB_TILES = [("airport-to-seoul", "airport-1"), ("seoul-subway", "subway-1"), ("first-trip", "palace-1"),
             ("seoul-areas", "hongdae-1"), ("food", "food-1"), ("tax-refund", "oy-myeongdong-passport-sign")]
HUB_QUICK_PHOTO = {"guides": "palace-1", "plan": "palace-2", "shop": "myeongdong-1"}
HUB_UI = {
    "en": {"aria": "Start here", "guides": "Korea travel guides", "guides_s": "{n} guides", "plan_q": "Trip planner", "plan_s": "5 questions",
           "name_q": "Your name", "name_s": "Sound and meaning in Korean, Japanese, Chinese", "shop_q": "Shopping & sales", "shop_s": "Sale dates and deals",
           "all": "All {n} guides →", "plan_k": "Trip planner", "plan_f": "Answer 5 quick questions and compare 3 Seoul itineraries",
           "plan_c": "Make my Seoul plan →", "name_k": "Fun: your name",
           "name_f": "See your name in Korean, Japanese and Chinese, what it means and where it leads", "name_c": "Try your name →",
           "shop_all": "Deals board →",
           "tiles": ["Airport → Seoul", "Seoul subway", "First trip: 4 days", "Where to stay", "What to eat", "Tax refund"]},
    "ko": {"aria": "여기서 시작", "guides": "한국여행 가이드", "guides_s": "가이드 {n}개", "plan_q": "일정 짜기", "plan_s": "질문 5개",
           "name_q": "내 이름", "name_s": "한·일·중 소리와 뜻", "shop_q": "쇼핑·세일", "shop_s": "세일 일정과 할인",
           "all": "가이드 {n}개 전체 →", "plan_k": "여행 일정 짜기", "plan_f": "답하면 서울 일정 3개를 나란히 비교해요",
           "plan_c": "내 서울 일정 만들기 →", "name_k": "오락실: 내 이름",
           "name_f": "내 이름이 한국어·일본어·중국어로 어떻게 읽히고 무슨 뜻인지, 어디로 이어지는지", "name_c": "내 이름 넣어 보기 →",
           "shop_all": "할인 상황판 →",
           "tiles": ["공항 → 서울", "서울 지하철", "첫 서울 4일", "어느 동네에 묵을까", "뭘 먹을까", "택스리펀드"]},
    "ja": {"aria": "ここから", "guides": "韓国旅行ガイド", "guides_s": "ガイド{n}本", "plan_q": "旅程づくり", "plan_s": "質問5つ",
           "name_q": "名前で遊ぶ", "name_s": "韓・日・中の音と意味", "shop_q": "ショッピング・セール", "shop_s": "セール日程とお得情報",
           "all": "ガイド{n}本すべて →", "plan_k": "旅程づくり", "plan_f": "答えるだけでソウルの旅程を3つ比べられます",
           "plan_c": "わたしのソウル旅程をつくる →", "name_k": "遊び:名前",
           "name_f": "名前が韓国語・日本語・中国語でどう読まれ、どんな意味で、どこにつながるか", "name_c": "名前を入れてみる →",
           "shop_all": "セール情報 →",
           "tiles": ["空港 → ソウル", "ソウルの地下鉄", "初めてのソウル4日間", "どこに泊まる", "何を食べる", "免税(タックスリファンド)"]},
    "zh-tw": {"aria": "從這裡開始", "guides": "韓國旅遊指南", "guides_s": "{n} 篇指南", "plan_q": "排行程", "plan_s": "5 個問題",
              "name_q": "好玩：名字", "name_s": "韓日中的讀音與意思", "shop_q": "購物・特賣", "shop_s": "特賣日程與優惠",
              "all": "全部 {n} 篇指南 →", "plan_k": "排行程", "plan_f": "回答後就能比較3種首爾行程",
              "plan_c": "排我的首爾行程 →", "name_k": "好玩：名字",
              "name_f": "看你的名字用韓文、日文、中文怎麼唸、是什麼意思、會帶你去哪裡", "name_c": "輸入名字試試 →",
              "shop_all": "特賣看板 →",
              "tiles": ["機場 → 首爾", "首爾地鐵", "第一次首爾4天", "住哪一區", "吃什麼", "退稅"]},
    "zh-cn": {"aria": "从这里开始", "guides": "韩国旅游指南", "guides_s": "{n} 篇指南", "plan_q": "行程规划", "plan_s": "5 个问题",
              "name_q": "好玩：名字", "name_s": "韩日中的读音与意思", "shop_q": "购物・优惠", "shop_s": "特卖日程与优惠",
              "all": "全部 {n} 篇指南 →", "plan_k": "行程规划", "plan_f": "回答后就能比较3种首尔行程",
              "plan_c": "排我的首尔行程 →", "name_k": "好玩：名字",
              "name_f": "看你的名字用韩文、日文、中文怎么念、是什么意思、会带你去哪里", "name_c": "输入名字试试 →",
              "shop_all": "优惠看板 →",
              "tiles": ["机场 → 首尔", "首尔地铁", "第一次首尔4天", "住哪一区", "吃什么", "退税"]},
}


def hub(lang):
    u, L = HUB_UI[lang], SITE["languages"][lang]
    pre = L["prefix"]
    n = COUNTS.get(lang, {}).get("guides", 0)
    used = []

    def img(key, alt):
        used.append((key, alt))
        return f'<img src="/static/photo/{key}.webp" alt="{html.escape(alt)}" loading="eager" decoding="async">'

    def qbg(key, label=""):
        used.append((key, label))
        return f' style="background-image:linear-gradient(rgba(17,20,42,.15),rgba(17,20,42,.85)),url(/static/photo/{key}.webp)"'
    tiles = "".join(f'<li><a href="{url_for(lang, slug)}">{img(ph, label)}<span>{label}</span></a></li>'
                    for (slug, ph), label in zip(HUB_TILES, u["tiles"]) if (lang, slug) in PAGES)
    guides = (f'<section id="hub-guides" class="hub-guides" aria-labelledby="hub-guides-h"><div class="hub-h"><h2 id="hub-guides-h">{u["guides"]}</h2>'
              f'<a href="{pre}/guides/">{u["all"].format(n=n)}</a></div><ul class="hub-tiles">{tiles}</ul></section>')
    plan = (f'<a class="hub-card hub-plan" href="{pre}/plan/">{img("palace-2", u["plan_k"])}<span class="k">{u["plan_k"]}</span>'
            f'<strong>{u["plan_c"]}</strong><span class="f">{u["plan_f"]}</span></a>')
    name = (f'<a class="hub-card hub-name" href="{pre}/name/"><span class="glyph" aria-hidden="true">이름<br>名前 · 名字<br>Name</span>'
            f'<span class="k">{u["name_k"]}</span><strong>{u["name_c"]}</strong><span class="f">{u["name_f"]}</span></a>')
    # credits label each photo by the first place it appears: guide tiles and cards (seen on PC) before the phone-only quick panel
    quick = (f'<nav class="hub-quick" aria-label="{html.escape(u["aria"])}">'
             f'<a href="#hub-guides"{qbg(HUB_QUICK_PHOTO["guides"], u["guides"])}><b>{u["guides"]}</b><small>{u["guides_s"].format(n=n)}</small></a>'
             f'<a href="{pre}/plan/"{qbg(HUB_QUICK_PHOTO["plan"], u["plan_q"])}><b>{u["plan_q"]}</b><small>{u["plan_s"]}</small></a>'
             f'<a href="{pre}/name/" class="q-name"><b>{u["name_q"]}</b><small>{u["name_s"]}</small></a>'
             f'<a href="#hub-shop"{qbg(HUB_QUICK_PHOTO["shop"], u["shop_q"])}><b>{u["shop_q"]}</b><small>{u["shop_s"]}</small></a></nav>')
    shop = (f'<section id="hub-shop" class="hub-shop" aria-labelledby="hub-shop-h"><div class="hub-h"><h2 id="hub-shop-h">{u["shop_q"]}</h2>'
            f'<a href="{pre}/deals/">{u["shop_all"]}</a></div>{headline(lang)}{trending(lang)}</section>')
    credit = f'<p class="hub-credit">{photo_credits(lang, used)}</p>'
    return (f'<section class="hub" aria-label="{html.escape(u["aria"])}">{quick}<div class="hub-grid">{guides}'
            f'<div class="hub-side">{plan}{name}{shop}</div></div>{credit}</section>')


def trend_items():
    """data/trending.json: the main slot plus `more` entries, each {page, source_url, text{lang:{label,num,fact,source}}}."""
    main = {k: TREND.get(k) for k in ("page", "source_url", "text")}
    return [x for x in [main] + TREND.get("more", []) if x.get("page")]


def trending(lang, skip=0):
    """'Trending now' cards: one headline fact per trend page (data/trending.json), each linked to its page.
    More than one page (2026-12-01, owner: "숨겨놓을거면 뭐하러 넣었어. 홈에서 바로 갈 수있게 띄워")."""
    out = []
    for it in list(reversed(trend_items()))[skip:]:
        slug, t = it["page"], (it.get("text") or {}).get(lang)
        if not t or (lang, slug) not in PAGES:
            continue
        title = PAGES[(lang, slug)][0].get("title", slug)
        src = f'{DEAL_UI[lang]["source"]}{"：" if lang in ("zh-cn", "zh-tw") else ": "}{html.escape(t["source"])}'
        if it.get("source_url"):
            src = f'<a href="{html.escape(it["source_url"])}" rel="noopener" target="_blank">{src}</a>'
        out.append(f'<section class="trend-now" aria-label="{html.escape(t["label"])}"><p class="tn-k">{html.escape(t["label"])}</p>'
                   f'<a class="tn-go" href="{url_for(lang, slug)}"><span class="tn-num">{html.escape(t["num"])}'
                   + (f'<small class="tn-when">{html.escape(t["when"])}</small>' if t.get("when") else "") + '</span>'
                   f'<span class="tn-fact">{html.escape(t["fact"])}</span><strong class="tn-title">{inline(title)}&nbsp;→</strong></a>'
                   f'<p class="tn-src">{src}</p></section>')
    return "".join(out)


def codes_table(lang):
    hu, du = HOME_UI[lang], DEAL_UI[lang]
    rows = ""
    for d in sorted(home_items(lang), key=lambda d: d["end"]):
        for c in d.get("code", []):
            cn = c.get("note", {}).get(lang, "")
            rows += (f'<tr data-start="{d["start"]}" data-end="{d["end"]}"><td><code>{html.escape(c["value"])}</code></td>'
                     f'<td>{inline(d["text"][lang]["title"])}</td><td>{html.escape(cn)}</td>'
                     f'<td class="mono">{short_date(d["end"], lang)}</td><td>{stamp(d, lang)}</td>'
                     f'<td><button type="button" class="copy" data-code="{html.escape(c["value"])}" data-done="{du["copied"]}">{du["copy"]}</button></td></tr>')
    if not rows:
        return ""
    head = "".join(f"<th>{h}</th>" for h in hu["cols"]) + "<th></th>"
    return (f'<section class="sec"><div class="sec-h"><h2>{hu["codes_h"]}</h2><p>{hu["codes_p"]}</p></div>'
            f'<div class="table"><table class="codes"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></section>')


def dateline(lang):
    hu, t = HOME_UI[lang], seoul_today()
    wd = hu["wd"][t.weekday()]
    ds = {"ko": f"{t.year}. {t.month}. {t.day}. {wd}", "en": f"{wd} {t.day} {t.strftime('%b')} {t.year}",
          "ja": f"{t.year}年{t.month}月{t.day}日({wd})", "zh-tw": f"{t.year}年{t.month}月{t.day}日 週{wd}",
          "zh-cn": f"{t.year}年{t.month}月{t.day}日 周{wd}"}[lang]
    c = COUNTS.get(lang, {})
    # "count0" = the same line without the codes part: a row that says "0 public codes" is left out (audit 2026-12-01)
    count = hu["count" if c.get("codes", 0) else "count0"].format(d=c.get("deals", 0), c=c.get("codes", 0), g=c.get("guides", 0))
    # site.js recounts by the Seoul date, so a sale that ended after the last build drops out of the count
    ends = ",".join(f'{d["end"]}:{len(d.get("code", []))}' for d in live_items(lang))
    wd_all = "|".join(hu["wd"])
    fmt = {"ko": "{Y}. {M}. {D}. {W}", "en": "{W} {D} {Mon} {Y}", "ja": "{Y}年{M}月{D}日({W})", "zh-tw": "{Y}年{M}月{D}日 週{W}", "zh-cn": "{Y}年{M}月{D}日 周{W}"}[lang]
    ds = f'<span class="dl-date" data-fmt="{fmt}" data-wd="{wd_all}">{ds}</span>'
    return (f'<div class="dateline"><span>{ds} · <span id="seoul-now" data-label="{hu["seoul"]}" '
            f'data-phases="{"|".join(hu["phases"])}">{hu["seoul"]}</span></span>'
            f'<span class="dl-count" data-tpl="{html.escape(hu["count"])}" data-tpl0="{html.escape(hu["count0"])}" data-g="{c.get("guides", 0)}" data-ends="{ends}">{count}</span></div>')


SKY = """<svg class="sky" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><radialGradient id="sunG"><stop offset="0" stop-color="#c8402c" stop-opacity=".4"/><stop offset="1" stop-color="#c8402c" stop-opacity="0"/></radialGradient>
<radialGradient id="moonG"><stop offset="0" stop-color="#efe6d2" stop-opacity=".3"/><stop offset="1" stop-color="#efe6d2" stop-opacity="0"/></radialGradient>
<linearGradient id="peak" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2c3a50"/><stop offset="1" stop-color="#1b2140"/></linearGradient></defs>
<g id="sky-stars" fill="#f3ead8"></g>
<g id="sky-sun" style="display:none"><circle r="80" fill="url(#sunG)"/><circle r="20" fill="#d74a46" opacity=".9"/></g>
<g id="sky-moon" style="display:none"><circle r="70" fill="url(#moonG)"/><circle r="16" fill="#efe6d2" opacity=".9"/></g>
<path d="M0 420 L0 350 Q60 320 110 280 Q150 320 220 322 Q290 322 340 262 Q390 318 470 318 Q540 318 600 240 Q660 318 730 318 Q810 318 860 262 Q910 322 980 322 Q1050 322 1090 280 Q1140 320 1200 350 L1200 420Z" fill="url(#peak)" opacity=".8"/>
</svg>"""


# ---------- desktop layout (2026-11-26): table of contents + image/text pairs. Mobile CSS hides/ignores both ----------
TOC_LABEL = {"ko": "이 페이지", "en": "On this page", "ja": "このページ", "zh-tw": "本頁內容", "zh-cn": "本页内容"}
# Tempered tokens: one picture only. A plain `.*?` let a match run from an earlier picture across whole sections
# (2026-11-27: 40 wrappers held several h2/h3 sections and squeezed them into the left column on wide screens).
_FIG = r'(?:<figure class="(?:fig|tr-photo)[^"]*"[^>]*>(?:(?!</figure>).)*</figure>|<div class="tr-pair[^"]*">(?:(?!</div>).)*</div>)'


def desktop_pairs(body):
    """Wrap a picture and the text that explains it in <div class="sbs"> so wide screens can put them side by side.
    The wrapper has no box of its own, so phones render exactly as before."""
    sbs = lambda m: f'<div class="sbs">{m.group(1)}\n{m.group(2)}</div>'
    # top of a transit guide: hero photo + the four key facts side by side, so both fit the first wide screen
    body = re.sub(r'(<figure class="tr-hero[^"]*">.*?</figure>)\n(<ul class="tr-facts">.*?</ul>)',
                  lambda m: f'<div class="lead2">{m.group(1)}\n{m.group(2)}</div>', body, count=1, flags=re.S)
    body = re.sub(rf'({_FIG})\n(<ol class="steps">.*?</ol>)', sbs, body, flags=re.S)
    body = re.sub(rf'(?<=</h3>\n)({_FIG})\n(<p>.*?</p>)',
                  lambda m: sbs(m) if '-step"' in body[:m.start()].rsplit("<h3", 1)[-1][:40] else m.group(0), body, flags=re.S)
    body = re.sub(rf'(<figure class="fig"[^>]*>(?:(?!</figure>).)*?-shot-.*?</figure>)\n(<ul class="eac-facts eac-wide">.*?</ul>)', sbs, body, flags=re.S)
    return body


def toc(lang, body):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body, flags=re.S)
    if len(hs) < 3:
        return ""
    lis = "".join(f'<li><a href="#{hid}">{re.sub(r"<[^>]+>", "", t)}</a></li>' for hid, t in hs)
    return f'<nav class="toc" aria-label="{TOC_LABEL[lang]}"><p class="toc-h">{TOC_LABEL[lang]}</p><ol>{lis}</ol></nav>'


# ---------- layout ----------
def og_image(lang, slug, body_html):
    """og:image for pages listed in data/og.json: a 1200x630 crop of a photo the page already shows (with its credit).
    Alt text = that photo's alt on the page, so it is in the page language.
    Unlisted pages get the site default card static/og/default.jpg (data/og.json "default", owner picked B [7eb4ec94#3028])."""
    c = OG.get(slug)
    if not c:
        d = OG_DEFAULT
        if not (ROOT / d["card"]).exists():
            raise SystemExit(f'data/og.json default: {d["card"]} missing')
        return (f'\n<meta property="og:image" content="{BASE}/{d["card"]}"><meta property="og:image:type" content="image/jpeg">'
                f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                f'<meta property="og:image:alt" content="{html.escape(d["alt"][lang])}"><meta name="twitter:card" content="summary_large_image">')
    card = ROOT / "static/og" / f"{slug}.jpg"
    if not card.exists():
        raise SystemExit(f"data/og.json: static/og/{slug}.jpg missing (run python3 tools/og_cards.py)")
    tag = re.search(rf'<img[^>]*src="/{re.escape(c["photo"])}"[^>]*>', body_html)
    if not tag:
        raise SystemExit(f"data/og.json [{lang}/{slug}]: {c['photo']} is not shown on the page, so it is not credited there")
    alt = re.search(r'alt="([^"]*)"', tag.group(0))
    alt = html.unescape(alt.group(1)) if alt else ""
    return (f'\n<meta property="og:image" content="{BASE}/static/og/{slug}.jpg"><meta property="og:image:type" content="image/jpeg">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{html.escape(alt)}"><meta name="twitter:card" content="summary_large_image">')


def json_ld(lang, meta, path, title, desc, canonical, crumbs):
    """Structured data (owner goal 2026-12-01 [7eb4ec94#7115]: search visitors). Only facts the page already shows:
    site name, page title/description, the date shown on the page, the breadcrumb links shown on the page.
    No ratings, no FAQ, no person author. Not on the 404 page (noindex)."""
    if meta.get("noindex"):
        return ""
    L = SITE["languages"][lang]
    org = {"@type": "Organization", "name": "Nadri", "url": f"{BASE}/", "logo": f"{BASE}/static/nadri-mark.svg"}
    slug = path.strip("/").split("/")[-1]
    if meta.get("home"):
        items = [{"@type": "WebSite", "name": "Nadri", "url": f"{BASE}/", "inLanguage": L["hreflang"], "publisher": org}]
    else:
        kind = {"guides": "CollectionPage", "shopping": "CollectionPage", "about": "AboutPage"}.get(
            slug, "WebPage" if slug in {"privacy", "reuse", "disclosure", "updates", "name", "plan"} else "Article")
        node = {"@type": kind, "name" if kind != "Article" else "headline": title, "description": desc,
                "inLanguage": L["hreflang"], "url": canonical}
        if kind == "Article":
            node.update({"mainEntityOfPage": canonical, "author": org, "publisher": org})
        if meta.get("updated") and meta.get("byline") != "no" and not meta.get("_board"):
            node["dateModified"] = str(meta["updated"])
        items = [node]
        if crumbs:  # only where the page shows a breadcrumb
            trail = [{"@type": "ListItem", "position": 1, "name": "Nadri", "item": f"{BASE}{L['prefix']}/"}]
            for name, url in crumbs:
                trail.append({"@type": "ListItem", "position": len(trail) + 1, "name": name, "item": url})
            trail.append({"@type": "ListItem", "position": len(trail) + 1, "name": title, "item": canonical})
            items.append({"@type": "BreadcrumbList", "itemListElement": trail})
    data = {"@context": "https://schema.org", "@graph": items}
    return '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"

# ---------- display ads ----------
# Owner [7eb4ec94#10191] (start), rule n=3 [7eb4ec94#10645] (was n=2 [7eb4ec94#7037]) = principles doc line 232: no
# pop-up or full-screen ads, only ads that do not cover the text, at most 3 per page (an early one after the opening
# section, owner [7eb4ec94#10636], then middle and end), one per screen (1,700 visible characters between neighbours;
# met on screens up to 1440px tall when measured 2026-12-12); crisis/emergency pages get none
# (strategy doc line 416). Pages with little of their own text (tools, lists, notices) get none either: AdSense
# does not allow ads on screens without publisher content. Label "광고"/"Advertisements" is allowed by AdSense policy.
AD = SITE.get("adsense", {})
AD_MIN_TEXT = 800    # visible characters a page needs before it carries even one ad
AD_GAP_TEXT = 1700   # visible characters between two neighbouring ads (text, not pixels: a very tall screen can still show two)
AD_EARLY_TEXT = 300  # visible characters of the page's own text above the early ad (content first, never an ad on top)


def _visible_len(h):
    # text a reader sees without opening anything: folded <details> (sources, extra steps) count as their <summary> only
    h = re.sub(r"<details\b[^>]*>\s*(<summary\b.*?</summary>)?.*?</details>", lambda m: m.group(1) or "", h, flags=re.S)
    return len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip())


def ad_unit(lang):
    label = html.escape(AD["label"][lang])
    return (f'<aside class="ad" aria-label="{label}"><p class="ad-label">{label}</p>'
            f'<ins class="adsbygoogle" style="display:block" data-ad-client="{AD["client"]}" data-ad-slot="{AD["slot"]}" '
            f'data-ad-format="auto" data-full-width-responsive="true"></ins>'
            f'<script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script></aside>')


AD_CLEAR_TEXT = 120  # visible characters an ad keeps from any link, button or opener above it (AdSense 1346295). Below
# it, the section heading the ad sits on stands between the ad and the section's first link, so that link may come
# right after the heading (owner [7eb4ec94#10685]; measured 204px from the ad on PC and phone, 2026-12-13). A heading
# that is itself a link or holds a button does not count.
CLICK_OPEN = re.compile(r"<a\b|<button\b|<summary\b|<details\b|<input\b|<select\b|<label\b")
CLICK_END = re.compile(r"</a>|</button>|</summary>|</details>|<input\b[^>]*>|</select>|</label>")


def _clear_before(h):
    """Visible characters between the last clickable thing in `h` and its end (a closed <details> counts as
    clickable: its summary is the button)."""
    last = None
    for last in CLICK_END.finditer(h):
        pass
    # A side-by-side layout block (<div>, e.g. a picture beside key facts) right above the ad: its columns end at
    # the same height, so a link anywhere in it (a picture credit) sits right above the ad on screen whatever text
    # follows it in the source. Measured 56px on /ko/shopping-streets/ (2026-12-13).
    tail = h.rstrip()
    # The key-facts cards at the top of a guide (ul.tr-facts) are kept clear of ads like a button row: owner's two
    # options both kept ads off "shortcut buttons and summary cards" (2026-12-13, [7eb4ec94#10645]).
    if re.search(r'<ul class="tr-facts[^"]*">(?:(?!<ul\b).)*?</ul>$', tail, flags=re.S):
        return 0
    if last and tail.endswith("</div>"):
        depth, i = 0, len(tail)
        for m in reversed(list(re.finditer(r"<div\b|</div>", tail))):
            depth += 1 if m.group(0) == "</div>" else -1
            if depth == 0:
                i = m.start()
                break
        if last.start() >= i:
            return 0
    return _visible_len(h[last.end():] if last else h)


def place_ads(lang, meta, slug, body):
    """Return (body with ads, head script). No slot, home, not-found, listed or short pages: unchanged."""
    if (not AD.get("slot") or meta.get("home") or meta.get("noindex") == "yes" or meta.get("ads") == "no"
            or slug in AD.get("off", []) or _visible_len(body) < AD_MIN_TEXT):
        return body, ""
    total = _visible_len(body)
    spots = []  # (position, visible characters before it) of top-level h2s with nothing clickable right around
    for m in re.finditer(r"<h2\b.*?</h2>", body, flags=re.S):
        before = body[:m.start()]
        # only between top-level sections: never inside a folded <details> or a layout <div>
        if before.count("<details") != before.count("</details>") or before.count("<div") != before.count("</div>"):
            continue
        if _clear_before(before) < AD_CLEAR_TEXT or CLICK_OPEN.search(m.group(0)):
            continue  # a link or button right above the ad, or inside the heading under it, invites accidental clicks
        spots.append((m.start(), _visible_len(before)))
    # 1) early: the first section break with at least AD_EARLY_TEXT of the page's own text above it.
    early = next((sp for sp in spots if sp[1] >= AD_EARLY_TEXT), None)
    if not early:
        return body, ""
    # 2) end: the last section break at least AD_GAP_TEXT after the early ad. It also sits between sections, never
    # after the page's end: pages end on sources (a list of links under a "Sources" heading, AdSense 1346295
    # misleading headings) and the report box with its button follows.
    late = [sp for sp in spots if sp[1] >= early[1] + AD_GAP_TEXT]
    end = late[-1] if late else None
    # 3) middle: AD_GAP_TEXT away from both, as close as possible to halfway between them.
    mids = [sp for sp in spots if end and sp[1] >= early[1] + AD_GAP_TEXT and end[1] - sp[1] >= AD_GAP_TEXT]
    mid = min(mids, key=lambda sp: abs(sp[1] - (early[1] + end[1]) / 2)) if mids else None
    unit = ad_unit(lang)
    for pos, _ in sorted([sp for sp in (early, mid, end) if sp], reverse=True):
        body = body[:pos] + unit + "\n" + body[pos:]
    if unit not in body:
        return body, ""
    head = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={AD["client"]}" '
            'crossorigin="anonymous"></script>')
    return body, head


# Byline words that `verified_note:` replaces (must match data/site.json ui.byline and ui.byline_pending exactly once).
VERIFIED_DEFAULT = {"ko": "공식 정보로", "en": "official sources", "ja": "公式情報で", "zh-tw": "依官方資料", "zh-cn": "依官方资料"}


BOARD_MARK = '<p class="deals-checked">'  # written by deals_board(); marks a page whose dates are per entry


def page(lang, meta, body_html, path, alternates):
    ui, L = SITE["ui"][lang], SITE["languages"][lang]
    if BOARD_MARK in body_html:
        meta = dict(meta, _board=True)
    title = meta.get("title", "Nadri")
    # seo_title / seo_description: shorter text for the browser tab and search results only (the page h1 and
    # the visible description stay as written). Added 2026-12-02 for titles over 65 and descriptions over 160 characters.
    stitle = meta.get("seo_title", title)
    full_title = stitle if meta.get("home") else f"{stitle} | Nadri"
    desc = meta.get("seo_description", meta.get("description", ui["tagline"]))
    canonical = f"{BASE}{path}"
    nav = "".join(f'<a href="{L["prefix"]}{href}">{label}</a>' for href, label in ui["nav"])
    langs = "".join(
        f'<a href="{alternates[l]}" hreflang="{SITE["languages"][l]["hreflang"]}"'
        f'{CURRENT if l == lang else ""}>{SITE["languages"][l]["name"]}</a>'
        for l in SITE["languages"] if l in alternates)
    hreflang = "".join(f'<link rel="alternate" hreflang="{SITE["languages"][l]["hreflang"]}" href="{BASE}{u}">'
                       for l, u in alternates.items())
    if "en" in alternates:
        hreflang += f'<link rel="alternate" hreflang="x-default" href="{BASE}{alternates["en"]}">'
    # Not-found pages (noindex): no canonical or hreflang, and ask search engines not to index them;
    # their language menu still links to each language's home (alternates).
    noindex = meta.get("noindex") == "yes"
    head_links = "" if noindex else f'<link rel="canonical" href="{canonical}">{hreflang}'
    head_extra = "".join(SITE.get("head_meta", []))
    token = SITE.get("analytics", {}).get("cloudflare_token")
    if token:  # Cloudflare Web Analytics: no cookies, no personal data (see privacy page)
        head_extra += ("<script defer src='https://static.cloudflareinsights.com/beacon.min.js' "
                       f"data-cf-beacon='{{\"token\": \"{html.escape(token)}\"}}'></script>")
    if meta.get("disclosure") == "yes":
        body_html = f'<p class="disclosure">{ui["disclosure_inline"]}</p>' + body_html
    # Affiliate scripts load only after cookie consent (owner 2026-11-26 [7eb4ec94#2018]); see static/consent.js.
    defer = list(SITE.get("defer_scripts", {}).get("all", []))
    if meta.get("disclosure") == "yes":
        defer += SITE.get("defer_scripts", {}).get("disclosure", [])
    skim = (f'<span id="nadri-consent-cfg" hidden data-text="{html.escape(ui["consent_text"])}" data-accept="{html.escape(ui["consent_accept"])}" '
            f'data-reject="{html.escape(ui["consent_reject"])}" data-more="{html.escape(ui["consent_more"])}" data-privacy="{L["prefix"]}/privacy/"></span>'
            f'<script>window.NADRI_DEFER={json.dumps(defer)};</script><script src="/static/consent.js" defer></script>')
    # The consent box and its script only on pages that load an affiliate script (owner [7eb4ec94#8227]: cookie
    # recommendation = ask only where affiliate links/scripts are). The privacy page keeps the script for its
    # "change your cookie choice" link (#consent-reset), without opening the box by itself.
    if not defer and "#consent-reset" not in body_html:
        skim = ""
    byline = ""
    if not meta.get("home") and meta.get("updated") and meta.get("byline") != "no":
        # "approved by an editor" only when the owner approved this version: `approved:` date >= `updated:` date.
        # Anyone who edits a page after approval removes `approved:` (see drafts/BRIEF-access.md).
        key = "byline" if meta.get("approved") and meta["approved"] >= meta["updated"] else "byline_pending"
        # A page holding the deals board (audit 2026-12-01): entries carry their own source dates and there is no record
        # of one day when the whole board was re-checked, so the byline names no page-wide date.
        if BOARD_MARK in body_html:
            key += "_nodate"
        text = ui[key].format(date=meta["updated"])
        if meta.get("verified_note"):
            # A page checked mostly against news reports says so: `verified_note:` replaces the words for
            # "official sources" in the byline (Christmas page, owner decision 3(가) [7eb4ec94#7351]).
            old = VERIFIED_DEFAULT[lang]
            if text.count(old) != 1:
                raise SystemExit(f"verified_note [{lang}{path}]: '{old}' not found once in the byline")
            text = text.replace(old, html.escape(meta["verified_note"], quote=False))
        byline = f'<p class="byline">{text}</p>'
    lede = f'<p class="lede">{inline(meta["lede"])}</p>' if meta.get("lede") else ""
    # Shopping pages sit under the Shopping menu, not under "Guides › Korea travel guides".
    slug = path.strip("/").split("/")[-1]
    shop_slugs = set(next(g for g, _ in GUIDE_GROUPS if "daiso" in g)) | {"winter-light-puffer"} | {it["page"] for it in trend_items()}
    crumbs = []
    if not meta.get("section"):
        crumb = ""
    elif slug in shop_slugs and (lang, "shopping") in PAGES:  # a language still being built (zh-cn) has no /shopping/ yet
        crumb = f'<p class="crumb"><a href="{L["prefix"]}/shopping/">{dict(ui["nav"])["/shopping/"]}</a></p>'
        crumbs = [(dict(ui["nav"])["/shopping/"], f'{BASE}{L["prefix"]}/shopping/')]
    else:
        crumb = f'<p class="crumb"><a href="{L["prefix"]}/guides/">{ui["crumb_guides"]}</a> › <a href="{L["prefix"]}/guides/">{ui["crumb_country"]}</a></p>'
        crumbs = [(ui["crumb_guides"], f'{BASE}{L["prefix"]}/guides/')]
    header_block = "" if meta.get("home") else f"<header class=\"page-head{' tool-head' if meta.get('tool') else ''}\">{crumb}<h1>{inline(title)}</h1>{lede}{byline}</header>"
    side = "" if meta.get("home") else toc(lang, body_html)
    if not meta.get("home"):
        body_html = desktop_pairs(body_html)
    # Load the body's first picture at once when it is likely on screen at load (largest-content paint;
    # search-visitor goal [7eb4ec94#7115]): only the very first <img>, only if it is lazy, the page has no
    # fetchpriority picture yet, it is not inside a folded <details>, and at most one h2 comes before it.
    m = re.search(r"<img\b[^>]*>", body_html)
    if m and 'loading="lazy"' in m.group(0) and "fetchpriority" not in body_html:
        before = body_html[:m.start()]
        if before.count("<details") == before.count("</details>") and before.count("<h2") <= 1:
            body_html = body_html[:m.start()] + m.group(0).replace(' loading="lazy"', ' fetchpriority="high"', 1) + body_html[m.end():]
    body_html, ad_head = place_ads(lang, meta, slug, body_html)
    head_extra += ad_head
    return f"""<!doctype html>
<html lang="{L['hreflang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="google-site-verification" content="Fcgkwj8PVnjHdH-Db1owHvGOBt33_rLyHxFxVR01VsE">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="{'noindex' if noindex else 'max-image-preview:large'}">
{head_links}{json_ld(lang, meta, path, title, desc, canonical, crumbs)}
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:site_name" content="Nadri">{og_image(lang, path.strip("/").split("/")[-1], body_html)}
<link rel="icon" href="/static/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/static/fonts.css"><link rel="stylesheet" href="/static/style.css">{head_extra}
</head>
<body class="lang-{lang}{' home' if meta.get('home') else ''}{' s-' + meta['section'] if meta.get('section') else ''} p-{slug or 'home'}">
<a class="skip" href="#main">{ui['skip']}</a>
<header class="site-head{' mast' if meta.get('home') else ''}">
  {SKY}
  <div class="wrap">
    {dateline(lang)}
    <div class="brand-row">
      <a class="brand" href="{L['prefix']}/" aria-label="{html.escape(ui.get('brand_label', 'Nadri home'))}"><img src="/static/nadri-mark-light.svg" alt="" width="44" height="44"><{'h1' if meta.get('home') else 'span'} class="wordmark">Nadri</{'h1' if meta.get('home') else 'span'}></a><span class="catch">{html.escape(ui['catch'])}</span>
    </div>
    <div class="nav-row">
      <nav class="main-nav" aria-label="{ui['nav_label']}">{nav}</nav>
      <nav class="langs" aria-label="{ui['lang_label']}">{langs}</nav>
    </div>
  </div>
</header>
<main id="main" class="wrap{' has-toc' if side else ''}">
{header_block}{side}
{('<div class="home-body">' + body_html + '</div>') if meta.get('home') else ('<article class="body">' + body_html + '</article>')}
{report_box(lang, meta, path)}
</main>
<footer class="site-foot wrap">
  <p class="foot-brand"><strong>Nadri</strong> {ui['tagline']}</p>
  <p class="foot-links">{''.join(f'<a href="{L["prefix"]}{h}">{t}</a>' for h, t in ui['foot'])}</p>
  <p class="foot-small">{ui['foot_note']}</p>
</footer>
<script src="/static/site.js" defer></script><script src="/static/feedback.js" defer></script>
{skim}</body>
</html>
"""


# Turnstile site key: public value from the Cloudflare dashboard (data/site.json turnstile_sitekey).
# NADRI_TS_SITEKEY overrides it for local tests only (Cloudflare's always-pass test key 1x00000000000000000000AA).
TS_KEY = os.environ.get("NADRI_TS_SITEKEY") or SITE.get("turnstile_sitekey", "")
TS_LANG = {"en": "en", "ko": "ko", "ja": "ja", "zh-tw": "zh-TW", "zh-cn": "zh-CN"}


def updates_link(lang):
    """The updates log link, only where that language has an updates page (a language still being built may not)."""
    if (lang, "updates") not in PAGES:
        return ""
    return f'<a class="report-log" href="{SITE["languages"][lang]["prefix"]}/updates/">{SITE["ui"][lang]["updates"]}</a>'


def report_box(lang, meta, path):
    """Every page ends with 'anything wrong or missing?' and a short form (owner 2026-11-28 [7eb4ec94#4841] [7eb4ec94#4885]:
    "입력칸이 열리면 최소한의 양식을 만들어서 같이 띄우는걸로하자"; form = kind + details, chosen in the question window).
    Sends to functions/api/feedback.js (Turnstile check -> private repository gibyeol/nadri-feedback), owner [7eb4ec94#4932].
    Without a site key (data/site.json turnstile_sitekey) the old email button is shown instead, so no report is lost."""
    from urllib.parse import quote
    ui = SITE["ui"][lang]
    if "fb_title" not in ui:
        return ""
    date = ""
    if not meta.get("home") and meta.get("updated") and meta.get("report") != "no" and not meta.get("_board"):
        date = f'<p>{ui["fb_date"].format(date=meta["updated"])}</p>'
    mail = f"mailto:{SITE['contact_email']}?subject=" + quote(ui["report_subject"] + ": " + meta.get("title", ""))
    if not TS_KEY:  # form not connected yet (no Turnstile site key): keep the email button so no report is lost
        return (f'<aside class="report" aria-labelledby="report-h"><h2 id="report-h">{ui["fb_title"]}</h2>{date}'
                f'<p><a class="report-btn" href="{html.escape(mail + "&body=" + quote(ui["report_mail"].format(url=SITE["base_url"] + path)))}">{ui["report_cta"]}</a> '
                f'{updates_link(lang)}</p></aside>')
    kinds = "".join(f'<label class="fb-kind"><input type="radio" name="kind" value="{k}" required> {ui["fb_kinds"][n]}</label>'
                    for n, k in enumerate(("wrong", "missing", "other")))
    return (f'<aside class="report" aria-labelledby="report-h"><h2 id="report-h">{ui["fb_title"]}</h2>{date}'
            f'<details class="fb"><summary class="report-btn">{ui["fb_open"]}</summary>'
            f'<form class="fb-form" data-page="{html.escape(path)}" data-lang="{lang}" data-tslang="{TS_LANG.get(lang, "auto")}" '
            f'data-key="{html.escape(TS_KEY)}" data-sending="{html.escape(ui["fb_sending"])}" data-ok="{html.escape(ui["fb_ok"])}" '
            f'data-fail="{html.escape(ui["fb_fail"])}" data-check="{html.escape(ui["fb_check"])}" data-mail="{html.escape(mail)}" '
            f'data-mailtext="{html.escape(ui["fb_mail"])}" data-url="{html.escape(SITE["base_url"] + path)}" onsubmit="return false">'
            f'<fieldset><legend>{ui["fb_kind"]}</legend>{kinds}</fieldset>'
            f'<label class="fb-body">{ui["fb_body"]}<textarea name="body" rows="3" maxlength="2000" required '
            f'placeholder="{html.escape(ui["fb_ph"])}"></textarea></label>'
            f'<p class="fb-note">{ui["fb_note"]}</p><div class="fb-ts"></div><button type="submit" class="report-btn">{ui["fb_send"]}</button>'
            f'<p class="fb-status" role="status" aria-live="polite"></p></form></details>'
            f'<p>{updates_link(lang)}</p></aside>')


def url_for(lang, slug):
    pre = SITE["languages"][lang]["prefix"]
    return f"{pre}/" if slug == "index" else f"{pre}/{slug}/"


def build():
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "static", DIST / "static")
    pages = {}
    for lang in SITE["languages"]:
        for f in sorted((ROOT / "content" / lang).glob("*.md")):
            meta, body = parse(f)
            pages[(lang, f.stem)] = (meta, body)
    PAGES.update(pages)
    # Rule: every shared page exists in every language. A page written for one audience only
    # says so with `only: <lang>` and is exempt.
    only = {s: m["only"] for (l, s), (m, _) in pages.items() if m.get("only")}
    bad = sorted(f"content/{l}/{s}.md (only: {only[s]})" for (l, s) in pages if s in only and l != only[s])
    if bad:
        raise SystemExit("Page marked `only:` for another language:\n  " + "\n  ".join(bad))
    slugs = {s for _, s in pages if s not in only}
    # A language marked "partial": true in data/site.json (zh-cn, 2026-12-01) is still being built: it publishes only the
    # pages it has, and the language menu / hreflang of other pages list it only where that page exists.
    full = [l for l in SITE["languages"] if not SITE["languages"][l].get("partial")]
    missing = sorted(f"content/{l}/{s}.md" for l in full for s in slugs if (l, s) not in pages)
    if missing:
        raise SystemExit("Missing translations (every shared page must exist in every language):\n  " + "\n  ".join(missing))
    # The trending slot quotes its trend page word for word: fail the build if a fact is not on that page.
    for it in trend_items():
        for lang, t in it["text"].items():
            if (lang, it["page"]) not in pages:
                raise SystemExit(f"data/trending.json: content/{lang}/{it['page']}.md does not exist")
            body = pages[(lang, it["page"])][1]
            gone = [k for k in ("num", "fact", "source", "when") if k in t and t[k] not in body]
            if gone:
                raise SystemExit(f"data/trending.json [{lang}] {gone}: not found word for word in content/{lang}/{it['page']}.md")
    for lang in SITE["languages"]:
        items = live_items(lang)
        COUNTS[lang] = {"deals": len(items), "codes": sum(len(d.get("code", [])) for d in items),
                        "guides": sum(1 for (l, _), (m, _b) in pages.items() if l == lang and m.get("section"))}
    urls = []
    for (lang, slug), (meta, body) in pages.items():
        alternates = {l: url_for(l, slug) for l in SITE["languages"] if (l, slug) in pages}
        path = url_for(lang, slug)
        out = DIST / path.strip("/") / "index.html" if path != "/" else DIST / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, meta, autolink(md(body, lang)), path, alternates), encoding="utf-8")
        if meta.get("noindex") != "yes":
            urls.append((path, max(meta.get("updated", ""), meta.get("modified", ""))))  # modified = last content change (sitemap only); updated = official-source check date shown on the page
    sm = "".join(f"<url><loc>{BASE}{u}</loc>{f'<lastmod>{d}</lastmod>' if d else ''}</url>" for u, d in urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>',
        encoding="utf-8")
    # AI training crawlers are asked to stay out; search and AI-search crawlers stay allowed (ops/content-protection.md, 2026-11-25)
    train = ["GPTBot", "CCBot", "Google-Extended", "anthropic-ai", "ClaudeBot", "Bytespider", "Applebot-Extended", "meta-externalagent", "cohere-training-data-crawler", "Diffbot", "omgili"]
    blocked = "".join(f"User-agent: {b}\nDisallow: /\n\n" for b in train)
    extra = "".join(f"\n{x}\n" for x in SITE.get("robots_extra", []))  # search-console ownership lines that must sit at the end of robots.txt (Daum webmaster tool PIN, 2026-12-01)
    (DIST / "robots.txt").write_text(f"{blocked}User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n{extra}", encoding="utf-8")
    if AD.get("client"):  # ads.txt at the site root: AdSense help 12171612 format, "google.com, pub-…, DIRECT, f08c47fec0942fa0"
        (DIST / "ads.txt").write_text(f'google.com, {AD["client"].replace("ca-pub-", "pub-")}, DIRECT, f08c47fec0942fa0\n', encoding="utf-8")
    if SITE.get("indexnow_key"):  # IndexNow ownership file at the site root (indexnow.org/documentation, Option 1; tools/indexnow.py)
        k = SITE["indexnow_key"]
        (DIST / f"{k}.txt").write_text(k, encoding="utf-8")
    # Only /api/* runs the feedback Function; every page and file stays a free static request
    # (developers.cloudflare.com/pages/functions/routing "Functions invocation routes", read 2026-11-28).
    (DIST / "_routes.json").write_text(json.dumps({"version": 1, "include": ["/api/*"], "exclude": []}) + "\n", encoding="utf-8")
    # Not-found page in every language (audit 2026-12-01): /404.html (en) and /<lang>/404.html. The host serves the
    # closest 404.html up the folder tree; if it serves only the root one, its script below loads the page for the
    # language in the address (/ko/..., /ja/..., /zh-tw/..., /zh-cn/...).
    homes = {l: url_for(l, "index") for l in SITE["languages"]}
    nf_switch = ("<script>(function(){var m=location.pathname.match(/^\\/(" + "|".join(re.escape(SITE["languages"][l]["prefix"].strip("/"))
                 for l in SITE["languages"] if SITE["languages"][l]["prefix"]) + ")\\//);if(!m||document.documentElement.lang!=='en')return;"
                 "fetch('/'+m[1]+'/404.html').then(function(r){return r.ok?r.text():null}).then(function(t){if(t){document.open();document.write(t);document.close();}})})();</script>")
    for lang in SITE["languages"]:
        ui = SITE["ui"][lang]
        pre = SITE["languages"][lang]["prefix"]
        out = DIST / pre.strip("/") / "404.html" if pre else DIST / "404.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        body = f'<p>{ui["nf_body"]}</p>' + (nf_switch if not pre else "")
        out.write_text(page(lang, {"title": ui["nf_title"], "noindex": "yes"}, body, f"{pre}/404", homes), encoding="utf-8")
    bust_asset_cache()
    print(f"built {len(pages)} pages -> {DIST}")


def bust_asset_cache():
    """Add ?v=<content hash> to every /static/*.css|js reference in the built HTML.
    Browsers keep /static files for hours (cache-control max-age=14400), so a page published with
    new markup could show with the old stylesheet (2026-12-02 home broke for returning visitors).
    The hash changes only when the file changes, so unchanged files stay cached."""
    import hashlib
    pat = re.compile(r'((?:src|href)=")(/static/[^"?#]+\.(?:css|js))(?:\?v=[^"#]*)?(")')
    memo = {}

    def ver(path):
        if path not in memo:
            f = ROOT / path.lstrip("/")
            memo[path] = hashlib.sha256(f.read_bytes()).hexdigest()[:10] if f.is_file() else None
        return memo[path]

    def sub(m):
        v = ver(m.group(2))
        return f"{m.group(1)}{m.group(2)}?v={v}{m.group(3)}" if v else m.group(0)

    for html_file in DIST.rglob("*.html"):
        t = html_file.read_text(encoding="utf-8")
        n = pat.sub(sub, t)
        if n != t:
            html_file.write_text(n, encoding="utf-8")


if __name__ == "__main__":
    build()
