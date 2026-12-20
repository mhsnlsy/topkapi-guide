# AGENTS.md — rules for any AI/human working on this repo

Owner: Muhsin (Istanbul Studies MA student). Talk to him in **Turkish**; the project content is **English by default**, Turkish via the in-page toggle.

## What this is
Two self-contained HTML pages (no server):
- `dizin.html` — plan index (115 numbered items, SVG plan + list)
- `model.html` — 3D isometric/perspective model (three.js r128 from cdnjs)
Both are GENERATED. Never edit them by hand.

## Build
`npm run build`  (= `cd kay && python3 sayfa.py && cd .. && python3 build.py`)
Writes `dizin.html`, `model.html`, `veri.json`. Python 3 only, no packages.

## Where to edit
| What | File |
|---|---|
| Turkish guide texts | `kay/rehber.py` |
| English guide texts | `kay/rehber_en.py` |
| English names / section names / plan labels | `kay/adlar_en.py` |
| Harem introduction (EN+TR) | `kay/harem_giris.py` |
| Name popups (sultans, architects…) | `kay/ent_data.py` (+ `ent.js`, `ent.css`) |
| Plan geometry, coordinates, tiles | `kay/kayit.py`, `kay/geo.py`, `kay/ek.py`, `kay/pano.json` |
| Plan index page template | `kay/liste.tpl.html` |
| 3D page template | `model.tpl.html`, helpers in `topkapi.html` |
After editing, rebuild and run the tests.

## Tests (Playwright + local three.js)
`npm install` (installs three@0.128.0), `pip install playwright && playwright install chromium`, then from repo root e.g. `python3 tests/tp.py` (popups), `tests/th.py` (Harem intro), `tests/tm.py` (mobile 3D), `tests/td.py`, `tests/tdh.py` (index). Tests use swiftshader flags; they must print no page errors and scrollWidth == viewport width. **Always test before publishing.**

## Content conventions (do not break)
- Guide text states the common consensus; **no researcher/source names inline**. Sources live only in the Bibliography.
- Conflicting dates: give the common view or an estimate.
- Simple wording; usability over visuals. Pages must work at 400 px width, no horizontal scroll, light + dark theme.
- Kadınefendis = "consorts". "Queen Mother" is NOT an official title; Valide Sultan = mother of the sultan.
- Sultans did not take official wives; the favourite who bore a child became consort.
- i18n: every user-visible string needs EN and TR (dictionaries `I` in dizin, `S` in 3D; data fields `aE,sE,tE,bE,cE`).

## 3D visual style (model.tpl.html)
The owner wants it to look less blocky: lead-grey roofs and fuller domes, deep eaves with ridge lines, two-tier Ottoman windows, soft multi-lobed trees and cypresses, contact shade under walls. Merge repeated small parts (`birlestir`) to keep phones fast.
Procedural textures are drawn on canvas in `TX` (wall with arched windows, terracotta roof, lead, ribbed dome, grass, paving); materials come from `malz(color)`. Walls get plinth + cornice + faint ink outlines (`hat`). UVs are rewritten per geometry (`uvKutu`, `uvOl`, in `cokgen`). Trees: noisy crowns with vertex-colour gradient + trunks. Style inspiration: soft isometric illustration; **no images/tiles from isometricistanbul.com are used** (its terms forbid reuse) — keep it that way. `boya()` recolours roofs/domes/walls for periods, tiles and selection; keep new materials inside `malz` so it keeps working.

## Known caveats / TODO
- Some guide sentences come from general knowledge, not the thesis sources; Harem population figures and popup "At Topkapı" lines need verification.
- Move date to Topkapı is stated only as "16th century".
- Heights/layouts are representative; First Courtyard is schematic. All 115 plan entries have text (checked 2026-12-20); a few (e.g. 82 Woodshed, 84 Latrines, 90 Prayer Room) still have only one short bullet.
- The phone toolbar is solved (Search + ☰ Menu + language toggle). On wide screens (>900 px) Settings, My location, Help, Fullscreen, 2D plan, E-book and Encyclopedia live in a "More" dropdown (`#bDaha`, CSS list in `model.tpl.html`; closes on a choice, outside click or Esc) so the toolbar is one row at 1280 px; tests open it with `#bDaha` (`tests/daha.py`).
- Touch gestures: one finger pans, two fingers pinch-zoom / rotate / tilt (`el_.onpointermove`); `python3 tests/pan_touch.py` checks this. Wheel and pinch zoom go through `zumN(k,x,y)`, which keeps the ground point under the cursor / between the fingers fixed on screen by shifting `hed`; `python3 tests/zoom_point.py` checks it (sets `tpRM=1` so the view offset does not glide during the test). `tests/es.py` takes about 2 minutes.
- Source PDFs (thesis/books) are NOT in the repo (copyright); text was extracted into the `kay/*.py` data files.


