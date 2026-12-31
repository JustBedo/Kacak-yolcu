# Haliç: İstanbul haritası. Eksenler: x doğu, z güney, y yukarı. Alt kot 0 (rıhtım), üst kot 2,4 (Galata, çarşı), sarnıç -1,8
import sys, time, pickle
from halic_kit import *
from halic_carsi import carsi, bedesten, sarnic, yanKapi
Y = 2.4
YOL = (48., 34., Y, 14) # basamaklı yokuş: alt z, üst z, yükseklik, basamak sayısı
def yb(z): return yokusBoy(z, *YOL)
def balat(S):
    """Balat yokuşu: iki yanda boyalı evler, ucunda Galata Kulesi"""
    S.bolge = 'balat'; A = 65.; B = 73.
    bati = [ # güneyden kuzeye: en, renk, ek
        (5.4, 'blhardal', dict(kapi_=1.35, cum=(3.5, 2.5, .8, 1, 2), kapir='kapi', yay=.0)), (4.7, 'blturkuaz', dict(kapi_=3.45, cum=(2.35, 2.2, .75, 1, 1), kapir='blbordoa', yay=.2, tac='kilit')), (5.6, 'blkrem', dict(kapi_=1.35, kapir='yesil', n=3, sacak='silme')), (4.9, 'blbordo', dict(kapi_=3.6, cum=(2.45, 2.3, .8, 1, 2), kapir='kapi')),
        (5.2, 'blnane', dict(kapi_=1.3, kapir='kapi', yay=.18, tac='kilit', n=3, kh=(3.45, 3.1))), (5.0, 'blpembe', dict(kapi_=3.7, cum=(2.5, 2.4, .8, 1, 2), kapir='yesil')), (5.4, 'blgok', dict(kapi_=1.35, kapir='blbordoa', n=3, sacak='silme'))]
    dogu = [ # kuzeyden güneye
        (5.6, 'blkrem', dict(kapi_=4.3, cum=(2.8, 2.6, .8, 1, 2), kapir='kapi', yay=.18, tac='kilit')), (4.8, 'blhardal', dict(kapi_=1.3, kapir='yesil', n=3, sacak='silme')), (5.0, 'blturkuaz', dict(kapi_=3.7, cum=(2.5, 2.3, .8, 1, 2), kapir='kapi')), (5.4, 'blpembe', dict(kapi_=4.1, kapir='blbordoa', n=3, yay=.2, tac='kilit', kh=(3.45, 3.1))),
        (4.8, 'blgok', dict(kapi_=3.5, cum=(2.4, 2.2, .75, 1, 1), kapir='kapi')), (5.6, 'blbordo', dict(kapi_=4.25, kapir='yesil', n=3, sacak='silme')), (5.0, 'blnane', dict(kapi_=1.3, cum=(2.5, 2.4, .8, 1, 2), kapir='kapi'))]
    def sirala(L, x, z, yon):
        t = z; E = []
        for w, renk, k in L: w = w * 35.6 / sum(q[0] for q in L); a, b = t, t + yon * w; E.append((a, b, yb(max(a, b) - .05), renk, k)); t = b
        tepe = [y + sum(k.get('kh', (3.45, 3.05, 2.95))) + .55 for _, _, y, _, k in E]
        for i, (a, b, y, renk, k) in enumerate(E):
            k = dict(k); k.setdefault('trim', ('sovebeyaz', 'soveahsap', 'sovekrem')[i % 3]); zk = a + yon * k['kapi_']; up = yb(min(a, b) + .05) - y; evIst(S, (x, a), (x, b), y, renk, h0=yb(zk) - y + .02, taban=.45 + up, tepe=(tepe[i - 1] if i else None, tepe[i + 1] if i < len(E) - 1 else None), **k)
    sirala(bati, A, 60.2, -1); sirala(dogu, B, 24.6, 1); [kutu(S, 'kesme', Cerceve([0, 0, 0], [1, 0, 0]), *x, Y - .3, Y + 12.4, 23.7, 24.8, .02, ()) for x in ((64.3, 65.06), (72.94, 74.2))]; basamakliYokus(S, A - .3, B + .3, *YOL)
    for z0, z1, y in ((48., 60.2, 0.), (24., 34., Y)): yol(S, A - .3, B + .3, z0, z1, y)
    for z, h in ((56.5, 6.6), (45., 7.6), (30.5, 8.8)): p = kablo(S, (A, h, z), (B, h + .3, z - 1.2), .5, n=10); [ampul(S, q) for q in p[2:-1:2]]
    camasirB(S, (A + .1, 7.3, 51.), (B - .1, 7.6, 50.2), ['carsaf', 'gomlek', 'corap', 'corap', 'atlet', 'havlu', 'gomlek', 'pantolon', 'carsaf']); camasirB(S, (A + .1, 9.0, 37.8), (B - .1, 8.8, 38.4), ['gomlek', 'gomlek', 'atlet', 'carsaf', 'corap', 'corap', 'pantolon', 'havlu', 'atlet'])
    for x, z, t in ((65.45, 57.4, 'begonvil'), (72.5, 55.2, 'begonvil'), (65.45, 50.6, 'sarmasik'), (72.55, 46.3, 'begonvil'), (65.5, 40.6, 'begonvil'), (72.5, 36.4, 'sarmasik'), (65.5, 30.4, 'begonvil'), (72.5, 28.7, 'begonvil')): saksiBitki(S, x, z, yb(z), .24, .40, t, .6)
