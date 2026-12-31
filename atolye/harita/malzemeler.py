# Harita malzemeleri. doku: Poly Haven (CC0) adı ya da kendi dokumuz; boy: dokunun gerçek boyu (m); ort: ışık pişirmede kullanılan ortalama renk
import json, os, sys, cv2, numpy as np
sys.path.insert(0, '/home/user/kaynak5'); OYUN = '/home/user/yeni/oyun/'
import ph; _ph = ph.doku
def _doku(ad, c='2k', b='jpg', hangi=('renk', 'nor', 'arm', 'yuk')): return {k: OYUN + f"doku/{ad}_{dict(arm='orm').get(k, k)}.jpg" for k in hangi if k != 'yuk'} if ad.startswith('oz_') else _ph(ad, c, b, hangi) # oz_: kendi dokumuz
ph.doku = _doku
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
    # kampüs: açık renk panel, beton, terrazo, çim, boyalı zemin
    'panel': M('oz_panel', 2.4, (0.87, 0.87, 0.87), 1., iri=.03, kir=.3), 'panelturuncu': M('concrete_slab_wall', 3.0, (1.57, 0.7, 0.32), .75, iri=.12), 'panelpetrol': M('concrete_slab_wall', 3.0, (0.08, 0.43, 0.53), .8, iri=.12),
    'beton': M('brushed_concrete', 2.0, (3.14, 3.29, 3.51), .6, iri=.2), 'betonkaba': M('concrete_slab_wall', 3.0, (1.07, 0.97, 0.82), .7, iri=.2),
    'karo': M('concrete_pavement_02', 2.0, (2.15, 2.36, 2.5), .7, iri=.2), 'karo2': M('rectangular_paving', 2.0, (1.77, 1.96, 2.21), .8, iri=.2), 'granit': M('granite_tile', 2.0, (3.91, 3.74, 3.54), .7, iri=.14),
    'terrazo': M('terrazzo_tiles', 2.0, (2.0, 2.59, 3.03), .7, iri=.08), 'fayans': M('floor_tiles_06', 2.0, (2.82, 3.22, 3.3), .7, iri=.08), 'laminat': M('laminate_floor_02', 2.0, (1.36, 1.31, 1.15), .9, ses='ahsap', iri=.08),
    'asfalt': M('asphalt_02', 2.5, (0.77, 0.77, 0.87), .5, iri=.2), 'cim': M('leafy_grass', 2.0, (0.37, 0.74, 0.38), .9, ses='toprak', iri=.3), 'hali': M('dirty_carpet', 1.5, (1.4, 4.39, 6.8), .5, ses='kumas', iri=.1),
    'badana': M('oz_duz', 2.4, (1.0, 0.98, 0.95), 1., ses='siva', iri=.03, kir=.3), 'badanapetrol': M('grey_plaster_03', 2.0, (0.14, 0.88, 1.38), .9, ses='siva', iri=.12), 'sacmetal': M('box_profile_metal_sheet', 2.0, (8.22, 10.09, 10.71), .06, ses='metal', metal=.1, iri=.12),
    'lambri': M('laminate_floor_02', 2.0, (1.55, 1.22, 0.83), .9, ses='ahsap', iri=.06), 'zeminmavi': M('concrete_pavement_02', 2.0, (0.17, 1.28, 3.16), .95, iri=.2), 'zeminsari': M('concrete_pavement_02', 2.0, (2.9, 2.17, 0.09), .95, iri=.2), 'catiduz': M('oz_duz', 2.4, (0.72, 0.72, 0.72), 1., iri=.10), 'patika': M('concrete_pavement_02', 2.0, (2.75, 2.66, 2.38), .5, iri=.12), 'cizgi': M('concrete_pavement_02', 2.0, (2.97, 3.23, 3.44), .6, iri=.2),
    # haliç: boyalı eski evler, beyaz söve ve doğrama, kule taşı
    'blturkuaz': M('oz_eskiboya', 3.0, (0.25, 0.65, 0.68), 1., ses='siva', iri=.10, kir=.7),
    'blnane': M('oz_eskiboya', 3.0, (0.3, 0.72, 0.57), 1., ses='siva', iri=.10, kir=.7),
    'blbordo': M('oz_eskiboya', 3.0, (0.42, 0.1, 0.08), 1., ses='siva', iri=.10, kir=.7),
    'blhardal': M('oz_eskiboya', 3.0, (1.06, 0.61, 0.16), 1., ses='siva', iri=.10, kir=.7),
    'blkrem': M('oz_eskiboya', 3.0, (1.1, 0.9, 0.57), 1., ses='siva', iri=.10, kir=.7),
    'blpembe': M('oz_eskiboya', 3.0, (1.06, 0.39, 0.46), 1., ses='siva', iri=.10, kir=.7),
    'blgok': M('oz_eskiboya', 3.0, (0.34, 0.54, 0.77), 1., ses='siva', iri=.10, kir=.7),
    'blgri': M('oz_eskiboya', 3.0, (0.71, 0.7, 0.66), 1., ses='siva', iri=.10, kir=.7),
    'sovebeyaz': M('marble_01', 1.5, (1.53, 1.75, 2.14), 0.6, ses='tas', iri=0.14),
    'dogbeyaz': M('brown_planks_09', 1.0, (2.23, 2.26, 2.18), 0.15, ses='ahsap', iri=0.12),
    'blbordoa': M('brown_planks_09', 1.0, (0.62, 0.14, 0.12), 0.2, ses='ahsap', iri=0.12),
    'kule': M('medieval_blocks_05', 2.4, (1.41, 1.61, 1.6), 0.8, ses='tas', iri=0.18),
    'kulesove': M('sandstone_blocks_04', 2.0, (1.02, 1.19, 1.25), 0.8, ses='tas', iri=0.12),
    'kuletas': M('sandstone_cracks', 2.4, (0.77, 1.01, 1.14), .8, ses='tas', iri=.18), 'andezit': M('sandstone_cracks', 2.2, (0.56, 0.65, 0.69), .3, ses='tas', iri=.16), 'granitk': M('sandstone_blocks_04', 2.0, (0.91, 0.96, 0.98), .2, ses='tas', iri=.12), 'mermerb': M('marble_01', 1.5, (1.56, 1.75, 2.02), .5, ses='tas', iri=.10),
    'tonoz': M('oz_tonoz', 3.5, (.86, .84, .80), 1., ses='siva', iri=.06, kir=.4), 'cini': M('oz_cini', 1.0, (.78, .78, .78), 1., ses='tas', iri=.03, kir=.3), 'sivakrem': M('oz_eskiboya', 3.0, (1.17, 1.0, 0.69), 1., ses='siva', iri=.10, kir=.7),
    'kirmizitas': M('sandstone_cracks', 2.0, (0.63, 0.25, 0.2), .5, ses='tas', iri=.14), 'turkuazboya': M('oz_eskiboya', 3.0, (0.11, 0.43, 0.47), 1., ses='siva', iri=.10, kir=.7), 'mermerk': M('marble_01', 1.5, (1.06, 1.13, 1.25), .5, ses='tas', iri=.12), 'sutunmer': M('marble_01', 1.5, (1.23, 1.37, 1.6), .6, ses='tas', iri=.16), 'tuglak': M('white_sandstone_bricks_03', 1.7, (0.82, 0.46, 0.37), .8, ses='tas', iri=.20),
    'sovekrem': M('marble_01', 1.5, (1.41, 1.53, 1.69), .8, ses='tas', iri=.12), 'soveahsap': M('brown_planks_09', 1.0, (2.02, 2.03, 1.89), .2, ses='ahsap', iri=.10),
    'cuval': M('hessian_380', .3, (.9, .86, .8), .9, ses='kumas'),
    'bez': M('rough_linen', .3, (1., 1., 1.), 0., ses='kumas'),
}
# kumaş ve düz renkli malzemeler: renk a, çizgili ise b ve şerit eni (m); gecir: arkadan gelen ışığı geçirme; desen: kendi dokumuz
def K(a, b=None, serit=0., gecir=.5, ruzgar=0., desen=None, **q): return dict(tur='kumas', a=list(a), b=list(b or a), serit=serit, gecir=gecir, ruzgar=ruzgar, desen=desen, ses='kumas', **q)
def R(renk, puruz=.8, metal=0., ses='metal', **q): return dict(tur='duz', renk=list(renk), puruz=puruz, metal=metal, ses=ses, **q)
MAL.update({
    'tente1': K((.44, .075, .05), (.66, .57, .42), .19), 'tente2': K((.10, .20, .12), (.66, .58, .43), .19), 'tente3': K((.09, .20, .28), (.66, .58, .43), .15),
    'bez1': K((.66, .56, .40), gecir=.75, ruzgar=1.), 'bez2': K((.50, .17, .085), gecir=.7, ruzgar=1.), 'bez3': K((.16, .33, .33), gecir=.7, ruzgar=1.), 'bez4': K((.62, .37, .11), gecir=.7, ruzgar=1.),
    'kilim1': K((1, 1, 1), desen='kilim1', gecir=.12, ruzgar=.25), 'kilim2': K((1, 1, 1), desen='kilim2', gecir=.12, ruzgar=.25), 'kilim3': K((1, 1, 1), desen='kilim3', gecir=.12, ruzgar=.25), 'kilim4': K((1, 1, 1), desen='kilim4', gecir=.12, ruzgar=.25),
    'kursun': R((.150, .168, .185), .50), 'camuzak': R((.040, .050, .060), .14), 'altin': R((.80, .52, .16), .30, 1.), 'turkuaz': R((.035, .25, .28), .32),
    'kuruarazi': M('leafy_grass', 9.0, (1.37, 1.14, 0.72), .25, ses='toprak', iri=.35), 'evduvar': R((.56, .47, .38), .9), 'evdam': R((.36, .15, .09), .9),
    'turuncupano': M('oz_panel', 2.4, (0.88, 0.56, 0.36), 1., ses='siva', iri=.03, kir=.3), 'petrol': M('oz_panel', 2.4, (0.06, 0.19, 0.18), 1., ses='siva', iri=.03, kir=.3), 'kiremitboya': M('oz_panel', 2.4, (0.59, 0.15, 0.06), 1., ses='siva', iri=.03, kir=.3), 'karton': R((.40, .27, .155), .88, ses='kumas'), 'beyaz': M('oz_duz', 2.4, (0.88, 0.87, 0.88), 1., ses='siva', iri=.03, kir=.3), 'camfak': R((.075, .105, .13), .07, ses='cam'), 'camparlak': R((.62, .74, .86), .18, ses='cam'), 'ktabela': M('@ktabela', 1.0, ses='metal', iri=.0), 'boyalizemin': M('brushed_concrete', 2.5, (1.81, 2.28, 2.94), .8, iri=.16), 'keche': K((.10, .24, .30)),
    'yaprakkoyu': R((.055, .085, .035), .95, ses='toprak'), 'yaprakyesil': R((.05, .30, .07), .4), 'aluminyum': R((.50, .52, .54), .38, .6), 'antrasit': R((.045, .050, .056), .45, .3), 'ledisik': R((1., .98, .94), .4), 'ucakbeyaz': R((.80, .81, .82), .22, ses='metal'), 'ucakmavi': R((.02, .10, .22), .22, ses='metal'), 'lastik': R((.025, .025, .027), .8, ses='kumas'), 'plastikmavi': R((.03, .22, .42), .4), 'kirmizi': R((.52, .03, .025), .4), 'turuncu': R((.75, .24, .03), .45),
    'lambakirmizi': R((.62, .06, .03), .3, ses='cam', isir=.9), 'lambamavi': R((.05, .20, .66), .3, ses='cam', isir=.9), 'lambasari': R((.85, .48, .08), .3, ses='cam', isir=.9), 'lambayesil': R((.06, .50, .26), .3, ses='cam', isir=.9), 'lacivert': R((.03, .065, .27), .25, ses='cam'), 'bayrak': K((1, 1, 1), desen='bayrak', gecir=.35, ruzgar=.3),
    'bezbeyaz': K((.70, .69, .65), gecir=.6, ruzgar=1.), 'bezmavi': K((.24, .36, .52), gecir=.55, ruzgar=1.), 'bezpembe': K((.62, .36, .36), gecir=.55, ruzgar=1.), 'bezlac': K((.045, .06, .12), gecir=.25, ruzgar=.8),
    'tramkir': R((.42, .022, .018), .32), 'tramkrem': R((.66, .58, .40), .4), 'simit': R((.44, .19, .05), .8, ses='kumas'), 'kestane': R((.10, .035, .014), .5, ses='kumas'), 'balik': R((.34, .40, .44), .25, .3, ses='kumas'), 'sariboya': R((.72, .42, .03), .5),
    'korkuluk': R((.022, .024, .028), .45, .3), 'tul': K((.62, .60, .55), gecir=.6), 'kitabe': R((.05, .16, .10), .4, ses='tas'),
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
    sys.path.insert(0, '/home/user/yeni/atolye'); import phal; D = sorted({m['doku'] for m in MAL.values() if 'doku' in m and not m['doku'].startswith(('@', 'oz_'))}); phal.ekle('doku', [d + ':2k' for d in D], True)
