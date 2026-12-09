const ext = globalThis.browser ?? globalThis.chrome;
const i18n = globalThis.SaatPilotI18n;
const settingsApi = globalThis.SaatPilotSettings;

let settings = settingsApi.DEFAULT_SETTINGS;
let sites = [];

function text(id, value) {
  document.getElementById(id).textContent = value;
}

function selected(name) {
  const node = document.querySelector(`input[name="${name}"]:checked`);
  return node ? node.value : "";
}

function extensionTitle() {
  const api = ext.i18n;
  const localized = api && typeof api.getMessage === "function" ? api.getMessage("extName") : "";
  return localized || "SaatPilot botanical synonyms";
}

function ensureLanguageRadios() {
  const field = document.getElementById("language-field");
  if (field.dataset.ready === "1") return;
  for (const code of settingsApi.LANGUAGES) {
    const label = document.createElement("label");
    const input = document.createElement("input");
    input.type = "radio";
    input.name = "language";
    input.value = code;
    const span = document.createElement("span");
    span.id = "lang-" + code;
    label.append(input, document.createTextNode(" "), span);
    field.append(label);
  }
  field.dataset.ready = "1";
}

function render() {
  const lang = selected("language") || settings.language;
  document.documentElement.lang = lang;
  document.title = extensionTitle();
  text("title", i18n.t(lang, "optionsTitle"));
  text("intro", i18n.t(lang, "optionsIntro"));
  text("language-label", i18n.t(lang, "language"));
  for (const code of settingsApi.LANGUAGES) {
    text("lang-" + code, i18n.t(lang, settingsApi.LANGUAGE_LABEL_KEYS[code]));
  }
  text("mode-label", i18n.t(lang, "displayMode"));
  text("mode-synonyms", i18n.t(lang, "synonyms"));
  text("mode-vernacular", i18n.t(lang, "englishNames"));
  text("mode-both", i18n.t(lang, "both"));
  text("highlight-label", i18n.t(lang, "highlightEnabled"));
  text("sites-label", i18n.t(lang, "disabledSites"));
  text("sites-help", i18n.t(lang, "disabledSitesHelp"));
  text("add", i18n.t(lang, "addSite"));
  text("sites-empty", i18n.t(lang, "emptySites"));
  text("save", i18n.t(lang, "save"));
  text("saved", i18n.t(lang, "saved"));
  text("host-error", i18n.t(lang, "invalidHost"));
  const list = document.getElementById("sites");
  list.replaceChildren();
  for (const host of sites) {
    const item = document.createElement("li");
    const name = document.createElement("span");
    name.textContent = host;
    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = i18n.t(lang, "remove");
    remove.addEventListener("click", () => {
      sites = sites.filter((entry) => entry !== host);
      render();
    });
    item.append(name, remove);
    list.append(item);
  }
  document.getElementById("sites-empty").hidden = sites.length > 0;
}

function applyToForm() {
  document.querySelector(`input[name="language"][value="${settings.language}"]`).checked = true;
  document.querySelector(`input[name="mode"][value="${settings.displayMode}"]`).checked = true;
  document.getElementById("highlight").checked = Boolean(settings.highlightEnabled);
  sites = [...settings.disabledSites];
  render();
}

function addHost() {
  const input = document.getElementById("host");
  const host = settingsApi.normalizeHost(input.value);
  const error = document.getElementById("host-error");
  if (!host) {
    error.hidden = false;
    return;
  }
  error.hidden = true;
  if (!sites.includes(host)) sites.push(host);
  input.value = "";
  render();
}

async function init() {
  ensureLanguageRadios();
  const stored = await ext.storage.local.get("settings");
  const raw = stored.settings && typeof stored.settings === "object" ? { ...stored.settings } : {};
  if (!raw.language) {
    const ui = ext.i18n && typeof ext.i18n.getUILanguage === "function" ? ext.i18n.getUILanguage() : "en";
    raw.language = settingsApi.preferredLanguage(ui);
  }
  settings = settingsApi.normalizeSettings(raw);
  applyToForm();
  document.querySelectorAll('input[name="language"]').forEach((input) => {
    input.addEventListener("change", render);
  });
  document.getElementById("add").addEventListener("click", addHost);
  document.getElementById("host").addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      event.preventDefault();
      addHost();
    }
  });
  document.getElementById("form").addEventListener("submit", async (event) => {
    event.preventDefault();
    settings = settingsApi.normalizeSettings({
      language: selected("language"),
      displayMode: selected("mode"),
      highlightEnabled: document.getElementById("highlight").checked,
      disabledSites: sites,
    });
    sites = [...settings.disabledSites];
    await ext.storage.local.set({ settings });
    const saved = document.getElementById("saved");
    saved.hidden = false;
    render();
    setTimeout(() => {
      saved.hidden = true;
    }, 1800);
  });
}

init();
