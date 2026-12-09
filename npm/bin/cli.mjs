#!/usr/bin/env node
// saatpilot-synonyms: botanical synonyms CLI. By SaatPilot - https://www.saatpilot.de
import { readFileSync } from "node:fs";
import { findPlantNames, formatRecord, lookupTaxon } from "../dist/index.mjs";

const args = process.argv.slice(2);
const opt = { mode: "both", lang: "en", json: false, find: null, lookupFound: false };
const names = [];
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "-m" || a === "--mode") opt.mode = args[++i];
  else if (a === "-l" || a === "--lang") opt.lang = args[++i];
  else if (a === "--json") opt.json = true;
  else if (a === "--find") opt.find = args[++i];
  else if (a === "--lookup-found") opt.lookupFound = true;
  else if (a === "-h" || a === "--help") opt.help = true;
  else names.push(a);
}
if (opt.help || (!names.length && !opt.find)) {
  console.log(`saatpilot-synonyms [options] "Nepeta cataria" ...
  -m, --mode synonyms|vernacular|both   what to print (default both)
  -l, --lang en|de|fr|es|it|nl         output labels (English is the fallback)
      --json                            raw JSON records
      --find FILE|-                     detect plant names in a text file ('-' = stdin)
      --lookup-found                    with --find: also look up every detected name
Botanical synonyms (Catalogue of Life) and English common names (GBIF). By SaatPilot - https://www.saatpilot.de`);
  process.exit(opt.help ? 0 : 2);
}
if (opt.find) {
  const text = readFileSync(opt.find === "-" ? 0 : opt.find, "utf8");
  const found = findPlantNames(text);
  if (!opt.lookupFound) {
    if (opt.json) console.log(JSON.stringify(found, null, 2));
    else for (const f of found) console.log(`${f.start}\t${f.lookupName}\t${f.displayName}`);
    process.exit(0);
  }
  for (const f of found) if (!names.includes(f.lookupName)) names.push(f.lookupName);
}
let status = 0;
const records = [];
for (const name of names) {
  try {
    const record = await lookupTaxon(name);
    records.push(record);
    if (!opt.json) console.log(formatRecord(record, { mode: opt.mode, lang: opt.lang }) + "\n");
  } catch (error) {
    console.error(`${name}: lookup failed (${error.message})`);
    status = 1;
  }
}
if (opt.json) console.log(JSON.stringify(records, null, 2));
process.exit(status);
