class_name Mac
extends RefCounted
# Maçın hakemi (Bomba): turlar, para, hasar, bomba, yerdeki silahlar. Oda sahibinde çalışır; ekrana, sese ve girdiye bağlı değildir.
# Zaman saniyedir. Olan biteni haber() ile duyurur; kime 0 ise herkese gider
signal haber(kime: int, m: Dictionary)
const YENI := 20.0 # maç bitince yenisine kalan süre
class Kisi extends RefCounted:
	var id := 0
	var ad := ""
	var tk := "A"
	var bot := false
	var zeka: Bot = null
	var canli := false
	var can := 0.0
	var zirh := 0.0
	var kask := false
	var kit := false
	var para := 0
	var bir = null # {s, m, y, kul}
	var iki = null
	var el := {}
	var alis := [] # bu tur alınanlar: [ad, fiyat]
	var c4 := false
	var sil := "bicak"
	var k := 0
	var a := 0
	var d := 0
	var puan := 0
	var tur_k := 0
	var ist := {} # maç sonu için sayımlar: hs, has, bic, bom, cozk, yil, sil {ad -> öldürme}
	func say(k: String, n := 1.0) -> void: ist[k] = ist.get(k, 0.0) + n
	var renk := 0
	var kap := {} # kendi silah kaplamaları: ad -> Kaplama.kod
	var ping := 0
	var ver := {} # bana hasar verenler: id -> toplam
	var y := Vector3.ZERO # ayak
	var h := Vector3.ZERO
	var yaw := 0.0
	var pitch := 0.0
	var cuk := 0.0
	var egik := false
	var yerde := true
	var kul := false # kullan tuşu basılı
	var dol := false # silahını dolduruyor
	var durb := 0 # dürbün basamağı
	var eld := 0 # el bombası: 1 pimi çekili, 2 uzağa, 3 alttan atıyor
	var kor := 0.0 # flaş: bu ana kadar göremez
	var dn := 0 # doğuş numarası; eskiden kalan konum haberleri sayılmaz
	var istek := "" # geçmek istediği takım
	var kon_t := 0.0
	var jeton := 5.0
	var jz := 0.0
	var bz := 0.0
	var ses_t := 0.0
	var isler: Array[float] = [] # son işaretlerinin anları
	func bosmu() -> bool: var e = silahi(sil); return e != null and e.m == 0
	func silahi(s: String) -> Variant: return bir if bir and bir.s == s else iki if iki and iki.s == s else null
	func goz() -> Vector3: return y + Vector3(0, lerpf(Govde.GOZ_AYAK, Govde.GOZ_CUK, cuk), 0)
var w: Dunya
var yol: Yol
var simdi: Callable
var kisiler := {} # id -> Kisi
var hedef := 8 # kazanmak için tur
var uzatma := true
var faz := "bekle" # bekle, don, oyun, kurulu, son, bitti
var son := 0.0
var satin_son := 0.0
var tur := 0
var skor := {"A": 0, "S": 0}
var seri := {"A": 0, "S": 0} # üst üste kayıp
var uz := 0
var uz_t := 0
var c4 := {"d": "yok"}
var yer := {} # id -> yerdeki silah
var kuran := 0
var sesler := [] # botların duyacağı sesler: {y, r, id, tip}
var gecmis := []
var tum_silah := {} # doluysa herkes her tur takımının bu silahıyla doğar (satın alma gelene kadar): {"A": "kurt", "S": "pars"}
var yeni_tur: Callable
var isaret: Callable # bir oyuncu yer ya da rakip işaretledi (botlar için)
var kadro: Callable # tur kurulmadan önce: odaya giren, çıkan, takım değiştiren
var yeniden := false # maç bitince yenisi başlar
var telsizci: Callable # bir oyuncu telsizden hazır söz söyledi (botlar için)
var no := 0 # kaçıncı maç
var takas := 0 # bu maçta takımların yer değiştirme sayısı
var _sayac := 1
var _kirli := true
var _durum_t := 0.0
var P: Dictionary = Ayar.v.para
var SUR: Dictionary = Ayar.v.sure
var bomb: Bombalar
func _init(dunya: Dunya, yol_: Yol, saat: Callable) -> void:
	w = dunya; yol = yol_; simdi = saat; bomb = Bombalar.new(w, simdi); bomb.haber.connect(func(m): haber.emit(0, m)); bomb.patladi.connect(_patladi); bomb.yakti.connect(_yakti)
# ---- oyuncular ----
func ekle(id: int, ad: String, tk: String, bot := false, kap := {}) -> Kisi:
	var p := Kisi.new(); p.id = id; p.kap = kap; p.ad = ad; p.tk = tk; p.bot = bot; p.para = int(P.bas); kisiler[id] = p; renk_ver(p); _kirli = true
	if faz == "don": dogur(p)
	return p
func renk_ver(p: Kisi) -> void: # takım içindeki boş ilk renk
	var d := hepsi(p.tk).filter(func(q): return q != p).map(func(q): return q.renk); p.renk = 0
	while d.has(p.renk): p.renk += 1
