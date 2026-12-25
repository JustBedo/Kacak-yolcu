class_name Bulus
extends Node
# Arkadaşların birbirini bulması. Oda sahibi bir kod alır; konuk kodu yazınca iki taraf adreslerini küçük bir tanıştırma sunucusu üzerinden birbirine verir,
# sonra oyun doğrudan iki bilgisayar arasında sürer: sunucudan oyun verisi geçmez. Aynı ağdakiler kodsuz da görünür, "adres:kapı" yazılarak da girilebilir.
# Tanıştırma ntfy.sh ile: herkese açık bir ileti panosu. Oda sahibi koddan türeyen bir konuyu dinler, konuk oraya kendi adreslerini yazar, yanıtı kendine ait rastgele bir konudan alır.
# Bir giriş için toplam iki kısa ileti gider; içleri koddan türeyen anahtarla şifrelidir ve sunucuda saklanmaz. Kota (kişi başı günde 250 ileti) aşılmasın diye yanıtlar sayılıdır.
signal durum(x: String) # kullanıcıya gösterilecek kısa bilgi
signal olmadi(x: String) # konuk: girilemedi. Sahip: oda açılamadı
signal girildi # konuk: oda kabul etti
signal acildi # sahip: oda oynanabilir (kod biraz sonra hazır olur)
const HARF := "ABCDEFGHJKLMNPRSTUVYZ23456789" # karışan harfler ve rakamlar yok
const KAPI := 47300
const LAN := 47299
const STUN := ["stun.l.google.com:19302", "stun.cloudflare.com:3478"]
const SUNUCU := "https://ntfy.sh"
const DELIK := [0x0F, 0xFE, 0, 0] # ENet'in tanımayıp attığı küçük paket: yönlendiricide yol açar
static var su: Bulus
var ag: Ag
var kod := ""
var hazir := false # sahip: kod sunucuda dinleniyor
var yazi := "" # sahip: son bilgi
var modem := false # UPnP ile kapı açılsın mı
var odalar := {} # aynı ağdakiler: "ip:kapı" -> {ad, kod, var, en, t}
var _konu := "" # odanın konusu
var _kutu := "" # benim dinlediğim konu: sahipte odanınki, konukta rastgele
var _sifre := PackedByteArray()
var _imza := PackedByteArray()
var _ws: WebSocketPeer
var _acik := false
var _nabiz := 0.0 # sunucudan son ses geleli
var _soru := 0 # konuk: kaç kez sordu
var _soru_t := 0.0
var _gitti := false # konuk: sorusu sunucuya ulaştı
var _yanit := {} # sahip: isteğin numarası -> kaç kez yanıtlandı
var _hak := 20.0 # sahip: kalan yanıt hakkı, yavaş yavaş dolar
var _tekrar := 0.0
var _bekle := 3.0
var _adres: Array = [] # benim adreslerim [[ip, kapı]]
var _stun: Array = [] # [[ip, kapı]]
var _del: Array[Dictionary] = [] # {ip, kapi, son}
var _dt := 0.0
var _canli := 0.0
var _lan: PacketPeerUDP
var _ara: PacketPeerUDP
var _ara_t := 0.0
var _an := 0.0
var _up: Thread
var _up_ip := ""
var _kapi := 0
func _init() -> void: process_priority = -90; process_mode = Node.PROCESS_MODE_ALWAYS
static func kur(agac: SceneTree) -> Bulus:
	if su and is_instance_valid(su): su.kapat()
	su = Bulus.new(); su.name = "Bulus"; agac.root.add_child.call_deferred(su); return su
static func sunucu() -> String: return OS.get_environment("BASKIN_SUNUCU") if OS.has_environment("BASKIN_SUNUCU") else SUNUCU
static func denemede() -> bool: return OS.has_environment("BASKIN_SUNUCU")
static func kod_uret() -> String: return "".join(Array(Crypto.new().generate_random_bytes(5)).map(func(b): return HARF[b % HARF.length()]))
static func kod_duzelt(x: String) -> String: # "abc 2d" -> "ABC2D"; geçersizse boş
	var s := ""
	for c in x.to_upper():
		if HARF.contains(c): s += c
		elif not c in [" ", "-"]: return ""
	return s if s.length() == 5 else ""
