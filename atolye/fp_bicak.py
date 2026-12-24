# Karambit: birinci şahıs tutuşu ve hareketleri. El önde gider, bıçak ya avuçta kilitli ya da işaret parmağının çevresinde döner
from fp_tufek import *
import karambit_olcu as ko
AD = 'karambit'
TUT0 = dict(thumb=(34, 26, 34, 4, 0), index=(42, 58, 22, 3), middle=(58, 84, 44, 0), ring=(60, 84, 44, 0), pinky=(62, 80, 44, 0))
DON = dict(thumb=(36, 34, 44, -4, 0), index=(16, 20, 12, 0), middle=(74, 92, 52, 0), ring=(78, 94, 54, 0), pinky=(80, 92, 54, 0)) # döndürürken: işaret parmağı uzun, ötekiler kapalı
ACK = dict(thumb=(6, 14, 14, -14, 0), index=(26, 34, 16, 0), middle=(26, 40, 22, 0), ring=(30, 42, 24, 0), pinky=(34, 42, 24, 0)) # bıçak avuca girip çıkarken
GARD = dict(thumb=(20, 22, 26, 4, 0), index=(34, 48, 26, 2), middle=(42, 54, 30, 0), ring=(48, 56, 32, 0), pinky=(52, 56, 32, -3))
def tutusCoz(I, psi=12, yat=8, f0=41., uz_=.074, bas=TUT0):
    """ters tutuş: serçe parmak bıçak tarafında, işaret parmağının orta boğumu halkanın içinde"""
    S = SilahOrgu(AD); p, y = S.birles(); al = Alan(p, y, (-.045, -.135, -.060), (.045, .034, .052), .0018); E = elNesne(I, 'r'); c = ko.C_(f0); c2 = V(0, -c[0], c[1]) * .001; X, il = V(1, 0, 0), V(0, 0, 1); k, s = np.cos(psi * D2), np.sin(psi * D2); u = k * il - s * X; n = k * X + s * il; t = V(0, 1, 0); q = yat * D2; u2 = np.cos(q) * u + np.sin(q) * t; M = c2 - n * .0078; H0 = elYeri(E, M, u2, n, (uz_, .022)); j = lambda a: E.p0[E.no[a]]
    hed = [('index_02_r', j('index_02_r'), V(-.0125, 0, .0015), 1.5), ('index_03_r', j('index_03_r'), V(.0115, 0, -.0005), 1.5)]; d = dict(avuc=1.0, middle_01_r=.5, middle_02_r=.9, middle_03_r=.9, ring_01_r=.5, ring_02_r=.9, ring_03_r=.9, pinky_01_r=.4, pinky_02_r=.8, pinky_03_r=.8, thumb_03_r=.35); H, A, b = coz(E, al, H0, dict(bas), hedef=hed, degsin=d, sert=2.6); return E, H, A, b
def cer(yer, u, n):
    """bıçağın avuçtaki yeri: yer = halkanın merkezi (göz ekseninde), u = yumruğun baktığı yön (keskin taraf), n = avuç içinin baktığı yön"""
    u = birim(np.asarray(u, float)); n = np.asarray(n, float); n = birim(n - u * (n @ u)); return mat(np.stack([n, np.cross(u, n), u], 1), yer)
def tutuslar(yeniden=False):
    f = CIKTI + f'tutus_{AD}.npz'; I = Iskelet()
    if not os.path.exists(f) or yeniden: E, H, A, b = tutusCoz(I); print('karambit', b); np.savez(f, H=H, kabza_H=H, **{'A_' + k: np.array(v, float) for k, v in A.items()})
    q = np.load(f); E = elNesne(I, 'r'); L = elNesne(I, 'l'); A = {p: tuple(q['A_' + p]) for p in PARMAK}; return I, dict(tut=Tutus(q['H'], E.yerel(A)[0]), don=E.yerel(DON)[0], ack=E.yerel(ACK)[0], gard=L.yerel(GARD)[0], gevsek=L.yerel(SERBEST)[0])
def _spl(t, z, X):
    from scipy.interpolate import PchipInterpolator; return PchipInterpolator(z, X)(np.clip(t, z[0], z[-1]))
