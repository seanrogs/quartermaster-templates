# Chaos Dwarfs Legacy review

Review of `TOW/Chaos Dwarfs.qmtemplate` against:

- **Chaos Dwarfs Legacy Army List 1.1** (`lh5Vwam4VMzKMRgg.pdf`). The March 2024 copy is 1.1; `0oSV3sLrnwVHoRjX.pdf` is the January 2024 1.0.
- **The Renegade Legacy Pack 1.5** (pages 6–8), for the Renegades additions the template also carries.

`Chaos Dwarfs Renegades.qmtemplate` is for the later Renegades pack and wasn't reviewed. All the bugs below are fixed, the Army trait is added, and the template is version 20261214.

## How Renegades is marked

The template marks Renegades content with prerequisites such as "Renegades", "no Renegades", "(Renegades unrestricted)" and "(Renegades: 0-2 … per 1,000 points)". No trait has a "Renegades" variant, so the app treats all of these as notes and never enforces them.

The template now has an **Army** trait with **Legacy** and **Renegades** variants, so the plain ones are enforced:

- "Renegades" options: full plate armour and Tauruses for the commanders, K'daai Born of Fire, the Rare Taur'ruk, Chaos Giant and Bonegrinder Giant.
- The Character Taur’ruk, now "Legacy" instead of "no Renegades".
- Core Infernal Ironsworn.

The changed role limits (0-2 Special war machines and unrestricted Dreadquake Mortars and Hellcannons with Renegades) are Unit Limits, which can't depend on a trait. Those stay as notes.

## What's right

- **Composition:**
  - Characters: 0-1 Sorcerer-Prophet or Infernal Castellan per 1,000 points; 0-1 Taur'ruk per Bull Centaur Renders unit; 0-1 Black Orc Boss.
  - Core: 1+ Infernal Guard; 0-1 Black Orc Mob.
  - Special: 0-1 Iron Daemon per 1,000 points; 0-1 Deathshrieker or Magma Cannon per 1,000 points; 0-2 Bolt Throwers per 1,000 points.
  - Rare: 0-1 Wolf Riders unit per Hobgoblin Khan; 0-1 Dreadquake Mortar or Hellcannon per 1,000 points.
  - Mercenaries 20% and Allies 25%.
- **Renegades 1.5 additions** are all present as notes:
  - The composition changes.
  - The commanders' full plate armour (+3) and Taurus mounts.
  - The Great Taurus as a monstrous creature.
  - K'daai Fireborn W3 and Born of Fire.
- Every other unit's profile, points, equipment, options and special rules match 1.1, including the mounts' Unit Strength.

## Bugs fixed

1. **Hobgoblin Wolf Riders:** the unit is called "Hobgoblin Wolf Raiders" and doesn't match the 1.1 entry. The 1.1 entry is:
   - Light cavalry with M-, I3 and the Giant Wolf's own profile (M9 WS3 S3 I3 A1).
   - Hand weapons, light armour and shields.
   - Free cavalry spears, shortbows +1 a model.
   - Boss (+8, BS4 A2), standard bearer (+6) and musician (+6).
   - 0-1 per 1,000 points: Feigned Flight (+2) and Reserve Move (+1).
   - Backstab, Evasive, Fast Cavalry, Fire & Flee, Levies, Open Order, Skirmishers, Swiftstride.

   The template has M4, I2, Wolf Boss +10, standard +10, spears +1 and bows +2, and the special rules Cowardly Despoilers, Fast Cavalry and Hobgoblin Animosity. The Giant Wolves' T3 W1 Ld3 also belong to the old profile.
2. **Hellbound:** the Iron Daemon, Deathshrieker, Magma Cannon and Dreadquake Mortar option is named "Hellhound".
3. **Bull Centaur Taur'ruk:**
   - The troop type is "Monstrous cavalry" instead of "Monstrous cavalry (character)", in Characters and in Rare.
   - Its special rules have a stray ";" after Blackshard Armour.
4. **Magic items:**
   - The four magic weapons and the Breath of Hashut have no profiles:
     - Black Hammer: Combat, S+2, AP-1; (Killing Blow), Flaming Attacks, Magical Attacks, Multiple Wounds (D3), Notes.
     - Dark Maul: Combat, S, AP-2; Killing Blow, Magical Attacks, Notes.
     - Dagger of Malice: Combat, S, AP-; Frenzy, Hatred (all enemies), Magical Attacks, Notes.
     - Graven Sceptre: Combat, S+1, AP-; Magical Attacks, Notes.
     - Breath of Hashut: N/A, S4, AP-2; Breath Weapon, Flaming Attacks, Magical Attacks.
   - The Mantle of Stone* and Scroll of Binding* aren't marked Multiple, as extremely common items are in the system file.
5. **Borrowed units** out of date with their fixed Grand Armies:
   - Black Orc Warboss and Bigboss: the Boar Chariot should add W(+4) rather than replace W with 4, and the Wyvern's venomous tail has no profile.
   - The Black Orc Mob should have full plate armour, not heavy armour.
   - Chaos Giant (Renegades): T7, not T6, and a stray ";" in its special rules.
   - Bonegrinder Giant (Renegades): T7, not T6.
   - Hellcannon: Doomfire has no profile.
6. **Naptha bombs:** the Sorcerers' option is spelt "naphtha bombs". 1.1 spells it "Naptha" throughout.
