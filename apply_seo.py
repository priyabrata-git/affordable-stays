#!/usr/bin/env python3
"""Apply SEO head/manifest/robots/sitemap/OG to a Version2 source root.
Usage: python3 apply_seo.py <source-root>   # contains public/ and source/
Idempotent. Head-only: no UI/animation/glass/filter changes.
Counts verified 2027-01-01 from stays_enriched.json: 254 stays, 135 govt/municipal-booked,
205 West Bengal, 34 Odisha, tariffs from Rs150 (244 priced, median min 600).
Update copy when counts materially change."""
import json, os, re, shutil, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
TITLE = "Govt-Owned Stays in West Bengal | Offbeat Stays"
DESC = "135 government &amp; municipal stays in West Bengal &amp; beyond — youth hostels, forest lodges, fisheries, PWD &amp; municipal guest houses from ₹150. Book direct."
OG_TITLE = "Govt-owned stays in West Bengal — Offbeat stays for offbeat travellers"
OG_DESC = "Offbeat Stays lists 254 stays, 205 in West Bengal and 135 government/municipal-booked: youth hostels, WBFDC forest lodges, fisheries guest houses, PWD bungalows and municipal holiday homes from ₹150, with exact photos, ratings, nearby places and direct official booking links in English and Bengali."
URL = "https://travel.priyabrata.fun/"
IMG = URL + "og-share.jpg"
JSONLD = {
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "WebSite", "@id": URL + "#website", "url": URL,
     "name": "Offbeat Stays",
     "alternateName": ["Offbeat stays for offbeat travellers", "Govt-owned stays in West Bengal", "Government guest houses in West Bengal"],
     "description": "Government-owned stays in West Bengal — youth hostels, forest lodges, fisheries, PWD and municipal guest houses — plus offbeat stays across India, from ₹150.",
     "areaServed": [{"@type": "State", "name": "West Bengal"}, {"@type": "Country", "name": "India"}],
     "inLanguage": ["en", "bn"]},
    {"@type": "CollectionPage", "@id": URL + "#collection", "url": URL,
     "name": "Govt-Owned Stays in West Bengal",
     "description": "Government guest houses in West Bengal for the public and offbeat travellers: youth hostels, WBFDC forest lodges, WBSFDC/Benfish fisheries stays, PWD bungalows, WBTDCL and municipal holiday homes across Darjeeling, Purba Medinipur, Kalimpong, Jalpaiguri, Birbhum, Purulia, Bankura, Jhargram and Kolkata, with photos, ratings, nearby places and direct official booking links. India-wide offbeat stays included.",
     "isPartOf": {"@id": URL + "#website"},
     "primaryImageOfPage": IMG, "inLanguage": ["en", "bn"],
     "about": ["govt owned stays in West Bengal", "government guest houses West Bengal", "youth hostels West Bengal", "forest lodges West Bengal", "fisheries guest houses", "PWD bungalows", "municipal holiday homes", "offbeat stays India"]},
    {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [
      {"@type": "Question", "name": "Where can I find government-owned stays in West Bengal?",
       "acceptedAnswer": {"@type": "Answer", "text": "Offbeat Stays lists 135 government & municipal-booked stays, mostly in West Bengal: youth hostels, WBFDC forest lodges, fisheries guest houses, PWD bungalows and municipal holiday homes, each with direct official booking links where available."}},
      {"@type": "Question", "name": "Are West Bengal youth hostels and forest lodges open to the public?",
       "acceptedAnswer": {"@type": "Answer", "text": "Yes — West Bengal youth hostels, forest lodges and most government guest houses listed here can be booked by the public through their official portals; tariffs start from ₹150."}},
      {"@type": "Question", "name": "Which districts of West Bengal are covered?",
       "acceptedAnswer": {"@type": "Answer", "text": "205 stays across West Bengal districts including Darjeeling, Purba Medinipur (Digha), Kalimpong, Jalpaiguri, Birbhum, Purulia, Bankura, Jhargram, Alipurduar and Kolkata, plus stays in Odisha and other states."}}]},

    {"@type": "ItemList", "@id": URL + "#stays", "name": "Offbeat stays",
     "numberOfItems": 254, "itemListOrder": "https://schema.org/ItemListUnordered"}
  ]
}
BLOCK = f'''<!-- seo:v136 -->
<link rel="canonical" href="{URL}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="Priyabrata">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Offbeat Stays">
<meta property="og:title" content="{OG_TITLE}">
<meta property="og:description" content="{OG_DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Govt-owned stays in West Bengal — Offbeat Stays, 135 government & municipal guest houses, youth hostels and forest lodges from ₹150">
<meta property="og:locale" content="en_IN">
<meta property="og:locale:alternate" content="bn_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{OG_TITLE}">
<meta name="twitter:description" content="135 government &amp; municipal stays in West Bengal — youth hostels, forest lodges, fisheries &amp; PWD guest houses from ₹150. Book direct.">
<meta name="twitter:image" content="{IMG}">
<meta name="twitter:image:alt" content="Offbeat stays for offbeat travellers — 254 stays, 135 govt/municipal, from ₹150">
<script type="application/ld+json">{json.dumps(JSONLD, ensure_ascii=False, separators=(',', ':'))}</script>
<!-- /seo:v136 -->
'''

