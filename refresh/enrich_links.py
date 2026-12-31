#!/usr/bin/env python3
"""Cards added to the board with only a link wait for their details.

    python3 refresh/enrich_links.py            list the waiting cards
    python3 refresh/enrich_links.py apply ID details.json
        details.json: {"name", "price", "desc", "dims", "sub", "store", "orderBy", "tags": [], "images": ["https://…"]}
        Downloads the pictures into img/, writes the details onto the card and clears the waiting mark.
        Commit and push img/ afterwards, or the board shows broken pictures.
"""
import json, os, sys, time, urllib.parse, urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = "https://home-picks-47450-default-rtdb.europe-west1.firebasedatabase.app/picks/_catalog/items"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36",
      "Accept": "image/avif,image/webp,image/*,*/*;q=0.8"}
EXT = {b"\xff\xd8\xff": "jpg", b"\x89PNG": "png", b"RIFF": "webp", b"GIF8": "gif"}
MAX_IMAGES = 6


def call(url, data=None, method="GET"):
    req = urllib.request.Request(url, data=data, method=method)
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def waiting():
    items = call(DB + ".json") or {}
    return {k: v for k, v in items.items() if isinstance(v, dict) and v.get("pending") and not v.get("deleted")}


def download(url, item_id, n):
    """Return the repo-relative path, or None when the shop refuses or sends something that is not a picture."""
    try:
        parts = urllib.parse.urlsplit(url)
        req = urllib.request.Request(url, headers={**UA, "Referer": f"{parts.scheme}://{parts.netloc}/"})
        with urllib.request.urlopen(req, timeout=30) as res:
            blob = res.read(8_000_000)
    except Exception as err:  # noqa: BLE001 - a missing picture must not lose the other details
        print(f"  picture {n}: {err}", file=sys.stderr)
        return None
    ext = next((e for magic, e in EXT.items() if blob.startswith(magic)), None)
    if not ext:
        print(f"  picture {n}: not an image", file=sys.stderr)
        return None
    safe = "".join(c for c in item_id if c.isalnum() or c in "-_")
    path = f"img/ln-{safe}-{n}.{ext}"
    with open(os.path.join(REPO, path), "wb") as out:
        out.write(blob)
    return path


def apply(item_id, details_file):
    current = call(f"{DB}/{urllib.parse.quote(item_id)}.json")
    if not current:
        sys.exit(f"no such card: {item_id}")
    with open(details_file, encoding="utf-8") as f:
        new = json.load(f)
    patch = {k: new[k] for k in ("name", "price", "desc", "dims", "sub", "store", "orderBy") if new.get(k) not in (None, "")}
    imgs = [p for n, u in enumerate((new.get("images") or [])[:MAX_IMAGES], 1) if (p := download(u, item_id, n))]
    if imgs:
        patch.update(img=imgs[0], imgs=imgs)
    old_tags = [t for t in current.get("tags") or [] if not t.startswith("⏳")]
    patch.update(id=item_id, tags=old_tags + [t for t in new.get("tags") or [] if t not in old_tags],
                 pending=False, enrichedAt=int(time.time() * 1000))
    call(f"{DB}/{urllib.parse.quote(item_id)}.json", json.dumps(patch).encode(), "PATCH")
    print(f"{item_id}: {', '.join(sorted(patch))} ({len(imgs)} pictures)")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "apply":
        apply(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 1:
        for key, item in waiting().items():
            print(key, item.get("cat"), item.get("link"))
    else:
        sys.exit(__doc__)