func cikar(id: int) -> void:
	var p: Kisi = kisiler.get(id)
	if p == null: return
	if p.canli:
		p.canli = false; var es := hepsi(p.tk, true)
		if faz == "don" and p.c4 and es: p.c4 = false; var q: Kisi = es.pick_random(); q.c4 = true; c4 = {"d": "tas", "tas": q.id}; env(q); haber.emit(q.id, {"t": "aldin", "s": "c4", "yer": true})
		if faz != "don": dok(p)
	if c4.get("kim", -1) == id and c4.d in ["kur", "coz"]: _c4_birak()
	kisiler.erase(id); _kirli = true
	if hepsi().size() < 2 and faz != "bitti": # tek kaldı: skor durur, arkadaşı beklenir
		faz = "bekle"; son = 0; c4 = {"d": "yok"}
		for q in hepsi(): q.canli = false
	else: denetle()
func hepsi(tk := "", canli = null) -> Array: return kisiler.values().filter(func(p): return (tk == "" or p.tk == tk) and (canli == null or p.canli == canli))
func dusman(a: Kisi, b: Kisi) -> bool: return a != b and a.tk != b.tk
# ---- tur akışı ----
func basla() -> void:
	skor = {"A": 0, "S": 0}; seri = {"A": 0, "S": 0}; tur = 0; uz = 0; gecmis = []; no += 1; takas = 0
	for p in hepsi(): p.k = 0; p.a = 0; p.d = 0; p.puan = 0; p.ist = {}; p.para = int(P.bas); bosalt(p); p.canli = false
	tur_basla()
func dengele() -> bool:
	for i in 10:
		var a := hepsi("A"); var s := hepsi("S")
		if absi(a.size() - s.size()) < 2 and a and s: return true
		var b := a if a.size() > s.size() else s
		if b.size() < 2: return not a.is_empty() and not s.is_empty()
		var L := b.filter(func(q): return q.bot); var p: Kisi = L[0] if L else b[-1]; p.tk = "S" if p.tk == "A" else "A"; renk_ver(p); bosalt(p); _soyle("%s %s takımına geçti" % [p.ad, Ayar.v.takim[p.tk]])
	return true
func _soyle(x: String) -> void: haber.emit(0, {"t": "yazi", "x": x})
func tur_basla() -> void:
	if kadro: kadro.call()
	if not dengele(): faz = "bekle"; son = 0; durum(); return
	if faz == "bekle":
		for p in hepsi(): bosalt(p); p.canli = false # ısınma silahları gider
	tur += 1; var U := 3 if hedef > 4 else 2; var yari := ""
	if tur == hedef and hedef > 1: yari = "devre"
	elif uzatma and skor.A == skor.S and skor.A == hedef - 1 + uz * U: yari = "uzatma"
	elif uz and tur == uz_t + U: yari = "uzdevre"
	if yari: _yari(yari)
	yer.clear(); kuran = 0; c4 = {"d": "yok"}; sesler = []; bomb.temizle()
	if yeni_tur: yeni_tur.call()
	var l := {}
	for t in ["A", "S"]: l[t] = Harita.DOGUS[t].duplicate(); l[t].shuffle()
	for p in hepsi(): dogur(p, l[p.tk].pop_back() if l[p.tk] else Harita.DOGUS[p.tk][0])
	var a := hepsi("A", true); var ins := a.filter(func(p): return not p.bot); var T: Kisi = (ins if ins and randf() < .5 else a).pick_random()
	if T: T.c4 = true; c4 = {"d": "tas", "tas": T.id}
	faz = "don"; var n: float = simdi.call(); var tan := tur == 1 or yari in ["devre", "uzdevre"]; var don: float = SUR.don + (4 if tur == 1 else 0) + (Kursu.TANIT if tan else 0.0); son = n + don; satin_son = n + don + SUR.satin
	for p in hepsi(): env(p)
	durum(); var kp := {}; if tan: for p in hepsi(): kp[p.id] = p.kap
	haber.emit(0, {"t": "tur", "n": tur, "tan": tan, "kap": kp})
# devre ve uzatma başı: para ve eşya sıfırlanır, uzatmanın ilk yarısı dışında takımlar yer değiştirir
func _yari(t: String) -> void:
	var deg := t != "uzatma"
	if not deg: uz += 1; uz_t = tur
	for p in hepsi():
		if deg: p.tk = "S" if p.tk == "A" else "A"
		bosalt(p); p.para = 10000 if uz else int(P.bas); p.canli = false
	if deg: skor = {"A": skor.S, "S": skor.A}; takas += 1
	seri = {"A": 0, "S": 0}; haber.emit(0, {"t": "devre", "uz": uz, "yer": deg})
func _isinma() -> void: # arkadaşını beklerken boş haritada gezilir, atış yapılır
	var t := tum_silah; tum_silah = {"A": "kurt", "S": "pars"}
	for p in hepsi("", false): dogur(p)
	tum_silah = t
var kazanma: int: # maçı bitiren tur sayısı (uzatmada artar)
	get: return hedef + uz * (3 if hedef > 4 else 2) if uz else hedef
