# MTG Commander Collection Manager

Desktop application to manage a physical Magic: The Gathering Commander collection and compute optimal deck reassembly plans using integer linear programming (OR-Tools).

## Features

**MTG-Rebuilder** (repo / package / binaries). The window title remains *MTG Commander Collection Manager*.

Prebuilt **Downloads** track **`v1.4.0`** (per-copy finish, language, condition, and a visual print picker; the side preview and the Inventory image grid show that printing).

### Collection

- Physical inventory in SQLite, grouped by card: total / free / assigned
- Inventory table: Name · CMC · **Mana** (printed cost as Scryfall symbols) · Colors (WUBRG as Scryfall mana symbols) · **Rarity** (C/U/R/M; sort C→U→R→M) · Total · Free · Assigned · In decks; sortable columns; **read-only cells** (edit only via **Edit copies**)
- Search by card name; **Filter** dialog for free copies, type, **subtype (Elf, Aura…)**, armed-deck exclusion, color identity (**at most / exactly / at least**, plus **colorless only**), **rarity (C/U/R/M)**, and mana value
- The Filter button counts what is on (`Filter (3)`) and every active filter shows up as a **chip** above the table, so you can drop one without reopening the dialog
- **Scryfall search** *(online only)*: a round Scryfall logo at the right of the search bar switches the box to full Scryfall syntax, tags included (`otag:ramp`, `art:`, `function:`…); press Enter or the magnifier to run it, and only cards you own are shown
- **Image view** *(requires card images on)*: virtualized grid ≤5 faces/row; on-demand download as tiles appear; arrow-key navigation (Right continues on the next row) plus Home/End; **Sort by** + Asc/Desc without leaving the grid (same order as the table); field list under the side preview. A tile uses the printing recorded on a physical copy when one exists
- Add a single card or paste a whole list (multi-format / Moxfield or Archidekt URL) into free inventory
- Optional **edition tracking**: turn it on in Browse → Customize to show the Edition column and to ask for a set after rebuilding a deck. **Edit copies** is always available and records finish, language, condition, and the printing. The printing opens a grid of arts (set and collector number come with the picture you pick). Language codes show in capitals (`EN`, `ES`)
- Card image preview beside the table (on-demand download; flip for double-faced cards). When a copy has a printing, the preview shows that art; if several copies differ, it follows the one updated last

### Decks

- Import with auto-detect: Moxfield MTGO, Archidekt, Arena, MTGO `.dek`, or public Moxfield / Archidekt URL
- Armed / dismantled status with automatic physical-copy assignment
- **Format tag** per deck (default **EDH / Commander**; stub Other with no rules yet). Shown in the deck list and details; picker on import and Edit name / commander
- Command zone: commander plus optional Partner / Companion / Background
- **Edit list** (free size/quantities; `{current}/{target}` with a soft ⚠ if the format size does not match; never blocks save), **Update list** (paste/file/URL then the same qty + Free-copies table so you can add physical copies or keep inventory; if the list names a set, number, or foil that owned copies do not already record, you are asked how many of those are new physical copies), export (5 formats), delete
- Search, filter by **format** (All / EDH·Commander for now) and status, ephemeral sort (number / name / armed status), and reorder decks (Move up/down when sorted by number ascending)
- Selected deck: commander preview, full card list, and preview of the selected card (Partner / Companion / Background appear in the list)
- Card list display controls above the selected-card preview: sort by mana value or alphabetically (ascending/descending) and **group by type** (Command zone / Creatures / Instants / … / Lands headers)
- Selected card, above its image: copies in inventory, free copies, and how many deck lists include it (basics show “unlimited” for the first two). A fourth line appears when a copy has finish, language, condition, or a collector number recorded
- Deck statistics around the commander: lands / x̄ mana value (with and without lands) / type breakdown / mana pips above, and a mana-curve bar chart below (creatures vs non-creature, lands excluded); both hide automatically when the window is small
- Advisory ⚠ that never blocks: Scryfall Commander legality, game-rule checks, and optional **house banlist** (Customize); legality/rules visibility is toggleable
- Lock / unlock a deck so Optimize will not dismantle it (ɸ in the list)

### Optimize

