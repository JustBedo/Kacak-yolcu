# Bilgisayara gidecek dosyaların listesi: yol -> [sha256, boy]. Yalnız git'e eklenmiş dosyalar girer; Poly Haven dosyaları veri/ph.json içindeki adreslerinden iner
# Çalıştırma: git add ...; python3 oyun/araclar/liste.py; git add oyun/liste.json
import hashlib, json, os, subprocess
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = set(json.load(open(K + '/veri/ph.json'))); L = {}
for y in subprocess.run(['git', 'ls-files', '-z'], cwd=K, capture_output=True, check=True).stdout.decode().split('\0'):
    if not y or y in P or y == 'liste.json': continue
    b = open(os.path.join(K, y), 'rb').read(); L[y] = [hashlib.sha256(b).hexdigest(), len(b)]
json.dump(L, open(K + '/liste.json', 'w'), indent=0, sort_keys=True); print(len(L), 'dosya', sum(v[1] for v in L.values()) // 1048576, 'MB')
