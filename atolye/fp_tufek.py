# Birinci şahıs hareketleri: şarjörlü uzun silahlar için ortak zaman çizelgeleri
from fp import *
import oyuna
YUM = lambda a, b, t: (lambda s: s * s * s * (s * (6 * s - 15) + 10))(np.clip((np.asarray(t, float) - a) / (b - a), 0, 1))
def darbe(t, t0, gen, sure=.10, frek=5.): s = np.maximum(np.asarray(t, float) - t0, 0); return gen * np.exp(-s / sure) * np.sin(2 * np.pi * frek * s) * (t >= t0)
def etrafinda(p, R, d=(0, 0, 0)): M = np.eye(4); M[:3, :3] = R; M[:3, 3] = p - R @ p + np.asarray(d, float); return M
def seri(K, t):
    """K: [(zaman, (sola, geri, yukarı) m, (sola dönüş, burun yukarı, yatış) derece)] -> yumuşak"""
    a = yol(t, [(k[0],) + tuple(k[1]) + tuple(k[2]) for k in K]); return a[:, :3], a[:, 3:]
def _avuc(q='l'): E = elNesne(Iskelet() if not _E_ else _E_[0], q); return E.p0[0] + E.u * .055 + E.n * .02
_E_ = []
def tasi(t, a, b, H0, Q0, H1, Q1, ara=(0, 0, 0), acik=None, acg=.8, el='l'):
    """a-b arasında bir tutuştan ötekine: avuç yay çizer, parmaklar ortada açılır"""
    s = YUM(a, b, t); c = _avuc(el); H0, H1, Q0, Q1 = [np.broadcast_to(x, (len(t),) + np.shape(x)[-n:]) for x, n in ((H0, 2), (H1, 2), (Q0, 3), (Q1, 3))]; H = np.zeros((len(t), 4, 4)); H[:, 3, 3] = 1; H[:, :3, :3] = qmat(slerp(matq(H0[:, :3, :3]), matq(H1[:, :3, :3]), s)); p0, p1 = [uygula(h[:, :3, :3], c) + h[:, :3, 3] for h in (H0, H1)]; p = p0 * (1 - s)[:, None] + p1 * s[:, None] + np.asarray(ara, float) * (4 * s * (1 - s))[:, None]; H[:, :3, 3] = p - uygula(H[:, :3, :3], c); q0, q1 = matq(Q0), matq(Q1); w = np.repeat(s[:, None], 16, 1); q = slerp(q0, q1, w)
    if acik is not None: o = np.repeat((acg * np.sin(np.pi * np.clip((t - a) / (b - a), 0, 1)) ** 1.2)[:, None], 16, 1); q = slerp(q, np.broadcast_to(matq(acik), q.shape), o)
    return H, qmat(q)
