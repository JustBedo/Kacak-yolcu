# Harita malzemeleri. doku: Poly Haven (CC0) adı ya da kendi dokumuz; boy: dokunun gerçek boyu (m); ort: ışık pişirmede kullanılan ortalama renk
import json, os, sys, cv2, numpy as np
sys.path.insert(0, '/home/user/kaynak5'); OYUN = '/home/user/yeni/oyun/'
def M(doku, boy, ton=(1, 1, 1), doy=1., ses='tas', **q): return dict(doku=doku, boy=boy, ton=list(ton), doy=doy, ses=ses, **q)
MAL = {
    'kesme': M('sandstone_blocks_04', 3.0, (.80, .815, .80), .98, iri=.16),          # ince yonu taş duvar
    'tas': M('sandstone_blocks_04', 2.3, (.85, .865, .87), .92, iri=.10),            # tek parça taş: söve, kemer, silme
    'bazalt': M('sandstone_blocks_04', 2.0, (.215, .235, .27), .35, iri=.10),        # koyu almaşık taş
    'tas2': M('sandstone_cracks', 1.8, (.98, 1.02, 1.10), .62, iri=.10),               # daha kaba, koyu blok
    'moloz': M('medieval_blocks_05', 2.0, (1.0, 1.0, 1.02), .82, iri=.14),
    'kaba': M('sandstone_blocks_05', 3.0, (1.05, .98, .84), 1., iri=.10),
    'kucuk': M('white_sandstone_bricks_03', 2.0, (1.02, .96, .84), 1., iri=.12),
    'siva': M('rough_plaster_broken', 1.5, (1.12, 1.08, 1.05), .78, ses='siva', iri=.2),
    'sivatas': M('plaster_stone_wall_01', 2.3, (1.12, 1.06, .96), 1., ses='siva', iri=.16),
    'sivamavi': M('blue_plaster_weathered', 2.0, (.95, .95, .95), .8, ses='siva', iri=.2),
    'sivaduz': M('grey_plaster_03', 1.0, (1.1, 1.06, 1.0), .8, ses='siva', iri=.2),
    'parke': M('rock_tile_floor', 2.0, (1.12, 1.03, .88), 1., iri=.14),
    'arnavut': M('cobblestone_floor_01', 1.0, (1., .98, .93), .85, iri=.18),
    'mermer': M('marble_01', 1.5, (1.10, 1.0, .86), .85, iri=.12),
    'toprak': M('cobblestone_floor_13', 2.0, (1., .97, .9), .9, ses='toprak', iri=.2),
    'harc': M('grey_plaster_03', 1.0, (.92, .86, .74), .8, iri=.3),                     # derz dolgusu
    'ahsap': M('rough_wood', .5, (.82, .66, .50), 1.1, ses='ahsap', iri=.1),            # tek parça kaba ahşap (damar dikey)
    'ahsap2': M('brown_planks_09', 1.0, (.78, .68, .56), 1., ses='ahsap', iri=.1),
    'tahta': M('weathered_planks', 2.0, (1.25, 1.15, 1.05), 1., ses='ahsap', iri=.1),   # dikey tahtalar
    'kapi': M('medieval_wood', 2.0, (.80, .60, .42), 1., ses='ahsap', iri=.1),
    'mavi': M('blue_painted_planks', 1.0, (.72, 1.0, 1.06), 1.15, ses='ahsap', iri=.1),
    'yesil': M('green_rough_planks', 1.5, (.85, .95, .9), 1., ses='ahsap', iri=.1),
    'demir': M('rust_coarse_01', 2.2, (.34, .36, .40), .55, ses='metal', metal=.75, iri=.1),
    'pas': M('rust_coarse_01', 2.2, (.9, .85, .8), .9, ses='metal', metal=.5, iri=.1),
    'kepenk': M('rusted_shutter', 1.8, (1., 1., 1.), .9, ses='metal', iri=.1),
    'kiremit': M('clay_roof_tiles', 4.0, (1.1, 1.05, 1.), .8, ses='kiremit', iri=.2),
    'cati': M('grey_plaster_02', 1.0, (1.05, 1.0, .92), .8, iri=.25),
    'cuval': M('hessian_380', .3, (.9, .86, .8), .9, ses='kumas'),
    'bez': M('rough_linen', .3, (1., 1., 1.), 0., ses='kumas'),
}
_O = {}
def ort(ad):
    """malzemenin doğrusal ortalama rengi (ışık haritasındaki sekme için)"""
    if ad not in _O:
        m = MAL[ad]
        if m['doku'].startswith('@'): _O[ad] = np.array(m.get('ort', (.5, .5, .5)))
        else: import ph; a = cv2.imread(ph.doku(m['doku'], '1k', 'jpg', ('renk',))['renk'])[::4, ::4, ::-1] / 255.; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).reshape(-1, 3).mean(0); l = a @ [.2126, .7152, .0722]; _O[ad] = np.clip((l + (a - l) * m['doy']) * m['ton'], .02, .9)
    return _O[ad]
def yaz():
    J = {a: dict(m, ort=[round(float(x), 4) for x in ort(a)]) for a, m in MAL.items()}; json.dump(J, open(OYUN + 'veri/h_malzeme.json', 'w'), indent=0, sort_keys=True); return J
if __name__ == '__main__':
    J = yaz(); print({a: m['ort'] for a, m in J.items()})
    sys.path.insert(0, '/home/user/yeni/atolye'); import phal; D = sorted({m['doku'] for m in MAL.values() if not m['doku'].startswith('@')}); phal.ekle('doku', [d + ':' + MAL_COZ.get(d, '2k') if False else d + ':2k' for d in D], True)
