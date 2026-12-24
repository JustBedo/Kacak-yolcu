"""Silah ikonları: modelin yandan beyaz siluetleri (ölüm listesi, silah listesi). python ikon.py <silah...>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
BOY, EN, KAT = 96, 360, 4
def ikon(ad):
    q = np.load(f'../cikti/silah_{ad}.npz'); G = {a[:-2]: q[a[:-2] + '_p'][q[a]] for a in q.files if a.endswith('_f') and a[:-2] not in ('cakmak', 'sivi')}  # grup -> (üçgen, köşe, xyz)
    if ad == 'karambit': G = {a: t[..., [0, 1, 2]] for a, t in G.items()}
    H = np.concatenate(list(G.values())).reshape(-1, 3); U, V = -H[:, 1], H[:, 2]  # namlu sağa bakar
    s = min((EN - 8) * KAT / np.ptp(U), (BOY - 8) * KAT / np.ptp(V)); w, h = int(np.ptp(U) * s) + 8 * KAT, int(np.ptp(V) * s) + 8 * KAT; tum = np.zeros((h, w), bool); cizgi = np.zeros((h, w), bool)
    for g, T in G.items():
        m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); x = (-T[..., 1] - U.min()) * s + 4 * KAT; y = (V.max() - T[..., 2]) * s + 4 * KAT
        for a, b in zip(x, y): d.polygon([(a[0], b[0]), (a[1], b[1]), (a[2], b[2])], fill=255, outline=255)
        M = np.asarray(m) > 0
        if g not in ('govde', 'fisek'): k = np.asarray(m.filter(ImageFilter.MaxFilter(2 * KAT - 1))) > 0; cizgi |= k & ~M  # hareketli parçaların çevresinde ince boşluk
        tum |= M; cizgi &= ~M
    A = Image.fromarray(((tum & ~cizgi) * 255).astype(np.uint8)).resize((w // KAT, h // KAT), Image.LANCZOS); o = Image.new('RGBA', A.size, (255, 255, 255, 0)); o.putalpha(A); o.save(f'../oyun/doku/i_{ad}.png'); print(ad, o.size)
if __name__ == '__main__':
    for ad in sys.argv[1:]: ikon(ad)