## Public mirror (personal links) and admin build
- Public site = Cloudflare Worker in `worker/` serving `worker/public/model.html` (/) and `dizin.html` (/dizin) only to visitors with a personal link `https://<worker>/?k=TOKEN`.
- A link is a signed token `<expiry>.<label>.<signature>` (HMAC with LINK_SECRET), valid 3 days from the moment it is created. Stateless; creating a new link = fresh 3-day window. A valid link sets an HttpOnly cookie and the URL is cleaned. Algorithm in `worker/src/link.js` (shared with the admin page).
- `python3 build.py` writes `worker/public/*` (no secret). If a local `.admin_secret` file exists it also writes `model.admin.html` (gitignored) with a "Link" button that creates and copies visitor links. NEVER commit `.admin_secret` or `model.admin.html`.
- Deploy: `.github/workflows/worker.yml` (repo secrets CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID, LINK_SECRET = contents of `.admin_secret`). Tests: `node worker/test.mjs <secret>`, `python3 tests/admin_link.py`.
- A link cannot be revoked before it expires (stateless); to cut everyone off, change LINK_SECRET and rebuild the admin page.
- GitHub Pages publishes only the public 2D plan index (`dizin.html` as `index.html`). Never copy `model.html` or the 3D experience to Pages; the 3D model and protected directory remain exclusively on the PIN/personal-link-protected Cloudflare Worker.

## Narration (English)
Prerecorded once with Google Chirp 3 HD `en-US-Chirp3-HD-Iapetus` at 1.05x (`tts/uret.py`); Hürrem is read as "Roxelana". Files + manifest: `worker/public/audio/`. Player: `kay/ses.js` (card button, floating "Listen" list, player bar that keeps playing while the user explores). After changing a long card's text, run the "Generate narration" workflow (only changed texts are generated), then `git pull`, `npm run build`, commit. The key is the repo secret GOOGLE_TTS_API_KEY; never commit it.

