# Malzemeler: her doku noktası için renk, pürüz, metal ve yükseklik. Hepsi hesapla üretilir, fotoğraf kullanılmaz.
from doku import *
from PIL import Image, ImageDraw, ImageFont
YAZI = '/home/user/calis/varlik/font/'
class Nokta: pass
def dikis(c, d0, aralik=.0036, dolu=.62, en=.00055):
    """kenardan d0 içeride dikiş: (iplik maskesi, oluk maskesi)"""
    o = np.exp(-((c.d - d0) / (en * 1.6)) ** 2); f = (c.s / aralik) % 1; return yum(en * 1.25, en * .55, np.abs(c.d - d0)) * (f < dolu), o
def aralik(x, p): return np.abs(((x / p) % 1) - .5) * 2
def toz(c, r, t='8d7d66'): t = srgb(t); r = np.clip(r, 0, 1)[:, None]; return lambda a: a * (1 - r) + t * r
def disbukey(c, olc): return np.clip(c.k * olc, 0, 1)
def ickey(c, olc): return np.clip(-c.k * olc, 0, 1)
def kumas(c, taban='2c323c', toz_=.6, dik=(.0035, .0098)):
    b = srgb(taban); g1, g2, g3 = gurultu(c.p, .30, 3, 1), gurultu(c.p, .035, 4, 2), gurultu(c.p, .0035, 2, 3); a = b * (1 + .13 * g1 + .07 * g2 + .05 * g3)[:, None]; dk, ik = yum(.05, .9, disbukey(c, .010)), yum(.05, .9, ickey(c, .010)); a = a * (1 + .34 * dk - .30 * ik)[:, None] + .006 * dk[:, None]
    kar_ = np.maximum(aralik(c.mt[:, 0], .0058), aralik(c.mt[:, 1], .0058)); rip = yum(.80, .97, kar_); a = a * (1 + .10 * rip)[:, None]; h = .00007 * rip + .00005 * g3
    kir = gurultu(c.p, .009, 2, 5); D0, S0 = c.d, c.s
    for f in range(c.df.shape[1]):
        c.d = np.abs(c.df[:, f]); c.s = c.ds[:, f] + 9.
        if not (c.d < .03).any(): continue
        a = a * (1 - .42 * np.exp(-(c.d / .0011) ** 2))[:, None]; h = h - .0006 * np.exp(-(c.d / .0012) ** 2) + .0010 * np.exp(-((c.d - .0060) / .0050) ** 2) + .00035 * kir * np.exp(-((c.d - .006) / .012) ** 2)
        for q in dik: i, o = dikis(c, q); a = a * (1 - .26 * o)[:, None]; a = a * (1 - i)[:, None] + (b * 1.6 + .012) * i[:, None]; h = h - .00030 * o + .00034 * i
    c.d, c.s = D0, S0; r = .90 - .05 * dk + .03 * g2
    t = toz_ * (yum(.62, .20, c.p[:, 2]) * (.10 + .16 * yum(-.2, .9, g1 + .6 * g2)) + .05 * yum(-.1, .9, g1) + .10 * np.exp(-((c.p[:, 2] - .50) / .09) ** 2) * yum(-.02, -.07, c.p[:, 1])); a = toz(c, t * (1 - .4 * ik))(a); a = a * (.62 + .38 * c.ao)[:, None]; return a, r, 0 * r, h
def kordura(c, taban='24272c', ton=0.):
    b = srgb(taban) * (1 + .10 * np.sin(c.id * 2.4))[:, None]; g1, g2, g3 = gurultu(c.p, .16, 3, 11), gurultu(c.p, .02, 4, 12), gurultu(c.p, .0024, 1, 13); w = np.sin(c.mt[:, 0] * 6.2832 / .0026) * np.sin(c.mt[:, 1] * 6.2832 / .0026); dk = yum(.03, .8, disbukey(c, .0032)); a = b * (1 + .10 * g1 + .08 * g2 + .10 * w + .10 * g3)[:, None]; a = a * (1 + .75 * dk * (.6 + .5 * g2))[:, None] + .010 * (dk * (.5 + .5 * g2))[:, None]; h = .00010 * w + .00008 * g3 + .0004 * gurultu(c.p, .028, 3, 14)
    i, o = dikis(c, .0046, .0042); a = a * (1 - .35 * o)[:, None]; a = a * (1 - i)[:, None] + (b * 2.3 + .02) * i[:, None]; h = h - .00035 * o + .00035 * i; t = .03 + .10 * yum(.35, .95, c.n[:, 2]) * yum(-.3, .7, g1 + .5 * g2) + .07 * (1 - c.ao) * yum(0, .8, g2); a = toz(c, t * .6)(a); a = a * (.55 + .45 * c.ao)[:, None]; return a, .88 - .06 * dk, 0 * w, h
