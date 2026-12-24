# Tabancalar: birinci şahıs tutuşları (iki el) ve hareketleri
from fp_tufek import *
KABZA_EL = dict(thumb=(22, 12, 16, -4, 0), index=(14, 34, 20, 0), middle=(50, 72, 42, 0), ring=(53, 74, 43, 0), pinky=(55, 74, 43, 0))
DESTEK_EL = dict(thumb=(6, 6, 8, -6, 0), index=(40, 60, 34, 0), middle=(42, 62, 35, 0), ring=(44, 62, 36, 0), pinky=(46, 62, 36, 0)) # sağ elin parmaklarının üstüne kapanır
SARJOR_EL = dict(thumb=(24, 14, 16, 0, 0), index=(16, 48, 30, 0), middle=(26, 66, 40, 0), ring=(32, 70, 42, 0), pinky=(36, 70, 42, 0))
CEK_EL = dict(thumb=(26, 22, 16, 10, 0), index=(48, 40, 20, 0), middle=(50, 42, 22, 0), ring=(52, 42, 22, 0), pinky=(54, 42, 22, 0)) # sürgüyü üstten kavrama
EKSEN = (0, .27, -.963)
TAB = dict( # ölçüler (mm): en, sürgü üstü z'si, geri kayma yolu; oyun ayarları
    kumru=dict(gen=31, ust=45.4, yol=.044, tepme=.013, kalkis=3.6, cek=.65, dol=2.2, yer=V(-.098, -.350, -.124), aci=V(2.6, .4, -3)),
    serce=dict(gen=31, ust=44.4, yol=.042, tepme=.015, kalkis=4.4, cek=.60, dol=2.3, yer=V(-.098, -.338, -.123), aci=V(2.6, .4, -3)),
    sahin=dict(gen=34, ust=53.4, yol=.050, tepme=.030, kalkis=8.5, cek=.75, dol=2.2, yer=V(-.100, -.345, -.134), aci=V(2.6, .2, -3)))
def elOrgu(I, E, H, A, sinir=.115):
    """kapanmış elin örgüsü (silah ekseninde): öteki elin de çarpacağı yüzey"""
    g = ElGoster(I); P, N, _, F = g.ciz(E, H, A); F = np.asarray(F, int); m = (np.linalg.norm(P - (H[:3, :3] @ E.y['middle_01_' + E.q] + H[:3, 3]), axis=1) < sinir)[F].all(1); return P, F[m]
def tutuslar(ad, yeniden=False):
    f = CIKTI + f'tutus_{ad}.npz'; I = Iskelet()
    if os.path.exists(f) and not yeniden: q = np.load(f); return I, {k[:-2]: Tutus(q[k], q[k[:-2] + '_Q']) for k in q.files if k.endswith('_H')}
    t0 = time.time(); S = SilahOrgu(ad); t = TAB[ad]; p, y = S.birles(); T = {}; E = elNesne(I, 'r'); te = S.nokta['tetik']
    H, A, b, _ = kabza(E, Alan(p, y, (-.085, -.17, -.15), (.085, .10, .07)), EKSEN, tuple(te + V(0, -.0035, 0)), (0, .007, -.004), 34, 20, orta=(0, -.012, -.045), yari=t['gen'] * .0005 + .003, A0=KABZA_EL); T['kabza'] = Tutus(H, E.yerel(A)[0]); print(ad, 'kabza', b); T['parmakDuz'] = Tutus(H, E.yerel(dict(A, index=(2, 10, 6, 3)))[0])
    ps, fs = elOrgu(I, E, H, A); L = elNesne(I, 'l'); al = Alan(np.concatenate([p, ps]), np.concatenate([y, fs + len(p)]), (-.09, -.16, -.16), (.10, .10, .07)); H2, A2, b, _ = kabza(L, al, EKSEN, None, None, -24, -14, orta=(0, -.020, -.052), yari=t['gen'] * .0005 + .0145, A0=DESTEK_EL, uz=.066, sert=2.8, tur=3); T['kundak'] = Tutus(H2, L.yerel(A2)[0]); print(ad, 'destek', b)
    pm, ym = S.birles(['sarjor']); al = Alan(pm, ym, (-.09, -.10, -.20), (.09, .12, .05)); d = pm[:, 2].min(); H3, A3, b, _ = kabza(L, al, EKSEN, None, None, 6, 40, orta=(0, (-.018 - d * .27) * 1. - .004, d + .030), yari=.0135, A0=SARJOR_EL, uz=.070); T['sarjor'] = Tutus(H3, L.yerel(A3)[0]); print(ad, 'şarjör', b)
    ps, fs = S.birles(); al = Alan(ps, fs, (-.10, -.16, -.02), (.10, .10, .14)); u = birim(V(-.90, -.30, -.10)); n = birim(V(-.08, .06, -1)); n = birim(n - u * (n @ u)); zt = t['ust'] * .001; H0 = elYeri(L, V(.004, -.016, zt + .010), u, n, (.082, .020)); M = isaret(L); H4, A4, b = coz(L, al, H0, CEK_EL, hedef=[M['basp'] + (V(.0136, -.008, zt - .013), 1.4), M['isaret'] + (V(-.0136, -.014, zt - .013), 1.4), M['orta'] + (V(-.0136, .000, zt - .013), 1.0)], degsin=dict(avuc=.2, index_03_l=.8, middle_03_l=.8, thumb_03_l=.8), sert=2.6); T['ustten'] = Tutus(H4, L.yerel(A4)[0]); print(ad, 'üstten', b, round(time.time() - t0, 1), 'sn', flush=True)
    np.savez(f, **{k + '_H': t.H for k, t in T.items()}, **{k + '_Q': t.Q for k, t in T.items()}); return I, T
