---
name: build-codex-template
description: Build a new Warhammer 40,000 faction .qmtemplate (e.g. in WH40K3/) from a Codex PDF or page scans — army list entries, armoury, vehicle upgrades and special characters — by writing a Python data script on top of the shared qmtemplate.py builder. Use whenever the user shares a Codex/army book and asks for a new faction template, or wants to change an existing template (edited in place with load()/write()).
---

# Build codex template

A new faction template is built once by a data script that describes the army with the builders in `qmtemplate.py` and writes the whole `.qmtemplate` in one go. After that the template moves to in-app editing: the user maintains it in Quartermaster, and changes from here are made in place with `load()`/`write()` (see *Editing an existing template*). The script is a one-off build tool, not a source of truth — don't keep it, and never re-run an old script over a template, which would overwrite the user's app edits.

- `qmtemplate.py` — builders (`opt`, `unit`, `fixed`, `standard`, `toggle`, `armoury`, `items`, `standard_foc`, `unit_limit`, `trait`, `template`, `write`) and an outline viewer.
- `factions/wh40k3_dark_eldar.py` — the worked example of a stand-alone codex, kept for reference only. Copy it as the starting point for the next codex's script. It is not maintained alongside `WH40K3/Dark Eldar.qmtemplate`, so don't run it over that file.
- `WH40K3/Tau.qmtemplate` was generated, then moved to in-app editing. It shows battlesuit hard points, drones unlocked by a drone controller, and armoury wargear for every model in a bodyguard team (see the table below).
- `WH40K3/Daemonhunters.qmtemplate` was generated with allied units copied from Space Marines and Imperial Guard, reduced to their basic versions (anything needing a parent Trait variant dropped), then moved to in-app editing. It shows an Inquisitor retinue and an Allies trait (see the table below).
- `WH40K3/Witch Hunters.qmtemplate` was generated on top of Daemonhunters (retinue, assassins, Allies trait, allied units), then moved to in-app editing. It shows wargear limited to some characters as items marked "Canoness or Palatine only" in one shared category, a squad's special/heavy choices as two discrete weapon slots, and Priests attached to every unit they may join (one level deep only: attachments on an attached unit don't show).
- `WH40K3/Adversaries of the Daemonhunter.qmtemplate` and `Adversaries of the Witch Hunter.qmtemplate` were generated from the codexes' Adversaries sections, then moved to in-app editing. They show small add-on lists with no compulsory choices (HQ and Troops Lower Limit 0), random abilities as 0-pt options with a `roll of 4-6` note, and a unit duplicated into Fast Attack with its transports for "mounted units become Fast Attack".
- `WH40K3/Dark Angels.qmtemplate`, `WH40K3/Blood Angels.qmtemplate` and `WH40K3/Space Wolves.qmtemplate` were built as supplements of Space Marines (see below); their scripts were retired once the templates moved to in-app editing. Space Wolves shows an armoury with two price columns (Wolf Guard and Other) as two Items categories.
- `WH40K3/Black Templars.qmtemplate` and `WH40K3/Salamanders.qmtemplate` were generated from Codex: Armageddon on top of Space Marines, then moved to in-app editing. Their scripts resolved the parent for one chapter first with `for_variant(sm, 'Salamanders', variant_names(sm))` (that chapter's options kept, other chapters' dropped) before picking and changing units. Salamanders shows an army-wide stat change (Sturdy, -1 I) applied to every profile and a vehicle upgrade added to every vehicle; Black Templars shows a mixed Initiate/Neophyte squad (Initiate as a per-model Command entry carrying the weapon choices, Neophyte as an Additional entry, Per Unit on) and a compulsory HQ that doesn't use a slot (HQ 2-3 with the Emperor's Champion at Lower Limit 1).
- `WH40K3/Space Wolves 13th Company.qmtemplate` and `WH40K3/The Lost and the Damned.qmtemplate` were generated from Codex: Eye of Terror, then moved to in-app editing. 13th Company took its HQ from Space Wolves (bodyguards and transports replaced by an attached Storm Claws pack) and shows a pack member upgraded to a Wolf Guard leader with the parent's leader weapons and armoury, and a unit allowed as Troops only with a named character upgrade, gated by a trait (Wolf Lord / Wulfen Lord: Wulfen as Troops with a Wulfen Lord, Grey Slayers otherwise). Lost and the Damned copied units from Chaos Space Marines resolved with `for_variant(csm, None, variant_names(csm))` (no Legion or Commander: every variant-gated option dropped) and Traitor vehicles from Imperial Guard resolved for `'Standard'`; it shows a one-of-several squad-wide upgrade (Mutant blessings) as a group of count-less options, a unit duplicated into Fast Attack with its transports (Mechanised Traitors), "one X per Troops choice of Y" as a Link Requirement, and independent characters that each lead a squad (Aspiring Champions) as a size-0 Per Unit holder with 1-3 attached models carrying a Link Requirement to the squads they can lead.
- `WH40K3/Deathworld Veterans.qmtemplate` was generated from Codex: Catachans on top of Imperial Guard resolved for `'Standard'` (Commissars, Ogryns, officer and Veteran Sergeant weapon groups, Sentinel upgrades and armoury copied in), then moved to in-app editing. It shows a platoon as a size-0 Per Unit entry with attached commander, squads (Lower/Upper Limit 2-5) and support squad; a Sergeant as an Additional model with a Veteran Sergeant alternative; heavy weapon teams sized in teams (1-3) with two crew per team as a Command entry (`Count=2`, Maximum -2) and one weapon per team (Maximum -1); Booby Traps sized in traps (1-3), each trap one choice from a group; a special character bought as a 0-1 alternative model inside the unit whose slot he takes (Sly Marbo in Snipers); and a special character (Straken) as an officer choice inside the Command HQ.
- `WH40K3/Kroot Mercenaries.qmtemplate` was generated from the White Dwarf Kroot Mercenaries list, then moved to in-app editing. It shows an army-wide paid choice (Signature Evolutionary Adaptation) as a trait plus, on every unit, a 0-pt `Signature Adaptation` Magic option whose sub-options are each gated on the matching trait value and set stats absolutely (`Ld=9`, `I=4`, `T=4`, worked out per profile); a compulsory character upgrade (Shaper, `count=1, default=True`) with alternative Shaper entries per stat-changing adaptation (Bold, Fast Reflexes, Ork Hybrid at +3) because unit-level stat changes don't reach Command models; per-model weapon groups for a multi-character unit (Shaper Council: Maximum -2 / -1, default Count = unit size); companion beasts (Kroot Hounds, Krootox) as attached units so kindred-wide upgrades aren't paid for them; and Punji Traps as a Per Unit entry sized in traps (1-5).

