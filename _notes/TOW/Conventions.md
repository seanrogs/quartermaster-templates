# TOW conventions and decisions

The single reference for how the Warhammer: The Old World templates are written, and for every decision already settled.

**How it’s used:**
- Every review finding is checked against this file before it is reported or fixed. If a finding contradicts an entry here, it is dropped, or raised as a question to change the entry. It is never silently “fixed”.
- The lint script `tools/tow_lint.py` encodes the rules below. Its allowed exceptions, in `tools/tow_lint_allow.json`, each cite an entry here, or the book or decision that settles them.
- The source map `tools/tow_sources.json` names each template’s books, and the source of every unit and item: its own book, or the template it’s borrowed from. A borrowed unit must match its source unless an allowed exception says why not.
- What’s still open is in `Status.md`.
- A new decision is added here when it’s made, with its date. How each fix was found is in the git history (the bug bash, merged in PR 10).

Status: **agreed 2026-12-15.** The open questions were answered on that date; their answers are the entries marked (2026-12-15). The Legacy and Renegades templates were only checked for crossovers, so some of their files still differ from these entries.

---

## 1. File format

- **Reals:** whole-number reals are written bare: `<real>20</real>`, `<real>0</real>`. Empty arrays are `<array/>`.
- **Prerequisites:** on a unit or option, Prerequisite is always an array, even with one entry. On an allowance (a dict with `Items`, such as Magic Items, Magic Standard, Seasoned Commander or Veteran Abilities), a single prerequisite is a plain string. Only two or more use an array.
- **Unit Strength tallies:** always `<real>`, and named “Unit Strength”.
- **Versions:** a changed template gets the date of the change as its Version (YYYYMMDD), and its `catalogue.json` entry matches. Templates changed on different days have different versions; that is expected.

## 2. Text

- **Apostrophes:** curly ’ in every string: names, Special Rules, trait variants, prerequisites and item names. A trait variant and the prerequisites naming it must use the same character.
- **Quotes:** double quotes for inches stay straight (`R18"`).
- **Ellipsis:** “…”, never “...”, for example “*Pick Up And…”.
- **Encoding:** UTF-8 only, with no mojibake, non-breaking spaces, double spaces, or leading or trailing spaces.
- **Accented names** are kept as printed: Châlons, Löwenhacke, Élisse, Æther.

## 3. Special Rules and troop types

- **Format:** `Troop type; Rule, Rule, …`. Chariots are `Troop type; Armour Value N+; Rule, …`. The separator after the troop type is always “;”, never “,”.
- **Chariot mounts** say “Armour Value N+” too, never “Armour Save N+” (2026-12-15).
- **Troop types are lower case after the first word:**
  - “Regular infantry”, “Heavy cavalry”, “Monstrous creature”, “War machine”, “War beasts”.
  - Characters add “(character)”; named characters add “(named character)”.
  - Prince Ulther’s Dragon Company is “Heavy infantry (named character)” on purpose, though it’s a unit (user, 2026-12-15).
- **Bigger, Choppier Axe** keeps “Strikes Last”, as the Orc & Goblin Journal prints it (user, 2026-12-15).
- **Rider Movement:** cavalry riders have M “-”, except the Marauder Tribe Huscarls, which keep the Journal’s M4 (user, 2026-12-15).
- **Gigantic Spawn of Chaos** has no Gaze of the Gods option in Warriors of Chaos, Heralds of Darkness or Beastmen Brayherds, since its entry doesn’t list the rule; Wolves of the Sea keeps it, for Favour of the Gods (user, 2026-12-15).
- **Von Trickschotte’s Wondrous Arquebus** has Magical Attacks, which the errata adds though the Journal’s profile omits it (2026-12-15).
- **Same-name units each book prints for itself** stay as printed rather than matching: the Ogre Kingdoms Giant (T6 in the Legacy book, T7 in Renegades 1.5.3.2.1 and Ravening Hordes) and the Daemons of Chaos Daemon Prince (a different unit from the Warriors of Chaos one) (2026-12-15).
- **Named rules only:** Special Rules list only named rules, never summaries or paraphrases. A constraint that can’t be modelled becomes a structural limit or is left out. It never goes into Special Rules.
- **Army-wide rules** (Mercenaries, the army’s own special rules) aren’t added to each unit (Empire and Bretonnia Arcane Journals).
- **Items don’t list the rules they grant.** Rulebook and Battle March items such as Banner of Iron Resolve leave out the rule they give (rulebook and Battle March General’s Companion).
- **Rule names and parameters follow the book’s spelling.** For example: “Move through Cover”, “Regeneration (5+)”, “Magic Resistance (-1)”, “Hatred (all enemies)”, “Stomp Attacks (1)” and “Armour Bane (2, Unicorn only)”.
- **Hatred** is “(all enemies)” in lower case, as the book prints it, never “(All Enemies)” (2026-12-15).
- **Printed oddities kept:** the Cathayan Sentinel’s Warpstone upgrade reads “Magic Attacks”, as the book prints it. The Fires of Nan-Gau\* keeps “Single Use; Breath Weapon, …” (user, 2026-12-15).
- **Extra Attacks** carry the “+”, as the book prints them: “Extra Attacks (+1)”, “Extra Attacks (+D3)” (2026-12-15).

