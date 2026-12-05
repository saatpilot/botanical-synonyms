#!/bin/sh
# Builds the TER archive (self-contained: bundles the PHP library for classic, non-Composer installs).
set -eu
cd "$(dirname "$0")"
CORE=../../packagist
BUNDLE=Resources/Private/PHP
rm -rf "$BUNDLE" && mkdir -p "$BUNDLE/botanical-synonyms"
cp -r "$CORE/src" "$CORE/data" "$CORE/LICENSE" "$BUNDLE/botanical-synonyms/"
cat > "$BUNDLE/autoload.php" <<'PHP'
<?php

declare(strict_types=1);

// Minimal PSR-4 autoloader for the bundled saatpilot/botanical-synonyms library (classic mode installs).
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
import zipfile, os, re
src = os.getcwd()
version = re.search(r"'version' => '([^']+)'", open('ext_emconf.php').read()).group(1)
out = os.path.join(os.path.dirname(src), f'saatpilot_synonyms_{version}.zip')
skip = {'build.sh'}
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for base, dirs, files in os.walk('.'):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(base, f)[2:]
            if p in skip or f.endswith('.zip'):
                continue
            z.write(p, p)
print('wrote', out)
PY