class Bicak:
    """anahtarlar: el = [(zaman, yer, u, n)]; donus = [(zaman, tur)]; s = [(zaman, 0 avuçta .. 1 parmakta)]; par = [(zaman, tut, ack, don)]; sol = [(zaman, bilek yeri, u, n, gevşeklik)]"""
    OMUZ = dict(r=V(-.215, .02, -.26), l=V(.215, .03, -.27)); EV = dict(r=V(-.300, -.120, -.420), l=V(.330, -.100, -.430)) # dirseklerin duruş yeri
    def __init__(s, I, T): s.I, s.T = I, T; s.E = elNesne(I, 'r'); s.L = elNesne(I, 'l')
    def rot(s, t, z, M):
        q = matq(np.array(M)); 
        for i in range(1, len(q)):
            if q[i] @ q[i - 1] < 0: q[i] *= -1
        return qmat(birim(_spl(t, z, q)))
    def klip(s, ad, sure, el, donus=None, sk=None, par=None, sol=None, dongu=False, olay=None, ek=None, omuz=None, ev=None, lim=36., yaz=True):
        fps = 60; F = int(round(sure * fps)) + (0 if dongu else 1); t = np.arange(F) / fps; z = np.array([a[0] for a in el], float); C = [cer(*a[1:4]) for a in el]; B = np.zeros((F, 4, 4)); B[:, 3, 3] = 1; B[:, :3, 3] = _spl(t, z, np.array([c[:3, 3] for c in C])); B[:, :3, :3] = s.rot(t, z, [c[:3, :3] for c in C])
        if ek is not None: dy, da = ek(t); B[:, :3, :3] = Rz(da[:, 0]) @ Rx(-da[:, 1]) @ Ry(da[:, 2]) @ B[:, :3, :3]; B[:, :3, 3] += dy
        T = s.T; HR = B @ T['tut'].H; q0, q1, q2 = matq(T['tut'].Q), matq(T['ack']), matq(T['don']); P_ = np.array(par or [(0, 1, 0, 0)], float); w = _spl(t, P_[:, 0], P_[:, 1:]) if len(P_) > 1 else np.repeat(P_[:, 1:], F, 0); w = np.maximum(w, 0); w /= w.sum(1, keepdims=True); q1 = q1 * np.where((q1 * q0).sum(-1, keepdims=True) < 0, -1, 1); q2 = q2 * np.where((q2 * q0).sum(-1, keepdims=True) < 0, -1, 1); Q = qmat(birim(np.einsum('f,kq->fkq', w[:, 0], q0) + np.einsum('f,kq->fkq', w[:, 1], q1) + np.einsum('f,kq->fkq', w[:, 2], q2)))
        W = B.copy(); E = s.E
        if sk:
            S_ = np.array(sk, float); sv = np.clip(_spl(t, S_[:, 0], S_[:, 1]), 0, 1); D = np.array(donus, float); th = _spl(t, D[:, 0], D[:, 1]) * 2 * np.pi; hiz = np.gradient(th, 1 / fps)
            # işaret parmağının orta boğumu (el ekseninde): halka onun çevresinde döner
            j1, j2, j3 = [E.no[f'index_0{k}_r'] for k in (1, 2, 3)]; b1 = E.p0[j1]; b2 = b1 + uygula(Q[:, j1], E.p0[j2] - E.p0[j1]); b3 = b2 + uygula(Q[:, j2], E.p0[j3] - E.p0[j2]); b2, b3 = [uygula(HR[:, :3, :3], x) + HR[:, :3, 3] for x in (b2, b3)]; e = birim(b3 - b2); m = b2 * .62 + b3 * .38
            for f in range(F):
                if sv[f] < 1e-4: continue
                xk = B[f, :3, 0]; ax = np.cross(xk, e[f]); sn = np.linalg.norm(ax); R0 = (eks(birim(ax), np.arctan2(sn, xk @ e[f])) if sn > 1e-6 else np.eye(3)) @ B[f, :3, :3]; y0 = np.cross(e[f], V(0, 0, 1)); y0 = birim(y0) if np.linalg.norm(y0) > .1 else V(1, 0, 0); yalpa = eks(birim(np.cos(th[f]) * y0 + np.sin(th[f]) * np.cross(e[f], y0)), .07 * min(1, abs(hiz[f]) / 12)); R = yalpa @ eks(e[f], th[f]) @ R0; kut = uygula(R, V(0, -.86, .5)); c = m[f] + kut * .0040 * min(1, abs(hiz[f]) / 10); M = mat(R, c); a = sv[f]; a = a * a * (3 - 2 * a); q = slerp(matq(B[f, :3, :3])[None], matq(R)[None], np.array([a]))[0]; W[f, :3, :3] = qmat(q[None])[0]; W[f, :3, 3] = B[f, :3, 3] * (1 - a) + c * a
        # sol el: gevşek yumruk, dengede
        so = sol or _sol((0, (0, 0, 0), 0)); z = np.array([a[0] for a in so], float); L = s.L; HH = []
        for a in so: u, n = birim(V(*a[2])), V(*a[3]); n = birim(n - u * (n @ u)); R = ikiEksen(u, n) @ ikiEksen(L.u, L.n).T; HH.append((np.array(a[1], float), R))
        HL = np.zeros((F, 4, 4)); HL[:, 3, 3] = 1; Rl = s.rot(t, z, [h[1] for h in HH]) if len(so) > 1 else np.repeat(HH[0][1][None], F, 0); pl = _spl(t, z, np.array([h[0] for h in HH])) if len(so) > 1 else np.repeat(HH[0][0][None], F, 0); HL[:, :3, :3] = Rl; HL[:, :3, 3] = pl - uygula(Rl, L.p0[0]); gv = _spl(t, z, np.array([a[4] for a in so], float)) if len(so) > 1 else np.full(F, so[0][4]); QL = qmat(slerp(np.repeat(matq(T['gard'])[None], F, 0), np.repeat(matq(T['gevsek'])[None], F, 0), np.repeat(np.clip(gv, 0, 1)[:, None], 16, 1)))
        if ek is not None: HL[:, :3, 3] += dy * .8
        P = FP(s.I, F); P.W = W; om = dict(s.OMUZ, **(omuz or {})); ev_ = _spl(t, np.array([k[0] for k in ev], float), np.array([k[1] for k in ev], float)) if ev else s.EV['r']; bur = np.degrees(P.kolDirsek('r', HR, Q, ev_, om['r'], lim=lim)); b = np.degrees(P.kolDirsek('l', HL, QL, s.EV['l'], om['l'])); P.ek = {}; P.t = t; bil = [np.degrees(np.arccos(np.clip((birim(P.G[:, s.I.no['hand_' + k], :3, 3] - P.G[:, s.I.no['lowerarm_' + k], :3, 3]) * birim(P.G[:, s.I.no['middle_01_' + k], :3, 3] - P.G[:, s.I.no['hand_' + k], :3, 3])).sum(1), -1, 1))) for k in 'rl']
        if yaz: oyuna.klip(f'fp_{AD}_{ad}', P.G, fps, dongu, {'silah': W}, olay=olay)
        print(f'{ad}: {F} kare, bilek en çok sağ {bil[0].max():.0f} sol {bil[1].max():.0f}, burulma {bur.min():.0f}..{bur.max():.0f} / {b.min():.0f}..{b.max():.0f}', flush=True); return P
