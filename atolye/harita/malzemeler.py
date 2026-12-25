# Harita malzemeleri. doku: Poly Haven (CC0) adı ya da kendi dokumuz; boy: dokunun gerçek boyu (m); ort: ışık pişirmede kullanılan ortalama renk
import json, os, sys, cv2, numpy as np
sys.path.insert(0, '/home/user/kaynak5'); OYUN = '/home/user/yeni/oyun/'
def M(doku, boy, ton=(1, 1, 1), doy=1., ses='tas', **q): return dict(doku=doku, boy=boy, ton=list(ton), doy=doy, ses=ses, **q)
MAL = {
    'kesme': M('sandstone_blocks_04', 3.0, (.80, .815, .80), .98, iri=.16),          # ince yonu taş duvar
    'tas': M('sandstone_blocks_04', 2.3, (.85, .865, .87), .92, iri=.10),            # tek parça taş: söve, kemer, silme
    'bazalt': M('sandstone_blocks_04', 2.0, (.215, .235, .27), .35, iri=.10),        # koyu almaşık taş
    'tas2': M('sandstone_cracks', 1.8, (.66, .66, .60), .75, iri=.10),               # daha kaba, koyu blok
    'moloz': M('medieval_blocks_05', 2.0, (1.0, 1.0, 1.02), .82, iri=.14),
    'kaba': M('sandstone_blocks_05', 3.0, (1.05, .98, .84), 1., iri=.10),
    'kucuk': M('white_sandstone_bricks_03', 2.0, (1.02, .96, .84), 1., iri=.12),
    'siva': M('rough_plaster_broken', 1.5, (1.12, 1.08, 1.05), .78, ses='siva', iri=.2),
    'sivatas': M('plaster_stone_wall_01', 2.3, (1.12, 1.06, .96), 1., ses='siva', iri=.16),
    'sivamavi': M('blue_plaster_weathered', 2.0, (.92, .98, 1.02), .85, ses='siva', iri=.2),
    'sivaduz': M('grey_plaster_03', 1.0, (1.1, 1.06, 1.0), .8, ses='siva', iri=.2),
    'sivasari': M('rough_plaster_broken', 1.5, (1.30, 1.06, .74), .92, ses='siva', iri=.2),     # aşı boyalı sıva
    'sivapembe': M('rough_plaster_broken', 1.5, (1.38, .98, .86), 1.0, ses='siva', iri=.2),
    'sivabeyaz': M('grey_plaster_03', 1.6, (1.55, 1.50, 1.42), .55, ses='siva', iri=.22),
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
    'comlek': M('grey_plaster_03', 1.0, (1.02, .56, .36), 1., ses='tas', iri=.15),
    'oluk': M('rust_coarse_01', 1.6, (1.45, 1.55, 1.60), .22, ses='metal', metal=.35, iri=.1),
    'tabela': M('@tabela', 1.0, ses='metal', iri=.0),
    'kabuk': M('bark_platanus', 1.5, (1.55, 1.52, 1.38), .72, ses='ahsap', iri=.16),
    # ufuk: uzaktan görünen şehir ve tepeler
    'arazi': M('cobblestone_floor_13', 21., (.86, .84, .50), .55, ses='toprak', iri=.75), 'tugla': M('white_sandstone_bricks_03', 2.0, (.98, .60, .40), .9, iri=.16),
    'selvi': M('cobblestone_floor_13', 2.6, (.17, .25, .12), .35, ses='toprak', iri=.4), 'zeytin': M('cobblestone_floor_13', 2.2, (.30, .40, .19), .35, ses='toprak', iri=.4),
    'cuval': M('hessian_380', .3, (.9, .86, .8), .9, ses='kumas'),
    'bez': M('rough_linen', .3, (1., 1., 1.), 0., ses='kumas'),
}
# kumaş ve düz renkli malzemeler: renk a, çizgili ise b ve şerit eni (m); gecir: arkadan gelen ışığı geçirme; desen: kendi dokumuz
def K(a, b=None, serit=0., gecir=.5, ruzgar=0., desen=None, **q): return dict(tur='kumas', a=list(a), b=list(b or a), serit=serit, gecir=gecir, ruzgar=ruzgar, desen=desen, ses='kumas', **q)
def R(renk, puruz=.8, metal=0., ses='metal'): return dict(tur='duz', renk=list(renk), puruz=puruz, metal=metal, ses=ses)
MAL.update({
    'tente1': K((.44, .075, .05), (.66, .57, .42), .19), 'tente2': K((.10, .20, .12), (.66, .58, .43), .19), 'tente3': K((.09, .20, .28), (.66, .58, .43), .15),
    'bez1': K((.66, .56, .40), gecir=.75, ruzgar=1.), 'bez2': K((.50, .17, .085), gecir=.7, ruzgar=1.), 'bez3': K((.16, .33, .33), gecir=.7, ruzgar=1.), 'bez4': K((.62, .37, .11), gecir=.7, ruzgar=1.),
    'kilim1': K((1, 1, 1), desen='kilim1', gecir=.12, ruzgar=.25), 'kilim2': K((1, 1, 1), desen='kilim2', gecir=.12, ruzgar=.25), 'kilim3': K((1, 1, 1), desen='kilim3', gecir=.12, ruzgar=.25), 'kilim4': K((1, 1, 1), desen='kilim4', gecir=.12, ruzgar=.25),
    'kursun': R((.150, .168, .185), .50), 'camuzak': R((.040, .050, .060), .14), 'altin': R((.80, .52, .16), .30, 1.), 'turkuaz': R((.035, .25, .28), .32),
    'kablo': R((.018, .018, .020), .55, ses='kumas'), 'bakir': R((.70, .34, .20), .34, 1.), 'porselen': R((.74, .73, .70), .25, ses='cam'), 'cay': R((.28, .05, .012), .10, ses='cam'),
    'bah1': R((.42, .055, .018), .95, ses='kumas'), 'bah2': R((.60, .30, .025), .95, ses='kumas'), 'bah3': R((.20, .022, .035), .95, ses='kumas'), 'bah4': R((.15, .17, .055), .95, ses='kumas'), 'bah5': R((.29, .155, .06), .95, ses='kumas'), 'bah6': R((.045, .065, .24), .95, ses='kumas'), 'bah7': R((.58, .50, .34), .95, ses='kumas'), 'ip': R((.36, .28, .18), .95, ses='kumas'), 'dalcik': R((.16, .115, .075), .9, ses='ahsap'), 'golge': R((.02, .02, .02), 1., ses='tas'), 'yaprak': dict(tur='yaprak', renk=[.10, .15, .04], ses='yaprak')})
