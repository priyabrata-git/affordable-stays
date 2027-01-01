#!/usr/bin/env python3
"""Build stays.html (single file, embedded data; MapLibre GL is bundled locally) into the Vercel deploy folder.
Markers: glass photo circle + name growing with zoom (user 2026-12-31 v4).
Card images use images/card/ (640w), markers images/thumbs/ (128px),
detail hero the original — scroll/map decode stays cheap."""
import json, os, re, shutil, pathlib

ROOT = pathlib.Path(__file__).parent
DATA = ROOT.parent / "data"
DEPLOY = ROOT.parent / "public"
DEPLOY.mkdir(exist_ok=True)
ASPECTS = json.loads((DATA / "photo_aspects.json").read_text())

stays = json.loads((DATA / "stays_enriched.json").read_text())
# Ratings sidecar (Maps harvest, alongside photos): any of these files may
# carry recorded ratings; entries with a rating fill gmaps.rating/reviews
# so the UI shows them automatically on next build. Accepted shapes:
# list of {stay|name, rating, reviews} or {name: {rating, reviews}}.
# Stays with no recorded rating stay untouched (UI shows nothing).
_rated = 0
for _fn in ("ratings.json", "photo-harvest/ratings.json",
            "photo-harvest/ratings-todo.json"):
    _f = DATA / _fn
    if not _f.exists():
        continue
    _data = json.loads(_f.read_text())
    _entries = ([{"stay": k, **(v or {})} for k, v in _data.items()]
                if isinstance(_data, dict) else _data)
    _by_name = {s["name"]: s for s in stays}
    for _e in _entries:
        if not isinstance(_e, dict) or _e.get("rating") is None:
            continue
        _s = _by_name.get(_e.get("stay") or _e.get("name"))
        if _s is None:
            continue
        _s.setdefault("gmaps", {})
        _s["gmaps"]["rating"] = _e["rating"]
        if _e.get("reviews") is not None:
            _s["gmaps"]["reviews"] = _e["reviews"]
        _rated += 1
if _rated:
    print(f"ratings sidecar merged: {_rated} stays")
ranked = {v["name"]: v["photos"] for v in
          json.loads((DATA / "photos_ranked.json").read_text()).values()}
# Overviews sidecar (harvest audit): {slug|name: {en, bn, facts}} or list of
# {slug|name|stay, en, bn, facts}. overviews.json is the seed layer;
# photo-harvest/overviews.json (harvest output) overwrites it per stay.
_overviews = {}
for _fn in ("overviews.json", "photo-harvest/overviews.json"):
    _f = DATA / _fn
    if not _f.exists():
        continue
    _data = json.loads(_f.read_text())
    if isinstance(_data, dict):
        _overviews.update(_data)
    else:
        for _e in _data:
            if isinstance(_e, dict):
                _k = _e.get("slug") or _e.get("name") or _e.get("stay")
                if _k:
                    _overviews[_k] = _e
if _overviews:
    print(f"overviews sidecar: {len(_overviews)} stays")
# Overviews sidecar: {slug: {en, bn, facts, source, sourceUrl}} from FB post
# full-caption audit. Merged as s["overview"] for the EN/BN description card.
_overviews = {}
_ovf = DATA / "overviews.json"
if _ovf.exists():
    _overviews = json.loads(_ovf.read_text())
# Nearby sidecar (fetch_nearby.py): {slug: {school,hospital,visiting,
# airport,bus,rail,metro,cities}} precomputed, merged as s["nearby"].
_nearby = {}
_nbf = DATA / "nearby.json"
if _nbf.exists():
    _nearby = json.loads(_nbf.read_text())
    print(f"nearby sidecar: {len(_nearby)} stays")
# Govt classification sidecar (classify_govt.py -> govt.json):
# {stays: {slug: {govt, kind, operator}}} merged as s["govt"]/s["govtOp"].
_govt = {}
_gvf = DATA / "govt.json"
if _gvf.exists():
    _govt = json.loads(_gvf.read_text()).get("stays", {})
    print(f"govt sidecar: {sum(1 for v in _govt.values() if v.get('govt'))} govt stays")
seen = set()
_ar_cache = {}
for s in stays:
    slug = re.sub(r"[^a-z0-9]+", "-", s["name"].lower()).strip("-")[:48] or "stay"
    base, n = slug, 2
    while slug in seen:
        slug = f"{base}-{n}"; n += 1
    seen.add(slug)
    s["id"] = slug
    _ov = _overviews.get(slug) or _overviews.get(s["name"])
    if _ov:
        s["overview"] = {k: _ov[k] for k in ("en", "bn", "facts") if _ov.get(k)}
    if slug in _overviews:
        s["overview"] = _overviews[slug]
    if slug in _nearby:
        s["nearby"] = _nearby[slug]
    _g = _govt.get(slug) or {}
    s["govt"] = bool(_g.get("govt"))
    if s["govt"] and _g.get("operator"):
        s["govtOp"] = _g["operator"]
    photos = ranked.get(s["name"], [])
    # v51 logomorph: photo aspect lets the clone match marker/hero
    # cover zoom exactly before the hero image has loaded
    def _ar(fn):
        if fn not in _ar_cache:
            try:
                from PIL import Image as _Im
                with _Im.open(ROOT / "images" / fn) as _im:
                    _ar_cache[fn] = round(_im.size[0] / _im.size[1], 3)
            except Exception:
                _ar_cache[fn] = ASPECTS.get(fn, 1.333)
        return _ar_cache[fn]
    s["photos"] = [{"src": "stays-images/" + ph["file"], "rank": ph["rank"],
                    "ar": _ar(ph["file"])} for ph in photos]
    if photos:
        s["image_local"] = "stays-images/" + photos[0]["file"]
    elif s.get("image_local"):
        s["image_local"] = "stays-images/" + pathlib.Path(s["image_local"]).name

