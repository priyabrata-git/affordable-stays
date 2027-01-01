<div align="center">

# 🏕️ Offbeat Stays

### Offbeat stays for offbeat travellers

**Govt-owned stays in West Bengal — and the lesser-known holiday homes the crowd hasn't found yet.**

[![Live site](https://img.shields.io/badge/🌐_travel.priyabrata.fun-LIVE-1b2340?style=for-the-badge)](https://travel.priyabrata.fun)
[![Stays](https://img.shields.io/badge/254-stays-c93e16?style=for-the-badge)](https://travel.priyabrata.fun)
[![Govt & municipal](https://img.shields.io/badge/135-govt_%26_municipal-2e7d32?style=for-the-badge)](https://travel.priyabrata.fun)
[![Photos](https://img.shields.io/badge/231-with_exact_photos-f5d98b?style=for-the-badge)](https://travel.priyabrata.fun)

[**▶ Open Offbeat Stays — travel.priyabrata.fun**](https://travel.priyabrata.fun)

<img src="https://travel.priyabrata.fun/og-share.jpg" width="100%" alt="Offbeat Stays — govt-owned stays in West Bengal"/>

</div>

---

## What is this?

**Offbeat Stays** is a map + feed of **254 affordable, lesser-known stays**, mostly in **West Bengal** (205) and Odisha (34), built for travellers who prefer forest lodges, youth hostels and quiet government guest houses over crowded hotel strips.

**135 stays are government & municipal** — West Bengal youth hostels, WBFDC forest lodges, Benfish/WBSFDC fisheries stays, PWD inspection bungalows, WBTDCL tourism properties, zilla parishad and municipality holiday homes. The rest are staff-society, co-operative, mission and small private holiday homes that rarely appear on booking sites.

Tariffs start from **₹150**. Every stay aims to carry the things a traveller actually needs before booking: an exact photo, tariff, phone/email, address, Google rating, nearby places, and a **direct official booking link** — no OTA middleman.

## Highlights

- 🗺️ **Feed + Map** — editorial explore feed and a MapLibre/OpenFreeMap map of India with photo markers, clustering and India-framed entry
- 🏛️ **Govt filter** — one tap to only government & municipal stays; search understands *fisheries, forest, panchayat, youth hostel, মৎস্য, বন, সরকারি* and operator names
- 📸 **Exact photos only** — 231/254 stays with verified whole-property photos; lookalikes and wrong-property images are rejected, never guessed
- ⭐ **Live ratings** — Google ratings refreshed by a Cloudflare Worker in daily batches, unrated stays first
- 📖 **English + বাংলা** — every stay overview in both languages
- 🎟️ **Book direct** — exact official booking page per stay where one exists; call/email/Google Maps alongside
- ✨ **Liquid-glass UI** — Apple-style glass, floating bottom navigation, dark + day modes, spring motion, haptics, reduced-motion support
- 📱 **Installable PWA** — offline shell, service worker, pull-to-refresh, fullscreen photo viewer with original-resolution images

## By the numbers

| | |
|---|---|
| Stays | **254** |
| Government & municipal | **135** |
| With exact photos | **231** |
| West Bengal / Odisha / elsewhere | 205 / 34 / 15 |
| Tariffs from | **₹150** |
| Languages | English · বাংলা |

## Tech

- **Vanilla HTML/CSS/JavaScript** — no framework; one built page, GPU-only transform/opacity motion for low-end phones
- **MapLibre GL + OpenFreeMap** tiles, custom photo markers and clustering
- **Python build pipeline** — `source/build_stays.py` injects `data/*.json` into `source/stays_template.html`
- **Cloudflare** — R2 image CDN (thumbs/card/original variants), Workers for ratings + new-post watch, KV storage
- **Vercel** — production hosting at [travel.priyabrata.fun](https://travel.priyabrata.fun)
- **SEO** — canonical, Open Graph/Twitter cards, JSON-LD (WebSite/CollectionPage/FAQ/ItemList), sitemap, robots

## Repository layout

```text
source/   stays_template.html + build_stays.py (the app + builder)
data/     stays, overviews (EN/BN), nearby, govt classification, photos
public/   built site (text assets; pin thumbnails, fonts and OG image
          are served from the live CDN and not duplicated here)
apply_seo.py   idempotent SEO/meta/JSON-LD patcher
```

## Data sources & honesty rules

Stay details are compiled from official operator pages (WB Youth Services, WBFDC, Benfish/WBSFDC, PWD, WBTDCL, municipalities, zilla parishads), public holiday-home directories, Google Maps listings and community travel posts. Rules the data follows:

- Exact property only — similar names are treated as traps and rejected
- Uncertain photos/details are flagged or left blank, never invented
- No rating is shown unless it comes from the live ratings worker
- Booking links go to the stay's own official page, not an aggregator

## Live

🌐 **[travel.priyabrata.fun](https://travel.priyabrata.fun)** — *Offbeat stays for offbeat travellers.*

Built by [Priyabrata Nandi](https://github.com/priyabrata-git) from Bankura, West Bengal. 🦉
