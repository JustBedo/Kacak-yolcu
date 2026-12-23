# Baskın, kaynak kod

Tarayıcıda oynanan, 2-10 kişilik çevrim içi nişancı oyunu. Sunucusu yoktur: oda sahibinin tarayıcısı maçı yönetir, oyuncular birbirine WebRTC ile bağlanır.

## Yeniden derlemek

1. `kaynak` klasörünü başka bir yere kopyala, `sayfa.html` dosyasının adını `index.html` yap, bir üstteki `varlik` klasörünü içine kopyala.
2. `npm install`
3. `araclar/derle.sh` komutu yayımlanacak dosyaları `yayin/` klasörüne koyar.

## Nerede ne var

- `src/ayar.js`: silahlar, fiyatlar, hasar, tur süreleri. İki sürüm birlikte oynanamayacaksa buradaki `SURUM` artırılır.
- `src/kural.js`: tur, para, bomba kuralları
- `src/bot.js`: botlar
- `src/ag.js`: çevrim içi bağlantı
- `src/sis.js`: sis bombasının hesabı (odaya yayılma, mermi deliği, el bombasıyla açılma). `src/sisciz.js` onu ekrana çizer.
- `src/sw.js`: oyunu tarayıcıda saklar, bir kez açılan oyun bağlantı kopukken de açılır. `liste.json` derlemede yazılır ve hangi dosyanın hangi içerikte olduğunu söyler. `src/saklayici.js` yeni sürüme ne zaman geçileceğine karar verir.
- `araclar/haritalar/`: haritaların tarifi. Değiştirince sırayla `araclar/hepsi.sh 110 ad`, `node araclar/navyap.mjs ad`, `python3 araclar/ikon.py`, `python3 araclar/kart.py`, `araclar/derle.sh` çalıştırılır.

## Denemeler

- `node test/sim.mjs harita maç zorluk kişi tür`: botlarla hızlandırılmış maç
- `node test/sis.mjs` ve `node test/sis2.mjs harita`: sisin hesabı ve maç kuralları
- `python3 test/t17.py harita`: iki tarayıcıda sis, `python3 test/t18.py`: saklama ve sürüm geçişi, `python3 test/tel.py kare.png harita tür`: telefon yerleşimi

## Doğuşlar ve bot zorluğu

- `node araclar/dogus.mjs [ad]`: iki takımın doğma noktaları birbirini görüyor mu bakar. Harita ya da doğuş değişince çalıştırılır, gören çift 0 olmalı.
- `node test/dmdogus.mjs`: ölüm maçında doğduğu anda rakip görenlerin oranı.
- `node test/botol.mjs`: her zorlukta botun bir insanı kaç saniyede vurduğu. Zorluklar `src/bot.js` içindeki `ZOR` tablosunda (1 çok kolay, 4 zor).
- `python3 test/t21.py`: zorluk seçimi, bot adları ve konuşan göstergesi.
