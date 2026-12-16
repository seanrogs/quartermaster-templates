# TOW bug bash status

Tracks each family through the process agreed on 2026-12-14. PR 10 stays a draft until every row is done and a final review, given `Conventions.md`, finds nothing new.

## Process for each family

1. **Source check.** Confirm the family’s rows in `tools/tow_sources.json`: the books, and the source of every unit and item (own, or borrowed from another template). Check each existing weapon profile against its own book. Missing profiles aren’t added. Then:
   - `python3 tools/tow_statcheck.py --family "<family>" --show-missing` compares every unit’s and option’s stats and points with the book’s table;
   - `python3 tools/tow_statcheck.py --options --family "<family>" --show-missing` compares option, mount and magic item allowance costs;
   - check by hand what either script can’t find, and each template’s composition (roles, limits, per-1,000-point limits) against its composition list.
   Differences an erratum explains go in the allowlist with codes `STAT` and `STAT-OPT`. OCR’d books (River of Bones, March of Chaos) read across columns, so check a doubtful line on the page image.
2. **Lint and triage.** Run `python3 tools/tow_lint.py --family "<family>" --warn`. Each finding is either:
   - fixed;
   - recorded in `tools/tow_lint_allow.json` with the Conventions entry that settles it; or
   - batched as a question for the user.
3. **Fix the source first, then propagate.** Fix the Grand Army (or the unit’s source template), then carry the fix to every template that borrows the unit, by script.
4. **Re-lint to zero** errors for the family, and zero for every family that borrows from it.
5. **App check** by the user.
6. **Commit** per family, with versions and catalogue entries bumped.

Lint codes: `DRIFT-*` is a borrowed unit, option or item that differs from its source; `PEER` and `OPT-MISSING` are warnings, shown with `--warn`, for same-name units each book prints, and options the source has that the borrower doesn’t.

## Families

Bretonnia and Tomb Kings go first, then Empire, Dwarfs, Wood Elves, Warriors of Chaos with Beastmen, High Elves, Orcs & Goblins, Cathay, and Renegade Crowns with the system file (user, 2026-12-15). The order after that isn’t decided. Lint counts are errors at the start (2026-12-15, before triage), across the family’s templates.

| # | Family | Templates | Lint | Source | Triage | Fixed | App | Committed |
|---|---|---|---|---|---|---|---|---|
| 1 | Bretonnia | Kingdom of Bretonnia, Bretonnian Exiles, Errantry Crusade | 53 | done | done | done | to do | done |
| 2 | Tomb Kings | Tomb Kings of Khemri, Mortuary Cult, Nehekharan Royal Host, Barrow Kingdoms | 47 | done | done | done | to do | done |
| 3 | System | TOW.qmsystem | 19 | done | done | done | to do | done |
| 4 | Crossovers | units borrowed across families (see `tools/tow_sources.json`) | in their templates | done | done | done | to do | done |
| 5 | Empire | The Empire of Man, City-state of Nuln, Knightly Order, Witchfinders’ Crusade | 83 | done | done | done | to do | done |
| 6 | Dwarfs | Dwarfen Mountain Holds, Royal Clan, Expeditionary Force, Guardians of the Underway, Slayer Host | 39 | done | done | done | to do | done |
| 7 | High Elves | High Elf Realms, The Chracian Warhost, Sea Guard Garrison | 69 | done | done | done | to do | done |
| 8 | Wood Elves | Wood Elf Realms, Orion’s Wild Hunt, Host of Talsyn, Spirits of the Forest, Kinbands of Fyr Darric | 49 | done | done | done | to do | done |
| 9 | Warriors of Chaos | Warriors of Chaos, Heralds of Darkness, Wolves of the Sea, Hordes of Chaos | 116 | done | done | done | to do | done |
| 10 | Beastmen | Beastmen Brayherds, Minotaur Blood Herd, Wild Herd | 39 | done | done | done | to do | done |
| 11 | Orcs & Goblins | Orc & Goblin Tribes, Nomadic Waaagh!, Troll Horde | 142 | done | done | done | to do | done |
| 12 | Cathay | Grand Cathay, Jade Fleet, Warriors of Wind & Field | 71 | done | done | done | to do | done |
| 13 | Renegade Crowns | Renegade Crowns | 8 | done | done | done | to do | done |
| 14 | Chaos Dwarfs | Chaos Dwarfs, Chaos Dwarfs Renegades | 36 | | | | | |
| 15 | Daemons of Chaos | Daemons of Chaos, Daemons of Chaos Renegades | 38 | | | | | |
| 16 | Dark Elves | Dark Elves, Dark Elves Renegades | 19 | | | | | |
| 17 | Lizardmen | Lizardmen, Lizardmen Renegades | 10 | | | | | |
| 18 | Ogre Kingdoms | Ogre Kingdoms, Ogre Kingdoms Renegades | 10 | | | | | |
| 19 | Skaven | Skaven, Skaven Renegades | 17 | | | | | |
| 20 | Vampire Counts | Vampire Counts, Vampire Counts Renegades | 17 | | | | | |