def dokuma(c, taban='292c30'):
    b = srgb(taban); g1, g2 = gurultu(c.p, .10, 3, 21), gurultu(c.p, .003, 2, 22); u = np.sin(c.mt[:, 1] * 6.2832 / .0021 + .8 * np.sin(c.mt[:, 0] * 6.2832 / .0042)); a = b * (1 + .16 * u + .10 * g1 + .10 * g2)[:, None]; dk = yum(.05, .9, disbukey(c, .0016)); a = a * (1 + .55 * dk)[:, None]; kn = yum(.0026, .0012, c.d); a = a * (1 - .18 * kn)[:, None]; t = .02 + .05 * yum(0, .8, g1); a = toz(c, t)(a); a = a * (.55 + .45 * c.ao)[:, None]; return a, .80 - .05 * dk, 0 * u, .00016 * u + .00005 * g2
def plastik(c, taban='1d1e20', pur=.48):
    b = srgb(taban); g1, g2, g3 = gurultu(c.p, .05, 4, 31), gurultu(c.p, .0016, 2, 32), gurultu(c.p * [1, 6, 1], .02, 3, 33); dk = yum(.10, .9, disbukey(c, .0016) + .22 * g1); cz = yum(.62, .85, g3); a = b * (1 + .06 * g1)[:, None]; a = a * (1 + 1.1 * dk + .35 * cz)[:, None] + .006 * dk[:, None]; a = toz(c, .02 + .07 * (1 - c.ao) + .03 * yum(.4, 1, c.n[:, 2]))(a); return a * (.6 + .4 * c.ao)[:, None], pur + .07 * g1 + .10 * cz - .08 * dk, 0 * g1, .00003 * g2 - .00004 * cz
def metalBoya(c, taban='26282b', cip='9a9a98', pur=.42, esik=.55):
    b = srgb(taban); g1, g2 = gurultu(c.p, .02, 4, 41), gurultu(c.p, .0015, 2, 42); w = yum(esik, esik + .22, disbukey(c, .0014) + .30 * g1 + .10 * g2); a = b * (1 + .08 * g1)[:, None]; a = a * (1 - w)[:, None] + srgb(cip) * w[:, None]; return a * (.65 + .35 * c.ao)[:, None], pur + .08 * g1 - .10 * w, .85 * w + .10, .00002 * g2 - .00006 * w
def kaskBoya(c, taban='2c333d'):
    b = srgb(taban); g1, g2, g3 = gurultu(c.p, .09, 4, 51), gurultu(c.p, .0022, 2, 52), gurultu(c.p, .012, 4, 53); dk = yum(.35, .95, disbukey(c, .003) + .35 * g3); cz = yum(.55, .72, g3 * .8 + .45 * gurultu(c.p, .004, 2, 54)) * yum(-.2, .6, g1); a = b * (1 + .10 * g1 + .10 * g2)[:, None]; a = a * (1 + .5 * dk)[:, None]; a = a * (1 - cz)[:, None] + srgb('4d4a42') * cz[:, None]; a = toz(c, .07 + .10 * yum(.3, 1, g1))(a); return a * (.6 + .4 * c.ao)[:, None], .74 + .06 * g1 - .10 * cz, 0 * g1, .00012 * g2 - .00012 * cz
