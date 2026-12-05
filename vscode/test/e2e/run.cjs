// Real VS Code integration test (needs a display: run with xvfb-run). Downloads VS Code into .vscode-test/.
const path = require("path");
const { runTests } = require("@vscode/test-electron");
(async () => {
  try {
    await runTests({
      extensionDevelopmentPath: path.resolve(__dirname, "../.."),
      extensionTestsPath: path.resolve(__dirname, "suite.cjs"),
      launchArgs: ["--disable-extensions", "--disable-gpu", "--no-sandbox"],
    });
  } catch (error) {
    console.error("E2E failed:", error);
    process.exit(1);
  }
})();
