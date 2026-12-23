#!/bin/bash
# yayin/ ve kaynakları depoya kopyalar, gönderir:  araclar/yayinla.sh "mesaj"
set -e; cd "$(dirname "$0")/.."; D=${DEPO:-/home/claude/kacak-yolcu}; R=$D/baskin; mkdir -p $R; K=$(mktemp -d); cp $R/kaynak/OKU.md $K/; rm -rf $R/*; cp -r yayin/* $R/; mkdir -p $R/kaynak/test; cp $K/OKU.md $R/kaynak/; cp -r src araclar package.json $R/kaynak/; cp index.html $R/kaynak/sayfa.html; cp test/*.py test/*.cjs test/*.mjs test/*.js $R/kaynak/test/ 2>/dev/null || true
cd $D; git add baskin; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$1"; git push -q origin main; git log --oneline | head -1
