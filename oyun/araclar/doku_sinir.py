#!/usr/bin/env python3
# Pürüzlülük/gölge (orm, arm) ve yükseklik (yuk) dokuları 1024'e indirilir: gözle ayırt edilmez, oyun dosyası ve ekran kartı belleği küçülür.
# Birinci şahıs kollar ve silahlar tam boy kalır. Çalıştırınca .import dosyalarını düzeltir; ardından "godot --headless --import" gerekir.
import glob, os, re
kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); n = 0
L = glob.glob(kok + "/doku/ph_*_orm.*.import") + glob.glob(kok + "/doku/ph_*_yuk.*.import") + glob.glob(kok + "/model/**/*_arm_2k.*.import", recursive=True) + glob.glob(kok + "/doku/savunan_*_orm.*.import") + glob.glob(kok + "/doku/saldiran_*_orm.*.import")
for y in L:
    s = open(y, encoding="utf8").read(); t = re.sub(r"process/size_limit=\d+", "process/size_limit=1024", s)
    if t != s: open(y, "w", encoding="utf8").write(t); n += 1
print(len(L), "doku,", n, "değişti")