func bosalt(p: Kisi) -> void: p.bir = null; p.iki = null; p.zirh = 0; p.kask = false; p.kit = false; p.el = {}; p.alis = []
static func yeni_silah(p: Kisi, s: String) -> Dictionary: var S := Ayar.silah(s); return {"s": s, "m": int(S.get("sar", 0)), "y": int(S.get("yed", 0)), "kul": false, "kp": int(p.kap.get(s, 0))} # kaplama silahta kalır: başkası alınca da görünür
func dogur(p: Kisi, d := Vector3.INF) -> void:
	var eski := p.canli; p.can = 100; p.canli = true; p.ver.clear(); p.c4 = false; p.kul = false; p.jeton = 5; p.eld = 0; p.kor = 0
	if not eski: bosalt(p)
	p.alis = []
	if p.iki == null: p.iki = yeni_silah(p, "serce" if p.tk == "A" else "kumru")
	if tum_silah: p.bir = yeni_silah(p, tum_silah[p.tk]); p.iki = yeni_silah(p, p.iki.s); p.zirh = 100; p.kask = true
	else:
		for e in [p.bir, p.iki]: if e: var S := Ayar.silah(e.s); e.m = int(S.sar); e.y = int(S.yed)
	p.sil = p.bir.s if p.bir else p.iki.s if p.iki else "bicak"
	if d == Vector3.INF: d = Harita.DOGUS[p.tk].pick_random()
	var b := _dogus_yonu(p.tk, d); p.y = d + Vector3(0, .02, 0); p.yaw = atan2(-b.x, -b.z); p.pitch = 0; p.h = Vector3.ZERO; p.egik = false; p.cuk = 0; p.yerde = true; p.dn = (p.dn + 1) & 255; p.kon_t = simdi.call()
	haber.emit(p.id, {"t": "dog", "dn": p.dn, "y": p.y, "yaw": p.yaw, "s": p.sil}); env(p); _kirli = true
	if p.zeka: p.zeka.dogdu()
var _yon := {}
func _dogus_yonu(tk: String, d: Vector3) -> Vector3: # doğduğu yerden çıkışa giden yolun ilk uzun parçası
	if not _yon.has(d):
		var b: Vector3 = Harita.DOGUS_BAK[tk] - d; var y: Array = yol.yol(d, Harita.DOGUS_BAK[tk]) if yol else []
		if y: for q in y[0]: if Vector2(q.x - d.x, q.z - d.z).length() > 2.6: b = q - d; break
		_yon[d] = b
	return _yon[d]
func kayip(tk: String) -> int: return int(P.kayip[mini(4, seri[tk])])
func tur_bitir(kaz: String, neden: String) -> void:
	if faz in ["son", "bitti", "bekle"]: return
	var kay := "S" if kaz == "A" else "A"; var kp := {"A": kayip("A"), "S": kayip("S")}
	for t in ["A", "S"]: seri[t] = maxi(0, seri[t] - 1) if t == kaz else seri[t] + 1
	skor[kaz] += 1
	for p in hepsi():
		var q: int = int(P.bomba if neden in ["patladi", "cozuldu"] else P.kazan) if p.tk == kaz else kp[p.tk] + (int(P.kurdu) if kay == "A" and kuran else 0)
		if p.tk == "A" and kay == "A" and neden == "sure" and p.canli: q = 0
		para_ver(p, q)
	var L := hepsi(kaz); L.sort_custom(func(x, y): return x.tur_k > y.tur_k or x.tur_k == y.tur_k and x.puan > y.puan); var en: Kisi = L[0] if L else null
	if neden == "cozuldu": en = kisiler.get(c4.get("kim", 0), en)
	elif neden == "patladi": en = kisiler.get(kuran, en)
	if en: en.puan += 2; en.say("yil")
	faz = "son"; son = simdi.call() + SUR.son; gecmis.append([kaz, neden]); haber.emit(0, {"t": "son", "kaz": kaz, "neden": neden, "en": en.id if en else 0, "enk": en.tur_k if en else 0, "sk": skor.duplicate()})
	for p in hepsi(): p.tur_k = 0
	durum()
func para_ver(p: Kisi, n: int) -> void: p.para = clampi(p.para + n, 0, int(P.azami)); env(p)
func denetle() -> void:
	if faz != "oyun" and faz != "kurulu": return
	var a := hepsi("A", true).size(); var s := hepsi("S", true).size()
	if faz == "oyun":
		if a == 0: tur_bitir("S", "oldu")
		elif s == 0: tur_bitir("A", "oldu")
	elif s == 0: tur_bitir("A", "oldu")
func mac_bitir() -> void:
	if faz == "bitti": return
	faz = "bitti"; son = simdi.call() + YENI; var L := hepsi(); L.sort_custom(func(x, y): return x.puan > y.puan); haber.emit(0, {"t": "bitti", "kaz": "A" if skor.A > skor.S else "S", "en": L[0].id if L else 0, "kur": Kursu.sec(L, "A" if skor.A > skor.S else "S")}); durum()
