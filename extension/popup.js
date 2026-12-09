const ext = globalThis.browser ?? globalThis.chrome;
const i18n = globalThis.SaatPilotI18n;
const settingsApi = globalThis.SaatPilotSettings;

let settings = settingsApi.DEFAULT_SETTINGS;
let hostname = "";

function text(id, value) {
  document.getElementById(id).textContent = value;
}

function render() {
  const lang = settings.language;
  document.documentElement.lang = lang;
  const api = ext.i18n;
  const localizedName = api && typeof api.getMessage === "function" ? api.getMessage("extName") : "";
  document.title = localizedName || "SaatPilot botanical synonyms";
  text("title", i18n.t(lang, "popupTitle"));
  text("blurb", i18n.t(lang, "popupBlurb"));
  text("highlight-label", i18n.t(lang, "highlight"));
  text("highlight-state", i18n.t(lang, settings.highlightEnabled ? "highlightOn" : "highlightOff"));
  document.getElementById("highlight").checked = Boolean(settings.highlightEnabled);
  text("options", i18n.t(lang, "openOptions"));
  const site = document.getElementById("site");
  const unavailable = document.getElementById("unavailable");
  if (!hostname) {
    site.hidden = true;
    unavailable.hidden = false;
    text("unavailable", i18n.t(lang, "siteUnavailable"));
    return;
  }
  unavailable.hidden = true;
  site.hidden = false;
  text("site-label", i18n.t(lang, "thisSite"));
  text("hostname", hostname);
  const disabled = settingsApi.siteDisabled(settings, hostname);
  text("site-toggle", i18n.t(lang, disabled ? "enableSite" : "disableSite"));
}

async function persist(next) {
  settings = settingsApi.normalizeSettings(next);
  await ext.storage.local.set({ settings });
  render();
}

async function init() {
  const stored = await ext.storage.local.get("settings");
  const raw = stored.settings && typeof stored.settings === "object" ? { ...stored.settings } : {};
  if (!raw.language) {
    const ui = ext.i18n && typeof ext.i18n.getUILanguage === "function" ? ext.i18n.getUILanguage() : "en";
    raw.language = settingsApi.preferredLanguage(ui);
  }
  settings = settingsApi.normalizeSettings(raw);
  try {
    const [tab] = await ext.tabs.query({ active: true, currentWindow: true });
    if (tab && tab.id != null) {
      const status = await ext.tabs.sendMessage(tab.id, { type: "site-status" });
      hostname = status && status.hostname ? status.hostname : "";
    }
  } catch (error) {
    hostname = "";
  }
  render();
  document.getElementById("highlight").addEventListener("change", (event) => {
    persist({ ...settings, highlightEnabled: event.target.checked });
  });
  document.getElementById("site-toggle").addEventListener("click", () => {
    const sites = new Set(settings.disabledSites);
    if (sites.has(hostname)) sites.delete(hostname);
    else sites.add(hostname);
    persist({ ...settings, disabledSites: [...sites] });
  });
  document.getElementById("options").addEventListener("click", () => {
    ext.runtime.openOptionsPage();
  });
}

init();