## Encyclopedia and mind map
Articles: `kay/ansik.py`; extra sentences for plan entries: `kay/ek_metin.py`. `kay/graf.py` builds the links (names found in texts + `related` + `nums`) and fails the build on a node without links. UI: `kay/ansik.js` (both pages). Test: `python3 tests/ansik.py`. Longer texts: `kay/ansik_ek.py` collects extra paragraphs (`P(id, en, tr, es)`, for articles and for name cards) and new articles (`NA(...)`, with their Spanish) from `kay/ansik_p1.py` (palace, places, government), `ansik_p2.py` (Enderun, institutions, Harem household, art, events), `ansik_p3.py` (name cards) and `ansik_p4.py` (new articles: Kösem, Turhan, Safiye, Mustafa I, Cevri Kalfa, İbrahim Pasha, companions/dwarfs/mutes, fratricide, the princes' apartments, accession, funeral, Holy Banner, standing council, surre, baklava procession, gardeners, mehter, the crises of 1622, 1651, 1656, 1807–08 and 1826). The extra paragraphs carry their own Spanish and are NOT narrated (do not run narration for them). Facts come from the Bibliography (Ortaylı; İnalcık, Devlet-i Aliyye I–II) plus common knowledge; contested points are given as stories or as disputed. Do not state present-day use of buildings, except where the owner asked for it: the Treasury (33) and Sacred Relics (37-40) exhibitions, the ticket office, the Harem visitor entrance/exit, and the museums told in `kay/guncel.py` (kitchens and Şerbethane 6, Clock Museum in the Stables 22, the five Imperial Mint museums k31, Mabeyn tile gallery).

## Live location (GPS) on the 3D model
- Code: `kay/konum.js` (injected into `model.tpl.html` at `/*KONUM*/` by `build.py`), default calibration `kay/gps.json`. 3D page only. Strings are `S.*.k*` / `kal*` / `loc` / `hos5` in the template.
- Everything runs on the device; the position is never sent or stored (the ask card says so). The "📍" button (toolbar on desktop, inside the ☰ Menu on phones) asks first, then calls `watchPosition`. Needs https (the Worker is https; the Claude artifact sandbox may block it).
- Pipeline: fix -> metres -> plan pixels via a least-squares similarity transform (rotation + scale + shift) fitted to `gps.json` points -> scene (`X(x)`, `Z(y)`). With 6 or more points a smooth local correction (Gaussian ridge regression on what the similarity transform misses) is added, but only if leaving each point out in turn shows at least 15% less error; `rms` then is that leave-one-out error. Test: `node tests/konum_fit.mjs`. A small Kalman filter smooths fixes and resets after a pause or a jump. Shown: dot + accuracy ring (GPS accuracy combined with the calibration error), heading cone (compass button, or movement direction), status pill (building/courtyard, ±m), Center / Follow (ends when the user touches the map) / Nearby list, and a non-modal "You are near X — Open / Listen" suggestion (only when the calibration is good, rms ≤ 22 m, once per place per 10 min, never while a card is open).
- Outside the palace (>~60 m beyond the plan) no dot is drawn; the pill says how far away the user is.
- **Two zones:** the First Courtyard is drawn at about half the scale of the rest of the plan, so `konUydur` fits the points north of the Gate of Salutation (plan y <= 2298) and adds a stretch south of it, fitted to the points there (needs 2, plan x >= 300). Use `konM(a,b)` for distances between plan points, never pixels / `ppm`.
- The shipped points in `kay/gps.json` were read by the owner from satellite view (2026-12-13): north of the gate the fit is about 6 m (11 m leaving one out). The First Courtyard rests on only two points (Imperial Gate, Hagia Irene) and is not independently checked. The Tiled Kiosk is left out: the plan draws it about 70 m from its true place. On site, `?kal=1` can still refine this: tap a building, "Record my position here" (8 s), 5-8 places, "Copy data", paste into `pts`. Points recorded that way are kept in localStorage (`tpKal`) and override the shipped ones on that device.
- Test: `python3 tests/konum.py` (uses Playwright geolocation; serves the page from `http://localhost/` because geolocation needs a secure context). `window.tpKon.fix(lat,lon,acc,heading,speed)` feeds a position without GPS.


## Suggested routes (3D page)
- Data: `kay/rota.json` (`routes`: id, rough minutes, stops = plan numbers or `k29`-`k34` for First Courtyard buildings). Code: `kay/rota.js` (injected at `/*ROTA*/`). Edit the stops on site, rebuild, run `python3 tests/rota.py`.
- UI: "Routes" button (toolbar on wide screens, inside the ☰ Menu on phones) -> card with the routes -> a route bar (back / next stop / listen / end). With location on, a route starts at the stop closest to you (<= 60 m) and the bar shows the distance to the next stop. A running route is remembered for 12 h (`tpRota` in localStorage). Route stops keep the camera farther out than a plain building tap and glide more slowly (owner, 2026-12-10: less zoom-in on each stop): `RT_KAM` = [nearest, farthest distance, speed] at the top of `rtShow` in `rota.js`; `sec_(o,{u,k})` / `git(v,u,up,k)` take the distance and speed. The chosen building always sits in the middle of the screen area left free by cards and bars (owner, 2026-12-10): `ortala()`/`serbest()` in `model.tpl.html` measure `ORT` (panel, top bar, time strip, route bar, player…) and set the camera view offset smoothly; `git` aims straight at the building. Tapping a building in 3D centres it without zooming (`sec_(o,{u:uz})`).
- Route texts are in `RTX` (EN+TR) at the top of `rota.js`; the "check opening information before your visit" note is in the routes card, the welcome card (`hos6`), the settings card and the index page (`visit`). Do not state which sections are open on a given day.

## Settings: reading comfort, accessible markers, offline
- `kay/erisim.js` (both pages): text size (Normal / Large / Extra large), high contrast, reduced motion; saved in `tpA`. The size tables list every font size the pages use: add a new selector there when you add text.
- `kay/ayar.js` (3D page): settings card (reading, accessible-route markers, offline download, visit note).
- Accessible-route markers: `kay/rota.json` -> `"acc": {"<plan no>": "ok" | "steps"}`. EMPTY on purpose: sources disagree and nothing was verified on site. When filled, the settings card shows the toggle, pins and cards get a marker, and a "Step-free stops only" route is added automatically (needs 4 `ok` stops from the half-day route). Fill it only with what was checked on site.
- Offline: `kay/cevrimdisi.js` (both pages) + `worker/public/sw.js` (served by the Worker at `/sw.js`, no link needed). Pages are network-first with a saved fallback; narration is saved when played or by the "Download for offline use" button (about 18 MB, `window.TPAUD` is written by `build.py`). The Worker sends `X-Tp-Exp` on pages; the service worker refuses saved pages and audio after that time and clears them when the Worker answers 401, so the 3-day link rule also holds offline. The public mirror serves three.js itself (`worker/public/three.min.js`, copy of the npm `three@0.128.0` build) and a web app manifest + icons so it can be added to the home screen. Tests: `python3 tests/offline.py` (local stand-in for the Worker), `node worker/test.mjs`.
- Bump nothing for sw.js changes: the browser re-fetches it on each visit (`Cache-Control: no-cache`).

## Spanish (third language)
- Language cycle on both pages: English -> Turkish -> Spanish -> English. "Español" is offered only when `veri.json` has `ES: 1`, i.e. every text of the guide is translated (otherwise the build lists what is missing in `kay/es/_eksik.json` and the page stays two-language).
- Translation memory: `kay/es_tm.py` + `kay/es/NN.json` map `sha1(English text)[:10]` -> Spanish text. The key is the FINAL English text (after `yazim.hepsi`). If you change an English text, its Spanish disappears (falls back to English, `ES` becomes 0, the build prints the count): add the new Spanish to a new `kay/es/NN.json` (get the missing English strings from `kay/es/_eksik.json`; compute keys with `es_tm.H`). Spanish data fields: `aS,sS,tS,bS,cS` for plan entries, `V[..]['es']` for introductions and name cards, `BAS`/`BANS` for First Courtyard buildings, `eS` for plan labels.
- UI strings: `S.es` (3D, in `model.tpl.html`), `I.es` (index), `S.es` in `kay/ansik.js`, `RTX.es` (`rota.js`), `D.es` (`ayar.js`), `X.es` (`erisim.js`, `cevrimdisi.js`), player strings via `t3()` in `ses.js`. `kay/graf.py` builds the encyclopedia in all three languages.
- Spanish style: "Harén", "Valide Sultan", "Roxelana" (Hürrem), "jenízaros", centuries as "siglo XVI" / "s. XVI", `h.` = hacia, `m.` = muerto en. Sources/bibliography stay in their original language (English).
- Narration: voice `es-ES-Chirp3-HD-Iapetus` at 1.05x (`VOICE_ES` in `tts/uret.py`), chosen by the owner. `spoken_es()` writes out ordinals, Roman numerals, ranges and abbreviations. The "Generate narration" workflow makes English and Spanish (Spanish only when `ES = 1`); manifests `audio/manifest.json` (en) and `audio/manifest-es.json`; keys are the English headings in both. The player (`ses.js`) swaps manifest, titles and texts with the page language.
- Tests: `python3 tests/es.py`.

## Tile guide, today's museums, reset (`kay/guncel.py`)
- `kay/guncel.py` holds: the `CN` card (tile guide: İznik, Kütahya, dating by eye, where to look; opened by the 3D page's Tiles button, a "Tile guide" button in the general panel, and search on both pages), extra sections inserted into the AV, BC and HG intro cards (`uygula`), extra sentences for plan 6 and 22 (`EK`, merged into `ek_metin.M`), and the Spanish for all of it (`ES`, keyed by the English text, merged into the translation memory by `sayfa.py`).
- Present-day facts (opening dates, object counts) change: re-check them against official sources before editing. Do not state which sections are open on a given day.
- Settings has a Reset section (clears listened marks, all `tp*` localStorage keys and all caches; language kept). Tests: `tests/sifirla.py`, `tests/cini.py`.

## Name popups (second batch)
`kay/ent_ek.py` adds 34 more name/term cards (ENT2, EN+TR+ES, merged by `ent_data.py`); keys equal to an encyclopedia article id reuse that article's mind-map node, others need a `KIND` entry in `graf.py`. Popup labels per language are in `ELT` (`ent.js`). The mind map's centre node has a pulsing ring and an "i" to show it opens the entry. New cards are not narrated.

## Model levels and merged buildings (3D)
- `YUK` in `model.tpl.html` lifts buildings on a stone plinth: Black Eunuchs' area (63-71, +22) and the Twin Pavilions (101, 102, +34) stand higher than the Concubines' quarters and the Great Pool (owner: "very important"). Add numbers there; the base is drawn automatically.
- A roofed portico joins the Gate of Felicity (8) and the Audience Chamber (47); convex-hull fillers join the Sultan's Bath, Imperial Hall, Valide's Bath and her apartment (93, 97, 92, 91, 88) so they read as one block. Both are children of building 8 / 93 so taps open that building.
- Courtyard taps zoom like buildings (`max(220, uz*.94)`), never to a fixed distance.
- Phones: Routes and My location live in the ☰ Menu, not in the chip strip.
- Podima = pebble paving; Padişah Yolu in the Valide Courtyard ends at the mounting block, another podima road crosses the Black Eunuchs' Courtyard (texts on plan 64, 88).
- On phones the ☰ Menu closes after any button in it is tapped, and open cards / the search list hide the route bar and location pill under them (owner asked for improvements, 2026-12-13).
- Selection look (2026-12-13): a chosen or highlighted building keeps its own colours, with a light warm glow, darker-gold hat lines and a gold outline on the ground (`halka()` in `model.tpl.html`). No flat orange/yellow repaint.
- Phone route bar is one row (◀ · stop text · Next · 🎧 · ✕; 🎧 hidden when the mini card has Listen; walking notes wrap below). Mini card: title + ✕, date line, then Listen and Read more side by side.
- Settings lives in the ☰ Menu on phones (no chip). Cards with long building text show a "In short" line (first sentence) above the rest (`kisaLi`). The Forty Steps (78) are a stepped ramp rising to the Black Eunuchs' level; the triangle between the Imperial Hall, the Valide's apartment and the Abdulhamid I Apartment (94) is filled by convex-hull blocks.
- Lowered ground is ONE sunken region, not per-building pits. `PITS` (rectilinear polygons, depth `PD`=28) in `model.tpl.html`: the first polygon merges the whole Concubines' area (courtyard, dormitory, west quarter, hospital), the trench of the Forty Steps ramp, the Royal Stables (22) and the Halberdiers' block (14-21, stepped north edge so Fountain Hall 60 and Mehterhane 25 stay at ground level); the second is the bath (74). Ground planes are cut by a shader `discard` (`oyuk()`/`PRU`, rectangles derived from the polygons), so the cut works however a plane overlaps the pit. A building whose centre is inside a pit is lowered automatically by `yuk(o)`, stands on the pit floor at full height, and its contact shadow follows. Outer wall segments and trees follow the pits too. Keep pit edges clear of building footprints (check with shapely); wall segments listed in `PSK` are left open.
- Gate of Salutation (1): present form from Suleiman I (iron door dated 1524–25); Baroque repairs under Mustafa III, 1758–59 (TDV İslâm Ansiklopedisi, Bâbüsselâm).
- The Forty Steps (78) is a long gentle ramp on the east-west axis, plan x 209-405 / y 1503-1519 (extruded wedge, ribs, kerb in a trench cut into pit A). Satellite (owner's Google Earth screenshots, fitted to the plan at ~2.5 px/unit): it climbs EAST from the sunken Concubines' ground and is cut off by the Black Eunuchs' Mosque (63). It replaces the strip drawn as 61 (61 is hidden, 78's own footprint unused). Owner: the whole lower area is lower, not a few buildings; never bury buildings in tight pits.
- Model-only footprint overrides in `V.D.forEach` (model.tpl.html): 62 Great Mounting Block is cut short (ends at plan y 1497) so the Forty Steps ramp has a clear line to the Latrines (84); 60 Fountain Hall is split into two parts at x=405 and the west part (and its roof) is sheared down with the ramp slope (`egim()`, 28 units over 196).

## Objects from the Wikimedia plan (3D only) and the single Halberdiers' barracks
- Source: Wikimedia Commons "Topkapi Palace plan.svg" (numbered legend). Its numbering differs from ours, so items missing from our 1-115 list are **model-only objects without a number**: `kay/kaynak_ek.py` (`X`: id, TR/EN/ES name and text, footprint, model type `tp` = (tip, height)) -> `sayfa.py` writes them to `veri.json` key `EKY` -> `model.tpl.html` creates them with `yapiP({...ozel:2...})` right after the Cooks' Mosque service building (`ozel:true`, the only one that gets a map pin). They are not in the index page, not narrated, not on routes. Positions come from fitting that plan onto ours (about +-10 m).
- Tips: `p` = fountain, stones, well, monument, paving (function `anit`), `r` = open arcade (`revak`), `g` gate, `f` house, `d` domed, `m` kitchen bay. `kut:1` items are kitchen bays: the ten bay polygons (x 1152) were removed from plan 6 in the model, plan 6 keeps the back block, the arcade and its card; each bay is its own object named from the legend (Sultans', Harem women's, sentries', Divan, pages', servants', women serving the Harem, Divan officials'); domes/chimneys follow the bays (`o.kit`). The Scribes' Chamber is split out of 10 (its second polygon). Tin foundry, cooks' dormitory and servants' area sit beside the kitchen row.
- Not added on purpose: the source's "Pumps" (inside our 3), "Terrace" (= our 25), the Byzantine cistern top (already the "Cistern remains" marker). The Death Gate has a second (inner) gate object; texts about pumps, terrace, two Death Gates and the bays are added to 3, 25, 24, 6 through `kaynak_ek.NOT` (merged into `ek_metin` and the Spanish memory by `sayfa.py`).
- Halberdiers' barracks: plan 14-19 are ONE object in the model (named "Halberdiers' Barracks", card text from `V.KISLA` built in `sayfa.py`: intro + the six texts). Walls follow the union polygon of 14, 16-19 plus the slanted dormitory 15 (precomputed in `kaynak_ek.KISLA_R/R2`; the build has no shapely); roofs are drawn on the original rectangles (`d.tavan`). `tpGit(15..19)` opens it. The index page still lists 14-19 separately. 20 (Shawl Quarters) and 21 (Saddle Treasury) stay separate.
- Texts of the model-only objects are written from the Bibliography (TDV İslâm Ansiklopedisi: Matbah-ı Âmire, Cellât, Beşir Ağa Camii; Koçu, İstanbul Ansiklopedisi; Milli Saraylar 26; Acar, Büyük İstanbul Tarihi; Sedes 2025). `b` of each `X` item is a LIST of bullets per language (a plain string also works). Where sources disagree (Sohum monument's spot in the courtyard, kitchen capacity) the text says so or stays general; items with no source beyond the plan legend keep one short sentence (< 300 characters, so no audio). Weak-source stories are worded "it is said". `src-sarnic` was removed (the "Cistern remains" marker covers it).
- Narration: `tts/uret.py` `cards()` also narrates EKY items and the merged Halberdiers' Barracks (KISLA) when their plain text is >= 300 characters (key `'B|'+English name`, like buildings). The bibliography regexes in `build.py` also match "Ansiklopedisi" and "Aydın Gastronomy" for the new entries.
- Pools (`G.s`) inside a pit are lowered by the pit depth (they used to float at ground level and showed through the lowered roofs).

## 3D page toolbar (2026-12-09)
- Language is a fixed EN | TR | ES toggle at the top right (`#dilT`, built by `dilTYap`); it is not part of the wrapping toolbar, so the button order never changes with the language. `#bDil` stays hidden only as the anchor for the encyclopedia button and as a test hook (`document.getElementById('bDil').click()` cycles the language).
- The "Sources" tab/panel was removed from the 3D page at the owner's request (the index page still has its Bibliography). A "2D plan" button (`#bPlan`) opens `/dizin`.
- Side panels start below the toolbar (`--tb2`). The floating "Audio guide" badge (`kacin()` in `ses.js`) moves beside a right-hand panel or hides when there is no room.

## E-books (EPUB + PDF, EN/TR/ES)
- Generator: `kay/kitap.py` (reads `veri.json` + `graf.kur`): about page, general introduction, the five courtyard/Harem introductions with their plan entries (and model-only objects), tile guide, encyclopedia (people, institutions, concepts, places, events, objects), bibliography. One edition per language, Spanish only through the translation memory (same `ES` rule).
- `npm run build` writes the three EPUBs (standard library only, deterministic) and `worker/public/ebook/manifest.json` (file sizes, injected into the 3D page as `window.TPEB`). **PDFs are NOT made by the build**: after changing guide texts run `npm run pdf` (= `python3 kay/kitap.py pdf` + build; needs Playwright + Chromium, a few seconds), then rebuild and commit `worker/public/ebook/*`. A format missing from the manifest is simply not offered.
- Delivery: the Worker serves `/ebook/topkapi-guide-<lang>.<epub|pdf>` only with a valid personal link (route in `worker/src/index.js`); GitHub Pages never gets them. UI: "E-book" button (`#bEbook`, in the ☰ Menu on phones) opens `#ebPop` with the two downloads for the page language; the audio badge steps aside for it (`kacin()` in `ses.js`). Strings `eb*` in `S`. Test: `python3 tests/ebook.py`.

## The Four-Hour Tour e-book (merged, EN/TR/ES, EPUB + PDF)
- `worker/public/ebook/topkapi-four-hours-<en|tr|es>.epub` is made by `python3 kay/tur4.py [en|tr|es|all]` (needs beautifulsoup4; NOT part of `npm run build`, the finished files are committed); the PDFs by `python3 kay/tur4_pdf.py` (renders the EPUBs with Playwright + Chromium, A5; where Chromium cannot launch it falls back to WeasyPrint (`pip install weasyprint`) with the EPUB fonts embedded; also committed). It merges the owner's EPUB `topkapi-four-centuries-hours-en.epub` (kept in the repo as the source: stop texts, history chapters, who's who, glossary, tiles) with `veri.json` (courtyard introductions, smaller plan entries, First Courtyard buildings). Covers: `kay/tur4/cover.jpg` (EN) and `cover_tr.jpg` / `cover_es.jpg` (made by `python3 kay/tur4_cover.py`).
- Languages: text that comes from `veri.json` uses its TR / ES fields. The owner's EPUB exists only in English, so its text is translated through the translation memory `kay/tur4_tm.py` (`kay/tur4/tm_tr.json`, `tm_es.json`: key = sha1[:10] of the whitespace-normalised inner HTML of a text block -> translation; placeholders `%d/%s` and inline tags must match; the translations were written by Claude and are worth a native review). If the English source or a text changes, the build lists untranslated units in `kay/tur4/_eksik_<lang>.json` (they fall back to English); add lines with `python3 kay/tur4_tm.py add <lang> <file>` (`key|translation`). The files disappear when nothing is missing.
- Seven independent blocks after the general introduction: First Courtyard 15, Second 15, Harem 60, Third 60, Fourth 45, Kitchens 30, Clock collection (Royal Stables) 15 = 240 min (`BLOCKS` in tur4.py; the script asserts the sums). Each block opens with a "What you will see" table (minutes, plan numbers); the history chapters are in `tarih.xhtml` and link to the blocks. The Gate of Felicity is in block 2, the Privy Chamber in block 4.
- Content fixes made on merge: typo "The the", kitchen figures unified (5,000 a day, 15,000 on pay days), repeated passages dropped. Menu: the 3D page's E-book popover offers the tour EPUB and PDF of the page language first, then the guide PDF (`window.TPEB.tur[lang]`); the guide EPUB is not offered (owner, 2026-12-09). The Worker route allows all six files. Test: `python3 tests/ebook.py`.
- Reader-friendly markup (owner reads it on an e-ink/Android reader): no tables (years and sultans are `<p class="yil">` lines with the year on the same line), no stand-alone label lines ("Story", ornaments), no per-sight minutes (only the seven block times), no bibliography page. `clean()` in tur4.py enforces it.
- Numbers in the tour book: a stop's tour number sits in its heading (`stop_head`; `STOPNO` gives it to the owner's stops whose source has no plan number: Imperial Gate, Gate of Felicity, Kitchens); the Turkish name line is shown only when the title does not already contain it; there is no separate "No. N" or area line. Each block's "What you will see" list runs in tour-number order, the "Also" lists are sorted by tour number, and every tour number 1–N appears somewhere in the book (the Harem's "Also" list holds all its other rooms). `tests/ebook.py` checks all of this.