# ---- bildirim ----
func env(p: Kisi) -> void: haber.emit(p.id, {"t": "env", "can": ceili(p.can), "zirh": ceili(p.zirh), "kask": p.kask, "kit": p.kit, "para": p.para, "bir": p.bir.duplicate() if p.bir else null, "iki": p.iki.duplicate() if p.iki else null, "el": p.el.duplicate(), "alis": p.alis.map(func(a): return a[0]), "c4": p.c4, "satin": satin_son}); _kirli = true
func durum() -> void:
	_kirli = false; _durum_t = simdi.call()
	haber.emit(0, {"t": "durum", "faz": faz, "son": son, "tur": tur, "skor": skor.duplicate(), "hedef": kazanma, "uz": uz, "c4": c4.duplicate(), "yer": yer.duplicate(true), "kisi": kisiler.values().map(func(p): return {"id": p.id, "ad": p.ad, "tk": p.tk, "bot": p.bot, "canli": p.canli, "can": ceili(p.can), "k": p.k, "a": p.a, "d": p.d, "puan": p.puan, "para": p.para, "ping": p.ping, "bir": p.bir.s if p.bir else "", "iki": p.iki.s if p.iki else "", "zirh": p.zirh > 0, "kask": p.kask, "kit": p.kit, "renk": p.renk, "c4": p.c4, "kb": p.bir.get("kp", 0) if p.bir else 0, "ki": p.iki.get("kp", 0) if p.iki else 0, "kk": p.kap.get("bicak", 0)})})
# ---- oyunculardan gelenler ----
# s: {dn, y, h, yaw, pitch, cuk, egik, yerde, kul, sil, m}
func konum(id: int, s: Dictionary) -> void:
	var p: Kisi = kisiler.get(id)
	if p == null or not p.canli or s.dn != p.dn: return
	if faz == "don" and Vector2(s.y.x - p.y.x, s.y.z - p.y.z).length() > 1.2: return
	p.y = s.y; p.h = s.h; p.yaw = s.yaw; p.pitch = s.pitch; p.cuk = s.cuk; p.egik = s.egik; p.yerde = s.yerde; p.kul = s.kul; p.dol = s.get("dol", false); p.durb = s.get("durb", 0); p.eld = s.get("eld", 0); p.kon_t = simdi.call()
	if s.sil == "bicak" or p.silahi(s.sil) or p.el.get(s.sil, 0) > 0 or s.sil == "c4" and p.c4: p.sil = s.sil
	var e = p.silahi(p.sil)
	if e and s.has("m") and s.m <= Ayar.silah(p.sil).sar: # şarjör değiştirme oyuncuda işler
		if s.m > e.m and s.yed < e.y: e.y = s.yed
		e.m = s.m
func mesaj(id: int, m: Dictionary) -> void:
	var p: Kisi = kisiler.get(id)
	if p == null: return
	match m.t:
		"at": atis(p, m)
		"bic": bicakla(p, m)
		"sat": sat(p, m.s)
		"iade": iade(p, m.s)
		"brk": birak(p, m.s)
		"al": al(p, m.id)
		"el": firlat(p, m)
		"isa": isaretle(p, m)
		"tls": telsiz(p, m.k)
		"kap": kaplama(p, m.kap)
		"dus": if p.canli and m.h > 0: hasar(p, p, minf(200, m.h), "", 1, {"dus": true})
# duraklatma penceresinde kaplama değişti: kendi silahları hemen yenilenir, başkasından aldığı silah olduğu gibi kalır
func kaplama(p: Kisi, k: Dictionary) -> void:
	var eski := p.kap; p.kap = Kaplama.duzelt_hepsi(k)
	for e in [p.bir, p.iki]: if e and int(e.get("kp", 0)) == int(eski.get(e.s, 0)): e.kp = int(p.kap.get(e.s, 0))
	env(p); durum()
# m: y işaretlenen yer, k nişandaki rakip (0 yok). Yalnız kendi takımı görür; görünmeyen rakip işaretlenemez
func isaretle(p: Kisi, m: Dictionary) -> void:
	var n: float = simdi.call(); p.isler = p.isler.filter(func(t): return n - t < 6)
	if not p.canli or p.isler.size() >= 4 or not faz in ["don", "oyun", "kurulu", "son"]: return
	p.isler.append(n); var y: Vector3 = m.y; var v: Kisi = kisiler.get(m.k); var q := {"t": "isa", "i": p.id, "y": y, "k": 0, "s": ""}
	if v and v.canli and dusman(p, v) and w.gorur(p.goz(), v.y + Vector3(0, 1.2, 0)) and not sis_keser(p.goz(), v.y + Vector3(0, 1.2, 0)): q.k = v.id; q.y = v.y + Vector3(0, .9, 0)
	elif c4.has("p") and (c4.d in ["kurulu", "coz"] or c4.d == "yer" and p.tk == "A") and (c4.p as Vector3).distance_to(y) < 1.4: q.s = "c4"; q.y = c4.p + Vector3(0, .15, 0)
	else:
		var eu := 1.0
		for s in yer.values(): var u: float = (s.p as Vector3).distance_to(y); if u < eu: eu = u; q.s = s.s; q.y = s.p + Vector3(0, .1, 0); q.no = s.id
	for a: Kisi in hepsi(p.tk): if not a.bot: haber.emit(a.id, q)
	if isaret.is_valid(): isaret.call(p, q)