_O = {}
def ort(ad):
    """malzemenin doğrusal ortalama rengi (ışık haritasındaki sekme için)"""
    if ad not in _O:
        m = MAL[ad]
        def dog(y): a = cv2.imread(y)[::4, ::4, ::-1] / 255.; return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).reshape(-1, 3).mean(0)
        if m.get('tur') in ('duz', 'yaprak'): _O[ad] = np.array(m['renk'], float)
        elif m.get('tur') == 'kumas': _O[ad] = dog(OYUN + f"doku/h_{m['desen']}.png") if m['desen'] else (np.array(m['a']) + m['b']) / 2
        elif m['doku'].startswith('@'): _O[ad] = dog(OYUN + f"doku/h_{m['doku'][1:]}_renk.png")
        else: import ph; a = cv2.imread(ph.doku(m['doku'], '1k', 'jpg', ('renk',))['renk'])[::4, ::4, ::-1] / 255.; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4).reshape(-1, 3).mean(0); l = a @ [.2126, .7152, .0722]; _O[ad] = np.clip((l + (a - l) * m['doy']) * m['ton'], .02, .9)
    return _O[ad]
def yaz():
    J = {a: dict(m, ort=[round(float(x), 4) for x in ort(a)]) for a, m in MAL.items()}; json.dump(J, open(OYUN + 'veri/h_malzeme.json', 'w'), indent=0, sort_keys=True); return J
if __name__ == '__main__':
    J = yaz(); print({a: m['ort'] for a, m in J.items()})
    sys.path.insert(0, '/home/user/yeni/atolye'); import phal; D = sorted({m['doku'] for m in MAL.values() if 'doku' in m and not m['doku'].startswith('@')}); phal.ekle('doku', [d + ':2k' for d in D], True)