## 3D pin performance (numbers mode)
Pins are positioned with `transform: translate()` (not left/top), `contain: layout paint`, widths measured once in `pinOlc()`, and `display`/transform writes only when the value changes. Pins are hidden (`visibility:hidden`) while overlays are open. Style recalc in numbers mode dropped ~3.7 → ~0.2 ms/frame.

## Tour numbering (everywhere)
Every visible building number is a **tour number** (1–125) counted along the Four-Hour Tour: blocks in order, each block's route sights first, then the other buildings of that area by nearest neighbour. Source of truth: `kay/tn.py` -> `kay/tn.json` (re-run it after changing the tour, then `npm run build`, then `python3 kay/tur4.py`). `sayfa.py` adds `tn`/`tb` to each plan entry, `TN` to `veri.json`, and rewrites "(no. NN)" references in the texts. Internal ids (plan numbers `d.n`, `o.no`, kayit, audio, GPS, rota.json) never change; only what is displayed does: 2D plan/list (grouped by tour block), 3D pins/cards/search, encyclopedia, guide e-books, the Four-Hour Tour e-book (lists, maps, "No. N"). There is no "Plan no." label any more. Plan 14-19 (merged barracks in 3D) show as a range "15–20".

## 3D page simplification and the Four-Hour Tour route
Phones: top bar is Search + Menu + language toggle; Info lives in the menu; place chips collapse into one "Places" button (`#gezT`); the time strip is hidden behind "Time travel" (`#tzT`, body class `tz`); overview labels are limited to `ONE_P`. Welcome card: three lines, primary button `#hosTur` starts (or continues) route `t4` (kay/rota.json, 42 stops in tour order with `blocks` names shown in the route bar), secondary button explores freely. Language is chosen only with the top toggle. Tests: tests/tour4.py, tests/hosdil.py.

