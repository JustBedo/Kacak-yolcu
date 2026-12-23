# Baskın, kaynak kod

Tarayıcıda oynanan, 2-10 kişilik çevrim içi nişancı oyunu. Sunucusu yoktur: oda sahibinin tarayıcısı maçı yönetir, oyuncular birbirine WebRTC ile bağlanır.

## Yeniden derlemek

1. `kaynak` klasörünü başka bir yere kopyala, `sayfa.html` dosyasının adını `index.html` yap, bir üstteki `varlik` klasörünü içine kopyala.
2. `npm install`
3. `araclar/derle.sh` komutu yayımlanacak dosyaları `yayin/` klasörüne koyar.

## Nerede ne var

- `src/ayar.js`: silahlar, fiyatlar, hasar, tur süreleri
- `src/kural.js`: tur, para, bomba kuralları
- `src/bot.js`: botlar
- `src/ag.js`: çevrim içi bağlantı
- `araclar/haritalar/`: haritaların tarifi. Değiştirince sırayla `araclar/hepsi.sh 110 ad`, `node araclar/navyap.mjs ad`, `python3 araclar/ikon.py`, `python3 araclar/kart.py`, `araclar/derle.sh` çalıştırılır.