class Hareket:
    """bir silahın birinci şahıs hareketleri; S: ayarlar"""
    def __init__(s, I, T, S): s.I, s.T, s.S = I, T, S; _E_[:] = [I]; s.acik = _acik(I)
    def kur(s, sure, fps=60, dongu=False): F = int(round(sure * fps)) + (0 if dongu else 1); s.t = np.arange(F) / fps; s.F = F; s.P = FP(s.I, F); s.fps = fps; return s.t
    def silah(s, K=None, ek=None):
        t = s.t; S = s.S; y, a = (np.zeros((s.F, 3)), np.zeros((s.F, 3))) if K is None else seri(K, t); y, a = y + S['yer'], a + S['aci']
        if ek is not None: y, a = y + ek[0], a + ek[1]
        s.P.W = cerceve(y, a); return s.P.W
    def bitir(s, ad, Hl, Ql, Qr=None, dongu=False, sarjor=None, kurma=None, tetik=None, olay=None, omuz=None, kutup=None, Hr=None, fisek=None):
        P, T, S = s.P, s.T, s.S; Qr = T['kabza'].Q if Qr is None else Qr; Hr = T['kabza'].H if Hr is None else Hr; om = dict(S['omuz'], **(omuz or {})); ku = dict(S['kutup'], **(kutup or {})); a = P.kol('r', P.W @ Hr, Qr, om['r'], ku['r']); b = P.kol('l', P.W @ Hl, Ql, om['l'], ku['l']); ek = {'silah': P.W}
        if sarjor is not None: ek['silah/sarjor'] = sarjor; ek['silah/fisek'] = sarjor if fisek is None else fisek
        if kurma is not None: m = np.tile(np.eye(4), (s.F, 1, 1)); m[:, :3, 3] = np.asarray(S.get('kurmaYon', (0, 1, 0)), float) * np.asarray(kurma)[:, None]; ek['silah/mekanizma'] = m
        if tetik is not None: ek['silah/tetik'] = np.array([etrafinda(np.array(S['tetikEksen'], float), Rx(-q)) for q in tetik])
        P.ek = {k: v for k, v in ek.items() if k != 'silah'}; oyuna.klip(ad, P.G, s.fps, dongu, ek, olay=olay); print(ad, s.F, 'kare, kol gerilme', a.max().round(2), b.max().round(2), flush=True); return P
    # ---- hazır hareketler
    def dur(s):
        t = s.kur(4., 30, True); w = 2 * np.pi * t / 4; s.silah(None, (np.stack([.0009 * np.sin(w + .8), 0 * t, .0018 * np.sin(w)], 1), np.stack([.12 * np.sin(w + 1.), .18 * np.sin(w), .14 * np.cos(w)], 1))); return s.bitir(f"fp_{s.S['ad']}_dur", s.T['kundak'].H, s.T['kundak'].Q, dongu=True, sarjor=np.tile(np.eye(4), (s.F, 1, 1)), kurma=0 * t, tetik=0 * t)
    def ates(s):
        """mekanizma, tetik ve geri tepmenin her atışta aynı olan bölümü: silah omza vurur, dirsekler esner; rastgele payı ve seri atışta birikmeyi oyundaki yaylar ekler"""
        S = s.S; t = s.kur(.25); k = yol(t, [(0, 0), (.022, S['kurmaYolu']), (.034, S['kurmaYolu'] * .96), (.078, 0), (.25, 0)])[:, 0]; T0 = S.get('tepmeSure', .094); vur = lambda g, gec=0.: darbe(t, gec, g / .432, T0 * .479, .5 / T0) # bir atışta geri gidip döner: tepe g, T0'da sıfır
        ge, ka = S.get('tepme', .020), S.get('kalkis', 1.5); s.silah(None, (np.stack([vur(-.0012), vur(ge) + darbe(t, .078, -.0022, .03, 11), vur(ge * .13, .004)], 1), np.stack([vur(-.35, .004), vur(ka, .004) + darbe(t, .078, -.35, .035, 13), vur(-1.1, .002)], 1))); q = yol(t, [(0, 12), (.05, 12), (.12, 0), (.25, 0)])[:, 0]; return s.bitir(f"fp_{S['ad']}_ates", s.T['kundak'].H, s.T['kundak'].Q, sarjor=np.tile(np.eye(4), (s.F, 1, 1)), kurma=k, tetik=q)
    def cek(s):
        S, T = s.S, s.T; d = S['cekSure']; t = s.kur(d); K = [(0, (-.05, .10, -.24), (20, -42, 28)), (d * .30, (-.012, .02, -.035), (6, -6, 9)), (d * .52, (.002, -.012, .012), (-1.2, 2.6, -2.0)), (d * .74, (0, .003, -.002), (.3, -.5, .5)), (d, (0, 0, 0), (0, 0, 0))]; s.silah(K); H0 = mat(Rz(6), (.035, .09, -.20)) @ T['kundak'].H; Hl, Ql = tasi(t, d * .06, d * .54, H0, s.acik['l'], T['kundak'].H, T['kundak'].Q, (.022, .01, -.015), s.acik['l'], .5); g = 1 - YUM(d * .10, d * .62, t)[:, None]; om = dict(l=S['omuz']['l'] + g * V(.0, .14, -.27)); ku = dict(l=birim(S['kutup']['l'] * (1 - g) + V(.42, .25, -.87) * g)); return s.bitir(f"fp_{S['ad']}_cek", Hl, Ql, sarjor=np.tile(np.eye(4), (s.F, 1, 1)), kurma=0 * t, tetik=0 * t, omuz=om, kutup=ku, olay=[(d * .05, 'cek'), (d * .5, 'el')])
    def incele(s):
        """silahı kaldırıp önce sol yüzünü, sonra çevirip sağ yüzünü ve üstünü gösterir; iki el de yerinde kalır, dirsekler silahla birlikte gezer"""
        S, T = s.S, s.T; t = s.kur(4.4); A, B = S['inceleSol'], S['inceleSag']; e = lambda a, dy=(0, 0, 0), da=(0, 0, 0): (tuple(np.add(a[0], dy)), tuple(np.add(a[1], da)))
        K = [(0, (0, 0, 0), (0, 0, 0)), (.16, (.004, .004, -.010), (-1, -1.5, 3)), (.62,) + e(A, (0, .004, .004), (1.5, 1, -2)), (.80,) + e(A), (1.55,) + e(A, (.004, .006, .003), (2.5, -2.5, 3)), (1.72,) + e(A, (.002, .004, -.004), (1.5, -2, 1)), (2.28,) + e(B, (0, -.004, .004), (-1.5, 1, 4)), (2.48,) + e(B), (3.35,) + e(B, (-.004, .006, .002), (-5, 3, -7)), (3.52,) + e(B, (-.002, .002, -.005), (-3, 2, -4)), (4.02, (-.002, -.004, .006), (.8, 1.2, -1.2)), (4.4, (0, 0, 0), (0, 0, 0))]
        s.silah(K); oms = {q: S['omuz'][q] + np.stack([yol(t, [(0, 0, 0, 0), (.62,) + tuple(A[2][q]), (1.72,) + tuple(A[2][q]), (2.28,) + tuple(B[2][q]), (3.52,) + tuple(B[2][q]), (4.1, 0, 0, 0), (4.4, 0, 0, 0)])], 0)[0] for q in 'lr'}
        P = s.bitir(f"fp_{S['ad']}_incele", T['kundak'].H, T['kundak'].Q, qmat(slerp(np.broadcast_to(matq(T['kabza'].Q), (s.F, 16, 4)), np.broadcast_to(matq(T['parmakDuz'].Q), (s.F, 16, 4)), (YUM(.05, .35, t) * (1 - YUM(4.0, 4.3, t)))[:, None].repeat(16, 1))), sarjor=np.tile(np.eye(4), (s.F, 1, 1)), kurma=0 * t, tetik=0 * t, omuz=oms, olay=[(.12, 'el'), (1.80, 'el'), (3.85, 'el')])
        no = s.I.no; print('bilek', {q: np.degrees(np.arccos(np.clip((birim(P.G[:, no['hand_' + q], :3, 3] - P.G[:, no['lowerarm_' + q], :3, 3]) * birim(P.G[:, no['middle_01_' + q], :3, 3] - P.G[:, no['hand_' + q], :3, 3])).sum(1), -1, 1)))[[0, 48, 90, 137, 149, 200, 264]].round(0).tolist() for q in 'lr'}); return P
    def doldur(s, bos=False):
        S, T = s.S, s.T; d = S['doldurSure']; u = lambda *a: tuple(x * d / 2.4 for x in a); t = s.kur(d); sj, ku_, ko = T['sarjor'], T['kundak'], T.get('kol'); P_ = np.array(S['sarjorMil'], float); ac_ = S.get('sarjorAci', -24.)
        sol = bos and 'kolSol' in T; vurus = bos and ('mandal' in T or sol); eski = bos; bos = bos and not vurus
        if sol: a, b, c, e, f, g, h, i, j, k = u(.04, .30, .44, .70, .86, 1.10, 1.30, 1.58, 1.73, 2.12) # uzan, tut, çık, dışarı, geri, ağız, otur, sol el kolda, çekildi, kundakta
        elif vurus: a, b, c, e, f, g, h, i, j, k = u(.04, .30, .44, .72, .88, 1.14, 1.34, 1.62, 1.70, 2.12) # uzan, tut, çık, dışarı, geri, ağız, otur, el havada, mandala vurdu, kundakta
        elif bos: a, b, c, e, f, g, h, i, j, k = u(.04, .30, .44, .70, .86, 1.10, 1.30, 1.60, 1.76, 2.12) # uzan, çevir, çık, dışarı, geri, ağız, otur, sağ el kolda, çekildi, kabzada
        else: a, b, c, e, f, g, h, i, j, k = u(.06, .40, .58, .92, 1.10, 1.42, 1.68, 1.84, 2.30, 2.30)
        # şarjör: (zaman, dönüş açısı, sol, geri, yukarı) silah ekseninde
        M = yol(t, [(0, 0, 0, 0, 0), (b, 0, 0, 0, 0), (c, ac_, 0, -.004, -.006)] + ([(c + (e - c) * .22, ac_, .002, -.006, -.050)] if S.get('acikKalir') else []) + [(c + (e - c) * .35, ac_ * 1.1, .020, -.012, -.085), (e, ac_ * .4, .13, .10, -.44), (f, ac_ * .4, .13, .08, -.44), (g - (g - f) * .30, ac_ * 1.25, .022, -.030, -.105)] + ([(g - (g - f) * .16, ac_, .003, -.008, -.056)] if S.get('acikKalir') else []) + [(g, ac_, .0, -.005, -.008), (g + (h - g) * .35, ac_ * .92, 0, -.001, -.001), (h, 0, 0, 0, 0), (d, 0, 0, 0, 0)]); sar = np.array([etrafinda(P_, Rx(m[0]), m[1:]) for m in M])
        F = s.F; Hl = np.zeros((F, 4, 4)); Ql = np.zeros((F, 16, 3, 3)); el_ = sar @ sj.H
        def dilim(x, y, H, Q): m = (t >= x) & (t <= y); Hl[m] = np.broadcast_to(H, (F, 4, 4))[m]; Ql[m] = np.broadcast_to(Q, (F, 16, 3, 3))[m]
        dilim(-1, a, ku_.H, ku_.Q); dilim(a, b, *tasi(t, a, b, ku_.H, ku_.Q, sj.H, sj.Q, (.055, .01, -.035), s.acik['l'], .75)); dilim(b, h + .02, el_, sj.Q); ge = S['kurmaYolu']
        kr = 0 * t; Hr = None; fi = None
        if sol: # sol el soldaki kurma kolunu çekip bırakır
            Hm = np.tile(T['kolSol'].H, (F, 1, 1)); Hm[:, 1, 3] += yol(t, [(0, 0), (i + .02, 0), (j, ge), (j + .06, ge + .006), (d, ge + .006)])[:, 0]; qm = T['kolSol'].Q; kr = yol(t, [(0, 0), (i + .02, 0), (j, ge), (j + .03, ge), (j + .075, 0), (d, 0)])[:, 0]; fi = sar.copy(); fi[t < (e + f) / 2, :3, 3] += (0, 0, -9)
            dilim(h + .02, i, *tasi(t, h + .04, i, sj.H, sj.Q, Hm, qm, (.045, .005, .020), s.acik['l'], .40)); dilim(i, j + .035, Hm, qm); dilim(j + .035, d + 1, *tasi(t, j + .035, k, Hm, qm, ku_.H, ku_.Q, (.050, .010, .0), s.acik['l'], .50))
        elif vurus: # el şarjörden mandalın önüne açılır, avuçla vurur, kundağa döner
            md = T['mandal']; Hm = np.tile(md.H, (F, 1, 1)); Hm[:, 0, 3] += yol(t, [(0, .058), (i, .050), (j, 0), (j + .05, -.001), (j + .12, .012), (d, .030)])[:, 0]; Hm[:, 2, 3] += yol(t, [(0, -.010), (i, -.004), (j, 0), (d, 0)])[:, 0]
            dilim(h + .02, i, *tasi(t, h + .04, i, sj.H, sj.Q, Hm, md.Q, (.045, .010, .010), s.acik['l'], .35)); dilim(i, j + .06, Hm, md.Q); dilim(j + .06, d + 1, *tasi(t, j + .06, k, Hm, md.Q, ku_.H, ku_.Q, (.05, 0, -.03), s.acik['l'], .40)); kr = yol(t, [(0, ge), (j, ge), (j + .045, 0), (d, 0)])[:, 0]; fi = sar.copy(); fi[t < (e + f) / 2, :3, 3] += (0, 0, -9)
        else: dilim(h + .02, d + 1, *tasi(t, h + .05, u(1.74)[0] if bos else j, sj.H, sj.Q, ku_.H, ku_.Q, (.06, 0, -.02), s.acik['l'], .45))
        if bos: # kurma kolunu sağ el çeker: kabzadan ayrılır, bilek düz kalır; o sırada silahı sol el taşır
            ks, kb = T['kolSag'], T['kabza']; bas = ge if S.get('acikKalir') else 0; kr = yol(t, [(0, bas), (i + .02, bas), (j, ge), (j + .035, ge), (j + .08, 0), (d, 0)])[:, 0]; Hk = np.tile(ks.H, (F, 1, 1)); Hk[:, 1, 3] += yol(t, [(0, 0), (i + .02, 0), (j, ge), (j + .05, ge + .006), (d, ge + .006)])[:, 0]
            fi = sar.copy(); fi[t < (e + f) / 2, :3, 3] += (0, 0, -9) # çıkan şarjör boş
        W = [(0, (0, 0, 0), (0, 0, 0)), (b * .85, (.016, -.040, .052), (3, 10, -20)), (c, (.020, -.040, .066), (3.5, 13.5, -29)), (e, (.016, -.030, .060), (2.5, 12, -33)), (f, (.016, -.030, .058), (2.5, 11.5, -33)), (g, (.022, -.038, .068), (3.5, 14, -29)), (h, (.018, -.036, .060), (3, 12, -23))]
        if bos: W += [(i, (.010, -.012, .046), (-.5, 6.5, 17)), (j, (.006, .012, .042), (.5, 5.5, 21)), (j + u(.12)[0], (.008, -.010, .038), (-.5, 7, 17)), (d * .94, (0, .001, -.001), (0, -.2, -.3)), (d, (0, 0, 0), (0, 0, 0))]
        elif sol: W += [(i, (.018, -.024, .050), (3.0, 9.0, -18)), (j, (.016, -.006, .046), (2.4, 9.6, -20)), (j + .09, (.012, -.020, .044), (1.8, 7.6, -15)), (j + u(.22)[0], (.007, -.009, .026), (.8, 4.4, -7)), (d * .94, (0, .001, -.001), (.1, -.2, .3)), (d, (0, 0, 0), (0, 0, 0))]
        elif vurus: W += [(i, (.020, -.022, .050), (3.5, 9, -20)), (j, (.018, -.022, .050), (3, 8.6, -19)), (j + .06, (.008, -.018, .046), (-.6, 7.4, -13)), (j + u(.2)[0], (.008, -.010, .028), (.6, 4.5, -7)), (d * .94, (0, .001, -.001), (.1, -.2, .3)), (d, (0, 0, 0), (0, 0, 0))]
        else: W += [(h + (d - h) * .35, (.008, -.010, .026), (1, 5, -7)), (d * .93, (0, .001, -.001), (.1, -.2, .3)), (d, (0, 0, 0), (0, 0, 0))]
        ya = np.zeros((F, 3)); aa = np.zeros((F, 3)); ya[:, 2] += darbe(t, c - .02, -.005, .07, 6) + darbe(t, h - .02, .009, .08, 6.5); aa[:, 1] += darbe(t, c - .03, -1.2, .08, 6) + darbe(t, h - .02, 2.2, .09, 6); aa[:, 2] += darbe(t, h - .02, -1.6, .09, 5.5)
        if bos: ya[:, 1] += darbe(t, j + .085, -.006, .06, 7); aa[:, 1] += darbe(t, j + .085, 1.0, .07, 7)
        if vurus and not sol: ya[:, 1] += darbe(t, j + .045, -.005, .06, 7); aa[:, 1] += darbe(t, j + .045, .9, .07, 7); aa[:, 2] += darbe(t, j, 1.8, .09, 6)
        s.silah(W, (ya, aa)); Qr = np.array(T['kabza'].Q); kq = matq(Qr); kd = matq(T['parmakDuz'].Q); w = (YUM(.02, .22, t) * (1 - YUM(d * .84, d * .98, t)))[:, None].repeat(16, 1); Qr = qmat(slerp(np.broadcast_to(kq, (F, 16, 4)), np.broadcast_to(kd, (F, 16, 4)), w)); 
        if bos:
            Hr = np.tile(kb.H, (F, 1, 1)); gd, qd = tasi(t, h + .02, i, kb.H, Qr, Hk, ks.Q, (-.035, .010, .015), s.acik['r'], .30, 'r'); dn, qn = tasi(t, j + .06, k, Hk, ks.Q, kb.H, Qr, (-.040, .010, .0), s.acik['r'], .35, 'r'); m = (t > h + .02) & (t <= i); Hr[m] = gd[m]; q0 = Qr.copy(); Qr[m] = qd[m]; m = (t > i) & (t <= j + .06); Hr[m] = Hk[m]; Qr[m] = ks.Q; m = t > j + .06; Hr[m] = dn[m]; Qr[m] = qn[m]
        olay = [(a, 'el'), (c - .03, 'cikar'), (g - .02, 'tak'), (h - .015, 'otur')] + ([(j - .03, 'cekme'), (j + .08, 'birak')] if bos else [(i + .02, 'cekme')] if sol else [(j - .01, 'birak')] if vurus else []) + [(d * .92, 'el')]
        return s.bitir(f"fp_{S['ad']}_doldur" + ('bos' if eski else ''), Hl, Ql, Qr, sarjor=sar, kurma=kr, tetik=0 * t, olay=olay, Hr=Hr, fisek=fi)
def _acik(I): return {q: elNesne(I, q).yerel(dict(thumb=(10, 10, 10, 10, 0), index=(14, 26, 16, 1), middle=(18, 32, 20, 0), ring=(22, 36, 22, -1), pinky=(24, 36, 22, -2)))[0] for q in 'lr'}
def seritCiz(B, P, yol_, n=16, sutun=4, w=480, h=270, bas=0., son=1.): k = np.linspace(bas * (P.F - 1), son * (P.F - 1), n).astype(int); tablo([B.ciz(P, f, w=w, h=h) for f in k], yol_, sutun)
