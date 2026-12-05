const ext = globalThis.browser ?? globalThis.chrome;
const detect = globalThis.SaatPilotDetect;
const settingsApi = globalThis.SaatPilotSettings;
const i18n = globalThis.SaatPilotI18n;

let settings = settingsApi.DEFAULT_SETTINGS;
let genera = detect.loadGenusSet(globalThis.SAATPILOT_GENERA);
globalThis.SAATPILOT_GENERA = undefined;

let highlighter = null;
let running = false;
let requestSerial = 0;
let current = null;
let host = null;
let ignoreScrollUntil = 0;

function enabledNow() {
  return Boolean(settings.highlightEnabled) && !settingsApi.siteDisabled(settings, location.hostname) && genera.size > 0;
}

function shadow() {
  return host && host.shadowRoot;
}

function ensureHost() {
  if (host && host.isConnected) return host;
  host = document.createElement("div");
  host.id = "saatpilot-root";
  host.dataset.saatpilotSkip = "true";
  host.style.cssText = "all:initial;position:fixed;z-index:2147483646;margin:0;padding:0;border:0;width:320px;display:none;";
  (document.documentElement || document.body).appendChild(host);
  host.attachShadow({ mode: "open" });
  return host;
}

function placeHost(anchor) {
  const rect = anchor.getBoundingClientRect();
  const margin = 8;
  const width = Math.min(320, Math.max(220, window.innerWidth - margin * 2));
  host.style.width = width + "px";
  host.style.display = "block";
  const height = host.getBoundingClientRect().height || 220;
  let left = rect.left;
  if (left + width > window.innerWidth - margin) left = window.innerWidth - width - margin;
  if (left < margin) left = margin;
  let top = rect.bottom + 6;
  if (top + height > window.innerHeight - margin && rect.top - height - 6 > margin) {
    top = Math.max(margin, rect.top - height - 6);
  }
  host.style.left = Math.round(left) + "px";
  host.style.top = Math.round(top) + "px";
}

function h(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = text;
  return node;
}

function leafIcon() {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("width", "16");
  svg.setAttribute("height", "16");
  svg.setAttribute("aria-hidden", "true");
  const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("fill", "#1f6b45");
  path.setAttribute("d", "M12 2c.2 4.2 1.2 7.2 3.2 9.2C17.4 13.4 20 14.2 22 14.4 21.6 18.8 18 22 12.2 22 7.2 22 4 18.6 4 13.4 4 8.2 7.2 3.6 12 2z");
  svg.appendChild(path);
  return svg;
}

const POPOVER_CSS = `
:host { all: initial; }
* { box-sizing: border-box; }
.card {
  font-family: "Segoe UI", "Helvetica Neue", sans-serif;
  color: #1c2b24;
  background: #fbfaf4;
  border: 1px solid #d5e3d6;
  border-radius: 12px;
  box-shadow: 0 10px 28px rgba(20, 48, 34, 0.18);
  width: 100%;
  overflow: hidden;
}
.top {
  display: flex;
  gap: 8px;
  align-items: flex-start;
  padding: 10px 10px 8px 12px;
  background: #f3f6ee;
  border-bottom: 1px solid #e1ebe3;
}
.titles { flex: 1; min-width: 0; }
.kicker {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #1f6b45;
  font-size: 11px;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  margin-bottom: 2px;
}
.sciname, .accepted em, .syn em {
  font-family: Georgia, "Iowan Old Style", Palatino, serif;
  font-style: italic;
  font-weight: 500;
}
.sciname { font-size: 16px; line-height: 1.3; color: #143d2b; word-wrap: break-word; }
.close {
  border: 0;
  background: transparent;
  color: #3d5348;
  font-size: 18px;
  line-height: 1;
  cursor: pointer;
  padding: 0 2px;
}
.meta { padding: 8px 12px 0; font-size: 13px; line-height: 1.4; }
.meta p { margin: 0 0 6px; }
.accepted { color: #143d2b; }
.family, .status { color: #3d5348; font-size: 12px; }
.modes { display: flex; gap: 4px; padding: 8px 12px; }
.modes button {
  flex: 1;
  border: 1px solid #c9dccd;
  background: #fff;
  color: #1c2b24;
  border-radius: 999px;
  font: inherit;
  font-size: 12px;
  padding: 4px 6px;
  cursor: pointer;
}
.modes button[aria-pressed="true"] {
  background: #1f6b45;
  border-color: #1f6b45;
  color: #f7f4ea;
}
.body { max-height: 240px; overflow: auto; padding: 0 12px 8px; }
.syns { list-style: none; margin: 0; padding: 0; }
.syn { display: flex; gap: 6px; align-items: baseline; padding: 3px 0; border-top: 1px solid #e7eee8; font-size: 13.5px; }
.mark { color: #1f6b45; font-size: 12px; }
.tag { color: #6a5640; font-size: 11px; }
.names { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 4px; }
.names li {
  background: #e7f2ea;
  border-radius: 999px;
  padding: 2px 8px;
  font-size: 13px;
}
.empty, .note { color: #3d5348; font-size: 13px; margin: 4px 0 8px; }
.section-title { margin: 4px 0; font-size: 11px; letter-spacing: 0.04em; text-transform: uppercase; color: #1f6b45; }
.foot {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 12px;
  padding: 8px 12px 10px;
  border-top: 1px solid #e1ebe3;
  background: #f7f6f1;
}
.foot a { color: #1f6b45; font-size: 12px; }
`;