Legacy and Renegades (rows 14–20) stay as they are, apart from the crossover check; their remaining lint findings aren’t pursued (user, 2026-12-15).

Out of scope: The Doom of Lord Carrard (the user’s manual pass first), and the Always Strikes First and Dogs of War sets, which are only checked for text problems.

## Family notes

- **Bretonnia** (2026-12-15):
  - Mechanical fixes: S+N Strength, Extra Attacks (+D6) and Hatred (all enemies) in all three templates.
  - Every Army of Infamy Special Rules difference is a vow or Crusader’s Zeal change the Journal explains; recorded in the allowlist.
  - Every existing profile matches Forces of Fantasy or the Journal.
  - Frontier Axe and Wyrmbreath Vial lose “Notes”: their notes only limit them to Bretonnian Exiles.
- **Bretonnia stat check** (2026-12-15): every unit, option and mount profile and every option cost matches, after errata (Royal Pegasus +70). Lady Élisse’s unicorn renamed “Ariandor” → “Ariandir”, as the Journal prints it. All three compositions match their lists.
- **Tomb Kings** (2026-12-15):
  - Mechanical fixes: S+N Strength, Extra Attacks (+D3), and free crew Counts (Skeletal Steeds, Tomb Guard Crew) in all four templates.
  - Barrow Kingdoms: the Tomb Guard’s archer detachments were labelled “Detachment for Skeleton Warriors”; now “Detachment for Tomb Guard”.
  - Necrolith Colossus: “great paired khopeshes” renamed “paired great khopeshes”, as the book prints it.
  - The Flail of Conquered Kings gains “Notes”: the book’s note limits its Strength bonus to the first round.
  - Every other existing profile matches Ravening Hordes or the Journal. The Ravening Hordes review’s Tomb Kings fixes were all found in the templates.
  - **Winged Warsphinx** cost 175 points in Tomb Kings of Khemri, Mortuary Cult and Barrow Kingdoms; War of Settra’s Fury prints 180, and no erratum changes it. The Barded Skeletal Steed matches, with its Counter Charge erratum.
  - Stat check: **Settra** had the wrong profile in the Grand Army, Royal Host and Barrow Kingdoms (M4•WS6•S5•W4•I4•A4); the Journal prints M-•WS7•BS3•S6•T5•W-•I3•A5•Ld10, as a chariot. The Royal Host’s **Master of Horse** had I2; the Journal prints I3. Every other profile and option cost matches, after errata (Tomb Guard Chariots 49 points). All four compositions match their lists.

