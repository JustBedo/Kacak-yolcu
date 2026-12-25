# Bombayı çözerken elde tutulanlar: yan keski (pense) ve sol eldeki kablo. Ölçüler mm, köken keskinin perçini; ileri = ağız
from silahalet import *
import silahboya as sb
import elbombasi # boyalar
R0 = np.array([.010, .470, .820]); R0 /= np.linalg.norm(R0) # elde tutulan kablonun yönü (atölye ekseninde)
TEL = np.array([.150, 0., 0.]) # kablonun tutulduğu yer: keskinin solunda, hareket onu ele taşır
KES = .068 # tutulan yerden kesilen yere (m)
def pense():
    """yan keski: üst kol ve alt ağız sabit (govde), alt kol ve üst ağız perçinde döner (cene)"""
    S = Silah('pense'); E = S.ekle
    for s, g in ((1, 'govde'), (-1, 'cene')): # s: kolun olduğu taraf
        x = 2.35 * s; q = lambda P: [(f, s * z, r) for f, z, r in P]
        E(yanProfil('levha', q([(-13, 9.5, 4), (-4, 10.5, 4), (9, 7.5, 4), (17, -2, 3), (14, -9, 3), (3, -11, 5), (-10, -5, 5), (-17, 2.5, 3)]), 4.6, x=x), 'celikk', g, pah=.7)
        E(yanProfil('agiz', q([(10, -9.5, 4), (24, -11.5, 6), (39, -7.5, 5), (49, -1.6, 1.2), (49.5, -.15, .1), (17, -.15, .1), (12.5, -2.5, 1)]), 9.4, x=0), 'celikk', g, pah=.9)
        E(yanProfil('keskin', q([(18, -2.4, .3), (48.6, -1.2, .3), (49.3, -.05, .1), (17.6, -.05, .1)]), 7.2, x=0), 'parlak', g, pah=.25)
        P = np.array([(-8, 5.6), (-20, 9.6), (-40, 13.2), (-68, 14.2), (-96, 12.4), (-116, 9.6), (-126, 8.8)], float); p = egri(np.stack([np.full(len(P), 0.) + x * np.array([1, .6, 0, 0, 0, 0, 0]), -P[:, 0], s * P[:, 1]], 1) * .001, 44); w = np.linspace(0, 1, 44)
        E(boru('demir', p[:14], .0040, 16), 'celikk', g, pah=0); r = np.interp(w, [.12, .16, .24, .55, .86, .97, 1], [.0044, .0062, .0056, .0063, .0058, .0056, .0040]); k = w >= .12; E(boru('kilif', p[k], r[k], 22), 'boyak', g, pah=0)
        for a in (.30, .36, .42): i = int(a * 43); E(boru('halka', p[i:i + 2], .0062, 22), 'boyasiyah', g, pah=0) # tutma yivleri
    E(silindir('percin', nk(0, -5.6, 0), nk(0, 5.6, 0), 5.4, 26, .8), 'parlak', 'govde', pah=0); E(silindir('percin2', nk(0, -6.0, 0), nk(0, 6.0, 0), 2.6, 18, .4), 'celikk', 'govde', pah=0)
    d = R0; yan = np.array([1., 0, 0]); one = np.cross(d, yan); one /= np.linalg.norm(one) # one: kablonun aşağı kıvrıldığı yön
    ust = egri(np.array([TEL + d * a + yan * b + one * c for a, b, c in ((-KES, 0, 0), (-.045, .0006, 0), (-.020, 0, .0003), (0, 0, 0), (.012, .0010, 0), (.024, .0052, .001), (.031, .0125, .003))]), 40)
    alt = egri(np.array([TEL + d * a + yan * b + one * c for a, b, c in ((-KES, 0, 0), (-.085, -.0008, 0), (-.110, -.0050, -.002), (-.160, -.020, -.010), (-.230, -.040, -.014), (-.330, -.050, -.008))]), 48)
    for i, m in enumerate(('kkirmizi', 'kmavi', 'ksari')):
        E(boru('ust%d' % i, ust, .00165, 14), m, 'tela%d' % i, pah=0); E(boru('ustb%d' % i, np.stack([ust[0] - d * .0016, ust[0] + d * .002]), .0008, 10), 'pirinc', 'tela%d' % i, pah=0)
        E(boru('alt%d' % i, alt, .00165, 14), m, 'telb%d' % i, pah=0); E(boru('altb%d' % i, np.stack([alt[0] + d * .0016, alt[0] - d * .002]), .0008, 10), 'pirinc', 'telb%d' % i, pah=0)
    S.nokta.update(tel=TEL, kes=TEL - d * KES, uc=yer(40, 0, 0)); return S
if __name__ == '__main__':
    if 'boya' in sys.argv: temiz(); sb.hazirla(pense(), acilar_=((-128, 22), (118, 30)), uz=.62); sys.exit()
    t = time.time(); temiz(); S = pense(); n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l); print(len(S.l), 'parça', n, 'üçgen', round(time.time() - t, 1), 'sn', flush=True); onizle(S, '/tmp/pense.jpg', ((-110, 24, .52, (-38, 0, 0)), (90, 8, .52, (-38, 0, 0))), w=900, h=480, orn=14)
