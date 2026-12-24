"""Duman ve ateş için dikişsiz 3B gürültü: 64^3, R iri kabarık bulut (Perlin-Worley), G ince ayrıntı (Worley). -> oyun/veri/gurultu.bin"""
import numpy as np
from scipy.spatial import cKDTree
N = 64; r = np.random.default_rng(7); I = (np.stack(np.meshgrid(*[np.arange(N)] * 3, indexing='ij'), -1) + .5) / N  # z, y, x
def perlin(f, tohum):
    q = np.random.default_rng(tohum); g = q.normal(size=(f, f, f, 3)); g /= np.linalg.norm(g, axis=-1, keepdims=True); p = I * f; i = np.floor(p).astype(int); u = p - i; s = u * u * u * (u * (u * 6 - 15) + 10); o = 0
    for c in np.ndindex(2, 2, 2):
        c = np.array(c); w = np.prod(np.where(c, s, 1 - s), -1); k = (i + c) % f; o = o + w * (g[k[..., 0], k[..., 1], k[..., 2]] * (u - c)).sum(-1)
    return o * 1.5
def worley(f, tohum):
    q = np.random.default_rng(tohum); c = np.stack(np.meshgrid(*[np.arange(f)] * 3, indexing='ij'), -1).reshape(-1, 3); p = (c + q.random(c.shape)) / f; d, _ = cKDTree(p % 1, boxsize=1).query(I.reshape(-1, 3)); return 1 - np.clip(d.reshape(N, N, N) * f / 1.05, 0, 1)
ol = lambda a: (a - a.min()) / (a.max() - a.min())
pf = ol(sum(perlin(f, 10 + f) * .55 ** k for k, f in enumerate((4, 8, 16, 32)))); wf = worley(4, 1) * .6 + worley(8, 2) * .27 + worley(16, 3) * .13; R = np.clip((pf - (wf * -1 + 1) * .55) / (1 - (wf * -1 + 1) * .55), 0, 1); R = ol(R * .55 + wf * .45)
G = ol(worley(8, 4) * .5 + worley(16, 5) * .32 + worley(28, 6) * .18)
esit = lambda a: np.interp(a.ravel(), np.quantile(a, np.linspace(0, 1, 257)), np.linspace(0, 1, 257)).reshape(a.shape) * .7 + a * .3  # dağılımı yay: eşik değerleri her yerde benzer iş görsün
D = (np.stack([esit(R), esit(G)], -1) * 255).round().astype(np.uint8); D.tofile('../oyun/veri/gurultu.bin'); print(D.shape, D.mean((0, 1, 2)), D.std((0, 1, 2)))
if __name__ == '__main__':
    from PIL import Image
    Image.fromarray(np.concatenate([np.tile(D[k, ..., c], (2, 2)) for c in (0, 1) for k in (0, 20)], 1)).save('/tmp/gur.png')
