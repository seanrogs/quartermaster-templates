# N26 Review Notes

Running log of judgment calls made while building N26 gang files, for manual review/correction. Each entry: what was assumed, and why. Newest entries at the bottom of each section.

**Standing rule (corrected 2026-08-12):** every Pet-type fighter attaches to every other fighter in the gang, the same way Cawdor's Sheen Bird does — regardless of whether the rulebook gives it its own priced card. Delaque and Escher were both built wrong at first (pets as standalone Fighter-role roster entries) and have since been fixed; `build-gang-template`'s SKILL.md now states this as the rule going forward.

## N26.qmsystem (master catalogue)

- **Carapace Armour, Servo-Harness split by tier.** Source gives one name with two credit/TP tiers (Light/Heavy, Partial/Full). Split into two catalogue entries named `<item> <tier>` (`carapace armour light` / `carapace armour heavy`, `servo-harness partial` / `servo-harness full`), lowercase, no other fields. Confirmed pattern by user, reused throughout.
- **Weapon accessory restrictions folded into Prerequisite.** `focusing crystal`, `hotshot las pack` → `TP 1, las weapons only`; `suspensors` → `TP 0, weapons marked with * only`. The restriction text is appended verbatim (lowercased) after the TP value, comma-separated, in the single Prerequisite string — not modeled as a separate field.
- **`dirt bike` backfilled with `Prerequisite: [TP 0]`.** It predated the TP-tracking convention (had no Prerequisite at all) and was corrected once its TP value was known.
- **TP-strip rule:** when copying/reusing an entry's Prerequisite elsewhere, strip only a `TP N` segment; keep any other comma-separated segment (e.g. `sawn-off shotgun` stays, `grenade launcher, TP 1` → `grenade launcher`). Established after an initial over-strip mistake.

## House Cawdor.qmtemplate

- **Fighter flavor text not captured.** Skipped: Way-Brethren's Dodge skill and included Ridge Walker mount; Stig-Shambler's Bulging Biceps skill, starting heavy club/heavy flamer loadout, and the +10cr twin-linked heavy stubber swap option. Only Name/Points/Stats/Special Rules(=Type)/XP + the standard Sheen Bird attachment were built — none of these extras exist anywhere in the file yet.
- **Twin-linked heavy stubber skipped entirely.** No independent credit cost in the equipment reference (`Creds: -`), only relevant as Stig-Shambler's swap option (which itself was skipped above). Does not exist in the qmtemplate.
- **Equipment-list lines that name a bundle get split into their matched N26 components** rather than added as one bare stub, whenever the components already exist in `N26.qmsystem`:
  - `sawn-off shotgun with solid & scatter shot` → `sawn-off shotgun scatter shot` + `sawn-off shotgun solid shot`
  - `combi-weapon (autogun/flamer)` → renamed/split to `combi-autogun` (primary profile) + `combi-autogun flamer` (secondary profile, 0cr, prereq `combi-autogun`)
  - `cawdor heavy crossbow with frag & krak shells*` → renamed/split to `cawdor heavy crossbow* frag shells` + `cawdor heavy crossbow* krak shells` (0cr, prereq `cawdor heavy crossbow*`)
  - Redemptionist list: `grenade launcher with frag & krak grenades (+smoke)` → three matched entries (frag/krak/smoke); `shotgun with solid & scatter ammo` → scatter/solid matched, plus two brand-new bare stubs (`shotgun executioner ammo`, `shotgun retributor ammo`) for the ammo types not in N26 at all.
  - These renames are a judgment call — worth checking the split naming reads sensibly in the app.
- **Cawdor/Redemptionist dual-list tagging.** Items unique to one equipment list get `Prerequisite: [Cawdor]` or `[Redemptionist]`; items in both lists (same cost) get no tag. `ridge walker` costs differ between lists (40 vs 45) so it's two separate entries, one per tag, rather than one shared entry.
- **`exterminator (...)` and `fire pike*`** filed under Ranged Weapons matching their source section headers (Auxiliary Weapons / Flamers), even though "exterminator" reads more like an accessory.
- **Skill Access table was corrected by the user** — a first attempt at reading it was wrong. Treated the corrected table as authoritative even where it overrode the original hand-authored Word-Keeper example (Combat was Primary in the file, table says Secondary).

## House Delaque.qmtemplate

