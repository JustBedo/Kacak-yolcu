#!/usr/bin/env python3
# Küçük güncelleme, çıkanlar main dalındaki baskin/yeni klasörüne konur (en çok 100 MB): python3 araclar/yama.py <godot> <arkadaşlardaki Baskin.pck> <çıktı klasörü> ["ne değişti"]
# Çıkanlar: yama<taban>.pck (değişen dosyalar), surum.json (sürüm, boy, sağlama). Önce kod/guncel.gd içindeki NO artırılır.
# Büyük paket yeniden dağıtılacaksa kod/yama.gd içindeki TABAN da artırılır ve yama gerekmez: godot yerine - yazılır, yalnız surum.json çıkar.
# Tabanda olmayan silah dokuları kayıpsız sıkıştırılır (varlik/dk_*.res) ve asılları pakete girmez: sınıra böyle sığar. Geçici dosyalar işin sonunda silinir.
import glob, hashlib, json, os, re, struct, subprocess, sys
g, taban, k = sys.argv[1:4]; ne = sys.argv[4] if len(sys.argv) > 4 else ''; oyun = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
oku = lambda d, a: int(re.search(r'^const %s := (\d+)' % a, open(f'{oyun}/kod/{d}.gd', encoding='utf-8').read(), re.M)[1])
no, tb = oku('guncel', 'NO'), oku('yama', 'TABAN'); os.makedirs(k, exist_ok=True); m = {'no': no, 'taban': tb, 'boy': 1, 'ozet': '0' * 64, 'not': ne}
def dosyalar(y): # pck içindeki adlar
    with open(y, 'rb') as f:
        f.seek(32); f.seek(struct.unpack('<Q', f.read(8))[0]); L = set()
        for _ in range(struct.unpack('<I', f.read(4))[0]): L.add(f.read(struct.unpack('<I', f.read(4))[0]).rstrip(b'\0').decode()); f.seek(36, 1)
    return L
if g != '-':
    y = os.path.abspath(f'{k}/yama{tb}.pck'); ek = ['--rendering-driver', 'vulkan'] if os.environ.get('DISPLAY') or os.name == 'nt' else ['--headless']
    var = dosyalar(taban); yeni = [a for a in sorted(os.path.basename(x)[:-4] for x in glob.glob(f'{oyun}/doku/w_*.png')) if not any(v.endswith(f'doku/{a}.png.import') for v in var) and not a.startswith('w_kit_')]
    ayar = f'{oyun}/export_presets.cfg'; asil = open(ayar, encoding='utf-8').read()
    try:
        if yeni:
            subprocess.run([g, '--headless', '--path', oyun, '--script', 'res://araclar/sikistir.gd', '--', *yeni], check=True)
            open(ayar, 'w', encoding='utf-8').write(asil.replace('exclude_filter="', 'exclude_filter="' + ''.join(f'doku/{a}.png,' for a in yeni), 1))
        subprocess.run([g, '--path', oyun, '--audio-driver', 'Dummy', *ek, '--export-patch', 'Windows', y, '--patches', os.path.abspath(taban)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        open(ayar, 'w', encoding='utf-8').write(asil)
        for a in yeni:
            if os.path.exists(f'{oyun}/varlik/dk_{a}.res'): os.remove(f'{oyun}/varlik/dk_{a}.res')
    b = open(y, 'rb').read(); m['boy'] = len(b); m['ozet'] = hashlib.sha256(b).hexdigest()
json.dump(m, open(f'{k}/surum.json', 'w', encoding='utf-8'), ensure_ascii=False); print(m)
