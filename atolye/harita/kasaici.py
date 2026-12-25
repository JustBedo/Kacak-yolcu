# Sandıkların içindeki karanlık kutular -> oyun/veri/kasa.json: [orta x, y, z, dönüş (derece), yarı en, yarı boy, yarı derinlik]
# Tahtaların arasından sandığın içi, içinden de güneşli zemin görünmesin. Sandıklar tashan.py'deki sırayla ve aynı tohumla kurulur; yalnız yerleri yazılır
import json, mermikati, donati
from sokak import *
mermikati.modeller = lambda *a: None
S = Sahne(11)
for f in donati.HEPSI: f(S)
json.dump(S.kasa, open('/home/user/yeni/oyun/veri/kasa.json', 'w')); print(len(S.kasa), 'sandık', [k for k in S.kasa if abs(k[0] - 9.6) < 1.2 and abs(k[2] - 10.9) < 1.2])
