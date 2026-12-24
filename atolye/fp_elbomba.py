# El bombaları: birinci şahıs tutuşları ve hareketleri. Sağ el gövdeyi kavrar, başparmak maşada; sol el halkadan pimi çeker
from fp_tufek import *
ADLAR = ('he', 'flas', 'sis', 'yangin', 'molotof'); UZAK = (0, 0, -9)
YARI = dict(he=.0322, flas=.0228, sis=.0292, yangin=.0282, molotof=.0296)
KAVRA = dict(thumb=(16, 10, 14, -8, 0), index=(30, 46, 26, 0), middle=(34, 50, 28, 0), ring=(38, 52, 30, 0), pinky=(42, 52, 30, 0))
KANCA = dict(thumb=(24, 24, 20, 4, 0), index=(38, 74, 34, 2), middle=(66, 88, 46, 0), ring=(70, 90, 46, 0), pinky=(72, 90, 46, 0)) # işaret parmağı halkada, ötekiler yumruk
CAKMAK_EL = dict(thumb=(18, 26, 30, 6, 0), index=(48, 62, 34, 0), middle=(52, 66, 36, 0), ring=(56, 68, 38, 0), pinky=(58, 68, 38, 0))
def tutuslar(ad, yeniden=False):
    f = CIKTI + f'tutus_{ad}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    S = SilahOrgu(ad); p, y = S.birles([g for g in S.g if g not in ('halka', 'pim', 'sivi')]); R = YARI[ad]; T = {}; E = elNesne(I, 'r'); al = 30 * D2; n = V(np.cos(al), -np.sin(al), 0); ileri = V(-np.sin(al), -np.cos(al), 0); yt = 20 * D2; u = np.cos(yt) * ileri + V(0, 0, np.sin(yt)); zc = -.004 if ad != 'molotof' else -.012; M = V(0, 0, zc) - n * (R + .003); bas = V(.004, R + (.0052 if ad != 'molotof' else .001), .012); I_ = isaret(E)
    A0 = dict(KAVRA) if R > .026 else dict(KAVRA, index=(34, 58, 32, 0), middle=(40, 62, 34, 0), ring=(44, 64, 36, 0), pinky=(48, 64, 36, 0)); d = dict(avuc=1.2, **{k: .8 for k in E.kem[4:]}); d.update({'thumb_02_r': .4, 'thumb_03_r': .8})
    H, A, b = coz(E, Alan(p, y, (-.10, -.11, -.08), (.10, .11, .11)), elYeri(E, M, u, n, (.072, .022)), A0, hedef=[I_['basp'] + (bas, 1.0)], degsin=d, sert=2.5); T['kabza'] = Tutus(H, E.yerel(A)[0]); print(ad, 'kavrama', b, 'uz', round(float(np.linalg.norm(H[:3, :3] @ E.p0[0] + H[:3, 3])), 3))
    # sol işaret parmağının orta boğumu halkanın ortasında; halka yataya kalkmış durur
    L = elNesne(I, 'l'); Ak = KANCA; Q, Tk = L.yerel(Ak); goz = S.nokta['goz'] if 'goz' in S.nokta else V(.016, -.004, .06); mr = goz + V(.0135, .001, .001); un, nn = birim(V(-.86, -.36, .30)), V(-.20, .42, -.86); nn = birim(nn - un * (nn @ un)); Rk = ikiEksen(un, nn) @ ikiEksen(L.u, L.n).T; j2, j3 = L.no['index_02_l'], L.no['index_03_l']; o = Tk[j2] * .45 + Tk[j3] * .55; Hk = np.eye(4); Hk[:3, :3] = Rk; Hk[:3, 3] = mr - Rk @ o; T['kanca'] = Tutus(Hk, Q)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
