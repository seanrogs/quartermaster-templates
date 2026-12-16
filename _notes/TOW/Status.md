# TOW status

What’s still open in the Warhammer: The Old World templates. The bug bash (PR 10, merged 2026-12-16) checked every Grand Army and Army of Infamy against its books; how each fix was found is in the git history. Settled decisions are in `Conventions.md`.

## Checking a family

1. `python3 tools/tow_statcheck.py --family "<family>" --show-missing` compares every unit’s and option’s stats and points with the book; `--options` compares option, mount and magic item allowance costs instead. Check by hand what it can’t find, and each composition against its list.
2. `python3 tools/tow_lint.py --family "<family>" --warn` checks the rules in `Conventions.md`, and that borrowed units match their sources in `tools/tow_sources.json`. Each finding is fixed, recorded in `tools/tow_lint_allow.json` with what settles it, or asked about.
3. Fix the source template first, then carry the fix to every template that borrows the unit.
4. Bump versions with `python3 tools/tow_bump.py <date> <templates>`, which updates the catalogue too.

Lint codes: `DRIFT-*` is a borrowed unit, option or item that differs from its source; `PEER` and `OPT-MISSING` are warnings, shown with `--warn`, for same-name units each book prints, and options the source has that the borrower doesn’t.

## Coverage

- **Checked against their books** (2026-12-15): Bretonnia, Tomb Kings, Empire, Dwarfs, High Elves, Wood Elves, Warriors of Chaos, Beastmen, Orcs & Goblins, Cathay, Renegade Crowns and the system file.
- **The Doom of Lord Carrard** (2026-12-16): Questing Host, Pledges of Honour and the Tomb Kings dynasties, after the user’s manual pass.
- **Ravening Hordes – Tomb Kings FAQ & Errata 1.5.4** (2026-12-16): Skeletal Steeds are Light cavalry.
- **Legacy and Renegades** (Chaos Dwarfs, Daemons of Chaos, Dark Elves, Lizardmen, Ogre Kingdoms, Skaven, Vampire Counts): only units shared with other families were checked. They stay as they are, and their 132 lint errors aren’t pursued (user, 2026-12-15).
- **Always Strikes First and Dogs of War:** third-party, checked for text problems only.

## Not checked

- **Champion of Ruin** and **Chieftain of Ruin** (Warriors of Chaos and Beastmen templates) come from a later Journal and haven’t been checked against it.
- **Ungrim Ironfist:** Royal Clan lets Slayers be Core and Doomseekers Special with Ungrim; the Journal’s wording on which armies he may lead isn’t checked.
- **Journal item notes:** Beastmen and Tomb Kings Journal items match in name, points and category; their notes aren’t recorded in the templates.

## Known findings

Found in the consistency review (2026-12-14) and still present on 2026-12-16. Most are in Legacy and Renegades templates.

- **Unit Strength:**
  - Vampire Counts Renegades: Crypt Horrors 1, should be 3; the Necromantic Acolyte’s Corpse Cart mount tally 3, should be 4.
  - Grand Cathay: Miao Ying has no tally.
  - Daemons of Chaos Renegades: the Exalted Seeker Chariot mount tally 5, should be 4; Disc of Tzeentch tally 1, should be 2.
- **Troop types:** Miao Ying has no unit troop type (each form carries its own; allowlisted).
- **Values that disagree:**
  - The War Hydra’s serrated maws AP: Dark Elves has both AP- and AP-1, Dark Elves Renegades AP-.
  - The Palanquin of Nurgle’s troop type: monstrous cavalry in Daemons of Chaos, heavy infantry in Daemons of Chaos Renegades.
- **Profiles to check against their own book:** the Dark Elves and Dark Elves Renegades Manticore venomous tail (copied from Warriors of Chaos).

## Open questions

None.
