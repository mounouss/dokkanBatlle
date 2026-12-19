#!/usr/bin/env python3
"""Génère data/cards.json avec toutes les cartes LR / UR / SSR de la liste publique dokkanstats.
Usage : python tools/import_cards.py   (compter ~3 min, 1,5 s de pause entre chaque page)"""
import re, json, time, html, pathlib, urllib.request

BASE = 'https://dokkanstats.com/fr/cards/'
HDR = {'User-Agent': 'ds-tracker-perso/1.0 (projet personnel)'}
LINK = re.compile(r'<a[^>]+href="(?:https://dokkanstats\.com)?/fr/cards/(\d+)/?"[^>]*>(.*?)</a>', re.S)
TXT = re.compile(r'^(.*?)\s+(LR|UR|SSR)\s+(AGL|TEQ|INT|STR|PHY)(?:\s+S?EZA)?\s+(.+)$')

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=30).read().decode('utf-8', 'replace')

def parse(page):
    out = []
    for cid, inner in LINK.findall(page):
        s = re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r' \1 ', inner)       # les icônes deviennent du texte
        s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
        m = TXT.match(s)
        if m:
            out.append({'id': int(cid), 'title': m[1], 'rar': m[2], 'type': m[3], 'name': m[4]})
    return out

cards, p = {}, 1
while p <= 200:
    new = 0
    for c in parse(get(BASE if p == 1 else f'{BASE}?page={p}')):
        if c['id'] not in cards: cards[c['id']] = c; new += 1
    print(f'page {p} : +{new} (total {len(cards)})')
    if new == 0: break
    p += 1; time.sleep(1.5)

out = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'cards.json'
out.write_text(json.dumps(sorted(cards.values(), key=lambda c: -c['id']), ensure_ascii=False), encoding='utf-8')
print(len(cards), 'cartes écrites dans', out)

import build_offline  # met à jour la copie pour le double-clic
