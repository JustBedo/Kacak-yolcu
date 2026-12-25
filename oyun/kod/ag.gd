class_name Ag
extends Node
# Oda sahibi ile konuklar arasındaki bağlantı (ENet, UDP). Oyun yalnız buradaki bildirimleri görür; adres bulma işi Bulus'tadır.
# Kanallar: 0 sıralı ve kayıpsız olaylar, 1 konumlar (geciken atılır), 2 ses
signal katildi(no: int, bilgi: Dictionary) # sahibinde: konuk haritayı yükledi {ad, tk}. Konukta: oda kabul etti {no, kurulum, saat}
signal ayrildi(no: int, neden: String) # sahibinde: konuk gitti. Konukta: oda kapandı ya da bağlantı koptu (no 1)
signal ulasilamadi # konukta: denenen adresten yanıt gelmedi
signal geldi(no: int, m: Dictionary)
signal konumlar(no: int, b: PackedByteArray)
signal konusma(no: int, b: PackedByteArray)
const SURUM := 1 # farklı sürümler birbirine bağlanmaz
const SAHIP := 1
const AZAMI := 9 # en çok konuk
const KANAL := 3
const EN_BUYUK := 12000 # konuktan gelebilecek en büyük mesaj (bayt)
static var su: Ag # süren oda; sahne değişse de yaşar
static var kim := "%08x%08x" % [randi(), randi()] # bu açılışın rastgele numarası: kopup dönen konuk odadaki yerini bununla bulur
var e := ENetConnection.new()
var acik := false
var sahip := false
var no := 0 # benim numaram
var ad := ""
var kurulum := {}
var saat: Callable # sahibinin maç saati
var es := {} # no -> {p: ENetPacketPeer, ad, hazir, tk, say, sn, kim, kur, gel}
var _bek := 0.0 # konukta: yanıt için kalan süre
func _init() -> void: process_priority = -100; process_mode = Node.PROCESS_MODE_ALWAYS
static func kur(agac: SceneTree) -> Ag: # öncekini kapatır, yenisini köke takar
	if su: su.kapat()
	su = Ag.new(); su.name = "Ag"; agac.root.add_child.call_deferred(su); return su
# ---- açma ----
func ac(kapi: int, adim: String, k: Dictionary) -> Error: # oda sahibi
	var h := e.create_host_bound("*", kapi, AZAMI + 3, KANAL)
	if h: return h
	acik = true; sahip = true; no = SAHIP; ad = adim; kurulum = k; return OK
func baglan(kapi: int, adim: String, ip: String, hedef: int, sure := 6.0) -> Error: # konuk: kendi kapısından bir adresi dener; yeniden çağrılınca öncekini bırakır
	if acik: e.destroy(); es.clear(); acik = false
	e = ENetConnection.new(); ad = adim; var h := e.create_host_bound("*", kapi, 1, KANAL)
	if h: return h
	acik = true; var p := e.connect_to_host(ip, hedef, KANAL, SURUM)
	if p == null: return ERR_CANT_CONNECT
	_bek = sure; return OK
func kapat() -> void:
	if not acik: queue_free(); return
	for q in es.values(): q.p.peer_disconnect_now(1)
	e.flush(); acik = false; es.clear(); e.destroy()
	if su == self: su = null
	queue_free()
func _exit_tree() -> void: if acik: kapat()
# ---- gönderme ----
static func paketle(m: Dictionary) -> PackedByteArray: # uzun mesaj sıkıştırılır
	var b := var_to_bytes(m)
	if b.size() < 500: return PackedByteArray([0]) + b
	var z := b.compress(FileAccess.COMPRESSION_ZSTD); var u := PackedByteArray([1, 0, 0, 0, 0]); u.encode_u32(1, b.size()); return u + z
