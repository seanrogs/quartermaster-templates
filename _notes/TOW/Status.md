# TOW bug bash status

Tracks each family through the process agreed on 2026-12-14. PR 10 stays a draft until every row is done and a final review, given `Conventions.md`, finds nothing new.

## Process for each family

1. **Source check.** Confirm the family’s rows in `tools/tow_sources.json`: the books, and the source of every unit and item (own, or borrowed from another template). Check each existing weapon profile against its own book. Missing profiles aren’t added.
2. **Lint and triage.** Run `python3 tools/tow_lint.py --family "<family>" --warn`. Each finding is either:
   - fixed;
   - recorded in `tools/tow_lint_allow.json` with the Conventions entry or review note that settles it; or
   - batched as a question for the user.
3. **Fix the source first, then propagate.** Fix the Grand Army (or the unit’s source template), then carry the fix to every template that borrows the unit, by script.
4. **Re-lint to zero** errors for the family, and zero for every family that borrows from it.
5. **App check** by the user.
6. **Commit** per family, with versions and catalogue entries bumped.

Lint codes: `DRIFT-*` is a borrowed unit, option or item that differs from its source; `PEER` and `OPT-MISSING` are warnings, shown with `--warn`, for same-name units each book prints, and options the source has that the borrower doesn’t.

## Families

Lint counts are errors at the start (2026-12-15, before triage), across the family’s templates.

| # | Family | Templates | Lint | Source | Triage | Fixed | App | Committed |
|---|---|---|---|---|---|---|---|---|
| 1 | System | TOW.qmsystem | 19 | | | | | |
| 2 | Crossovers | units borrowed across families (see `tools/tow_sources.json`) | in their templates | | | | | |
| 3 | Empire | The Empire of Man, City-state of Nuln, Knightly Order, Witchfinders’ Crusade | 67 | | | | | |
| 4 | Bretonnia | Kingdom of Bretonnia, Bretonnian Exiles, Errantry Crusade | 53 | | | | | |
| 5 | Dwarfs | Dwarfen Mountain Holds, Royal Clan, Expeditionary Force, Guardians of the Underway, Slayer Host | 39 | | | | | |
| 6 | High Elves | High Elf Realms, The Chracian Warhost, Sea Guard Garrison | 69 | | | | | |
| 7 | Wood Elves | Wood Elf Realms, Orion’s Wild Hunt, Host of Talsyn, Spirits of the Forest, Kinbands of Fyr Darric | 49 | | | | | |
| 8 | Tomb Kings | Tomb Kings of Khemri, Mortuary Cult, Nehekharan Royal Host, Barrow Kingdoms | 47 | | | | | |
| 9 | Warriors of Chaos | Warriors of Chaos, Heralds of Darkness, Wolves of the Sea, Hordes of Chaos | 116 | | | | | |
| 10 | Beastmen | Beastmen Brayherds, Minotaur Blood Herd, Wild Herd | 39 | | | | | |
| 11 | Orcs & Goblins | Orc & Goblin Tribes, Nomadic Waaagh!, Troll Horde | 142 | | | | | |
| 12 | Cathay | Grand Cathay, Jade Fleet, Warriors of Wind & Field | 71 | | | | | |
| 13 | Renegade Crowns | Renegade Crowns | 8 | | | | | |
| 14 | Chaos Dwarfs | Chaos Dwarfs, Chaos Dwarfs Renegades | 36 | | | | | |
| 15 | Daemons of Chaos | Daemons of Chaos, Daemons of Chaos Renegades | 38 | | | | | |
| 16 | Dark Elves | Dark Elves, Dark Elves Renegades | 19 | | | | | |
| 17 | Lizardmen | Lizardmen, Lizardmen Renegades | 10 | | | | | |
| 18 | Ogre Kingdoms | Ogre Kingdoms, Ogre Kingdoms Renegades | 10 | | | | | |
| 19 | Skaven | Skaven, Skaven Renegades | 17 | | | | | |
| 20 | Vampire Counts | Vampire Counts, Vampire Counts Renegades | 17 | | | | | |

Out of scope: The Doom of Lord Carrard (the user’s manual pass first), and the Always Strikes First and Dogs of War sets, which are only checked for text problems.

## Before merging

- [ ] Every family row complete.
- [ ] `python3 tools/tow_lint.py` reports 0 errors.
- [ ] One final independent review, given `Conventions.md`, `tools/tow_sources.json` and this file.
- [ ] PR 10 marked ready for review.

## Known findings carried into the family passes

From the consistency review (2026-12-14), still to fix in their families:

- **Rune allowances with no rune categories:** City-state of Nuln, Renegade Crowns and The Empire of Man.
- **Unit Strength:**
  - Vampire Counts Renegades: Crypt Horrors 1, should be 3; the Acolyte’s Corpse Cart mount tally 3, should be 4.
  - Jade Warriors detachments have no tally.
  - Gyrocopter has no Use Size.
  - Miao Ying has no tally.
  - Exalted Seeker Chariot mount tally 5, should be 4.
  - Daemons of Chaos Renegades: Disc of Tzeentch tally 1, should be 2.
- **Troop types:** Cathay “War machine, Skirmishers” (6 units) has no “;”; Miao Ying has no troop type; Prince Ulther’s Dragon Company is marked as a named character.
- **Named characters without Upper Limit 1:** Kiknik Toofsnatcha (Orc & Goblin Tribes, Nomadic Waaagh!), Ogdruz Swampdigga (Orc & Goblin Tribes), Harald Gemunsen (The Empire of Man).
- **Values that disagree:** Dark Elves and Dark Elves Renegades War Hydra serrated maws AP; Palanquin of Nurgle troop type; Gorebeast Chariot has no Armour Value; the Tomb King Warsphinx’s Tomb Guard Crew modelling.
- **Profiles to check against their own book:** the Dark Elves and Dark Elves Renegades Manticore venomous tail, and the Beastmen Brayherds Gigantic Spawn talons and maws, both copied from Warriors of Chaos.
