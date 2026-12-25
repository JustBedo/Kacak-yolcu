#!/usr/bin/env python3
# Denenmiş kurulum programını GitHub'ın dosya sınırına sığan parçalara böler: python3 araclar/parcala.py <BaskinKur.exe> <Baskin.exe ile Baskin.pck'nin klasörü> <çıktı klasörü>
# Parçalar "baskin-paket" dalına konur; .github/workflows/baskin-yayin.yml yayın sayfası açılınca onları birleştirip sayfaya ekler
import hashlib, os, sys
kur, k, c = sys.argv[1:4]; BOY = 95 << 20; os.makedirs(c, exist_ok=True); S = []
def ozet(y):
    h = hashlib.sha256()
    with open(y, 'rb') as f:
        for p in iter(lambda: f.read(1 << 20), b''): h.update(p)
    return h.hexdigest()
for y, a in ((kur, 'BaskinKur.exe'), (f'{k}/Baskin.exe', 'Baskin.exe'), (f'{k}/Baskin.pck', 'Baskin.pck')): S.append(f'{ozet(y)}  {a}\n')
with open(kur, 'rb') as f:
    for i, p in enumerate(iter(lambda: f.read(BOY), b'')): open(f'{c}/BaskinKur.exe.{i:02d}', 'wb').write(p)
open(f'{c}/SHA256SUMS', 'w').writelines(S); print(''.join(S) + f'{i + 1} parça')
