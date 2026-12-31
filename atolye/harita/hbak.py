# Haliç önizleme: python hbak.py ad:x,y,z:x,y,z[:fov] ...   (/tmp/hb_<ad>.jpg). EN=1920 ORN=32 ile büyük
import sys, pickle, os
from bak import *
bosalt(); D = {}
for a in os.environ.get('PAR', 'hyapi,hic,hdis,hesya,hufuk').split(','):
    if os.path.exists(f'/tmp/D_{a}.pkl'): D.update({(b + a, m): d for (b, m), d in pickle.load(open(f'/tmp/D_{a}.pkl', 'rb')).items()})
kur(D)
for a in os.environ.get('PAR', 'hyapi,hic,hdis,hesya').split(','): # oyundaki lambalar
    for q in pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['isik'] if os.path.exists(f'/tmp/C_{a}.pkl') else ():
        l = bpy.data.lights.new('l', 'POINT'); l.energy = 42 * q['guc']; l.color = q['renk']; l.shadow_soft_size = .08; o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = (B @ np.array(q['yer'], float)).tolist()
nesneler([q for a in ('hyapi', 'hesya') if os.path.exists(f'/tmp/C_{a}.pkl') for q in pickle.load(open(f'/tmp/C_{a}.pkl', 'rb'))['nesne']])
G = tuple(float(x) for x in os.environ.get('GUNES', '-.50,.60,.62').split(',')); gok(G, 1., 4.2); en = int(os.environ.get('EN', 1100))
for a in sys.argv[1:]: q = a.split(':'); kamera([float(t) for t in q[1].split(',')], [float(t) for t in q[2].split(',')], float(q[3]) if len(q) > 3 else 82, (en, en * 9 // 16)); ciz(f'/tmp/hb_{q[0]}.jpg', int(os.environ.get('ORN', 12)))