def deri(c, taban='1f1c19', panel=True, naylon='23262b'):
    b = srgb(taban); x, y, z = c.p.T; x = np.abs(x); g1, g2, g3 = gurultu(c.p, .05, 4, 61), gurultu(c.p, .004, 3, 62), gurultu(c.p, .0014, 2, 63); a = b * (1 + .12 * g1 + .08 * g2)[:, None]; h = .00006 * g2 + .00004 * g3; pr = .58 + .08 * g1
    if panel: # burun, yan ve topuk parçaları: alan sınırları kabartma ve çift dikiş
        yan = x - np.interp(y, [-.2, -.05, .05], [.197, .193, .188]); B = [(-.155 - y) + .30 * np.abs(yan) - .35 * (z - .03), (y - .012) - .55 * (z - .06) + .25 * np.abs(yan) * 0, z - .128 + .35 * (y + .02), (z - .046) * -1 + .20 * (y + .08)]; nay = yum(0, .0015, B[2])
        for q, f in enumerate(B): h = h + .0009 * yum(-.0009, .0009, f) * (1 if q != 2 else -.5); a = a * (1 - .45 * np.exp(-(f / .0010) ** 2))[:, None]
        for f, k in zip(B, (1, 1, -1, 1)):
            for e in (.0026, .0062): i = yum(.0007, .0003, np.abs(f * k - e)) * (((y * 1.0 + z * 1.0 + x * .6) / .0036) % 1 < .62); a = a * (1 - i)[:, None] + (b * 2.4 + .015) * i[:, None]; h = h + .0002 * i
        a = a * (1 - nay)[:, None] + (srgb(naylon) * (1 + .12 * g1 + .12 * np.sin(z * 6.2832 / .0026) * np.sin((x + y) * 6.2832 / .0026))[:, None]) * nay[:, None]; pr = pr * (1 - nay) + .88 * nay; bk = yum(.06, .0, np.abs(y + .105)) * yum(.05, .10, z); h = h + .0008 * bk * np.sin((z * .8 - y) * 6.2832 / .013 + 2 * g1); sy = yum(-.13, -.21, y) * yum(-.3, .7, g2 + g1); a = a * (1 + .9 * sy)[:, None] + .012 * sy[:, None]; pr = pr + .15 * sy
    dk = yum(.1, .9, disbukey(c, .003)); a = a * (1 + .6 * dk)[:, None]; t = yum(.075, .0, z) * (.05 + .13 * yum(-.5, .9, g1 * .5 + g2 * .6)) + .012; a = toz(c, t, '75695a')(a); return a * (.6 + .4 * c.ao)[:, None], np.clip(pr + .25 * t, .35, .95), 0 * x, h
def lastik(c, taban='171717'):
    b = srgb(taban); g1, g2 = gurultu(c.p, .03, 4, 71), gurultu(c.p, .002, 2, 72); a = b * (1 + .10 * g1 + .08 * g2)[:, None]; dk = yum(.1, .9, disbukey(c, .002)); a = a * (1 + .5 * dk)[:, None]; t = yum(.02, -.018, c.p[:, 2]) * (.08 + .16 * yum(-.6, .9, g1 * .4 + .7 * gurultu(c.p, .006, 3, 73))) + .012; a = toz(c, t, '75695a')(a); return a * (.6 + .4 * c.ao)[:, None], .86 + .05 * g1, 0 * g1, .00006 * g2 + .00025 * np.maximum(0, np.sin(c.p[:, 2] * 6.2832 / .0052)) * yum(.012, .008, c.p[:, 2]) * yum(-.02, -.01, c.p[:, 2])
def orgu(c, taban='1b1d21'):
    b = srgb(taban); u, v = c.mt[:, 0], c.mt[:, 1]; q = np.abs(((u / .0030) % 1) - .5); w = np.sin((v / .0022 + q * 1.6) * 6.2832); rb = np.cos(u / .0030 * 6.2832); g1, g2 = gurultu(c.p, .06, 3, 81), gurultu(c.p, .0016, 2, 82); a = b * (1 + .16 * w + .14 * rb + .10 * g1 + .14 * g2)[:, None]; dk = yum(.05, .9, disbukey(c, .006)); a = a * (1 + .25 * dk)[:, None]; return a * (.45 + .55 * c.ao)[:, None], .96 + 0 * w, 0 * w, .00022 * rb + .00014 * w + .00006 * g2
def eldiven(c, taban='22252a'):
    b = srgb(taban); av = c.avuc; g1, g2, g3 = gurultu(c.p, .03, 4, 91), gurultu(c.p, .0028, 3, 92), gurultu(c.p, .0011, 2, 93); w = np.sin(c.mt[:, 0] * 6.2832 / .0021) * np.sin(c.mt[:, 1] * 6.2832 / .0021); a1 = b * (1 + .12 * w + .10 * g1 + .08 * g3)[:, None]; a2 = srgb('1a1918') * (1 + .14 * g1 + .10 * g2)[:, None]; a = a1 * (1 - av)[:, None] + a2 * av[:, None]; h = .00008 * w * (1 - av) + .00010 * g2 * av; dk = yum(.1, .9, disbukey(c, .0022)); a = a * (1 + .5 * dk)[:, None] + .004 * dk[:, None]
    for q in (.0022,): i, o = dikis(c, q, .0026, .62, .0004); a = a * (1 - .4 * o)[:, None]; a = a * (1 - i)[:, None] + (b * 2.0 + .015) * i[:, None]; h = h - .0002 * o + .0002 * i
    a = toz(c, .05 + .06 * yum(0, .8, g1))(a); return a * (.5 + .5 * c.ao)[:, None], (.88 - .30 * av + .06 * g1), 0 * w, h
