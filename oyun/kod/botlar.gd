class_name Botlar
extends RefCounted
# Botların ortak aklı: tur planı, uyarılar, adlar, satın alma
var mac: Mac
var zor: Dictionary
var l := {} # id -> Bot
# A: hedef alan, tarz, git: alana giriliyor, en_gec: giriş için son an. S.al: alan -> {k: uyarı gücü, t: son haber}
var tahta := {"A": {"hedef": "A", "tarz": "yavas", "git": true, "en_gec": 0.0}, "S": {"al": {}}}
var _bak_t := 0.0
var _hak := 0 # bu adımda kalan karar hakkı
var alanlar := {} # bomba alanı -> kurulabilecek noktalar
var takilan := {} # yol ağı denetimi: botların takıldığı yerler
func _init(m: Mac, seviye := 2) -> void:
	mac = m; zor = Bot.ZOR[clampi(seviye, 1, 4)]; mac.yeni_tur = yeni_tur; mac.isaret = isaret; mac.telsizci = telsiz; var Y := mac.yol
	for a in Harita.HEDEF: alanlar[a] = []
	for i in Y.nokta.size():
		var a := Harita.alan(Y.nokta[i])
		if a and Y.uzak[i] >= 2 and absf(Y.nokta[i].y - Harita.HEDEF[a][1] - .2) < .3: alanlar[a].append(Y.nokta[i])
func zorluk(s: int) -> void:
	zor = Bot.ZOR[clampi(s, 1, 4)]
	for b: Bot in l.values(): b.ayarla()
func ekle(id: int, tk: String) -> Mac.Kisi:
	var p := mac.ekle(id, _ad(), tk, true, Kaplama.rastgele()); p.zeka = Bot.new(self, p); l[id] = p.zeka
	if p.canli: p.zeka.dogdu()
	return p
func cikar(id: int) -> void:
	if l.has(id): l[id].birak(); l.erase(id)
	mac.cikar(id)
func birak() -> void:
	for id in l.keys(): cikar(id)
	mac.yeni_tur = Callable(); mac.isaret = Callable(); mac.telsizci = Callable(); mac = null
func _ad() -> String: # önce istenen adlar, sonra ötekiler; aynı ad iki kez verilmez
	var L: Array = Ayar.v.botad; var n := int(Ayar.v.botad_ilk); var var_ := mac.hepsi().map(func(q): return q.ad); var bos := func(a): return not var_.has("BOT " + a)
	var s := L.slice(0, n).filter(bos); if s.is_empty(): s = L.slice(n).filter(bos)
	return "BOT " + (s if s else L).pick_random()
# takım arkadaşının işareti: rakipse bütün botlar oraya döner, yerse en yakın iki bot gidip tutar, silahsa en yakını alır
func isaret(p: Mac.Kisi, q: Dictionary) -> void:
	var n: float = mac.simdi.call(); var L := l.values().filter(func(b): return b.p.canli and b.p.tk == p.tk)
	if q.k:
		for b: Bot in L: b.duy({"tip": "isaret", "y": q.y}, b.uzak(q.y) * .3, n)
		return
	L = L.filter(func(b): return not b.p.c4 and not b.kul and (not q.has("no") or not iyi(b.p.bir))); L.sort_custom(func(a, b): return a.uzak(q.y) < b.uzak(q.y))
	var on := Vector3(q.y.x - p.y.x, 0, q.y.z - p.y.z).normalized()
	for b: Bot in L.slice(0, 1 if q.s else 2): b.emir = {"y": q.y, "t": (mac.son if mac.faz == "don" else n) + 12, "faz": mac.faz, "bak": q.y + on * 9, "no": q.get("no", -1)}