- **Skeleton built from Cawdor's original (pre-work) commit**, with the "Cawdor Word-keeper" example fighter stripped out entirely rather than kept/renamed — read "based on how Cawdor was when we started" as the structural skeleton, not the literal example content.
- **~~No auto-attached pet~~ — corrected.** Originally built `Cephalopod Spektor`/`Psychoteric Wyrm` as standalone Fighter-role roster entries because the book gives each its own priced card. User corrected this: despite having their own cards, Pets always attach to every other fighter, same as Cawdor's Sheen Bird — the card format doesn't determine the data model. Both pets were removed from the Fighter role and rebuilt as `Attached Units` entries (with their own `Command` boilerplate, an `Equipment` slot for their innate weapon, and a `Magic`→`Skills` entry) added to every other fighter, including Piscean Spektor (a Brute, not a Pet, so it still gets the *option* to have pets attached like any other fighter). `build-gang-template`'s skill doc updated to reflect this as the standing rule.
- **Fighter-restricted equipment tagged with a bare fighter name**, dropping the "(...only)" wording: `psychomantic claws*`, `psychomancer's harness` → `Prerequisite: [Psy-Gheist]`; `serpent's fangs*`, `shivver sword` → `Prerequisite: [Nacht-Ghul]`. Same style as the Cawdor/Redemptionist tags but scoped to one fighter instead of a whole gang.
- **~~"Natural Weapons" reference entries skipped~~ — corrected.** Ferocious jaws and Shock tendrils aren't skipped after all — they're each pet's innate weapon, now modeled as the `Default: true` entry in that pet's `Equipment` slot (mirroring Sheen Bird's `beak & talons`), not a general Items-catalogue entry.
- **Fighter flavor/mechanic text not captured**: Master of Shadow/Phantom's Wyrd subtype option, Nacht-Ghul's "From the Shadows" deployment rule, Psy-Gheist/Piscean Spektor's Wyrd power selection, and the pets' Leash Range/Sensor Array/Psychoteric Node/Burrowing rules.
- **Skill Access table had two unclear cells** (Phantom's Shooting column, Psychoteric Wyrm's Cunning column). Resolved via direct confirmation with the user rather than guessing: Phantom Shooting = dash, Psychoteric Wyrm Cunning = Secondary.

## House Escher.qmtemplate

- **~~No auto-attached pet~~ — corrected**, same fix as Delaque: Phyrr Cat and Phelynx were removed from the Fighter role and rebuilt as `Attached Units` entries on every other fighter (Khimerix included, since it's a Brute not a Pet).
- **`Combi-weapon (bolter/needler)` split** into `combi-bolter` (primary profile, 70cr) + `combi-bolter needler` (secondary, 0cr, prereq `combi-bolter`) — not matched against N26's existing `boltgun`/`bolt pistol`, since the combi profile's traits (adds `Combi`, `Scarce (4+)`) differ from the base weapon; treated as a wholly new item with its own stats, same as Cawdor's combi-autogun.
- **Shotgun three-way split**: `shotgun with solid & scatter ammo` → matched `shotgun scatter ammo` + `shotgun solid ammo` from N26, plus a brand-new `shotgun acid ammo` (15cr, prereq `shotgun`) for the ammo type N26 doesn't have.
- **Fighter-restricted equipment tagged with a bare fighter name**: `wyld bow`, `whip` → `Prerequisite: [Wyld Runner]`; `venom claw` → `Prerequisite: [Death-Maiden]`. Same style as Delaque's Psy-Gheist/Nacht-Ghul tags.
- **`Escher Cutter` mount added as a bare stub** (150cr, no restriction) — its rules text (Mounted/Flying subtype, movement bonus) wasn't captured, consistent with skipping mechanic prose elsewhere.
- **Skipped as non-independently-priced, innate/mount-specific weapons** (no standalone row on the priced equipment list, only appearing as swap options or reference-page-only entries): `Cutter heavy stubbers`, `Cutter grenade launchers` (frag/krak), `Cutter plasma guns` (all Escher Cutter built-in/swap weapons, priced only as +10/+15cr relative upgrades on the Cutter itself); Khimerix's `Talons` (base innate weapon), `Razor-sharp talons` (+25cr swap), `Chemical cloud breath` (base innate breath weapon), `Gaseous eruption breath` (+25cr swap) — Khimerix is a Brute, not a Pet, so unlike Phyrr Cat/Phelynx it has no `Equipment` slot in our schema and these stay unmodeled. (`Claws`/`Talons` for Phelynx/Phyrr Cat themselves are *not* skipped — see the pet-attachment correction below.)
- **Fighter flavor/mechanic text not captured**: Death-Maiden's Poison Blood re-roll rule, Wyld Runner's starting Clamber skill, Khimerix's Regeneration action and weapon-swap options, Phyrr Cat's Lands on Their Feet and Leash Range, Phelynx's Leash Range.
- **Skill Access table for this gang was cleanly aligned** — no ambiguous cells needing confirmation.