## 4. Weapon profiles

- **Forms:** `R:Combat•S:S•AP-1`, `R18"•S4•AP-1` and `R:N/A•S2•AP-3`. AP with no value is `AP-`, and AP that doesn’t apply is `AP:N/A`.
- **Strength modifiers** are written `S+1` and `S-1`, never `S:S+1` (2026-12-15). Unmodified Strength stays `S:S`.
- **Notes:** when a weapon has notes, its Special Rules end with plain **“Notes”**. Never add a book reference such as “Notes (RH p76)”.
- **Restriction-only notes** (user, 2026-12-15): a note that only says who may take the weapon, such as “Liche Priests only”, gets no “Notes”. The restriction becomes a prerequisite instead (`Liche Priest`, `cavalry/monster`). A note limiting an item to one Army of Infamy needs no prerequisite, because the item is only in that template. A note that also changes how the weapon works keeps “Notes”, and its restriction is still a prerequisite.
- **Bracketed characteristics** in a weapon profile, such as `I(+1)`, raise the wielder’s own characteristic. The app supports this (Diestro’s Blade).
- **Characteristic modifiers** are written one characteristic at a time: `•WS(+1)•I(+1)`, never `•(WS+1•I+1)` (2026-12-15).
- **Option stat modifiers** of the form “WS=3” are deliberate.
- **Which weapons have profiles** (user, 2026-12-14):
  - **Rule:** a weapon may have a profile only if the profile is printed on the entry of the model that carries it.
    - Weapons the entry refers to an “Armoury of X” list for get no profile.
    - A mount’s weapons count if the mount creature’s own entry prints them.
    - Units borrowed by an Army of Infamy or as mercenaries follow their source entry.
    - When the same creature appears in more than one book, each template follows its own book.
  - **Missing profiles are not a bug.** Existing profiles are checked against the source; missing ones aren’t added or reported.
  - **Wicked claws have no profile** (user, 2026-12-27):
    - Units and mounts whose entry prints wicked claws keep the “wicked claws” option, without Stats.
    - This is an exception to the rule above: the profile is printed with nearly every monster, so it is clutter.
- **Magic items can’t have sub-options,** so an item with two profiles keeps them merged in one Stats string (Thornspitter Stave).

## 5. Unit Strength

These follow the rulebook troop-type table:

| Troop type | Unit Strength |
|---|---|
| Infantry | 1 |
| War beasts | 1 |
| Cavalry | 2 |
| Monstrous infantry or monstrous cavalry | 3 |
| Swarms | 3 |
| Light chariot | 3 |
| Heavy chariot | 5 |
| Monsters and war machines | their starting Wounds |

- **Multi-model units** set “Use Size”. On single-model units it changes nothing.
- **Characters:**
  - An infantry character is 1. An Ogre character is 3.
  - On a monster mount, the total is the rider’s W plus the monster’s W, so the mount tally is that total minus the character’s own tally. This applies to howdah monsters too (Arachnarok, Khemrian Warsphinx). Characters with different Wounds therefore get different mount tallies.
  - On a chariot mount, the total equals the chariot’s Unit Strength (heavy 5, light 3), so the mount tally is 4 or 2.
  - On a cavalry mount, the total is the cavalry value: 2 for light or heavy cavalry, 3 for monstrous cavalry.
- **Settled cases:**
  - Orion is 5: monstrous infantry 3 plus two Hounds of Orion at 1 each (Wood Elf Arcane Journal).
  - Carnosaur: 6 for the Oldblood and 5 for the Scar-Veteran (Lizardmen Legacy).
  - The Bear of Loren is a war beast, so it stays at 1 despite its 2 Wounds.
  - Miao Ying has no unit troop type or tally; each form carries its own: 1 for her human form (heavy infantry) and 7 for her dragon form (behemoth, 7 Wounds) (user, 2026-12-16).

## 6. Prerequisites, traits and limits