function render(state) {
  ensureHost();
  const root = shadow();
  root.replaceChildren();
  const style = document.createElement("style");
  style.textContent = POPOVER_CSS;
  const card = h("div", "card");
  const lang = settings.language;
  const top = h("div", "top");
  const titles = h("div", "titles");
  const kicker = h("div", "kicker");
  kicker.append(leafIcon(), document.createTextNode("SaatPilot"));
  const headline = state.displayName || state.lookupName || "";
  titles.append(kicker, h("div", "sciname", headline));
  const close = h("button", "close", "×");
  close.type = "button";
  close.setAttribute("aria-label", i18n.t(lang, "close"));
  close.addEventListener("click", (event) => {
    event.preventDefault();
    event.stopPropagation();
    hidePopover();
  });
  top.append(titles, close);
  card.append(top);

  if (state.loading) {
    card.append(h("p", "note", i18n.t(lang, "loading")));
  } else if (state.error) {
    card.append(h("p", "note", i18n.t(lang, "networkError")));
  } else if (!state.record || !state.record.found) {
    card.append(h("p", "note", i18n.t(lang, "notFound")));
  } else {
    card.append(metaBlock(state.record, lang), modeBar(state.record, lang), bodyBlock(state.record, lang), footBlock(state.record, lang));
  }

  root.append(style, card);
  if (state.anchor) placeHost(state.anchor);
  ignoreScrollUntil = Date.now() + 350;
  close.focus({ preventScroll: true });
}

function metaBlock(record, lang) {
  const meta = h("div", "meta");
  const synonym = String(record.matchedStatus || "").includes("synonym");
  const line = h("p", "accepted");
  line.append(document.createTextNode((synonym ? i18n.t(lang, "synonymOf") : i18n.t(lang, "acceptedName")) + " "));
  line.append(h("em", null, record.acceptedName));
  meta.append(line);
  const bits = [i18n.t(lang, "statusLabel") + ": " + i18n.statusText(lang, record.acceptedStatus || "accepted")];
  if (record.family) bits.push(i18n.t(lang, "family") + ": " + record.family);
  meta.append(h("p", "status", bits.join(" · ")));
  return meta;
}

function modeBar(record, lang) {
  const bar = h("div", "modes");
  bar.setAttribute("role", "group");
  const modes = [
    ["synonyms", i18n.t(lang, "countSynonyms", { count: (record.synonyms || []).length })],
    ["vernacular", i18n.t(lang, "countNames", { count: (record.englishNames || []).length })],
    ["both", i18n.t(lang, "both")],
  ];
  for (const [mode, label] of modes) {
    const button = h("button", null, label);
    button.type = "button";
    button.setAttribute("aria-pressed", settings.displayMode === mode ? "true" : "false");
    button.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      chooseMode(mode);
    });
    bar.append(button);
  }
  return bar;
}

function bodyBlock(record, lang) {
  const body = h("div", "body");
  const mode = settings.displayMode;
  if (mode === "synonyms" || mode === "both") body.append(synonymList(record, lang));
  if (mode === "vernacular" || mode === "both") body.append(nameList(record, lang));
  return body;
}

function synonymList(record, lang) {
  const wrap = h("div");
  if (settings.displayMode === "both") wrap.append(h("p", "section-title", i18n.t(lang, "synonyms")));
  const synonyms = record.synonyms || [];
  if (!synonyms.length) {
    wrap.append(h("p", "empty", i18n.t(lang, "noSynonyms")));
    return wrap;
  }
  const list = h("ul", "syns");
  for (const item of synonyms) {
    const row = h("li", "syn");
    if (item.kind === "homotypic") {
      const mark = h("span", "mark", "≡");
      mark.title = i18n.t(lang, "homotypicTitle");
      row.append(mark);
    }
    row.append(h("em", null, item.name));
    if (item.authorship) row.append(document.createTextNode(" " + item.authorship));
    if (item.status && item.status !== "synonym") {
      row.append(h("span", "tag", i18n.statusText(lang, item.status)));
    }
    list.append(row);
  }
  wrap.append(list);
  return wrap;
}

