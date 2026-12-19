/* Couche base de données : IndexedDB (persistante dans le navigateur).
   owned        : cartes possédées            { id }
   cleared      : DS récupérées par événement { id: clé d'événement, got }
   customCards  : cartes ajoutées à la main
   customEvents : événements ajoutés à la main */
const DB = (() => {
  const STORES = { owned: 'id', cleared: 'id', customCards: 'id', customEvents: 'key', teams: 'id' };
  let conn;
  const open = () => conn ||= new Promise((ok, ko) => {
    const r = indexedDB.open('dokkan-tracker', 2);
    r.onupgradeneeded = () => Object.entries(STORES).forEach(([s, k]) => {
      if (!r.result.objectStoreNames.contains(s)) r.result.createObjectStore(s, { keyPath: k });
    });
    r.onsuccess = () => ok(r.result);
    r.onerror = () => ko(r.error);
  });
  const run = async (store, mode, fn) => {
    const db = await open();
    return new Promise((ok, ko) => {
      const t = db.transaction(store, mode), req = fn(t.objectStore(store));
      t.oncomplete = () => ok(req && req.result);
      t.onerror = () => ko(t.error);
    });
  };
  return {
    all: s => run(s, 'readonly', o => o.getAll()),
    put: (s, v) => run(s, 'readwrite', o => o.put(v)),
    del: (s, k) => run(s, 'readwrite', o => o.delete(k)),
    async dump() {
      const out = {};
      for (const s of Object.keys(STORES)) out[s] = await this.all(s);
      return { app: 'dokkan-tracker', version: 1, exportedAt: new Date().toISOString(), data: out };
    },
    async restore(json) {
      if (json.app !== 'dokkan-tracker') throw new Error('Fichier invalide');
      for (const s of Object.keys(STORES)) {
        await run(s, 'readwrite', o => o.clear());
        for (const v of json.data[s] || []) await this.put(s, v);
      }
    }
  };
})();
