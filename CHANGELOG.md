## v136 (2027-01-01)
- Photos 215→231/254 exact (youth hostels, Maa Kankali, Sagarika, treg/browser hunt; remaining flagged, no lookalikes). Ratings worker-only, embedded ratings unchanged.
- Corner radius lil less rounded (actual was sheet clip 40 / hero 20 / desktop 40): mobile sheet/CTA/clip 32px, hero/photostrip 18px, desktop sheet 32px; morph/clip synced. SEO leads West Bengal: Govt-Owned Stays in West Bengal, government guest houses, youth hostels/forest lodges/fisheries/PWD/municipal, FAQ JSON-LD + noscript intro.
- SEO/share brand Offbeat Stays: title/meta/OG/Twitter/manifest/JSON-LD, canonical, robots, sitemap, 1200x630 og-share card. Motto unchanged.
- Govt badge definite flips: Murshidabad Bhavan + Hotel Himalaya govt, IACS Guest Lodge badge removed → 135 govt (user final: keep 135 municipal-booked; SEO wording government & municipal, not all owned).

## v135 (2027-01-01)
- Ratings overlay: frontend fetches fresh ratings from stays-ratings Cloudflare Worker (30 free treg Google Maps calls/day, unrated first, repeating cycle; Uttam FB watch twice daily queue-only) and merges into stays before re-render; embedded ratings remain offline fallback.

## v134 (2027-01-01)
- Removed the OpenFreeMap / OpenMapTiles / OpenStreetMap attribution bar from the map in all views (custom credits element removed; attribution controls hidden).

## v133 (2027-01-01)
- Day mode is now the default theme: first load / cleared browsing data opens in light, ignoring system prefers-color-scheme (head script + system-change listener removed). Choosing night persists in localStorage across sessions until browsing data is deleted.

## v132 (2027-01-01)
- Favicon black border strengthened for small-size visibility: flush outer ring (~1.25px at 64px) + dilated element outlines (home, tree, sun, aeroplane, dotted arc, birds) with boosted colour/contrast; same flat full-circle design, all icon slots regenerated.

## v131 (2027-01-01)
- Flat favicon (large home, tree, aeroplane with dotted arc, birds, sun; thin black borders, no glass) full-circle at standard sizes: ICO 16/32/48/64, SVG, Apple 180, manifest 192/512. Replaces Glass 2 favicon.

## v130 (2027-01-01)
- Map search + navbar glass parameters exactly as Feed (blur, refraction, transparency) in day + dark, all sizes: removed desktop-Map glass overrides (v128/v129) so Map inherits Feed material; geometry/toggle unchanged.

## v129 (2027-01-01)
- Desktop Map only: middle refraction tune — displacement 36/32→25/23 (visible bend, no satellite mirroring), saturate 175→145%, blur .6→1.2px, fill .14/.16→.22/.24 for legibility over satellite/dark ocean, stronger text/placeholder halo. Transparency kept. Mobile/Feed untouched.

## v128 (2027-01-01)
- Desktop Map only: search bar + navbar true liquid glass — fill .70→.14/.16 (more transparent than feed .25), stronger SVG displacement refraction (lens-search-strong scale 36, lens-nav-strong 32), bright rim/contour, text halo. Mobile and Feed untouched.

## v127 (2027-01-01)
- Glass 2 liquid-glass favicon (frosted sphere, India outline, coral pin) full-circle at standard sizes: ICO 16/32/48/64, SVG, Apple 180, manifest 192/512.

## v126 (2027-01-01)
- Desktop only: day/night toggle no longer splits into the two map buttons. Switching to Map it merges into the search bar as the bar expands as is, then the two map buttons (satellite/layers + locate) appear by crossfade. Mobile split animation untouched.

## v125 (2027-01-01)
- Desktop Map initial India fitted whole (to 37.1N) below search/filter keys; mobile camera unchanged. Restored Version2 after v115 old-lineage clobber.