- ILP plan: minimize how many **armed** decks to dismantle to assemble a target
- **Armed set:** add decks you want armed at the same time (including already-armed ones to keep); viability is for the whole set
- **Locked decks** (Decks tab, ɸ): permanent — Optimize will not dismantle them; cards they hold still appear under Still missing
- Armed decks in the plan are kept without locking them in Decks (session-only keep)
- Equally optimal plans are ordered so the one drawing the most cards from a single donor comes first; every plan stays selectable
- Confirm / cancel to apply; searchable target picker; clear status when already armed or infeasible
- Free inventory and decks to dismantle sit side by side. Under the summary, **Group by** Color / Cost / Type. With none checked, both lists stay flat (alphabetical inside each deck). Checking one or more nests the cards in that order: color identity (white through colorless), mana value, then the same type buckets as the deck list
- Free inventory + unlimited basics count toward coverage; tokens are ignored (not stored on lists)
- **Viable plans** sub-tab: explore which sets of N decks fit physical stock (names only). Cache per N/ɸ, background calculate, filter by several decks added one at a time as chips (only combinations including every chosen deck; suggestions only offer decks that still appear alongside them in some calculated size, and each size shows its match count, e.g. `4 decks (26)`), collapsible combination groups, commander image grid / inline image view, **Send to assembly plan** (alphabetical queue)

### Browse & data

- Offline card cache via Scryfall bulk (`oracle_cards` / optional `unique_artwork`); Art Series excluded; reversible prints handled in unique-artwork sync
- Local JPEGs under `data/images/`; refresh legality + image URLs for the collection without a full re-bulk
- Browse: Overview, **Customize** (display incl. dark/light/system theme — default dark, warning toggles, house banlist), card search, availability (name filter), activity **History** (filter, load more, CSV, undo / redo last), Scryfall
- UI in English or Spanish; theme preference persisted (new installs default to dark)

## Download

Prebuilt binaries: **https://github.com/HobbitElegante/MTG-Rebuilder/releases/latest**

- Linux: `.AppImage` — `chmod +x` then run.
  - Optional application menu:
    ```bash
    chmod +x MTG-Rebuilder-*.AppImage
    ./scripts/install_linux_desktop.sh /path/to/MTG-Rebuilder-*.AppImage
    ```
    (`--uninstall` removes the menu entry and the copied AppImage; your database stays in the user-data folder.)
- Windows: `.zip` — unzip and run `MTG-Rebuilder.exe`.

