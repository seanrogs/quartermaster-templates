# HH3 template notes

One note per template; the four Legion templates share `Legiones Astartes.md`. Jekyll skips folders that start with `_`, so these notes aren't published on the site.

Each note has these sections:

- **Sources:** the books and versions the template was checked against.
- **Rulings:** quirks that are deliberate. A later review shouldn't "fix" them.
- **Open:** known questions that are still unresolved.
- **History:** what each commit changed, newest last. `git show <hash>` has the full diff.
- **Checked and correct:** what a review confirmed, so the next one can skip it.

## Shared rules

These rules apply to every template:

- **Prerequisites:** the app enforces only a prerequisite that names a Trait variant. Every entry must pass, and "A / B" means alternatives. Any other text is a note and always passes (Trait.swift `allow`).
- **Special Rules strings:** written as "traits; rules; Type".
- **Master Sergeant** (rulebook p283): +1 WS, A and LD and the Champion Sub-Type; +2 LD instead if the model is already a Champion. The `… Master Sergeant` alternate carries the change, because the item has no stats.
- **Combat Veterans:** +1 LD, CL, WP and IN, capped at 10. The item only changes the unit's base profile, so leader models get a `Combat Veteran …` alternate.
- **Prime slots:** any role except High Command, Warlord, Fortification and Lord of War. Unique units take only Logistical Benefit. Special Assignment copies get that upgrade by default.
- **Prime Advantage** is single selection in `HH3.qmsystem`. A template with its own Prime Advantage category uses that category's setting instead, so it needs the key too.
- **Clade and Cult Operative:** Support slots (×3 and ×1) in each Primary Detachment that has Prime slots, for every allegiance the army can take.
- **Not modelled anywhere:** reactions, gambits and weapon profiles.
- **Versions:** bump each changed template's Version, in the file and in `catalogue.json`.