# telsizden hazır söz (Telsiz.SOZ sırası): yalnız kendi takımı duyar
func telsiz(p: Kisi, k: int) -> void:
	var n: float = simdi.call(); p.isler = p.isler.filter(func(t): return n - t < 6)
	if k < 0 or k >= Telsiz.SECMELI or p.isler.size() >= 4 or faz == "bitti": return
	p.isler.append(n); soyle(p, k)
	if telsizci.is_valid(): telsizci.call(p, k)
func soyle(p: Kisi, k: int) -> void:
	for a: Kisi in hepsi(p.tk): if not a.bot: haber.emit(a.id, {"t": "tls", "i": p.id, "k": k})
# m: s silah, o göz, iz, vur [[id, bölge, uzaklık, güç, adet]]
func atis(p: Kisi, m: Dictionary) -> void:
	var s: Dictionary = Ayar.v.silah.get(m.s, {})
	if not p.canli or not s.has("rpm") or not faz in ["oyun", "kurulu", "son"]: return
	var e = p.silahi(m.s)
	if e == null: return
	var n: float = simdi.call(); p.jeton = minf(5, p.jeton + (n - p.jz) / 60 * s.rpm * 1.15); p.jz = n # hızlı ateş hilesine karşı
	if p.jeton < .6: return
	p.jeton -= 1; e.kul = true; p.sil = m.s
	if p.bot: e.m = maxi(0, e.m - 1)
	sesler.append({"y": p.y + Vector3(0, 1.5, 0), "r": 13.0 if s.has("sessiz") else 55.0, "id": p.id, "tip": "at"}); haber.emit(0, {"t": "at", "i": p.id, "s": m.s, "o": m.o, "iz": m.iz}); bomb.mermi(m.o, m.iz, s)
	for q in m.vur:
		var v: Kisi = kisiler.get(q[0])
		if v == null or not v.canli or not dusman(p, v): continue
		hasar(v, p, Ayar.menzil_hasar(s, maxf(0, q[2])) * float(Ayar.v.carpan[q[1]]) * minf(1, q[3]) * mini(9, q[4]), m.s, q[1], {"del": q[3] < 1})
func bicakla(p: Kisi, m: Dictionary) -> void:
	var n: float = simdi.call()
	if not p.canli or faz in ["don", "bitti"] or n - p.bz < .33: return
	p.bz = n; haber.emit(0, {"t": "bic", "i": p.id, "agir": m.get("agir", false)}); var v: Kisi = kisiler.get(m.get("h", 0))
	if v == null or not v.canli or not dusman(p, v) or Vector2(v.y.x - p.y.x, v.y.z - p.y.z).length() > 2.6: return
	hasar(v, p, Bicak.hasar(m.get("agir", false), Bicak.arkadan(v.yaw, p.yaw)), "bicak", 1, {})
func hasar(v: Kisi, p: Kisi, h: float, sil: String, b: int, ek: Dictionary) -> void:
	if not v.canli or h <= 0 or faz in ["don", "bitti"]: return
	var kor: bool = false if ek.has("dus") else (v.kask and v.zirh > 0 if b == 0 else b != 3 and v.zirh > 0); var z := Ayar.zirhla(h, ek.get("oran", Ayar.v.silah.get(sil, {}).get("zirh", 1.0)), v.zirh, kor); v.zirh = maxf(0, v.zirh - z[1])
	if v.zirh <= 0: v.kask = false
	var g := minf(v.can, z[0]); v.can -= z[0]
	if p != v: v.ver[p.id] = v.ver.get(p.id, 0) + g; p.say("has", g)
	var ms := {"t": "vur", "v": v.id, "p": p.id, "h": g, "b": b, "can": maxi(0, ceili(v.can)), "zirh": ceili(v.zirh), "kor": kor, "y": ek.get("y", p.y)}; haber.emit(v.id, ms)
	if p != v: haber.emit(p.id, ms)
	haber.emit(0, {"t": "ac", "v": v.id, "b": b, "yon": (v.y - ek.get("y", p.y)).normalized()})
	if v.zeka: v.zeka.vuruldu(p)
	_kirli = true
	if v.can <= 0: oldur(v, null if p == v else p, sil, ek.merged({"hs": b == 0, "b": b}))
