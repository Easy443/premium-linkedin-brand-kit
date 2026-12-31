#!/usr/bin/env python3
"""Check a lead list, turn it into a page, and remember who was contacted.

  leads.py check LIST.json
  leads.py page  LIST.json
  leads.py sent  LIST.json [--only slug1,slug2]

LIST.json lives in <profile>/lists/. contacted.txt is kept in <profile>/.
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

FIELDS = {"name", "slug", "who", "post", "comment", "note"}
NOTE_MAX = 200
SALES = re.compile(
    r"https?://|www\.|book a call|quick call|free (audit|call|consultation)|"
    r"\bmy services\b|\bi (can )?help (businesses|companies|owners|people)\b", re.I)


def key(slug):
    return unquote(slug).strip().strip("/").lower()


def load(path):
    people = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(people, list) or not people:
        sys.exit("The list is empty or is not a list.")
    for i, p in enumerate(people, 1):
        if not isinstance(p, dict) or set(p) != FIELDS:
            sys.exit(f"Person {i} must have exactly: {', '.join(sorted(FIELDS))}")
        for f in FIELDS:
            if not isinstance(p[f], str) or not p[f].strip():
                sys.exit(f"Person {i}: '{f}' is empty.")
    return people


def contacted_file(path):
    return path.parent.parent / "contacted.txt"


def earlier(path):
    """slug -> where it was seen before"""
    seen = {}
    done = contacted_file(path)
    if done.exists():
        for line in done.read_text(encoding="utf-8").splitlines():
            if line.strip():
                seen[key(line)] = "contacted.txt"
    for other in sorted(path.parent.glob("*.json")):
        if other != path:
            for p in json.loads(other.read_text(encoding="utf-8")):
                seen.setdefault(key(p["slug"]), other.name)
    return seen


def linkedin_post(url):
    u = urlparse(url)
    host = u.hostname or ""
    return u.scheme == "https" and (host == "linkedin.com" or host.endswith(".linkedin.com"))


def problems(path, people):
    before, here, notes, out = earlier(path), set(), {}, []
    for p in people:
        k, bad = key(p["slug"]), []
        if k in here:
            bad.append("twice in this list")
        here.add(k)
        if k in before:
            bad.append(f"already in {before[k]}")
        if len(p["note"]) > NOTE_MAX:
            bad.append(f"note is {len(p['note'])} characters, the most is {NOTE_MAX}")
        if SALES.search(p["note"]) or SALES.search(p["comment"]):
            bad.append("sounds like selling, or has a link")
        if re.search("[\u2013\u2014\u2192]", p["note"] + p["comment"]):
            bad.append("has a long dash or arrow")
        if not linkedin_post(p["post"]):
            bad.append("post link is not a LinkedIn link")
        for f in ("note", "comment"):
            same = re.sub(re.escape(p["name"].split()[0]), "", p[f], flags=re.I).lower()
            if same in notes:
                bad.append(f"same {f} as {notes[same]}")
            notes.setdefault(same, p["name"])
        if bad:
            out.append(f"{p['name']}: {'; '.join(bad)}")
    return out


def check(path):
    people = load(path)
    out = problems(path, people)
    print("\n".join(out))
    print(f"{len(people)} people,", f"{len(out)} to fix" if out else "all good")
    return 1 if out else 0


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>__TITLE__</title><style>
:root{color-scheme:light dark;--b:#f4f5f7;--c:#fff;--t:#16202e;--m:#5a6678;--l:#d9dee6;--a:#0b57b0;--on:#fff}
@media(prefers-color-scheme:dark){:root{--b:#10151c;--c:#1a212b;--t:#eef2f7;--m:#a5b1c2;--l:#323d4b;--a:#8dbdff;--on:#0c1420}}
*{box-sizing:border-box}body{margin:0;background:var(--b);color:var(--t);font:17px/1.5 system-ui,sans-serif}
main{max-width:680px;margin:auto;padding:24px 16px 64px}h1{font-size:26px;margin:0}h2{font-size:20px;margin:0}
.m{color:var(--m);margin:4px 0 0}article{background:var(--c);border:1px solid var(--l);border-radius:14px;padding:18px;margin-top:16px}
article.done{opacity:.55}.x{border-left:3px solid var(--l);padding-left:12px;margin:14px 0 8px;overflow-wrap:anywhere}
a.b,button{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;margin:4px 6px 4px 0;border-radius:10px;border:1px solid var(--a);font:600 16px system-ui,sans-serif;text-decoration:none;cursor:pointer;touch-action:manipulation}
a.b{background:var(--a);color:var(--on)}button{background:none;color:var(--a)}label{display:flex;align-items:center;gap:10px;min-height:44px;margin-top:6px}
input{width:22px;height:22px}</style><main><h1>__TITLE__</h1><p class="m"><span id="n">0</span> of __COUNT__ done</p>__CARDS__</main><script>
const K='li-leads:__TITLE__';let d={};try{d=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
function show(){let n=0;document.querySelectorAll('article').forEach(a=>{const on=!!d[a.dataset.s];n+=on;a.classList.toggle('done',on);a.querySelector('input').checked=on});document.getElementById('n').textContent=n}
async function copy(b){const p=b.previousElementSibling,t=p.textContent;let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const r=document.createRange();r.selectNodeContents(p);const s=getSelection();s.removeAllRanges();s.addRange(r);ok=document.execCommand('copy')}
const w=b.dataset.w;b.textContent=ok?'Copied':'Select and copy';setTimeout(()=>b.textContent=w,1500)}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(b)copy(b)});
document.addEventListener('change',e=>{const a=e.target.closest('article');d[a.dataset.s]=e.target.checked;try{localStorage.setItem(K,JSON.stringify(d))}catch(e){}show()});show()</script></html>"""


