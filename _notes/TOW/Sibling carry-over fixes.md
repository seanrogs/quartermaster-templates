# Sibling carry-over fixes

A second independent review of PR 10 found fixes that had reached a Grand Army template (or one Army of Infamy list) but not the other lists that share the same units. All of these bugs were already on main. Each fix below copies the corrected value from the list named as the source; any difference that an Army of Infamy's own composition rules explain was left alone.

## Wood Elves (source: Wood Elf Realms, Forces of Fantasy 1.5.3)

1. **Treeman Ancient** 290 → **265** points in Host of Talsyn and Spirits of the Forest.
2. **Tree Kin** unit size 3+ → **2+** in Host of Talsyn and both Spirits of the Forest copies.
3. **Waywatchers** 14 → **16** points in Orion’s Wild Hunt.
4. **Glade Riders** unit size 5+ → **4+** in Orion’s Wild Hunt and Spirits of the Forest.
5. **Orb of Midsummer** was misspelled “Ord” in Kinbands of Fyr Darric.

## Tomb Kings (source: Tomb Kings of Khemri, Ravening Hordes 1.5)

6. Barrow Kingdoms:
   - **Shield of Ptra** was spelled “Petra”.
   - **Skeleton Skirmishers** M4 → **M5**.
   - **Sepulchral Stalkers** unit size 3+ → **2+**.
   - **Unit Strength:** 28 units had no tally, so every mounted character totalled 1 short. The tallies are now copied from Tomb Kings of Khemri.
   - **Skeleton Chariots:** the Skeleton Crew option now has Count 2 and Maximum −2, as in the other three Tomb Kings lists.

## Mercenaries

7. Renegade Crowns:
   - **Free Company Militia** 5 → **6** points.
   - **Imperial Ogres** 31 → **29** points.
   - **Outcast Wizard** W3 → **W2**, as in Bretonnian Exiles.
   - **Border Princes Brigands** additional hand weapon +1 → **+2**.
   - **Bonegrinder Giant** T6 → **T7**.
   - **Doomseeker** is no longer a character: it now has Skirmishers, and its third allowance is Veteran Abilities, not Seasoned Commander (Dwarfen Mountain Holds Arcane Journal errata).
8. Jade Fleet:
   - **Free Company Militia** 5 → **6** points, and every copy (including detachments) now has Furious Charge.
   - **State Missile Troop** 5 → **7** points (all copies).
   - **Pistoliers** 16 → **15** points.

## Chaos and Beastmen (sources: Warriors of Chaos, Beastmen Brayherds)

9. **Ungor Herd** unit size 5+ → **10+** in Hordes of Chaos and Wolves of the Sea.
10. Hordes of Chaos:
    - **Ghorgon** T6 → **T7**.
    - **Chaos Giant** Special Rules had the broken “Large Target,; *Pick Up And...”. They now match the other lists.
11. **Centigor Herd** in Heralds of Darkness: 19 → **17** points, and throwing axes or javelins +2 → **+1**. The stray Maximum on the throwing axes was also removed.
12. **Chaos Spawn** Unit Strength now uses the unit size in Beastmen Brayherds and Wild Herd, as in the Warriors of Chaos lists.
13. **Gigantic Spawn of Chaos** in Beastmen Brayherds now has the slashing talons and gnashing maws profiles from Warriors of Chaos.

Checked and left alone:
- **Wolves of the Sea Ambushers:** Marauders and Marauder Horsemen take Ambushers without the 0-1 per 1,000 points limit (Sea-Born Raiders).
- **Wild Herd:** it has its own Ambushers structure.

## Consistency