def ten(c, taban='b98a6c'):
    """göz çevresi teni: gözenek, damar tonu, göz altı gölgesi, kaş ve kirpik dibi"""
    b = srgb(taban); x, y, z = c.p.T; ax = np.abs(x); g1, g2, g3 = gurultu(c.p, .022, 4, 101), gurultu(c.p, .0045, 3, 102), gurultu(c.p, .0011, 2, 103); a = b * (1 + .06 * g1 + .05 * g2 + .05 * g3)[:, None]
    kiz = np.exp(-((ax - .012) / .010) ** 2 - ((z - 1.632) / .012) ** 2) * .5 + np.exp(-((z - 1.6397) / .0065) ** 2 - ((ax - .0293) / .019) ** 2) * .55; a = a * (1 - kiz[:, None] * np.float32([.10, .30, .32])); alt = np.exp(-((z - 1.6285) / .0055) ** 2 - ((ax - .030) / .016) ** 2); a = a * (1 - .20 * alt)[:, None]
    # kaş: göz üstünde, dışa doğru incelen kıllar
    ky = 1.6562 + .0040 * np.sin(np.clip((ax - .012) / .040, 0, 1) * 2.4) - .010 * np.clip((ax - .036) / .02, 0, 1) ** 2; kal = np.interp(ax, [.008, .014, .036, .054, .060], [0, .0046, .0042, .0018, 0]); kil = gurultu(np.stack([ax * 1.0 + (z - ky) * 1.6, z * .25, y * 0], 1), .0011, 2, 104); k = yum(1.15, .55, np.abs(z - ky) / np.maximum(kal, 1e-4)) * (kal > 2e-4); k = np.clip(k * (.78 + .5 * kil), 0, 1); a = a * (1 - k)[:, None] + srgb('1d140f') * k[:, None]
    r = .46 + .06 * g1 + .05 * g2 - .06 * np.exp(-((ax - .0) / .012) ** 2) + .2 * k; return a * (.45 + .55 * c.ao)[:, None], r, 0 * r, .00005 * g2 + .00004 * g3 + .00018 * k * kil
def goz(c):
    """göz küresi: iris, bebek, akta damarlar. yer kanalı: (x,z)/yarıçap"""
    u, w = c.yr[:, 0], c.yr[:, 1]; r = np.hypot(u, w); f = np.arctan2(w, u); on = r < 2; ri, rb = .50, .19; tel = gurultu(np.stack([np.cos(f) * .02, np.sin(f) * .02, r * .004], 1), .0035, 3, 111); ak = srgb('cfc6bd') * (1 + .03 * gurultu(c.p, .003, 3, 112))[:, None]; dm = yum(.55, .95, gurultu(c.p, .0022, 3, 113)) * yum(.55, .95, r); ak = ak * (1 - dm[:, None] * np.float32([.10, .45, .45])); koyu, acik = srgb('2a170c'), srgb('6b4423'); t = np.clip(.5 + .6 * tel, 0, 1) * yum(ri, rb, r) + .15; ir = koyu * (1 - t)[:, None] + acik * t[:, None]; ir = ir * (1 - .75 * yum(ri * .80, ri, r))[:, None]; m = yum(ri + .02, ri - .02, r) * on; a = ak * (1 - m)[:, None] + ir * m[:, None]; q = yum(rb + .015, rb - .015, r) * on; a = a * (1 - q)[:, None] + .003 * q[:, None]; gol = .55 + .45 * yum(.62, .15, w); a = a * (gol * (.5 + .5 * c.ao))[:, None]; return a, .07 + 0 * r, 0 * r, 0 * r
def atki(c, taban='7a3820'):
    """kalın pamuk atkı: iri dokuma, soluk çizgili kenar"""
    b = srgb(taban); g1, g2, g3 = gurultu(c.p, .09, 3, 121), gurultu(c.p, .012, 3, 122), gurultu(c.p, .0016, 2, 123); u, v = c.mt[:, 0] * 6.2832 / .0024, c.mt[:, 1] * 6.2832 / .0024; w = np.sin(u) * np.sin(v); a = b * (1 + .15 * w + .14 * g1 + .08 * g2 + .12 * g3)[:, None]; k = np.maximum(aralik(c.mt[:, 0], .046), aralik(c.mt[:, 1], .046)); cz = yum(.90, .935, k); a = a * (1 - .62 * cz)[:, None] + srgb('1c1411') * (.55 * cz)[:, None]; dk, ik = yum(.05, .9, disbukey(c, .007)), yum(.05, .9, ickey(c, .007)); a = a * (1 + .28 * dk - .30 * ik)[:, None]; a = toz(c, .05 + .05 * yum(0, .8, g1), '9b8468')(a); return a * (.45 + .55 * c.ao)[:, None], .95 + 0 * w, 0 * w, .00022 * w + .00012 * g3 + .0002 * g2
