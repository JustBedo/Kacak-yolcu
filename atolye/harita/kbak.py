# kampüs önizleme: python kbak.py ad:x,y,z:x,y,z ...   (/tmp/kb_<ad>.jpg)
import sys, pickle, os
from bak import *
bosalt(); D = pickle.load(open('/tmp/D_kyapi.pkl', 'rb'))
if os.path.exists('/tmp/D_kesya.pkl'): D.update({(b + 'e', m): d for (b, m), d in pickle.load(open('/tmp/D_kesya.pkl', 'rb')).items()})
if os.path.exists('/tmp/D_kufuk.pkl'): D.update(pickle.load(open('/tmp/D_kufuk.pkl', 'rb')))
kur(D); m = malzeme('ledisik'); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (1, .95, .86, 1); b.inputs['Emission Strength'].default_value = 14
if os.path.exists('/tmp/C_kesya.pkl'): nesneler(pickle.load(open('/tmp/C_kesya.pkl', 'rb'))['nesne'])
gok((.439, .643, .628), 1., 4.2)
for a in sys.argv[1:]: ad, y, h = a.split(':'); kamera([float(q) for q in y.split(',')], [float(q) for q in h.split(',')], 82, (1100, 620)); ciz(f'/tmp/kb_{ad}.jpg', 12)