## v124 (2027-01-01)
- Desktop search fills header in both views; theme split preserved.
- Desktop India overview uses symmetric safe padding above and below; mobile camera unchanged.

## v123 (2027-01-01)
- Rounder map sheet outline (40–44px), faster close (475ms nominal), independently timed 940ms glass control split with a visible liquid neck and damped bounce. Map rendering unchanged.

## v122 (2027-01-01)

- Reveal glass labels as the map zooms in, dim the area outside India and add satellite imagery.
- Split the theme control into layers and location in Map. Restore the theme control in Feed.
- Add stay sharing, the India-to-stay camera transition and a phone number chooser.
- Put Share and Google Maps beside the right-aligned booking button.
- Shorten the card return, stabilize its close button, support sliding the language switch and add a soft expansion pulse on compatible phones.

## v121 (2027-01-01)

- Switch to locally bundled MapLibre GL with OpenFreeMap streets and inline credits.
- Align cluster photos to their actual stay positions. Reproject visible markers from the rendered camera.
- Prepare a local India overview plus the West Bengal flyout during startup. Allow touch interruption.
- Reveal the feed, navigation and brand together as the intro ends.

## v120 (2027-01-01)

- Shared map marker layer, buffered viewport updates and local cover previews.
- West Bengal and last-selected stay entry cameras, with interruptible zoom.
- Stable glass while panning, clearer control spacing and stronger tap feedback.
- Responsive filter strip and secondary Google Maps action left of booking.
- Route vector requests through native caching to avoid duplicate storage.

# v119 — Photo viewer indicator

- Retain only the numeric photo counter; remove overlapping pagination dots.

# v117 — Glass and map motion repair

- Single accessible search input; removed a visually duplicated label.
- Search stays open in both views. Its left edge is anchored; the width grows
  into the theme control's slot in Map and returns in Feed. The theme control
  sits 10px above Location on Map. Search width follows the same spring as
  the nav pill, including interrupted/reversed gestures.
- Added a light blur after optical refraction. The nav material no longer
  switches during a tab transition or map movement.
- Separated the Feed/Map spring from the West Bengal-to-India camera move.
  Staged camera reset while obscured; rapid reversal retains live camera.
- Removed full-canvas CSS motion blur, deferred regrouping/sizing to camera
  settle, reused the cached cluster plan on panning, and stopped appending
  offscreen feed cards while Map is active.
- Preserved v116 data, icons, map style, card springs and dark/light themes.
  The cloud browser still cannot verify actual detailed WebGL2 rendering
  or physical-device frame rate.

# v116 — Motion, map and glass refinement

- Relocated the government badge to a consistent photo overlay and aligned
  address lines independent of government status.
- Neutral OLED black dark mode, elevated neutral cards, quieter iOS-inspired
  day/night surfaces, compact controls and Fluent UI icons (MIT).
- Optical rim displacement profiles for circle, capsule and search lenses;
  lighter fallback during movement and for unsupported browsers.
- Anchored the location control and refined navigation pill feedback.
- Real West Bengal-to-India map camera entry, progressive administrative
  boundaries, roads, transit and landmark visibility; native map inertia.
- 215 local marker photos with stable placeholder geometry, cached spatial
  clustering and viewport-only marker rendering.
- Rounded, swipe-expandable map stay sheet with interruptible shared-element
  spring, gentle closing, stable preview photo and deferred full-image fade.
- Symmetric expanding map search, crossfading controls, keyboard-safe focus.
- Preserved existing v115 bilingual fonts, preloader, gallery, stay and booking
  data. Updated PWA cache version.
- No production deployment. Physical phone rendering and frame-rate checks
  remain necessary.

## v118
- Tinted low-blur glass; tile-aware entry camera, stable buffered markers during gestures, reduced map pixel ratio; compact spring photo controls and adjacent image cache.
- Live GPU performance not verified.
