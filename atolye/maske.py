# Kaplama maskesi: hangi parça boyanır (köşe rengi: r metal gövde, g ahşap/polimer, b parçaya özgü sayı) ve boya nereden atar (w_<ad>_kap.png: r kenar, g oyuk)
# python maske.py <silah> [renk]   -> cikti/silah_<ad>.npz'ye <grup>_c ekler, oyun/doku/w_<ad>_kap.png yazar
from silahboya import *
from silahboya import _icIs, _kisaAo
import importlib
OYUN_ = '/home/user/yeni/oyun/'
M_ = dict(kurt='govde tk kapak sarjor sarjort', pars='ust alt yuva agizl elk', kartal='gov yuva', kirpi='gov kalkan', akrep='ust alt elk', kumru='surgu sust1', serce='surgu', sahin='surgu blokn govde korkuluk', karambit='bicak', ari='boru alt yuva kilif kapakb sarjor', esek='ust alt elk', sirtlan='govde tk kapak gezb', vasak='ust elk yuva alt agizl sust1', atmaca='gov', fil='ust kapak siper kutuk')
F_ = dict(kurt='ustel altel dipcik kabza', pars='sarjor dipcik yanak kabza kuyruk', kartal='on dipcik kabza', kirpi='dipcik pom kabza kuyruk', akrep='kabza kuyruk dipcik sarjor sarjort', kumru='govde korkuluk kabza', serce='govde korkuluk kabza', sahin='kabza', karambit='ceviz', ari='elk kabza yanak sarjort', esek='dipcik kabza kuyruk sarjor kama', sirtlan='elk dipcik kabza kuyruk sarjor sarjort', vasak='sarjor dipcik yanak kabza kuyruk', atmaca='on dipcik yanak kabza', fil='elk dipcik sarjor kabza kuyruk')
def renkler(S, ad):
    m, f = M_[ad].split(), F_[ad].split(); C = {}
    for i, o in enumerate(S.l):
        n = o.name.split('.')[0]; g = o['grup']; ml = o['mal']; me = n in m and not (g == 'mekanizma' and n == 'surgu' and ad not in ('kumru', 'serce', 'sahin')) and ml != 'parlak'; C[o.name] = (float(me), float(n in f and not me), ((i * 7) % 16) / 15, 1.)
    return C
def yap(ad, W=1024, sadece_renk=False):
    t0 = time.time(); temiz(); mo = importlib.import_module({'kumru': 'tabanca', 'serce': 'tabanca', 'sahin': 'tabanca'}.get(ad, ad)); S = getattr(mo, ad)(); l = S.l; ag = dict(fisek=.7)
    for o in l:
        degis(o, 'TRIANGULATE', ad='u', quad_method='BEAUTY', ngon_method='BEAUTY', keep_custom_normals=True); uygula(o, 'u'); uvAc(o, 50); s = ag.get(o['mal'], 1.) * o.get('olc', 1.)
        if s != 1: m = o.data; a = np.empty(len(m.loops) * 2, np.float32); m.uv_layers['metre'].uv.foreach_get('vector', a); m.uv_layers['metre'].uv.foreach_set('vector', a * s)
    os.environ['PAKET'] = 'AABB'; ol = paketle(l, .0016); eski = dict(np.load(CIK + f'silah_{ad}.npz')); RK = renkler(S, ad); fark = 0
    for g in dict.fromkeys(o['grup'] for o in l):
        P, U, CC = [], [], []
        for o in l:
            if o['grup'] != g: continue
            m = o.data; m.calc_loop_triangles(); m.calc_tangents(uvmap='UVMap'); nl = len(m.loops); lv = np.empty(nl, np.int32); m.loops.foreach_get('vertex_index', lv); g3 = lambda s, a, n: (lambda q: (s.foreach_get(a, q), q)[1])(np.empty(nl * n, np.float32)).reshape(-1, n); co = noktalar(o)[lv]; nr = g3(m.corner_normals, 'vector', 3); tg = g3(m.loops, 'tangent', 3); bs = g3(m.loops, 'bitangent_sign', 1); uv = g3(m.uv_layers['UVMap'].uv, 'vector', 2); A = np.concatenate([lv[:, None], np.round(uv * 16384), np.round(nr * 200), np.round(tg * 40), bs], 1); _, ilk = np.unique(A, axis=0, return_index=True); P.append(co[ilk]); U.append(uv[ilk]); CC.append(np.tile(np.float32(RK[o.name]), (len(ilk), 1)))
        P, U, CC = map(np.concatenate, (P, U, CC)); e = eski[g + '_p']
        if len(e) == len(P): fark = max(fark, float(np.abs(e - P).max()) * 1000, float(np.abs(eski[g + '_u'] - U).max()) * 2048); eski[g + '_c'] = CC
        else: print('!! köşe sayısı tutmuyor', ad, g, len(e), len(P)); fark = 99
    print(ad, 'eski veriyle en büyük fark (mm / piksel)', round(fark, 4), {g[:-2]: [int(eski[g][:, 0].sum()), int(eski[g][:, 1].sum()), len(eski[g])] for g in eski if g.endswith('_c')}, round(time.time() - t0, 1), 'sn', flush=True)
    if fark > .5: return
    np.savez(CIK + f'silah_{ad}.npz', **eski)
    if sadece_renk: return
    U, Q = [], []
    for i, o in enumerate(l): d = veri(o); f = np.empty((len(d['uv']), 3, 6), np.float32); f[..., :3] = d['p']; f[..., 3:6] = d['n']; U.append(d['uv']); Q.append(f)
    D, M = raster(np.concatenate(U), np.concatenate(Q), W); V, F, k = [], [], 0
    for o in l: a = noktalar(o, True); q = ucgenler(o); V.append(a); F.append(q + k); k += len(a)
    V, F = np.concatenate(V).astype(np.float64), np.concatenate(F); P = D[..., :3][M].astype(np.float64); N = birim(D[..., 3:6][M].astype(np.float64)); C = isinla(_icIs, P, N, V, F, 14, .0032); C2 = isinla(_icIs, P, N, V, F, 8, .0009); K = isinla(_kisaAo, P, N, V, F, 14, (.10, .009)); I = np.zeros((W, W, 3), np.float32)
    I[M] = np.stack([np.clip(np.maximum(C * 3.2, C2 * 2.6), 0, 1), np.clip(K[:, 1] * 1.6 - .12, 0, 1), np.clip(K[:, 0], 0, 1)], 1); I = dolgu(I, M); I = cv2.GaussianBlur(I, (0, 0), .55); cv2.imwrite(OYUN_ + f'doku/w_{ad}_kap.png', (I[::-1, :, ::-1] * 255 + .5).astype(np.uint8)); print(ad, 'maske', I[M].mean(0).round(3), round(time.time() - t0, 1), 'sn', flush=True)
if __name__ == '__main__': yap(sys.argv[1], int(os.environ.get('W', '1024')), 'renk' in sys.argv)
