# Refresh — מחירים, קישורים, תמונות וחנויות

The board's data goes stale (prices change, products sell out, links die). This folder is the refresh machinery.

## Layers
1. **Deterministic check** — `python3 refresh/check.py --cat <slug,slug|all> [--max-age DAYS] [--ids A1,B2]`
   For every URL of every visible product (`link`, `stores[].l`, `parts[].l`): fetches the page (plain HTTP first; **real headless Chrome** when
   a site is Cloudflare/JS-walled), classifies it (`ok / dead / moved / blocked / noprice / error`), reads live price + stock + sale
   (JSON-LD → Shopify `.js` → meta → markup (low confidence, never auto-applied)), and compares our local image with the page's main image.
   Writes `refresh/status.json` (only the checked items are replaced; `prev` keeps the previous live price).
   `build.py` overlays it: store price ← live price when it's an ILS page, parsed with high confidence and within ±35% of the source price
   (the source price stays in `p0` / `price0`; bigger jumps are flagged, not applied). Cards show "✓ נבדק לפני N ימים", ▲▼ "עודכן מ־₪X", 🏷 sale, 🔴 dead link, ⚠️ out of stock, 🖼 image check, ❔ not verified.
   Foreign-currency pages (USD…) are never auto-applied.
   politeness: ≥1.2s between requests per host, 6.5s for bpatent.
2. **Agent pass (judgement)** for what the script can't decide (`blocked`, `noprice`, `unsure`, `img_diff`, big jumps, dead links) and for items checked >30 days ago: re-verify in a real browser and fix the source. A refresh only refreshes: it does NOT search for alternatives (that is a research request, see RESEARCH-REQUESTS.md).
3. **Shop coupons** (`refresh/coupons.py`, run by `check.py` for the shops it checked): a discount that applies only at checkout is read from the shop's home page into `refresh/coupons.json`; the board shows coupons first seen in the last 30 days. Text only: a coupon drawn inside a banner image, or a shop that blocks scripts, needs a look in the browser during the agent pass (add it to `coupons.json` by hand).
4. **Board**: the category's "⋯ פעולות" menu (and the "🔄 רענון" chip when something is off) writes `/requests/<id>` with `reason:"refresh"`, `mode:"check"`. `python3 refresh/refresh_requests.py` lists them; `… run` executes the deterministic part. What the board reports: broken links, out of stock, sharp price drop (15% or more), new coupons.

Order of a refresh: `check.py` → `build.py` → commit (message in English) + push → mark requests done.
