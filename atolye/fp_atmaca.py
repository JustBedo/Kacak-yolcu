# Atmaca: Kartal'ın sürgü kolu hareketleri, kendi tutuşları ve ayarlarıyla (daha hafif, daha çabuk)
import fp_kartal as K
from fp_kartal import *
K.AD = AD = 'atmaca'; K.TOPUZ = V(-.0465, .0364, .0326)
AYAR = dict(K.AYAR, ad=AD, yer=V(-.148, -.355, -.176), tepme=.036, kalkis=3.6, tepmeSure=.15, sarjorMil=(0, -.133, -.03), cekSure=.95, doldurSure=3.4)
def kurH(I, T): return Surgulu(I, T, AYAR)
if __name__ == '__main__':
    I, T = K.tutuslar('yeni' in sys.argv); H = kurH(I, T); P = dict(dur=H.dur(), ates=H.ates(), cek=H.cek(), incele=H.incele(), doldur=H.doldur()); B = Bak(AD, os.environ.get('KIM', 'savunan'))
    for k in sys.argv[1:]:
        if k in P: seritCiz(B, P[k], f'/tmp/fp_{AD}_{k}.jpg', int(os.environ.get('N', '12')), 4)