Output format: `write()` produces exactly what Quartermaster 6.7 saves — sorted keys, whole-number reals bare (`<real>20</real>`, `<real>0</real>`), fractions as-is (`<real>-0.34</real>`), Prerequisite as an array even with one condition (except a one-entry Prerequisite on an Items allowance, which the app saves as a plain string). So `load()` then `write()` on an app-saved template changes nothing but your edits, and `git diff` shows only real differences.

## 1. Read the source and the neighbours

1. Read the codex PDF a few pages at a time. For small print (armoury prices, vehicle upgrade lists), render the page larger and crop it: `pdftoppm -r 200 -f N -l N -png file.pdf out` then `sips -c H W --cropOffset Y X`. Cross-check prices that appear twice (unit entry vs. armoury summary).
2. Outline the closest existing templates in the same system folder for patterns: `python3 .claude/skills/build-codex-template/qmtemplate.py outline "WH40K3/Eldar.qmtemplate"`. Space Marines and Chaos Space Marines show armouries; Imperial Guard shows additional sergeants.
3. Ask the user about anything structural before writing — typically: how to handle army variants (separate file like the Eldar craftworlds, or one file with Prerequisite tags), and whether to include special characters.

## 2. Map codex entries to template patterns

| Codex says | Template pattern |
|---|---|
| Army variant with its own rules (Chapter, Clan, Wych Cult…) | `traits=[trait('Sub-faction', ['Wych Cult'])]` on `template()`; units that only exist in, or are banned from, the variant get `prereq='Wych Cult'` / `prereq='not Wych Cult'` (a unit allowed in different slots is duplicated into each slot). Variants may carry colours: `('Goffs', '#141414', '#F25A50')`. Name the trait `Sub-faction`, and only add variants that change the army list — no background-only variants or made-up colour schemes |
| "Only one of X or Y" across units (e.g. one Archon *or* Archite, special characters that count as one) | `hq_limits=[unit_limit('Archon or Wych Archite', [...names...])]` on `standard_foc()`, plus `upper=1` on each unit |
| "Army of at least 1,500 points" | `from_points=1500` |
| "Army must include X" / "army led by X" | `requires=['X', ...]` (one of the named units); keep a short `prereq` note for wording the link can't express |
| 0-1 unit | `upper=1` only — no "0-1" note needed |
| Standard weapons the whole squad carries | `standard('splinter rifles')` (Default + Equipped) |
| A per-model default option (every model has a splinter rifle) | `opt(..., count=<minimum unit size>, maximum=-1, default=True)` — Count is the number of models carrying it, not 1 |
| "Up to two models may take X or Y" | one group `[opt('X', pts, maximum=2), opt('Y', pts)]` |
| One per model / two per model | `maximum=-1` / `maximum=-2`; one per three models is `-0.34` |
| "All models may have X at +N pts per model" | `toggle('X', N)` |
| Upgrade for the whole unit that changes a profile (Ork Fighter: +1 WS and I) | on a multi-model unit, a stat modifier on a unit-wide option is applied once per model and stacks (WS+3 for three models), so put the `Stats` on a nested option instead: `{'Name': 'Ork Fighter', 'Points': 5.0, 'Options': [[opt('combat training', 0, count=1, maximum=1, default=True, stats='WS+1•I+1')]]}`. On a single model, `opt('Ork Fighter', 5, maximum=1, stats='WS+1•I+1')` is fine. Absolute stats (`Ld=8•Sv=6+`) and weapon profiles don't stack and can stay on the option |
| Upgrade one model to a character at +N | `command=[[opt('Sergeant', N, maximum=1, stats=..., options=..., magic_items=...)]]` |
| A character model added on top of the squad | `opt(..., count=1, default=True, additional=True)` |
| Mixed-model unit (e.g. Warriors and/or Incubi) | one Command group: base model `count=size, maximum=-1, default=True`, other model types at their extra cost; 0-1 types noted in `prereq` |
| Character weapon choices ("two single-handed, or one single + one two-handed") | an Equipment group with `maximum=2` for single-handed and a group with `maximum=1` for two-handed |
| "May take wargear from the Armoury, up to 100 pts" | `magic_items=armoury('Wargear, Arcane Wargear', 100)` plus `items(...)` categories at template level. Unit-level Magic Items is one allowance for the whole unit, so use it only on single models (characters, command options) |
| Every model in a multi-model unit may take armoury wargear (Shas'vre bodyguards) | an Equipment group `[opt('Wargear, Arcane Wargear', 0, maximum=-1, magic_items=armoury(...))]` so the allowance scales with unit size |
| Slots shared by weapons and systems (Tau battlesuit hard points) | one group per model, `maximum=-3` on a team (`3` on a single model); options using two slots carry `prereq='uses two hard points'` |
| Gear that unlocks armoury items (drone controller → drones) | the gear as a 0-pt option; the unlocked items live in the armoury with `prereq='drone controller'` — don't bundle them into packaged options |
| Army variant that moves units between slots (Ravenwing bikes as Troops) or allows only some units (Deathwing) | the unit in each slot it can fill, `prereq='Ravenwing'` on the moved copy and `prereq=['not Deathwing', 'not Ravenwing']` on units the variants ban |
| Command squad that depends on the leader (Deathwing Terminators for the Master of the Deathwing) | attach each squad type to the character; the alternatives carry a `prereq` naming the upgrade that unlocks them |
| Unit that takes a slot but joins another unit (Kroot Hounds, Krootox) | its own entry in its slot with `requires=['Kroot Carnivore Squad']` and an "attached to…" note |
| Flat upgrade for the whole unit (+10 pts per team, not per model) | `[opt('bonded', 10, maximum=1)]` — the option only, not also a Special Rule |
| Armoury item a model can take more than once (drones) | 5th tuple element `True` in `items()` entries (writes `Multiple`) |
| Dedicated transport | attach it: `attached=[raider()]`; compulsory transport adds `lower=1` |
| Special character | `upper=1`, all wargear as `fixed(...)` at 0 pts, army restrictions in `prereq` |
| Vehicle | stats `FA10•SA10•RA10•BS4`; walkers/vehicle-like characters mix in `WS•BS•S•…•I•A` |
| Retinue of mixed character models (Inquisitor's henchmen: 3-12, up to 3 of each type) | one attached Size-0-based unit with the retinue's Minimum/Maximum Size, `Per Unit: True`; one Command group whose first option is a generic `Henchman` at 0 pts, `count=<min>, maximum=-1, default=True` filling the unit, then each type with `maximum=3` and its profile. Variants of one type (Veteran, Combat-Servitor, Gun-Servitor) are a nested subgroup under that type (`Warrior`), not separate options |
| A leader gains a bonus from models in its retinue (+1 I with a Familiar) | on the leader, a 0-pt Magic group option (`Henchman benefits`, `prereq='Henchmen Retinue'`) with one sub-option per benefit, `prereq` naming the retinue option and `stats='I+1'` |
| Allies or inducted forces from another army | a Trait (`Allies`: `no Allies` / `Inducted Imperial Guard` / `Allied Space Marines`); the copied units carry the variant as their `prereq`; a variant itself can carry a Prerequisite (`no Grey Knights`) |
| Army-wide pool built from units (Faith Points: +1 per Sisters squad, +1 for a Veteran Superior) | `tallies={'Faith Points': 1}` on the `unit()` or the `opt()` that adds it; the app shows each unit's tally and totals them |
| Restrictions the app can't enforce ("one per army", "Haemonculi only", "10 models or fewer") | `prereq='…'` free-text note; separate conditions go in a list, `prereq=['Army led by an Archon', 'not Wych Cult']` |

Prerequisites: the app honours both `not X` and `no X`, so pick whichever reads better — `not X` for a Trait variant (`not Cursed Founding`), `no X` for an upgrade or unit name (`no Terminator armour`, `no Veteran Sergeants`). Each condition is its own list entry: `['Iron Hands', 'Terminator armour']`, never `'Iron Hands, Terminator armour'` or `'0-1; Imperial Fists'`. Alternatives within one condition use `/`: `'Standard / Priests / Tanith First & Only'`; single words may skip the spaces (`'Officers/Enginseers'`). A condition naming an option matches without being exact (`Sorcerer` matches `Aspiring Champion Sorcerer`).

Armoury allowances: the Magic Items name lists the Items categories it opens (`'Wargear, Daemonic Gifts'`); a name that matches no category (`'Armoury'`) opens all of them.

Stat strings use `•` between characteristics; keep codex oddities as written (`A2(4)`, `T3(4)`, `AD6`, `Sv-` for no save). Equipment and armoury item names are lowercase common nouns (`plasma grenades`, `shadow field`); named artefacts and special rules keep their capitals (`Crucible of Malediction`, `Animus Vitae`). Army-wide special rules (e.g. Fleet of Foot) are not repeated on every unit. Special Rules holds only named rules (usually bold in the codex) — never a summary of rules text; put restrictions in `prereq` notes instead.

## Editing an existing template

Load the template, change the dict and write it back:

```python
import sys; sys.path.insert(0, '.claude/skills/build-codex-template')
from qmtemplate import load, write
d = load('WH40K3/Space Marines.qmtemplate')
# d['Organisation'] is a list of {'Class', 'Units', ...}; d['Items'] is a list of {'Category', 'Icon', 'Items'}
write(d, 'WH40K3/Space Marines.qmtemplate')
```

- The user may have the template open in Quartermaster. Check `git status`/`git diff` before editing, and after they save in the app check that your earlier edits survived — an app save can overwrite them.
- A change that applies across chapters (Command Squad options, an upgrade for every eligible unit) usually belongs in every related template: Space Marines, Black Templars, Dark Angels, Blood Angels, Salamanders and, where it fits, Space Wolves.
- Check with `plutil -lint` and the outline viewer, and confirm with `git diff --stat` that only the intended files changed.

## Supplement codexes

Some codexes only list what differs from a parent army ("Tactical Squad — see Codex: Space Marines"). Don't retype the parent's units: load the parent template from the output folder and copy them.

- `load(path)` reads the parent; `base_unit(parent, 'Scout Squad', Points=..., Prerequisite=[...])` returns a deep copy with top-level keys changed (`_` for spaces in key names, `None` removes a key); `base_items(parent, 'Wargear')` copies an Items category.
- Edit the copy in place: `find_option(unit, 'Veteran Sergeant')` to change an option, `remove_options(unit, [...])` to drop options (it removes the parent's special-character options too, e.g. Lysander), or replace a whole `Equipment` group.
- Units the supplement rewrites (different points, squad sizes or weapons) can still start from the closest parent unit; units new to the supplement are built with `unit()` as usual.
- Keep the parent's armoury and drop or replace the items the codex removes; sort the new items into the existing list.
- The script is run once, while building the supplement. Once the user maintains it in the app, changes are made in place: re-running a build script would overwrite their edits and pull in parent-only content (other chapters' units, traits and upgrades).

## 3. Build, check, publish

1. Write the build script in the scratchpad, starting from a copy of `factions/wh40k3_dark_eldar.py`, and run it with the builders on the path: `PYTHONPATH=.claude/skills/build-codex-template python3 -B <script>.py "WH40K3/<Faction>.qmtemplate"`. Set the `Version` to today's date as `YYYYMMDD`.
2. Validate: `plutil -lint` the file, outline it and read it through, and check it only uses keys the other templates in the folder use.
3. Add a link in the system's index page (e.g. `WH40K.html`, under the `WH40K3` heading). Check whether `catalogue.json` covers that system before touching it — WH40K3 isn't in it.
4. Commit the template and the index link together. Don't commit the build script: from now on the template is edited in place.