func oldur(v: Kisi, p: Kisi, sil: String, ek: Dictionary) -> void:
	if not v.canli: return
	v.can = 0; v.canli = false; v.d += 1; var y: Kisi = null
	if p:
		for i in v.ver: if v.ver[i] >= 40 and i != p.id and kisiler.has(i): y = kisiler[i]
		if y: y.a += 1; y.puan += 1
		p.k += 1; p.tur_k += 1; _ne_ile(p, sil, ek.get("hs", false)); p.puan += 2; para_ver(p, int(Ayar.v.silah.get(sil, {}).get("odul", 300)))
	haber.emit(0, {"t": "ol", "o": v.id, "k": p.id if p else 0, "y": y.id if y else 0, "s": sil, "hs": ek.get("hs", false), "del": ek.get("del", false), "b": ek.get("b", 1), "yon": (v.y - ek.get("y", p.y if p else v.y)).normalized()})
	if c4.get("kim", -1) == v.id and c4.d in ["kur", "coz"]: _c4_birak()
	dok(v)
	if v.zeka: v.zeka.oldu()
	_kirli = true; denetle()
func _ne_ile(p: Kisi, sil: String, hs: bool) -> void:
	var s: Dictionary = Ayar.v.silah.get(sil, {})
	if hs: p.say("hs")
	if sil == "bicak": p.say("bic")
	elif Ayar.v.eller.has(sil) or not s.has("rpm"): p.say("bom")
	if s.has("rpm") or sil == "bicak": var q: Dictionary = p.ist.get_or_add("sil", {}); q[sil] = q.get(sil, 0) + 1
func dok(p: Kisi) -> void: # ölenin silahı yere düşer
	var s = p.bir if p.bir else p.iki
	if s: yere_koy(s, p, 1.1, randf() * TAU)
	for e in Ayar.v.eller: if p.el.get(e, 0) > 0: yere_koy({"s": e, "m": 1, "y": 0}, p, .8, randf() * TAU); break
	if p.c4: p.c4 = false; _c4_dusur(p)
	p.bir = null; p.iki = null; p.el = {}; p.kit = false; p.alis = []
func yere_koy(e: Dictionary, p: Kisi, hiz: float, yon: float, bek := .25) -> void: # e: {s, m, y, kp}
	var o := p.y + Vector3(0, 1.1, 0); var v := Vector3(-sin(yon), .9, -cos(yon)) * hiz; var id := _sayac; _sayac += 1; var q := Atilan.sonuc(w, o, v); yer[id] = {"id": id, "s": e.s, "m": e.m, "y": e.y, "kp": e.get("kp", 0), "p": q, "o": o, "v": v, "yaw": randf() * TAU, "bas": simdi.call() + bek, "kim": p.id}; haber.emit(0, {"t": "yere", "d": yer[id]})
	if yer.size() > 30: yer.erase(yer.keys()[0])
	_kirli = true
# ---- satın alma, bırakma, alma ----
func satabilir(p: Kisi) -> bool: return p.canli and tum_silah.is_empty() and faz in ["don", "oyun"] and simdi.call() < satin_son and (Harita.ALIM[p.tk] as Rect2).grow(.5).has_point(Vector2(p.y.x, p.y.z))
func fiyat(p: Kisi, s: String) -> int: return 350 if s == "kask" and p.zirh >= 100 else int(Ayar.v.ekip[s].fiyat if Ayar.v.ekip.has(s) else Ayar.v.silah.get(s, {}).get("fiyat", 0))
static func el_toplam(p: Kisi) -> int: return p.el.values().reduce(func(a, b): return a + b, 0)
func sat(p: Kisi, s: String) -> bool:
	var E: Dictionary = Ayar.v.ekip.get(s, Ayar.v.silah.get(s, {})); var f := fiyat(p, s)
	if not satabilir(p) or f <= 0 or E.get("tk", p.tk) != p.tk or p.para < f: return false
	match s:
		"yelek":
			if p.zirh >= 100: return false
			p.zirh = 100
		"kask":
			if p.kask and p.zirh >= 100: return false
			p.kask = true; p.zirh = 100
		"kit":
			if p.kit: return false
			p.kit = true
		_:
			if E.yuva == 4:
				if p.el.get(s, 0) >= E.azami or el_toplam(p) >= Ayar.v.el_azami: return false
				p.el[s] = p.el.get(s, 0) + 1
			else:
				var y := "bir" if E.yuva == 1 else "iki"; var e = p.get(y)
				if e and e.s == s: return false
				if e: yere_koy(e, p, 1.5, p.yaw); p.alis = p.alis.filter(func(a): return a[0] != e.s)
				p.set(y, yeni_silah(p, s)); p.sil = s
	p.para -= f; p.alis.append([s, f]); env(p); haber.emit(p.id, {"t": "aldin", "s": s}); return true
func iade(p: Kisi, s: String) -> bool: # kullanılmamış eşya satın alma süresinde geri verilir
	var i := -1
	for j in p.alis.size(): if p.alis[j][0] == s: i = j
	if i < 0 or not satabilir(p): return false
	var f: int = p.alis[i][1]
	match s:
		"kit": p.kit = false
		"yelek":
			if p.zirh < 100 or p.alis.any(func(a): return a[0] == "kask"): return false
			p.zirh = 0
		"kask":
			if p.zirh < 100: return false
			p.kask = false
			if f >= int(Ayar.v.ekip.kask.fiyat): p.zirh = 0
		_:
			var E := Ayar.silah(s)
			if E.yuva == 4:
				if p.el.get(s, 0) < 1: return false
				p.el[s] -= 1
			else:
				var y := "bir" if E.yuva == 1 else "iki"; var e = p.get(y)
				if e == null or e.s != s or e.kul or e.m < E.sar: return false
				p.set(y, yeni_silah(p, "serce" if p.tk == "A" else "kumru") if y == "iki" else null)
	p.alis.remove_at(i); para_ver(p, f); haber.emit(p.id, {"t": "iade", "s": s}); return true
