"""WH40K3 Adversaries of the Daemonhunter — Codex: Daemonhunters (2003) pp. 49-51.

Units a non-Chaos army may add when fighting Daemonhunters: a Greater Daemon as an
additional HQ choice and Daemon Packs as Troops once its compulsory choices are filled.
Usage: python3 -B wh40k3_adversaries_daemonhunter.py "WH40K3/Adversaries of the Daemonhunter.qmtemplate"
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from qmtemplate import opt, unit, org, template, write  # noqa: E402

OUT = sys.argv[1]

greater_daemon = unit(
    'Greater Daemon of Chaos', 100, 'WSD6+4•BS0•SD3+5•T6•WD3+2•ID3+2•AD3+2•Ld10•Sv4+',
    rules='Independent Character; Possession; Fearsome; Fearless; Monstrous Creature; Invulnerable; Living Icons',
    upper=1,
    prereq='possesses an HQ independent character that is not a Monstrous Creature',
    equipment=[[opt('Daemon Flight', 0, maximum=1, prereq='roll of 4-6')]])

daemon_pack = unit(
    'Daemon Pack of Chaos', 20, 'WSD3+2•BS0•SD3+2•TD3+2•W1•ID3+2•A2•Ld8•Sv5+',
    size=5, maximum=15, plural='Daemons', singular='Daemon',
    rules='Summoned; Invulnerable; Instability',
    equipment=[[opt('Daemonic Visage', 0, count=1, maximum=1, default=True, prereq='roll of 1-3'),
                opt('Daemonic Talons', 0, prereq='roll of 4-6')]])

tmpl = template(
    'Adversaries of the Daemonhunter', 'WH40K3', 20261202,
    [org('HQ', 0, 1, [greater_daemon]),
     org('Troops', 0, 6, [daemon_pack])])

write(tmpl, OUT)
