# Savunan karakter: bütün parçaları kurar, malzeme anahtarlarıyla listeler
from el import *; import bot as botm
DZ = .505
def sikP(x):
    z = x[:, 2]; s = np.full(len(x), 9.)
    for dz in (.068, -.066): s = np.minimum(s, np.where(np.abs(z - (DZ + dz)) < .014, .008, 9.))
    for q in (.862, .775): s = np.minimum(s, np.where((np.abs(z - q) < .018) & (x[:, 0] < 0), .007, 9.))
    return np.minimum(s, np.where((np.abs(z - DZ) < .09) & (x[:, 1] < -.03), .014, 9.))
def sikG(x, k, s): z = x[:, 2]; g = np.clip(np.interp(z, [1.06, 1.10, 1.38, 1.42], [0, 1, 1, 0]), 0, 1) * (k < .3) * (np.abs(x[:, 0]) < .16); return np.where(g > .5, .012, 9.)
class Parcalar:
    def __init__(s): s.l = []
    def ekle(s, P, grup):
        """P: {malzeme: [nesne]}. grup: doku takımı"""
        for k, l in P.items():
            for o in l: o['mal'] = k; o['grup'] = grup; s.l.append(o)
    def sec(s, grup): return [o for o in s.l if o['grup'] == grup]
def kur():
    v = govdeKur(); T = Parcalar(); b = parca('govde', v, yuzler({'body'})); A = alanKur('ust1', [b], (-.62, -.36, .90), (.62, .26, 1.56)); g = sakla('gomlek2', lambda: gomlek(v, A, sikma=sikG)); bo = sakla('bot1', lambda: botm.kalip(v)); by = aynala(bo, 'botL'); A2 = alanKur('alt1', [b, bo, by], (-.42, -.32, .10), (.42, .30, 1.12)); p = sakla('pantolon2', lambda: pantolon(v, None, A2, sikma=sikP)); bpy.data.objects.remove(b); bl = sakla('balaklava1', lambda: balaklava(v))
    # botlar
    uvAc(bo, dikis=dikisKenar(bo, lambda c: (c[:, 0] > np.interp(c[:, 1], [-.2, -.05, .05], [.197, .193, .188])).astype(int))); t, _ = botm.taban(bo); B = botm.botAyrinti(bo, t); B['deri'] = [bo]; B['taban'] = [t]; bpy.data.objects.remove(by)
    # eldiven
    e = eldiven(v); J, n = elCerceve(v); nm = normaller(e)
    # avuç / sırt dikişi
    c = noktalar(e); uvAc(e, dikis=dikisKenar(e, lambda q: elSirt(q, e, n, J))); E = eldivenParca(v, e); E['eldiven'] = [e]
    for D, gr in ((B, 'alt'), (E, 'ust')):
        for k in list(D):
            for o in list(D[k]):
                if k not in ('deri', 'eldiven') and 'metre' not in o.data.uv_layers: uvAc(o)
                D[k].append(aynala(o))
    T.ekle(B, 'alt'); T.ekle(E, 'ust'); T.ekle({'kumas': [p]}, 'alt'); T.ekle({'kumas': [g], 'orgu': [bl]}, 'ust'); gy = govdeYuzey(g, v); V, F, S = yelekKur(Yuzey(g), gy); T.ekle(V, 'yelek'); bc = bacaklar(p); T.ekle(kemerKur(gy, Yuzey(p), DZ, bc), 'alt'); T.ekle(cepler({'kumas': [], 'dokuma': []}, bc, gy), 'alt'); T.ekle(kolParca(Yuzey(g)), 'ust'); T.ekle({'dokuma': [yakaBant(g)]}, 'ust'); yb = Yuzey(bl); K, kk = kaskKur(yb); T.ekle(K, 'ust'); T.ekle(gozlukKur(kk, yb), 'ust'); T.ekle(kulaklikKur(v, yb), 'ust')
    for o in T.l:
        if 'metre' not in o.data.uv_layers: uvAc(o)
    return v, T
def yakaBant(g):
    """gömlek yakasının üst kenarına ribana bant (kesim tırtığını da örter)"""
    a = noktalar(g).astype(float)[kenarlik(g)]; b = a[a[:, 2] > 1.44]; b = b[np.hypot(b[:, 0], b[:, 1] + .035) < .13]; m = b.mean(0); f = np.arctan2(b[:, 0] - m[0], -(b[:, 1] - m[1])); t = np.linspace(-np.pi, np.pi, 72, endpoint=False); i = [np.argsort(np.abs((f - q + np.pi) % (2 * np.pi) - np.pi))[:5] for q in t]; h = np.array([b[k].mean(0) for k in i]); h = yum1(h, 10, True); n = birim(np.c_[h[:, 0] - m[0], h[:, 1] - m[1], 0 * h[:, 0]]); return kayis('yakabant', h - [0, 0, .005] - n * .0012, n, .017, .0034, True, seg=3)