## Anonymous statistics and bulk links
Worker (`worker/src/stat.js`, KV binding `STATS` in wrangler.toml; everything is a no-op if the binding is missing): counts opens per link label (`o:`, `t:`) and read cards (`r:`, `u:`). Clients send read card ids via `tpStat` (cevrimdisi.js, hooked in okuma.js) with `POST /__st` only when the page is served by the mirror. No IPs, names or locations are stored. `GET /__stats` needs the `X-Tp-Admin` proof (HMAC of the link secret, 5 min). The admin build (build.py, needs local `.admin_secret`) has an "İstatistik" button: bulk links (one name per line) and the stats table. Tests: `node worker/test.mjs`.

## Four-Hour Tour v2 (2026-12-09)
- `kay/rota.json` route `t4` is the owner's own order (38 stops). Stop kinds: plan number, `k29`-`k34`, `src-...` (model-only object) and `c:HG` / `c:TC` (a courtyard introduction card, opened with `rtShow`). `blocks` = [start index, EN, TR, ES]; `notes` = walking directions shown under the route bar while standing at stop i (how to reach stop i+1). Movement-only steps of the owner's list (leave the Harem by the Aviary Gate, east side to the Fourth Courtyard, back in by the west side, to the Funeral Gate, out to the First Courtyard) are such notes, not stops.
- Narration follows the route: while a route runs, the player's next/previous, Chapters and auto-advance use the route's stops in route order (`rotaListe` in `kay/ses.js`; stops without narration are skipped; `c:` stops contribute all their section files). The route bar follows the player and vice versa (`tpRota.goto/at/route`, `tpSesStop`). Test: `tests/sesrota.py`.
- Tour numbers (`kay/tn.py`) now have nine segments in visiting order; `BT` in `kay/liste.tpl.html` names them.
- New model-only objects: `src-gozdeler-tasligi` (Courtyard of the Favourites / Mabeyn Courtyard) and `src-mabeyn-yolu` (tile gallery on the Mabeyn Road). **Their footprints are guesses** east of the Great Pool; replace them with shapes traced from the owner's Google Earth screenshots. A `🚻 Toilets` pin marks the Cooks' Bath (5). Extra sentences for 5, 6, 8, 11, 33, 40, 47, 49, 52, 53, 57, 73, 92, 93 are in `kaynak_ek.py` (`_n(...)`, with Spanish).
- The Sultan's Bath (93) and the Valide Sultan's Bath (92) are no longer joined by a convex-hull filler (`[93,92,28]` was removed from the filler list).
- New or changed long texts need narration: run the "Generate narration" workflow, then `git pull`, `npm run build`, commit. After any change to the tour or to `kay/tn.py`, regenerate the Four-Hour Tour EPUBs (`python3 kay/tur4.py all`) and their PDFs (`python3 kay/tur4_pdf.py`, Chromium or WeasyPrint), then `npm run build`.

## 2026-12 owner feedback pass (3D page)
- Floating "Audio guide" badge removed (`#sesAna` stays hidden); narration starts from card Listen buttons / route bar.
- Tour button/strip is named "Time travel" (TR "Zaman yolculuğu", ES "Viaje en el tiempo").
- Century chips on cards are labeled pills (15…19) with a legend; offline-save button is high-contrast (`#hosOff[hidden]` must stay display:none).
- Mobile menu (≤900px, `#top.acik`) is an opaque two-column scrollable panel; order set by CSS only.
- Selecting a building zooms to 170–400 units and, on narrow screens, shifts the target so the building sits above the bottom card (`git(v,u,up)`).
- Look: 2000 random trees (was 3000), smaller crowns, warmer/stronger sun.
- Roofs: every building is lead-clad except the Royal Stables (no. 22), which keeps tile.