NOSCRIPT = """<!-- seo-noscript:v136 -->
<noscript><main>
<h1>Govt-Owned Stays in West Bengal — Offbeat Stays</h1>
<p>Offbeat stays for offbeat travellers. 254 stays listed, 205 in West Bengal and 135 government/municipal-booked: youth hostels, WBFDC forest lodges, WBSFDC and Benfish fisheries guest houses, PWD bungalows, WBTDCL tourism properties and municipal holiday homes, from ₹150, with photos, ratings, nearby places and direct official booking links in English and Bengali.</p>
<p>West Bengal districts covered include Darjeeling, Purba Medinipur (Digha), Kalimpong, Jalpaiguri, Birbhum, Purulia, Bankura, Jhargram, Alipurduar, South 24 Parganas, Howrah, Cooch Behar, Malda, Nadia, Murshidabad and Kolkata. Stays in Odisha and other Indian states are also listed.</p>
<h2>Government guest houses in West Bengal — questions</h2>
<p><strong>Where can I find government-owned stays in West Bengal?</strong> Offbeat Stays lists 135 government & municipal-booked stays, mostly in West Bengal: youth hostels, WBFDC forest lodges, fisheries guest houses, PWD bungalows and municipal holiday homes, each with direct official booking links where available.</p>
<p><strong>Are West Bengal youth hostels and forest lodges open to the public?</strong> Yes — West Bengal youth hostels, forest lodges and most government guest houses listed here can be booked by the public through their official portals; tariffs start from ₹150.</p>
<p>Please enable JavaScript to browse the map, photos and booking links.</p>
</main></noscript>
<!-- /seo-noscript:v136 -->
"""

def patch_html(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<!-- seo:v136 -->.*?<!-- /seo:v136 -->\n', '', s, flags=re.S)
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'<!-- seo-noscript:v136 -->.*?<!-- /seo-noscript:v136 -->\n', '', s, flags=re.S)
    s = re.sub(r'(<body[^>]*>)', r'\1\n' + NOSCRIPT, s, count=1)
    assert '</title>' in s
    s = s.replace('</title>\n', '</title>\n' + BLOCK, 1)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched', path)
for rel in ['public/index.html', 'public/stays.html', 'source/stays_template.html']:
    p = os.path.join(ROOT, rel)
    if os.path.exists(p): patch_html(p)
# manifest
mp = os.path.join(ROOT, 'public/stays-manifest.webmanifest')
m = json.load(open(mp))
m.update({
  "name": "Offbeat stays for offbeat travellers",
  "short_name": "Offbeat stays",
  "description": "Govt-owned stays in West Bengal — youth hostels, forest lodges, fisheries, PWD and municipal guest houses, from ₹150. Offbeat stays across India.",
  "lang": "en",
  "categories": ["travel", "lifestyle"],
  "id": "/",
  "scope": "/"
})
json.dump(m, open(mp, 'w'), indent=2, ensure_ascii=False)
print('patched', mp)
# robots + sitemap + og image into public/
for name in ['robots.txt', 'sitemap.xml', 'og-share.jpg']:
    src = os.path.join(HERE, name)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(ROOT, 'public', name)); print('copied', name)
print('SEO patch done. Bump sw.js VERSION in the v136 deploy batch.')
