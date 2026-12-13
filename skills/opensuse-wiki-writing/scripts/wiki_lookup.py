#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Read-only openSUSE Wiki MediaWiki API lookup and local wikitext linter.

Uses only the Python 3 standard library. Never performs write operations.

Examples:
    python3 wiki_lookup.py page "Help:Style"
    python3 wiki_lookup.py page "SDB:NVIDIA drivers" --lang de
    python3 wiki_lookup.py template Info
    python3 wiki_lookup.py categories SDB
    python3 wiki_lookup.py search "transactional-update"
    python3 wiki_lookup.py lint draft.wiki --verify-templates
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = "opensuse-mediawiki-helper/1.0 (read-only; https://github.com/jimedranddotorg/opensuse-mediawiki-helper)"

FORBIDDEN_TEMPLATES = {
    "cite web": "Cite extension/Wikipedia citation templates do not exist on en.opensuse.org; use inline external links or == External links ==.",
    "cite book": "Wikipedia citation template absent on en.opensuse.org; use plain text + external links.",
    "cite news": "Wikipedia citation template absent on en.opensuse.org; use plain text + external links.",
    "cite journal": "Wikipedia citation template absent on en.opensuse.org; use plain text + external links.",
    "citation": "Wikipedia citation template absent on en.opensuse.org; use plain text + external links.",
    "reflist": "Cite extension is not installed on en.opensuse.org; remove {{reflist}}.",
    "cn": "Wikipedia {{cn}}/{{citation needed}} template is not standard on openSUSE Wiki.",
    "citation needed": "Wikipedia {{citation needed}} template is not standard on openSUSE Wiki.",
    "main": "Wikipedia {{Main}} hatnote is not standard; check Template:* or use plain prose links.",
    "see also": "Wikipedia {{See also}} hatnote is not standard; use a == See also == section.",
    "short description": "Wikipedia-only template; use {{Intro|...}} on openSUSE Wiki.",
}

MAGIC_WORDS_AND_PARSER_FUNCS = {
    "PAGENAME", "FULLPAGENAME", "BASEPAGENAME", "SUBPAGENAME", "NAMESPACE",
    "TALKPAGENAME", "SUBJECTPAGENAME", "SITENAME", "CURRENTYEAR", "CURRENTMONTH",
    "CURRENTDAY", "SERVER", "SERVERNAME", "!", "DISPLAYTITLE", "DEFAULTSORT",
    "lc", "lcfirst", "uc", "ucfirst", "subst", "safesubst", "fullurl", "localurl",
    "urlencode", "anchorencode", "ns", "formatnum", "padleft", "padright",
}

CHATBOT_WRAPPERS = (
    r"^\s*(?:sure,\s*here|certainly!|here\s+is\s+the\s+|i\s+hope\s+this\s+helps|let\s+me\s+know\s+if\s+you)",
)

AI_SLOP_WORDS = (
    "delve", "tapestry", "testament", "pivotal", "seamless", "comprehensive",
    "robust", "leverage", "embark", "elevate", "in conclusion", "furthermore",
    "moreover",
)


def api_url(lang: str) -> str:
    lang = lang.strip().lower()
    if not re.fullmatch(r"[a-z0-9-]+", lang):
        raise ValueError(f"Invalid language subdomain: {lang!r}")
    return f"https://{lang}.opensuse.org/api.php"


def api_get(lang: str, params: dict[str, str]) -> dict:
    query = dict(params)
    query["format"] = "json"
    url = f"{api_url(lang)}?{urllib.parse.urlencode(query)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} querying {url}: {exc.reason}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error querying {url}: {exc.reason}") from exc


def fetch_pages_content(lang: str, titles: list[str]) -> dict[str, str | None]:
    results: dict[str, str | None] = {}
    for idx in range(0, len(titles), 20):
        batch = titles[idx : idx + 20]
        data = api_get(
            lang,
            {
                "action": "query",
                "titles": "|".join(batch),
                "prop": "revisions",
                "rvprop": "content",
                "rvslots": "main",
                "redirects": "1",
            },
        )
        for pid, page in data.get("query", {}).get("pages", {}).items():
            title = page.get("title", "")
            if int(pid) < 0:
                results[title] = None
            else:
                revs = page.get("revisions") or []
                results[title] = revs[0]["slots"]["main"]["*"] if revs else ""
    return results


