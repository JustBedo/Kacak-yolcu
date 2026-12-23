// Yayın sunucusu taklidi: bağlantı koparma ve sürüm değiştirme denemeleri için. Kullanım: node depo.cjs <port> <kök sayfa klasörü>
// /__k?mod=ac|kop|oran:0.3&dizin=yayin ile yönetilir, /__s sayaçları verir ve sıfırlar
const http = require('http'), fs = require('fs'), path = require('path'), url = require('url'); const [, , port, kok] = process.argv; let mod = 'ac', dizin = 'yayin', say = {}, gec = 0;
const TUR = { '.html': 'text/html; charset=utf-8', '.js': 'application/javascript', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json' };
http.createServer((q, r) => {
  const u = url.parse(q.url, true), y = decodeURIComponent(u.pathname); if (y === '/__k') { if (u.query.mod) mod = u.query.mod; if (u.query.dizin) dizin = u.query.dizin; if (u.query.gec) gec = +u.query.gec; return r.end('ok'); } if (y === '/__s') { r.end(JSON.stringify(say)); say = {}; return; }
  say[y] = (say[y] || 0) + 1; if (mod === 'kop' || (mod.startsWith('oran:') && Math.random() < +mod.slice(5))) return q.socket.destroy();
  let f = y.startsWith('/Kacak-yolcu/baskin/') ? path.join(dizin, y.slice(20) || 'index.html') : path.join(kok, y.replace('/Kacak-yolcu/', '/') || 'index.html'); if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, b) => setTimeout(() => { if (e) { r.statusCode = 404; return r.end('yok'); } r.setHeader('content-type', TUR[path.extname(f)] || 'application/octet-stream'); r.setHeader('cache-control', 'max-age=600'); r.end(b); }, gec));
}).listen(+port, '127.0.0.1', () => console.log('hazır'));