# telsizden gelen istek: alan değiştirme, izleme, tutma, yardım, silah verme. Biri "Tamam" der
var _yanit := [] # söylenecekler: {b, t, k}
func telsiz(p: Mac.Kisi, k: int) -> void:
	var n: float = mac.simdi.call(); var L := l.values().filter(func(b): return b.p.canli and b.p.tk == p.tk)
	if p.bot or L.is_empty() or not mac.faz in ["don", "oyun", "kurulu"]: return
	L.sort_custom(func(a, b): return a.uzak(p.y) < b.uzak(p.y)); var bas: float = mac.son if mac.faz == "don" else n; var uyan: Bot = L[0]; var soz := 6
	if k < 2:
		if mac.faz == "kurulu": return
		_yonel("A" if k == 0 else "B", p.tk, L, n)
	elif k < 5:
		if not p.canli: return
		var Q := L.filter(func(b): return not b.kul and (k == 2 or not b.p.c4)); var yan := Vector3(-sin(p.yaw), 0, -cos(p.yaw)) * 9
		if Q.is_empty(): return
		uyan = Q[0]
		for i in mini([4, 2, 3][k - 2], Q.size()): Q[i].yokla = false; Q[i].kar_t = 0; Q[i].emir = {"y": p.y, "t": bas + [30, 35, 14][k - 2], "faz": mac.faz, "bak": p.y + yan, "no": -1, "kim": p.id if k == 2 else 0, "ara": 2.4 + i * .8}
	elif k == 5:
		if not p.canli or iyi(p.bir) or n > mac.satin_son: return
		uyan = _silah_ver(p, L); soz = 9
		if uyan == null: uyan = L[0]; soz = 8
	else: return
	_yanit.append({"b": uyan, "t": n + randf_range(.5, 1.1), "k": soz})
func _yonel(a: String, tk: String, L: Array, n: float) -> void: # takım öteki alana döner
	if tk == "S":
		for i in (L.size() - 1 if L.size() > 2 else L.size()): var b: Bot = L[i]; b.gorev = a; b.tut_no = -1; b.kaydi = n + 25; b.emir = {}; b.kar_t = 0
		return
	var A: Dictionary = tahta.A; var R: Array = Harita.ROTA[a]; var ortak := randi() % R.size(); A.hedef = a
	if mac.faz == "oyun": A.git = false; A.en_gec = n - (mac.son - Ayar.v.sure.tur) + randf_range(11, 17)
	for b: Bot in L:
		var ro: Array = R[ortak]; var eu := INF; b.emir = {}; b.yokla = false; b.hazir = false; b.yer = {}; b.kur_yer = Vector3.INF; b.rota_no = ortak; b.rota_i = 0; b.kar_t = 0
		if mac.faz != "don":
			for i in ro.size():
				if b.uzak(ro[i]) < eu: eu = b.uzak(ro[i]); b.rota_i = i
func _silah_ver(p: Mac.Kisi, L: Array) -> Bot: # parası en çok olan bot tüfek alıp önüne bırakır
	var t := tufek(p.tk); var f := fiyat(t); var V := L.filter(func(b): return mac.satabilir(b.p) and b.p.para >= f)
	if V.is_empty(): return null
	V.sort_custom(func(a, b): return a.p.para > b.p.para); var b: Bot = V[0]; b.yaw = b.yon(p.y); b.p.yaw = b.yaw; var eski: Array = mac.yer.keys(); var h := clampf((Bot.uzak_y(p.y, b.p.y) - .9) * .8, .6, 7) # ayağının dibine düşsün
	if iyi(b.p.bir): mac.birak(b.p, b.p.bir.s, h); mac.sat(b.p, t)
	else:
		mac.sat(b.p, t); mac.birak(b.p, t, h)
		if b.p.para >= f: mac.sat(b.p, t)
	for i in mac.yer: if not eski.has(i) and iyi(mac.yer[i]): mac.haber.emit(p.id, {"t": "isa", "i": b.p.id, "y": mac.yer[i].p + Vector3(0, .1, 0), "k": 0, "s": mac.yer[i].s})
	return b
func yeni_tur() -> void:
	alim = {}; _eller.clear(); _yanit.clear()
	var h: Array = Harita.HEDEF.keys(); var r := randf(); var tarz := "hizli" if r < .28 else "bol" if r < .60 else "yavas"; tahta = {"A": {"hedef": h.pick_random(), "tarz": tarz, "git": tarz == "hizli", "en_gec": randf_range(15, 27) if tarz == "bol" else randf_range(20, 40), "say": 0}, "S": {"al": {}}}
	var s := mac.hepsi("S").filter(func(p): return p.bot); var kay := int(mac.tur / 2.0)
	for i in s.size(): var b: Bot = s[i].zeka; b.gorev = h[(i + kay) % h.size()] if i < h.size() * 2 else "O"; if s.size() >= 3 and i == 2 and randf() < .6: b.gorev = "O"
	var L: Array = Harita.ROTA[tahta.A.hedef]; var ortak := randi() % L.size()
	for p in mac.hepsi("A"): if p.zeka: p.zeka.rota_no = randi() % L.size() if tahta.A.tarz == "bol" else ortak
	for t in ["A", "S"]: # arada biri takımdan önce ortayı yoklar
		var K := mac.hepsi(t).filter(func(p): return p.zeka != null)
		for p in K: p.zeka.yokla = false
		if K.size() >= 3 and randf() < (.45 if t == "A" else .30): K.pick_random().zeka.yokla = true