def cmd_page(args: argparse.Namespace) -> int:
    pages = fetch_pages_content(args.lang, [args.title])
    for title, content in pages.items():
        if content is None:
            print(f"MISSING: {title} on {args.lang}.opensuse.org", file=sys.stderr)
            return 1
        print(f"=== {title} ({args.lang}.opensuse.org) ===")
        if args.max_chars and len(content) > args.max_chars:
            print(content[: args.max_chars])
            print(f"\n... [truncated; {len(content)} total chars]")
        else:
            print(content)
    return 0


def cmd_template(args: argparse.Namespace) -> int:
    name = args.name
    if name.lower().startswith("template:"):
        name = name.split(":", 1)[1]
    base_title = f"Template:{name}"
    doc_title = f"Template:{name}/doc"
    pages = fetch_pages_content(args.lang, [base_title, doc_title])

    base_content = pages.get(base_title)
    doc_content = pages.get(doc_title)
    # Handle MediaWiki title normalization (e.g. first letter capitalized)
    if base_content is None and len(pages) > 0:
        for k, v in pages.items():
            if not k.endswith("/doc") and v is not None:
                base_title, base_content = k, v
            elif k.endswith("/doc") and v is not None:
                doc_title, doc_content = k, v

    if base_content is None:
        print(f"MISSING: Template:{name} does not exist on {args.lang}.opensuse.org", file=sys.stderr)
        return 1

    print(f"EXISTS: {base_title} on {args.lang}.opensuse.org ({len(base_content)} chars)")
    if doc_content is not None:
        print(f"\n--- {doc_title} ---")
        print(doc_content)
    else:
        print("\n--- Template source (no /doc subpage found) ---")
        print(base_content)
    return 0


def cmd_categories(args: argparse.Namespace) -> int:
    data = api_get(
        args.lang,
        {
            "action": "query",
            "list": "allcategories",
            "acprefix": args.prefix,
            "aclimit": str(args.limit),
            "acprop": "size",
        },
    )
    cats = data.get("query", {}).get("allcategories", [])
    if not cats:
        print(f"No categories found matching prefix {args.prefix!r} on {args.lang}.opensuse.org")
        return 0
    for item in cats:
        name = item.get("*", "")
        pages = item.get("pages", 0)
        subcats = item.get("subcats", 0)
        print(f"[[Category:{name}]]  (pages: {pages}, subcats: {subcats})")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    params = {
        "action": "query",
        "list": "search",
        "srsearch": args.query,
        "srlimit": str(args.limit),
    }
    if args.namespace is not None:
        params["srnamespace"] = str(args.namespace)
    data = api_get(args.lang, params)
    hits = data.get("query", {}).get("search", [])
    if not hits:
        print(f"No results for {args.query!r} on {args.lang}.opensuse.org")
        return 0
    for hit in hits:
        snippet = re.sub(r"<[^>]+>", "", hit.get("snippet", "")).strip()
        print(f"- {hit['title']}")
        if snippet:
            print(f"    {snippet}")
    return 0


def cmd_interwikis(args: argparse.Namespace) -> int:
    data = api_get(args.lang, {"action": "query", "meta": "siteinfo", "siprop": "interwikimap"})
    entries = data.get("query", {}).get("interwikimap", [])
    for entry in entries:
        url = entry.get("url", "")
        if not args.all and "opensuse.org" not in url:
            continue
        print(f"{entry['prefix']:12s} -> {url}")
    return 0


def extract_template_names(text: str) -> set[str]:
    # Strip <nowiki>, <pre>, <syntaxhighlight>, HTML comments before scanning
    cleaned = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    cleaned = re.sub(r"<(nowiki|pre|syntaxhighlight)\b[^>]*>.*?</\1>", "", cleaned, flags=re.DOTALL | re.IGNORECASE)
    found: set[str] = set()
    for match in re.finditer(r"\{\{\s*([^#|{}\[\]:]+?)\s*(?:\||\}\})", cleaned):
        raw = match.group(1).strip()
        if not raw or raw in MAGIC_WORDS_AND_PARSER_FUNCS:
            continue
        if raw.lower().startswith("template:"):
            raw = raw.split(":", 1)[1].strip()
        if raw.startswith(":"):
            continue
        found.add(raw)
    return found


