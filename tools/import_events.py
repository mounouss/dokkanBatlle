#!/usr/bin/env python3
"""Génère data/events.json : tous les événements de la liste publique (Histoire, Bonus, Croissance,
Limités, Défis, Z-Battles) avec leur total de Dragon Stones. Les événements à 0 DS sont ignorés."""
import re, json, html, pathlib, urllib.request
from urllib.parse import urljoin

URL = 'https://dokkanstats.com/fr/events/'
HDR = {'User-Agent': 'ds-tracker-perso/1.0 (projet personnel)'}
CATS = 'story|bonus|growth|limited|challenge|z-battles'
LINK = re.compile(r'(<a\b[^>]*href="[^"]*?/fr/events/(' + CATS + r')/(\d+)/?"[^>]*>)(.*?)</a>', re.S)
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(s)).strip()

page = urllib.request.urlopen(urllib.request.Request(URL, headers=HDR), timeout=60).read().decode('utf-8', 'replace')
events, skipped = {}, 0
for tag, cat, eid, inner in LINK.findall(page):
    t = re.search(r'title="([^"]*)"', tag)
    name = clean(t[1]) if t else ''
    if not name: skipped += 1; continue
    text = clean(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r' \1 ', inner)))
    i = text.find(name)
    m = re.search(r'(\d+)\s*$', text[:i]) if i > 0 else None      # le nombre devant le titre = DS de l'événement
    ds = int(m[1]) if m else 0
    if ds <= 0: continue
    b = next((u for u in re.findall(r'(?:data-src|src)="([^"]+)"', inner) if 'banner' in u), None)
    key = f'{cat}-{eid}'
    if key not in events:
        events[key] = {'key': key, 'cat': cat, 'id': int(eid), 'name': name, 'ds': ds}
        if b: events[key]['banner'] = urljoin(URL, html.unescape(b))

res = list(events.values())
for c in CATS.split('|'): print(f'{c:10} {sum(e["cat"] == c for e in res)} événements')
print(f'total {len(res)} ({skipped} liens sans titre ignorés)')
if not res: raise SystemExit('Aucun événement lu : la page a peut-être changé, envoie ce message à Claude.')
(pathlib.Path(__file__).resolve().parent.parent / 'data' / 'events.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

import build_offline  # met à jour la copie pour le double-clic
