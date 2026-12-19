#!/usr/bin/env python3
"""Regroupe les fichiers data/*.json dans data/offline.js, utilisé quand on ouvre index.html d'un double-clic.
Lancé automatiquement par les autres scripts ; à relancer seulement si tu modifies un .json à la main."""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / 'data'
data = {n: json.load(open(D / f'{n}.json', encoding='utf-8')) for n in ('cards', 'events', 'characters') if (D / f'{n}.json').exists()}
(D / 'offline.js').write_text('window.OFFLINE=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';', encoding='utf-8')
print('data/offline.js mis à jour')