def yol(S, x0, x1, z0, z1, y):
    """kenarı taş bordürlü, ortası düz taşlı arnavut kaldırımı"""
    m = (x0 + x1) / 2; [duzlem(S, 'arnavut', yatay([0, y - .005, 0]), box(a, -z1, b, -z0), 0, .8, uv=S.r.random(2) * 5) for a, b in ((x0 + .75, m - .62), (m + .62, x1 - .75))]; doseme(S, m - .62, m + .62, z0, z1, y, (.5, .9), .31, 'andezit', ton=.12); [doseme(S, a, a + .75, z0, z1, y, (.6, 1.1), .75, 'andezit', yon='z', ton=.13) for a in (x0, x1 - .75)]; S.govde(box(x0, z0, x1, z1), y - .5, y)
KULE = (67.5, 11.)
def meydan(S):
    """kule meydanı: A alanı"""
    S.bolge = 'meydan'; galata(S, *KULE, Y); p = box(50.7, 3.2, 74.3, 24.3); d = shapely.Point(*KULE)
    k4 = (3.7, 3.2, 3.1, 2.9); ort = dict(taban=.6, trim='sovebeyaz')
    # kuzey yüzü doğuya, doğu yüzü güneye, güney yüzü batıya, batı yüzü kuzeye yürür
    evIst(S, (51, 3.5), (57.4, 3.5), Y, 'kesme', k4, alt=[(3.2, 2.7, 'kepenk')], yay=.2, tac='kilit', sacak='silme', trim='tas', dogr='yesil', tab=7, tente_='tente2', tepe=(None, Y + 10.0)); evIst(S, (57.4, 3.5), (63.2, 3.5), Y, 'blkrem', kapi_=1.4, cum=(3.6, 2.6, .8, 1, 2), kapir='kapi', tepe=(Y + 13, Y + 13)); evIst(S, (63.2, 3.5), (74, 3.5), Y, 'blgri', k4, kapi_=5.4, n=5, sacak='silme', yay=.0, tepe=(Y + 10, None), kapir='kapi')
    evIst(S, (74, 3.5), (74, 14.), Y, 'kaba', k4, kapi_=8.9, n=5, sacak='silme', yay=.2, tac='kilit', trim='tas', dogr='kapi', tepe=(None, Y + 10)); evIst(S, (74, 14.), (74, 24), Y, 'blhardal', kapi_=1.5, cum=(5., 2.8, .8, 1, 2), n=4, tepe=(Y + 13, None))
    evIst(S, (65, 24), (58.2, 24), Y, 'blkrem', k4, alt=[(1.9, 2.3, 'kepenk'), (4.9, 2.3, 'ahsap')], n=3, sacak='silme', tab=6, tente_='tente1', tepe=(None, Y + 10)); evIst(S, (58.2, 24), (51, 24), Y, 'blturkuaz', kapi_=5.6, cum=(3.4, 2.8, .8, 1, 2), kapir='kapi', tepe=(Y + 13, None))
    evIst(S, (51, 24), (51, 23), Y, 'kesme', kapi_=None, n=1, sacak='silme', bant=False, kose_=False); evIst(S, (51, 18), (51, 9.6), Y, 'blgri', k4, alt=[(2.2, 2.6, 'kepenk'), (6., 2.6, 'ahsap')], n=4, sacak='silme', tab=12, tente_='tente3', trim='tas'); evIst(S, (51, 6), (51, 3.5), Y, 'kesme', kapi_=None, n=1, sacak='silme', bant=False)
    # zemin: kule çevresinde ışınsal kuşaklar, dışında arnavut kaldırımı ve düz taş çizgiler
    ic = d.buffer(8.6 / np.cos(np.pi / 24), 6); D_ = affinity.scale(p.difference(ic), 1, -1, origin=(0, 0)); duzlem(S, 'arnavut', yatay([0, Y - .005, 0]), D_, 0, .8)
    for a, b, m in ((5.0, 6.1, ('andezit',)), (6.1, 6.45, ('bazalt',)), (6.45, 7.7, ('andezit', 'granitk')), (7.7, 8.05, ('bazalt',)), (8.05, 8.6, ('andezit',))): halkaDoseme(S, *KULE, Y, a, min(b, 9.), 24, 2 if b < 7 else 3, np.pi / 24, m)
    for z in (6.6, 13.4, 20.2): doseme(S, 51, 58.6, z - .3, z + .3, Y + .002, (.6, 1.1), .3, 'granitk', ton=.13)
    doseme(S, 58.6, 74, 20.05, 20.65, Y + .002, (.6, 1.1), .3, 'granitk', ton=.13); S.govde(p, Y - .5, Y)
    from esya import lambaDirek, bank
    for x, z in ((59.2, 18.9), (61.6, 5.6), (72.2, 21.6)): lambaDirek(S, x, z, Y)
    bank(S, 63.4, 21.2, Y, 180); saksiBitki(S, 64.4, 23.4, Y, .3, .5, 'begonvil', .8); saksiBitki(S, 58.3, 23.4, Y, .3, .5, 'sarmasik', .7)
def P_(ad):
    import halic_dis as d
    return dict(hyapi=[balat, meydan], hic=[carsi, bedesten, sarnic, yanKapi], hdis=[d.avlu, d.baglar, d.cesmeSok, d.kapiMeydan, d.bati, d.rihtim])[ad]
PARCA = ('hyapi', 'hic', 'hdis')
if __name__ == '__main__':
    from aktar import *
    for ad in sys.argv[1:] or PARCA:
        t = time.time(); S = Sahne(31)
        for f in P_(ad): a = time.time(); f(S); print('  %s %.1f' % (f.__name__, time.time() - a), flush=True)
        D = birles(S); boya(D); [d['c'].__setitem__((slice(None), 0), d['c'][:, 0] * .5) for d in D.values()]; D = bolumle(D); pickle.dump(D, open(f'/tmp/D_{ad}.pkl', 'wb')); pickle.dump(dict(delik=S.delik, cepheler=S.cepheler, isik=S.isik, nesne=S.nesne, kati=S.kati, kasa=S.kasa), open(f'/tmp/C_{ad}.pkl', 'wb')); print('%s %.1f sn, %d üçgen' % (ad, time.time() - t, sum(len(d['t']) for d in D.values())))
