# Daemons of Chaos Legacy review

Review of `TOW/Daemons of Chaos.qmtemplate` against:

- **Daemons of Chaos Legacy Army List 1.1** (`dFJSOaV2ABwp14Cz.pdf`; the January copy `dHdeYXg9pbbeWi4v.pdf` gives the same values for everything below).
- **The Renegade Legacy Pack 1.5**, pages 9–11.

`Daemons of Chaos Renegades.qmtemplate` wasn't reviewed. All the bugs below are fixed, the Army trait and its prerequisites are added, and the template is version 20261214.

## Renegades with the Army trait

The template already has a trait for the General's alignment ("Daemon of Khorne General" etc.). The Army trait (Legacy / Renegades) now sits beside it. The app accepts "/" alternatives across traits, so "Daemon of Khorne General/Renegades" passes when either is chosen.

The Renegades list moves units between roles:

| Unit | Legacy | Renegades |
|---|---|---|
| Bloodletters, Plaguebearers, Daemonettes, Pink Horrors | Core with a matching General, else Special | Core always |
| Flesh Hounds, Nurglings, Seekers, Blue and Brimstone Horrors | Core with a matching General, else Special | the same |
| Bloodcrushers, Beasts of Nurgle, Fiends, Seeker Chariots, Flamers, Screamers | Special with a matching General, else Rare | Special always |
| Plague Drones, Hellflayers | Special with a matching General, else Rare | Rare always |
| Burning Chariots, Soul Grinders, Skull Cannon | Rare | the same |

Prerequisites added:

- **Core** Bloodletters, Plaguebearers, Daemonettes, Pink Horrors: "Daemon of X General/Renegades".
- **Special** Bloodletters, Plaguebearers, Daemonettes, Pink Horrors: "not Renegades".
- **Special** Bloodcrushers, Beasts of Nurgle, Fiends, Seeker Chariots, Flamers, Screamers: "Daemon of X General/Renegades".
- **Special** Plague Drones, Hellflayers: "Daemon of X General, not Renegades".
- **Rare** Bloodcrushers, Beasts of Nurgle, Fiends, Seeker Chariots, Flamers, Screamers: "not Renegades".
- **Greater Daemons:** Renegades allows 0-1 per 1,000 points and per unit with the same Daemonic Alignment. The Unit Limit can't depend on the trait, so it's a note on each Greater Daemon.

The Renegades rules changes already in the template, as "(Renegades only)" in special rules: Greater Daemons' Close Order, Daemon Prince Regeneration (5+), Flesh Hounds' Swiftstride, Nurglings' Scouts, Blue Horrors' Skirmishers, and the Palanquin as monstrous infantry.

Added: the Hellflayer and Seeker Chariot's "Armour Piercing (-1, Impact Hits only, Renegades only)", on the units and the Herald's Seeker Chariot mount. The Daemonic and Daemonic Instability changes, the Skull Cannon's front-arc note and the two spell changes have nothing in the template to change.

## What's right

- Composition, apart from the Renegades changes above.
- Every character and unit's points, options, gifts allowances and special rules, apart from the bugs below.
- All Daemonic Gifts and Icons, names and points.

## Bugs fixed

1. **Bloodletters (Core):** 16 points; 1.1 has 14, as the Special entry does.
2. **Great Unclean One:** M6; 1.1 has M5.
3. **Keeper of Secrets:** 375 points; 1.1 has 330.
4. **Herald of Slaanesh:** BS6; 1.1 has BS4.
5. **Unit sizes:** Plaguebearers 10+ should be 7+, and Brimstone Horrors 3+ should be 2+.
6. **Daemon Prince:** the troop type should be "Monstrous infantry (character)".
7. **Exalted Seeker Chariot** (Herald of Slaanesh mount): W(+4); 1.1 gives it W6, so W(+6).
8. **Typos:**
   - Bloodthirster "Bloodfail" should be "Bloodflail".
   - Stray ";" in the Screamers' and the Exalted Flamer's special rules.
   - "Armour Value: 4+" on the Chariot of Tzeentch and the Burning Chariot, where the rest have "Armour Value 4+".
9. **Names:** "Skullcannon of Khorne" should be "Skull Cannon of Khorne", "Soulgrinder" should be "Soul Grinder", and its "harvest cannon" should be "harvester cannon". The Herald of Khorne's link names the Skull Cannon too.
10. **Nurglings and Brimstone Horrors** have no equipment; 1.1 gives them hand weapons.

## Not changed

- **Pyrocaster:** 1.1 spells the Flamers' champion "Pyroclaster", but the template's "Pyrocaster" is the usual name; left as it is.
- **Bloodthirster weapon:** 1.1 says it *must* take one of the three weapons. The group has no default, so the app doesn't force a choice.
- **Weapon profiles:** the Daemons' own weapons have no profiles, as in the other Legacy templates. Left without them, per the user.