DUR_ = ((-.176, -.325, -.128), (-.05, .32, .96), (.50, .84, -.22))
SOL_ = (.215, -.36, -.338), (-.30, -.62, .72), (-.70, -.10, -.55)
def _sol(*k): return [(t, tuple(np.add(SOL_[0], d)), SOL_[1], SOL_[2], g) for t, d, g in k]
def dur(b): return b.klip('dur', 4., [(0,) + DUR_, (4,) + DUR_], dongu=True, ek=lambda t: (np.stack([.0016 * np.sin(np.pi * t / 2 + .7), .0010 * np.sin(np.pi * t / 2), .0030 * np.sin(np.pi * t / 2)], 1), np.stack([.35 * np.sin(np.pi * t / 2 + 1.1), .55 * np.sin(np.pi * t / 2 + .3), .45 * np.cos(np.pi * t / 2)], 1)))
def cek(b):
    """alttan gelirken işaret parmağında iki tur döner, bilek dönerken avuca oturur"""
    el = [(0, (-.190, -.340, -.400), (.10, -.20, .97), (.80, -.55, -.10)), (.17, (-.118, -.420, -.125), (.14, -.16, .98), (.74, -.67, 0)), (.44, (-.100, -.428, -.070), (.16, -.12, .98), (.72, -.69, 0)), (.60, (-.128, -.395, -.082), (.06, -.12, .99), (.98, .10, 0)), (.76, (-.176, -.322, -.130), (-.05, .36, .93), (.48, .85, -.26)), (1.0,) + DUR_]
    return b.klip('cek', 1.0, el, donus=[(0, -2.45), (.10, -2.08), (.46, -.28), (.57, -.04), (.64, 0), (1, 0)], sk=[(0, 1), (.48, 1), (.63, 0), (1, 0)], par=[(0, 0, .1, 1), (.42, 0, .1, 1), (.51, 0, 1, .1), (.59, .3, .8, 0), (.68, 1, 0, 0), (1, 1, 0, 0)], sol=_sol((0, (.035, .12, -.12), .5), (.45, (.010, .03, -.015), .3), (1., (0, 0, 0), 0)), olay=[(0, 'k_cek')])
