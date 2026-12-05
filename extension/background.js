if (typeof importScripts === "function") {
  importScripts("settings.js", "api.js");
}

const ext = globalThis.browser ?? globalThis.chrome;
const api = globalThis.SaatPilotApi;

let chain = Promise.resolve();

function enqueue(work) {
  const run = chain.then(work, work);
  chain = run.then(
    () => undefined,
    () => undefined
  );
  return run;
}

async function readCache(name) {
  const key = api.cacheKeyFor(name);
  if (!key) return null;
  const stored = await ext.storage.local.get(key);
  const entry = stored[key];
  if (!api.isCacheFresh(entry, Date.now())) return null;
  return entry.record;
}

async function writeCache(name, record) {
  const key = api.cacheKeyFor(name);
  if (!key) return;
  const indexData = await ext.storage.local.get("taxonIndex");
  const index = Array.isArray(indexData.taxonIndex) ? indexData.taxonIndex.filter((item) => item.key !== key) : [];
  index.push({ key, fetchedAt: Date.now() });
  const pruned = api.pruneIndex(index);
  const payload = { taxonIndex: pruned.kept };
  payload[key] = { fetchedAt: Date.now(), record };
  await ext.storage.local.set(payload);
  if (pruned.overflow.length) {
    await ext.storage.local.remove(pruned.overflow.map((item) => item.key));
  }
}

async function lookupCached(name) {
  const cached = await readCache(name);
  if (cached) return cached;
  const record = await api.lookupTaxon(name);
  if (record && (record.found || record.query)) {
    await writeCache(name, record);
  }
  return record;
}

ext.runtime.onMessage.addListener((message, _sender, sendResponse) => {
  if (!message || message.type !== "lookup") return undefined;
  enqueue(() => lookupCached(message.name))
    .then((record) => sendResponse({ ok: true, record }))
    .catch(() => sendResponse({ ok: false, error: "network" }));
  return true;
});