func birak(p: Kisi, s: String, hiz := 4.2) -> void:
	if not p.canli or faz == "bekle": return
	if s == "c4":
		if p.c4 and c4.d != "kur": p.c4 = false; _c4_dusur(p, true); env(p)
		return
	var y := "bir" if p.bir and p.bir.s == s else "iki" if p.iki and p.iki.s == s else ""
	if y: var e = p.get(y); p.set(y, null); p.alis = p.alis.filter(func(a): return a[0] != s); yere_koy(e, p, hiz, p.yaw, .9); env(p)
func al(p: Kisi, id: int) -> void:
	var d = yer.get(id)
	if d and p.canli and p.y.distance_to(d.p) < 2.6: _alver(p, d)
func _alver(p: Kisi, d: Dictionary) -> void:
	var S := Ayar.silah(d.s)
	if S.yuva == 4:
		if p.el.get(d.s, 0) >= S.azami or el_toplam(p) >= Ayar.v.el_azami: return
		p.el[d.s] = p.el.get(d.s, 0) + 1
	else:
		var y := "bir" if S.yuva == 1 else "iki"; var e = p.get(y)
		if e: yere_koy(e, p, 2, p.yaw, .9)
		p.set(y, {"s": d.s, "m": d.m, "y": d.y, "kul": true, "kp": d.get("kp", 0)})
	yer.erase(d.id); env(p); haber.emit(p.id, {"t": "aldin", "s": d.s, "yer": true}); haber.emit(0, {"t": "yerden", "id": d.id})
# patlama hasarı: Gauss eğrisi, duvar arkası korur
func pat_hasar(o: Vector3, az: float, sig: float, r: float, oran: float, kim: Kisi, sil: String) -> void:
	for v in hepsi("", true):
		var c: Vector3 = v.y + Vector3(0, .75 if v.egik else 1.0, 0); var d := o.distance_to(c)
		if d > r or sil != "c4" and not w.gorur(o + Vector3(0, .12, 0), c) and not w.gorur(o + Vector3(0, .12, 0), v.goz()): continue
		if kim and kim != v and not dusman(kim, v): continue
		hasar(v, kim if kim else v, az * exp(-d * d / (2 * sig * sig)), sil, 1, {"oran": oran, "y": o})
func sis_keser(a: Vector3, b: Vector3) -> bool: return bomb.sis_keser(a, b)
# ---- el bombaları ----
func firlat(p: Kisi, m: Dictionary) -> void:
	if not p.canli or p.el.get(m.tip, 0) <= 0 or not faz in ["oyun", "kurulu", "son"] or not m.o is Vector3 or not m.v is Vector3: return
	if (m.o as Vector3).distance_to(p.goz()) > 2.2 or (m.v as Vector3).length() > 32: return
	p.el[m.tip] -= 1
	if p.el[m.tip] <= 0: p.el.erase(m.tip)
	for i in range(p.alis.size() - 1, -1, -1): if p.alis[i][0] == m.tip: p.alis.remove_at(i); break
	bomb.firlat(p.id, m.tip, m.o, m.v); env(p)
func _patladi(tip: String, p: Vector3, kim: int) -> void:
	sesler.append({"y": p, "r": 60.0 if tip == "he" else 40.0, "id": kim, "tip": "pat"}); var k: Kisi = kisiler.get(kim)
	if tip == "he": pat_hasar(p, 99, 3.25, 9.7, .575, k, "he"); return
	var n: float = simdi.call()
	for v in hepsi("", true): var e := Bombalar.flas(w, p, v.goz(), v.yaw, v.pitch); if e: v.kor = maxf(v.kor, n + e[0] + e[1] * .55); if v.zeka: v.zeka.kor_oldu(p)
func _yakti(p: Vector3, r: float, kim: int, tip: String, L: Array) -> void:
	var k: Kisi = kisiler.get(kim)
	for v in hepsi("", true):
		if v.y.distance_to(p) > r + 1.5 or k and k != v and not dusman(k, v): continue
		for q in L: if Vector2(q.x - v.y.x, q.z - v.y.z).length() < .72 and v.y.y > q.y - .7 and v.y.y < q.y + 1.2: hasar(v, k if k else v, 9, tip, 3, {"y": q}); break
# ---- bomba ----
func _c4_dusur(p: Kisi, at := false) -> void:
	var o := p.y + Vector3(0, 1.0, 0); var v := Vector3(-sin(p.yaw), .5, -cos(p.yaw)) * 4 if at else Vector3.ZERO
	c4 = {"d": "yer", "p": Atilan.sonuc(w, o, v), "o": o, "v": v, "bas": simdi.call() + (1.2 if at else 0.0), "at": p.id if at else 0}; durum()
