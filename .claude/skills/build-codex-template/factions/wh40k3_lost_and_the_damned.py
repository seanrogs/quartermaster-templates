"""WH40K3 The Lost and the Damned — Codex: Eye of Terror (2003) pp. 42-45.

Chaos units are copied from Chaos Space Marines resolved with no Legion or Commander (every
variant-gated option dropped); Traitor vehicles from Imperial Guard resolved for a Standard
regiment. Chaos Space Marine allies are left out.
Usage: python3 -B wh40k3_lost_and_the_damned.py "WH40K3/The Lost and the Damned.qmtemplate"
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from qmtemplate import (opt, unit, standard, toggle, standard_foc, unit_limit, template, write,  # noqa: E402
                        load, variant_names, for_variant, base_unit, remove_options)

OUT = sys.argv[1]
here = os.path.dirname(OUT)
csm_full = load(os.path.join(here, 'Chaos Space Marines.qmtemplate'))
csm = for_variant(csm_full, None, variant_names(csm_full))
ig_full = load(os.path.join(here, 'Imperial Guard.qmtemplate'))
ig = for_variant(ig_full, 'Standard', variant_names(ig_full))


def attached(parent, unit_name, name):
    u = base_unit(parent, unit_name)
    return copy.deepcopy(next(a for a in u['Attached Units'] if a['Name'] == name))


# ---------------------------------------------------------------- HQ
arch_heretic = base_unit(csm, 'Chaos Lieutenant', Name='Arch Heretic', Attached_Units=None)

MARKS = [opt('Mark of Khorne', 10, maximum=1, stats='A+1'),
         opt('Mark of Nurgle', 10, stats='T+1'),
         opt('Mark of Slaanesh', 5, stats='I+1'),
         opt('Mark of Tzeentch', 10, rules='Sorcerer'),
         opt('Mark of Chaos Undivided', 20, rules='Re-roll Morale checks')]
# Weapons as the Aspiring Champion of a Chaos Space Marine squad (Terminator armour is in the Wargear).
_champ = copy.deepcopy(base_unit(csm, 'Chaos Space Marines')['Command'][0][0]['Options'])
_champ[0] = [opt('bolt pistol and close combat weapon', 0, maximum=-1),
             opt('bolter', 0, prereq='no Terminator armour')]
for g in _champ:
    g[0]['Prerequisite'] = ['no Terminator armour']
champion = unit(
    'Chaos Space Marine Aspiring Champion', 27, 'WS4•BS4•S4•T4•W1•I4•A2•Ld10•Sv3+', lower=1, upper=3,
    equipment=_champ,
    requires=['Traitors', 'Mutants', 'Plague Zombies', 'Mechanised Traitors'], magic=[MARKS],
    magic_items=[{'Items': [], 'Limit': 75.0,
                  'Name': 'Aspiring Champion Wargear, Aspiring Champion Daemonic Gifts, Psychic Abilities',
                  'Prerequisite': 'Gifts with a Mark of Chaos only'}])
champion.pop('Plural Name', None)
champion.pop('Singular Name', None)
champions = unit('Chaos Space Marine Aspiring Champions', 0, None, size=0, upper=1, attached=[champion])
champions['Per Unit'] = True

DAEMONS = ['Bloodthirster', 'Great Unclean One', 'Lord of Change', 'Keeper of Secrets']
greater_daemons = [base_unit(csm, n) for n in DAEMONS]

# ---------------------------------------------------------------- Elites
BIG = 'WS4•BS2•S6•T4•W3•I3•A2•Ld7•Sv5+'
big_mutants = unit(
    'Big Mutants', 25, BIG, size=3, maximum=10, plural='Big Mutants', singular='Big Mutant',
    command=[[opt('Boss Mutant', 30, maximum=1, stats='WS4•BS2•S6•T4•W4•I4•A3•Ld8•Sv5+')]],
    equipment=[toggle('firearms', 2),
               [opt('flamer', 6, maximum=2), opt('heavy stubber', 5)],
               [opt('scaly hide', 5, count=None, stats='Sv=4+•I-1')]])

possessed = base_unit(csm, 'Possessed Chaos Space Marines')
daemon_packs = [base_unit(csm, n) for n in ('Bloodletters', 'Plaguebearers', 'Horrors', 'Daemonettes')]

# ---------------------------------------------------------------- Troops
TRAITOR = 'WS3•BS3•S3•T3•W1•I3•A1•Ld6•Sv5+'
lieutenant = base_unit(csm, 'Chaos Lieutenant')
agitator_weapons = remove_options(
    {'Options': copy.deepcopy([g for g in lieutenant['Equipment']])},
    ['chainfist', 'pair of lightning claws', 'lightning claw', 'power fist'])['Options']
for g in agitator_weapons:
    for o in g:
        o.pop('Prerequisite', None)
LEADER_ITEMS = [{'Items': [], 'Limit': 15.0, 'Name': 'Wargear',
                 'Prerequisite': 'Weapons and wargear up to 15 points; no Marks, Gifts or other items'}]

rhino = attached(csm, 'Possessed Chaos Space Marines', 'Chaos Rhino')
rhino['Stats'] = rhino['Stats'].replace('BS4', 'BS3')
chimera = attached(ig, 'Hardened Veterans', 'Chimera')
chimera['Points'] = 70.0
for t in (rhino, chimera):
    t['Prerequisite'] = ['not led by a Champion in Terminator armour']


def traitors(fast=False):
    u = unit(
        'Mechanised Traitors' if fast else 'Traitors', 8, TRAITOR, size=5, maximum=10 if fast else 15,
        plural='Traitors', singular='Traitor' if fast else None,
        rules='Infiltrate',
        prereq='Mounted in a Rhino or Chimera' if fast else 'Maximum strength as a compulsory choice',
        command=[[opt('Agitator', 10, maximum=1, stats='WS3•BS3•S3•T3•W1•I3•A2•Ld7•Sv5+',
                      options=copy.deepcopy(agitator_weapons), magic_items=copy.deepcopy(LEADER_ITEMS))]],
        equipment=[standard('frag grenades'),
                   [opt('lasgun', 0, count=5, maximum=-1, default=True), opt('autogun', 0), opt('shotgun', 0),
                    opt('laspistol or autopistol and close combat weapon', 0)],
                   [opt('icon bearer', 5, maximum=1)],
                   [opt('flamer', 3, maximum=1), opt('meltagun', 10), opt('sniper rifle', 5),
                    opt('plasma gun', 10), opt('heavy stubber', 10), opt('grenade launcher', 10)],
                   [opt('heavy bolter', 10, maximum=1), opt('lascannon', 20), opt('autocannon', 15),
                    opt('mortar', 15), opt('missile launcher', 15)],
                   toggle('krak grenades', 2)],
        attached=[copy.deepcopy(rhino), copy.deepcopy(chimera)] if fast else None)
    return u


MUTANT = 'WS3•BS2•S3•T3(4)•W1•I3•A1(2)•Ld7•Sv5+'
mutants = unit(
    'Mutants', 6, MUTANT, size=15, maximum=30, plural='Mutants', singular='Mutant',
    rules='Daemonic Resilience; Daemonic Mutations',
    command=[[opt('Mutant Boss', 10, maximum=1, stats='WS3•BS2•S3•T3(4)•W2•I3•A2(3)•Ld8•Sv5+',
                  options=copy.deepcopy(agitator_weapons), magic_items=copy.deepcopy(LEADER_ITEMS))]],
    equipment=[standard('frag grenades'),
               [opt('close combat weapon', 0, count=15, maximum=-1, default=True), opt('firearm', 0),
                opt('autopistol or laspistol', 1)],
               [opt('icon bearer', 3, maximum=3)],
               [opt('flamer equivalent', 3, maximum=2), opt('heavy stubber', 5)],
               toggle('krak grenades', 2)],
    magic=[[{'Name': 'Bloated', 'Points': 3.0, 'Stats': 'Sv=4+'},
            {'Name': 'Burly, brawny and/or goatheaded', 'Points': 3.0, 'Special Rules': 'Daemonic Strength',
             'Stats': 'S=4'},
            {'Name': 'Horrifying, hypnotic or brightly coloured', 'Points': 2.0,
             'Special Rules': 'Daemonic Visage'},
            {'Name': 'Leaping, floating or winged', 'Points': 6.0, 'Special Rules': 'Daemonic Speed'}]])

plague_zombies = unit(
    'Plague Zombies', 9, 'WS3•BS2•S3•T3(4)•W1•I3•A1(2)•Ld7•Sv4+', size=15, maximum=30,
    plural='Plague Zombies', singular='Plague Zombie',
    rules='Daemonic Resilience; Daemonic Mutations; Bloated; Fearless; Shambling Gait',
    equipment=[standard('close combat weapons'), standard('frag grenades')])

gibbering = base_unit(csm, 'Nurglings', Name='Gibbering Hordes', Plural_Name='Gibbering Horde bases')

# ---------------------------------------------------------------- Fast Attack
hounds = unit('Chaos Hounds', 10, 'WS4•BS0•S4•T4•W1•I4•A2•Ld8•Sv6+', size=5, maximum=10,
              plural='Chaos Hounds', singular='Chaos Hound', rules='Cavalry')
beasts = [base_unit(csm, n) for n in ('Flesh Hounds', 'Screamers', 'Furies')]

recon = [base_unit(ig, 'Sentinel Squadron', Name='Traitor Sentinel Squadron'),
         base_unit(ig, 'Rough Rider Squadron', Name='Traitor Rough Rider Squadron'),
         base_unit(ig, 'Hellhound', Name='Traitor Hellhound')]

# ---------------------------------------------------------------- Heavy Support
spawn = unit('Chaos Spawn', 20, 'WS3•BS0•S5•T5•W2•I3•AD6•Ld9•Sv3+', size=3, maximum=5,
             plural='Chaos Spawn', singular='Chaos Spawn', rules='Random Attacks; Fearless; Insanely Stupid')
tanks = [base_unit(ig, 'Leman Russ Battle Tank', Name='Traitor Leman Russ Battle Tank'),
         base_unit(ig, 'Basilisk', Name='Traitor Basilisk')]
# One Traitor Recon or Tank unit per Troops choice of Traitors.
for u in recon + tanks:
    u['Link Requirement'] = {'Names': ['Traitors']}

# ---------------------------------------------------------------- armoury
CATEGORIES = ['Wargear', 'Daemonic Gifts', 'Psychic Abilities', 'Aspiring Champion Wargear',
              'Aspiring Champion Daemonic Gifts']
items = [copy.deepcopy(c) for name in CATEGORIES for c in csm['Items'] if c['Category'] == name]

tmpl = template(
    'The Lost and the Damned', 'WH40K3', 20261204,
    standard_foc([arch_heretic, champions] + greater_daemons,
                 [big_mutants, possessed] + daemon_packs,
                 [traitors(), mutants, plague_zombies, gibbering],
                 [hounds] + beasts + recon + [traitors(fast=True)],
                 [base_unit(csm, 'Chaos Defiler'), spawn] + tanks,
                 hq_limits=[unit_limit('Greater Daemon', DAEMONS)]),
    item_categories=items)

write(tmpl, OUT)