def ayar(ad):
    t = TAB[ad]; S = SilahOrgu(ad); return dict(ad=ad, yer=t['yer'], aci=t['aci'], omuz=dict(r=V(-.205, .020, -.215), l=V(.205, .020, -.215)), kutup=dict(r=V(-.55, .10, -.82), l=V(.55, .06, -.82)), tepme=t['tepme'], kalkis=t['kalkis'], kurmaYolu=t['yol'], tetikEksen=tuple(S.nokta['tetik'] + V(0, .003, .017)), cekSure=t['cek'], doldurSure=t['dol'], agiz=S.birles(['sarjor'])[0][:, 2].min())
class Tabanca(Hareket):
    def ates(s):
        S = s.S; t = s.kur(.30); y = S['kurmaYolu']; k = yol(t, [(0, 0), (.016, y), (.030, y * .97), (.062, 0), (.30, 0)])[:, 0]; ka = S['kalkis']; g = S['tepme']; T0 = .13 if ka < 7 else .19; vur = lambda g_, gec=0.: darbe(t, gec, g_ / .432, T0 * .479, .5 / T0)
        s.silah(None, (np.stack([vur(-.0010), vur(g) + darbe(t, .062, -.0016, .03, 11), vur(g * .34, .003)], 1), np.stack([vur(-.5, .003), vur(ka, .003) + darbe(t, .062, -.5, .035, 12), vur(-1.6, .002)], 1))); q = yol(t, [(0, 13), (.05, 13), (.13, 0), (.30, 0)])[:, 0]; return s.bitir(f"fp_{S['ad']}_ates", s.T['kundak'].H, s.T['kundak'].Q, sarjor=np.tile(np.eye(4), (s.F, 1, 1)), kurma=k, tetik=q)
    def cek(s):
        S, T = s.S, s.T; d = S['cekSure']; t = s.kur(d); K = [(0, (-.03, .13, -.24), (16, -52, 34)), (d * .34, (-.008, .018, -.030), (4, -7, 10)), (d * .56, (.001, -.012, .010), (-1., 3.4, -2.6)), (d * .78, (0, .002, -.002), (.2, -.6, .6)), (d, (0, 0, 0), (0, 0, 0))]; s.silah(K); H0 = mat(Rz(14), (.09, .13, -.13)) @ T['kundak'].H; Hl, Ql = tasi(t, d * .14, d * .62, H0, s.acik['l'], T['kundak'].H, T['kundak'].Q, (.03, -.01, -.02), s.acik['l'], .5); return s.bitir(f"fp_{S['ad']}_cek", Hl, Ql, sarjor=np.tile(np.eye(4), (s.F, 1, 1)), kurma=0 * t, tetik=0 * t, olay=[(d * .05, 'cek'), (d * .58, 'el')])
    def doldur(s, bos=False):
        """sağ baş parmak düğmeye basar, boş şarjör düşer; sol el kemerden yenisini getirip avuç içiyle oturtur"""
        S, T = s.S, s.T; d = S['doldurSure']; t = s.kur(d); k = d / 2.2; F = s.F; ku, sj = T['kundak'], T['sarjor']; eks_ = V(0, .27, -.963); ds, gl, ag, ot, bk = .34 * k, .74 * k, 1.02 * k, 1.17 * k, 1.42 * k # düşme, elde görünme, ağız, oturma, sürgü
        # şarjör: önce serbest düşüş, sonra elin getirdiği yenisi (kabza ekseni boyunca)
        sar = np.tile(np.eye(4), (F, 1, 1)); u = np.clip(t - ds, 0, None); dus = np.minimum(.12 * u + 4.4 * u * u, .9); m = t < gl - .08 * k; sar[m, :3, 3] = eks_[None] * np.minimum(dus, .115)[m, None] + V(0, 0, -1)[None] * np.maximum(dus - .115, 0)[m, None]; e = np.maximum(dus - .115, 0)[m]; sar[m, :3, :3] = Rx(e * 140.)
        P0 = V(0, -.010, S['agiz']); M = yol(t, [(0, -26, .150, .120, -.380), (gl - .08 * k, -26, .150, .120, -.380), (gl + .10 * k, -14, .055, .060, -.215), (ag, 0, .000, .031, -.112), (ot, 0, 0, 0, 0), (d, 0, 0, 0, 0)]); y = yol(t, [(0, 24), (gl, 22), (ag - .02 * k, 0), (d, 0)])[:, 0]; yeni = np.array([etrafinda(P0, Rx(a[0]) @ Ry(b), a[1:]) for a, b in zip(M, y)]); sar[~m] = yeni[~m]
        Hl = np.zeros((F, 4, 4)); Ql = np.zeros((F, 16, 3, 3)); el_ = yeni @ sj.H
        def dilim(x, y_, H, Q): q = (t >= x) & (t <= y_); Hl[q] = np.broadcast_to(H, (F, 4, 4))[q]; Ql[q] = np.broadcast_to(Q, (F, 16, 3, 3))[q]
        dilim(-1, .05 * k, ku.H, ku.Q); dilim(.05 * k, gl - .08 * k, *tasi(t, .05 * k, gl - .10 * k, ku.H, ku.Q, el_, sj.Q, (.040, .010, -.02), s.acik['l'], .8)); dilim(gl - .08 * k, ot + .06 * k, el_, sj.Q); dilim(ot + .06 * k, d + 1, *tasi(t, ot + .06 * k, 1.72 * k, sj.H, sj.Q, ku.H, ku.Q, (.055, .005, -.012), s.acik['l'], .55))
        W = [(0, (0, 0, 0), (0, 0, 0)), (.24 * k, (.016, .010, .046), (6, 16, -20)), (ds, (.022, .012, .058), (8, 21, -28)), (gl, (.026, .010, .063), (9, 23, -33)), (ag, (.026, .010, .062), (8.5, 22, -31)), (ot + .05 * k, (.022, .008, .058), (7, 19, -26)), (bk, (.012, .008, .036), (4, 11, -14)), (1.80 * k, (0, .001, -.001), (0, -.3, .3)), (d, (0, 0, 0), (0, 0, 0))]
        ya = np.zeros((F, 3)); aa = np.zeros((F, 3)); ya[:, 2] += darbe(t, ds - .01, .0035, .05, 7) + darbe(t, ot - .01, .012, .07, 6.5); aa[:, 1] += darbe(t, ds, 1.2, .06, 7) + darbe(t, ot - .01, 3.4, .08, 6); aa[:, 2] += darbe(t, ot - .01, -1.8, .08, 6); y_ = S['kurmaYolu']; kr = 0 * t
        if bos: kr = yol(t, [(0, y_), (bk, y_), (bk + .035, 0), (d, 0)])[:, 0]; ya[:, 1] += darbe(t, bk + .03, -.008, .05, 8); aa[:, 1] += darbe(t, bk + .03, -2.4, .06, 8)
        s.silah(W, (ya, aa)); kq, kd = matq(T['kabza'].Q), matq(T['parmakDuz'].Q); w = (YUM(.02, .16, t) * (1 - YUM(d * .78, d * .92, t)))[:, None].repeat(16, 1); Qr = qmat(slerp(np.broadcast_to(kq, (F, 16, 4)), np.broadcast_to(kd, (F, 16, 4)), w)); fi = sar.copy(); 
        if bos: fi[m, :3, 3] += (0, 0, -9)
        olay = [(.06 * k, 'el'), (ds - .02, 'cikar'), (ag - .02, 'tak'), (ot - .02, 'otur')] + ([(bk, 'birak')] if bos else []) + [(1.70 * k, 'el')]; return s.bitir(f"fp_{S['ad']}_doldur" + ('bos' if bos else ''), Hl, Ql, Qr, sarjor=sar, kurma=kr, tetik=0 * t, olay=olay, fisek=fi)
    def incele(s):
        """sol yüzünü göster, sol elle sürgüyü üstten biraz çekip yatağa bak, bırak, sağ yüzünü göster, yerine"""
        S, T = s.S, s.T; t = s.kur(4.2); ku, us = T['kundak'], T['ustten']; F = s.F; y_ = .017; A = (.050, -.015, .060), (34, 14, 26); B = (.040, -.010, .066), (22, 26, 8); C_ = (.030, -.010, .070), (-26, 16, 52); e = lambda a, dy=(0, 0, 0), da=(0, 0, 0): (tuple(np.add(a[0], dy)), tuple(np.add(a[1], da)))
        s.silah([(0, (0, 0, 0), (0, 0, 0)), (.14, (.003, .004, -.008), (-1, -2, 3)), (.52,) + e(A, (0, .003, .004), (1.5, 1, -2)), (.72,) + e(A), (1.15,) + e(A, (.003, .004, .002), (3, -2, 3)), (1.45,) + e(B), (2.05,) + e(B, (.002, .002, .002), (-2, 1.5, -2)), (2.30,) + e(B, (0, 0, 0), (0, 0, 0)), (2.70,) + e(C_, (0, -.003, .004), (-1.5, 1, 3)), (3.30,) + e(C_, (-.003, .004, .002), (-4, 3, -5)), (3.80, (-.001, -.004, .005), (.6, 1.4, -1.2)), (4.2, (0, 0, 0), (0, 0, 0))], (np.stack([0 * t, darbe(t, 2.16, -.004, .05, 8), 0 * t], 1), np.stack([0 * t, darbe(t, 2.16, -1.6, .06, 8), 0 * t], 1)))
        kr = yol(t, [(0, 0), (1.62, 0), (1.80, y_), (2.12, y_), (2.155, 0), (4.2, 0)])[:, 0]; Hu = np.tile(us.H, (F, 1, 1)); Hu[:, 1, 3] += yol(t, [(0, 0), (1.62, 0), (1.80, y_), (2.12, y_), (2.25, y_ + .006), (4.2, y_ + .006)])[:, 0]; Hl = np.zeros((F, 4, 4)); Ql = np.zeros((F, 16, 3, 3))
        def dilim(x, y, H, Q): q = (t >= x) & (t <= y); Hl[q] = np.broadcast_to(H, (F, 4, 4))[q]; Ql[q] = np.broadcast_to(Q, (F, 16, 3, 3))[q]
        dilim(-1, 1.05, ku.H, ku.Q); dilim(1.05, 1.60, *tasi(t, 1.05, 1.58, ku.H, ku.Q, Hu, us.Q, (.065, .010, .030), s.acik['l'], .8)); dilim(1.60, 2.13, Hu, us.Q); dilim(2.13, 9, *tasi(t, 2.13, 2.72, Hu, us.Q, ku.H, ku.Q, (.070, .020, .025), s.acik['l'], .8)); kq, kd = matq(T['kabza'].Q), matq(T['parmakDuz'].Q); w = (YUM(.03, .25, t) * (1 - YUM(3.8, 4.1, t)))[:, None].repeat(16, 1); Qr = qmat(slerp(np.broadcast_to(kq, (F, 16, 4)), np.broadcast_to(kd, (F, 16, 4)), w))
        return s.bitir(f"fp_{S['ad']}_incele", Hl, Ql, Qr, sarjor=np.tile(np.eye(4), (F, 1, 1)), kurma=kr, tetik=0 * t, olay=[(.10, 'el'), (1.60, 'el'), (1.74, 'cekme'), (2.13, 'birak'), (2.70, 'el')])
def hepsi(ad, yeniden=False): I, T = tutuslar(ad, yeniden); H = Tabanca(I, T, ayar(ad)); return dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur(), doldurbos=H.doldur(True))
if __name__ == '__main__':
    for ad in [a for a in sys.argv[1:] if a in TAB]:
        P = hepsi(ad, 'yeni' in sys.argv)
        if 'bak' in sys.argv: B = Bak(ad, 'savunan' if ad == 'kumru' else 'saldiran'); [seritCiz(B, P[k], f'/tmp/fp_{ad}_{k}.jpg', n, 4) for k, n in dict(dur=1, ates=8, cek=8, incele=16, doldur=16, doldurbos=8).items()]