func bildir(x: String) -> void: yazi = x; durum.emit(x)
func kapat() -> void:
	if _ws: _ws.close(); _ws = null
	if _lan: _lan.close(); _lan = null
	if _ara: _ara.close(); _ara = null
	if _u: _u.close(); _u = null
	_up_kapat(); if su == self: su = null
	queue_free()
func _exit_tree() -> void: if su == self: kapat()
# ---- adresler ----
static func uygun(ip: String) -> bool: # karşı taraftan gelen adres: yalnız gerçek bilgisayar adresleri
	if not ip.is_valid_ip_address(): return false
	if ip.contains(":"): return ip.left(1) in ["2", "3"]
	var a := ip.split("."); var x := int(a[0]); return x > 0 and x < 224 and (x != 127 or denemede()) and int(a[3]) < 255
static func adres_oku(v: Variant) -> Array:
	var L := []
	if v is Array:
		for q in v: if L.size() < 8 and q is Array and q.size() == 2 and q[0] is String and (q[1] is float or q[1] is int) and uygun(q[0]) and q[1] >= 1 and q[1] <= 65535: L.append([q[0], int(q[1])])
	return L
func _yerel(kapi: int) -> Array: # bu bilgisayarın ağ adresleri
	var L := []; var alti := 0
	for ip in IP.get_local_addresses():
		if not uygun(ip) or ip.begins_with("169.254") or L.size() > 5 or ip.contains(":") and alti > 1: continue
		if ip.contains(":"): alti += 1
		L.append([ip, kapi])
	return L
func _coz(ad: String) -> String: # alan adı -> adres
	if ad.is_valid_ip_address(): return ad
	var id := IP.resolve_hostname_queue_item(ad, IP.TYPE_IPV4); if id < 0: return ""
	for i in 40:
		var d := IP.get_resolve_item_status(id)
		if d == IP.RESOLVER_STATUS_DONE: var ip := IP.get_resolve_item_address(id); IP.erase_resolve_item(id); return ip
		if d != IP.RESOLVER_STATUS_WAITING: break
		await get_tree().create_timer(.05).timeout
	IP.erase_resolve_item(id); return ""
static func _stun_istek(no: PackedByteArray) -> PackedByteArray: return PackedByteArray([0, 1, 0, 0, 0x21, 0x12, 0xA4, 0x42]) + no
static func stun_oku(b: PackedByteArray, no: PackedByteArray) -> Array: # yanıttaki dış adres [ip, kapı]
	if b.size() < 20 or b[0] != 1 or b[1] != 1 or b.slice(8, 20) != no: return []
	var i := 20; var son := mini(b.size(), 20 + (b[2] << 8 | b[3]))
	while i + 4 <= son:
		var tur := b[i] << 8 | b[i + 1]; var n := b[i + 2] << 8 | b[i + 3]; var j := i + 4
		if j + n > son: break
		if n >= 8 and b[j + 1] == 1 and tur in [0x20, 0x01]:
			var x := tur == 0x20; var kapi := (b[j + 2] << 8 | b[j + 3]) ^ (0x2112 if x else 0); var m := [0x21, 0x12, 0xA4, 0x42] if x else [0, 0, 0, 0]; return [".".join(range(4).map(func(k): return str(b[j + 4 + k] ^ m[k]))), kapi]
		i = j + (n + 3 & ~3)
	return []
func _disari(u: PacketPeerUDP) -> Array: # aynı kapıdan sorulur: yönlendiricinin bu kapıya verdiği dış adres
	_stun = []; var no := Crypto.new().generate_random_bytes(12)
	for s in (OS.get_environment("BASKIN_STUN").split(",", false) if denemede() else PackedStringArray(STUN)):
		var a := s.rsplit(":", true, 1); var ip: String = await _coz(a[0]); if ip: _stun.append([ip, int(a[1])])
	for i in 20:
		if i % 5 == 0: for s in _stun: u.set_dest_address(s[0], s[1]); u.put_packet(_stun_istek(no))
		await get_tree().create_timer(.06).timeout
		while u.get_available_packet_count() > 0: var r := stun_oku(u.get_packet(), no); if r and uygun(r[0]): return r
	return []
