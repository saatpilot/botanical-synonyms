const assert = require("assert");
const vscode = require("vscode");

exports.run = async function run() {
  const ext = vscode.extensions.getExtension("saatpilot.botanical-synonyms");
  assert.ok(ext, "extension found");
  await ext.activate();
  const commands = await vscode.commands.getCommands(true);
  for (const id of ["saatpilot.lookup", "saatpilot.replaceWithAccepted", "saatpilot.listPlantNames", "saatpilot.showReport", "saatpilot.openWebsite"]) {
    assert.ok(commands.includes(id), "command registered: " + id);
  }
  const doc = await vscode.workspace.openTextDocument({ content: "Tomaten: Lycopersicon esculentum Mill. im Beet.\n", language: "plaintext" });
  const editor = await vscode.window.showTextDocument(doc);
  const col = doc.getText().indexOf("esculentum");
  editor.selection = new vscode.Selection(0, col, 0, col);
  await vscode.commands.executeCommand("saatpilot.replaceWithAccepted"); // live Catalogue of Life + GBIF lookup
  const text = doc.getText();
  console.log("document after replace:", JSON.stringify(text));
  assert.ok(text.startsWith("Tomaten: Solanum lycopersicum im Beet"), "synonym replaced by accepted name, got: " + text);
  console.log("VSCODE E2E OK");
};