def page(path):
    if check(path):
        print("Fix the list first. No page was made.")
        return 1
    e, cards = html.escape, []
    for p in load(path):
        cards.append(
            f'<article data-s="{e(key(p["slug"]))}"><h2>{e(p["name"])}</h2><p class="m">{e(p["who"])}</p>'
            f'<p><a class="b" href="{e(p["post"])}" target="_blank" rel="noopener noreferrer">Open the post</a></p>'
            f'<p class="x">{e(p["comment"])}</p><button data-w="Copy comment">Copy comment</button>'
            f'<p class="x">{e(p["note"])}</p><button data-w="Copy invite note">Copy invite note</button>'
            f'<label><input type="checkbox"> Comment and invite sent</label></article>')
    values = {"TITLE": e("People to meet, " + path.stem), "COUNT": str(len(cards)), "CARDS": "".join(cards)}
    out = path.with_suffix(".html")
    out.write_text(re.sub("__(TITLE|COUNT|CARDS)__", lambda m: values[m[1]], PAGE), encoding="utf-8")
    print("Page:", out)
    return 0


def sent(path, only):
    slugs = [key(p["slug"]) for p in load(path)]
    if only is not None:
        want = {key(s) for s in only.split(",") if s.strip()}
        missing = want - set(slugs)
        if missing or not want:
            sys.exit("Not in this list: " + (", ".join(sorted(missing)) or "(nothing given)"))
        slugs = [s for s in slugs if s in want]
    done = contacted_file(path)
    have = {key(x) for x in done.read_text(encoding="utf-8").splitlines()} if done.exists() else set()
    new = [s for s in dict.fromkeys(slugs) if s not in have]
    if new:
        with done.open("a", encoding="utf-8") as f:
            f.write("".join(s + "\n" for s in new))
    print(f"{len(new)} added to {done}")
    return 0


def main(a):
    ok = len(a) == 2 or (len(a) == 4 and a[0] == "sent" and a[2] == "--only")
    if not ok or a[0] not in ("check", "page", "sent"):
        sys.exit(__doc__)
    path = Path(a[1]).expanduser().resolve()
    if a[0] == "sent":
        return sent(path, a[3] if len(a) == 4 else None)
    return {"check": check, "page": page}[a[0]](path)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
