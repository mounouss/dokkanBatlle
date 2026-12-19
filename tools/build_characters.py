#!/usr/bin/env python3
"""Transforme DokkanCharacterData.json (données du wiki, en anglais) en data/characters.json pour le site :
on garde ce qui sert au joueur (compétences, stats, catégories, liens, transformations, image), traduit en français.
Usage : python tools/build_characters.py [chemin/vers/DokkanCharacterData.json]"""
import json, pathlib, re, sys
from lexique import CATS, LINKS, icons, name_fr, translate

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'DokkanCharacterData.json'
OUT = HERE.parent / 'data' / 'characters.json'
cat_names, link_names = list(CATS), list(LINKS)
done = total = 0

def txt(s):
    """[texte français ou None, texte anglais] — None quand une formule n'est pas traduite avec certitude."""
    global done, total
    if not s or not s.strip() or s.strip() == 'None': return None
    en = icons(s); fr, _ = translate(en)
    total += 1; done += fr is not None
    return [fr, '; '.join(p.strip() for p in en.split(';') if p.strip(' -'))]

base = lambda url: int(re.search(r'Card_(\d+)_thumb', url)[1]) // 10 * 10
def skills(x, keys):
    out = {k: txt(x.get(v)) for k, v in keys.items()}
    return {k: v for k, v in out.items() if v}
NORMAL = {'lead': 'leaderSkill', 'sup': 'superAttack', 'ult': 'ultraSuperAttack', 'pas': 'passive', 'act': 'activeSkill', 'actC': 'activeSkillCondition', 'trC': 'transformationCondition'}
EZA = {'lead': 'ezaLeaderSkill', 'sup': 'ezaSuperAttack', 'ult': 'ezaUltraSuperAttack', 'pas': 'ezaPassive', 'act': 'ezaActiveSkill', 'actC': 'ezaActiveSkillCondition'}
TF = {'sup': 'transformedSuperAttack', 'ult': 'transformedUltraSuperAttack', 'pas': 'transformedPassive', 'act': 'transformedActiveSkill', 'actC': 'transformedActiveSkillCondition'}
TF_EZA = {'sup': 'transformedEZASuperAttack', 'ult': 'transformedEZAUltraSuperAttack', 'pas': 'transformedEZAPassive'}

def leads(texts):
    """Bonus donné à chaque catégorie menée : {catégorie: %}, sans les petits bonus « en plus »."""
    out = {}
    for l in texts:
        for part in re.split(r';|,? ?plus an additional', l):
            pct = [int(n) for n in re.findall(r'\+(\d+)%', part)]
            if pct and 'also belong' not in part:
                for n in re.findall(r'"([^"]+)"', part):
                    if n in CATS: out[cat_names.index(n)] = max(out.get(cat_names.index(n), 0), *pct, 0)
    return out

cards = {}
for x in json.load(open(SRC, encoding='utf-8')):
    b = base(x['imageURL'])
    leaders = [x['leaderSkill'], x.get('ezaLeaderSkill') or '']
    c = {
        'id': b + 1, 'name': name_fr(x['name']), 'en': x['name'], 'title': x['title'], 'rar': x['rarity'], 'type': x.get('type'), 'cl': x.get('class'),
        'lv': x['maxLevel'], 'sa': x['maxSALevel'], 'cost': x['cost'], 'img': x['imageURL'],
        'st': [[x['maxLevelHP'], x['maxLevelAttack'], x['maxDefence']], [x['freeDupeHP'], x['freeDupeAttack'], x['freeDupeDefence']], [x['rainbowHP'], x['rainbowAttack'], x['rainbowDefence']]],
        'km': re.findall(r'(\d+) Ki Multiplier is (\d+)', x['kiMultiplier']),
        'lp': max([int(n) for l in leaders for n in re.findall(r'\+(\d+)%', l)] or [0]),
        'lc': leads(leaders),
        'cats': [cat_names.index(n) for n in x['categories']], 'links': [link_names.index(n) for n in x['links']],
        's': skills(x, NORMAL), 'e': skills(x, EZA) or None,
        'tf': [{'name': name_fr(t['transformedName']), 'type': t.get('transformedType'), 'cl': t.get('transformedClass'), 'img': t['transformedImageURL'], 'a': base(t['transformedImageURL']),
                'links': [link_names.index(n) for n in t['transformedLinks']], 's': skills(t, TF), 'e': skills(t, TF_EZA) or None} for t in x['transformations']],
    }
    c['st'] = [s if None not in s else None for s in c['st']]
    old = cards.get(c['id'])                      # la source contient un doublon : on garde la version la plus évoluée
    if not old or c['lv'] > old['lv']: cards[c['id']] = c

OUT.write_text(json.dumps({'cats': [[CATS[n], n] for n in cat_names], 'links': [[LINKS[n], n] for n in link_names],
                           'cards': sorted(cards.values(), key=lambda c: -c['id'])}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(f'{len(cards)} cartes écrites dans {OUT} ; {done}/{total} textes de compétences en français, les autres restent en anglais')

import build_offline  # met à jour la copie pour le double-clic
