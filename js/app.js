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
const CATS = { story: 'Histoire', bonus: 'Bonus', growth: 'Croissance', challenge: 'Défi', 'z-battles': 'Z-Battles', custom: 'Perso' };
const RAR = ['LR', 'UR', 'SSR', 'SR'], TYPES = ['AGL', 'TEQ', 'INT', 'STR', 'PHY'];

const st = { cards: [], events: [], owned: new Set(), cleared: {}, ef: { cat: 'all', q: '' }, cf: { q: '', r: 'all', t: 'all', own: false } };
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
function modal(html) { $('#md').innerHTML = html; $('#ov').classList.add('open'); }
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
  <div class="banner" data-label="${CATS[e.cat]}">${e.id ? `<img loading="lazy" alt="" src="${img.ev(e)}" onerror="this.remove()">` : ''}<span class="ds">${e.ds} DS</span></div>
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
  modal(`<div class="banner big" data-label="${CATS[e.cat]}">${e.id ? `<img alt="" src="${img.ev(e)}" onerror="this.remove()">` : ''}</div>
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
const cdCard = (c, i) => `<button class="card cd ${st.owned.has(c.id) ? 'owned' : ''}" data-id="${c.id}" style="--i:${i}">
  <div class="thumb" data-label="${esc(c.name)}"><img loading="lazy" alt="" src="${img.card(c.id)}" onerror="this.style.opacity=0;this.parentNode.classList.add('miss')"><img class="rar" alt="${c.rar}" src="${img.rar(c.rar)}"><span class="tick">✓</span><span class="info" data-info="${c.id}" title="Voir l'artwork">⤢</span></div>
  <div class="meta"><h3>${esc(c.name)}</h3><small>${esc(c.title)}</small><br><span class="t ${c.type}">${c.type}</span></div></button>`;
function cardsView() {
  const o = (a, cur) => a.map(x => `<option ${x === cur ? 'selected' : ''}>${x}</option>`).join('');
  return `<h1>Cartes</h1><p class="muted">Clique sur une carte pour la marquer comme possédée.</p>
  <div class="tools"><input type="search" id="cq" placeholder="Rechercher une carte…" value="${esc(st.cf.q)}">
  <select id="cr"><option value="all">Toutes raretés</option>${o(RAR, st.cf.r)}</select>
  <select id="ct"><option value="all">Tous types</option>${o(TYPES, st.cf.t)}</select>
  <label><input type="checkbox" id="co" ${st.cf.own ? 'checked' : ''}> Possédées</label>
  <button class="btn" data-a="addcard">+ Ajouter</button><span class="count" id="ccount"></span></div><div class="grid cards" id="cgrid"></div>`;
}
function cdGrid() {
  const f = st.cf, q = f.q.toLowerCase();
  const l = st.cards.filter(c => (f.r === 'all' || c.rar === f.r) && (f.t === 'all' || c.type === f.t) && (!f.own || st.owned.has(c.id)) && (c.name + ' ' + c.title).toLowerCase().includes(q));
  const n = f.n || 120;
  $('#cgrid').innerHTML = l.length ? l.slice(0, n).map(cdCard).join('') + (l.length > n ? `<button class="btn ghost more" data-a="more">Afficher plus (${l.length - n})</button>` : '') : '<p class="muted">Aucune carte.</p>';
  cardCount();
}
const cardCount = () => { const c = $('#ccount'); if (c) c.textContent = `${st.owned.size} / ${st.cards.length} possédées`; };

function toggleOwn(id) {
  const on = !st.owned.has(id);
  on ? (st.owned.add(id), DB.put('owned', { id })) : (st.owned.delete(id), DB.del('owned', id));
  return on;
}
function openCard(id) {
  const c = st.cards.find(x => x.id === id), a = id - 1;
  modal(`<div class="art"><img alt="" src="${img.art(id)}" onerror="this.onerror=null;this.src='${img.card(id)}'"></div>
  <h2>${esc(c.name)}</h2><p class="muted">${esc(c.title)} · ${c.rar} ${c.type}</p>
  <div class="actions"><button class="btn ghost" data-a="x">Fermer</button><button class="btn" data-a="own">${st.owned.has(id) ? 'Retirer de ma box' : 'Je la possède'}</button></div>`);
  $('#md').onclick = x => { const k = x.target.dataset.a; if (k === 'x') close(); if (k === 'own') { toggleOwn(id); close(); cdGrid(); } };
}
/* ---------- formulaires d'ajout ---------- */
const opts = a => a.map(x => `<option>${x}</option>`).join('');
function addCard() {
  modal(`<h2>Ajouter une carte</h2><p class="muted">Numéro de la carte (ex. <b>1034901</b>) : sert à retrouver son image dans assets/cards/</p>
  <form id="f"><label>Numéro de carte</label><input name="id" type="number" required><label>Nom</label><input name="name" required>
  <label>Titre (facultatif)</label><input name="title"><label>Rareté</label><select name="rar">${opts(RAR)}</select><label>Type</label><select name="type">${opts(TYPES)}</select>
  <div class="actions"><button type="button" class="btn ghost" data-a="x">Annuler</button><button class="btn">Ajouter</button></div></form>`);
  $('#md').onclick = x => x.target.dataset.a === 'x' && close();
  $('#f').onsubmit = e => { e.preventDefault(); const d = Object.fromEntries(new FormData(e.target)); d.id = +d.id;
    if (st.cards.some(c => c.id === d.id)) return alert('Cette carte existe déjà.');
    d.custom = true; DB.put('customCards', d); st.cards.unshift(d); close(); cdGrid(); };
}
function addEv() {
  modal(`<h2>Ajouter un événement</h2><form id="f"><label>Nom</label><input name="name" required><label>Catégorie</label><select name="cat">${Object.entries(CATS).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select>
  <label>DS au total</label><input name="ds" type="number" min="0" required><label>Numéro d'événement (pour la bannière, facultatif)</label><input name="id" type="number">
  <div class="actions"><button type="button" class="btn ghost" data-a="x">Annuler</button><button class="btn">Ajouter</button></div></form>`);
  $('#md').onclick = x => x.target.dataset.a === 'x' && close();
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
  else { v.innerHTML = home(); v.querySelectorAll('[data-count]').forEach(b => count(b, +b.dataset.count)); grow(v); }
  scrollTo(0, 0);
}
document.addEventListener('click', async e => {
  const t = e.target, a = t.closest('[data-a]')?.dataset.a;
  if (t.closest('.ev')) return openEv(t.closest('.ev').dataset.k);
  if (t.dataset.info) return openCard(+t.dataset.info);
  if (a === 'more') { st.cf.n = (st.cf.n || 120) + 120; return cdGrid(); }
  const cd = t.closest('.cd');
  if (cd) { cd.classList.toggle('owned', toggleOwn(+cd.dataset.id)); return cardCount(); }
  if (t.dataset.cat) { st.ef.cat = t.dataset.cat; document.querySelectorAll('.chip').forEach(c => c.classList.toggle('on', c === t)); return evGrid(); }
  if (a === 'addev') addEv(); if (a === 'addcard') addCard();
  if (a === 'import') $('#file').click();
  if (a === 'export') { const d = await DB.dump(), l = document.createElement('a');
    l.href = URL.createObjectURL(new Blob([JSON.stringify(d, null, 1)], { type: 'application/json' }));
    l.download = 'dokkan-tracker-sauvegarde.json'; l.click(); }
});
document.addEventListener('input', e => {
  const i = e.target.id;
  if (/^c[qrto]$/.test(i)) st.cf.n = 120;
  if (i === 'eq') { st.ef.q = e.target.value; evGrid(); }
  if (i === 'cq') { st.cf.q = e.target.value; cdGrid(); }
  if (i === 'cr') { st.cf.r = e.target.value; cdGrid(); }
  if (i === 'ct') { st.cf.t = e.target.value; cdGrid(); }
  if (i === 'co') { st.cf.own = e.target.checked; cdGrid(); }
});
$('#file').onchange = async e => {
  try { await DB.restore(JSON.parse(await e.target.files[0].text())); location.reload(); }
  catch (err) { alert('Import impossible : ' + err.message); }
};

(async function init() {
  try {
    const [c, e] = await Promise.all(['data/cards.json', 'data/events.json'].map(u => fetch(u).then(r => r.json())));
    const [cc, ce, ow, cl] = await Promise.all(['customCards', 'customEvents', 'owned', 'cleared'].map(s => DB.all(s)));
    st.cards = [...cc, ...c]; st.events = [...ce, ...e];
    st.owned = new Set(ow.map(x => x.id)); cl.forEach(x => st.cleared[x.id] = x.got);
    totals(); addEventListener('hashchange', route); route();
  } catch (err) {
    $('#view').innerHTML = '<h1>Oups</h1><p class="muted">Les données n\'ont pas pu être chargées. Ouvre le site via un serveur (GitHub Pages ou <code>python -m http.server</code>), pas en double-cliquant sur index.html.</p>';
  }
})();
})();
