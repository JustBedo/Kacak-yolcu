# Karambit "Pençe": kendi tasarımımız. Şam çeliği kıvrık bıçak, pirinç balçak ve perçin, ceviz kabza, işaret parmağı halkası
# Köken: halkanın merkezi. f: kabza boyunca bıçağa doğru, z: parmak (keskin, iç bükey) tarafı, x: yan yüz
from silahalet import *
import silahboya as sb
from malzeme import Nokta
import karambit_olcu as ko
from karambit_olcu import C_, T_, N_, UZUN, S_BAL, HALKA_IC, HALKA_DIS
_c, _s, _n = ko._c, ko._s, ko._n
_e = None
def egriYer(p):
    """nokta (m) -> (orta çizgi boyunca mm, çizgiden iç bükey tarafa mm)"""
    global _e
    if _e is None: _e = cKDTree(_c)
    q = np.stack([-p[:, 1], p[:, 2]], 1) * 1000; i = _e.query(q)[1]; return _s[i], ((q - _c[i]) * _n[i]).sum(1)
def _kp(x, a, b): from scipy.interpolate import PchipInterpolator; return PchipInterpolator(a, b)(x)
kes_ = lambda w: _kp(w, [0, .10, .30, .55, .78, .92, 1], [13.2, 15.0, 14.6, 11.8, 7.4, 3.6, .25]) # keskin taraf
sirt_ = lambda w: _kp(w, [0, .10, .30, .55, .78, .92, 1], [13.6, 13.2, 12.0, 9.2, 5.2, 2.3, .25]) # sırt
kal_ = lambda w: _kp(w, [0, .5, .85, 1], [4.6, 4.2, 2.6, .5])
def kesit(ad, s, P):
    """orta çizgi boyunca kesitler: P[i] = [(n, x)]"""
    c, n = C_(s), N_(s); H = np.stack([np.stack([p[:, 1], -(c[i, 0] + n[i, 0] * p[:, 0]), c[i, 1] + n[i, 1] * p[:, 0]], 1) for i, p in enumerate(P)]) * .001; o = loft(ad, H, True, (True, True)); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def bicak():
    w = np.r_[np.linspace(0, .9, 86), np.linspace(.91, 1, 14)]; s = S_BAL - 4 + w * (UZUN - S_BAL + 4); P = []
    for u in w:
        a, b, k = float(kes_(u)), float(sirt_(u)), float(kal_(u)) / 2; g = (a + b) * float(np.interp(u, [0, .05, .11, .5, 1], [.12, .16, .56, .60, .62])); sw = float(np.interp(u, [.30, .42, .9, 1], [.0, 1., 1., 1.])); sp = float(np.interp(u, [0, .3, .42, 1], [.8, .8, .34 * (a + b), .30 * (a + b)])); ks = k * (1 - .62 * sw) * .92; bv = min(1.7, .22 * (a + b)); m = min(k, .55) if u > .06 else k * .9; m = min(m, k * .8)
        sag = [(-b, ks), (-b + sp, k), (a - g, k), (a - bv, m), (a, .05)]; P.append(np.array(sag + [(q, -x) for q, x in sag[::-1]]))
    o = kesit('bicak', s, P); L = []
    for i in range(6): q = S_BAL + 8.5 + i * 2.5; u = (q - S_BAL + 4) / (UZUN - S_BAL + 4); c = C_(q) - N_(q) * (float(sirt_(u)) + .35); L.append(torna2('ç%d' % i, [(0, 1.0), (14, 1.0)], nk(c[0], -7, c[1]), nk(c[0], 7, c[1]), 14))
    return isle(o, *L)
kabu = lambda s: _kp(s, [16, 26, 36, 47, 58, 68.5, 79, 90, 100, 106], [8.6, 12.4, 10.6, 13.0, 10.9, 13.1, 11.0, 13.4, 12.9, 12.9]) # parmak yuvaları
kabd = lambda s: _kp(s, [16, 26, 45, 65, 85, 106], [8.8, 11.4, 13.2, 13.8, 13.3, 13.4])
kabx = lambda s: _kp(s, [16, 24, 45, 65, 88, 106], [4.6, 5.9, 7.1, 7.3, 6.8, 6.2])
def plaka(ad, s0, s1, pay, kal, boyun=0):
    s = np.linspace(s0, s1, 90); c, n = C_(s), N_(s); boy = 5.2 * np.clip((25 - s) / 12, 0, 1) ** 1.6 * boyun; u = c + n * (kabu(np.maximum(s, 16)) + pay + boy)[:, None]; d = c - n * (kabd(np.maximum(s, 16)) + pay + boy)[:, None]; return yanProfil(ad, [tuple(q) for q in np.concatenate([u, d[::-1]])], kal)
