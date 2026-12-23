# latin ve latin-ext yazı tiplerini tek dosyada birleştirir: Türkçe harfler ayrı dosyadan geç gelmesin (Safari ilk açılışta "ş" harfini boş bırakıyordu)
# Kaynak dosyalar npm'deki @fontsource/saira-semi-condensed ve @fontsource/saira-stencil-one paketlerinden (files/) varlik/font altına konur, birleşince silinir
import sys, os
from fontTools.ttLib import TTFont
from fontTools.merge import Merger
from fontTools.subset import Subsetter, Options
K = 'varlik/font/'
for ad, ag in (('saira-semi-condensed', 500), ('saira-semi-condensed', 600), ('saira-semi-condensed', 700), ('saira-stencil-one', 400)):
    l = []
    for b in ('latin', 'latin-ext'):
        f = TTFont(f'{K}{ad}-{b}-{ag}-normal.woff2'); f.flavor = None; y = f'/tmp/{ad}-{b}-{ag}.ttf'; f.save(y); l.append(y)
    f = Merger().merge(l); o = Options(); o.layout_features = ['*']; o.flavor = 'woff2'; s = Subsetter(o)
    s.populate(unicodes=[*range(0x20, 0x180), 0x2B9, 0x2BA, *range(0x2000, 0x2070), 0x20BA, 0x20AC]); s.subset(f); f.flavor = 'woff2'; y = f'{K}{ad}-{ag}.woff2'; f.save(y)
    c = f.getBestCmap(); assert all(ord(q) in c for q in 'çÇğĞıİöÖşŞüÜâÂAZaz09.,'), ad; print(y, os.path.getsize(y))
