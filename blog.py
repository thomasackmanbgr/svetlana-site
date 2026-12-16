#!/usr/bin/env python3
"""Blog for svetlanatbaytarliq.com — called by build.py (no need to run it separately).

Posts: content/blog/<lang>/<slug>.md  (lang = az, ru, en, uz; the same post uses the same slug in every language).
Header:
  ---
  title: ...
  description: ... (under ~155 characters, for Google)
  date: 2026-12-07
  category: ...
  ---
Markdown: ## / ### headings, paragraphs, - and 1. lists, **bold**, *italic*, [text](url), > quote,
[[book]] (appointment box). Posts dated in the future are skipped until a build on/after that date.

Writes: /bloq/ (AZ list) + /bloq/<slug>/, /ru/blog/ + /ru/blog/<slug>/, /en/blog/ + /en/blog/<slug>/, /uz/blog/ + /uz/blog/<slug>/.
"""
import datetime, html, json, pathlib, re, shutil

ROOT = pathlib.Path(__file__).parent
SITE = "https://svetlanatbaytarliq.com"
CONTENT = ROOT / "content" / "blog"
LANGS = ["az", "ru", "en", "uz"]
PHONE_TXT, PHONE_TEL = "050 653 08 77", "+994506530877"

def index_path(lang): return "/bloq/" if lang == "az" else f"/{lang}/blog/"
def post_path(lang, slug): return f"{index_path(lang)}{slug}/"
def home_path(lang): return "/" if lang == "en" else f"/{lang}/"

UI = {
  "az": dict(blog="Bloq", title="Faydalı yazılar — Svetlana-T Baytarlıq Klinikası",
             h1="Ev heyvanınız üçün faydalı yazılar",
             sub="Pişik və itlərin sağlamlığı, peyvəndlər, qidalanma və qulluq haqqında baytar həkimlərimizdən sadə məsləhətlər.",
             back="Bütün yazılar", home="Ana səhifə", empty="Tezliklə ilk yazılar burada olacaq.",
             box_t="Ev heyvanınızı müayinəyə gətirin", box_p="Həkim qəbulu: çərşənbə–şənbə, 11:00–16:00. Məhəmməd Hadi küçəsi 68, Bakı.",
             box_b="Qəbula yazılın", note="Bu yazı ümumi məlumat üçündür və baytar müayinəsini əvəz etmir. Heyvanınızda narahatedici əlamət varsa, həkimə müraciət edin.",
             months=["yanvar","fevral","mart","aprel","may","iyun","iyul","avqust","sentyabr","oktyabr","noyabr","dekabr"],
             clinic="Svetlana-T Baytarlıq Klinikası"),
  "ru": dict(blog="Блог", title="Полезные статьи — Ветеринарная клиника Svetlana-T",
             h1="Полезные статьи для владельцев питомцев",
             sub="Простые советы наших ветеринаров о здоровье кошек и собак, прививках, питании и уходе.",
             back="Все статьи", home="Главная", empty="Скоро здесь появятся первые статьи.",
             box_t="Приводите питомца на осмотр", box_p="Приём врача: среда–суббота, 11:00–16:00. Ул. Мухаммеда Хади, 68, Баку.",
             box_b="Записаться на приём", note="Статья носит общий информационный характер и не заменяет осмотр ветеринара. Если что-то в состоянии питомца вас беспокоит, обратитесь к врачу.",
             months=["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"],
             clinic="Ветеринарная клиника Svetlana-T"),
  "en": dict(blog="Blog", title="Pet care articles — Svetlana-T Veterinary Clinic",
             h1="Useful reads for pet owners",
             sub="Plain advice from our vets on cat and dog health, vaccinations, feeding and everyday care.",
             back="All posts", home="Home", empty="The first posts are coming soon.",
             box_t="Bring your pet in for a check-up", box_p="Vet appointments: Wednesday–Saturday, 11:00–16:00. 68 Mahammad Hadi St, Baku.",
             box_b="Book an appointment", note="This article is general information and doesn't replace a vet's examination. If anything about your pet worries you, please see a vet.",
             months=["January","February","March","April","May","June","July","August","September","October","November","December"],
             clinic="Svetlana-T Veterinary Clinic"),
  "uz": dict(blog="Blog", title="Foydali maqolalar — Svetlana-T veterinariya klinikasi",
             h1="Uy hayvonlari egalari uchun foydali maqolalar",
             sub="Mushuk va itlar sogʻligʻi, emlash, ovqatlantirish va parvarish haqida veterinarlarimizdan oddiy maslahatlar.",
             back="Barcha maqolalar", home="Bosh sahifa", empty="Tez orada bu yerda ilk maqolalar paydo boʻladi.",
             box_t="Uy hayvoningizni koʻrikka olib keling", box_p="Shifokor qabuli: chorshanba–shanba, 11:00–16:00. Mahammad Hadi koʻchasi 68, Boku.",
             box_b="Qabulga yozilish", note="Bu maqola umumiy maʼlumot uchun va veterinar koʻrigini almashtirmaydi. Hayvoningiz holatida sizni biror narsa bezovta qilsa, shifokorga murojaat qiling.",
             months=["yanvar","fevral","mart","aprel","may","iyun","iyul","avgust","sentabr","oktabr","noyabr","dekabr"],
             clinic="Svetlana-T veterinariya klinikasi"),
}