func _c4_birak() -> void:
	if c4.d == "kur": c4 = {"d": "tas", "tas": c4.kim}
	elif c4.d == "coz": c4.d = "kurulu"; c4.erase("kim")
	durum()
func _c4_tik(n: float) -> void:
	match c4.d:
		"yer":
			for p in hepsi("A", true):
				if Vector2(p.y.x - c4.p.x, p.y.z - c4.p.z).length() < .95 and absf(p.y.y - c4.p.y) < 1.2 and not (p.id == c4.at and n < c4.bas):
					p.c4 = true; c4 = {"d": "tas", "tas": p.id}; env(p); haber.emit(p.id, {"t": "aldin", "s": "c4", "yer": true}); durum(); break
		"tas":
			var p: Kisi = kisiler.get(c4.tas)
			if faz == "oyun" and p and p.canli and p.kul and p.yerde and p.h.length() < 3 and Harita.alan(p.y): c4 = {"d": "kur", "kim": p.id, "tas": p.id, "bas": n, "sure": SUR.kur, "alan": Harita.alan(p.y), "p": p.y}; durum()
		"kur":
			var p: Kisi = kisiler.get(c4.kim)
			if p == null or not p.canli or not p.kul or p.y.distance_to(c4.p) > .5 or faz != "oyun": _c4_birak()
			elif n - c4.bas >= c4.sure:
				p.c4 = false; kuran = p.id; p.puan += 2; para_ver(p, int(P.kuran)); var on := Vector3(-sin(p.yaw), 0, -cos(p.yaw)); var q := p.y + on * .45 + Vector3(0, .5, 0); var o := w.isin(q, q - Vector3(0, 1.2, 0)) if w.gorur(p.y + Vector3(0, .5, 0), q) else {}
				c4 = {"d": "kurulu", "p": o.position if o else p.y, "yaw": p.yaw, "son": n + SUR.c4, "alan": c4.alan}; faz = "kurulu"; son = c4.son; p.say("cozk"); env(p); haber.emit(0, {"t": "kuruldu", "alan": c4.alan, "i": p.id}); durum(); denetle()
		"kurulu":
			if faz == "kurulu":
				for p in hepsi("S", true):
					if p.kul and p.yerde and Vector2(p.y.x - c4.p.x, p.y.z - c4.p.z).length() < 1.5 and absf(p.y.y - c4.p.y) < 1.4: c4.d = "coz"; c4.kim = p.id; c4.bas = n; c4.sure = SUR.kit if p.kit else SUR.coz; durum(); break
		"coz":
			var p: Kisi = kisiler.get(c4.kim)
			if p == null or not p.canli or not p.kul or Vector2(p.y.x - c4.p.x, p.y.z - c4.p.z).length() > 1.8: _c4_birak()
			elif n - c4.bas >= c4.sure: c4.d = "cozuldu"; p.puan += 2; p.say("cozk"); para_ver(p, int(P.cozen)); haber.emit(0, {"t": "cozuldu", "i": p.id}); tur_bitir("S", "cozuldu")
	if c4.d in ["kurulu", "coz"] and n >= c4.son and faz == "kurulu":
		var q: Vector3 = c4.p; c4.d = "patladi"; haber.emit(0, {"t": "patladi", "p": q}); tur_bitir("A", "patladi"); pat_hasar(q + Vector3(0, .3, 0), 500, 7.2, 21, 1, null, "c4")
# ---- zaman ----
func tik(_dt: float) -> void:
	var n: float = simdi.call()
	if faz == "bitti":
		if yeniden and n >= son: basla()
		return
	if faz == "bekle":
		if hepsi().size() >= 2: tur_basla()
		elif hepsi("", false): _isinma(); durum()
		elif _kirli or n - _durum_t > 2: durum()
		return
	for p in hepsi("", true): # ayak sesleri (botlar duysun)
		if p.yerde and not p.egik and n - p.ses_t > .33 and Vector2(p.h.x, p.h.z).length() > 3.4: p.ses_t = n; sesler.append({"y": p.y, "r": 15.0, "id": p.id, "tip": "adim"})
	if faz != "don":
		for p in hepsi("", true):
			if p.y.y < -8: oldur(p, null, "", {}); continue
			for d in yer.values():
				if n < d.bas: continue
				var S := Ayar.silah(d.s)
				if S.yuva == 1 and p.bir or S.yuva == 2 and p.iki or Vector2(d.p.x - p.y.x, d.p.z - p.y.z).length() > .8 or absf(d.p.y - p.y.y) > 1.2: continue
				_alver(p, d); break
	bomb.tik(); _c4_tik(n)
	if n >= son:
		match faz:
			"don": faz = "oyun"; son = n + SUR.tur; durum(); haber.emit(0, {"t": "bas"}); denetle()
			"oyun": tur_bitir("S", "sure")
			"son":
				if maxi(skor.A, skor.S) >= kazanma: mac_bitir()
				else: tur_basla()
	if _kirli and n - _durum_t > .22 or n - _durum_t > 3: durum()
