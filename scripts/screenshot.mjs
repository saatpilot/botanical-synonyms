import { spawn } from "node:child_process";
import { mkdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer-core";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const extensionDir = path.join(root, "dist", "chrome");
const shots = path.join(root, "docs", "screenshots");
const chrome = process.env.CHROME || "/usr/bin/google-chrome";

function serve(port) {
  const child = spawn("python3", ["-m", "http.server", String(port), "--bind", "127.0.0.1"], {
    cwd: root,
    stdio: "ignore",
  });
  return child;
}

async function waitForText(page, pattern) {
  await page.waitForFunction(
    (source) => {
      const host = document.getElementById("saatpilot-root");
      const text = host && host.shadowRoot ? host.shadowRoot.textContent : "";
      return new RegExp(source, "i").test(text);
    },
    { timeout: 25000 },
    pattern
  );
}

async function main() {
  mkdirSync(shots, { recursive: true });
  const port = 8765;
  const server = serve(port);
  const browser = await puppeteer.launch({
    executablePath: chrome,
    headless: false,
    enableExtensions: true,
    args: [
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--window-size=1100,820",
      "--no-first-run",
      "--disable-default-apps",
    ],
    defaultViewport: { width: 1100, height: 820 },
  });
  try {
    await browser.installExtension(extensionDir);
    const page = await browser.newPage();
    await page.goto(`http://127.0.0.1:${port}/demo/seed-page.html`, { waitUntil: "networkidle0" });
    await page.waitForSelector("span.saatpilot-taxon", { timeout: 15000 });
    await page.screenshot({ path: path.join(shots, "highlights.png") });

    await page.click("span.saatpilot-taxon");
    await waitForText(page, "Botor tetragonoloba|Dolichos tetragonolobus");
    await page.screenshot({ path: path.join(shots, "popover-synonyms.png") });

    await page.evaluate(() => {
      const rootNode = document.getElementById("saatpilot-root");
      const buttons = [...rootNode.shadowRoot.querySelectorAll(".modes button")];
      const english = buttons.find((button) => /englisch|english/i.test(button.textContent || ""));
      if (!english) {
        throw new Error(buttons.map((button) => button.textContent).join(" | ") || "no mode buttons");
      }
      english.click();
    });
    await waitForText(page, "Winged Bean|Goa Bean|asparagus-pea");
    await page.screenshot({ path: path.join(shots, "popover-english.png") });
  } finally {
    await browser.close();
    server.kill();
  }
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
