#!/bin/bash
# Oyunu tek dosyaya derler: yayin/ klasörü
set -e; cd "$(dirname "$0")/.."; V=$(date +%s); node_modules/.bin/esbuild src/oyun.js --bundle --minify --target=es2022 --legal-comments=none --outfile=oyun.js --log-level=warning
OZ=$(openssl dgst -sha256 -binary oyun.js | base64 -w0); rm -rf yayin; mkdir -p yayin/varlik; sed "s/YAPINO/$V/;s#OYUNOZETI#$OZ#" index.html > yayin/index.html; cp oyun.js manifest.webmanifest yayin/; cp -r varlik/* yayin/varlik/; rm -f yayin/varlik/*.ham; grep -q 'data-v="hucum" hidden' index.html && rm -f yayin/varlik/kale.* yayin/varlik/kale_* yayin/varlik/[kr]_kale.*; node araclar/sw.mjs $V; du -sh yayin | cut -f1; ls -la oyun.js | awk '{print $5}'