static func coz(b: PackedByteArray, en := 400000) -> Variant:
	if b.size() < 5: return null
	if b[0] == 0: return bytes_to_var(b.slice(1)) # nesne çözmez
	if b[0] != 1: return null
	var n := b.decode_u32(1); return bytes_to_var(b.slice(5).decompress(n, FileAccess.COMPRESSION_ZSTD)) if n > 0 and n <= en else null
func yolla(kime: int, m: Dictionary) -> void: if es.has(kime): es[kime].p.send(0, paketle(m), ENetPacketPeer.FLAG_RELIABLE)
func herkese(m: Dictionary, haric := 0) -> void: # yalnız sahibinde: maça girmiş konuklara
	var b := PackedByteArray()
	for k in es:
		if not es[k].hazir or k == haric: continue
		if b.is_empty(): b = paketle(m)
		es[k].p.send(0, b, ENetPacketPeer.FLAG_RELIABLE)
func konum_yolla(kime: int, b: PackedByteArray) -> void: if es.has(kime): es[kime].p.send(1, b, 0)
func ses_yolla(kime: int, b: PackedByteArray) -> void: if es.has(kime): es[kime].p.send(2, b, 0)
func kayit(k: int) -> Dictionary: return {"ad": es[k].ad, "kim": es[k].kim, "kur": es[k].kur, "kap": es[k].kap, "tk": es[k].tk} # girenin tanıtım kartı
func ping(k: int) -> int: return int(es[k].p.get_statistic(ENetPacketPeer.PEER_ROUND_TRIP_TIME)) if es.has(k) else 0
var _yasak := [] # çıkarılanların kurulum ve açılış numaraları: bu odaya yeniden giremezler
func cikar(k: int) -> void: # oda sahibi istemediği konuğu çıkarır
	if es.has(k): _yasak.append_array([es[k].kim, es[k].kur].filter(func(x): return x != "")); at(k, "Oda sahibi seni bu odadan çıkardı")
func at(k: int, neden: String) -> void: # konuğun bağlantısını nedenini söyleyerek kapatır
	if es.has(k): yolla(k, {"t": "yok", "neden": neden}); es[k].p.peer_disconnect_later(2)
# ---- alma ----
func _process(dt: float) -> void:
	if not acik: return
	for i in 600:
		var o := e.service(0); var t: int = o[0]
		if t == ENetConnection.EVENT_NONE or t == ENetConnection.EVENT_ERROR: break
		var p: ENetPacketPeer = o[1]
		if t == ENetConnection.EVENT_CONNECT: _baglandi(p, o[2])
		elif t == ENetConnection.EVENT_DISCONNECT: _koptu(p, o[2])
		else: _paket(p, o[3], p.get_packet())
		if not acik: return
	if not sahip and _bek > 0 and no == 0:
		_bek -= dt
		if _bek <= 0: _birak()
func _birak() -> void: _bek = 0; e.destroy(); es.clear(); acik = false; ulasilamadi.emit()
func _no(p: ENetPacketPeer) -> int:
	for k in es: if es[k].p == p: return k
	return 0
func _baglandi(p: ENetPacketPeer, surum: int) -> void:
	p.set_timeout(32, 20000, 45000) # taraflardan biri haritayı yüklerken bir süre ses vermeyebilir; ikisi de oyundayken kısalır
	if sahip:
		if surum != SURUM: p.send(0, paketle({"t": "yok", "neden": "Oyun sürümleri farklı. İkiniz de oyunu kapatıp açın, ana menüde Güncelle düğmesi çıkar"}), ENetPacketPeer.FLAG_RELIABLE); p.peer_disconnect_later(2); return
		var k := 2
		while es.has(k): k += 1
		if k > AZAMI + 1: p.send(0, paketle({"t": "yok", "neden": "Oda dolu"}), ENetPacketPeer.FLAG_RELIABLE); p.peer_disconnect_later(2); return
		es[k] = {"p": p, "ad": "", "hazir": false, "tk": "?", "say": 0, "sn": 0, "kim": "", "kur": "", "kap": {}, "gel": 0}; return
	_bek = 6; es[SAHIP] = {"p": p, "ad": "", "hazir": true}; yolla(SAHIP, {"t": "gir", "ad": ad, "kim": kim, "kur": Ayarlar.d.get("kur", ""), "kap": Ayarlar.d.get("kap", {})})
