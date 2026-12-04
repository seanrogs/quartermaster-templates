"""WH40K3 Space Wolves 13th Company — Codex: Eye of Terror (2003) pp. 34-36, on top of Space Wolves.

The Wolf Lord, Rune Priest and Wolf Priest come from Space Wolves; everything else is new.
No transports and no Wolf Guard bodyguards: the Wolf Lord's bodyguard is a Storm Claws pack.
Usage: python3 -B wh40k3_13th_company.py "WH40K3/Space Wolves 13th Company.qmtemplate"
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from qmtemplate import (opt, unit, standard, toggle, standard_foc, trait, template, write,  # noqa: E402
                        load, base_unit, base_items, find_option)

OUT = sys.argv[1]
sw = load(os.path.join(os.path.dirname(OUT), 'Space Wolves.qmtemplate'))

MARINE = 'WS4•BS4•S4•T4•W1•I4•A2•Ld9•Sv3+'
LEADER = 'WS4•BS4•S4•T4•W1•I4•A3•Ld9•Sv3+'
BIKER = 'WS4•BS4•S4•T4(5)•W1•I4•A2•Ld9•Sv3+'
BIKE_LEADER = 'WS4•BS4•S4•T4(5)•W1•I4•A3•Ld9•Sv3+'
WULFEN_LORD = 'Wulfen Lord'

# The Space Wolves Wolf Guard leader's weapons and armoury, as an upgrade of one pack member.
_wg = find_option(base_unit(sw, 'Grey Hunter Pack'), 'Wolf Guard Leader')


def pack_leader(stats, name='Wolf Guard Pack Leader'):
    return [opt(name, 10, maximum=1, stats=stats, options=copy.deepcopy(_wg['Options']),
                magic_items=copy.deepcopy(_wg['Magic Items']))]


# ---------------------------------------------------------------- Elites
wulfen_rules = 'Animal Rage; Wolf Priest'
wulfen = unit('Wulfen Pack', 24, 'WS5•BS0•S5•T4•W1•I5•A2+1•Ld10•Sv3+', size=5, maximum=15,
              plural='Wulfen', singular='Wulfen', rules=wulfen_rules, prereq=f'no {WULFEN_LORD}')

storm_claws = unit(
    'Storm Claws Pack', 21, MARINE, size=6, maximum=10, plural='Storm Claws', singular='Storm Claw',
    command=[pack_leader(LEADER)],
    equipment=[standard('bolt pistols'), standard('close combat weapons'), standard('frag grenades'),
               standard('krak grenades'),
               [opt('power weapon', 10, maximum=2), opt('power fist', 15)],
               [opt('plasma pistol', 10, maximum=2)]])

# ---------------------------------------------------------------- Troops
grey_slayers = unit(
    'Grey Slayers Pack', 21, MARINE, size=6, maximum=10, plural='Grey Slayers', singular='Grey Slayer',
    rules='True Grit', prereq=f'no {WULFEN_LORD}',
    command=[pack_leader(LEADER),
             [opt('Standard Bearer', 0, maximum=1, prereq='0-1 in the army',
                  options=[[opt('wolf totem', 20, count=1, maximum=1, default=True)]])]],
    equipment=[standard('bolters'), standard('close combat weapons'), standard('frag grenades'),
               standard('krak grenades'),
               [opt('flamer', 6, maximum=2), opt('meltagun', 10), opt('plasma gun', 10)]])

wulfen_troops = copy.deepcopy(wulfen)
wulfen_troops['Prerequisite'] = [WULFEN_LORD]

# ---------------------------------------------------------------- Fast Attack
wolves = unit('Fenrisian Wolf Pack', 10, 'WS4•BS0•S4•T4•W1•I4•A2•Ld8•Sv6+', size=5, maximum=15,
              plural='Fenrisian Wolves', singular='Fenrisian Wolf', rules='Cavalry')

bikers = unit(
    'Storm Claws Biker Pack', 36, BIKER, size=3, maximum=5, plural='Storm Claws Bikers',
    singular='Storm Claws Biker', rules='Skilled Riders',
    command=[pack_leader(BIKE_LEADER)],
    equipment=[standard('close combat weapons'), standard('frag grenades'), standard('krak grenades'),
               [opt('power weapon', 10, maximum=2), opt('power fist', 15), opt('flamer', 6),
                opt('meltagun', 10), opt('plasma gun', 10)]],
    mount=[[opt('Space Marine bikes', 0, equipped=True,
                options=[[opt('twin-linked bolters', 0, equipped=True)]])]])

# ---------------------------------------------------------------- Heavy Support
long_fangs = unit(
    '13th Company Long Fangs Pack', 18, 'WS4•BS4•S4•T4•W1•I4•A1•Ld9•Sv3+', size=2, maximum=4,
    plural='Long Fangs', singular='Long Fang', rules='Fire Control',
    command=[[opt('Pack Leader', 36, count=1, maximum=1, default=True, additional=True,
                  options=[standard('bolt pistol'), standard('close combat weapon')])]],
    equipment=[[opt('heavy bolter', 15, maximum=-1), opt('missile launcher', 20), opt('lascannon', 35),
                opt('plasma cannon', 35), opt('flamer', 10), opt('meltagun', 15), opt('plasma gun', 15)]])

# ---------------------------------------------------------------- HQ (from Space Wolves)
BODYGUARD = 'Bodyguard: part of the Wolf Lord’s HQ choice'
bodyguard = copy.deepcopy(storm_claws)
bodyguard['Prerequisite'] = [BODYGUARD]
bike_bodyguard = copy.deepcopy(bikers)
bike_bodyguard['Prerequisite'] = [BODYGUARD, 'Wolf Lord on a Space Marine bike']

wolf_lord = base_unit(sw, 'Wolf Lord', Lower_Limit=1, Attached_Units=[bodyguard, bike_bodyguard])
rune_priest = base_unit(sw, 'Rune Priest', Attached_Units=None,
                        Special_Rules='Independent Character; The Gate; True Grit')
wolf_priest = base_unit(sw, 'Wolf Priest', Attached_Units=None,
                        Special_Rules='Independent Character; Wulfen-kind; True Grit')

# ---------------------------------------------------------------- armoury
DROP = {'servo-arm', 'jump pack', 'Great Company banner'}
wargear = base_items(sw, 'Wargear')
wolf_guard = base_items(sw, 'Wolf Guard Wargear')
for cat in (wargear, wolf_guard):
    cat['Items'] = [i for i in cat['Items'] if i['Name'] not in DROP]
mark = next(i for i in wolf_guard['Items'] if i['Name'] == 'Mark of the Wulfen')
mark['Points'] = 20.0
mark['Prerequisite'] = [p for p in mark['Prerequisite'] if p != '0-1']
ic_mark = dict(mark, Category='Wargear', Points=30.0, Prerequisite=['Wolf Lord or Rune Priest'] + mark['Prerequisite'])
at = next(n for n, i in enumerate(wargear['Items']) if i['Name'] == 'master-crafted weapon')
wargear['Items'].insert(at, ic_mark)

tmpl = template(
    'Space Wolves 13th Company', 'WH40K3', 20261204,
    standard_foc([wolf_lord, rune_priest, wolf_priest], [wulfen, storm_claws], [grey_slayers, wulfen_troops],
                 [wolves, bikers], [long_fangs]),
    item_categories=[wargear, wolf_guard],
    traits=[trait('Company', [('13th Company', '#7F95C3', '#111111')]),
            trait('Wolf Lord', ['Wolf Lord', WULFEN_LORD])])

write(tmpl, OUT)
