#!/usr/bin/env python3
"""Traditional Chinese (zh-tw) punctuation: half-width , : ; ? ! ( ) next to Chinese characters -> full-width ，：；？！（）.

Why (site audit 2026-12-01): zh-tw pages used half-width marks ("首爾到釜山:外國旅客怎麼訂KTX,加上…") while the
zh-cn pages already use full-width ones, so the zh-tw text read like machine output.

What it changes (only zh-tw text):
  content/zh-tw/*.md          page text (front matter values and body)
  data/**/*.json              string values under a "zh-tw" key (site.json ui.zh-tw, deals.json text.zh-tw, ...)
What it never touches: URLs, markdown link targets "](...)", HTML tags and attributes, shortcode heads "{{fig:name|",
inline code, placeholders such as {date}, front matter keys ("title:"), numbers ("1,550", "11:30"), marks between
Latin letters/digits only ("Ticket(s)", "A:B").

Rules
  , ; ? !  -> full-width when the character before or after (spaces skipped) is Chinese.
  :        -> the same, but never between two digits.
  ( )      -> a pair becomes （） when the character before "(" or after ")" is Chinese, or the text inside has Chinese.
  Spaces that touch a mark made full-width are removed ("價格 (含稅) 是" -> "價格（含稅）是").

Usage
  python3 tools/zhtw_punct.py            dry run: counts per file and sample changes, writes nothing
  python3 tools/zhtw_punct.py --write    apply
  python3 tools/zhtw_punct.py --diff N   show N sample changes per file (default 3)
Run python3 build.py afterwards: data/trending.json facts must still match their pages word for word.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HAN = (r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\u3000-\u303f\uff00-\uffef\u2e80-\u2eff\u31c0-\u31ef\u3040-\u30ff"  # Chinese, kana, CJK marks
       r"\uac00-\ud7af\u1100-\u11ff\u3130-\u318f")  # Hangul (Korean words quoted in zh-tw text)
IS_HAN = re.compile(f"[{HAN}]")
FULL = {",": "，", ":": "：", ";": "；", "?": "？", "!": "！", "(": "（", ")": "）"}

# Protected spans, replaced by placeholders before converting.
PROTECT = re.compile(
    r"https?://[^\s)\]\"'<>]+"            # bare URLs
    r"|\]\([^)\s]*\)"                      # markdown link target ](...)
    r"|<[^>\n]+>"                          # HTML tags with their attributes
    r"|\{\{\w+(?::[\w-]+)?\|?"             # shortcode head {{fig:name|
    r"|\}\}"
    r"|`[^`\n]+`"                          # inline code
    r"|\{[A-Za-z_][\w]*\}"                 # placeholders {date} {n}
    r"|\w[\w.+-]*@[\w-]+\.[\w.]+"          # e-mail addresses
)


def _han(c):
    return bool(c) and bool(IS_HAN.match(c))


def convert(text):
    """Return (new_text, number_of_marks_changed). Repeats until nothing changes: a mark made full-width can make
    its neighbour qualify ("**免費**(KTO),有" -> the comma first, then the brackets)."""
    total = 0
    for _ in range(5):
        text, c = _convert_once(text)
        total += c
        if not c:
            break
    return text, total


def _convert_once(text):
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f"\x00{len(keep) - 1}\x01"
    t = PROTECT.sub(hold, text)
    chars = list(t)
    n = len(chars)
    changed = 0

    def near(i, step):
        j = i + step
        while 0 <= j < n and chars[j] in " \t*":  # spaces and **bold** marks do not count as neighbours
            j += step
        return chars[j] if 0 <= j < n else ""

    # pairs of round brackets first
    stack, pairs = [], []
    for i, c in enumerate(chars):
        if c == "(":
            stack.append(i)
        elif c == ")" and stack:
            pairs.append((stack.pop(), i))
    for a, b in pairs:
        inside = "".join(chars[a + 1:b])
        inside = re.sub(r"\x00\d+\x01", "", inside)
        if _han(near(a, -1)) or _han(near(b, +1)) or IS_HAN.search(inside):
            chars[a], chars[b] = "（", "）"
            changed += 2
    for i, c in enumerate(chars):
        if c not in ",:;?!":
            continue
        before, after = near(i, -1), near(i, +1)
        if c in ",:" and before.isdigit() and after.isdigit() and not (_han(before) or _han(after)):
            continue  # 1,550  11:30
        if _han(before) or _han(after):
            chars[i] = FULL[c]
            changed += 1
    t = "".join(chars)
    if changed:
        # spaces touching a full-width mark
        t = re.sub(r"[ \t]*([，：；？！）])[ \t]*", r"\1", t)
        t = re.sub(r"[ \t]*（[ \t]*", "（", t)
    t = re.sub(r"\x00(\d+)\x01", lambda m: keep[int(m.group(1))], t)
    return t, changed


def convert_md(src):
    """Front matter: convert values only (keep 'key: '). Body: whole lines."""
    out, total = [], 0
    lines = src.split("\n")
    in_fm = lines and lines[0] == "---"
    for k, line in enumerate(lines):
        if in_fm and k > 0 and line == "---":
            in_fm = False
            out.append(line)
            continue
        if in_fm and k > 0:
            m = re.match(r"(\s*[\w-]+:\s?)(.*)$", line)
            if m:
                v, c = convert(m.group(2))
                out.append(m.group(1) + v)
                total += c
                continue
        v, c = convert(line)
        out.append(v)
        total += c
    return "\n".join(out), total


def walk(o, under_zhtw, edits, path=""):
    """Collect (path, old, new) for strings under a "zh-tw" key."""
    if isinstance(o, dict):
        for k, v in o.items():
            p = f"{path}.{k}"
            if isinstance(v, str) and (under_zhtw or k == "zh-tw"):
                new, c = convert(v)
                if c:
                    o[k] = new
                    edits.append((p, v, new, c))
            else:
                walk(v, under_zhtw or k == "zh-tw", edits, p)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            p = f"{path}[{i}]"
            if isinstance(v, str) and under_zhtw:
                new, c = convert(v)
                if c:
                    o[i] = new
                    edits.append((p, v, new, c))
            else:
                walk(v, under_zhtw, edits, p)


def dump_like(d, src):
    """Write JSON in the file's own layout when it round-trips with a plain indent; otherwise None."""
    for ind in (1, 2, 4):
        s = json.dumps(d, ensure_ascii=False, indent=ind)
        if s + "\n" == src:
            return None, ind, "\n"
        if s == src:
            return None, ind, ""
    return "noround", None, None