def vur1(b):
    """sağdan sola kanca: keskin taraf önde, bıçak aşağı bakar"""
    el = [(0,) + DUR_, (.075, (-.262, -.300, -.058), (-.05, -.20, .97), (.85, .50, .10)), (.130, (-.112, -.425, -.026), (.70, -.55, .45), (.55, .75, -.35)), (.175, (.058, -.430, -.050), (.95, -.05, .05), (.10, .92, -.38)), (.235, (.170, -.360, -.165), (.86, .30, -.05), (-.25, .88, -.40)), (.34, (.010, -.330, -.205), (.30, .35, .89), (.35, .90, -.25)), (.47,) + DUR_]
    return b.klip('vur1', .47, el, lim=66., olay=[(.045, 'k_savur')], sol=_sol((0, (0, 0, 0), 0), (.17, (.035, .06, -.04), 0), (.47, (0, 0, 0), 0)))
def vur2(b):
    """sağ alttan sol yukarı yırtma"""
    el = [(0,) + DUR_, (.080, (-.225, -.285, -.235), (-.10, -.25, .96), (.55, .80, .20)), (.135, (-.110, -.430, -.105), (.10, -.55, .83), (.50, .78, .42)), (.180, (-.025, -.430, .045), (.35, -.10, .93), (.55, .82, -.10)), (.240, (.025, -.350, .105), (.62, .45, .64), (.45, .55, -.75)), (.35, (-.110, -.325, -.050), (.18, .40, .90), (.62, .72, -.35)), (.47,) + DUR_]
    return b.klip('vur2', .47, el, lim=50., olay=[(.05, 'k_savur')], sol=_sol((0, (0, 0, 0), 0), (.17, (.02, .03, -.03), 0), (.47, (0, 0, 0), 0)))
def agir(b):
    """yukarıdan çapraz, bütün kolla"""
    el = [(0,) + DUR_, (.17, (-.290, -.250, .015), (-.35, .05, .94), (.70, .70, .15)), (.245, (-.268, -.280, .058), (-.10, -.30, .95), (.80, .55, .25)), (.305, (-.090, -.490, .015), (.62, -.72, .20), (.55, .60, -.55)), (.350, (.075, -.470, -.115), (.86, -.12, -.40), (.05, .84, -.54)), (.42, (.190, -.350, -.262), (.80, .30, -.30), (-.35, .82, -.45)), (.54, (.120, -.325, -.300), (.60, .45, .20), (-.10, .90, -.40)), (.74, (-.095, -.322, -.188), (.12, .38, .91), (.50, .80, -.30)), (1.0,) + DUR_]
    return b.klip('agir', 1.0, el, lim=66., olay=[(.14, 'k_savuragir')], sol=_sol((0, (0, 0, 0), 0), (.22, (-.045, -.04, .093), 0), (.36, (.055, .12, -.03), 0), (1., (0, 0, 0), 0)))
