// yayin/ klasöründeki dosyaların özetlerinden liste.json'u yazar, saklayıcıyı (sw.js) yanına koyar. Kullanım: node araclar/sw.mjs <yapı no>
import fs from 'fs'; import path from 'path'; import { createHash } from 'crypto';
const K = 'yayin', no = +process.argv[2], D = {}; const gez = d => { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, f.name); if (f.isDirectory()) gez(p); else if (f.name !== 'sw.js' && f.name !== 'liste.json') D[path.relative(K, p).split(path.sep).join('/')] = createHash('sha256').update(fs.readFileSync(p)).digest('hex').slice(0, 32); } }; gez(K);
// Kabuk: haritaya ait olmayan her şey. Haritalar oynandıkça (bilgisayarda arka planda hepsi) saklanır
const har = Object.keys(D).filter(y => /^varlik\/[a-z]+\.nav$/.test(y)).map(y => y.slice(7, -4)), KB = Object.keys(D).filter(y => !har.some(h => y === `varlik/${h}_lm.webp` || y.startsWith(`varlik/${h}.`)));
fs.writeFileSync(K + '/liste.json', JSON.stringify({ no, dosya: D, kabuk: KB })); fs.copyFileSync('src/sw.js', K + '/sw.js');
const kb = l => Math.round(l.reduce((t, y) => t + fs.statSync(path.join(K, y)).size, 0) / 1024); console.log(`saklayıcı: ${Object.keys(D).length} dosya ${kb(Object.keys(D))} KB, kabuk ${KB.length} dosya ${kb(KB)} KB`);