func _oyunda(k: int) -> void: es[k].p.set_timeout(32, 5000, 12000)
func _koptu(p: ENetPacketPeer, veri: int) -> void:
	var k := _no(p)
	if k == 0:
		if not sahip and es.is_empty() and no == 0 and _bek > 0: _birak()
		return
	var h: bool = es[k].hazir; es.erase(k)
	if sahip:
		if h: ayrildi.emit(k, "")
	else: _bek = 0; ayrildi.emit(SAHIP, _neden if _neden else "Oda sahibi odayı kapattı" if veri == 1 else "Bağlantı koptu")
var _neden := ""
func _paket(p: ENetPacketPeer, kanal: int, b: PackedByteArray) -> void:
	var k := _no(p)
	if k == 0 or b.is_empty(): return
	if sahip: # bir konuk saniyede en çok bu kadar paket yollayabilir
		var q: Dictionary = es[k]; var s := Time.get_ticks_msec() / 1000
		if q.sn != s: q.sn = s; q.say = 0
		q.say += 1; q.gel = Time.get_ticks_msec()
		if q.say > 400 or b.size() > EN_BUYUK: return
	if kanal and not es[k].hazir: return
	if kanal == 1: konumlar.emit(k, b)
	elif kanal == 2: konusma.emit(k, b)
	else:
		var m: Variant = coz(b, 60000 if sahip else 400000)
		if m is Dictionary and m.get("t") is String: _mesaj(k, m)
func _eskisi(k: int) -> void: # aynı konuk yeniden bağlandıysa kopan eski bağlantısı beklenmeden kapanır
	for j in es.keys():
		var ayni: bool = es[j].kim != "" and es[j].kim == es[k].kim or es[j].kur != "" and es[j].kur == es[k].kur and Time.get_ticks_msec() - es[j].gel > 1500 # oyunu kapanıp açıldıysa: eskisi susmuş olmalı
		if j == k or not ayni: continue
		var q: Dictionary = es[j]; es.erase(j); q.p.reset()
		if q.hazir: ayrildi.emit(j, "")
func _mesaj(k: int, m: Dictionary) -> void:
	if not sahip:
		match m.t:
			"hos": no = m.no; kurulum = m.kurulum; _bek = 0; es[SAHIP].ad = m.ad; katildi.emit(no, m)
			"yok": _neden = m.neden
			_:
				if not es[SAHIP].has("oyunda"): es[SAHIP].oyunda = true; _oyunda(k)
				geldi.emit(SAHIP, m)
		return
	match m.t:
		"gir":
			if es[k].ad: return
			es[k].ad = Ayarlar.ad_duzelt(m.get("ad", ""))
			for a in ["kim", "kur"]: var x: Variant = m.get(a); es[k][a] = x.left(16) if x is String else ""
			es[k].kap = Kaplama.duzelt_hepsi(m.get("kap"))
			if es[k].kim in _yasak or es[k].kur in _yasak: at(k, "Oda sahibi seni bu odadan çıkardı"); return
			_eskisi(k); yolla(k, {"t": "hos", "no": k, "ad": ad, "kurulum": kurulum, "saat": saat.call() if saat.is_valid() else 0.0})
		"hazir":
			if es[k].ad and not es[k].hazir: es[k].hazir = true; var tk: Variant = m.get("tk"); es[k].tk = tk if tk is String and tk in ["A", "S"] else "?"; _oyunda(k); katildi.emit(k, kayit(k))
		_:
			var t := Denet.konuktan(m)
			if t and es[k].hazir: geldi.emit(k, t)