# ---- oda sahibi ----
func sahip_ol(adim: String, kurulum: Dictionary) -> void:
	if not is_inside_tree(): await tree_entered
	bildir("Oda açılıyor"); ag = Ag.kur(get_tree()); await get_tree().process_frame; var dis := []; var h := ERR_CANT_CREATE
	for i in 20:
		_kapi = KAPI + i; var u := PacketPeerUDP.new()
		if u.bind(_kapi): continue
		dis = await _disari(u); u.close(); h = ag.ac(_kapi, adim, kurulum)
		if h == OK: break
	if h: olmadi.emit("Oda açılamadı: bilgisayarda boş kapı bulunamadı"); return
	_adres = _yerel(_kapi); if dis and not dis in _adres: _adres.append(dis)
	_lan = PacketPeerUDP.new(); if _lan.bind(LAN): _lan = null
	if modem: _up = Thread.new(); _up.start(_up_ac.bind(_kapi))
	kod = kod_uret(); _anahtar(kod); _kutu = _konu; _baglan(); acildi.emit()
func _up_ac(kapi: int) -> void: # modemden geçici olarak kapı ister (kullanıcı isterse)
	var u := UPNP.new(); if u.discover(2000, 2, "InternetGatewayDevice") == UPNP.UPNP_RESULT_SUCCESS and u.get_gateway() and u.get_gateway().is_valid_gateway():
		if u.add_port_mapping(kapi, kapi, "Baskin", "UDP", 7200) == UPNP.UPNP_RESULT_SUCCESS: _up_ip = u.query_external_address()
func _up_kapat() -> void:
	if _up == null: return
	_up.wait_to_finish(); _up = null; if _up_ip == "": return
	var k := _kapi; var t := Thread.new(); t.start(func(): var u := UPNP.new(); if u.discover(1500, 2, "InternetGatewayDevice") == UPNP.UPNP_RESULT_SUCCESS: u.delete_port_mapping(k, "UDP")); t.wait_to_finish()
# ---- konuk ----
var _u: PacketPeerUDP # adres arama sırasında kapıyı tutar; bulununca yerini oyun bağlantısına bırakır
var _adim := ""
var _not := PackedByteArray() # sahibinin yolladığı paketleri tanımak için
var _aday: Array = [] # sahibinin adresleri
var _sira: Array = [] # denenecekler
var _dinle := 0.0 # sahibinden ses beklenen süre
func konuk_ol(adim: String, x: String) -> void: # x: oda kodu ya da adres[:kapı]
	if not is_inside_tree(): await tree_entered
	var ip := ""; var kapi := KAPI; var k := kod_duzelt(x); x = x.strip_edges(); _adim = adim
	if k == "":
		var a := x.rsplit(":", true, 1) if x.count(":") == 1 else PackedStringArray([x]); ip = a[0]; if a.size() > 1: kapi = int(a[1])
		if not ip.is_valid_ip_address() or kapi < 1 or kapi > 65535: olmadi.emit("Kod 5 harf ya da rakamdan oluşur"); return
	bildir("Bağlanılıyor"); ag = Ag.kur(get_tree()); ag.ayrildi.connect(func(_n, neden): if ag.no == 0: olmadi.emit(neden)); ag.ulasilamadi.connect(_sonraki); await get_tree().process_frame
	if ip: _sira = [[ip, kapi]]; _sonraki(); return
	_u = PacketPeerUDP.new(); if _u.bind(0): olmadi.emit("Bağlantı kurulamadı"); return
	_kapi = _u.get_local_port(); var dis: Array = await _disari(_u)
	_adres = _yerel(_kapi); if dis and not dis in _adres: _adres.append(dis)
	_not = Crypto.new().generate_random_bytes(6); _anahtar(k); _kutu = KONU + Crypto.new().generate_random_bytes(12).hex_encode(); _baglan()
func _sonraki() -> void: # sıradaki adresi oyun bağlantısıyla dener
	if ag == null or ag.no: return
	if _sira.is_empty(): olmadi.emit("Odaya ulaşılamadı. Ağ bu bağlantıya izin vermiyor olabilir"); return
	var a: Array = _sira.pop_front()
	if ag.baglan(_kapi, _adim, a[0], a[1], 4.0 if _aday else 12.0): _sonraki() # elle yazılan ya da aynı ağdaki tek adrese daha uzun süre: sahibi haritayı yüklüyor olabilir