def incele(b):
    """kaldır, parmakta üç tur, avuca al; yüzünü ışığa çevir, bileği döndürüp öbür yüzünü göster, iki tur daha ve yerine"""
    G_ = (-.082, -.425, -.052), (.28, -.06, .96), (.42, -.89, .10)
    el = [(0,) + DUR_, (.26, (-.120, -.370, -.095), (.05, -.05, 1.), (.98, .12, 0)), (.50,) + G_, (1.36, (-.076, -.420, -.044), (.24, -.02, .97), (.46, -.87, .08)), (1.56, (-.092, -.385, -.066), (.08, -.05, 1.), (.98, .10, 0)), (1.80, (-.094, -.318, -.072), (-.12, .16, .98), (.30, .95, -.12)), (2.40, (-.086, -.310, -.062), (.02, -.02, .99), (.02, .99, .02)), (2.90, (-.090, -.318, -.066), (-.10, .22, .95), (.42, .88, -.18)), (3.18, (-.062, -.345, -.062), (.02, -.10, .99), (.97, .15, 0)), (3.44, (-.012, -.335, -.066), (.08, -.16, .97), (.25, -.95, -.18)), (4.02, (-.004, -.328, -.060), (-.04, -.05, .99), (-.05, -.98, -.05)), (4.34, (-.070, -.410, -.056), (.24, -.08, .96), (.42, -.89, .05)), (4.86, (-.092, -.420, -.062), (.18, -.10, .98), (.66, -.75, 0)), (5.04, (-.126, -.392, -.082), (.06, -.12, .99), (.98, .10, 0)), (5.22, (-.176, -.322, -.130), (-.05, .36, .93), (.48, .85, -.26)), (5.5,) + DUR_]
    return b.klip('incele', 5.5, el, donus=[(0, 0), (.26, 0), (.46, .35), (.76, 1.50), (1.06, 2.58), (1.30, 2.94), (1.44, 3.), (4.16, 3.), (4.32, 3.30), (4.80, 4.74), (4.96, 4.97), (5.05, 5.), (5.5, 5.)], sk=[(0, 0), (.24, 0), (.40, 1), (1.34, 1), (1.52, 0), (4.12, 0), (4.27, 1), (4.88, 1), (5.04, 0), (5.5, 0)], par=[(0, 1, 0, 0), (.16, 1, 0, 0), (.26, .1, 1, .1), (.40, 0, .1, 1), (1.26, 0, .1, 1), (1.38, 0, 1, .1), (1.48, .3, .8, 0), (1.58, 1, 0, 0), (4.02, 1, 0, 0), (4.13, .1, 1, .1), (4.26, 0, .1, 1), (4.80, 0, .1, 1), (4.90, 0, 1, .1), (4.99, .3, .8, 0), (5.08, 1, 0, 0), (5.5, 1, 0, 0)], sol=_sol((0, (0, 0, 0), 0), (.5, (.03, .06, -.08), .4), (4.9, (.03, .06, -.08), .4), (5.5, (0, 0, 0), 0)), olay=[(.26, 'k_don1'), (4.16, 'k_don2')])
KLIP = dict(dur=dur, cek=cek, vur1=vur1, vur2=vur2, agir=agir, incele=incele)
def serit(B, P, yol_, kareler, w=640, h=360, sutun=4):
    from PIL import Image, ImageDraw; L = []; satir = (len(kareler) + sutun - 1) // sutun; im = Image.new('RGB', (w * sutun, h * satir))
    for i, f in enumerate(kareler): x = Image.fromarray(np.asarray(B.ciz(P, int(f), w=w, h=h, tekrar=1)).astype('uint8')); ImageDraw.Draw(x).text((5, 3), f'{f / 60:.2f}', fill=(255, 255, 0)); im.paste(x, ((i % sutun) * w, (i // sutun) * h))
    if im.width > 1920: im = im.resize((1920, im.height * 1920 // im.width), Image.LANCZOS)
    im.save(yol_, quality=90)
if __name__ == '__main__':
    I, T = tutuslar('yeni' in sys.argv); b = Bicak(I, T); B = Bak(AD, os.environ.get('KIM', 'savunan')) if 'bak' in sys.argv else None
    for k in KLIP:
        if k in sys.argv or 'hepsi' in sys.argv:
            P = KLIP[k](b)
            if B: n = int(os.environ.get('KARE', '20')); serit(B, P, f'/tmp/fp_kb_{k}.jpg', np.linspace(0, P.F - 1, n).round())