# v46 perf: strip fields the UI never reads (~110 KB off the payload)
# v68: heavy text split into inert JSON blob (lazy parse) +
# strip every field the UI never reads
_heavy = {}
for s in stays:
    _h = {}
    for _k in ("overview","nearby","details"):
        if s.get(_k): _h[_k] = s.pop(_k)
    if _h: _heavy[s["id"]] = _h
    if s.get("post_urls_all"):
        s["post_urls_all"] = [u for u in s["post_urls_all"]
                              if u and "facebook.com" in u]
    if not s.get("post_urls_all"): s.pop("post_urls_all", None)
    for _k in ("source_note","phone_discrepancy","booking_deep_link_note",
               "post_date_latest",
               "gmaps_check_note","image_source","image_url",
               "post_url_primary","geo_note",
               "gmaps_not_found","type"):
        s.pop(_k, None)
    if isinstance(s.get("popularity"), dict):
        s["popularity"] = {k: s["popularity"][k] for k in
            ("score","google_rating","google_reviews")
            if s["popularity"].get(k) is not None}
    if isinstance(s.get("gmaps"), dict):
        s["gmaps"] = {k: s["gmaps"][k] for k in
            ("rating","reviews","url","phone","address","website")
            if s["gmaps"].get(k) is not None}
    _g = s.get("gmaps") or {}
    for _k in ("note","name_on_maps","place_id","rating_source","rating_checked_at"):
        _g.pop(_k, None)
    _pop = s.get("popularity") or {}
    for _k in ("sources","score_missing_data","youtube_mentions"):
        _pop.pop(_k, None)
template = (ROOT / "stays_template.html").read_text()
assert "__DATA__" in template
html = template.replace("__DATA__", json.dumps(stays, ensure_ascii=False, separators=(",", ":")).replace("</script", "<\\/script"))
html = html.replace("__HEAVY__", json.dumps(_heavy, ensure_ascii=False, separators=(",", ":")).replace("</script", "<\\/script"))  # v68
html = html.replace("__INDIA__", (DATA / "india-outline.json").read_text())
html = html.replace("__PIN_THUMBS__", json.dumps(json.loads((DATA / "pin_thumbnails.json").read_text()), ensure_ascii=False, separators=(",", ":")))
# generate missing thumbs/card variants for newly gathered photos
try:
    from PIL import Image
    for img in (ROOT / "images").glob("*.jpg"):
        for sub, size in (("thumbs", (128, 128)), ("card", (640, 640)), ("card480", (480, 480))):  # v68
            dst = ROOT / "images" / sub / img.name
            if not dst.exists():
                dst.parent.mkdir(exist_ok=True)
                im = Image.open(img).convert("RGB")
                if sub == "thumbs":
                    im = im.resize((128, 128)) if False else im
                    w, h = im.size; side = min(w, h)
                    im = im.crop(((w-side)//2, (h-side)//2, (w+side)//2, (h+side)//2)).resize((128, 128))
                else:
                    im.thumbnail(size)  # v68
                im.save(dst, quality=82)
    # WebP variants for card/thumbs (template references .webp, jpg fallback
    # via onerror). Regenerate when the jpg variant is newer.
    for sub, q in (("thumbs", 70), ("card", 68), ("card480", 62)):  # v68
        for img in (ROOT / "images" / sub).glob("*.jpg"):
            dst = img.with_suffix(".webp")
            if not dst.exists() or dst.stat().st_mtime < img.stat().st_mtime:
                Image.open(img).convert("RGB").save(dst, "WEBP", quality=q, method=6)
except ImportError:
    pass
img_dir = DEPLOY / "stays-images"
if (ROOT / "images").exists():
    img_dir.mkdir(exist_ok=True)
    for img in (ROOT / "images").glob("*.jpg"):
        shutil.copy2(img, img_dir / img.name)
    for sub in ("thumbs", "card", "card480"):
        d = img_dir / sub; d.mkdir(exist_ok=True)
        for img in (ROOT / "images" / sub).glob("*.jpg"):
            shutil.copy2(img, d / img.name)
        for img in (ROOT / "images" / sub).glob("*.webp"):
            shutil.copy2(img, d / img.name)

assert not re.search(r"sk\.[A-Za-z0-9_-]{10,}", html), "secret token in output!"
out = DEPLOY / "stays.html"
out.write_text(html)
(DEPLOY / "index.html").write_text(html)
print(f"wrote {out} ({len(html)/1024:.0f} KB), {len(stays)} stays, "
      f"{sum(1 for s in stays if s.get('image_local'))} photo markers, "
      f"{len(list(img_dir.glob('*.jpg')))} images")