func _dinle_tik(dt: float) -> void: # iki taraf birbirine küçük paketler yollar; sahibinden ilk ulaşan paketin geldiği adres çalışan yoldur
	_dinle -= dt; var bul := []
	while _u.get_available_packet_count() > 0:
		if _u.get_packet() == PackedByteArray(DELIK) + _not: bul = [_u.get_packet_ip().trim_prefix("::ffff:"), _u.get_packet_port()]; break
	if bul.is_empty() and _dinle > 0: return
	_u.close(); _u = null; _del.clear(); _sira = ([bul] if bul else []) + _aday.filter(func(a): return a != bul and not _ic(a[0])); _sonraki()
static func _ic(ip: String) -> bool: # iç ağ adresi: dışarıdan denenmez
	var a := ip.split("."); return ip.begins_with("10.") or ip.begins_with("192.168.") or ip.begins_with("127.") or a.size() == 4 and a[0] == "172" and int(a[1]) in range(16, 32) or a.size() == 4 and a[0] == "100" and int(a[1]) in range(64, 128)
# ---- tanıştırma sunucusu ----
const KONU := "bsk"
func _anahtar(k: String) -> void: # koddan konunun adı, şifre ve imza anahtarı çıkar: kodu bilmeyen ne odayı bulur ne iletiyi okur
	var c := Crypto.new(); var a := ("baskin" + k).to_utf8_buffer(); var tuz := "baskin-oda".to_utf8_buffer()
	for i in 3000: a = c.hmac_digest(HashingContext.HASH_SHA256, tuz, a)
	_konu = KONU + c.hmac_digest(HashingContext.HASH_SHA256, a, "konu".to_utf8_buffer()).hex_encode().left(24); _sifre = c.hmac_digest(HashingContext.HASH_SHA256, a, "sifre".to_utf8_buffer()); _imza = c.hmac_digest(HashingContext.HASH_SHA256, a, "imza".to_utf8_buffer())
func _kilitle(d: Dictionary) -> String:
	var c := Crypto.new(); var b := JSON.stringify(d).to_utf8_buffer(); var n := 16 - b.size() % 16
	for i in n: b.append(n)
	var iv := c.generate_random_bytes(16); var s := AESContext.new(); s.start(AESContext.MODE_CBC_ENCRYPT, _sifre, iv); b = iv + s.update(b); s.finish()
	return Marshalls.raw_to_base64(b + c.hmac_digest(HashingContext.HASH_SHA256, _imza, b).slice(0, 16))
func _coz_ileti(x: String) -> Dictionary: # imzası tutmayan ileti yok sayılır
	if x.length() < 64 or x.length() > 3000: return {}
	var b := Marshalls.base64_to_raw(x); var c := Crypto.new(); if b.size() < 48 or b.size() % 16: return {}
	var g := b.slice(0, -16); if not c.constant_time_compare(c.hmac_digest(HashingContext.HASH_SHA256, _imza, g).slice(0, 16), b.slice(-16)): return {}
	var s := AESContext.new(); s.start(AESContext.MODE_CBC_DECRYPT, _sifre, g.slice(0, 16)); var m := s.update(g.slice(16)); s.finish()
	var n := m[-1]; if n < 1 or n > 16 or n > m.size(): return {}
	var v: Variant = JSON.parse_string(m.slice(0, -n).get_string_from_utf8()); return v if v is Dictionary else {}
func _baglan() -> void:
	_acik = false; _ws = WebSocketPeer.new(); _ws.heartbeat_interval = 25; _tekrar = 0; _nabiz = 0
	if _ws.connect_to_url("%s/%s/ws" % [sunucu().replace("http", "ws"), _kutu]): _ws = null; _koptu()
func _koptu() -> void:
	hazir = false; _acik = false
	if ag and ag.sahip: _tekrar = _bekle; _bekle = minf(60, _bekle * 2); bildir("Kod sunucusuna ulaşılamıyor. Aynı ağdakiler yine de girebilir")
	elif _u and _aday.is_empty():
		if _soru and _soru < 4: _tekrar = 1; _soru += 1 # yanıt beklerken koptu: yeniden dinle, yeniden sor
		else: olmadi.emit("Kod sunucusuna ulaşılamadı. İnternetini kontrol et")