def ahsap(c, taban='5a3520'):
    b = srgb(taban); g1, g2 = gurultu(c.p * [1, 1, .12], .004, 4, 131), gurultu(c.p, .02, 3, 132); a = b * (1 + .28 * g1 + .12 * g2)[:, None]; dk = yum(.1, .9, disbukey(c, .003)); a = a * (1 + .35 * dk)[:, None]; return a * (.6 + .4 * c.ao)[:, None], .42 + .08 * g1, 0 * g1, .00005 * g1
def fermuar(c, taban='1a1b1c'):
    """fermuar: ortada dişler, yanlarda dokuma şerit"""
    a, r, m, h = dokuma(c, taban); q = yum(.0045, .0032, np.abs(np.abs(c.yr[:, 0])) * 0 + np.abs(c.p[:, 0])); dis = (np.sin(c.p[:, 2] * 6.2832 / .0021 + np.sign(c.p[:, 0]) * 1.57) > -.2); a = a * (1 - q)[:, None] + srgb('3b3a37') * (q * (.35 + .65 * dis))[:, None]; return a, r * (1 - q) + .42 * q, .75 * q * dis, h + .0006 * q * dis
def kaucuk(c): return plastik(c, '1b1c1e', .60)
def cirt(c, taban='1d1f22'): b = srgb(taban); g = gurultu(c.p, .0013, 2, 95); g1 = gurultu(c.p, .02, 3, 96); a = b * (1 + .35 * g + .15 * g1)[:, None]; return toz(c, .05 + 0 * g)(a) * (.6 + .4 * c.ao)[:, None], .97 + 0 * g, 0 * g, .00018 * g
def cam(c): return np.tile(np.float32([.115, .082, .050]), (len(c.p), 1)), .055 + .02 * np.clip(gurultu(c.p, .02, 4, 97), 0, 1), .92 + 0 * c.d, 0 * c.d
def sunger(c): b = srgb('1a1a1b'); g = gurultu(c.p, .0018, 2, 98); return b * (1 + .3 * g)[:, None] * (.5 + .5 * c.ao)[:, None], .97 + 0 * g, 0 * g, .0002 * g
def lamba(c): return np.tile(srgb('b9bdc2'), (len(c.p), 1)), .12 + 0 * c.d, .6 + 0 * c.d, 0 * c.d
def yaziResmi(metin, w, h, zemin='191b1e', renk='c9ccd0', olc=16000, kalin=700, cerceve=True, pay=.24):
    from fontTools.ttLib import TTFont
    W, H = int(w * olc), int(h * olc); im = Image.new('RGB', (W, H), tuple(int(zemin[i:i + 2], 16) for i in (0, 2, 4))); d = ImageDraw.Draw(im); f = '/tmp/saira.ttf'
    if not os.path.exists(f):
        import glob; q = sorted(glob.glob(YAZI + 'saira-*-700.woff2')) or sorted(glob.glob(YAZI + '*.woff2')); t = TTFont(q[0]); t.flavor = None; t.save(f)
    r = tuple(int(renk[i:i + 2], 16) for i in (0, 2, 4)); s = int(H * (1 - 2 * pay) * 1.32); F = ImageFont.truetype(f, s); b = d.textbbox((0, 0), metin, font=F)
    while b[2] - b[0] > W * .84: s = int(s * .95); F = ImageFont.truetype(f, s); b = d.textbbox((0, 0), metin, font=F)
    d.text(((W - b[2] - b[0]) / 2, (H - b[3] - b[1]) / 2), metin, font=F, fill=r)
    if cerceve: k = int(.0011 * olc); d.rectangle((k, k, W - 1 - k, H - 1 - k), outline=r, width=int(.0008 * olc))
    return np.asarray(im)