- **Empire** (2026-12-15):
  - Mechanical fixes: S+N Strength (Beast Reaver), Extra Attacks (+D3) (Pearl Daggers), and free crew Counts (War Altar and War Wagon horses, War Wagon Crew).
  - Harald Gemunsen gains Maximum 1 in the Grand Army.
  - City-state of Nuln: Squintsoffen’s Marvellous Magnifier is printed with “*”; its name now ends in “*”, matching its Multiple.
  - Army-only items lose their army-name prerequisites (Von Trickschotte’s Wondrous Arquebus, the Banner of the Free State of Nuln, the Magnifier, the Blade of Silvered Steel and the Shield of the Gorgon).
  - City-state of Nuln composition: War Wagons are unlimited Special choices (the 0-1 per 1,000 points limit is the Grand Army’s, in Engines of Destruction), and the Steam Tank counts towards the 0-2 Rare war machines per 1,000 points.
  - Allowlisted, citing the reviews: Knightly Order’s order options and trait prerequisites, its mercenary White Wolf knights, Nuln’s handgun-only missile detachments, and Witchfinders’ Crusade’s Pious Fury rules.
  - Stat check: every profile and option cost matches Forces of Fantasy, its errata or the Journal (read as page images where OCR failed). Imperial Dwarf Mercenaries come from the Dwarfen Mountain Holds Journal and are checked with Dwarfs.
  - Von Trickschotte’s Wondrous Arquebus has Magical Attacks, which the Journal’s profile omits; kept, since attacks made with a magic weapon are magical.
- **Dwarfs** (2026-12-15):
  - Mechanical fixes: S+N Strength, Extra Attacks (+1) (braces of drakefire pistols) and “Strollaz’ Rune” with a curly apostrophe, in all five templates.
  - Dwarf Cart gains “Armour Value 5+” in all five templates, as the Journal prints it.
  - Gyrocopters (1-6 models) set Use Size, in the Grand Army and Expeditionary Force.
  - Prince Ulther’s Dragon Company keeps “(named character)”, which is intentional (user). Its source isn’t in the books folder, so it isn’t checked and isn’t changed.
  - Carried across to the Empire and Renegade Crowns templates: The Empire of Man, City-state of Nuln and Renegade Crowns gain the Weapon Runes, Standard Runes and Runic Tattoos categories, so their Dwarf mercenaries’ rune allowances can be spent. The Empire of Man gains 0-3 Doomseekers as Mercenaries (Dwarfen Mountain Holds Journal, Dogs of War).
  - Allowlisted, citing the reviews: Royal Clan’s +25 Standard rune allowances (Riches & Heirlooms), and the Bugman’s-only carts in Royal Clan and Slayer Host. Goblin-Hewer crew W2 A2 is an erratum.
  - Stat check: every other profile, weapon, option cost and composition matches Forces of Fantasy, its errata, the Journal or Battle March. Slayer Host’s list and the Brotherhood of Grimnir match War of Settra’s Fury (read as page images).
- **Wood Elves** (2026-12-15):
  - Mechanical fixes in all five templates: S+N Strength, Extra Attacks (+1) (Blades of Endless Flame), “Lord’s Bowman” with a curly apostrophe, and the Battle Standard Bearer option named in full (Glade Captain, Branchwraith, Warden of Talsyn).
  - **Handmaiden of the Thorn** A1, should be A2 (Forces of Fantasy), in every template with Sisters of the Thorn.
  - The Hounds of Orion and the four beast profiles in Beast Packs had “War beast(s),” with a comma; now “War beasts;”.
  - Great Eagle Unit Strength sets Use Size, as High Elf Realms does.
  - Allowlisted: Kinbands of Fyr Darric Shadowdancers gain Dances of Loec (Battle March, Servants of Loec).
  - Checked against Forces of Fantasy and its errata, the Wood Elf Journal (read as page images), River of Bones and Battle March: every profile, weapon, option cost and composition matches. Orion (T6, 405, no Fear) and Araloth (150) follow the Journal errata.
  - Re-checked against the full Journal (“Wood Elf Realms.pdf”, replacing a photographed copy): the Beast Keeper (11 points, Ld8), item costs and the Army of Infamy rule costs match.
  - **Host of Talsyn:** In Tune With Nature lets Wood Elf Mages, Treeman Ancients and Branchwraiths know the Lore of the Wilds. The Spellweaver, Spellsinger, Treeman Ancient and Branchwraith gain it as a lore choice.
