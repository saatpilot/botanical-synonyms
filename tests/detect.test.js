const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { parseHTML } = require("linkedom");
const { findPlantNames, highlightAll, clearHighlights, loadGenusSet, createHighlighter } = require("../extension/detect.js");

const genera = new Set([
  "Psophocarpus",
  "Ipomoea",
  "Nepeta",
  "Solanum",
  "Lycopersicon",
  "Mentha",
  "Brassica",
  "Rosa",
  "Plantago",
  "Google",
  "Minimum",
  "March",
]);

test("detects binomials, trinomials, hybrids and author citations", () => {
  const winged = findPlantNames("Psophocarpus tetragonolobus (L.) DC. grows well.", genera);
  assert.equal(winged.length, 1);
  assert.equal(winged[0].lookupName, "Psophocarpus tetragonolobus");
  assert.equal(winged[0].displayName, "Psophocarpus tetragonolobus (L.) DC.");

  const quamoclit = findPlantNames("See Ipomoea quamoclit in the hedge.", genera);
  assert.equal(quamoclit[0].lookupName, "Ipomoea quamoclit");

  const cataria = findPlantNames("Nepeta cataria L. is catnip.", genera);
  assert.equal(cataria[0].lookupName, "Nepeta cataria");
  assert.equal(cataria[0].displayName, "Nepeta cataria L.");

  const cherry = findPlantNames("Solanum lycopersicum var. cerasiforme (Alef.) Voss", genera);
  assert.equal(cherry[0].lookupName, "Solanum lycopersicum var. cerasiforme");
  assert.equal(cherry[0].displayName, "Solanum lycopersicum var. cerasiforme (Alef.) Voss");

  const hybrid = findPlantNames("Mentha × piperita and Mentha x piperita.", genera);
  assert.deepEqual(
    hybrid.map((hit) => hit.lookupName),
    ["Mentha × piperita", "Mentha × piperita"]
  );

  const rank = findPlantNames("Brassica oleracea ssp. capitata", genera);
  assert.equal(rank[0].lookupName, "Brassica oleracea subsp. capitata");
});

test("keeps real epithets that are also English words", () => {
  const hits = findPlantNames("Plantago major carpets the path.", genera);
  assert.equal(hits[0].lookupName, "Plantago major");
  assert.equal(hits[0].displayName, "Plantago major");
});

test("does not treat the following sentence as an author", () => {
  const hits = findPlantNames("Nepeta cataria Today the bees arrived.", genera);
  assert.equal(hits[0].displayName, "Nepeta cataria");
});

test("rejects ordinary phrases and names that are not plant binomials", () => {
  const samples = [
    "Google Chrome is a browser.",
    "Google chrome is a browser.",
    "New York is a city.",
    "Click here for seeds.",
    "Minimum length is four.",
    "Rosa parks spoke in Montgomery.",
    "March madness fills the bracket.",
    "Canis lupus is a wolf.",
    "notSolanum lycopersicum",
    "Machine Learning",
  ];
  for (const sample of samples) {
    assert.deepEqual(findPlantNames(sample, genera), [], sample);
  }
});

test("finds several names in one paragraph", () => {
  const text = "Sow Ipomoea quamoclit beside Nepeta cataria L. and Lycopersicon esculentum.";
  const hits = findPlantNames(text, genera).map((hit) => hit.lookupName);
  assert.deepEqual(hits, ["Ipomoea quamoclit", "Nepeta cataria", "Lycopersicon esculentum"]);
});

test("marks names in the DOM without changing the text or touching scripts", () => {
  const html = `<!doctype html><html><body>
    <p>Grow <i>Psophocarpus tetragonolobus (L.) DC.</i> soon.</p>
    <p><i>Solanum</i> <i>lycopersicum</i> ripens.</p>
    <script>Solanum lycopersicum</script>
    <p>Click here. Rosa parks.</p>
  </body></html>`;
  const { document } = parseHTML(html);
  const before = document.body.textContent;
  highlightAll(document.body, genera);
  const spans = [...document.querySelectorAll("span.saatpilot-taxon")];
  assert.deepEqual(
    [...new Set(spans.map((span) => span.dataset.saatpilotName))],
    ["Psophocarpus tetragonolobus", "Solanum lycopersicum"]
  );
  assert.equal(document.body.textContent, before);
  assert.equal(document.querySelector("script").textContent, "Solanum lycopersicum");

  const count = spans.length;
  highlightAll(document.body, genera);
  assert.equal(document.querySelectorAll("span.saatpilot-taxon").length, count);

  clearHighlights(document.body);
  assert.equal(document.querySelectorAll("span.saatpilot-taxon").length, 0);
  assert.equal(document.body.textContent, before);
});

test("marks a name inserted after the first pass", () => {
  const { document } = parseHTML("<!doctype html><body><p>No names yet.</p></body>");
  highlightAll(document.body, genera);
  assert.equal(document.querySelectorAll("span.saatpilot-taxon").length, 0);
  const paragraph = document.createElement("p");
  paragraph.textContent = "Nepeta cataria L. smells of mint.";
  document.body.appendChild(paragraph);
  highlightAll(document.body, genera);
  assert.equal(document.querySelector("span.saatpilot-taxon").dataset.saatpilotName, "Nepeta cataria");
});

test("the mutation observer marks names added later", async () => {
  const { document } = parseHTML("<!doctype html><body><p>Start.</p></body>");
  const highlighter = createHighlighter(document.body, () => genera, () => true);
  highlighter.start();
  highlighter.flushNow();
  const paragraph = document.createElement("p");
  paragraph.textContent = "Ipomoea quamoclit climbs.";
  document.body.appendChild(paragraph);
  await new Promise((resolve) => setTimeout(resolve, 80));
  highlighter.flushNow();
  assert.equal(document.querySelector("span.saatpilot-taxon").dataset.saatpilotName, "Ipomoea quamoclit");
  highlighter.stop();
  assert.equal(document.querySelectorAll("span.saatpilot-taxon").length, 0);
});

test("loads a newline-separated genus list", () => {
  const set = loadGenusSet("Poa\nZea\n");
  assert.equal(set.has("Poa"), true);
  assert.equal(set.has("Zea"), true);
  assert.equal(findPlantNames("Poa annua in lawns.", set)[0].lookupName, "Poa annua");
});

test("the shipped genus list contains the seed-shop examples and not ordinary words", () => {
  const file = path.join(__dirname, "../extension/data/plant-genera.js");
  const sandbox = { globalThis: {} };
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(file, "utf8"), sandbox);
  const shipped = new Set(String(sandbox.globalThis.SAATPILOT_GENERA || "").split("\n"));
  for (const name of ["Psophocarpus", "Ipomoea", "Nepeta", "Solanum", "Lycopersicon", "Lycopersicum", "Mentha", "Brassica"]) {
    assert.equal(shipped.has(name), true, name);
  }
  for (const name of ["Google", "Chrome", "Click", "Minimum", "March"]) {
    assert.equal(shipped.has(name), false, name);
  }
  assert.ok(shipped.size > 20000);
});
