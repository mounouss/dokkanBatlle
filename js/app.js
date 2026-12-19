(() => {
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const sum = (a, f) => a.reduce((t, x) => t + f(x), 0);
const fmt = n => Math.round(n).toLocaleString('fr-FR');

const img = {
  card: id => `assets/cards/${id - 1}.png`,
  art: id => `assets/art/${id - 1}.png`,
  rar: r => `assets/ui/${r.toLowerCase()}.png`,
  ev: e => `assets/events/${e.cat}-${e.id}.png`
};
/* Images des personnages : copie locale (assets/wiki/) si elle existe, sinon l'adresse fournie par le fichier de données. */
let wikiLocal = false;
// Image locale absente : on tente l'adresse d'origine, la même que dans tools/download_assets.py
const SRC = 'https://assets.dokkanstats.com/assets/global/fr/';
const far = { card: id => `${SRC}character/thumb/card_${id - 1}_thumb/card_${id - 1}_thumb.png`, rar: r => `${SRC}layout/fr/image/character/cha_rare_sm_${r.toLowerCase()}.png`, ev: e => e.banner || `${SRC}banners/fr/event/eve_listbutton/myp_banner_event_${e.id}_2.png` };
const tryFar = u => `referrerpolicy="no-referrer" data-far="${esc(u)}" onerror="imgKo(this)"`;
const pic = (c, big) => {
  if (!c.img) return `src="${img.card(c.id)}" ${tryFar(far.card(c.id))}`;
  const url = big ? c.img : c.img.replace('&format=original', ''), a = c.a ?? c.id - 1;
  return `referrerpolicy="no-referrer" src="${wikiLocal ? `assets/wiki/${a}.png` : esc(url)}" ${wikiLocal ? `data-far="${esc(url)}"` : ''} onerror="imgKo(this)"`;
};
window.imgKo = el => {
  if (el.dataset.far) { el.src = el.dataset.far; delete el.dataset.far; return; }
  el.style.opacity = 0; if (el.matches('.face')) el.closest('.thumb').classList.add('miss');
};
const CATS = { story: 'Histoire', bonus: 'Bonus', growth: 'Croissance', limited: 'Limité', challenge: 'Défi', 'z-battles': 'Z-Battles', custom: 'Perso' };
const RAR = ['LR', 'UR', 'SSR', 'SR'], TYPES = ['AGL', 'TEQ', 'INT', 'STR', 'PHY'];

const st = { cards: [], events: [], owned: new Set(), cleared: {}, ef: { cat: 'all', q: '' }, cf: { q: '', r: 'all', t: 'all', c: '', l: '', s: 'new', own: false, eza: false }, cats: [], links: [] };
const ev = k => st.events.find(e => e.key === k);
const got = e => Math.min(st.cleared[e.key] || 0, e.ds);
const stats = () => { const t = sum(st.events, e => e.ds), g = sum(st.events, got); return { t, g, r: t - g }; };

/* ---------- utilitaires UI ---------- */
function count(el, to) {
  const from = +el.dataset.v || 0, t0 = performance.now(); el.dataset.v = to;
  const step = t => { const p = Math.min((t - t0) / 700, 1); el.textContent = fmt(from + (to - from) * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
const grow = (root = document) => requestAnimationFrame(() => requestAnimationFrame(() =>
  root.querySelectorAll('i[data-w]').forEach(i => i.style.width = i.dataset.w + '%')));
function totals() { const s = stats(); count($('#hg'), s.g); $('#ht').textContent = fmt(s.t); }
function modal(html, cls = '') { $('#md').className = 'modal ' + cls; $('#md').onclick = null; $('#md').innerHTML = html; $('#md').scrollTop = 0; $('#ov').classList.add('open'); }
const close = () => $('#ov').classList.remove('open');
$('#ov').addEventListener('click', e => { if (e.target.id === 'ov') close(); });
addEventListener('keydown', e => e.key === 'Escape' && close());

/* ---------- accueil ---------- */
function home() {
  const s = stats(), pct = s.t ? s.g / s.t * 100 : 0;
  const rows = Object.keys(CATS).map(c => {
    const l = st.events.filter(e => e.cat === c); if (!l.length) return '';
    const t = sum(l, e => e.ds), g = sum(l, got);
    return `<div class="row"><span>${CATS[c]}</span><div class="bar"><i data-w="${t ? g / t * 100 : 0}"></i></div><em>${fmt(g)} / ${fmt(t)}</em></div>`;
  }).join('');
  return `<h1>Ton compte Dokkan</h1><p class="muted">${fmt(pct)} % des Dragon Stones du catalogue sont déjà dans ta poche.</p>
  <div class="stats">
    <div class="stat main" style="--i:0"><small>DS collectées</small><b data-count="${s.g}">0</b><div class="bar"><i data-w="${pct}"></i></div></div>
    <div class="stat" style="--i:1"><small>DS encore récupérables</small><b data-count="${s.r}">0</b></div>
    <div class="stat" style="--i:2"><small>Total du catalogue</small><b data-count="${s.t}">0</b></div>
    <div class="stat" style="--i:3"><small>Cartes possédées</small><b data-count="${st.owned.size}">0</b><small>sur ${fmt(st.cards.length)} dans la base</small></div>
  </div>
  <section class="panel"><h2>Par type d'événement</h2>${rows}</section>
  <section class="panel"><h2>Sauvegarde</h2><p class="muted" style="margin-bottom:14px">Tes données sont stockées dans ce navigateur. Exporte-les pour les garder ou les passer sur un autre appareil.</p>
  <div class="bar-actions"><button class="btn" data-a="export">Exporter (.json)</button><button class="btn ghost" data-a="import">Importer</button></div></section>`;
}

/* ---------- événements ---------- */
const evCard = (e, i) => `<button class="card ev ${got(e) >= e.ds ? 'done' : ''}" data-k="${esc(e.key)}" style="--i:${i}">
  <div class="banner" data-label="${CATS[e.cat]}">${e.id ? `<img loading="lazy" alt="" src="${img.ev(e)}" ${tryFar(far.ev(e))}>` : ''}<span class="ds">${e.ds} DS</span></div>
  <div class="meta"><h3>${esc(e.name)}</h3><small>${CATS[e.cat]}</small><div class="bar"><i style="width:${e.ds ? got(e) / e.ds * 100 : 0}%"></i></div></div></button>`;
function eventsView() {
  const chips = ['all', ...Object.keys(CATS)].map(c => `<button class="chip ${st.ef.cat === c ? 'on' : ''}" data-cat="${c}">${c === 'all' ? 'Tous' : CATS[c]}</button>`).join('');
  return `<h1>Événements</h1><p class="muted">Clique sur un événement pour renseigner les DS déjà récupérées.</p>
  <div class="tools"><input type="search" id="eq" placeholder="Rechercher un événement…" value="${esc(st.ef.q)}"><button class="btn" data-a="addev">+ Ajouter</button></div>
  <div class="tools" style="margin-top:-8px"><div class="chips">${chips}</div><span class="count" id="ecount"></span></div><div class="grid" id="egrid"></div>`;
}
function evGrid() {
  const q = st.ef.q.toLowerCase();
  const l = st.events.filter(e => (st.ef.cat === 'all' || e.cat === st.ef.cat) && e.name.toLowerCase().includes(q));
  $('#egrid').innerHTML = l.map(evCard).join('') || '<p class="muted">Aucun événement.</p>';
  $('#ecount').textContent = `${l.length} événement${l.length > 1 ? 's' : ''} · ${fmt(sum(l, got))} / ${fmt(sum(l, e => e.ds))} DS`;
}
function openEv(k) {
  const e = ev(k), g = got(e);
  modal(`<div class="banner big" data-label="${CATS[e.cat]}">${e.id ? `<img alt="" src="${img.ev(e)}" ${tryFar(far.ev(e))}>` : ''}</div>
  <h2>${esc(e.name)}</h2><p class="muted">${CATS[e.cat]} · ${e.ds} DS au total</p>
  <label>DS récupérées</label><input type="number" id="got" min="0" max="${e.ds}" value="${g}"><input type="range" id="rng" min="0" max="${e.ds}" value="${g}">
  <div class="actions">${e.custom ? '<button class="btn ghost" data-a="delev">Supprimer</button>' : ''}<button class="btn ghost" data-a="zero">Remettre à zéro</button><button class="btn" data-a="all">Tout terminé</button></div>`);
  const set = v => { v = Math.max(0, Math.min(e.ds, +v || 0)); $('#got').value = $('#rng').value = v; setCleared(k, v); };
  $('#got').oninput = x => set(x.target.value); $('#rng').oninput = x => set(x.target.value);
  $('#md').onclick = x => {
    const a = x.target.dataset.a;
    if (a === 'zero') set(0); if (a === 'all') set(e.ds);
    if (a === 'delev') { DB.del('customEvents', k); DB.del('cleared', k); st.events = st.events.filter(y => y.key !== k); delete st.cleared[k]; close(); totals(); evGrid(); }
  };
}
function setCleared(k, v) {
  st.cleared[k] = v; v ? DB.put('cleared', { id: k, got: v }) : DB.del('cleared', k);
  const e = ev(k), el = $(`.ev[data-k="${CSS.escape(k)}"]`);
  if (el) { el.classList.toggle('done', v >= e.ds); $('.bar i', el).style.width = (e.ds ? v / e.ds * 100 : 0) + '%'; }
  totals();
}

/* ---------- cartes ---------- */
const tc = c => `t-${c.type || 'NONE'}`;
const plain = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const isOwned = c => st.owned.has(c.id);
const chipType = c => c.type ? `<span class="t ${c.type}">${c.cl ? (c.cl === 'Extreme' ? 'Extrême ' : 'Super ') : ''}${c.type}</span>` : '';
const statRow = v => `<dl class="st3">${['PV', 'ATT', 'DÉF'].map((n, i) => `<div><dt>${n}</dt><dd>${fmt(v[i])}</dd></div>`).join('')}</dl>`;

const cdCard = (c, i) => `<article class="card cd ${tc(c)} ${isOwned(c) ? 'owned' : ''}" data-id="${c.id}" style="--i:${i}">
  <button class="open" data-info="${c.id}" aria-label="Voir la fiche de ${esc(c.name)}">
    <div class="thumb" data-label="${esc(c.name)}"><img class="face" loading="lazy" alt="" ${pic(c)}>${c.img ? '' : `<img class="rar" alt="${c.rar}" src="${img.rar(c.rar)}" ${tryFar(far.rar(c.rar))}>`}${c.e ? '<span class="eza" title="Éveil Z extrême">EZA</span>' : ''}</div>
    <div class="meta"><h3>${esc(c.name)}</h3><small>${esc(c.title)}</small>
      <div class="tags">${chipType(c)}${c.lp ? `<span class="lead" title="Bonus maximal de la compétence de leader">Leader <b>+${c.lp}\u00a0%</b></span>` : ''}</div>${c.st ? statRow(c.st[0]) : ''}</div>
  </button>
  <button class="tick" data-own="${c.id}" aria-pressed="${isOwned(c)}" aria-label="Je possède ${esc(c.name)}" title="Marquer comme possédée">✓</button></article>`;

const SORTS = { new: 'Plus récentes', lead: 'Meilleur leader', atk: 'ATT la plus haute', hp: 'PV les plus hauts', def: 'DÉF la plus haute', name: 'Nom (A-Z)' };
const SORTERS = { lead: c => c.lp || 0, hp: c => c.st?.[0][0] || 0, atk: c => c.st?.[0][1] || 0, def: c => c.st?.[0][2] || 0, new: c => c.custom ? Infinity : c.id };
const sorted = l => st.cf.s === 'name' ? [...l].sort((a, b) => a.name.localeCompare(b.name, 'fr')) : [...l].sort((a, b) => { const f = SORTERS[st.cf.s], x = f(a), y = f(b); return x === y ? b.id - a.id : y - x; });
const named = (list, cur, all) => `<option value="">${all}</option>` + list.map((n, i) => [n[0], i]).sort((a, b) => a[0].localeCompare(b[0], 'fr')).map(([n, i]) => `<option value="${i}" ${String(i) === cur ? 'selected' : ''}>${esc(n)}</option>`).join('');

function cardsView() {
  const f = st.cf, o = (a, cur) => a.map(x => `<option ${x === cur ? 'selected' : ''}>${x}</option>`).join('');
  return `<h1>Cartes</h1><p class="muted">Ouvre une carte pour lire sa fiche complète, ou coche-la pour l'ajouter à ta box. PV, ATT et DÉF sont donnés au niveau maximum.</p>
  <div class="tools"><input type="search" id="cq" placeholder="Rechercher un nom, un titre…" value="${esc(f.q)}">
  <select id="cs" aria-label="Trier">${Object.entries(SORTS).map(([k, v]) => `<option value="${k}" ${k === f.s ? 'selected' : ''}>${v}</option>`).join('')}</select>
  <button class="btn" data-a="addcard">+ Ajouter</button></div>
  <div class="tools filters"><select id="cr" aria-label="Rareté"><option value="all">Toutes raretés</option>${o(RAR, f.r)}</select>
  <select id="ct" aria-label="Type"><option value="all">Tous types</option>${o(TYPES, f.t)}</select>
  <select id="cc" aria-label="Catégorie">${named(st.cats, f.c, 'Toutes catégories')}</select>
  <select id="cl" aria-label="Lien">${named(st.links, f.l, 'Tous liens')}</select>
  <label><input type="checkbox" id="ce" ${f.eza ? 'checked' : ''}> Avec EZA</label>
  <label><input type="checkbox" id="co" ${f.own ? 'checked' : ''}> Possédées</label>
  <button class="btn ghost" data-a="reset" id="creset">Effacer les filtres</button><span class="count" id="ccount"></span></div><div class="grid cards" id="cgrid"></div>`;
}
function cdGrid() {
  const g = $('#cgrid'); if (!g) return;
  const f = st.cf, q = plain(f.q), ci = f.c === '' ? -1 : +f.c, li = f.l === '' ? -1 : +f.l;
  const l = sorted(st.cards.filter(c => (f.r === 'all' || c.rar === f.r) && (f.t === 'all' || c.type === f.t) && (!f.own || isOwned(c)) && (!f.eza || c.e)
    && (ci < 0 || c.cats?.includes(ci)) && (li < 0 || c.links?.includes(li)) && (!q || plain(`${c.name} ${c.title} ${c.en || ''}`).includes(q))));
  const n = f.n || 60;
  g.innerHTML = l.length ? l.slice(0, n).map(cdCard).join('') + (l.length > n ? `<button class="btn ghost more" data-a="more">Afficher plus (${fmt(l.length - n)})</button>` : '') : '<p class="muted">Aucune carte ne correspond. Retire un filtre ou change la recherche.</p>';
  $('#creset').hidden = !(f.q || f.r !== 'all' || f.t !== 'all' || f.c || f.l || f.own || f.eza);
  st.shown = l.length; cardCount();
}
const cardCount = () => { const c = $('#ccount'); if (c) c.textContent = `${fmt(st.shown)} affichée${st.shown > 1 ? 's' : ''}, ${fmt(st.owned.size)} / ${fmt(st.cards.length)} possédées`; };
const goCards = f => { Object.assign(st.cf, { q: '', r: 'all', t: 'all', c: '', l: '', own: false, eza: false, n: 60 }, f); close(); location.hash === '#/cartes' ? route() : location.hash = '#/cartes'; };

function toggleOwn(id) {
  const on = !st.owned.has(id);
  on ? (st.owned.add(id), DB.put('owned', { id })) : (st.owned.delete(id), DB.del('owned', id));
  const el = $(`.cd[data-id="${id}"]`);
  if (el) { el.classList.toggle('owned', on); $('.tick', el).setAttribute('aria-pressed', on); }
  cardCount(); return on;
}

/* ---------- fiche d'une carte ---------- */
const svg = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">${d}</svg>`;
const SKILLS = {
  lead: ['Compétence de leader', svg('<path d="M3 18h18M4 15 3 6l5 4 4-6 4 6 5-4-1 9z"/>')],
  sup: ['Super Attaque', svg('<circle cx="8" cy="12" r="4.5"/><path d="M13.5 8.5 21 6M14 12h8M13.5 15.5 21 18"/>')],
  ult: ['Ultra Super Attaque', svg('<path d="m12 2 2.6 6L21 6l-2.4 6L21 18l-6.4-2L12 22l-2.6-6L3 18l2.4-6L3 6l6.4 2z"/>')],
  pas: ['Compétence passive', svg('<path d="M12 3c4 4 7 6 7 11a7 7 0 0 1-14 0c0-3 2-4 2-7 2 1 3 2 3 4 2-2 2-5 2-8z"/>')],
  act: ['Compétence active', svg('<path d="M13 2 5 13h6l-1 9 9-12h-6z"/>')],
  trC: ['Condition de transformation', svg('<path d="M4 9a8 8 0 0 1 14-3l2 2M20 3v5h-5M20 15a8 8 0 0 1-14 3l-2-2M4 21v-5h5"/>')]
};
const ORB = '<i class="orb" role="img" aria-label="type non précisé" title="Type non précisé dans les données"></i>';
const rich = s => esc(s).replace(/([+-]\d+(?:[\s\u00a0]?%)?)/g, '<b>$1</b>').replace(/◆/g, ORB);
const lines = ([fr, en], vo) => { const t = !vo && fr ? fr : en, l = t.split(/ ?; /);
  return (l.length > 1 ? `<ul>${l.map(x => `<li>${rich(x)}</li>`).join('')}</ul>` : `<p>${rich(t)}</p>`); };
const STATS = ['Niveau max', 'Potentiel 55\u00a0%', 'Potentiel 100\u00a0%'];
const seg = (a, items, cur) => `<div class="seg" role="group">${items.map(([v, n]) => `<button data-a="${a}" data-v="${v}" class="${v === cur ? 'on' : ''}" aria-pressed="${v === cur}">${n}</button>`).join('')}</div>`;

function openCard(id) {
  const c = st.cards.find(x => x.id === id); if (!c) return;
  const v = { f: -1, e: c.e ? 1 : 0, s: 0, vo: 0 };                    // forme affichée, EZA, stats, texte anglais
  const draw = first => {
    const form = v.f < 0 ? c : c.tf[v.f], kit = form.s ? { ...form.s, ...(v.e ? form.e : null) } : {};
    const part = k => { const x = kit[k]; if (!x) return '';
      const up = v.e && form.e?.[k], vo = v.vo || !x[0];
      return `<section class="skill"><span class="ic">${SKILLS[k][1]}</span><div ${vo ? 'lang="en"' : ''}><h3 lang="fr">${SKILLS[k][0]}${up ? ' <em class="up">améliorée par l\'EZA</em>' : ''}${!x[0] ? ' <em>texte anglais</em>' : ''}</h3>${lines(x, v.vo)}${k === 'act' && kit.actC ? `<div class="cond">${lines(kit.actC, v.vo)}</div>` : ''}</div></section>`; };
    const tags = (list, ids, a) => ids?.length ? `<div class="chips">${ids.map(i => `<button class="chip" data-a="${a}" data-v="${i}" title="${esc(list[i][1])}">${esc(list[i][0])}</button>`).join('')}</div>` : '';
    const hasEza = c.e && (v.f < 0 || form.e);
    const top = $('#md').scrollTop;
    const html = `<aside class="side ${tc(form)}"><div class="hero"><img alt="" ${v.f < 0 && !c.custom ? `src="${img.art(id)}" onerror="this.outerHTML=this.nextElementSibling.innerHTML"` : pic(form, true)}><template><img class="sq" alt="" ${pic(form, true)}></template></div>
      <h2>${esc(form.name)}</h2><p class="muted">${esc(c.title)}</p>
      <div class="tags"><span class="t rar-${c.rar}">${c.rar}</span>${chipType(form)}</div>
      ${c.st ? `${seg('stat', STATS.map((n, i) => [i, n]).filter(([i]) => c.st[i]), v.s)}${statRow(c.st[v.s])}
      <p class="facts">Niveau max ${c.lv}${c.sa ? `, Super Attaque niv. ${c.sa}` : ''}, coût ${c.cost}${c.km?.length ? `<br>Multiplicateur de Ki : ${c.km.map(([k, p]) => `${p} % à ${k} Ki`).join(', ')}` : ''}</p>` : ''}
      <button class="btn ${isOwned(c) ? 'ghost' : ''}" data-a="own">${isOwned(c) ? 'Retirer de ma box' : 'Je la possède'}</button></aside>
      <div class="body"><button class="x" data-a="x" aria-label="Fermer">✕</button>
      ${c.s ? `${c.tf?.length ? `<div class="forms">${[c, ...c.tf].map((t, i) => `<button data-a="form" data-v="${i - 1}" class="${i - 1 === v.f ? 'on' : ''} ${tc(t)}"><span class="thumb" data-label=""><img alt="" ${pic(t)}></span>${i ? esc(t.name) : 'Forme de base'}</button>`).join('')}</div>` : ''}
        <div class="bar-actions">${hasEza ? seg('eza', [[0, 'Avant EZA'], [1, 'Après EZA']], v.e) : ''}<button class="link" data-a="vo">${v.vo ? 'Lire en français' : 'Lire le texte anglais'}</button></div>
        ${['lead', 'sup', 'ult', 'pas', 'act', 'trC'].map(part).join('')}
        ${form.links?.length ? `<h3 class="sub">Liens</h3>${tags(st.links, form.links, 'link')}` : ''}
        ${c.cats?.length ? `<h3 class="sub">Catégories</h3>${tags(st.cats, c.cats, 'cat')}` : ''}`
      : '<h3 class="sub">Pas encore de fiche détaillée</h3><p class="muted">Cette carte n\'est pas dans le fichier de données : seuls son nom, sa rareté et son type sont connus.</p>'}</div>`;
    first ? modal(html, 'sheet') : ($('#md').innerHTML = html, $('#md').scrollTop = top);
  };
  draw(true);
  $('#md').onclick = x => {
    const b = x.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a, n = +b.dataset.v;
    if (a === 'x') return close();
    if (a === 'link') return goCards({ l: String(n) }); if (a === 'cat') return goCards({ c: String(n) });
    if (a === 'own') toggleOwn(id); else if (a === 'form') v.f = n; else if (a === 'eza') v.e = n; else if (a === 'stat') v.s = n; else if (a === 'vo') v.vo = +!v.vo;
    draw(); $(`#md [data-a="${a}"]${b.dataset.v ? `[data-v="${b.dataset.v}"]` : ''}`)?.focus({ preventScroll: true });
  };
}

/* ---------- catégories ---------- */
function categoriesView() {
  const all = st.cats.map((n, i) => {
    const l = st.cards.filter(c => c.cats?.includes(i)), lead = st.cards.filter(c => c.lc?.[i]).sort((a, b) => b.lc[i] - a.lc[i] || b.id - a.id);
    const faces = [], seen = new Set();
    for (const c of [...lead, ...[...l].sort((a, b) => (b.rar === 'LR') - (a.rar === 'LR') || b.id - a.id)]) if (c.img && !seen.has(c.name)) { seen.add(c.name); if (faces.push(c) === 3) break; }
    return { n, i, l, lead: lead[0], faces, own: l.filter(isOwned).length };
  }).filter(x => x.l.length).sort((a, b) => b.l.length - a.l.length);
  return `<h1>Catégories</h1><p class="muted">Choisis une catégorie pour voir toutes ses cartes et bâtir ton équipe autour du bon leader.</p>
  <div class="tools"><input type="search" id="kq" placeholder="Rechercher une catégorie…"><span class="count">${all.length} catégories</span></div>
  <div class="grid cats" id="kgrid">${all.map((x, k) => `<button class="card cat ${tc(x.faces[0] || {})}" data-cati="${x.i}" data-q="${esc(plain(x.n.join(' ')))}" style="--i:${k}">
    <div class="faces">${x.faces.map(c => `<span class="thumb" data-label=""><img alt="" loading="lazy" ${pic(c)}></span>`).join('')}</div>
    <div class="meta"><h3>${esc(x.n[0])}</h3><small>${x.lead ? `Meilleur leader : ${esc(x.lead.name)}, +${x.lead.lc[x.i]}\u00a0%` : 'Aucun leader dédié'}</small>
    <div class="bar"><i style="width:${x.own / x.l.length * 100}%"></i></div><small>${x.own} / ${x.l.length} cartes possédées</small></div></button>`).join('') || '<p class="muted">Aucune donnée : lance <code>python tools/build_characters.py</code>.</p>'}</div>`;
}
/* ---------- formulaires d'ajout ---------- */
const opts = a => a.map(x => `<option>${x}</option>`).join('');
function addCard() {
  modal(`<h2>Ajouter une carte</h2><p class="muted">Numéro de la carte (ex. <b>1034901</b>) : sert à retrouver son image</p>
  <form id="f"><label>Numéro de carte</label><input name="id" type="number" required><label>Nom</label><input name="name" required>
  <label>Titre (facultatif)</label><input name="title"><label>Rareté</label><select name="rar">${opts(RAR)}</select><label>Type</label><select name="type">${opts(TYPES)}</select>
  <div class="actions"><button type="button" class="btn ghost" data-a="x">Annuler</button><button class="btn">Ajouter</button></div></form>`);
  $('#md').onclick = x => { if (x.target.dataset.a === 'x') close(); };
  $('#f').onsubmit = e => { e.preventDefault(); const d = Object.fromEntries(new FormData(e.target)); d.id = +d.id;
    if (st.cards.some(c => c.id === d.id)) return alert('Cette carte existe déjà.');
    d.custom = true; DB.put('customCards', d); st.cards.unshift(d); st.cf.s = 'new'; close(); cdGrid(); };
}
function addEv() {
  modal(`<h2>Ajouter un événement</h2><form id="f"><label>Nom</label><input name="name" required><label>Catégorie</label><select name="cat">${Object.entries(CATS).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select>
  <label>DS au total</label><input name="ds" type="number" min="0" required><label>Numéro d'événement (pour la bannière, facultatif)</label><input name="id" type="number">
  <div class="actions"><button type="button" class="btn ghost" data-a="x">Annuler</button><button class="btn">Ajouter</button></div></form>`);
  $('#md').onclick = x => { if (x.target.dataset.a === 'x') close(); };
  $('#f').onsubmit = e => { e.preventDefault(); const d = Object.fromEntries(new FormData(e.target));
    const n = { key: 'custom-' + Date.now(), cat: d.cat, id: +d.id || 0, name: d.name, ds: +d.ds, custom: true };
    DB.put('customEvents', n); st.events.unshift(n); close(); totals(); evGrid(); };
}

/* ---------- routage & événements globaux ---------- */
function route() {
  const r = location.hash.replace('#/', '') || 'home', v = $('#view');
  document.querySelectorAll('nav a').forEach(a => a.classList.toggle('on', a.dataset.r === r));
  v.className = ''; void v.offsetWidth; v.className = 'view';
  if (r === 'events') { v.innerHTML = eventsView(); evGrid(); }
  else if (r === 'cartes') { v.innerHTML = cardsView(); cdGrid(); }
  else if (r === 'categories') v.innerHTML = categoriesView();
  else { v.innerHTML = home(); v.querySelectorAll('[data-count]').forEach(b => count(b, +b.dataset.count)); grow(v); }
  scrollTo(0, 0);
}
document.addEventListener('click', async e => {
  const t = e.target, a = t.closest('[data-a]')?.dataset.a;
  if (t.closest('.ev')) return openEv(t.closest('.ev').dataset.k);
  const own = t.closest('[data-own]'), info = t.closest('[data-info]'), kat = t.closest('[data-cati]');
  if (own) return toggleOwn(+own.dataset.own);
  if (info) return openCard(+info.dataset.info);
  if (kat) return goCards({ c: kat.dataset.cati });
  if (a === 'more') { st.cf.n = (st.cf.n || 60) + 60; return cdGrid(); }
  if (a === 'reset') return goCards({});
  if (t.dataset.cat) { st.ef.cat = t.dataset.cat; document.querySelectorAll('.chip').forEach(c => c.classList.toggle('on', c === t)); return evGrid(); }
  if (a === 'addev') addEv(); if (a === 'addcard') addCard();
  if (a === 'import') $('#file').click();
  if (a === 'export') { const d = await DB.dump(), l = document.createElement('a');
    l.href = URL.createObjectURL(new Blob([JSON.stringify(d, null, 1)], { type: 'application/json' }));
    l.download = 'dokkan-tracker-sauvegarde.json'; l.click(); }
});
document.addEventListener('input', e => {
  const i = e.target.id;
  if (/^c[qrtoclse]$/.test(i)) st.cf.n = 60;
  if (i === 'eq') { st.ef.q = e.target.value; evGrid(); }
  if (i === 'cq') { st.cf.q = e.target.value; cdGrid(); }
  if (i === 'cr') { st.cf.r = e.target.value; cdGrid(); }
  if (i === 'ct') { st.cf.t = e.target.value; cdGrid(); }
  if (i === 'cc') { st.cf.c = e.target.value; cdGrid(); }
  if (i === 'cl') { st.cf.l = e.target.value; cdGrid(); }
  if (i === 'cs') { st.cf.s = e.target.value; cdGrid(); }
  if (i === 'ce') { st.cf.eza = e.target.checked; cdGrid(); }
  if (i === 'kq') { const q = plain(e.target.value); document.querySelectorAll('.cat').forEach(k => k.hidden = !k.dataset.q.includes(q)); }
  if (i === 'co') { st.cf.own = e.target.checked; cdGrid(); }
});
$('#file').onchange = async e => {
  try { await DB.restore(JSON.parse(await e.target.files[0].text())); location.reload(); }
  catch (err) { alert('Import impossible : ' + err.message); }
};

(async function init() {
  try {
    // Ouvert en double-cliquant (file://), le navigateur interdit fetch : on charge alors la copie data/offline.js
    if (location.protocol === 'file:') await new Promise((ok, ko) => document.head.append(Object.assign(document.createElement('script'), { src: 'data/offline.js', onload: ok, onerror: ko })));
    const load = n => window.OFFLINE ? Promise.resolve(window.OFFLINE[n]) : fetch(`data/${n}.json`).then(r => r.json());
    const [c, e] = await Promise.all(['cards', 'events'].map(load));
    const [cc, ce, ow, cl] = await Promise.all(['customCards', 'customEvents', 'owned', 'cleared'].map(s => DB.all(s)));
    const d = await load('characters').catch(() => null) || { cats: [], links: [], cards: [] };
    st.cats = d.cats; st.links = d.links;
    const more = new Map(d.cards.map(x => [x.id, x])), known = [...cc, ...c];          // cards.json garde la priorité sur les noms
    const ids = new Set(known.map(x => x.id));
    if (d.cards[0]) wikiLocal = await new Promise(ok => Object.assign(new Image(), { onload: () => ok(true), onerror: () => ok(false), src: `assets/wiki/${d.cards[0].id - 1}.png` }));
    st.cards = [...known.map(x => ({ ...more.get(x.id), ...x })), ...d.cards.filter(x => !ids.has(x.id))]; st.events = [...ce, ...e];
    st.owned = new Set(ow.map(x => x.id)); cl.forEach(x => st.cleared[x.id] = x.got);
    totals(); addEventListener('hashchange', route); route();
  } catch (err) {
    $('#view').innerHTML = '<h1>Oups</h1><p class="muted">Les données n\'ont pas pu être chargées. Vérifie que le dossier <code>data</code> est bien à côté de index.html, puis recharge la page.</p>';
  }
})();
})();
