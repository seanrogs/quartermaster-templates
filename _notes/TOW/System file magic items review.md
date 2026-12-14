# System file magic items review

Review of the common magic items in `TOW/TOW.qmsystem`, read as page images:

- **Rulebook items:** checked against the **Warhammer: the Old World rulebook 1.5.3** (pages 338–343), and the **Rulebook FAQ & Errata 1.5.3**.
- **Battle March items:** checked against the **Battle March General's Companion** (pages 8–10).

The Artefacts of the Shadowlands are covered in the Razing of Westerland review. The Relics of Ancient Barrows (The River of Bones) and the corrupted items (The March of Chaos) are also in the system file. Both bugs below are fixed; the system file is at version 20261214.

## What's right

- **Rulebook:** all 48 items are present with the right category and points, and every weapon profile matches.
  - The four item errata (Ogre Blade 75, Berserker Blade's profile, Bedazzling Helm's infantry/cavalry limit, Ruby Ring of Ruin 35) are in.
  - Extremely common (asterisked) items are marked Multiple.
- **Battle March:** all 20 items are present, limited to Battle March, with the right points and profiles. Wilderness Map and the three scrolls are marked Multiple.

## Bugs fixed

1. **Missing troop type limits:**
   - Flying Carpet: 'regular infantry' or 'heavy infantry' only.
   - Trailblazer's Hatchet and Shadowed Mantle: 'infantry' only.
   - Daemon-blooded Steed (The March of Chaos): 'cavalry' only.

   Other items with such limits (Bedazzling Helm, Levitating Shield, Robes of Phakth) have them.
2. **Enchanted Almanac** should be "Enchanted Almanack".

## Not changed

- **Items that grant special rules:** most rulebook and Battle March items don't list the rule they grant (Banner of Iron Resolve: Stubborn, for example), though some later items do. These stay as they are, with no rule either way.
- **Thornspitter Stave:** its ranged and combat profiles stay merged, as a magic item can't have sub-options.

## Not bugs

- **Strength notation:** the rulebook weapons write Strength as "S+1", while the later items use "S:S+1". The templates use both forms.
- **Diestro's Blade:** the "I(+1)" in its profile is right. A bracketed adjustment in a weapon profile raises the wielder's own characteristic. The app added this in "Bracket profile adjustments in weapon profile" (6b25860).
- **Scroll of Invocation*** isn't Multiple, as it's 0-1 per Wizard.
