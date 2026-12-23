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

## Oyuncu modelleri ve takım çizgisi

Gövdeler `src/govde.js` içinde halkalardan örülür (`or`): her halka yükseklik, merkez, yarı genişlik, yarı derinlik ve köşelilik taşır. Dirsek, diz ve bel iki kemikle bükülür (`es` özniteliği). `sade` sürüm uzaktaki oyuncular içindir (yakın model yaklaşık 22 bin üçgen, sade 3,7 bin); eşik uzaklık `istemci.js` `digerleri` içinde görüntü kalitesine göre seçilir. Dış çizgi arka yüzlerin ekranda sabit kalınlıkta şişirilmesidir (`cizgiMal`, kalınlık `CIZGI.en`): takım arkadaşı yeşil, rakip kırmızı. Duvarın arkasından görünmez, ayarlardan kapanır. `FER` gövdelerin en az aydınlığıdır, haritanın pozlamasına göre ayarlanır. Bakmak için: `python3 test/govde.py cikti/g.jpg [harita] [x,y,z]`.

## Ölünce izleme

Ölen oyuncu 1,9 saniye sonra takım arkadaşının gözünden bakar (`gozde`, `izEl`). Eldeki silah modeli izlenenin silahını, ateşini, doldurmasını ve dürbününü gösterir. İzlenen ölünce sıradaki seçilir. Deneme: `python3 test/t22.py`.

## Radar ve işaret

`src/radar.js`: dönen radar, Tab ile bütün harita, X ya da orta tuşla işaret, arka arkaya iki basış tehlike. Rakip yalnızca takımdan biri görürken çıkar, görüş kesilince soru işaretine döner. Radar resimleri `python3 araclar/ikon.py harita` ile çizilir. Deneme: `python3 test/t19.py`.

## Oyun türleri

Tür kuralları `src/turler.js`, seçenekleri `ayar.js` `MOD`. Geri alma bomba kurulu başlar ve silahlar kartla gelir. Silah yarışında iki öldürmede bir yeni silah gelir, sonuncusu altın bıçak. Bomba ve Geri alma türlerinde beraberlikte uzatma açılabilir. Hücum yalnız Kale haritasında oynanır: yedi arena, kuleyi alan bir arena ilerler, rakip kaleyi alan kazanır. Her arenada doğuşların önünde yüksek perde duvar vardır, iki takım birbirini doğduğu yerden göremez. Konumlar 1/170 m biriminde yollanır (`paket.js` `OL`), harita ±192 m içinde kalmalıdır. Deneme: `python3 test/t20.py [hucum geri yaris uzatma]`.

## Harita düzenleyici

Ana menüde "Geliştirici", yalnızca bilgisayarda. Şifre kodda açık yazmaz, `src/duzenle.js` içinde özeti durur. Kod herkese açık olduğu için bu yalnızca bir menü kilididir: düzen, onu yapanın tarayıcısında saklanır ve yalnızca o kişinin kurduğu odalarda geçerlidir.

- `src/duzen.js`: düzen listesinin biçimi, doğrulama, çarpışma ve bot yolları, uyarılar. DOM kullanmaz, hakem de kullanır.
- `src/duzenciz.js`: taşınan parçaların ve yazıların çizimi. `src/duzenle.js`: arayüz.
- Oda sahibi listeyi `yukle` iletisiyle konuklara yollar, konuk listeyi yeniden doğrular. Konuktan düzen kabul edilmez.
- Haritanın tarifi değişince eski düzenler geçersiz olur (`ozu`). Pişmiş gölgeler ve radar resmi düzenle değişmez, botlar yeni açılan geçitleri kullanmaz.
- Deneme: `SIFRE=... python3 test/t23.py`

## Eldeki silahın görünümü ve renkler

`src/model.js` içindeki `ELDE` bölümü yalnızca birinci şahıs silahta çalışır: malzemeye göre pürüzlülük ve metallik, aşınmış pah kenarları (`boya` özniteliğinin kesri), çevre yansıması. Bütün görüntünün renk ayarı `src/cizim.js` `tonla` işlevindedir. Üstteki oyuncu kartları `arayuz.js` `canlar`; rakibin canı ve silahı gösterilmez, telefonda küçük kareler kalır. Hızlı bakış: `python3 test/gor.py tashan cikti/x.jpg "elde('kurt',47,3.15,12,-.75,-.02,null,0,'A',960,540)"`.