func _yolla(konu: String, d: Dictionary) -> void:
	var h := HTTPRequest.new(); h.timeout = 8; h.body_size_limit = 1 << 16; add_child(h)
	h.request_completed.connect(func(r: int, no: int, _b, _g): _gonderildi(r, no); h.queue_free())
	if h.request("%s/%s" % [sunucu(), konu], ["Cache: no", "Firebase: no", "Content-Type: text/plain"], HTTPClient.METHOD_POST, _kilitle(d)): h.queue_free(); _gonderildi(HTTPRequest.RESULT_CANT_CONNECT, 0)
func _gonderildi(r: int, no: int) -> void:
	if r == HTTPRequest.RESULT_SUCCESS and no == 200: _gitti = true
	elif no == 429 and _u and _aday.is_empty(): olmadi.emit("Kod sunucusu bu ağdan çok istek aldı. Biraz sonra yine dene")
	elif r == HTTPRequest.RESULT_SUCCESS: push_warning("Kod sunucusu: %d" % no)
func _sor() -> void: # konuk: odanın sahibine kendi adreslerini bildirir
	_soru_t = _an; _yolla(_konu, {"t": "gel", "s": Ag.SURUM, "k": _adres, "n": _not.hex_encode(), "y": _kutu})
func _soru_tik() -> void: # yanıt gelmezse iki kez daha sorar
	if _u == null or _aday or _soru == 0: return
	if _acik and _an - _soru_t > [4.0, 4.0, 5.0][mini(_soru, 3) - 1]:
		if _soru >= 3: olmadi.emit("Bu kodla açık oda bulunamadı" if _gitti else "Kod sunucusuna ulaşılamadı. İnternetini kontrol et"); return
		_soru += 1; bildir("Yanıt bekleniyor, kodu bir daha kontrol et"); _sor()
func _mesaj(m: Dictionary) -> void:
	_nabiz = 0
	var olay := str(m.get("event"))
	if olay == "open":
		_acik = true; _bekle = 3.0
		if ag.sahip: hazir = true; ag.kurulum.kod = kod; bildir("Oda kodu: " + kod)
		else: _soru = maxi(_soru, 1); bildir("Oda aranıyor"); _sor()
	if olay != "message" or not m.get("message") is String: return
	var q := _coz_ileti(m["message"]); var tur := str(q.get("t")); var surum := str(q.get("s")).to_int() # tür ve sürüm karşı taraftan gelir: başka türden değerler de olabilir
	if ag.sahip and tur == "gel":
		var n: Variant = q.get("n"); var y: Variant = q.get("y"); if not n is String or n.length() != 12 or not n.is_valid_hex_number() or not y is String or not y.begins_with(KONU) or y.length() != 27 or not y.substr(3).is_valid_hex_number(): return
		if _hak < 1 or _yanit.get(n, 0) >= 3 or _yanit.size() > 400: return
		_hak -= 1; _yanit[n] = _yanit.get(n, 0) + 1
		if surum != Ag.SURUM: _yolla(y, {"t": "surum", "n": n}); return
		var A := _adres.duplicate(); if _up_ip and uygun(_up_ip) and not [_up_ip, _kapi] in A: A.append([_up_ip, _kapi])
		_yolla(y, {"t": "al", "k": A, "n": n}); _del_ekle(adres_oku(q.get("k")), n.hex_decode())
	elif not ag.sahip and _u and _aday.is_empty() and str(q.get("n")) == _not.hex_encode():
		if tur == "surum": olmadi.emit("Oyun sürümleri farklı. İkiniz de oyunu kapatıp açın, ana menüde Güncelle düğmesi çıkar"); return
		if tur != "al": return
		_aday = adres_oku(q.get("k")); bildir("Oda bulundu, bağlanılıyor"); _del_ekle(_aday, PackedByteArray()); _dinle = 8
		if _aday.is_empty(): olmadi.emit("Odaya ulaşılamadı")
func _del_ekle(L: Array, n: PackedByteArray) -> void: for a in L: _del.append({"ip": a[0], "kapi": a[1], "son": _an + 8, "b": PackedByteArray(DELIK) + n}); while _del.size() > 40: _del.pop_front()
# ---- aynı ağ ----
func ara() -> void: # menüde: aynı ağdaki odaları yoklar
	if _ara == null: _ara = PacketPeerUDP.new(); _ara.set_broadcast_enabled(true); if _ara.bind(0): _ara = null; return
	_ara_t = 0