function nameList(record, lang) {
  const wrap = h("div");
  if (settings.displayMode === "both") wrap.append(h("p", "section-title", i18n.t(lang, "englishNames")));
  const names = record.englishNames || [];
  if (!names.length) {
    wrap.append(h("p", "empty", i18n.t(lang, "noEnglish")));
    return wrap;
  }
  const list = h("ul", "names");
  for (const name of names) list.append(h("li", null, name));
  wrap.append(list);
  return wrap;
}

function footBlock(record, lang) {
  const foot = h("div", "foot");
  for (const link of record.links || []) {
    const anchor = h("a", null, link.source === "GBIF" ? i18n.t(lang, "sourceGbif") : i18n.t(lang, "sourceCol"));
    anchor.href = link.url;
    anchor.target = "_blank";
    anchor.rel = "noreferrer noopener";
    foot.append(anchor);
  }
  return foot;
}

function hidePopover() {
  current = null;
  requestSerial += 1;
  if (host) host.style.display = "none";
}

async function chooseMode(mode) {
  settings = { ...settings, displayMode: mode };
  try {
    await ext.storage.local.set({ settings });
  } catch (error) {
    // The popover still switches for this click if storage is unavailable.
  }
  if (current) render({ ...current, anchor: current.anchor });
}

async function openPopover(span) {
  const lookupName = span.dataset.saatpilotName || "";
  const displayName = span.dataset.saatpilotDisplay || lookupName;
  const serial = ++requestSerial;
  current = { anchor: span, displayName, lookupName, loading: true };
  render(current);
  let response;
  try {
    response = await ext.runtime.sendMessage({ type: "lookup", name: lookupName });
  } catch (error) {
    response = { ok: false, error: "network" };
  }
  if (serial !== requestSerial) return;
  if (!response || !response.ok) {
    current = { anchor: span, displayName, lookupName, error: "network" };
  } else {
    current = { anchor: span, displayName, lookupName, record: response.record };
  }
  render(current);
}

function onClick(event) {
  const span = event.target && event.target.closest ? event.target.closest("span.saatpilot-taxon") : null;
  if (span) {
    event.preventDefault();
    event.stopPropagation();
    openPopover(span);
    return;
  }
  if (host && host.style.display !== "none" && event.target !== host) hidePopover();
}

function onKeydown(event) {
  if (event.key === "Escape") {
    hidePopover();
    return;
  }
  const span = event.target && event.target.closest ? event.target.closest("span.saatpilot-taxon") : null;
  if (!span) return;
  if (event.key === "Enter" || event.key === " ") {
    event.preventDefault();
    openPopover(span);
  }
}

function applyRunningState() {
  if (!highlighter) return;
  if (enabledNow() && !running) {
    highlighter.start();
    running = true;
  } else if (!enabledNow() && running) {
    highlighter.stop();
    running = false;
    hidePopover();
  }
}

async function init() {
  if (!document.body || !genera.size || !ext?.storage?.local) return;
  const stored = await ext.storage.local.get("settings");
  settings = settingsApi.normalizeSettings(stored.settings);
  highlighter = detect.createHighlighter(document.body, () => genera, enabledNow);
  applyRunningState();
  document.addEventListener("click", onClick, true);
  document.addEventListener("keydown", onKeydown, true);
  window.addEventListener(
    "scroll",
    (event) => {
      if (Date.now() < ignoreScrollUntil) return;
      if (host && (event.target === host || (event.target && host.contains(event.target)))) return;
      hidePopover();
    },
    true
  );
  window.addEventListener("resize", hidePopover);
  ext.storage.onChanged.addListener((changes, area) => {
    if (area !== "local" || !changes.settings) return;
    settings = settingsApi.normalizeSettings(changes.settings.newValue);
    applyRunningState();
    if (current && current.record) render(current);
  });
  ext.runtime.onMessage.addListener((message, _sender, sendResponse) => {
    if (!message || message.type !== "site-status") return undefined;
    sendResponse({
      hostname: location.hostname,
      disabled: settingsApi.siteDisabled(settings, location.hostname),
      highlightEnabled: Boolean(settings.highlightEnabled),
      language: settings.language,
    });
    return undefined;
  });
}

init();
