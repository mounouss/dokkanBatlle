#!/usr/bin/env python3
"""Copie les images EN LOCAL (assets/) pour que le site ne dépende d'aucun site externe.
Usage : python tools/download_assets.py          miniatures de cartes et de personnages + icônes + bannières d'événements
        python tools/download_assets.py --art    ajoute les grands artworks (beaucoup plus lourd)
Peut être relancé : les fichiers déjà présents sont ignorés."""
import json, sys, time, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = 'https://assets.dokkanstats.com/assets/global/fr/'
HDR = {'User-Agent': 'ds-tracker-perso/1.0 (projet personnel)'}

def fetch(url, dest):
    if dest.exists(): return True
    try:
        data = urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=30).read()
    except Exception:
        return False
    dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(data); time.sleep(0.15)
    return True

jobs = [(f'{SRC}layout/fr/image/character/cha_rare_sm_{r}.png', ROOT / f'assets/ui/{r}.png') for r in ('lr', 'ur', 'ssr', 'sr')]
for c in json.load(open(ROOT / 'data/cards.json', encoding='utf-8')):
    a = c['id'] - 1
    jobs.append((f'{SRC}character/thumb/card_{a}_thumb/card_{a}_thumb.png', ROOT / f'assets/cards/{a}.png'))
    if '--art' in sys.argv:
        jobs.append((f'{SRC}character/card/{a}/card_{a}_cutin.png', ROOT / f'assets/art/{a}.png'))
chars = ROOT / 'data/characters.json'
if chars.exists():                                    # fiches détaillées : l'adresse de l'image est dans les données
    for c in json.load(open(chars, encoding='utf-8'))['cards']:
        a = c['id'] - 1
        jobs.append((c['img'], ROOT / f'assets/wiki/{a}.png'))
        jobs += [(t['img'], ROOT / f'assets/wiki/{t["a"]}.png') for t in c['tf']]
        if '--art' in sys.argv:
            jobs.append((f'{SRC}character/card/{a}/card_{a}_cutin.png', ROOT / f'assets/art/{a}.png'))
for e in json.load(open(ROOT / 'data/events.json', encoding='utf-8')):
    if e.get('id'):
        jobs.append((e.get('banner') or f'{SRC}banners/fr/event/eve_listbutton/myp_banner_event_{e["id"]}_2.png', ROOT / f'assets/events/{e["cat"]}-{e["id"]}.png'))

bad = 0
for n, (u, d) in enumerate(jobs, 1):
    if not fetch(u, d): bad += 1
    if n % 50 == 0 or n == len(jobs): print(f'{n}/{len(jobs)} ({bad} introuvables)')