- **Character names in prerequisites are singular**, such as “Anvil of Doom / Runesmith” and “Goblin Boss / Night Goblin Boss” (user, 2026-12-15). Unit names that are plural in the book (Flagellants, Knights Panther) and equipment (lances) stay as written.
- **Matching:**
  - Only trait variant names are enforced: `X`, `no X`, `not X`, `!X`, and `A / B` alternatives.
  - The app splits a prerequisite on “,” (AND) and “/” (OR). Alternatives may name variants of different traits: “Daemon of Khorne General/Renegades” passes when either is chosen.
  - Anything else, such as a unit, an option or “0-1 per 1,000 points”, is shown as a note and always passes.
  - Note-style wording is kept as written; it isn’t reworded to “make it match”.
- **Limit notes** read “0-1 per 1,000 points”.
- **Advisory notes are flexible.** A note restating a restriction the app can’t enforce (such as “0-1 per 1,000 points”) is fine where it makes the list easier to refer to. Existing notes aren’t flagged or removed for being advisory, and adding one is a judgement call.
- **Army variants** use a Trait (`Army`, or a set name such as `Host of Men` or `Clan`). A difference affecting only one unit stays a plain requirement.
- **Unit Limits** scale with game size through `Per Points`. A Unit Limit can’t depend on a trait, so a limit that differs by army variant is a note.
- **Settled prerequisites:**
  - Core Boar Boyz need an Orc Warboss or Orc Bigboss General. The FAQ’s “only … Orc Warboss” answers a question about a Black Orc Warboss, so the Bigboss stays (agreed).
  - The Renegade Prince’s and Captain’s lance prerequisite reads “mounted” where Grand Cathay uses “mount”. Both are notes, so neither is enforced.
- **The General option** exists only in the Orc & Goblin and Vampire Counts templates. That is not a bug (Orc & Goblin Arcane Journal).
- **Path to Glory:**
  - Seasoned Commander is the characters’ allowance. Veteran Abilities is the units’, and only for infantry or cavalry, not swarms or war beasts (Razing of Westerland).
  - Their “Path to Glory” prerequisite is a note.
- **Items marked “\*”** can be taken more than once, and normally set `Multiple`, which lets one model take the item more than once. Items the book limits to one per model don’t (2026-12-15):
  - The Fires of Nan-Gau\* and Seal of Xing Po\* (Grand Cathay Arcane Journal).
  - Wizard’s Staff\*: “0-1 per Wizard” (Forces of Fantasy 1.5 errata).
  - Scroll of Invocation\*: “0-1 per Wizard” (The March of Chaos).
  - Mantle of Stone\*: “0-1 per model” (Renegades).
  - Horned One\*: one per Saurus Hero on a Cold One, by its own wording.
  - The Armour of Jet\* (The River of Bones): it’s a suit of armour, and a model wears one.
  - ’Eadbuttin’ ’At\*: “0-1 per model” (Ravening Hordes errata; user, 2026-12-15).
  - Scroll of Binding\* has no such limit, so it sets `Multiple` in both Chaos Dwarfs templates.
- **The “\*” rule is for magic items only.** Path to Glory abilities (Veteran Abilities, Seasoned Commander) are veteran skills, not magic items, so they may set `Multiple` without a “\*” (user, 2026-12-15).
- **Battle Standard Bearer** (2026-12-15): the option is named “Battle Standard Bearer” in every template, with Maximum 1. A “0-1” prerequisite on it is an advisory note and may stay.
  - It costs 25 points in every army except the Bretonnian ones, where it’s free (user, 2026-12-28). The third-party Dogs of War template keeps its free one, which is assumed correct. The bearer can buy any magic standard, or the army’s own version of one.

## 7. Organisation

- **Detachments:**
  - A detachment is an Attached Unit of its parent only when both are in the same role.
  - Otherwise it’s its own unit, tied to its parent with a Link Requirement and a Prerequisite.
  - A detachment’s minimum size is 5 where its parent’s is 10.
- **Allies:** Armies of Infamy have no Allies role. Grand Armies keep theirs.
- **Named characters** in an Army of Infamy are allowed or not by the wording of their own entry, not by the composition list. Orion stays in Spirits of the Forest.
- **Army of Infamy differences** (limits, roles, granted or removed rules) that the Journal explains are settled, and those the lint sees are recorded with their reasons in `tools/tow_lint_allow.json`. Examples:
  - Wolves of the Sea Marauders take Ambushers with no limit.
  - Wild Herd has its own Ambushers structure.
  - Minotaur Blood Herd units are Impetuous.
  - Knightly Order’s trait prerequisites.
  - Royal Clan’s +25 rune allowances.
  - Nomadic Waaagh! characters are mounted by default.
  - Royal Clan Warriors’ standard runes are 75 and the Rangers’ 50, Riches & Heirlooms included; the Warriors’ standard has no “0-1 per 1,000 points” note.
  - Jade Fleet keeps Miao Ying’s “0-1 per 1,000 points”, though its list omits it (she’s unique), and its Empire mercenaries have no Veteran State Troop to attach detachments to.
  - Bretonnian Exiles keeps Anointed Armour and the Grail Pendant in its item list, though no Exile can take the Grail Vow. They’re harmless.
  - Hordes of Chaos takes magic items from two armies; each item is marked with its own army’s name as a note, which the app can’t enforce.