func kurulacak(a: String) -> Vector3: return alanlar[a].pick_random() if alanlar[a] else Harita.alan_orta(a)
# savunan botun gördüğü ya da duyduğu düşman, yakınındaki alanın uyarısını artırır
func bildir(y: Vector3, k: float, n: float) -> void:
	for a in Harita.HEDEF:
		var c := Harita.alan_orta(a)
		if Vector2(c.x - y.x, c.z - y.z).length() + maxf(0, absf(c.y - y.y) - 2.4) * 9 > 19: continue
		var q: Dictionary = tahta.S.al.get_or_add(a, {"k": 0.0, "t": n}); q.k = minf(4, maxf(0, q.k - (n - q.t) / 5) + k); q.t = n
# saldıranlar toplanınca, süre dolunca ya da çatışma başlayınca alana birlikte girer
func _giris(n: float) -> void:
	var A: Dictionary = tahta.A
	if A.git or mac.faz != "oyun": return
	var L := mac.hepsi("A", true); var gec: float = n - (mac.son - Ayar.v.sure.tur); var k := mac.hepsi("S", true).size()
	if A.say > k: A.en_gec = minf(A.en_gec, gec + randf_range(3, 8)) # savunma eksildi: fırsat
	A.say = k; A.git = gec > A.en_gec or gec > A.en_gec * .6 and L.all(func(p): return not p.bot or p.zeka.hazir)
# ---- el bombaları: takımca ----
var _eller: Array[Dictionary] = [] # son atılanlar: {tip, y, t, tk}
var _sis_y := {} # alan -> sisin atılacağı yerler
func el_bos(tip: String, y: Vector3, n: float, tk: String) -> bool: # aynı yere kısa arayla aynı şey atılmaz
	return not _eller.any(func(e): return e.tk == tk and e.tip == tip and n - e.t < {"sis": 15.0, "flas": 2.6, "he": 3.0}.get(tip, 7.0) and e.y.distance_to(y) < (9.0 if tip == "flas" else 5.5))
func el_ayir(tip: String, y: Vector3, n: float, tk: String) -> void: _eller.append({"tip": tip, "y": y, "t": n, "tk": tk}); if _eller.size() > 24: _eller.pop_front()
func sis_yeri(a: String) -> Vector3: # savunmanın alana takviye geldiği yolun ağzı
	if not _sis_y.has(a):
		_sis_y[a] = []
		for c in 3:
			var r := mac.yol.yol(Harita.DOGUS.S[0], Harita.alan_orta(a), c * 31)
			if r.is_empty(): continue
			var L: PackedVector3Array = r[0]; var kal := 8.5; var i := L.size() - 1
			while i > 0 and kal > 0: kal -= L[i].distance_to(L[i - 1]); i -= 1
			_sis_y[a].append(L[i])
	return _sis_y[a].pick_random() if _sis_y[a] else Harita.alan_orta(a)
func flas_uyar(kim: Bot, y: Vector3, an: float) -> void: # takım, kendi flaşına arkasını döner
	for b: Bot in l.values():
		if b.p.canli and b.p.tk == kim.p.tk and (b == kim or randf() < .8 and Bot.uzak_y(b.p.y, y) < 34): b.el.kac = {"y": y, "bas": an - .85, "son": an + .1}
func takildi(y: Vector3) -> void: var k := Vector3i((y / 1.2).round()); takilan[k] = takilan.get(k, 0) + 1
# Alım planı takımca, tur başına bir kez: tabanca (ilk tur), tam, zorla (yarım alım), biriktir
var alim := {}
var nisanci := {} # takımın keskin nişancısı: Kartal'ı o alır
static func fiyat(s: String) -> int: return int(Ayar.v.ekip[s].fiyat if Ayar.v.ekip.has(s) else Ayar.v.silah[s].fiyat)
static func tufek(tk: String) -> String: return "kurt" if tk == "A" else "pars"
# tüfek alacak botun seçimi: çoğu takımın ana tüfeğini, kalanı parası yeterse ötekileri alır
static func _tufek_sec(tk: String, para: int) -> String:
	var r := randf(); var a := "fil" if r < .06 else ("sirtlan" if tk == "A" else "vasak") if r < .30 else ""
	return a if a and para >= fiyat(a) else tufek(tk)
