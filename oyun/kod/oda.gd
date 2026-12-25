class_name Oda
extends RefCounted
# Oda sahibindeki kadro işleri: girene yer açılır, çıkanın yerine bot gelir, takım değişimi, gecikme ölçümü, sohbet
const BOT := 20 # botların numaraları buradan başlar; 1 sahibi, 2-10 konuklar
var ag: Ag
var mac: Mac
var bot: Botlar
var kisi := 5 # takım başına
var bos := false # boş yerler botla dolmaz
var _pt := 0.0
var _soz := {} # no -> son sohbet anları
var kimler := {} # no -> [açılış numarası, kurulum numarası]
var giden: Array[Dictionary] = [] # kopan oyuncuların kaldığı yer: aynı maçta dönen oradan sürdürür
func _init(a: Ag, m: Mac, b: Botlar, n: int) -> void: ag = a; mac = m; bot = b; kisi = n; mac.kadro = tur_oncesi; mac.yeniden = true
func insan(tk: String) -> int: return mac.hepsi(tk).filter(func(p): return not p.bot).size()
func bot_no() -> int:
	var n := BOT
	while mac.kisiler.has(n): n += 1
	return n
func dolu() -> bool: return insan("A") + insan("S") >= kisi * 2
func bot_ekle(tk: String) -> void: bot.ekle(bot_no(), tk)
func _cikacak(tk: String) -> Mac.Kisi: # yerini insana bırakacak bot: önce ölü olan
	var L := mac.hepsi(tk).filter(func(p): return p.bot); L.sort_custom(func(a, b): return not a.canli and b.canli or a.canli == b.canli and a.puan < b.puan); return L[0] if L else null
func _donen(b: Dictionary) -> Dictionary: # numarası ya da adı tutan kayıt
	giden = giden.filter(func(e): return e.mac == mac.no); var K: Array = [b.get("kim", ""), b.get("kur", "")]
	for olcu in 3: # önce açılış, sonra kurulum numarası, en son ad
		for e in giden:
			if e.kim[olcu] == K[olcu] and K[olcu] != "" if olcu < 2 else e.ad == b.ad and b.ad != "Oyuncu": giden.erase(e); return e
	return {}
func katil(no: int, b: Dictionary) -> void:
	var a := insan("A"); var s := insan("S"); var t: String = b.tk; var es := _donen(b)
	if es: t = es.tk if mac.takas % 2 == es.takas % 2 else "S" if es.tk == "A" else "A"
	if t == "?": t = "A" if a < s else "S" if s < a else ["A", "S"].pick_random()
	if insan(t) >= kisi: t = "S" if t == "A" else "A"
	if insan(t) >= kisi: ag.at(no, "Oda dolu"); return
	var ad: String = b.ad; var k := 2
	while mac.hepsi().any(func(p): return p.ad == ad): ad = "%s (%d)" % [str(b.ad).left(12), k]; k += 1
	var para := 0; var cik := _cikacak(t) if mac.hepsi(t).size() >= kisi else null
	if cik: para = cik.para; if mac.faz in ["bekle", "don", "bitti"] or not cik.canli: bot.cikar(cik.id) # çatışan bot tur sonuna kadar kalır
	var p := mac.ekle(no, ad, t, false, b.get("kap", {})); p.para = maxi(p.para, para)
	if es:
		p.k = es.k; p.a = es.a; p.d = es.d; p.puan = es.puan
		if mac.takas == es.takas: p.para = es.para
	mac.env(p); mac._soyle("%s %s, %s" % [ad, "geri döndü" if es else "odaya girdi", "saldırıyor" if t == "A" else "savunuyor"]); mac.durum()
	for m in mac.bomb.suren(): ag.yolla(no, m)
	kimler[no] = [b.get("kim", ""), b.get("kur", "")]
func ayril(no: int) -> void:
	var p: Mac.Kisi = mac.kisiler.get(no); _soz.erase(no)
	if p == null: return
	if mac.tur > 0 and mac.faz != "bitti": giden.append({"kim": kimler.get(no, ["", ""]), "mac": mac.no, "takas": mac.takas, "ad": p.ad, "tk": p.tk, "k": p.k, "a": p.a, "d": p.d, "puan": p.puan, "para": p.para})
	kimler.erase(no); mac._soyle(p.ad + " odadan çıktı"); mac.cikar(no); mac.durum()
func takim(no: int, tk: String) -> void: # sonraki turda geçer
	var p: Mac.Kisi = mac.kisiler.get(no)
	if p == null: return
	if p.tk == tk: p.istek = ""; return
	if insan(tk) >= kisi: mac.haber.emit(no, {"t": "yazi", "x": "O takımda yer yok"}); return
	p.istek = tk; mac.haber.emit(no, {"t": "yazi", "x": "Sonraki turda takım değiştireceksin"})
func tur_oncesi() -> void:
	for p: Mac.Kisi in mac.hepsi():
		if p.istek and p.istek != p.tk and insan(p.istek) < kisi: p.tk = p.istek; mac.renk_ver(p); mac.bosalt(p); p.canli = false; mac._soyle("%s takım değiştirdi" % p.ad)
		p.istek = ""
	for t in ["A", "S"]:
		while mac.hepsi(t).size() > kisi:
			var c := _cikacak(t)
			if c == null: break
			bot.cikar(c.id)
	if not bos:
		for t in ["A", "S"]:
			while mac.hepsi(t).size() < kisi: bot_ekle(t)
func soz(no: int, x: String, tk: bool) -> void:
	var p: Mac.Kisi = mac.kisiler.get(no); var n: float = mac.simdi.call()
	if p == null or x == "": return
	var L: Array = _soz.get_or_add(no, []).filter(func(t): return n - t < 8); if L.size() >= 5: return # yağmur gibi yazılamaz
	L.append(n); _soz[no] = L; var m := {"t": "soh", "i": no, "x": x, "tk": tk}
	if tk:
		for q in mac.hepsi(p.tk): if not q.bot: mac.haber.emit(q.id, m)
	else: mac.haber.emit(0, m)
func tik(n: float) -> void:
	if n < _pt: return
	_pt = n + 2
	for p in mac.hepsi(): if not p.bot and ag.es.has(p.id): p.ping = ag.ping(p.id)
	mac._kirli = true