def fmt_date(d, lang):
    y, m, dd = (int(x) for x in d.split("-"))
    mon = UI[lang]["months"][m - 1]
    if lang == "uz":
        return f"{y}-yil {dd}-{mon}"
    return f"{mon} {dd}, {y}" if lang == "en" else f"{dd} {mon} {y}"

def load(today):
    posts = []
    for lang in LANGS:
        d = CONTENT / lang
        if not d.exists():
            continue
        for f in sorted(d.glob("*.md")):
            raw = f.read_text(encoding="utf-8").replace("\r", "")
            m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
            assert m, f"{f}: missing --- header"
            meta = {}
            for line in m.group(1).split("\n"):
                if ":" in line:
                    k, v = line.split(":", 1); meta[k.strip()] = v.strip()
            for k in ("title", "description", "date"):
                assert meta.get(k), f"{f}: missing {k}"
            assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta["date"]), f"{f}: bad date"
            if meta["date"] > today:
                continue
            posts.append(dict(lang=lang, slug=f.stem, body=m.group(2), category=meta.get("category", ""), **{k: meta[k] for k in ("title", "description", "date")}))
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    return posts

def inline(s, lang, live):
    s = html.escape(s, quote=True)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(^|[^*])\*([^*\n]+)\*", r"\1<em>\2</em>", s)
    def link(m):
        t, u = m.group(1), html.unescape(m.group(2))
        bm = re.fullmatch(r"/(?:bloq|ru/blog|en/blog|uz/blog)/([\w-]+)/?", u)
        if bm and bm.group(1) not in live:
            return t
        ext = u.startswith("http")
        extra = ' rel="noopener" target="_blank"' if ext else ""
        return f'<a href="{html.escape(u)}"{extra}>{t}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)

def box(lang):
    u = UI[lang]
    return (f'<div class="box"><div><b>{u["box_t"]}</b><p>{u["box_p"]}</p></div>'
            f'<div class="box-btns"><a class="btn" href="{home_path(lang)}#appointment">{u["box_b"]}</a>'
            f'<a class="btn ghost" href="tel:{PHONE_TEL}">{PHONE_TXT}</a></div></div>')

def render(md, lang, live):
    out, para, lst, quote = [], [], None, []
    def flush():
        nonlocal para, lst, quote
        if para: out.append(f"<p>{inline(' '.join(para), lang, live)}</p>"); para = []
        if lst: out.append(f"<{lst[0]}>" + "".join(f"<li>{inline(i, lang, live)}</li>" for i in lst[1]) + f"</{lst[0]}>"); lst = None
        if quote: out.append(f"<blockquote>{inline(' '.join(quote), lang, live)}</blockquote>"); quote = []
    for l in md.split("\n"):
        if not l.strip(): flush(); continue
        if l.strip() == "[[book]]": flush(); out.append(box(lang)); continue
        m = re.match(r"^(#{2,3})\s+(.*)$", l)
        if m: flush(); n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2), lang, live)}</h{n}>"); continue
        m = re.match(r"^\s*[-*]\s+(.*)$", l)
        if m:
            if para or quote or (lst and lst[0] != "ul"): flush()
            lst = lst or ["ul", []]; lst[1].append(m.group(1)); continue
        m = re.match(r"^\s*\d+[.)]\s+(.*)$", l)
        if m:
            if para or quote or (lst and lst[0] != "ol"): flush()
            lst = lst or ["ol", []]; lst[1].append(m.group(1)); continue
        m = re.match(r"^>\s?(.*)$", l)
        if m:
            if para or lst: flush()
            quote.append(m.group(1)); continue
        if lst: flush()
        para.append(l.strip())
    flush()
    return "\n".join(out)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Manrope,system-ui,sans-serif;background:#f7fbf3;color:#1b3324;line-height:1.7;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{width:min(760px,92%);margin:auto}