def simgeResmi(zemin='15181d', renk='aeb4bc', ikinci='5c6672', yazi='TİM', n=1024):
    """kol arması: kalkan içinde kanat açmış atmaca (kendi çizimimiz)"""
    h = lambda q: tuple(int(q[i:i + 2], 16) for i in (0, 2, 4)); yaziResmi('A', .01, .01); im = Image.new('RGB', (n, n), h('24282e')); d = ImageDraw.Draw(im); kal = lambda k: [(n * (.5 + k * x), n * (.5 + k * y)) for x, y in [(-.44, -.44), (0, -.47), (.44, -.44), (.44, .02)] + [(.44 * math.cos(t), .02 + .45 * math.sin(t) ** 1.15) for t in np.linspace(.12, math.pi - .12, 24)] + [(-.44, .02)]]
    d.polygon(kal(1.), fill=h(renk)); d.polygon(kal(.94), fill=h(zemin)); d.polygon(kal(.88), outline=h(ikinci), width=5)
    for s in (-1, 1):
        for i in range(6): # tüyler
            a0 = math.radians(-62 + i * 21); L = .345 - .030 * i; b = (.03, -.03 + .032 * i); uc = (b[0] + L * math.cos(a0 * .8 + .1), b[1] + L * math.sin(a0 * .8 + .1)); k = (-(uc[1] - b[1]), uc[0] - b[0]); w = .085; q = [b, (b[0] + .55 * (uc[0] - b[0]) - k[0] * w, b[1] + .55 * (uc[1] - b[1]) - k[1] * w), uc, (b[0] + .55 * (uc[0] - b[0]) + k[0] * w * 1.6, b[1] + .55 * (uc[1] - b[1]) + k[1] * w * 1.6)]; d.polygon([(n * (.5 + s * x), n * (.46 + y)) for x, y in q], fill=h(renk))
    P = lambda l, c: d.polygon([(n * (.5 + x), n * (.46 + y)) for x, y in l], fill=h(c)); P([(-.055, -.05), (.055, -.05), (.04, .12), (0, .20), (-.04, .12)], renk); P([(-.045, .13), (.045, .13), (.085, .27), (0, .235), (-.085, .27)], renk); P([(-.045, -.06), (-.05, -.13), (-.01, -.175), (.045, -.155), (.095, -.105), (.05, -.10), (.05, -.05)], renk); P([(.012, -.128), (.034, -.122), (.018, -.108)], zemin)
    F = ImageFont.truetype('/tmp/saira.ttf', int(n * .105)); b = d.textbbox((0, 0), yazi, font=F); d.text(((n - b[2] - b[0]) / 2, n * .775 - (b[3] + b[1]) / 2), yazi, font=F, fill=h(renk)); return np.asarray(im)
def ornekle(im, x, z):
    """0..1 koordinatlarından iki doğrusal örnek, 0..1 renk"""
    H, W = im.shape[:2]; u, v = np.clip(x * W - .5, 0, W - 1.001), np.clip(z * H - .5, 0, H - 1.001); i, j = u.astype(int), v.astype(int); f, g = (u - i)[:, None], (v - j)[:, None]; q = im.astype(np.float32) / 255.; return (q[j, i] * (1 - f) + q[j, i + 1] * f) * (1 - g) + (q[j + 1, i] * (1 - f) + q[j + 1, i + 1] * f) * g
def arma(c, resimler):
    """yer (x,z) koordinatına basılan işleme arma. resimler: {nesne no: (resim, w, h)}"""
    a = np.tile(srgb('191b1e'), (len(c.p), 1)); 
    for i, (im, w, h) in resimler.items(): k = c.id == i; x, z = c.yr[k, 0] / w + .5, .5 - c.yr[k, 1] / h; m = ornekle(im, x, z); a[k] = srgb(m)
    L = a.mean(1); g = np.sin((c.p[:, 0] + c.p[:, 2]) * 6.2832 / .0014); return a * (1 + .10 * g)[:, None] * (.7 + .3 * c.ao)[:, None], .80 - .1 * yum(.1, .4, L), 0 * L, .00012 * g + .0003 * yum(.1, .4, L)
MALZEME = dict(kumas=kumas, kordura=kordura, dokuma=dokuma, plastik=plastik, metal=metalBoya, sarjor=lambda c: plastik(c, '232527', .50), kask=kaskBoya, deri=deri, deri2=lambda c: deri(c, '211e1b', False), taban=lastik, lastik=lastik, bagcik=lambda c: dokuma(c, '2f2c28'), orgu=orgu, eldiven=eldiven, kaucuk=kaucuk, cirt=cirt, cam=cam, sunger=sunger, lamba=lamba, kydex=lambda c: plastik(c, '202124', .55), tabanca=lambda c: metalBoya(c, '1e1f21', '8d8d8b', .40, .60), dizlik=lambda c: plastik(c, '23262a', .52),
    ten=ten, goz=goz, atki=atki, tahta=ahsap, fermuar=fermuar, mont=lambda c: kumas(c, '3b3a2c', .55), pantolon=lambda c: kumas(c, '5b4e38', .75), aski=lambda c: kordura(c, '6a5539'), dokuma2=lambda c: dokuma(c, '5a4830'), akmag=lambda c: plastik(c, '3a1f16', .40))