- **Warriors of Chaos and Beastmen** (2026-12-15):
  - Mechanical fixes in all seven templates: S+N Strength (Daemonsword S+D3 included), Extra Attacks (+N) and free crew Counts.
  - **Gorebeast Chariot** gains “Armour Value 3+” (Ravening Hordes), in Warriors of Chaos and Heralds of Darkness.
  - **Hellcannon** 210 points, should be 215 (Ravening Hordes 1.5.3; the errata change only its base size). The Chaos Dwarf templates’ 210 is left for that family.
  - **Dagger of the Dark Pantheon** AP -1, should be -2 (Warriors of Chaos Journal), in the four Warriors of Chaos templates.
  - **Sons of Ghorros** 21 points, should be 19 (Centigors 17 by erratum, +2), and the Gorehoof gets the same +1 WS and Ld (WS5, Ld8), in the three Beastmen templates.
  - Gigantic Spawn of Nurgle: “Regenerate (5+)” renamed “Regeneration (5+)”.
  - **Hordes of Chaos:** the Exalted Champion loses the Battle Standard Bearer option; only an Aspiring Champion or Wargor may carry it (March of Chaos).
  - Allowlisted, citing the books: Wolves of the Sea’s BSB and Sea-Born Raiders Ambushers; Minotaur Blood Herd’s Impetuous (Bloodshed & Butchery); Wild Herd’s Ambushers (Roaming Warbands) and Primal Magic (Ancient Sorcery); the Herdstone, a special feature with no troop type or Unit Strength; Preyton W5 (erratum).
  - Checked against Ravening Hordes and its errata, the Warriors of Chaos and Beastmen Journals, March of Chaos (read as page images), Razing of Westerland and the Orc & Goblin Journal (Bonegrinder Giant): every other profile, weapon, option cost and composition matches. The Gigantic Spawn’s talons and maws match the Journal.
  - **Gigantic Spawn of Chaos** loses its Gaze of the Gods option in Warriors of Chaos, Heralds of Darkness and Beastmen Brayherds; its entry doesn’t list the rule (user). Wolves of the Sea keeps it (Favour of the Gods).
  - **Marauder Tribe Huscarls** and their First Sword have M4, as the Journal prints it, though cavalry riders are usually “-” (user).
- **High Elves** (2026-12-15):
  - Mechanical fixes in all three templates: S+N Strength and free crew Counts.
  - **Tiranoc Chariot as a character mount:** the charioteers had WS3 BS3; Forces of Fantasy prints WS4 BS4, as the unit already had.
  - **Chieftain’s Chariot** (Korhil Lionmane, Chracian Chieftain): the Charioteer’s Ld 8 is “-”, as the Journal prints it.
  - **Ring of Fury*** and **Gem of Courage*** gain the “*” the Journal prints, so “Multiple” is right.
  - **Bow of the Seafarer** gains “Notes” (counts as a Bow of Avelorn, shoots like a bolt thrower). The Woodsman’s Axe and Blade of Sea Gold lose theirs: the note only restricts them to the one Army of Infamy they’re in.
  - **Chracian Warhost and Sea Guard Garrison** lose their empty Mercenaries and Allies roles; neither list allows them.
  - Allowlisted, citing the Journal: the Elven Honours and mounts each Army of Infamy forbids (Chracian Pride, Armies of the Sea Lord), Sea Guard’s Regimental Unit (Pride of the Fleet), and the Lion Guard 17 and Merwyrm 200 errata, which the templates already had. The statcheck’s mount differences (War Lions on a Lion Chariot, Flamespyre Phoenix) compare the mount profile with the standalone unit.
  - Checked against Forces of Fantasy, its errata and FAQ, and the High Elf Journal: every other profile, weapon, option cost, army list and Battle Standard Bearer matches.
