#!/bin/sh
# Builds the installable Joomla module zip (bundles the PHP library in lib/).
set -eu
cd "$(dirname "$0")"
CORE=../packagist
SRC=mod_saatpilot_synonyms
rm -rf "$SRC/lib" && mkdir -p "$SRC/lib/botanical-synonyms"
cp -r "$CORE/src" "$CORE/data" "$CORE/LICENSE" "$SRC/lib/botanical-synonyms/"
cat > "$SRC/lib/autoload.php" <<'PHP'
<?php

// Minimal PSR-4 autoloader for the bundled saatpilot/botanical-synonyms library (MIT).
spl_autoload_register(static function (string $class): void {
    $prefix = 'SaatPilot\\BotanicalSynonyms\\';
    if (str_starts_with($class, $prefix)) {
        $file = __DIR__ . '/botanical-synonyms/src/' . str_replace('\\', '/', substr($class, strlen($prefix))) . '.php';
        if (is_file($file)) {
            require_once $file;
        }
    }
});
PHP
python3 - <<'PY'
import zipfile, os, re, hashlib
src = 'mod_saatpilot_synonyms'
version = re.search(r'<version>([^<]+)</version>', open(f'{src}/{src}.xml').read()).group(1)
out = f'{src}-{version}.zip'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for base, dirs, files in os.walk(src):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(base, f)
            z.write(p, os.path.relpath(p, src))
sha = hashlib.sha256(open(out, 'rb').read()).hexdigest()
open('updates.xml', 'w').write(f'''<?xml version="1.0" encoding="utf-8"?>
<updates>
    <update>
        <name>SaatPilot Botanical Synonyms</name>
        <description>Botanical synonyms lookup module by SaatPilot (https://www.saatpilot.de)</description>
        <element>mod_saatpilot_synonyms</element>
        <type>module</type>
        <client>site</client>
        <version>{version}</version>
        <infourl title="SaatPilot Botanical Synonyms">https://github.com/saatpilot/botanical-synonyms/tree/main/joomla</infourl>
        <downloads>
            <downloadurl type="full" format="zip">https://github.com/saatpilot/botanical-synonyms/releases/download/joomla-v{version}/{out}</downloadurl>
        </downloads>
        <sha256>{sha}</sha256>
        <tags><tag>stable</tag></tags>
        <maintainer>SaatPilot</maintainer>
        <maintainerurl>https://www.saatpilot.de</maintainerurl>
        <targetplatform name="joomla" version="((4\\.[4-9])|(5\\.[0-9])|(6\\.[0-9]))" />
        <php_minimum>8.1</php_minimum>
    </update>
</updates>
''')
print('wrote', out, sha)
PY
