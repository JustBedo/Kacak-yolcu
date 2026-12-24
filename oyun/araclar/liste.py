# Bilgisayara gidecek dosyaların listesi: yol -> [sha256, boy]. Poly Haven dosyaları veri/ph.json içindeki adreslerinden iner
import hashlib, json, os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = set(json.load(open(K + '/veri/ph.json'))); L = {}
for d, a, f in os.walk(K):
    a[:] = [x for x in a if x not in ('.godot', 'ham')]
    for x in f:
        y = os.path.relpath(os.path.join(d, x), K).replace(os.sep, '/')
        if y in P or y == 'liste.json' or y.startswith('model/') or (y.startswith('doku/ph_') and not y.endswith('.import')): continue # Poly Haven dosyaları depoda durmaz
        b = open(os.path.join(d, x), 'rb').read(); L[y] = [hashlib.sha256(b).hexdigest(), len(b)]
json.dump(L, open(K + '/liste.json', 'w'), indent=0, sort_keys=True); print(len(L), 'dosya', sum(v[1] for v in L.values()) // 1048576, 'MB')
