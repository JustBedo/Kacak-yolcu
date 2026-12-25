#!/usr/bin/env python3
# Küçük güncelleme, çıkanlar main dalındaki baskin/yeni klasörüne konur (en çok 100 MB): python3 araclar/yama.py <godot> <arkadaşlardaki Baskin.pck> <çıktı klasörü> ["ne değişti"]
# Çıkanlar: yama<taban>.pck (değişen dosyalar), surum.json (sürüm, boy, sağlama). Önce kod/guncel.gd içindeki NO artırılır.
# Büyük paket yeniden dağıtılacaksa kod/yama.gd içindeki TABAN da artırılır ve yama gerekmez: godot yerine - yazılır, yalnız surum.json çıkar.
import hashlib, json, os, re, subprocess, sys
g, taban, k = sys.argv[1:4]; ne = sys.argv[4] if len(sys.argv) > 4 else ''; oyun = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
oku = lambda d, a: int(re.search(r'^const %s := (\d+)' % a, open(f'{oyun}/kod/{d}.gd', encoding='utf-8').read(), re.M)[1])
no, tb = oku('guncel', 'NO'), oku('yama', 'TABAN'); os.makedirs(k, exist_ok=True); m = {'no': no, 'taban': tb, 'boy': 1, 'ozet': '0' * 64, 'not': ne}
if g != '-':
    y = os.path.abspath(f'{k}/yama{tb}.pck'); ek = ['--rendering-driver', 'vulkan'] if os.environ.get('DISPLAY') or os.name == 'nt' else ['--headless']
    subprocess.run([g, '--path', oyun, '--audio-driver', 'Dummy', *ek, '--export-patch', 'Windows', y, '--patches', os.path.abspath(taban)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    b = open(y, 'rb').read(); m['boy'] = len(b); m['ozet'] = hashlib.sha256(b).hexdigest()
json.dump(m, open(f'{k}/surum.json', 'w', encoding='utf-8'), ensure_ascii=False); print(m)