14. **Cathayan Sentinel** had no Unit Strength. It now has 6 in Grand Cathay, Jade Fleet and Warriors of Wind & Field.
15. **Tally format:** the Manticore and Chaos Dragon Unit Strength tallies added in this PR were `<integer>`. They are now `<real>`, as everywhere else, in Heralds of Darkness, Hordes of Chaos, Warriors of Chaos and Wolves of the Sea.
16. **Troop type capitals:**
    - “Regular Infantry” is now “Regular infantry” in High Elf Realms, Sea Guard Garrison and The Chracian Warhost.
    - “(Named character)” is now “(named character)” in Dwarfen Mountain Holds, Expeditionary Force, Guardians of the Underway, Royal Clan and Slayer Host.
    - “(Character)” is now “(character)” in Ogre Kingdoms and Ogre Kingdoms Renegades.

## Third review

A third review compared every same-named unit, option and item across all templates. Its findings are fixed as follows.

### Carry-overs

17. **Dwarf runes** in Guardians of the Underway and Slayer Host:
    - Stalwart Rune 15 → **5** points.
    - The restricted runes now have their prerequisites, as in Dwarfen Mountain Holds: Rune of Speed and Master Rune of Flight (hand weapon), Master Rune of Balance and Rune of Spellbreaking (Anvil of Doom / Runesmiths), Master Rune of Grungni (Battle Standard Bearer), Rune of Skewering (bolt thrower) and Master Rune of Immolation (cannon).
18. **Armour of the Ages** in Barrow Kingdoms now needs infantry, cavalry or a chariot.
19. **Pelt of Midnight** now needs infantry in Warriors of Chaos, Heralds of Darkness, Wolves of the Sea and Hordes of Chaos, as in the Beastmen lists.
20. **Gor Herd** in Wolves of the Sea: the magic standard is now 0-1 per 1,000 points, and additional hand weapons are the default.
21. **Centigor Herd** in Heralds of Darkness: the magic standard is now 0-1 per 1,000 points.
22. **Veteran Abilities** are for infantry and cavalry only, not swarms or war beasts (Razing of Westerland). The allowance is removed from:
    - The Chaos Giant in Beastmen Brayherds, Minotaur Blood Herd and Wild Herd.
    - The Gigantic Spawn in Beastmen Brayherds.
    - Giant Rats in Skaven and Skaven Renegades.
23. **Sea Guard Garrison Commander’s Griffon** T(+1) → **T(+2)**.
24. **Wild Riders**, Core copy in Orion’s Wild Hunt: unit size 5+ → **4+**.
25. **Wyrmbreath Vial** in Renegade Crowns now has its profile.
26. **Free Company Militia** in Vampire Counts Renegades 5 → **6** points.
27. **Bonegrinder Giant** in Ogre Kingdoms Renegades T6 → **T7**.
28. **Orc and Goblin units in Chaos Dwarfs Renegades**, matched to Orc & Goblin Tribes:
    - The Boar Chariot mount is W(+4).
    - The Wyvern’s venomous tail has its profile.
    - The Black Orc Mob has full plate armour.
    - Orc and Goblin Mob magic standards are 0-1 per 1,000 points.
    - Goblin Mob Skirmishers are 0-1 per 1,000 points.
    - The Big ’Uns option has the correct apostrophe.

### Consistency and profiles

29. **References:** weapon notes no longer carry book references: “Notes (RH p76)” is now just “Notes” everywhere, including Bloodline Entourage.
30. **Chaos Giant:** “*Pick Up And…” now uses an ellipsis in Ogre Kingdoms, Ogre Kingdoms Renegades and Chaos Dwarfs Renegades.
31. **High Elf Great Eagles** now have the serrated maw profile. Wicked claws are left without one.
32. **Wood Elf Great Eagles:** the mount and unit are “Monstrous creature” with “Stomp Attacks (1)”, as printed. The Unicorn’s rule is “Armour Bane (2, Unicorn only)”.
33. **Dark Elf Manticores** (Dark Elves and Dark Elves Renegades) now have the venomous tail profile from Warriors of Chaos.
34. **Cockatrice** in Beastmen Brayherds and Wild Herd: petrifying gaze and acidic vomit now have their Ravening Hordes profiles.
35. **Unit Strength:** the single-model Sea Guard Garrison and Chracian Warhost tallies now set “Use Size”, as in High Elf Realms. This doesn't change any total.