def azalt(o, uc, ad=None):
    """üçgen sayısını uc'a indirir; UV korunur"""
    k = kopya(o, ad or o.name + '_L'); n = sum(len(p.vertices) - 2 for p in k.data.polygons)
    if n > uc * 1.15: degis(k, 'TRIANGULATE', ad='u'); degis(k, 'DECIMATE', ad='d', ratio=uc / n, use_collapse_triangulate=True); uygula(k)
    else: degis(k, 'TRIANGULATE', ad='u'); uygula(k)
    k.data.shade_smooth(); return k
def kenarBilgi(M):
    """ada kenarına uzaklık (piksel) ve kenar boyunca yol (piksel)"""
    c, _ = cv2.findContours(M.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); K = np.ones(M.shape, bool); S = np.zeros(M.shape, np.float32)
    for q in c: q = q[:, 0]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; K[q[:, 1], q[:, 0]] = False; S[q[:, 1], q[:, 0]] = s
    d, i = ndi.distance_transform_edt(K, return_indices=True); return d.astype(np.float32), S[i[0], i[1]]
def boyaTakim(ad, l, tum, W=2048, ek=None, agirlik_=None, uc=None, isin=40, malz=None, arma_=None, cik=None):
    """l: bu takımın nesneleri, tum: gölgeleyen bütün nesneler. Dokuları yazar, azaltılmış örgüyü döndürür"""
    t0 = time.time(); malz = malz or MALZEME
    for o in l: # önemli parçaya daha çok doku
        s = (agirlik_ or {}).get(o['mal'], 1.) * o.get('olc', 1.)
        if s != 1. and not o.get('olcek_tamam'): m = o.data; a = np.empty(len(m.loops) * 2, np.float32); m.uv_layers['metre'].uv.foreach_get('vector', a); m.uv_layers['metre'].uv.foreach_set('vector', a * s); o['olcek_tamam'] = 1; o['uvs'] = s
    ol = paketle(l, .0022); mpp = 1 / (ol * W); print(ad, 'paket', round(time.time() - t0, 1), 'sn, piksel', round(mpp * 1000, 2), 'mm', flush=True); adlar = sorted({o['mal'] for o in l}); U, Q = [], []
    for i, o in enumerate(l):
        d = veri(o); n = len(d['uv']); f = np.empty((n, 3, 26), np.float32); s = o.get('uvs', 1.); f[..., :3] = d['p']; f[..., 3:6] = d['n']; f[..., 6] = d['k']; f[..., 7:9] = d['mt'] / s; f[..., 9:11] = d['yr'] / (s if 'yer' not in o.data.uv_layers else 1); f[..., 11] = i; f[..., 12] = adlar.index(o['mal']); f[..., 13] = s; f[..., 14:20] = d['df']; f[..., 20:26] = d['ds']; U.append(d['uv']); Q.append(f)
    D, M = raster(np.concatenate(U), np.concatenate(Q), W); print(ad, 'doluluk', round(float(M.mean()), 2), round(time.time() - t0, 1), flush=True)
    # kapanma yarım çözünürlükte
    V, F, k = [], [], 0
    for o in tum: a = noktalar(o, True); q = ucgenler(o); V.append(a); F.append(q + k); k += len(a)
    V, F = np.concatenate(V), np.concatenate(F); m2 = M[::2, ::2]; P = D[::2, ::2, :3][m2].astype(np.float64); N = birim(D[::2, ::2, 3:6][m2].astype(np.float64)); a = kapanma(P, N, V, F, isin); A = np.ones(m2.shape, np.float32); A[m2] = a; A = dolgu(A, m2); A = cv2.GaussianBlur(A, (0, 0), .8); A = np.clip(cv2.resize(A, (W, W), interpolation=cv2.INTER_LINEAR), 0, 1); print(ad, 'kapanma', round(time.time() - t0, 1), flush=True)
    dk, sk = kenarBilgi(M); R = np.zeros((W, W, 3), np.float32); X = np.zeros((W, W, 3), np.float32); H = np.zeros((W, W), np.float32)
    for j, mk in enumerate(adlar):
        q = M & (np.round(D[..., 12]) == j)
        if not q.any(): continue
        E = D[q]; c = Nokta(); c.p = E[:, :3].astype(np.float64); c.n = birim(E[:, 3:6]); c.k = E[:, 6]; c.mt = E[:, 7:9]; c.yr = E[:, 9:11]; c.id = np.round(E[:, 11]); c.d = dk[q] * mpp / E[:, 13]; c.s = sk[q] * mpp / E[:, 13]; c.ao = A[q]; c.df = E[:, 14:20]; c.ds = E[:, 20:26]
        if mk == 'eldiven': c.avuc = ek['avuc'](c)
        a, r, m_, h = arma(c, arma_) if mk == 'arma' else malz[mk](c); R[q] = np.clip(a, .002, 1); X[q] = np.stack([c.ao, np.clip(r, .04, 1), np.clip(m_, 0, 1)], 1); H[q] = h
    print(ad, 'boya', round(time.time() - t0, 1), flush=True); gx, gy = yuksekNormal(H, M, ol * W); lim = 1.2; gx, gy = np.clip(gx, -lim, lim), np.clip(gy, -lim, lim)
    # azaltılmış örgü ve teğet uzayı
    L = []; top = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in l)
    for o in l: n = sum(len(p.vertices) - 2 for p in o.data.polygons); L.append(azalt(o, max(12, (uc or {}).get(o['mal'], .4) * (n if (uc or {}).get(o['mal'], .4) <= 1 else 1))))
    U, Q = [], []
    for o in L:
        m = o.data; m.calc_tangents(uvmap='UVMap'); n = len(m.loops); T = np.empty(n * 3, np.float32); m.loops.foreach_get('tangent', T); s = np.empty(n, np.float32); m.loops.foreach_get('bitangent_sign', s); d = veri(o); m.calc_loop_triangles(); lt = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('loops', lt); T = T.reshape(-1, 3)[lt].reshape(-1, 3, 3); s = s[lt].reshape(-1, 3, 1); U.append(d['uv']); Q.append(np.concatenate([d['n'], T, s], 2)); m.free_tangents()
    G, M2 = raster(np.concatenate(U), np.concatenate(Q), W); eks = M & ~M2; G = dolgu(G, M2) if eks.any() else G; n0 = birim(G[..., :3]); T = birim(G[..., 3:6] - n0 * (G[..., 3:6] * n0).sum(-1, keepdims=True)); sg = np.where(G[..., 6:7] < 0, -1, 1); B = np.cross(n0, T) * sg; NH = birim(D[..., 3:6]); y = (NH * n0).sum(-1) < .05; NH[y] = n0[y]
    # yükseklik eğimi: UV eksenleri doğrultusunda
    N2 = NH - gx[..., None] * T - gy[..., None] * B; N2 = birim(N2); NT = np.stack([(N2 * T).sum(-1), (N2 * B).sum(-1), np.maximum((N2 * n0).sum(-1), .08)], -1); NT = birim(NT); NT = dolgu(NT, M); R = dolgu(R, M); X = dolgu(X, M); cik = cik or CIK; to8 = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8)
    cv2.imwrite(cik + ad + '_renk.png', to8(srgbYaz(R))[::-1, :, ::-1]); cv2.imwrite(cik + ad + '_orm.png', to8(X)[::-1, :, ::-1]); cv2.imwrite(cik + ad + '_nor.png', to8(NT * .5 + .5)[::-1, :, ::-1]); print(ad, 'bitti', round(time.time() - t0, 1), 'sn', sum(len(o.data.polygons) for o in L), 'üçgen', flush=True); return L
def dokuluMal(ad, cik=None):
    """önizleme için Blender malzemesi"""
    cik = cik or CIK; m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; I = {}
    for k in ('renk', 'orm', 'nor'): n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(cik + f'{ad}_{k}.png'); n.image.colorspace_settings.name = 'sRGB' if k == 'renk' else 'Non-Color'; I[k] = n
    s = nt.nodes.new('ShaderNodeSeparateColor'); nm = nt.nodes.new('ShaderNodeNormalMap'); nm.uv_map = 'UVMap'; nt.links.new(I['renk'].outputs[0], b.inputs['Base Color']); nt.links.new(I['orm'].outputs[0], s.inputs[0]); nt.links.new(s.outputs[1], b.inputs['Roughness']); nt.links.new(s.outputs[2], b.inputs['Metallic']); nt.links.new(I['nor'].outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal']); return m
