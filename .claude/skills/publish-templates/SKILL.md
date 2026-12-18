---
name: publish-templates
description: List new or updated .qmtemplate files (or a changed .qmsystem) in catalogue.json and on the matching HTML index page (WHFB.html, WH40K.html, HH.html, GW.html, SciFi.html, Other.html), and write an update post in _updates/. Use whenever the user has added or changed templates and asks to add them to the catalogue, the page or the site, bump versions, or write an update/news post.
---

# Publish templates

Three files change for every release: `catalogue.json` (what the app downloads), the HTML index page (what the website shows), and a post in `_updates/`. Do all three unless the user asks for only some.

## 1. Find what changed

- `git status` shows new templates as untracked (`??`) files; changed ones show as modified. Ask only if nothing obvious is there.
- From each template, read these top-level plist keys (they come right after the big `Items`, `Organisation` and `Role Comparisons` blocks, so grep for them rather than reading the file):
  - `Army List Name`: the display name
  - `Group` (if present): the parent army it's a supplement to. No `Group` means it's a top-level army.
  - `System`: the game-system folder and catalogue ID (e.g. `TOW`, `HH3`, `WH40K3`)
  - `Version`: an integer date such as `20261213`
  ```bash
  grep -A1 '^	<key>\(Army List Name\|Group\|System\|Version\)</key>' "TOW/Some Army.qmtemplate"
  ```
- If the `.qmsystem` in that folder changed, read its `Version` too.

## 2. catalogue.json

- Find the game system with `"id": "<System>"`. Put the template in the `templateGroups` entry whose `name` matches its `Group`, after that group's last entry. A top-level army with no existing group gets a new group. Keep the 4-space indentation already used there.
- Entry shape:
  ```json
  {
      "id": "TOW-Witchfinders_Crusade",
      "version": 20261213,
      "name": "Witchfinders’ Crusade"
  }
  ```
  - `version` is the template's `Version` integer, copied exactly.
  - `name` is the `Army List Name`, with curly apostrophes (’).
  - Add `"filename"` only when the file name differs from `name` (e.g. the parent army is named `"… Grand Army"` but its file is `"Tomb Kings of Khemri"`). Leave `.qmtemplate` off.
  - Optional `"notes"` is a short list of what's inside (e.g. sub-factions). Add it only if the user gives some or similar entries have notes.
- For an **updated** template, change only its `version`.
- If the `.qmsystem` changed, set the system's `gameSystemVersion` to its new `Version`, and set the system's `notes` to a one-line summary of the change (e.g. `"Updates for Quartermaster 6.7"`).
- Check that the file still parses: `python3 -c "import json;json.load(open('catalogue.json'))"`.

### IDs

`<System>-<name>`: spaces become `_`, and `’`, `'`, `&` and `!` are dropped. A double space left by a dropped `&` becomes one `_`. Examples: `TOW-Nomadic_Waaagh`, `TOW-Orions_Wild_Hunt`, `TOW-Warriors_of_Wind_Field`, `TOW-City-state_of_Nuln`. The same ID is used in catalogue.json, as the HTML `<li id>`, and as the post's link anchor, so these must match.

## 3. HTML index page

- Find the page that already lists the system: `grep -l 'id="<System>"' *.html`. (TOW and WHFB6 are on WHFB.html; HH2 and HH3 on HH.html; and so on.)
- A supplement goes inside its parent army's `<ul class="supplements">`, after the last `<li>` there. A top-level army goes in the matching `<ul>` block among its peers. Copy the tab indentation of the neighbouring lines.
  ```html
  <li id="TOW-Witchfinders_Crusade"><a href="TOW/Witchfinders%E2%80%99%20Crusade.qmtemplate" download>Witchfinders’ Crusade</a></li>
  ```
  - `href` is the folder plus the file name, percent-encoded: space `%20`, `’` `%E2%80%99`, `&` `%26`, `!` `%21`, `(` `%28`, `)` `%29`.
  - In the link text, write `&` as `&amp;` and keep `’` as is.
  - Give the link the `download` attribute, as the neighbouring template links have, so browsers save the file instead of showing it.
- If the template is updated rather than new, the page usually needs no change.
- If the system's supplements changed (new book, errata), update the `<ul class="supplements">` under the `<System>-system` entry.

## 4. Update post

Create `_updates/YYYY-MM-DD-<system-slug>-<topic-slug>.md`, using today's date (e.g. `2026-12-13-old-world-battle-march-armies-of-infamy.md`). Older posts in `_updates/` show the house style. The format:

```markdown
---
title: "[Warhammer: The Old World](WHFB.html#TOW): Battle March Armies of Infamy"
note: Game system updated with … magic items
---
- [Guardians of the Underway](WHFB.html#TOW-Guardians_of_the_Underway)
- [Witchfinders’ Crusade](WHFB.html#TOW-Witchfinders_Crusade)
- [Kinbands of Fyr Darric](WHFB.html#TOW-Kinbands_of_Fyr_Darric)
```

- The `title` links the system's section heading, then names the source book or release after the colon. **The book name is the user's to give:** if the templates don't name it, ask, or use a placeholder and say so. Don't guess.
- Include `note:` only when the game system file changed or every faction was updated (e.g. `All factions updated with the July 2026 Errata`).
- The body is a flat or nested markdown list. It links each new template to `<page>#<id>` and gives a short phrase for other changes (e.g. `- Gargantuan Treemen, Blessings of the Elder Wood, and Kinbands`). Keep it terse, with no prose paragraphs.

## 5. Finish

Show the diff. Don't commit unless the user asks to.
