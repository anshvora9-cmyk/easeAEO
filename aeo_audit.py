#!/usr/bin/env python3
"""easeAEO: check whether a website can be read and cited by AI answer engines.

Free and open source (MIT). Standard library only. Run:

    python3 aeo_audit.py https://example.com
    python3 aeo_audit.py https://example.com --json

It makes a handful of plain HTTP requests to the site you name. It does not
query ChatGPT, Gemini or Perplexity. It checks the technical readiness of the
site, which is the part you can fix. An audit is a snapshot, not a ranking.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "ease-aeo-audit/1.0 (+https://www.ease-ai.co.uk)"
TIMEOUT = 15

# Crawlers that read the web for AI answers.
AI_BOTS = [
    ("GPTBot", "OpenAI training"),
    ("OAI-SearchBot", "ChatGPT search"),
    ("ChatGPT-User", "ChatGPT browsing"),
    ("PerplexityBot", "Perplexity"),
    ("Google-Extended", "Gemini training"),
    ("ClaudeBot", "Claude"),
    ("Bingbot", "Bing and Copilot"),
]

PASS, PARTIAL, FAIL = "pass", "partial", "fail"


def fetch(url):
    """Return (status, final_url, text). status is 0 on a network error."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            raw = r.read(2_000_000)
            charset = r.headers.get_content_charset() or "utf-8"
            return r.status, r.geturl(), raw.decode(charset, errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception:
        return 0, url, ""


class Page(HTMLParser):
    """Collect what a crawler that does not run JavaScript would see."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.meta_desc = ""
        self.h1 = []
        self.jsonld = []
        self.links = []
        self.text = []
        self.scripts = 0
        self.root_div = False
        self._tag = None
        self._skip = 0
        self._buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self._tag = tag
        if tag in ("script", "style", "noscript"):
            self._skip += 1
            if tag == "script":
                self.scripts += 1
                self._buf = "" if a.get("type", "").lower() == "application/ld+json" else None
        elif tag == "meta" and a.get("name", "").lower() == "description":
            self.meta_desc = a.get("content", "") or ""
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "div" and a.get("id") in ("root", "app", "__next", "__nuxt"):
            self.root_div = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            self._skip = max(0, self._skip - 1)
            if tag == "script" and self._buf:
                self.jsonld.append(self._buf)
            self._buf = ""
        self._tag = None

    def handle_data(self, data):
        if self._skip:
            if self._buf is not None:
                self._buf += data
            return
        d = data.strip()
        if not d:
            return
        if self._tag == "title":
            self.title += d
        elif self._tag == "h1":
            self.h1.append(d)
        self.text.append(d)


def parse_robots(text):
    """Return {agent_lower: [(directive, path), ...]} for each group."""
    groups, agents, rules, seen_rule = {}, [], [], False
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        k, v = (s.strip() for s in line.split(":", 1))
        k = k.lower()
        if k == "user-agent":
            if seen_rule:
                for ag in agents:
                    groups.setdefault(ag, []).extend(rules)
                agents, rules, seen_rule = [], [], False
            agents.append(v.lower())
        elif k in ("allow", "disallow"):
            seen_rule = True
            rules.append((k, v))
    for ag in agents:
        groups.setdefault(ag, []).extend(rules)
    return groups


def bot_status(groups, bot):
    rules = groups.get(bot.lower())
    source = bot
    if rules is None:
        rules = groups.get("*")
        source = "*"
    if rules is None:
        return "not mentioned"
    disallow_all = any(d == "disallow" and p == "/" for d, p in rules)
    allow_all = any(d == "allow" and p in ("/", "") for d, p in rules) or not any(
        d == "disallow" and p for d, p in rules
    )
    if disallow_all and not any(d == "allow" and p == "/" for d, p in rules):
        return "blocked" if source != "*" else "blocked (by the * rule)"
    if allow_all:
        return "allowed"
    return "partly restricted"


def walk_jsonld(blob, found):
    if isinstance(blob, list):
        for x in blob:
            walk_jsonld(x, found)
    elif isinstance(blob, dict):
        t = blob.get("@type")
        if t:
            for item in (t if isinstance(t, list) else [t]):
                found.append((str(item), blob))
        for v in blob.values():
            if isinstance(v, (dict, list)):
                walk_jsonld(v, found)


def check_crawlers(base):
    status, _, text = fetch(base + "/robots.txt")
    if status != 200 or not text.strip():
        return PASS, "No robots.txt found, so no AI crawler is blocked.", {}
    groups = parse_robots(text)
    result = {bot: bot_status(groups, bot) for bot, _ in AI_BOTS}
    blocked = [b for b, s in result.items() if s.startswith("blocked")]
    if not blocked:
        return PASS, "No AI crawler is blocked in robots.txt.", result
    if len(blocked) == len(AI_BOTS):
        return FAIL, "Every AI crawler checked is blocked in robots.txt.", result
    return PARTIAL, "Blocked in robots.txt: " + ", ".join(blocked) + ".", result


def check_no_js(page):
    words = len(" ".join(page.text).split())
    if words >= 150:
        return PASS, f"About {words} words are readable without running JavaScript.", words
    if words >= 40 and not page.root_div:
        return PARTIAL, f"Only about {words} word(s) are readable without JavaScript.", words
    return FAIL, (
        f"Only about {words} word(s) are readable without JavaScript. "
        "Many AI crawlers do not run scripts, so the page may look nearly empty to them."
    ), words


def check_schema(page):
    found = []
    for blob in page.jsonld:
        try:
            walk_jsonld(json.loads(blob), found)
        except Exception:
            continue
    types = sorted({t for t, _ in found})
    if not types:
        return FAIL, "No schema.org JSON-LD found on the homepage.", types
    business = [t for t in types if any(k in t for k in (
        "Organization", "LocalBusiness", "ProfessionalService", "LegalService",
        "AccountingService", "FinancialService", "Attorney", "Corporation"))]
    if not business:
        return PARTIAL, "Schema found (" + ", ".join(types) + ") but no organisation or business type.", types
    fields = set()
    for t, d in found:
        if t in business:
            fields.update(d.keys())
    wanted = ["name", "url", "address", "telephone", "areaServed", "sameAs"]
    missing = [f for f in wanted if f not in fields]
    if len(missing) <= 2:
        return PASS, "Business schema present (" + ", ".join(business) + ").", types
    return PARTIAL, "Business schema present but missing: " + ", ".join(missing) + ".", types


def check_contact(page):
    blob = " ".join(page.text)
    phone = re.search(r"(\+?\d[\d\s().-]{8,}\d)", blob)
    email = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", blob)
    address = re.search(r"\b[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}\b|\b\d{5}(?:-\d{4})?\b", blob)
    got = [n for n, m in (("phone", phone), ("email", email), ("address", address)) if m]
    if len(got) >= 2:
        return PASS, "Plain-text contact details found: " + ", ".join(got) + ".", got
    if got:
        return PARTIAL, "Only found in plain text: " + ", ".join(got) + ".", got
    return FAIL, "No phone, email or address found in the page text.", got


def check_sitemap(base):
    status, _, text = fetch(base + "/sitemap.xml")
    low = text.lower()
    if status == 200 and ("<url" in low or "<sitemap" in low):
        n = len(re.findall(r"<loc>", text, flags=re.I))
        return PASS, f"sitemap.xml found with {n} entries.", n
    return FAIL, "No sitemap.xml found at the usual address.", 0


def check_basics(page, final_url):
    problems = []
    if not final_url.startswith("https://"):
        problems.append("not served over HTTPS")
    if not page.title:
        problems.append("no title tag")
    if not page.meta_desc:
        problems.append("no meta description")
    if len(page.h1) != 1:
        problems.append(f"{len(page.h1)} H1 headings (one is best)")
    if not problems:
        return PASS, "HTTPS, title, meta description and one H1 are all present.", page.h1
    if len(problems) <= 2:
        return PARTIAL, "Issues: " + "; ".join(problems) + ".", page.h1
    return FAIL, "Issues: " + "; ".join(problems) + ".", page.h1


def check_answers(page):
    needles = {
        "pricing or fees": ("pricing", "fees", "price", "cost"),
        "FAQ": ("faq", "questions"),
        "services": ("services", "what-we-do", "practice", "expertise"),
        "about the team": ("about", "team", "people", "partners"),
    }
    hrefs = " ".join(page.links).lower() + " " + " ".join(page.text).lower()
    have = [k for k, words in needles.items() if any(w in hrefs for w in words)]
    if len(have) >= 3:
        return PASS, "Pages linked from the homepage: " + ", ".join(have) + ".", have
    if len(have) >= 2:
        return PARTIAL, "Only found links for: " + ", ".join(have) + ".", have
    return FAIL, "The homepage links to few pages that answer buyer questions.", have


def check_llms(base):
    status, _, text = fetch(base + "/llms.txt")
    if status == 200 and text.strip():
        return PASS, "llms.txt found. It is optional and a minor signal.", True
    return PARTIAL, "No llms.txt. It is optional and a minor signal, so this is low priority.", False


def run(url):
    if not re.match(r"^https?://", url):
        url = "https://" + url
    parsed = urllib.parse.urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"
    status, final_url, html = fetch(url)
    if status != 200 or not html:
        return {"error": f"Could not fetch {url} (status {status})."}
    page = Page()
    try:
        page.feed(html)
    except Exception:
        pass

    rows = []

    def add(name, res):
        rows.append({"check": name, "result": res[0], "evidence": res[1], "data": res[2]})

    add("AI crawler access (robots.txt)", check_crawlers(base))
    add("Content readable without JavaScript", check_no_js(page))
    add("Structured data (schema.org)", check_schema(page))
    add("Contact details in plain text", check_contact(page))
    add("Sitemap", check_sitemap(base))
    add("Page basics (title, description, H1, HTTPS)", check_basics(page, final_url))
    add("Pages that answer buyer questions", check_answers(page))
    add("llms.txt (optional)", check_llms(base))

    points = {PASS: 1.0, PARTIAL: 0.5, FAIL: 0.0}
    score = sum(points[r["result"]] for r in rows)
    return {"url": final_url, "score": score, "out_of": len(rows), "checks": rows}


def render(report):
    if "error" in report:
        return report["error"]
    mark = {PASS: "PASS   ", PARTIAL: "PARTIAL", FAIL: "FAIL   "}
    out = [f"AEO readiness audit: {report['url']}", ""]
    for r in report["checks"]:
        out.append(f"[{mark[r['result']]}] {r['check']}")
        out.append(f"          {r['evidence']}")
        if r["check"].startswith("AI crawler") and r["data"]:
            for bot, desc in AI_BOTS:
                out.append(f"            {bot:<16} {desc:<18} {r['data'][bot]}")
    out += [
        "",
        f"Score: {report['score']:g} out of {report['out_of']}",
        "",
        "This is a snapshot of technical readiness. It does not query AI engines",
        "and does not promise any ranking or mention. Fix the FAIL items first.",
    ]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Check a website for AI answer engine readiness.")
    ap.add_argument("url")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args()
    report = run(args.url)
    print(json.dumps(report, indent=2) if args.json else render(report))
    sys.exit(1 if "error" in report else 0)


if __name__ == "__main__":
    main()
