class_name Botlar
extends RefCounted
# Botların ortak aklı: tur planı, uyarılar, adlar, satın alma
var mac: Mac
var zor: Dictionary
var l := {} # id -> Bot
# A: hedef alan, tarz, git: alana giriliyor, en_gec: giriş için son an. S.al: alan -> {k: uyarı gücü, t: son haber}
var tahta := {"A": {"hedef": "A", "tarz": "yavas", "git": true, "en_gec": 0.0}, "S": {"al": {}}}
var _bak_t := 0.0
var alanlar := {} # bomba alanı -> kurulabilecek noktalar
var takilan := {} # yol ağı denetimi: botların takıldığı yerler
func _init(m: Mac, seviye := 2) -> void:
	mac = m; zor = Bot.ZOR[clampi(seviye, 1, 4)]; mac.yeni_tur = yeni_tur; var Y := mac.yol
	for a in Harita.HEDEF: alanlar[a] = []
	for i in Y.nokta.size():
		var a := Harita.alan(Y.nokta[i])
		if a and Y.uzak[i] >= 2 and absf(Y.nokta[i].y - Harita.HEDEF[a][1] - .2) < .3: alanlar[a].append(Y.nokta[i])
func zorluk(s: int) -> void:
	zor = Bot.ZOR[clampi(s, 1, 4)]
	for b: Bot in l.values(): b.ayarla()
func ekle(id: int, tk: String) -> Mac.Kisi:
	var p := mac.ekle(id, _ad(), tk, true); p.zeka = Bot.new(self, p); l[id] = p.zeka
	if p.canli: p.zeka.dogdu()
	return p
func cikar(id: int) -> void:
	if l.has(id): l[id].birak(); l.erase(id)
	mac.cikar(id)
func birak() -> void:
	for id in l.keys(): cikar(id)
	mac.yeni_tur = Callable(); mac = null
func _ad() -> String: # önce istenen adlar, sonra ötekiler; aynı ad iki kez verilmez
	var L: Array = Ayar.v.botad; var n := int(Ayar.v.botad_ilk); var var_ := mac.hepsi().map(func(q): return q.ad); var bos := func(a): return not var_.has("BOT " + a)
	var s := L.slice(0, n).filter(bos); if s.is_empty(): s = L.slice(n).filter(bos)
	return "BOT " + (s if s else L).pick_random()
func yeni_tur() -> void:
	alim = {}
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
func takildi(y: Vector3) -> void: var k := Vector3i((y / 1.2).round()); takilan[k] = takilan.get(k, 0) + 1
# Alım planı takımca, tur başına bir kez: tabanca (ilk tur), tam, zorla (yarım alım), biriktir
var alim := {}
var nisanci := {} # takımın keskin nişancısı: Kartal'ı o alır
static func fiyat(s: String) -> int: return int(Ayar.v.ekip[s].fiyat if Ayar.v.ekip.has(s) else Ayar.v.silah[s].fiyat)
static func tufek(tk: String) -> String: return "kurt" if tk == "A" else "pars"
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
			elif r < .88 and tk == "S": s.call("kit")
		"tam", "zorla":
			var zor_: bool = alim[tk] == "zorla"
			if not iyi(p.bir):
				if nisanci[tk] == p.id and p.para >= fiyat("kartal") + yelek and r < .85: s.call("kartal")
				elif p.para >= t + (yelek if zor_ else 350): s.call(tufek(tk))
				elif p.bir == null and p.para >= fiyat("akrep") + (0 if zor_ else yelek): s.call("akrep" if r < .68 else "kirpi")
				elif p.bir == null and p.para >= fiyat("sahin") + yelek: s.call("sahin")
			if p.para >= 350: s.call("kask" if p.para >= kask or p.zirh >= 100 else "yelek")
		"biriktir":
			var kalan: int = p.para + mac.kayip(tk) - t - kask
			if p.bir: s.call("yelek")
			elif kalan > fiyat("sahin") and r < .35: s.call("sahin")
	if tk == "S" and not p.kit and alim[tk] in ["tam", "zorla"] and p.para >= 400 and randf() < .75: s.call("kit")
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
	for b: Bot in l.values(): b.tik(n, dt)