def karambit():
    S = Silah('karambit'); E = S.ekle
    b = E(bicak(), 'sam', pah=0); b.data.set_sharp_from_angle(angle=3.6 * D2); b['olc'] = 1.25
    E(plaka('oz', 13, S_BAL, .55, 3.6, 1), 'satin', pah=.35); E(plaka('ara', 21, S_BAL - 2, .22, 5.4), 'pirinc', pah=.12)
    # ceviz yanaklar: tek dolgun gövde, özün kenarı arasından görünür
    s = np.linspace(21.5, S_BAL - 1, 90); f = np.linspace(0, 2 * np.pi, 44, endpoint=False); us = 2.35; P = []
    for q in s:
        uc = min(1., ((q - 21.5) / 3.2 + .02)) ** .5; x = kabx(q) * (.72 + .28 * uc); c_, s_ = np.cos(f), np.sin(f); n = np.where(c_ > 0, kabu(q) * uc, kabd(q) * uc) * np.sign(c_) * np.abs(c_) ** (2 / us); P.append(np.stack([n, x * np.sign(s_) * np.abs(s_) ** (2 / us)], 1))
    E(kesit('ceviz', s, P), 'ceviz', pah=0)
    # balçak: üç boğumlu pirinç
    s = np.linspace(S_BAL - 4.5, S_BAL + 5.5, 41); P = []
    for q in s:
        t = (q - S_BAL + 4.5) / 10; r = .55 + .75 * np.clip(np.minimum(t, 1 - t) / .10, 0, 1) ** .5 - .55 * np.exp(-((t - .34) / .045) ** 2) - .55 * np.exp(-((t - .66) / .045) ** 2); u3 = 3.0; c_, s_ = np.cos(f), np.sin(f); n = np.where(c_ > 0, 13.4 + r, 13.6 + r) * np.sign(c_) * np.abs(c_) ** (2 / u3); P.append(np.stack([n, (5.3 + r) * np.sign(s_) * np.abs(s_) ** (2 / u3)], 1))
    E(kesit('balcak', s, P), 'pirinc', pah=0)
    # halka: dolgun, iç yüzü yuvarlak
    a = np.linspace(0, 2 * np.pi, 96, endpoint=False); g = np.linspace(0, 2 * np.pi, 26, endpoint=False); rm = (HALKA_IC + HALKA_DIS) / 2; rr = (HALKA_DIS - HALKA_IC) / 2; cg, sg = np.cos(g), np.sin(g); H = np.zeros((96, 26, 3))
    for i, t in enumerate(a): q = rm + rr * np.sign(cg) * np.abs(cg) ** (2 / 2.5); H[i] = np.stack([3.5 * np.sign(sg) * np.abs(sg) ** (2 / 2.5), -(q * np.cos(t)), q * np.sin(t)], 1) * .001
    h = loft('halka', H, True, (False, False), True); bm = bmesh.new(); bm.from_mesh(h.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(h.data); bm.free(); E(h, 'satin', pah=0)
    # perçinler ve ortadaki süslü perçin
    for q in (31.5, 89.5):
        c = C_(q); x = float(kabx(q)); E(torna2('perc', [(0, 2.2), (.35, 2.6), (2 * x - .05, 2.6), (2 * x + .3, 2.2)], nk(c[0], -x - .12, c[1]), nk(c[0], x + .2, c[1]), 26), 'pirinc', pah=0)
    c = C_(61.); x = float(kabx(61.)); E(torna2('orta1', [(0, 3.7), (.3, 4.1), (2 * x, 4.1), (2 * x + .3, 3.7)], nk(c[0], -x - .10, c[1]), nk(c[0], x + .2, c[1]), 30), 'pirinc', pah=0); E(torna2('orta2', [(0, 3.1), (2 * x + .5, 3.1)], nk(c[0], -x - .18, c[1]), nk(c[0], x + .32, c[1]), 30), 'lastik', pah=0)
    for k in range(6): d = 1.95 * np.array([math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)]); E(torna2('n%d' % k, [(0, .62), (2 * x + .62, .62)], nk(c[0] + d[0], -x - .24, c[1] + d[1]), nk(c[0] + d[0], x + .38, c[1] + d[1]), 12), 'pirinc', pah=0)
    E(torna2('n9', [(0, .85), (2 * x + .62, .85)], nk(c[0], -x - .24, c[1]), nk(c[0], x + .38, c[1]), 14), 'pirinc', pah=0); S.nokta['halka'] = np.zeros(3); S.nokta['uc'] = yer(C_(UZUN)[0], 0, C_(UZUN)[1]); return S