def ayar(ad): return dict(ad=ad, yer=V(-.128, -.345, -.128), aci=V(14, 16, 14), omuz=dict(r=V(-.215, .03, -.25), l=V(.215, .03, -.25)), kutup=dict(r=V(-.62, .05, -.78), l=V(.60, .05, -.80)))
SOLYOK = mat(Rz(-20) @ Rx(-30), (.20, .10, -.42)) # sol elin ekran dışındaki yeri (göz ekseninde)
HAZIR = ((-.072, .075, .128), (-6, 34, -26)) # atmaya hazır duruş (duruşa göre)
class ElBomba(Hareket):
    def _bit(s, ad, Hl=None, Ql=None, Hr=None, Qr=None, dongu=False, olay=None, pim=None, halka=None, yok=None, omuz=None, kutup=None, goz_=True):
        """Hl göz ekseninde verilir. yok: bu andan sonra bomba elde değil"""
        P, T, S, F, t = s.P, s.T, s.S, s.F, s.t; om = dict(S['omuz'], **(omuz or {})); ku = dict(S['kutup'], **(kutup or {})); Qr = T['kabza'].Q if Qr is None else Qr; Hr = T['kabza'].H if Hr is None else Hr; a = P.kol('r', P.W @ Hr, Qr, om['r'], ku['r'])
        if Hl is None: Hl = np.tile(SOLYOK, (F, 1, 1)); Ql = s.acik['l']
        b = P.kol('l', Hl, Ql, om['l'], ku['l']); ek = {'silah': P.W}; bir_ = np.tile(np.eye(4), (F, 1, 1)); G = [g for g in SilahOrgu(S['ad']).g]
        for g in G: x = bir_.copy(); x = pim if g == 'pim' and pim is not None else halka if g == 'halka' and halka is not None else x; ek['silah/' + g] = x = x.copy(); x[t > (9e9 if yok is None else yok), :3, 3] = UZAK
        if yok is None: [ek.pop('silah/' + g) for g in G if g not in ('pim', 'halka')]
        P.ek = {k: v for k, v in ek.items() if k != 'silah'}; oyuna.klip(f"fp_{S['ad']}_{ad}", P.G, s.fps, dongu, ek, olay=olay); print(S['ad'], ad, F, 'kare, kol', a.max().round(2), b.max().round(2), flush=True); return P
    def _yokpim(s): return np.tile(mat(None, UZAK), (s.F, 1, 1))
    def dur(s):
        t = s.kur(4., 30, True); w = np.pi * t / 2; s.silah(None, (np.stack([.0014 * np.sin(w + .8), 0 * t, .0026 * np.sin(w)], 1), np.stack([.35 * np.sin(w + 1.), .45 * np.sin(w), .5 * np.cos(w)], 1))); return s._bit('dur', dongu=True)
    def cek(s):
        d = .52; t = s.kur(d); s.silah([(0, (-.05, .16, -.26), (26, -48, 40)), (d * .36, (-.010, .020, -.034), (5, -8, 12)), (d * .58, (.002, -.010, .012), (-1.5, 4, -3)), (d * .80, (0, .002, -.002), (.3, -.8, .8)), (d, (0, 0, 0), (0, 0, 0))]); return s._bit('cek', olay=[(.02, 'cek')])
    def pim(s):
        """sol el gelir, halkaya girer, pimi çekip iner; bomba omuz hizasına kalkar"""
        d = .56; t = s.kur(d); F = s.F; a, b, c = .17, .23, .33; y1, a1 = (.030, .012, .034), (6, 2, -8); s.silah([(0, (0, 0, 0), (0, 0, 0)), (a, y1, a1), (b, tuple(np.add(y1, (.001, 0, -.001))), tuple(np.add(a1, (0, 0, 1)))), (c, (.010, .016, .050), (1, 8, -14)), (d * .92, tuple(np.add(HAZIR[0], (0, .008, .004))), tuple(np.add(HAZIR[1], (0, 3, -1)))), (d,) + HAZIR]); g = s.gozN; k = YUM(.12, b, t); cv = YUM(b, c, t); ko = V(.055, .010, -.010)[None] * cv[:, None] + V(.02, .01, -.06)[None] * (YUM(b + .06, d, t))[:, None]
        # halka sarktığı yerden yataya kalkar, sonra pimle birlikte sola çıkar
        hk = np.stack([etrafinda(g, Ry(q)) for q in s.kalk * k]); tas = np.tile(np.eye(4), (F, 1, 1)); tas[:, :3, 3] = ko; tas[:, :3, :3] = Ry(24 * cv) if np.ndim(Ry(24 * cv)) == 3 else tas[:, :3, :3]; T = s.T['kanca']; Hh = s.P.W @ tas @ T.H; ev = np.tile(SOLYOK, (F, 1, 1)); H1, Q1 = tasi(t, .0, a, ev, s.acik['l'], Hh, T.Q, (.03, -.02, .02), s.acik['l'], .35); H2, Q2 = tasi(t, c, d, Hh, T.Q, ev, T.Q, (.05, .0, .0)); m = t > (a + c) / 2; H1[m], Q1[m] = H2[m], Q2[m]
        return s._bit('pim', H1, Q1, olay=[(b - .015, 'pim')], pim=tas, halka=tas @ hk)
    def hazir(s):
        t = s.kur(2., 30, True); w = np.pi * t; s.silah([(0,) + HAZIR, (2,) + HAZIR], (np.stack([.0012 * np.sin(w), .0010 * np.sin(2 * w), .0022 * np.sin(w + .6)], 1), np.stack([.3 * np.sin(w), .5 * np.sin(w + .4), .4 * np.cos(w)], 1))); y = s._yokpim(); return s._bit('hazir', dongu=True, pim=y, halka=y)
    def at(s):
        """omuz üstünden atış: geri kurulur, öne savrulur, parmaklar açılır"""
        d = .50; f = .165; t = s.kur(d); H_ = lambda dy, da: (tuple(np.add(HAZIR[0], dy)), tuple(np.add(HAZIR[1], da))); s.silah([(0,) + HAZIR, (.07,) + H_((-.012, .040, .020), (-4, 16, -6)), (f, (.018, -.185, .128), (10, -38, -14)), (.24, (.070, -.180, .010), (26, -84, 4)), (.34, (.085, -.040, -.160), (34, -104, 20)), (d, (.05, .12, -.34), (34, -96, 26))]); y = s._yokpim(); o = YUM(f - .03, f + .05, t) * (1 - .4 * YUM(.30, d, t)); Q = qmat(slerp(np.broadcast_to(matq(s.T['kabza'].Q), (s.F, 16, 4)), np.broadcast_to(matq(s.acik['r']), (s.F, 16, 4)), (o * .92)[:, None].repeat(16, 1))); om = dict(r=s.S['omuz']['r'] + np.stack([yol(t, [(0, 0, 0, 0), (f, .03, -.12, .06), (.34, .03, -.05, -.02), (d, 0, .04, -.10)])], 0)[0])
        return s._bit('at', Qr=Q, olay=[(.05, 'savur'), (f, 'firlat')], pim=y, halka=y, yok=f, omuz=om)
    def altat(s):
        """alttan atış: kol aşağı iner, öne kalkar"""
        d = .52; f = .235; t = s.kur(d); s.silah([(0,) + HAZIR, (.12, (-.030, .040, -.030), (-6, -34, 20)), (f, (.010, -.150, -.020), (8, 40, 34)), (.33, (.030, -.150, .060), (14, 74, 30)), (.42, (.03, -.02, -.10), (16, 40, 30)), (d, (.02, .10, -.32), (14, -10, 30))]); y = s._yokpim(); o = YUM(f - .03, f + .05, t) * (1 - .4 * YUM(.36, d, t)); Q = qmat(slerp(np.broadcast_to(matq(s.T['kabza'].Q), (s.F, 16, 4)), np.broadcast_to(matq(s.acik['r']), (s.F, 16, 4)), (o * .92)[:, None].repeat(16, 1)))
        return s._bit('altat', Qr=Q, olay=[(.13, 'savur'), (f, 'firlat')], pim=y, halka=y, yok=f, omuz=dict(r=s.S['omuz']['r'] + np.stack([yol(t, [(0, 0, 0, 0), (f, .02, -.08, .0), (d, 0, .04, -.06)])], 0)[0]))
    def incele(s):
        d = 3.4; t = s.kur(d); A = ((.040, -.004, .058), (34, 26, -10)); B = ((.052, .010, .066), (-58, 20, 16)); e = lambda a, dy=(0, 0, 0), da=(0, 0, 0): (tuple(np.add(a[0], dy)), tuple(np.add(a[1], da)))
        s.silah([(0, (0, 0, 0), (0, 0, 0)), (.45,) + e(A, (0, .003, .004), (2, 1, -2)), (.62,) + e(A), (1.25,) + e(A, (.003, .004, .002), (5, -3, 3)), (1.75,) + e(B, (0, -.003, .003), (-3, 1, 3)), (1.95,) + e(B), (2.65,) + e(B, (-.003, .004, .002), (-8, 4, -4)), (3.1, (-.002, -.003, .004), (1, 1, -1)), (d, (0, 0, 0), (0, 0, 0))]); return s._bit('incele', olay=[(.10, 'el'), (1.35, 'el')])
def kurH(I, T, ad):
    h = ElBomba(I, T, ayar(ad)); S = SilahOrgu(ad); h.gozN = S.nokta['goz'] if 'goz' in S.nokta else V(.0147, .0034, .06); h.kalk = 84.; return h
KLIPLER = ('dur', 'cek', 'pim', 'hazir', 'at', 'altat', 'incele')
if __name__ == '__main__':
    for ad in sys.argv[1].split(','): I, T = tutuslar(ad, 'yeni' in sys.argv); h = kurH(I, T, ad); [getattr(h, k)() for k in KLIPLER]