- **Orcs & Goblins** (2026-12-15):
  - Mechanical fixes in all three templates: S+N Strength, Armour Value and free crew Counts; Martog’s Best Basha’s modifier is written WS(+1)•I(+1).
  - **Kiknik Toofsnatcha** and **Ogdruz Swampdigga** get Upper Limit 1 (the known finding).
  - **Grand Army Battle Standard Bearers** (Black Orc, Orc, Goblin and Night Goblin Bigbosses) get Maximum 1, as the Armies of Infamy have.
  - **Black Orc Mob** loses the Special 0-1 limit: Ravening Hordes limits it only as a Core choice.
  - **Troll Hag** gets the Journal’s condition as a prerequisite: the Grand Army must include a Troll Mob.
  - Allowlisted, citing the Journal: Nomadic Waaagh!’s On Da Move (mounts by default), Hit ’em Fast and Hit ’em ’Ard!, Hunting Packs and Solitary Fighters, and the Grand Army’s General option, which the Armies of Infamy leave out (Orc & Goblin Journal review).
  - Checked against Ravening Hordes and its errata (read as page images) and the Journal (epub, read by hand because the scripts can’t open it): every other profile, weapon, option cost, army list and Battle Standard Bearer matches, with the Troll Hag WS3, Crusher +7 and Bonegrinder T7 errata.
  - Chaos Dwarfs Renegades’ borrowed Black Orc Bosses got the same Boar Chariot fixes in the crossover check.
  - The Bigger, Choppier Axe keeps the Journal’s “Strikes Last” (user).
- **Cathay** (2026-12-15):
  - Mechanical fixes in all three templates: S+N Strength, Extra Attacks (+N), free crew Counts, and “War machine; Skirmishers”.
  - **Sky Lantern** (unit and Lord Magistrate mount) gains “Armour Value 4+”, and its Lantern Gunners and Commander have S3, as Armies of Grand Cathay prints them (they had “-”).
  - **Granite Sentinel** +30, should be +35.
  - **Jade Warriors (Detachment)** gets a Unit Strength tally.
  - **Jade Fleet:** the borrowed Captain of the Empire loses the Battle Standard Bearer option; only a Gate Keeper may carry it.
  - Allowlisted: Miao Ying’s troop type, which is on each form option; and the Celestial Dragon Guard option, which Warriors of Wind & Field can’t have without Miao Ying.
  - Checked against Armies of Grand Cathay and Dawn of the Storm Dragon (scans, read as page images), the Breaching of the Great Bastion and the FAQ & Errata 1.5.3 (read as images): every other profile, option cost, item and army list matches, errata included. The Fires of Nan-Gau\* and Seal of Xing Po\* stay non-Multiple (0-1 per model).

- **Renegade Crowns** (2026-12-15):
  - Mechanical fixes only: S+N Strength and Extra Attacks (+N).
  - Checked against The War of Settra’s Fury (pages 36–43, read as images) and its errata in the Forces of Fantasy FAQ & Errata 1.5.3 (read as an image): the composition list, Battle Standard Bearer, Infamous Origins, every profile and option cost match, and the three errata (Warhorse troop type and Toughness, Feint & Dodge) are in. The Outcast Wizard, Brigands and Bombard come from the Bretonnia Journal, checked in the Bretonnia pass.
- **System** (2026-12-15):
  - Mechanical fixes: S+N Strength on seven Journal weapons, and The Axe of Abandon’s Extra Attacks (+D3). The Baggage Train Destroyed condition label loses a leading space.
  - **The Tome of Oppression** gets its “infantry/cavalry” limit (The River of Bones).
  - **Barrow-dirt** gets its breath-weapon profile (R:N/A•S3•AP-3; Breath Weapon, Magical Attacks, Multiple Wounds (2), Notes), as the Wyrmbreath Vial has.
  - **Iron-rimmed Shield** gets A+1: a lasting characteristic change, like the Scale of False Promise’s T+1•W+1.
  - **The Briar Bow** is now “The Briar-bow”, as The River of Bones prints it.
  - Checked against the rulebook 1.5.3 (Core Rulebook 15.pdf), the Battle March General’s Companion, The River of Bones, The March of Chaos and The Razing of Westerland (Journals read as images): every other item cost, profile, limit and Path to Glory ability matches.