- **Chaotic Traits** (Razing of Westerland): Battle Hunger is infantry only. Unnatural Fortitude and Longstriders are left off models in heavy or full plate armour.
- **Common items live in the system file:** the rulebook and Battle March items, Corrupted Magic Items, Relics of Ancient Barrows and Artefacts of the Shadowlands. Champions of Nehekhara is a Battle March rule and isn’t in a template.
- **Badlands Ogre Bulls** are only in Orc & Goblin Tribes and the lists that name them, not in every Grand Army (Orc & Goblin Arcane Journal).
- **Mount crew and beast sub-options** that cost nothing set Count equal to their Maximum, so the crew shows as present (2026-12-15). For example, a Tuskgor Chariot’s Tuskgors.
- **Options nest one level under a mount at most:** the app doesn’t show deeper options. A mount’s crew gear goes in sibling options after the crew, not under it, as on the Tomb King’s Khemrian Warsphinx (user, 2026-12-15).
- **Mercenary units borrowed by an Army of Infamy** take their values from the source army’s template. Only the AoI’s own rules change them. They don’t gain the Mercenaries rule (Bretonnia Arcane Journal).

## 8. Legacy and Renegades

- **Legacy templates** (Chaos Dwarfs, Daemons of Chaos, Dark Elves, Lizardmen, Ogre Kingdoms, Skaven and Vampire Counts):
  - They carry Legacy 1.1 plus the Renegade Legacy Pack 1.5, chosen by the `Army` trait (`Legacy` / `Renegades`).
  - Legacy-only content uses “Legacy”, never “not Renegades”.
  - A limit that applies only to Legacy or only to Renegades is a note, such as “1+ for Legacy” or “(Renegades: 0-2 … per 1,000 points)”.
- **“… Renegades” templates** follow the Renegades 1.5.3+ drafts, and the Ogre Kingdoms and Dark Elves ones follow FINAL 1.5.3.2.1 (2026-12-28):
  - Struck-through text is deleted.
  - Yellow-highlighted text is still in development and is left as the template has it.
- **Comparisons:** a Legacy template and its Renegades version differ in content by design, so they aren’t compared with each other. Their formatting follows this file, and any unit they borrow from another army is compared with that army.
- **Settled Legacy and Renegades cases:**
  - Skaven warpstone tokens 0-3 are meant to be filled in after rolling the D3.
  - Pyrocaster keeps its usual spelling.
  - The Bloodthirster’s weapon group has no default.
  - The Lizardmen Renegades Slann Mage-Priest is “Monstrous infantry” without “(character)”, as the draft prints it.
  - Lizardmen Saurus Warriors have one entry with no minimum and the note “1+ for Legacy” (user).
  - Chaos Dwarfs Renegades war machines: the draft strikes out “0-1 war machine per 1,000 points”, leaving Magma Cannons and Dreadquake Mortars unrestricted and Deathshriekers 0-2 per 1,000 points.
  - The Ogre Kingdoms Renegades Hunter’s Ambushers and Scouts options sit in its mount group, so they can’t be taken while mounted.
  - The Bloodwrack Stare’s two profiles are two sibling options, “Bloodwrack Stare (ranged)” and “(combat)”, as the book names them.
  - The Dark Elves Renegades Cauldron of Blood is both a Death Hag’s mount and a Rare unit. Its “0-1 per 1,000 points, including character mounts” is a limit on the Rare unit and a note on the mount, because a limit can’t count mounts.

## 9. Sources

- **Books:** the rulebook PDFs are in the iCloud Books folder; search there rather than asking.
- **Errata:** FAQ & Errata pages are read as images, because pdftotext interleaves their columns.
- **Renegades drafts:** struck-through text must be found on the page images, because pdftotext keeps it.

## 10. Out of scope

- The Always Strikes First and Dogs of War sets are third-party. They are only checked for text problems.

---

## Open questions

None. Q1–Q9 were answered on 2026-12-14 and 2026-12-15, and their answers are in the sections above.
