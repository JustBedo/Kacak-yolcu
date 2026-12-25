#!/usr/bin/env python3
# Kurulum programı: python3 araclar/kur.py <Baskin.exe ile Baskin.pck'nin klasörü> <LISANSLAR.txt> <çıkacak BaskinKur.exe> [sürüm]
# makensis ister (Ubuntu: apt install nsis). Sıkıştırma tek çekirdekte 10 dakika kadar sürer
import os, sys, subprocess, tempfile, hashlib
from PIL import Image
k, l, c = (os.path.abspath(q) for q in sys.argv[1:4]); s = sys.argv[4] if len(sys.argv) > 4 else '0.1'; b = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as t:
    a = Image.open(f'{b}/../doku/ana.jpg').convert('RGB') # kapak resmi: yanda ayaktaki savunan, üstte kemer. İki kat büyük: yüksek çözünürlüklü ekranda da keskin
    a.crop((1262, 0, 1826, 1080)).resize((328, 628), Image.LANCZOS).save(f'{t}/yan.bmp')
    a.crop((560, 60, 1310, 345)).resize((300, 114), Image.LANCZOS).save(f'{t}/ust.bmp')
    boy = sum(os.path.getsize(f'{k}/{q}') for q in ('Baskin.exe', 'Baskin.pck')) // 1024
    subprocess.run(['makensis', '-V2', '-INPUTCHARSET', 'UTF8', f'-DKAYNAK={k}', f'-DLISANS={l}', f'-DNASIL={os.path.abspath(b + "/../dagit/nasil.txt")}', f'-DCIKTI={c}', f'-DRESIM={t}', f'-DSURUM={s}', f'-DBOY={boy}', f'{b}/kur.nsi'], check=True)
h = hashlib.sha256()
with open(c, 'rb') as f:
    for p in iter(lambda: f.read(1 << 20), b''): h.update(p)
print(os.path.getsize(c), h.hexdigest())