def cmd_lint(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.is_file():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    # Strip non-rendered blocks for markup checks
    stripped = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    stripped = re.sub(r"<(nowiki|pre|syntaxhighlight)\b[^>]*>.*?</\1>", "", stripped, flags=re.DOTALL | re.IGNORECASE)

    lines = stripped.splitlines()

    # 1. H1 check (= Heading =)
    for lineno, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s*=[^=].*[^=]=\s*$", line):
            errors.append(f"Line {lineno}: Level-1 heading `=` is forbidden by Help:Style; start headings at `==`.")

    # 2. Links inside headings
    for lineno, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s*={2,6}.*\[\[.*\]\].*={2,6}\s*$", line):
            warnings.append(f"Line {lineno}: Heading contains a wiki link; Help:Style says to link on first mention in the section body instead.")

    # 3. First heading named About / Introduction
    first_h2 = re.search(r"^\s*==\s*(.+?)\s*==\s*$", stripped, flags=re.MULTILINE)
    if first_h2 and first_h2.group(1).strip().lower() in {"about", "introduction"}:
        warnings.append(f"First section heading is {first_h2.group(1)!r}; Help:Style advises omitting 'About'/'Introduction' as the first heading.")

    # 4. Absent extension tags (<ref>, <references>, <translate>, <templatestyles>)
    if re.search(r"<\s*ref(\s|>|/)", stripped, flags=re.IGNORECASE) or re.search(r"<\s*references\b", stripped, flags=re.IGNORECASE):
        errors.append("Found <ref> or <references/> tag, but the Cite extension is NOT installed on en.opensuse.org.")
    if re.search(r"<\s*translate\b", stripped, flags=re.IGNORECASE):
        errors.append("Found <translate> tag, but the Translate extension is NOT installed on en.opensuse.org.")
    if re.search(r"\{\{\s*#invoke:", stripped, flags=re.IGNORECASE):
        errors.append("Found {{#invoke:...}}, but Scribunto (Lua) is NOT installed on en.opensuse.org.")

    # 5. openSUSE spelling check (skip inside URLs/paths/templates where lowercase opensuse is normal)
    for lineno, line in enumerate(text.splitlines(), 1):
        # Remove URLs before checking spelling
        no_urls = re.sub(r"https?://\S+", "", line)
        for bad in re.findall(r"\b(?:OpenSUSE|openSuSE|OpenSuse|Opensuse|OPENSUSE)\b", no_urls):
            errors.append(f"Line {lineno}: Incorrect branding {bad!r}; Help:Style requires exact spelling 'openSUSE'.")

    # 6. Unsafe /dev/sda in dd/mkfs/fdisk/wipefs commands
    for lineno, line in enumerate(text.splitlines(), 1):
        if re.search(r"\b(dd|mkfs\S*|fdisk|parted|wipefs)\b.*/dev/(sd[a-z]\b|nvme0n1\b)", line):
            if not re.search(r"/dev/sdX\b", line):
                warnings.append(f"Line {lineno}: Destructive disk command targets a real device path; Help:Style recommends '/dev/sdX' placeholder.")

    # 7. Categories present
    if not re.search(r"\[\[\s*Category\s*:", stripped, flags=re.IGNORECASE):
        warnings.append("No [[Category:...]] found; Help:Category expects every article to belong to at least one category.")

    # 8. Chatbot wrappers and AI-slop tells
    for lineno, line in enumerate(text.splitlines(), 1):
        for pat in CHATBOT_WRAPPERS:
            if re.search(pat, line, flags=re.IGNORECASE):
                errors.append(f"Line {lineno}: Chatbot wrapper phrase detected ({line.strip()[:48]!r}); remove conversational filler from wiki prose.")

    slop_pat = re.compile(r"\b(" + "|".join(re.escape(w) for w in AI_SLOP_WORDS) + r")\b", flags=re.IGNORECASE)
    found_slop = sorted({m.group(1).lower() for m in slop_pat.finditer(stripped)})
    if found_slop:
        warnings.append(f"AI-slop puffery/filler word(s) found ({', '.join(found_slop)}); replace with plain, specific technical language.")

    if re.search(r"\bnot\s+just\b.{1,80}\bbut\s+also\b", stripped, flags=re.IGNORECASE | re.DOTALL):
        warnings.append("Staged 'not just ... but also' contrast detected; state the technical fact directly.")

    em_dash_count = stripped.count("\u2014")
    if em_dash_count > 2:
        warnings.append(f"Found {em_dash_count} em dashes; keep punctuation plain (commas, colons, parentheses, or separate sentences).")

    # 9. Forbidden Wikipedia-only templates
    templates = extract_template_names(text)
    for tpl in sorted(templates):
        low = tpl.lower()
        if low in FORBIDDEN_TEMPLATES:
            errors.append(f"Template {{{{{tpl}}}}}: {FORBIDDEN_TEMPLATES[low]}")

    # 10. Optional live template verification
    if args.verify_templates and templates:
        titles = [f"Template:{t}" for t in sorted(templates) if t.lower() not in FORBIDDEN_TEMPLATES]
        if titles:
            fetched = fetch_pages_content(args.lang, titles)
            existing_lower = {k.lower() for k, v in fetched.items() if v is not None}
            for t in sorted(templates):
                if t.lower() in FORBIDDEN_TEMPLATES:
                    continue
                if f"template:{t}".lower() not in existing_lower:
                    errors.append(f"Template {{{{{t}}}}} does not exist on {args.lang}.opensuse.org.")

    if errors:
        print("ERRORS:")
        for e in errors:
            print(f"  [ERROR] {e}")
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  [WARN]  {w}")
    if not errors and not warnings:
        print(f"PASS: {path} passed all openSUSE Wiki lint checks.")
    elif not errors:
        print(f"PASS WITH WARNINGS: {len(warnings)} warning(s) in {path}.")
    else:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s) in {path}.")
    return 1 if errors else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read-only openSUSE Wiki API helper and local wikitext linter."
    )
    parser.add_argument(
        "--lang",
        default="en",
        help="openSUSE Wiki language subdomain (default: en -> en.opensuse.org)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_page = sub.add_parser("page", help="Fetch page existence and wikitext")
    p_page.add_argument("title", help="Exact wiki page title (e.g. 'Help:Style')")
    p_page.add_argument("--max-chars", type=int, default=0, help="Truncate output after N chars (0 = full)")
    p_page.set_defaults(func=cmd_page)

    p_tpl = sub.add_parser("template", help="Verify Template:<name> exists and print its /doc or source")
    p_tpl.add_argument("name", help="Template name with or without 'Template:' prefix")
    p_tpl.set_defaults(func=cmd_template)

    p_cat = sub.add_parser("categories", help="List existing Category: pages matching a prefix")
    p_cat.add_argument("prefix", nargs="?", default="", help="Category name prefix (case-sensitive)")
    p_cat.add_argument("--limit", type=int, default=25, help="Maximum categories to list (default: 25)")
    p_cat.set_defaults(func=cmd_categories)

    p_search = sub.add_parser("search", help="Search pages on the wiki")
    p_search.add_argument("query", help="Search query string")
    p_search.add_argument("--namespace", type=int, default=None, help="Restrict to namespace ID (e.g. 0, 100=SDB, 102=Portal, 106=HCL)")
    p_search.add_argument("--limit", type=int, default=15, help="Maximum results (default: 15)")
    p_search.set_defaults(func=cmd_search)

    p_iw = sub.add_parser("interwikis", help="List configured interwiki prefixes")
    p_iw.add_argument("--all", action="store_true", help="Include non-openSUSE interwiki prefixes")
    p_iw.set_defaults(func=cmd_interwikis)

    p_lint = sub.add_parser("lint", help="Lint a local wikitext draft against openSUSE Wiki rules")
    p_lint.add_argument("file", help="Path to local wikitext file")
    p_lint.add_argument(
        "--verify-templates",
        action="store_true",
        help="Verify every transcluded {{Template}} exists on the live wiki",
    )
    p_lint.set_defaults(func=cmd_lint)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
