"""WH40K3 Adversaries of the Witch Hunter — Codex: Witch Hunters (2004) pp. 39-41.

HQ choices and Troops an army may add when fighting Witch Hunters. Agitators and Mutant
Bosses take weapons and wargear from the Chaos Space Marines armoury (no Marks or Gifts);
Traitor transports are copied from the Chaos Space Marines and Witch Hunters templates.
Usage: python3 -B wh40k3_adversaries_witch_hunter.py "WH40K3/Adversaries of the Witch Hunter.qmtemplate"
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from qmtemplate import (opt, unit, standard, toggle, armoury, items, org, template, write,  # noqa: E402
                        load, base_items)

OUT = sys.argv[1]
csm = load(os.path.join(os.path.dirname(OUT), 'Chaos Space Marines.qmtemplate'))
wh = load(os.path.join(os.path.dirname(OUT), 'Witch Hunters.qmtemplate'))


def attached(parent, name):
    """Deep copy of the first attached unit called name anywhere in parent."""
    def walk(units):
        for u in units:
            if u['Name'] == name:
                return u
            found = walk(u.get('Attached Units', []))
            if found:
                return found
    for section in parent['Organisation']:
        found = walk(section['Units'])
        if found:
            return copy.deepcopy(found)
    raise KeyError(name)


# ---------------------------------------------------------------- armoury
POWERS = ['Brain Flayer', 'Soul Shrive', 'Puppet Dance']

psychic_powers = items('Adversaries Psychic Powers', [(p, 20, None, None) for p in sorted(POWERS)])

# Chaos Space Marines champion wargear without Marks, Gifts or legion items; anything over
# the 15 pt allowance is left out.
wargear = base_items(csm, 'Aspiring Champion Wargear')
wargear['Category'] = 'Wargear'
kept = []
for it in wargear['Items']:
    pre = [p for p in it.get('Prerequisite', []) if p != 'no Terminator armour']
    if pre or it['Points'] > 15:
        continue
    it['Category'] = 'Wargear'
    it.pop('Prerequisite', None)
    kept.append(it)
wargear['Items'] = kept


def champion(name, pts, stats):
    """Agitator / Mutant Boss: 15 pts of Chaos Space Marines weapons and wargear."""
    return opt(name, pts, maximum=1, stats=stats, magic_items=armoury('Wargear', 15),
               prereq='up to 15 pts of weapons and wargear',
               options=[[opt('bolt pistol', 1, maximum=2), opt('close combat weapon', 1),
                         opt('lightning claw', 15), opt('plasma pistol', 10), opt('power fist', 15),
                         opt('power weapon', 10)],
                        [opt('bolter', 2, maximum=1), opt('combi-bolter', 3), opt('combi-flamer', 5),
                         opt('combi-melta', 10), opt('great weapon', 3)]])


# ---------------------------------------------------------------- HQ
psychic_apocalypse = unit(
    'Psychic Apocalypse', 0, None, upper=1,
    prereq=['an HQ character without psychic powers', 'does not use an HQ choice',
            'not Chaos Space Marines', 'not Lost and the Damned', 'not Necrons',
            'not Mark of Khorne'],
    equipment=[[opt('Brain Flayer', 0, maximum=1, prereq='roll of 1-2'),
                opt('Soul Shrive', 0, prereq='roll of 3-4'),
                opt('Puppet Dance', 0, prereq='roll of 5-6')]])

powers = armoury('Adversaries Psychic Powers', -1)
powers[0]['Prerequisite'] = 'at least one'

rogue_psyker = unit(
    'Rogue Psyker', 20, 'WS2•BS2•S2•T3•W5•I3•A1•Ld9•Sv-', upper=1,
    rules='Independent Character', prereq='not Necrons', magic_items=powers,
    equipment=[[opt('laspistol', 0, count=1, maximum=1, default=True), opt('bolt pistol', 2),
                opt('plasma pistol', 15), opt('bolter', 2), opt('lasgun', 0), opt('shotgun', 0)],
               [opt('close combat weapon', 1, maximum=1), opt('power weapon', 16)],
               [opt('enhancer', 15, maximum=1)]])

pontifex_guard = unit(
    'Pontifex Guard', 10, 'WS4•BS3•S3•T3•W1•I3•A1•Ld8•Sv4+', size=1, maximum=5, upper=1,
    singular='Pontifex Guard', plural='Pontifex Guard',
    equipment=[standard('power sword'), standard('suppression shield'), standard('targeter'),
               standard('frag grenades'), standard('krak grenades')])

apostate_cardinal = unit(
    'Apostate Cardinal', 115, 'WS3•BS3•S3•T3•W3•I3•A1•Ld10•Sv6+', upper=1,
    rules='Independent Character; Retinue; False Dominion; The Flock',
    prereq=['not Chaos Space Marines', 'not Lost and the Damned', 'not Necrons'],
    equipment=[[opt('rosarius', 0, count=1, maximum=1, default=True)],
               [opt('Pledge of Deliverance', 0, count=1, maximum=1, default=True)],
               [opt('close combat weapon', 0, count=1, maximum=1, default=True)]],
    attached=[pontifex_guard])

# ---------------------------------------------------------------- Troops
TROOPS_NOTE = ['not Chaos Space Marines', 'not Lost and the Damned']


def mutation(name, pts, stats=None, rules=None):
    return [opt(name, pts, count=None, stats=stats, rules=rules, prereq='one mutation only')]


mutants = unit(
    'Mutants', 8, 'WS3•BS2•S3•T3(4)•W1•I3•A1(2)•Ld7•Sv5+', size=15, maximum=30,
    singular='Mutant', rules='Daemonic Resilience; Daemonic Mutations', prereq=TROOPS_NOTE,
    command=[[champion('Mutant Boss', 10, 'WS3•BS2•S3•T3(4)•W2•I3•A2(3)•Ld8•Sv5+')]],
    equipment=[[opt('close combat weapon', 0, count=15, maximum=-1, default=True),
                opt('firearm', 0), opt('autopistol', 1), opt('laspistol', 1)],
               standard('frag grenades'),
               toggle('krak grenades', 2),
               [opt('flamer', 3, maximum=2), opt('heavy stubber', 5)],
               mutation('Bloated', 3, stats='Sv=4+'),
               mutation('Burly, brawny and/or goatheaded', 3, rules='Daemonic Strength'),
               mutation('Horrifying, hypnotic or brightly coloured', 2, rules='Daemonic Visage'),
               mutation('Leaping, floating or winged', 6, rules='Daemonic Speed')])


def traitors(mounted):
    transports = None
    prereq = list(TROOPS_NOTE)
    if mounted:
        rhino = attached(csm, 'Chaos Rhino')
        rhino['Name'] = 'Rhino'
        rhino['Stats'] = rhino['Stats'].replace('BS4', 'BS3')
        rhino['Prerequisite'] = ['10 models or fewer']
        rhino['Equipment'] = [g for g in rhino['Equipment']
                              if not any(o.get('Prerequisite') for o in g)]
        chimera = attached(wh, 'Chimera')
        chimera['Prerequisite'] = ['12 models or fewer']
        transports = [rhino, chimera]
        prereq.append('mounted in a Rhino or Chimera')
    return unit(
        'Traitors', 8, 'WS3•BS3•S3•T3•W1•I3•A1•Ld6•Sv5+', size=5, maximum=15,
        singular='Traitor', rules='Infiltrate', prereq=prereq,
        command=[[champion('Agitator', 10, 'WS3•BS3•S3•T3•W1•I3•A2•Ld7•Sv5+')]],
        equipment=[[opt('lasgun', 0, count=5, maximum=-1, default=True), opt('autogun', 0),
                    opt('shotgun', 0), opt('laspistol and close combat weapon', 0),
                    opt('autopistol and close combat weapon', 0)],
                   standard('frag grenades'),
                   toggle('krak grenades', 2),
                   [opt('flamer', 3, maximum=1), opt('meltagun', 10), opt('sniper rifle', 5),
                    opt('plasma gun', 10), opt('heavy stubber', 10), opt('grenade launcher', 10)],
                   [opt('heavy bolter', 10, maximum=1, prereq='weapon team of two Traitors'),
                    opt('lascannon', 20), opt('mortar', 15), opt('autocannon', 15),
                    opt('missile launcher', 15)]],
        attached=transports)


tmpl = template(
    'Adversaries of the Witch Hunter', 'WH40K3', 20261202,
    [org('HQ', 0, 3, [psychic_apocalypse, rogue_psyker, apostate_cardinal]),
     org('Troops', 0, 6, [mutants, traitors(False)]),
     org('Fast Attack', 0, 3, [traitors(True)])],
    item_categories=[wargear, psychic_powers])

write(tmpl, OUT)
