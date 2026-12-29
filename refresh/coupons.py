#!/usr/bin/env python3
"""Store coupons: a discount that shows up only at checkout is announced on the shop's own home page.

    python3 refresh/coupons.py --cat coffee,accessories        # shops of these categories
    python3 refresh/coupons.py --hosts hootam.co.il,ksp.co.il

Writes refresh/coupons.json: {host: {t, items: [{text, since}]}}. `since` is the first day the text was seen, so
the board can say which coupons are new. A shop that could not be read keeps its previous entry.
Read-only: one GET of each home page, no forms, no carts. check.py calls update() for the shops it checked.
"""
import argparse, concurrent.futures as cf, datetime, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

OUT = os.path.join(lib.REPO, "refresh", "coupons.json")
WORD = re.compile(r"קופון|קוד\s+הנחה|קוד\s*קופון|בקוד\b|\bcoupon\b|\bcode\b", re.I)
AMOUNT = re.compile(r"\d{1,2}\s*%|%\s*\d{1,2}|₪\s*\d{2,}|\d{2,}\s*(?:₪|ש[\"״]ח)")
# cart widgets and legal text mention coupons without offering one
NOISE = re.compile(r"הזן|הזינו|החל קופון|יש לך קופון|תקנון|ביטול עסקה|apply|enter|zip|postal|country", re.I)


def texts_of(page):
    page = re.sub(r"<(script|style|noscript|svg)\b.*?</\1>", " ", page, flags=re.S | re.I)
    out = []
    for chunk in re.split(r"<[^>]+>", page):
        s = re.sub(r"\s+", " ", html.unescape(chunk)).strip()
        if 8 <= len(s) <= 160 and WORD.search(s) and AMOUNT.search(s) and not NOISE.search(s) and s not in out:
            out.append(s)
    return out[:3]


def read_shop(host):
    try:
        r = lib.fetch("https://www.%s/" % host, timeout=20, tries=1)
        if r.status_code >= 400:
            r = lib.fetch("https://%s/" % host, timeout=20, tries=1)
        if r.status_code >= 400:
            return host, None
        return host, texts_of(r.text)
    except Exception:  # noqa
        try:
            r = lib.fetch("https://%s/" % host, timeout=20, tries=1)
            return host, texts_of(r.text) if r.status_code < 400 else None
        except Exception:  # noqa
            return host, None


def update(hosts, workers=8):
    data = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    today = datetime.date.today().isoformat()
    hosts = sorted({h for h in (x[4:] if x.startswith("www.") else x for x in hosts) if "." in h and not h.startswith(("aliexpress", "amazon", "facebook", "instagram"))})
    unread = []
    with cf.ThreadPoolExecutor(workers) as ex:
        for host, found in ex.map(read_shop, hosts):
            if found is None:
                unread.append(host)
                continue
            since = {x["text"]: x["since"] for x in data.get(host, {}).get("items", [])}
            data[host] = {"t": today, "items": [{"text": s, "since": since.get(s, today)} for s in found]}
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    return {h: data[h]["items"] for h in hosts if h in data and data[h]["items"]}, unread


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cat", default="")
    ap.add_argument("--hosts", default="")
    a = ap.parse_args()
    hosts = [h for h in a.hosts.split(",") if h]
    if a.cat:
        import check
        items, cats = check.load_board()
        slug = {c["key"]: c.get("slug") for c in cats}
        want = None if a.cat == "all" else set(a.cat.split(","))
        for it in items:
            if not it.get("hidden") and (want is None or slug.get(it.get("cat")) in want):
                hosts += [lib.host_of(u) for _, u, _ in check.refs_of(it) if u.startswith("http")]
    found, unread = update(hosts)
    for h, items_ in found.items():
        print(h, [x["text"] for x in items_])
    print("shops with a coupon:", len(found), "| could not read:", len(unread), ",".join(unread))