static func iyi(e) -> bool: return e != null and fiyat(e.s) >= 2500
func _alim_plani(tk: String) -> String:
	var L := mac.hepsi(tk); var tam := fiyat(tufek(tk)) + fiyat("kask"); var gerek := ceili(L.size() * .6)
	if L.all(func(p): return p.para <= 850 and p.bir == null): return "tabanca"
	if L.filter(func(p): return iyi(p.bir) or p.para >= tam).size() >= gerek: return "tam"
	var on := "S" if tk == "A" else "A"
	if mac.skor[on] == mac.kazanma - 1 or mac.tur == mac.hedef - 1: return "zorla" # kaybedilirse biter ya da para zaten sıfırlanır
	var sonraki := L.filter(func(p): return iyi(p.bir) or p.para + mac.kayip(tk) >= tam).size() >= gerek
	return "biriktir" if randf() < (.82 if sonraki else .55) else "zorla"
func satin_al(p: Mac.Kisi) -> void:
	if mac.tum_silah: return
	var tk := p.tk
	if not alim.has(tk): alim[tk] = _alim_plani(tk)
	if not nisanci.has(tk) or not mac.kisiler.has(nisanci[tk]): var B := mac.hepsi(tk).filter(func(q): return q.bot); nisanci[tk] = B.pick_random().id if B else 0
	var s := func(a: String) -> bool: return mac.sat(p, a)
	var r := randf(); var t := fiyat(tufek(tk)); var yelek := fiyat("yelek"); var kask := fiyat("kask")
	match alim[tk]:
		"tabanca":
			if r < .52: s.call("yelek")
			elif r < .74: s.call("sahin")
			elif r < .84 and tk == "S": s.call("kit")
			else: _el_al(p, 1.0)
		"tam", "zorla":
			var zor_: bool = alim[tk] == "zorla"
			if not iyi(p.bir):
				if nisanci[tk] == p.id and p.para >= fiyat("kartal") + yelek and r < .85: s.call("kartal")
				elif p.para >= t + (yelek if zor_ else 350): s.call(_tufek_sec(tk, p.para - (yelek if zor_ else 350)))
				elif p.bir == null and p.para >= fiyat("akrep") + (0 if zor_ else yelek): s.call("atmaca" if nisanci[tk] == p.id and p.para >= fiyat("atmaca") + (0 if zor_ else yelek) else (["akrep", "ari" if tk == "A" else "esek", "ari" if tk == "A" else "esek", "kirpi"] as Array).pick_random())
				elif p.bir == null and p.para >= fiyat("sahin") + yelek: s.call("sahin")
			if p.para >= 350: s.call("kask" if p.para >= kask or p.zirh >= 100 else "yelek")
		"biriktir":
			var kalan: int = p.para + mac.kayip(tk) - t - kask
			if p.bir: s.call("yelek")
			elif kalan > fiyat("sahin") and r < .35: s.call("sahin")
	if tk == "S" and not p.kit and alim[tk] in ["tam", "zorla"] and p.para >= 400 and randf() < .75: s.call("kit")
	if alim[tk] == "tam": _el_al(p, 1.0)
	elif alim[tk] == "zorla": _el_al(p, .45)
func _el_al(p: Mac.Kisi, k: float) -> void: # kalan parayla el bombaları; k: hevesi
	var L := [["sis", .60], ["flas", .75], ["molotof" if p.tk == "A" else "yangin", .55], ["he", .55], ["flas", .30]]; L.shuffle()
	for q in L: if randf() < q[1] * k: mac.sat(p, q[0])
func tik(n: float, dt: float) -> void:
	var S := mac.sesler; mac.sesler = []
	for s in S:
		var k: Mac.Kisi = mac.kisiler.get(s.id)
		if k == null: continue
		for b: Bot in l.values():
			if not b.p.canli or not mac.dusman(b.p, k): continue
			var uz := Vector2(s.y.x - b.p.y.x, s.y.z - b.p.y.z).length()
			if uz < s.r: b.duy(s, uz, n)
	if n > _bak_t: _bak_t = n + .4; _giris(n)
	while _yanit and n >= _yanit[0].t: var q: Dictionary = _yanit.pop_front(); if q.b.p.canli: mac.soyle(q.b.p, q.k)
	_hak = 2
	for b: Bot in l.values(): b.tik(n, dt)
# yol araması pahalı: tur başında hepsi aynı adımda karar verince oyun takılıyordu, adım başına en çok iki karar
func sira() -> bool:
	_hak -= 1
	return _hak >= 0