def main():
    write = "--write" in sys.argv
    show = int(sys.argv[sys.argv.index("--diff") + 1]) if "--diff" in sys.argv else 3
    grand, files = 0, 0
    for f in sorted((ROOT / "content" / "zh-tw").glob("*.md")):
        src = f.read_text(encoding="utf-8")
        new, c = convert_md(src)
        if not c:
            continue
        files += 1
        grand += c
        print(f"{f.relative_to(ROOT)}: {c} marks")
        shown = 0
        for a, b in zip(src.split("\n"), new.split("\n")):
            if a != b and shown < show:
                print(f"   - {a[:150]}\n   + {b[:150]}")
                shown += 1
        if write:
            f.write_text(new, encoding="utf-8")
    for f in sorted((ROOT / "data").rglob("*.json")):
        src = f.read_text(encoding="utf-8")
        try:
            d = json.loads(src)
        except ValueError:
            continue
        edits = []
        walk(d, False, edits)
        if not edits:
            continue
        c = sum(e[3] for e in edits)
        files += 1
        grand += c
        print(f"{f.relative_to(ROOT)}: {c} marks in {len(edits)} strings")
        for p, a, b, _ in edits[:show]:
            print(f"   {p}\n   - {a[:150]}\n   + {b[:150]}")
        if write:
            bad, ind, tail = dump_like(json.loads(src), src)
            if bad is None:
                f.write_text(json.dumps(d, ensure_ascii=False, indent=ind) + tail, encoding="utf-8")
            else:  # keep the file's layout: replace each changed string where its encoded form is unique
                out = src
                for p, a, b, _ in edits:
                    ea, eb = json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False)
                    if out.count(ea) != 1:
                        sys.exit(f"{f.relative_to(ROOT)} {p}: string not unique in the file, change it by hand")
                    out = out.replace(ea, eb)
                f.write_text(out, encoding="utf-8")
    print(f"{'changed' if write else 'would change'}: {grand} marks in {files} files")


if __name__ == "__main__":
    main()