Feedback: [Issues](https://github.com/HobbitElegante/MTG-Rebuilder/issues) · [Discussions](https://github.com/HobbitElegante/MTG-Rebuilder/discussions) · Support: [Ko-fi](https://ko-fi.com/hobbitelegante)

Local development setup is below.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Setup

```bash
cd MTG-Rebuilder
uv sync --all-extras
```

Or with pip:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run

```bash
uv run mtg-rebuilder
```

Or:

```bash
python -m mtg_rebuilder
```

In development, the SQLite database is created at `data/mtg_rebuilder.db` (gitignored) and optional card images under `data/images/`. Packaged builds (AppImage / Windows folder) store the same files in the platform user-data directory; override anytime with `MTG_REBUILDER_DATA_DIR`. On every launch, Alembic applies any pending schema migrations automatically (fresh clone → baseline schema; older local DBs → one-time bridge + stamp).

## Tests

```bash
uv run pytest
```

399 tests passing locally (includes path-migration cases after rename). Widget tests (image grid, filter dialog, chip bar, mana icons) need Qt: they run locally (`QT_QPA_PLATFORM=offscreen`) and skip automatically on the headless CI runner.

## First-time setup

1. Run the app.
2. **Browse → Scryfall → Download oracle-cards bulk pack** (one-time, ~170 MB, requires network).
3. Optional: **Use unique-artwork** for better default art; **Download images (collection)** for local JPEGs of owned/list cards.
4. Import decks from the **Decks** tab (**Import new list**). New lists default to **EDH / Commander**; you can change the format tag on import or later under **Edit name / commander**.
5. Optional: **Browse → Customize** → switch language or theme (dark default; also light / system), toggle images / edition tracking / deck warnings, or edit the house banlist (all persisted).

## Importing a deck

1. Open the **Decks** tab → **Import new list** (form fills the whole tab).
2. Enter deck name, **format** (default EDH / Commander), and optional commander; use **+** for Partner, Companion, or Background if needed (a Moxfield URL can fill commander/secondary for you).
3. Paste the list, a public **Moxfield** or **Archidekt** deck URL, or click **Load file** (`.txt` / `.dek`).
4. Click **Confirm list**. If you pasted a deck URL, the app downloads the deck, fills the form, and asks you to confirm again after review.
5. Choose **Armed** or **Dismantled**:
   - **Armed:** physical copies are created/assigned automatically. Shared cards across armed decks get additional copies.
   - **Dismantled:** mark which cards from the list you still have available (−/+) → free inventory copies.

Supported paste formats (auto-detected): Moxfield `Copy for MTGO`, Archidekt text, MTG Arena (`Commander` / `Deck` sections), MTGO `.dek` XML.

Export from Moxfield: `More → Export → Copy for MTGO` (or paste the deck URL). Archidekt: paste the public deck URL, or export text.

## Editing, updating, exporting, and deleting decks

- **Edit list:** table of cards with list quantity (−/+), free inventory (−/+), replace, and **Add** (no size cap). Header shows `{current}/{target}` for the deck’s format (e.g. 92/100 in Commander; Companion is excluded from the count) and a soft ⚠ if they differ — save is never blocked. Cards that are banned / not legal / restricted in Commander show ⚠ on the right of the Name column (tooltip; advisory only).
- **Update list:** opens the full-tab panel bound to the selected deck (name locked, format locked, command zone prefilled). Paste a list, load a file, or paste a Moxfield / Archidekt URL, then **Review update** opens the same qty + **Free** table as Edit list (plus before→after count, unrecognized lines, and a hint to raise Free only when you need new physical copies). **Apply update** writes the new list and any Free-copy changes. Armed decks are re-armed automatically.
- **Edit name / commander:** rename the deck; change the **format** tag; set or clear the commander; use **+** to add Partner, Companion, or Background (second card field). Cards must be in the local Scryfall cache.
- **Export list:** opens a dialog with a format picker (MTGO / Moxfield / Arena / Archidekt / MTGGoldfish); copy to clipboard.
- **Delete list:** choose how many removable copies to drop per card; copies on other armed decks are never removed.
- **Filter / sort / reorder:** search by deck or commander name; **Format** (All formats / EDH·Commander for now; more formats later); show All, Armed only, or Dismantled only; sort by number, name, or armed/dismantled (ascending/descending — display only; does not rewrite saved order). Move up / Move down persists custom order and is enabled only when sorted by number ascending (reorder does not refresh Inventory/Browse).
- Selected deck: summary under the deck list (format, coverage / commander / secondary); to the right, commander column · full card list · image of the selected card. Secondary command-zone cards are in the list (no dedicated preview column). The deck list shows `[EDH / Commander] [Armed]` (or Other) next to each name.
- Above the selected-card image (separated from the deck filter row by a divider): **Filter by** mana value / alphabetical plus an ascending/descending toggle, and **Group by type** — the list splits into Command zone / Creatures / Instants / Sorceries / Artifacts / Enchantments / Planeswalkers / Battles / Lands / Other headers (a multi-type card lands in its first bucket, e.g. artifact creatures under Creatures; any land under Lands). Display-only and per-session, like the deck sort. Under those controls, the selected card shows **Copies in inventory**, **Free copies** (not assigned to an armed deck), and **Decks using it** (every list that includes the card, including this one). Basic lands say “unlimited” instead of a copy count. Hover the lines for the short explanation.
- The commander column also shows deck statistics on top (lands with basics; x̄ mana value without and with lands — hover for “x̄ = average”; type breakdown in a two-column grid; mana pips) and a mana-curve chart at the bottom (X = mana value 0–7+, Y = card count; green = creatures, blue = non-creature; lands excluded). If the window is too short, stats and chart hide so the commander image keeps its space.
- Decks with format-legality or rule issues show ⚠ left of `[EDH / Commander] [Armed|Dismantled]` (hover for details). Rules follow the deck’s format tag (Commander = 100 / singleton / identity; Other = no checks yet).

Tip: **Edit list** can grow or shrink the list (add forgotten lands, change quantities). Use **Update list** when you want to paste/sync a whole list from Moxfield or a file and review Free copies at the same time. The edit dialog table grows when you resize the window.

## Inventory

1. Open the **Inventory** tab.
2. Table columns: **Name** · **CMC** · **Mana** · **Colors** · **Rarity** · **Total** · **Free** · **Assigned** · **In decks** (deck names only, or — if fully free). With edition tracking on, an **Edition** column appears. CMC is the numeric mana value (e.g. GGG → 3; hover the header for the full label). **Mana** is the printed cost as Scryfall symbols (hover a cell for the text; lands show —). Colors show WUBRG identity (— if colorless). Name is the wide column.
3. Click a column header to sort (text A–Z / Z–A; numbers high→low first, then reverse). Hover **In decks** for the full list when a card is in several decks.
4. Use the search bar to filter by card name. **Filter** opens a dialog for: only cards with free copies, type (checkboxes), **subtype** (search and add — the picker lists the subtypes present in your collection, and they narrow the checked types), hide cards in armed decks (all or specific), color identity, rarity (C/U/R/M), and mana-value comparisons. Each section title carries an ⓘ with its help text, and the form scrolls instead of growing past the screen. The pickers disable **Add** and say why when what you typed matches nothing, matches several options, or is already on the list.
   **Scryfall search** *(needs internet)*: when Scryfall is reachable, a round Scryfall logo appears at the right of the search bar. Click it to switch the box to Scryfall syntax; a magnifier button appears to its left. Typing does not search. Press **Enter** or the magnifier to send the whole query (full syntax, tags included). The table then shows only the matching cards you own, still narrowed by any active filter chips. Every result page is read, with progress (`page 5 of 14`) under the bar. While it runs, the magnifier becomes a stop button. Editing the text keeps the last result until you confirm again. A rejected query shows Scryfall's reason and keeps the previous result. Click the logo again to go back to name search. If the connection drops, the logo hides and name search comes back. Scryfall only allows about two search pages per second, so broad queries take a while: `otag:ramp` (14 pages) about 15 s, `t:creature` (109 pages) about 3½ minutes. For plain type / color / mana value, the offline **Filter** dialog is instant.
5. Color identity has a **match mode**: *at most* these colors (Scryfall `id≤`), *exactly* them, or *at least* them. No letters checked means no color filter, so cards with no color at all have their own **Only colorless cards** switch, which overrides the letters.
6. The **Filter** button shows how many filters are on (`Filter (3)`), and each one becomes a **chip** above the table. Click a chip's ✕ to drop that filter, or **Clear all** to drop the lot — no need to reopen the dialog.
7. **Image view** *(next to Filter; requires card images enabled in Customize)* replaces the table with a scrollable grid (up to five faces per row). Missing local JPEGs download in the background as tiles appear; a tile without art yet shows the card name and a loading note. Move with the arrow keys (Right past the end of a row continues on the leftmost card below), Home/End for the first/last card, and Enter to refresh the preview. While Image view is on, **Sort by** and ascending/descending reorder the grid using the same keys as the table headers. Select a tile to refresh the side preview and the field list under it.
8. **Add new card to collection** — search the local Scryfall cache and add free copies (−/+). Basics and tokens are excluded (unlimited / not trackable).
9. **Add list to collection** — opens a full-tab paste area (Load file · Confirm list · Cancel). After confirm, adjust how many copies to add per identified card (starts at 1; 0 or Remove excludes), replace mis-resolved cards, and on the right edit unrecognized lines then **Recheck** or **Remove** them. Confirm adds free inventory copies.
10. Select a row (or a grid tile) → **Edit copy count** — change total physical copies (floor = copies assigned to armed decks).
11. The panel on the right shows the selected card and inventory fields. Missing preview images are fetched from Scryfall in the background and cached; drag the splitter to resize it.

## Optimizer

1. Import decks and mark currently assembled ones as **Armed**. Optionally **Lock** (ɸ) decks you never want Optimize to dismantle.
2. For dismantled decks, register available copies during import or while editing.
3. Open **Optimize**, search a deck (armed or dismantled), and click **Add to plan**. Repeat to build the set you want armed together — add already-armed decks to keep them without locking in Decks.
4. With two or more decks, the summary shows whether the **whole set** can be armed at once (N unique donors, or infeasible). Inventory and dismantle panels sit side by side and, for a set, are grouped per target (`For …` / `Para …`). **Group by** Color, Cost, or Type subgroups those cards; leave the boxes unchecked for the flat list.
5. **Confirm plan** applies every viable step in order; **Cancel** clears the set.
6. If a step has multiple optimal dismantle sets, choose one from its dropdown before confirming.

## Offline Scryfall cache

1. Open **Browse → Scryfall**.
2. Click **Download oracle-cards bulk pack** (one-time, ~170 MB) for offline name resolution. When Scryfall publishes newer data, the button becomes **Update**.
3. Optional: **Use unique-artwork** (~250 MB) for better default card art (still one row per `oracle_id`).
4. Optional: **Download images (collection)** or **Download images (full cache)** — saves Scryfall `normal` JPEGs under `data/images/{oracle_id}.jpg` (skips files already on disk). Bulk download only fetches front faces; back faces arrive on demand when you flip a card.
5. After sync, imports and lookups work offline for cached cards.
6. Individual API lookups are also saved automatically when online.
7. **Refresh card data (collection)** — updates Commander legality and image links for cards you own or have on deck lists (batched Scryfall API; much faster than a full bulk re-download). Use this when banlists change, or after upgrading so ⚠ warnings and back-face images work.
8. **Browse → Cards:** type a name to search; the UI does not load the entire cached catalog at once. Selecting a row shows the card image on the right.

## Project layout

```
src/mtg_rebuilder/
  algorithms/     # ILP optimizer, Commander rules, format-rule profiles, card helpers
  api/            # Scryfall + Moxfield HTTP clients (bulk + CDN image download)
  database/       # SQLite + Alembic (session, migrate, alembic/versions)
  i18n/           # EN/ES translations
  models/         # SQLAlchemy models (ActivityEvent, Card.commander_legality/image_uri_back, …)
  repositories/   # Thin data-access layer (Card, Copy, Deck, Activity, Settings)
  services/       # Business logic / orchestration (uses repositories for SQL)
  ui/             # PySide6 desktop UI (+ deck_list_display, assembly_grouping, inventory_display, inventory_image_layout, card_preview, inventory_image_grid, …)
tests/
  fixtures/       # Sample exports (kellan, arena, archidekt, mtgo .dek)
scripts/          # build_linux.sh, build_windows.ps1, install_linux_desktop.sh, make_windows_icon.py
packaging/        # PyInstaller spec, AppImage .desktop + icon, Windows .ico
alembic.ini       # Dev CLI for new revisions (`alembic -c alembic.ini …`)
```

**Changing the schema:** add a revision with `alembic -c alembic.ini revision --autogenerate -m "…"`, review it under `database/alembic/versions/`, then launch the app (migrations run on startup).

## Latest (v1.4.0)

**v1.4.0** lets you record the physical printing of each copy and shows that art in Inventory.

- **Edit copies:** finish, language, and condition stay as menus (language codes in capitals). **Print** opens a grid of every art, in the spirit of Scryfall's “View all prints”. Choosing a picture records the set and the collector number with it. The same grid is offered after Optimize for copies that still have no set
- **Preview and image grid** follow that printing. If several copies of the card name different printings, the one you updated last is the picture. The usual card image remains when no copy has a printing
- **Deck list update:** when the pasted list names a set, number, or foil that your copies do not already record, the app asks how many of those are new physical copies (the default is none, so inventory is not filled in by surprise)
- **Also in this tag, since v1.3.0:** Viable plans can be filtered by several decks at once; startup no longer measures the whole image cache; lookup indexes on copies, deck lists, and assignments
- **v1.3.0:** Scryfall search in Inventory (online, full syntax); card stock above the selected card in Decks; import fix when the same card appears on two lines
- **v1.2.1:** Inventory Mana column; full mana-symbol set (hybrid / Phyrexian / snow / 0–20); Windows `.exe` file icon; Viable plans *Largest number* ~60 s → ~0.1 s
- **v1.2.0:** Inventory filter chips + counter; color identity modes (at most / exactly / at least) and colorless-only; CMC guards; picker feedback; Scryfall mana symbols; Qt window icon
- **v1.1.1:** Inventory Image view empty-block fix, keyboard navigation, loading placeholders
- **v1.1.0:** free-size **Edit list**; per-deck **format tag**; Decks **Format** filter; **Update list** → qty/Free dialog
- **v1.0.0:** first stable **MTG-Rebuilder** rename; Inventory **Image view**; Linux `.desktop` install; Optimize **Viable plans**; ASCII **MTG-R**

**Next:** real rules for non-Commander formats · Optimize advanced (priorities / cards moved / plan stats / which physical copy to move).
