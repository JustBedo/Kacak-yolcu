#!/usr/bin/env python3
# Tek satıra yazılmış iç içe if/for'dan sonra gelen else/elif, dıştakine değil içtekine bağlanır. Böyle satırları bulur.
import glob, os, re, sys
kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); n = 0
for yol in sorted(glob.glob(kok + "/kod/*.gd") + glob.glob(kok + "/deneme/*.gd") + glob.glob(kok + "/araclar/*.gd")):
    S = open(yol, encoding="utf8").read().split("\n")
    for i, s in enumerate(S[:-1]):
        g = re.match(r"^(\t*)(if|elif|for|while)\b.*?: *(?:.*; *)?(if|for .*: if|while .*: if)\b.*: \S", s); a = re.match(r"^(\t*)(else|elif)\b", S[i + 1])
        if g and a and g.group(1) == a.group(1): n += 1; print(f"TUZAK {os.path.relpath(yol, kok)}:{i + 1}: {s.strip()[:150]}")
sys.exit(1 if n else 0)
