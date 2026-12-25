#!/usr/bin/env python3
# Dağıtılacak zip: python3 araclar/zip.py <Baskin.exe ile Baskin.pck'nin klasörü> <LISANSLAR.txt> <çıkacak zip>
import os, sys, zipfile, hashlib
k, l, z = sys.argv[1:4]; b = os.path.dirname(os.path.abspath(__file__))
D = [(f'{k}/Baskin.exe', 'Baskin.exe'), (f'{k}/Baskin.pck', 'Baskin.pck'), (l, 'LISANSLAR.txt'), (f'{b}/../dagit/nasil.txt', 'Nasıl oynanır.txt')]
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as o:
    for y, a in D: o.write(y, 'Baskin/' + a)
h = hashlib.sha256()
with open(z, 'rb') as f:
    for p in iter(lambda: f.read(1 << 20), b''): h.update(p)
print(os.path.getsize(z), h.hexdigest())