G = gurultu
def sam(c):
    """Şam çeliği: katmanların eş yükselti çizgileri; ağız ince bilenmiş ve parlak"""
    s, n = egriYer(c.p); u = np.clip((s - S_BAL + 4) / (UZUN - S_BAL + 4), 0, 1); a = kes_(u); ag = yum(1.75, 1.60, a - n) * yum(.045, .06, u); p = c.p; L = 3.4 * G(p * [1, 1, 1.0], .019, 2, 401) + 1.05 * G(p, .0062, 2, 402) + .22 * G(p, .0021, 2, 403) + np.abs(p[:, 0]) * 1000 * .85; b = .5 + .5 * np.sin(L * 6.2832 * 1.35); ince = .5 + .5 * np.sin(L * 6.2832 * 4.05 + 1.); t = yum(.22, .78, b) * (.86 + .14 * ince); g1, g3 = G(p, .012, 4, 404), G(p, .0007, 2, 405); kz = G(np.stack([p[:, 0], p[:, 1] * .15, p[:, 2]], 1), .0009, 2, 406)
    A = np.float32([.135, .130, .126]) * (1 - t)[:, None] + np.float32([.53, .52, .50]) * t[:, None]; A = A * (1 + .06 * g1 + .04 * g3)[:, None]; r = .43 * (1 - t) + .23 * t + .03 * g1; h = .0000075 * t + .0000015 * g3; A = A * (1 - ag)[:, None] + np.float32([.70, .69, .675]) * ((1 + .05 * kz) * ag)[:, None]; r = r * (1 - ag) + (.15 + .03 * kz) * ag; k = c.cuk; A = A * (1 - .45 * k)[:, None]; return A * (.75 + .25 * c.ao)[:, None], np.clip(r + .15 * k, .08, 1), .97 + 0 * r, h * (1 - ag)
def satin(c):
    p = c.p; g1, g2 = G(p, .02, 4, 411), G(p * [.2, 1, 1], .0008, 2, 412); w = np.clip(c.disb * 1.1 + .2 * g1, 0, 1); cz = sb.cizik(c, 413, (1, .3, .3), .60); a = np.float32([.33, .325, .315]) * (1 + .08 * g1 + .08 * g2)[:, None]; a = a * (1 + .5 * yum(.5, 1, w) + .35 * cz)[:, None]; return sb.bitir(c, a, .33 + .06 * g1 + .05 * g2 - .10 * yum(.5, 1, w), .98 + 0 * g1, .000006 * g2 - .00001 * cz, .55, '2a2119', .03)
def ceviz(c):
    """yağlı ceviz: koyu damar, budak dalgası, kenarda elden açılmış renk"""
    p = c.p; s, n = egriYer(p); q = np.stack([p[:, 0], s * .001 * .07 + .0016 * G(p, .02, 2, 421), n * .001 + .0022 * G(p, .024, 2, 422)], 1); g1, g2, g3 = G(q, .0042, 4, 423), G(q, .0013, 3, 424), G(q * [1, .6, 1], .0005, 2, 425); t = np.clip(.5 + .6 * g1 + .28 * g2, 0, 1); a = srgb('6e4526') * t[:, None] + srgb('24130a') * (1 - t)[:, None]; por = yum(.40, .9, g3); a = a * (1 - .35 * por)[:, None]; w = yum(.35, 1., c.disb * 1.1 + .25 * G(p, .012, 3, 426)); a = a * (1 + .35 * w)[:, None]; return sb.bitir(c, a, .36 + .05 * g2 + .12 * por, 0 * t, -.00003 * por, .45, '1c1009', .02)
def pirinc(c):
    g1, g2 = G(c.p, .010, 4, 431), G(c.p, .0009, 2, 432); pat = np.clip(c.cuk * 1.1 + .35 * yum(.1, .9, g1), 0, 1); a = np.float32([.70, .47, .18]) * (1 - .62 * pat)[:, None] * (1 + .06 * g2)[:, None]; return sb.bitir(c, a, .24 + .07 * g1 + .20 * pat, 1 + 0 * g1, .000006 * g2, .5, '1c120a', .02)
sb.SM.update(sam=sam, satin=satin, ceviz=ceviz); SM_P = sb.SM['pirinc']; sb.SM['pirinc'] = pirinc
RENK.update(sam=((.40, .39, .38), .25, 1.), satin=((.33, .325, .315), .32, 1.), ceviz=((.12, .06, .03), .4, 0))
if __name__ == '__main__':
    t = time.time(); temiz(); S = karambit(); print(len(S.l), 'parça', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in S.l), 'üçgen', 'boy', round(UZUN, 1), round(time.time() - t, 1), 'sn', flush=True)
    if 'hizli' in sys.argv: onizle(S, CIK + 'karambit.jpg', ((-90, 4, .42), (60, 25, .42)), w=1100, h=620, orn=24, mm=70)
    else: sb.boyaSilah(S, int(os.environ.get('W', '2048'))); sb.yazSilah(S); sb.bak3(S, CIK + 'karambit_d.jpg', acilar_=((-90, 4, .42), (60, 25, .42)), mm=70)
    print('toplam', round(time.time() - t, 1))
