# Poly Haven (CC0) dokularını ve modellerini oyun projesine koyar; listeyi veri/ph.json içinde tutar (bilgisayar da buradan indirir)
# phal.py doku ad:2k ... | model ad:2k ...
import json, os, shutil, subprocess, sys, hashlib
from oyuna import iceAyar, OYUN
K = '/home/user/kaynak5/'; L = OYUN + 'veri/ph.json'; AD = dict(renk='_renk', nor='_nor', arm='_orm', yuk='_yuk')
def kos(tur, a): subprocess.run([sys.executable, '-I', K + 'ph.py', tur, *a], check=True, stdout=subprocess.DEVNULL)
def ekle(tur, adlar, yuk=False):
    J = json.load(open(L)) if os.path.exists(L) else {}; kos(tur, adlar)
    for x in adlar:
        ad, c = x.split(':'); d = json.load(open(K + f'bilgi/{ad}.json'))
        if tur == 'doku':
            sys.path.insert(0, K)
            for h, k in dict(renk=('Diffuse', 'diff', 'Color', 'diffuse'), nor=('nor_gl',), arm=('arm', 'ARM'), **(dict(yuk=('Displacement', 'disp')) if yuk else {})).items():
                a = next((q for q in k if q in d and c in d[q]), None)
                if not a: print('yok', ad, h); continue
                f = d[a][c]; b = 'jpg' if 'jpg' in f else 'png' if 'png' in f else next(iter(f)); y = f'doku/ph_{ad}{AD[h]}.{b}'; shutil.copyfile(K + f'doku/{ad}/{h}_{c}.{b}', OYUN + y); iceAyar(OYUN + y, h == 'nor'); J[y] = [f[b]['url'], f[b]['md5']]
        else:
            g = d['gltf'][c]['gltf']; k = f'model/{ad}/'; os.makedirs(OYUN + k, exist_ok=True)
            for y, f in {os.path.basename(g['url']): g, **g['include']}.items():
                os.makedirs(os.path.dirname(OYUN + k + y), exist_ok=True); shutil.copyfile(K + k + y, OYUN + k + y); J[k + y] = [f['url'], f['md5']]
                if y.endswith(('.jpg', '.png')): iceAyar(OYUN + k + y, 'nor_gl' in y)
    json.dump(J, open(L, 'w'), indent=0, sort_keys=True); print(len(J), 'dosya')
if __name__ == '__main__': ekle(sys.argv[1], [a for a in sys.argv[2:] if a[0] != '-'], '-yuk' in sys.argv)
