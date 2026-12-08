# The Spring and Autumn Period

[![中文](https://img.shields.io/badge/lang-%E4%B8%AD%E6%96%87-red.svg)](README.md) [![English](https://img.shields.io/badge/lang-English-blue.svg)](README.en.md)

An interactive historical map of the Spring and Autumn period (770–476 BC): the territories of the states at 46 points in time (opening with 772 BC, the year before Western Zhou fell); 60 states (Zhou, Jin, Chu, Qi, Qin, Lu, Song, Wey, Zheng, Chen, Cai, Cao, Xu, Yan, Wu and Yue, and lesser states such as Guo, Yu, Xing, Ji, Ju, Zhu, Qunshu and Xu) and 7 Rong and Di tribal peoples (Red Di, White Di, Mountain Rong, Western Rong, Rong of the Yi and Luo, Dali Rong, Huai Yi); ancient and modern names for more than 200 capitals, cities, towns and passes; and battles, covenants and cultural events, the Fangcheng wall of Chu and the Long Wall of Qi, canals, mountains and rivers, and the neighbouring peoples. The interface is bilingual: switch with the "中 | EN" control at the top right of the map.

This repository is the old version of the page. Since December 2026 its territories, entries, place ownership histories and English are the same as those of the Spring and Autumn volume in the single repository [lidai-yutu](https://github.com/Jackyijun/lidai-yutu) (new version: https://jackyijun.github.io/lidai-yutu/chunqiu/): the territories are taken directly from the results of the unified territory engine there, while the interface and colours remain this repository's own, with no terrain shading. In the new version the Spring and Autumn and Warring States volumes join seamlessly; this repository and the old [Warring States map](https://jackyijun.github.io/zhanguo-map/) are no longer pixel-identical at 476 / 475 BC (see section 5, part 4).

---

## 1. Just open it

Double-click **`docs/index.html`** and open it in any modern browser (Chrome, Edge, Safari, Firefox).

The file is about 1.7 MB, with all data, styles and scripts embedded: it needs no network, no server and no external libraries. You can copy it to a USB stick, send it to someone, or put it on your own website.

---

## 2. Online

https://jackyijun.github.io/chunqiu-map/

---

## 3. Build locally

You only need to rebuild after changing the colours or the interface, or after syncing content from the single repository. **Python 3.9 or later** is required.

**macOS / Linux**

```bash
cd chunqiu-map
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py --open
```

**Windows (PowerShell)**

```powershell
cd chunqiu-map
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py --open
```

A full build takes a few seconds (territories are not computed in this repository) and then opens the newly built `docs/index.html` in your browser.

| Command | What it does |
|---|---|
| `python run.py` | Download the base map if missing → read in the territories and derive each place's ownership history → assemble the HTML |
| `python tools/sync.py ../lidai-yutu` | Sync content and territories from the Spring and Autumn volume in the single repository (see section 5), then run `python run.py` |
| `python run.py --html` | Reassemble the HTML only (when you changed only `src/template.html`, text in `content/features.py`, or the English in `content/en/`; under a second) |
| `python run.py --draft` | Build even when English translations are missing or out of date (missing ones temporarily show the Chinese); for previews only. Without it the build stops and lists what is missing |
| `python run.py --open` | Open the result in a browser after building |
| `python run.py --preview -632,-546` | Also draw rough territory sketches for these nodes to `build/preview.png` |
| `python tools/preview.py -632 110,119,32,38` | Draw sketches only, optionally for a given extent (west,east,south,north) |

The base map data (`geodata/ne/`, about 23 MB) ships with the project, so it builds offline. If you delete it, `run.py` downloads the pinned version (Natural Earth v5.1.2) from GitHub.

The same input always produces a byte-for-byte identical build, so changes can be tracked with git.

When the build finishes, commit docs/index.html along with your changes and push to the sync_w_lidaiyutu branch; the online page updates automatically. Since December 2026 GitHub Pages publishes from /docs on this branch, and main keeps the version from before the sync.

---

## 4. Directory layout

```
chunqiu-map/
├── run.py                 one-step build
├── requirements.txt
├── docs/
│   ├── index.html         ★ the finished map, a single file (GitHub Pages serves it)
│   └── .nojekyll          tells GitHub Pages to publish the files as they are
├── README.md · README.en.md   Chinese · English documentation
├── content/               ★ historical content (hand-written; this is what you edit)
│   ├── seeds.txt          491 ownership points: name, coordinates, which state held it when
│   │                      (copied from the single repository, where the Spring and Autumn and
│   │                      Warring States volumes share it)
│   ├── links.txt          which ownership point each city, pass, battle etc. falls on, from which the
│   │                      tooltip's ownership history is derived (copied from the single repository)
│   ├── territory.json     territories, label positions and the Zhou realm outline for each node
│   │                      (results of the single repository's unified territory engine, converted by tools/territory.py)
│   ├── features.py        state profiles, colours, tribal peoples and aliases (copied from the single
│   │                      repository except the colours STATE_COLORS and the fall-of-state entries FALLS); 46 time nodes and their
│   │                      timeline labels; capitals, battles, passes, major cities, towns, events and
│   │                      covenants, the Fangcheng and the Qi Long Wall, mountains, rivers, lakes and
│   │                      marshes, canals, peoples, and the fall of each state
│   └── en/                English translations (copied from the single repository; the English for
│                          fall-of-state entries is this repository's own)
│       ├── items.json     entries (states, capitals, battles, towns, mountains, rivers…)
│       ├── snaps.json     titles, short labels and summaries of the time nodes
│       ├── misc.json      modern provinces, fall-of-state entries, period aliases
│       ├── zh.lock.json   fingerprint of the Chinese each English string was translated from
│       └── GLOSSARY.md    translation conventions
├── src/
│   ├── config.py          all paths and base-map parameters
│   ├── fetch_data.py      downloads the Natural Earth base map
│   ├── build.py           reads in the territories, derives each place's ownership history from seeds.txt and links.txt, writes build/geo.json
│   ├── assemble.py        merges the English, checks for missing translations, injects the data into the template, writes docs/index.html
│   ├── i18n.py            shared English-version code: list of translatable fields, fingerprints
│   └── template.html      front end: page structure, styles, interaction script (including Chinese and English interface text)
├── geodata/
│   ├── prov.json          modern provincial boundaries (simplified, pre-encoded)
│   └── ne/                Natural Earth 1:10m GeoJSON (land, minor islands, rivers, lakes)
├── tools/
│   ├── sync.py            syncs content and territories from the Spring and Autumn volume in lidai-yutu
│   ├── territory.py       converts the single repository's engine.json into content/territory.json (called by sync.py)
│   ├── preview.py         matplotlib territory sketches
│   └── i18n.py            English maintenance: status · todo · lock · table
└── build/                 intermediate files (safe to delete)
```

The files in `src/` originally derived from those of the same name in the Warring States repository. Since December 2026 `build.py` no longer computes territories itself, and the old cost grid, multi-source shortest paths and tracing are retired (it matches stage 1 of the Spring and Autumn volume in the single repository, except that it also reads `territory.json`). This map additionally has two colourings, States | Suzerain: `assemble.py` also merges `ALLEGIANCE`, and `template.html` adds the colouring buttons and a drop-down for views.

---

## 5. How it works

```
lidai-yutu/eras/chunqiu/ ─► tools/sync.py ─► content/ (seeds.txt · links.txt · features.py · en/ · territory.json)

content/ + geodata/ (base map) ─► build.py ─► build/geo.json ─► assemble.py ─► docs/index.html
                                                                  ▲
                                       content/features.py + content/en/ + src/template.html
```

### 1. Why the territories are computed

There are no boundary data for the Spring and Autumn period; what the sources do settle is mostly "such a town belonged to such a state in such a year" or "such a state destroyed such a state". So only the **place → state** ownership and the years it changed are written by hand (`seeds.txt`), and a travel-cost map lets the computer infer the boundaries between states, keeping them on ridges and major rivers where possible.

This step is done in the single repository lidai-yutu: on a cost grid of cells about 7 km across in the projected plane, the unified territory engine (`core/engine/`) runs a multi-source shortest-path search from the ownership points active that year, gives each cell to the point that is nearest to walk to, then traces and smooths the outlines. The engine protects the cell each ownership point sits in, so small states (such as Yu before 655 BC) are drawn too. The results are stored in the single repository's `eras/chunqiu/engine.json`, and `tools/territory.py` converts them into this repository's `content/territory.json`.

This repository used to compute territories itself (0.05° latitude–longitude cells, 8-neighbour search, sea passable). That was retired in December 2026: the boundaries it traced differed from the new version's by 10–15% of the area at every node, and it could not draw Yu before the conquest of Guo.

### 2. Steps in `build.py`

1. **Land**: clip East Asian land from Natural Earth, simplify and encode it.
2. **Territories**: read each node's territory rings, label positions and the outline of the Zhou realm for Suzerain colouring from `territory.json`, checking the node years one by one against `SNAPS` in `features.py`.
3. **Rivers and lakes**: Natural Earth rivers are matched to ancient names by their English names; the old course of the Yellow River, the Ji, Beiluo, Yi, Luo, Ru, Ying, Si and other rivers are drawn by hand.
4. **Place ownership**: `links.txt` records which ownership point each city, pass and battle falls on; the place takes that point's ownership history from `seeds.txt`, so the tooltip can say "held by such a state in such a year".

### 3. `seeds.txt` syntax

One point per line:

```
name longitude latitude initial-owner [year+owner ...] [^year] [~year]
```

- `·` means not held by any of the Zhou states (land of the Rong, Di, Man and Yi, or blank); tribal peoples have their own keys (e.g. `赤狄`, `白狄`).
- Years BC are negative: `-655晋` means held by Jin from 655 BC.
- `~-350` means the point stops taking part in the partition from 350 BC. Every point added for the Spring and Autumn states, the Rong and Di and the early Warring States carries it.
- `^-280` means the point takes part in the partition only from 280 BC, not before (e.g. Xiabian and Yongshi, which affect only the Warring States volume).

Examples:

```
陕 111.2 34.76 虢 -655晋 -453魏 -324秦
潞 113.2 36.1 赤狄 -594晋 -453韩 -262赵 -260秦 -257赵 -247秦
下阳 111.3 34.83 虢 -658晋 -453魏 ~-350
许叶 113.52 33.58 申 -688楚 -576许 -533楚 -529许 -524楚 -506许 -390楚 ~-350
```

### 4. Continuity with the Warring States map

- In the single repository the Spring and Autumn and Warring States volumes share the same `seeds.txt` and the same engine, and no line changes owner in 475 BC, so the new version's 476 BC node and its Warring States 475 BC node have pixel-identical territories.
- This repository's territories come from the single repository, so they join the new Warring States volume. The old Warring States map (zhanguo-map) still uses the old algorithm and differs from this repository's 476 BC node by about 10% of the area; the two will match again once it is synced the same way.
- States on both maps (28 of them, including Qin, Chu, Qi, Jin, Zheng, Wu and Yue) have the same key and the same colour in this repository and the old Warring States map: their light and dark values in `STATE_COLORS` in `features.py` are identical. The new version uses the single repository's global palette (Qin, for instance, is black there, after the Five Phases); this repository does not follow it.
- The continuity applies to States colouring. Suzerain colouring exists only on this map, not on the Warring States map.

### 5. What is in `features.py`

| Name | Contents |
|---|---|
| `STATES` · `STATE_COLORS` | Clan names and profiles of the 67 states and tribal peoples, and light / dark territory colours |
| `STATE_KIND` · `STATE_ALIAS` | Tribal peoples (pale fill, dashed edge, not counted as states); period aliases (Zhongshan labelled "Xianyu" before 506 BC; the Rong of the Yi and Luo labelled "Luhun Rong" from 638 BC) |
| `ALLEGIANCE` | Suzerain colouring: which states are independent and from which year, with the grounds (Chu claims kingship in 704 BC, sends tribute and receives sacrificial meat in 671 BC, asks about the tripods in 606 BC; Wu claims kingship in 585 BC; Yue, Shu and others stand outside the Zhou feudal order, and the rulers of Xu style themselves king). States not listed acknowledge Zhou |
| `SNAPS` · `SNAP_SHORT` | 46 time nodes (772 BC is the opening node): year, title, a summary; the short labels set vertically on the timeline |
| `FIRST` · `PERIOD0` · `PLAY_MS` | The node shown first (632 BC), the start of the first node's period (781 BC, accession of King You), playback interval |
| `CAPITALS` | 92 capitals with start and end years (former capitals are shown as dashed squares) |
| `BATTLES` | 64 battles: year, outcome, commanders, course of events |
| `PASSES` · `CITIES` · `TOWNS` | Passes and fords, major cities, towns |
| `CULTURE` | 48 events, covenants, people and archaeological sites |
| `WALLS` · `RANGES` | The Fangcheng of Chu and the Long Wall of Qi; 24 mountain ranges |
| `NE_RIVERS` · `MANUAL_RIVERS` · `CANALS` · `MARSHES` · `NE_LAKES` · `LAKE_NOTES` · `RIV_OVERRIDE` | Ancient river names, hand-drawn rivers, canals (the Hangou and Heshui, shown from the year they were dug), ancient marshes, lakes |
| `PEOPLES` | 20 labels for neighbouring peoples, shown in the years they existed |
| `FALLS` | The fall of each state in the chronology: year, state, what happened |

### 6. Display rules

- Battles are shown only for the **current period**, i.e. after the previous node (exclusive) up to this node (inclusive); the caption bar lists "Battles this period", and clicking one locates it.
- Events, walls and canals appear only once they have happened; capitals show only the current capitals and former ones.
- Tribal peoples have pale, dash-edged territories and italic labels and are not counted in the header.
- The legend lists only the states alive in this period and those that fell in it (struck through), tribal peoples last.
- Zoom levels: the full view shows only state names, capitals and battles; passes, major cities, towns and modern names appear as you zoom in.
- Two colourings, switched in the header: **States** (each state in its own colour, the default) and **Suzerain**. In Suzerain colouring the Zhou royal domain takes the Zhou colour; states enfeoffed by Zhou that have not claimed kingship acknowledge Zhou and take a paler Zhou colour with hatching (nominally under Zhou, self-governing in practice); states that claim kingship or stand outside the Zhou feudal order are independent and keep their own colours; Chu, after claiming kingship, sent tribute to the Zhou king and received his gifts, so it also counts as acknowledging Zhou from 671 to 607 BC; tribal peoples are unchanged. A heavy line traces the outline of the Zhou realm formed by the royal domain and the states that acknowledge Zhou.
- Views are chosen from a drop-down (All, Central Plains, Jin & Qin, Qi & Lu, Jiang–Han, Wu & Yue).

---

## 6. Common changes

Content (ownership, entries, nodes, descriptive text, English) follows the single repository: make the change in the Spring and Autumn volume of lidai-yutu first, recompute the territories there and commit, then run `python tools/sync.py ../lidai-yutu` and `python run.py` here. Direct edits to this repository's `content/` are overwritten at the next sync. Only the following belong to this repository:

| To do this | Edit | Then run |
|---|---|---|
| Change colours | `STATE_COLORS` in `content/features.py`; for states on both maps, change the old Warring States map too | `python run.py --html` |
| Change fall-of-state entries in the chronology | `FALLS` in `content/features.py`; the English is `fall:year` in `content/en/misc.json` | `python tools/i18n.py lock` → `python run.py --html` |
| Change interface text | `U` in `src/template.html` (`zh` and `en` sets) | `python run.py --html` |
| Catch up with changes in the single repository | — | `python tools/sync.py ../lidai-yutu` → `python run.py` |

Before syncing, the script checks that both sides list the states in the same order; if the single repository adds a state, give it a colour in this repository's `STATE_COLORS` first.

---

## 7. English version

`docs/index.html` contains both a Chinese and an English interface, Chinese by default; switch with "中 | EN" at the top right of the map. The choice is remembered in the browser, and adding `#en` to the address opens the English directly. In English mode the map is labelled in English only; tooltips, the index, the chronology and the gazetteer add the Chinese name in small type after the English. Search matches both Chinese and English, case-insensitively.

- **The Chinese is the source text.** The English is stored separately in `content/en/` by file, key and field: entries use the key `category:ancient-name` (a second entry of the same category and name gets `#2`), nodes use the year, modern provinces `prov:name`, fall-of-state entries `fall:year`, period aliases `alias:key:name`.
- **Fingerprints.** `zh.lock.json` records the first 10 hex digits of the SHA-1 of the Chinese each English string was translated from. When the Chinese changes, the English counts as out of date; `assemble.py` is strict by default and stops on anything missing or out of date, and only `--draft` lets it through.
- **Tools.** `python tools/i18n.py status` shows counts of missing and out-of-date strings; `todo` exports the Chinese still to translate; `table` exports a Chinese–English table `build/i18n_table.csv`; `lock` records fingerprints.
- **Conventions** are in `content/en/GLOSSARY.md`; they match the Warring States map's, and names shared by the two maps are translated identically.

---

## 8. Tuning

The territory parameters (grid, costs, smoothing, simplification) live in the single repository, in `core/engine/config.toml` and the Spring and Autumn volume's `era.toml`; after changing them, recompute there and sync. This repository's `src/config.py` keeps only paths and base-map parameters (`BBOX`, the base-map clipping extent, and `LAND_SIMPLIFY`, the coastline simplification tolerance).

---

## 9. Sources and reliability

- **Territories**: inferred from the *Zuozhuan*, the *Shiji*, the *Guoyu*, the *Bamboo Annals* and other sources, and from the general outline of the Spring and Autumn maps in volume 1 of Tan Qixiang's *Historical Atlas of China*; compiled with AI assistance and not checked line by line against the original texts. The overall picture and the key years (e.g. Jin's conquest of Guo and Yu in 655 BC, Chengpu in 632 BC, Bi in 597 BC, Qi's conquest of Lai in 567 BC, Wu entering Ying in 506 BC, Song's conquest of Cao in 487 BC, Chu's conquest of Chen in 478 BC) are fairly reliable; the extent of the early states and of the margins (the Rong and Di, the Shu states, the lands south of the Yangtze, Ba and Shu) is rougher.
- **Boundaries**: entirely inferred, schematic lines. They only mean "this area belonged to this state".
- **Lesser states and tribal peoples**: the period had more than a hundred states; the map draws sixty. Lesser states not drawn separately (e.g. Wen, Yuan, Ying, Jiang, Su, Zhuanyu) are merged into a larger neighbour. The distribution of the Rong and Di follows scattered records in the *Zuozhuan* and is schematic.
- **Disputed points** are marked "one view" or "location disputed" on the map, e.g. the Chu capital Danyang, Old Jiang, the early Zhu capital and the moves of Qi (杞) eastward; early Chu draws on both the Dan–Xi and the Jing–Ju theories. The ends of Sui (Zeng) and Xu are not recorded; the map shows them at c. 360 and c. 390 BC.
- **English**: names and notes were translated by AI and independently reviewed; conventions are in `content/en/GLOSSARY.md`. Where the English and the Chinese disagree, the Chinese prevails.
- **Base map**: Natural Earth 1:10m (public domain); modern provincial boundaries are reused from the author's earlier map.

Corrections are welcome.
