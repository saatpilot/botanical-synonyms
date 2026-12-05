import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { buildPickItems, nameFromPosition, plainName } from "../src/core.js";

const genera = new Set(readFileSync(new URL("../data/genera.txt", import.meta.url), "utf8").split("\n").filter(Boolean));

test("plainName strips the author", () => {
  assert.equal(plainName("Nepeta cataria L."), "Nepeta cataria");
  assert.equal(plainName("Brassica oleracea var. capitata (L.) Alef."), "Brassica oleracea var. capitata");
  assert.equal(plainName("Mentha × piperita L."), "Mentha × piperita");
});

test("name at cursor", () => {
  const lines = ["Wir säen Nepeta cataria L. aus."];
  const hit = nameFromPosition(lines, { line: 0, character: 12 }, { line: 0, character: 12 }, genera);
  assert.equal(hit.name, "Nepeta cataria");
  assert.deepEqual(hit.range, { line: 0, start: 9, end: 26 });
  assert.equal(nameFromPosition(lines, { line: 0, character: 1 }, { line: 0, character: 1 }, genera), null);
});

test("selection wins over detection", () => {
  const lines = ["foo Solanum lycopersicum bar"];
  const hit = nameFromPosition(lines, { line: 0, character: 4 }, { line: 0, character: 24 }, genera);
  assert.equal(hit.name, "Solanum lycopersicum");
  assert.deepEqual(hit.range, { line: 0, start: 4, end: 24 });
});

test("pick items: accepted, synonyms, english names, links", () => {
  const record = {
    found: true, acceptedName: "Nepeta cataria L.", acceptedStatus: "accepted", family: "Lamiaceae",
    synonyms: [{ name: "Calamintha cataria", label: "Calamintha cataria Moench", kind: "heterotypic" }],
    englishNames: ["catnip"], links: [{ source: "COL", url: "https://www.catalogueoflife.org/data/taxon/X" }],
  };
  const items = buildPickItems(record, { lang: "en" });
  const replace = items.filter((i) => i.action === "replace");
  assert.deepEqual(replace.map((i) => i.value), ["Nepeta cataria", "Calamintha cataria"]);
  assert.equal(items.filter((i) => i.action === "copy")[0].value, "catnip");
  assert.ok(items.some((i) => i.value === "https://www.saatpilot.de"));
  const withAuthor = buildPickItems(record, { includeAuthor: true }).filter((i) => i.action === "replace");
  assert.equal(withAuthor[0].value, "Nepeta cataria L.");
});