header{border-bottom:1px solid #dce7db;background:#ffffff}
.nav{width:min(1100px,92%);margin:auto;display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:14px 0}
.logo{display:flex;align-items:center;gap:.7rem;text-decoration:none}
.logo-mark{width:40px;height:40px;border-radius:12px;background:linear-gradient(135deg,#43a065,#1f6238);display:grid;place-items:center;color:#fff;font-weight:800}
.logo b{display:block;font-family:"Playfair Display",serif;font-size:1.1rem;line-height:1.1}
.logo small{font-size:.66rem;letter-spacing:.16em;color:#6b8073;font-weight:700}
.langs{display:flex;gap:.3rem}
.langs a{padding:.3rem .65rem;border-radius:999px;font-size:.78rem;font-weight:800;text-decoration:none;color:#6b8073}
.langs a.on{background:#2f8550;color:#fff}
@media (max-width:480px){.langs a{padding:.3rem .45rem;font-size:.72rem}}
main{padding:48px 0 72px}
h1,h2,h3{font-family:"Playfair Display",Georgia,serif;line-height:1.2;color:#1b3324}
h1{font-size:clamp(2rem,5vw,2.8rem)}
.sub{color:#3e5747;margin-top:.8rem;font-size:1.05rem}
.meta{font-size:.78rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#e0862f}
.list{list-style:none;margin-top:32px;display:grid;gap:16px}
.list a{display:block;text-decoration:none;background:#ffffff;border:1px solid #dce7db;border-radius:20px;padding:22px 24px;transition:.2s}
.list a:hover{border-color:#2f8550;transform:translateY(-2px)}
.list h2{font-size:1.35rem;margin:.35rem 0}
.list p{color:#3e5747;font-size:.95rem}
.back{display:inline-block;font-weight:700;color:#e0862f;text-decoration:none;margin-bottom:24px}
article .body{margin-top:28px;font-size:1.04rem}
article .body h2{font-size:1.55rem;margin:2rem 0 .4rem}
article .body h3{font-size:1.2rem;margin:1.5rem 0 .3rem}
article .body p,article .body ul,article .body ol,article .body blockquote{margin-top:.9rem}
article .body ul,article .body ol{padding-left:1.4rem}
article .body li{margin-top:.35rem}
article .body a{color:#2f8550;text-decoration:underline}
article .body strong{color:#1b3324}
article .body blockquote{border-left:3px solid #2f8550;padding-left:1rem;color:#3e5747;font-style:italic}
.box{margin-top:2.2rem;background:linear-gradient(135deg,#e5f4e7,#fef3dc);border:1px solid #c8e8cc;border-radius:20px;padding:22px 24px;display:flex;flex-wrap:wrap;gap:1rem;align-items:center;justify-content:space-between}
.box b{font-family:"Playfair Display",serif;font-size:1.25rem;color:#1b3324}
.box p{margin:.3rem 0 0;color:#3e5747;font-size:.95rem}
.box-btns{display:flex;flex-wrap:wrap;gap:.6rem}
.btn{display:inline-flex;align-items:center;padding:.75rem 1.2rem;border-radius:999px;background:#2f8550;color:#fff!important;font-weight:800;text-decoration:none!important;font-size:.92rem}
.btn.ghost{background:transparent;border:1.5px solid #2f8550;color:#2f8550!important}
.note{margin-top:2rem;font-size:.85rem;color:#6b8073;border-top:1px solid #dce7db;padding-top:1rem}
footer{border-top:1px solid #dce7db;padding:28px 0;color:#6b8073;font-size:.85rem}
footer .wrap{display:flex;flex-wrap:wrap;gap:1rem;justify-content:space-between}
footer a{text-decoration:none;color:#e0862f;font-weight:700}
"""

def page(lang, title, desc, canonical, alternates, body, og_type="website", ld=None):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">\n' for l, u in alternates.items())
    if "az" in alternates:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alternates["az"]}">\n'
    on = ' class="on"'
    langs = "".join(f'<a href="{alternates[l]}" hreflang="{l}"{on if l == lang else ""}>{l.upper()}</a>' for l in LANGS if l in alternates)
    u = UI[lang]
    ldjson = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") if ld else ""
    ldtag = f'<script type="application/ld+json">{ldjson}</script>\n' if ld else ""
    return f"""<!DOCTYPE html>
<!-- GENERATED by build.py from content/blog — edit the .md files, then run: python3 build.py -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{canonical}">
{alt}<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/images/dog-pomeranian.jpg">
<meta name="theme-color" content="#2f8550">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=Playfair+Display:wght@600;700&display=swap&subset=cyrillic,latin-ext" rel="stylesheet">
{ldtag}<style>{CSS}</style>
</head>
<body>
<header><div class="nav">
 <a class="logo" href="{home_path(lang)}"><span class="logo-mark">S</span><span><b>Svetlana-T</b><small>{html.escape(u["clinic"].upper() if lang != "az" else "BAYTARLIQ KLİNİKASI")}</small></span></a>
 <div class="langs" role="group" aria-label="Language">{langs}</div>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap"><span>© {datetime.date.today().year} {html.escape(u["clinic"])}</span><span><a href="{home_path(lang)}">{u["home"]}</a> · <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></span></div></footer>
</body>
</html>
"""

def build():
    today = datetime.date.today().isoformat()
    posts = load(today)
    # clean old generated blog folders, then write fresh
    for lang in LANGS:
        d = ROOT / index_path(lang).strip("/")
        if d.exists():
            shutil.rmtree(d)
    urls = []
    by_slug = {}
    for p in posts:
        by_slug.setdefault(p["slug"], {})[p["lang"]] = p
    for lang in LANGS:
        u = UI[lang]
        mine = [p for p in posts if p["lang"] == lang]
        live = {p["slug"] for p in mine}
        items = "".join(
            f'<li><a href="{post_path(lang, p["slug"])}"><span class="meta">{html.escape(p["category"]) + " · " if p["category"] else ""}{fmt_date(p["date"], lang)}</span>'
            f'<h2>{html.escape(p["title"])}</h2><p>{html.escape(p["description"])}</p></a></li>' for p in mine)
        body = f'<h1>{u["h1"]}</h1><p class="sub">{u["sub"]}</p>' + (f'<ul class="list">{items}</ul>' if mine else f'<p class="sub">{u["empty"]}</p>')
        alts = {l: index_path(l) for l in LANGS}
        out = ROOT / index_path(lang).strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, u["title"], u["sub"], index_path(lang), alts, body), encoding="utf-8")
        urls.append(index_path(lang))
        for p in mine:
            alts = {l: post_path(l, p["slug"]) for l in LANGS if l in by_slug[p["slug"]]}
            ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"],
                  "datePublished": p["date"], "inLanguage": lang, "mainEntityOfPage": SITE + post_path(lang, p["slug"]),
                  "publisher": {"@type": "VeterinaryCare", "@id": SITE + "/#clinic", "name": u["clinic"]}}
            body = (f'<article><a class="back" href="{index_path(lang)}">← {u["back"]}</a>'
                    f'<p class="meta">{html.escape(p["category"]) + " · " if p["category"] else ""}{fmt_date(p["date"], lang)}</p>'
                    f'<h1>{html.escape(p["title"])}</h1><p class="sub">{html.escape(p["description"])}</p>'
                    f'<div class="body">{render(p["body"], lang, live)}</div><p class="note">{u["note"]}</p></article>')
            out = ROOT / post_path(lang, p["slug"]).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(lang, f'{p["title"]} | {u["clinic"]}', p["description"], post_path(lang, p["slug"]), alts, body, "article", ld), encoding="utf-8")
            urls.append(post_path(lang, p["slug"]))
    counts = ", ".join(l + "=" + str(sum(p["lang"] == l for p in posts)) for l in LANGS)
    print(f"blog: {len(posts)} posts ({counts})")
    return urls

if __name__ == "__main__":
    build()