- **Crossovers** (2026-12-15):
  - Every unit a template borrows from another family matches its source, and the lint guards each one through `tools/tow_sources.json`.
  - Newly mapped as borrowed, because their books take them from another list: in Chaos Dwarfs, the Black Orc Warboss, Bigboss and Mob (Orc & Goblin Tribes) and the Hellcannon (Warriors of Chaos); in Chaos Dwarfs Renegades, the Hellcannon and Bonegrinder Giant; in Dark Elves Renegades, the Merwyrm (High Elf Realms, through Arcane Journal – High Elves).
  - Fixed to match their sources: the Black Orc Bosses’ Boar Chariot (“Armour Value 4+”, crew counts) in both Chaos Dwarfs templates; the Hellcannon 210 → 215 in both; the Merwyrm 225 → 200 (the High Elves erratum) and its serpentine tail S+2.
  - Allowlisted: the Black Orc Bosses’ General option, which only the Orc & Goblin Grand Army has; the Chaos Dwarfs Renegades Hellcannon’s Hellbound, which the draft gives any Hellcannon in a Chaos Dwarf army.
  - Same-name units each book prints for itself stay as printed: the Ogre Kingdoms Giant (T6 in both Ogre books, T7 in Ravening Hordes), the Daemons of Chaos Daemon Prince (a different unit from the Warriors of Chaos one), and the Chaos Giant, Bonegrinder Giant and Harpies, which already match.
- **Final review** (2026-12-15), from the user’s PR comments and the independent review:
  - Character names in prerequisites made singular; ’Eadbuttin’ ’At\* no longer Multiple (errata: 0-1 per model).
  - Text fixes everywhere, Always Strikes First and Dogs of War included: “Move through Cover”, “Magic Resistance (-2)”, “Lore of Saphery”, “0-1 per 1,000 points”, Points as reals.
  - Renegade Crowns: “Hold the Line!” as Forces of Fantasy prints it; Frontier Axe and Wyrmbreath Vial lose “Notes”, as in Bretonnian Exiles.
  - The Tomb King’s Khemrian Warsphinx crew: its weapons move out of Special Rules into sibling options after the crew; the additional crew has no profile or weapons of its own (user).
  - The same flattening for the other mount options nested too deep: the Doomwheel’s Rats (three Always Strikes First templates), the Stonehorn’s and Thundertusk’s Ogre Crew (Ogre Kingdoms Renegades) and the Terrorgheist’s scaly skin (Vampire Counts Renegades). The optional Stonehorn crew’s weapons start unselected.

## Open questions

None.

## Not checked

Left from the per-book reviews (folded in 2026-12-15):

- **Champion of Ruin** and **Chieftain of Ruin** (Warriors of Chaos and Beastmen templates) come from a later Journal and haven’t been checked against it.
- **Ungrim Ironfist:** Royal Clan lets Slayers be Core and Doomseekers Special with Ungrim; the Journal’s wording on which armies he may lead isn’t checked.
- **Journal item notes:** Beastmen and Tomb Kings Journal items match in name, points and category; their notes aren’t recorded in the templates.

## Before merging

- [ ] Every family row complete (Legacy and Renegades rows 14–20: crossover check only).
- [ ] `python3 tools/tow_lint.py` reports 0 errors outside the Legacy and Renegades templates.
- [x] One final independent review, given `Conventions.md`, `tools/tow_sources.json` and this file (2026-12-15; findings fixed, see Final review).
- [ ] PR 10 marked ready for review.

## Known findings carried into the family passes

From the consistency review (2026-12-14), still to fix in their families:

- **Unit Strength:**
  - Vampire Counts Renegades: Crypt Horrors 1, should be 3; the Acolyte’s Corpse Cart mount tally 3, should be 4.
  - Jade Warriors detachments have no tally.
  - Miao Ying has no tally.
  - Exalted Seeker Chariot mount tally 5, should be 4.
  - Daemons of Chaos Renegades: Disc of Tzeentch tally 1, should be 2.
- **Troop types:** Miao Ying has no unit troop type (each form carries its own; allowlisted).
- **Values that disagree:** Dark Elves and Dark Elves Renegades War Hydra serrated maws AP; Palanquin of Nurgle troop type. (The Tomb King Warsphinx’s Tomb Guard Crew was fixed in the final review.)
- **Profiles to check against their own book:** the Dark Elves and Dark Elves Renegades Manticore venomous tail (copied from Warriors of Chaos).
