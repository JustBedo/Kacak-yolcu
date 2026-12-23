#!/bin/bash
# yayin/ ve kaynakları depoya kopyalar, gönderir:  DEPO=/yol/kacak-yolcu araclar/yayinla.sh mesaj.txt
set -e; M=$(realpath "$1"); cd "$(dirname "$0")/.."; D=${DEPO:-../kacak-yolcu}; R=$D/baskin; K=$(mktemp -d); cp $R/kaynak/OKU.md $K/; rm -rf $R/*; cp -r yayin/* $R/; mkdir -p $R/kaynak/test; cp $K/OKU.md $R/kaynak/; cp -r src araclar package.json $R/kaynak/; cp index.html $R/kaynak/sayfa.html; cp test/*.py test/*.cjs test/*.mjs test/*.js test/*.html $R/kaynak/test/
cd $D; git add baskin; git commit -q -F "$M"; git push -q origin baskin-deneme2; git log --oneline | head -1
