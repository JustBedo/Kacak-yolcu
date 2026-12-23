#!/bin/bash
# Oyunu tek dosyaya derler: yayin/ klasörü
set -e; cd "$(dirname "$0")/.."; V=$(date +%s); node_modules/.bin/esbuild src/oyun.js --bundle --minify --target=es2022 --legal-comments=none --outfile=oyun.js --log-level=warning
rm -rf yayin; mkdir -p yayin/varlik; sed "s/?v=SURUM/?v=$V/" index.html > yayin/index.html; cp oyun.js manifest.webmanifest yayin/; cp -r varlik/* yayin/varlik/; rm -f yayin/varlik/*.ham; du -sh yayin | cut -f1; ls -la oyun.js | awk '{print $5}'