func ara_dur() -> void: if _ara: _ara.close(); _ara = null; odalar.clear()
func _process(dt: float) -> void:
	_an += dt; _hak = minf(20, _hak + dt / 60); _soru_tik()
	if _ws:
		_ws.poll(); var s := _ws.get_ready_state()
		while _ws and _ws.get_available_packet_count() > 0:
			var m: Variant = JSON.parse_string(_ws.get_packet().get_string_from_utf8())
			if m is Dictionary: _mesaj(m)
		if _ws == null: return
		if s == WebSocketPeer.STATE_CLOSED: _ws = null; _koptu()
		else:
			_nabiz += dt
			if _nabiz > (150 if _acik else 9): _ws.close(); _ws = null; _koptu() # açık bağlantıda sunucu dakikada bir ses verir
	elif _tekrar > 0: _tekrar -= dt; if _tekrar <= 0: _baglan()
	_lan_tik(dt); if ag == null or not is_instance_valid(ag): return
	if not ag.sahip and ag.no: girildi.emit(); kapat(); return # tanıştırma bitti
	_dt += dt
	if _dt > .15:
		_dt = 0; _del = _del.filter(func(d): return d.son > _an)
		for d in _del:
			if _u: _u.set_dest_address(d.ip, d.kapi); _u.put_packet(d.b)
			elif ag.sahip and ag.acik: ag.e.socket_send(d.ip, d.kapi, d.b)
	if _u and _aday: _dinle_tik(dt)
	if not ag.sahip or not ag.acik: return
	_canli += dt
	if _canli > 15: _canli = 0; for s in _stun: ag.e.socket_send(s[0], s[1], _stun_istek(Crypto.new().generate_random_bytes(12))) # yönlendirici bu kapıyı unutmasın
func _lan_tik(dt: float) -> void:
	if _lan and ag and is_instance_valid(ag):
		for i in 8:
			if _lan.get_available_packet_count() == 0: break
			if _lan.get_packet().get_string_from_ascii() == "BASKIN?": _lan.set_dest_address(_lan.get_packet_ip(), _lan.get_packet_port()); _lan.put_packet(JSON.stringify({"o": "baskin", "s": Ag.SURUM, "kod": kod, "ad": ag.ad, "kapi": _kapi, "var": ag.es.size() + 1, "en": int(ag.kurulum.get("kisi", 5)) * 2}).to_utf8_buffer())
	if _ara == null: return
	_ara_t -= dt
	if _ara_t <= 0:
		_ara_t = 1.5; var H := ["255.255.255.255"] + Array(IP.get_local_addresses()).filter(func(a): return a.count(".") == 3 and not a.begins_with("169.254")).map(func(a): return a.rsplit(".", true, 1)[0] + ".255" if not a.begins_with("127.") else a)
		for h in H: _ara.set_dest_address(h, LAN); _ara.put_packet("BASKIN?".to_ascii_buffer())
		for k in odalar.keys(): if _an - odalar[k].t > 5: odalar.erase(k)
	while _ara.get_available_packet_count() > 0:
		var J := JSON.new(); var m: Variant = J.data if J.parse(_ara.get_packet().get_string_from_utf8()) == OK else null; var ip := _ara.get_packet_ip()
		if m is Dictionary and odalar.size() < 40 and m.get("o") is String and m.o == "baskin" and m.get("s") is float and int(m.s) == Ag.SURUM and m.get("ad") is String and m.get("kod") is String and m.get("kapi") is float and m.get("var") is float and m.get("en") is float:
			var yer := "%s:%d" % [ip.trim_prefix("::ffff:"), int(m.kapi)]; var ayni := odalar.keys().filter(func(q): return q != yer and odalar[q].kod == m.kod.left(5)) # iki ağ kartı olan bilgisayar bir kez görünür
			if ayni.is_empty(): odalar[yer] = {"ad": Ayarlar.ad_duzelt(m.ad), "kod": m.kod.left(5), "var": int(m["var"]), "en": int(m.en), "t": _an}
