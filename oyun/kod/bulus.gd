class_name Bulus
extends Node
# Arkadaşların birbirini bulması. Oda sahibi bir kod alır; konuk kodu yazınca iki taraf adreslerini küçük bir tanıştırma sunucusu üzerinden birbirine verir,
# sonra oyun doğrudan iki bilgisayar arasında sürer: sunucudan oyun verisi geçmez. Aynı ağdakiler kodsuz da görünür, "adres:kapı" yazılarak da girilebilir.
signal durum(x: String) # kullanıcıya gösterilecek kısa bilgi
signal olmadi(x: String) # konuk: girilemedi. Sahip: oda açılamadı
signal girildi # konuk: oda kabul etti
signal acildi # sahip: oda oynanabilir (kod biraz sonra hazır olur)
const HARF := "ABCDEFGHJKLMNPRSTUVYZ23456789" # karışan harfler ve rakamlar yok
const KAPI := 47300
const LAN := 47299
const STUN := ["stun.l.google.com:19302", "stun.cloudflare.com:3478"]
const DELIK := [0x0F, 0xFE, 0, 0] # ENet'in tanımayıp attığı küçük paket: yönlendiricide yol açar
static var su: Bulus
var ag: Ag
var kod := ""
var hazir := false # sahip: kod sunucuda kayıtlı
var yazi := "" # sahip: son bilgi
var modem := false # UPnP ile kapı açılsın mı
var odalar := {} # aynı ağdakiler: "ip:kapı" -> {ad, kod, var, en, t}
var _ben := "" # tanıştırma sunucusundaki adım
var _jeton := ""
var _ws: WebSocketPeer
var _acik := false
var _nabiz := 0.0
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
var _istek := 0 # son saniyelerdeki istek sayısı
var _hedef := ""
var _up: Thread
var _up_ip := ""
var _kapi := 0
func _init() -> void: process_priority = -90; process_mode = Node.PROCESS_MODE_ALWAYS
static func kur(agac: SceneTree) -> Bulus:
	if su and is_instance_valid(su): su.kapat()
	su = Bulus.new(); su.name = "Bulus"; agac.root.add_child.call_deferred(su); return su
static func sunucu() -> String: return OS.get_environment("BASKIN_SUNUCU") if OS.has_environment("BASKIN_SUNUCU") else "wss://0.peerjs.com/peerjs"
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
	kod = kod_uret(); _ben = "baskin-" + kod; _jeton = _rast(); _baglan(); acildi.emit()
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
	_not = Crypto.new().generate_random_bytes(6); _hedef = "baskin-" + k; _ben = "baskin-k-" + _rast(); _jeton = _rast(); _baglan()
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
# ---- tanıştırma sunucusu (PeerJS) ----
static func _rast() -> String: return Crypto.new().generate_random_bytes(8).hex_encode()
func _baglan() -> void:
	_acik = false; _ws = WebSocketPeer.new(); _tekrar = 0; _nabiz = 0
	if _ws.connect_to_url("%s?key=peerjs&id=%s&token=%s&version=1.5.4" % [sunucu(), _ben, _jeton]): _ws = null; _koptu()
func _koptu() -> void:
	hazir = false
	if ag and ag.sahip: _tekrar = _bekle; _bekle = minf(60, _bekle * 2); bildir("Kod sunucusuna ulaşılamıyor. Aynı ağdakiler yine de girebilir")
	elif _u and _aday.is_empty(): olmadi.emit("Kod sunucusuna ulaşılamadı")
func _yolla(tur: String, kime: String, yuk: Dictionary) -> void: if _ws and _acik: _ws.send_text(JSON.stringify({"type": tur, "dst": kime, "payload": yuk}))
func _mesaj(m: Dictionary) -> void:
	match m.get("type"):
		"OPEN":
			_acik = true; _bekle = 3.0
			if _hedef: bildir("Oda aranıyor"); _yolla("OFFER", _hedef, {"b": "baskin", "s": Ag.SURUM, "k": _adres, "n": _not.hex_encode()})
			else: hazir = true; ag.kurulum.kod = kod; bildir("Oda kodu: " + kod)
		"ID-TAKEN": if ag.sahip and not hazir: _ws.close(); kod = kod_uret(); _ben = "baskin-" + kod; _baglan()
		"OFFER":
			var q: Variant = m.get("payload"); var src: Variant = m.get("src"); if _hedef or not q is Dictionary or not src is String or q.get("b") != "baskin": return
			if q.get("s") != Ag.SURUM: _yolla("ANSWER", src, {"e": "surum"}); return
			_istek += 1; if _istek > 12: return
			var A := _adres.duplicate(); if _up_ip and uygun(_up_ip) and not [_up_ip, _kapi] in A: A.append([_up_ip, _kapi])
			_yolla("ANSWER", src, {"k": A}); var n: Variant = q.get("n"); if n is String and n.length() == 12 and n.is_valid_hex_number(): _del_ekle(adres_oku(q.get("k")), n.hex_decode())
		"ANSWER":
			var q: Variant = m.get("payload"); if _hedef == "" or m.get("src") != _hedef or not q is Dictionary: return
			if q.has("e"): olmadi.emit("Oyun sürümleri farklı. İkiniz de oyunu kapatıp açın, ana menüde Güncelle düğmesi çıkar"); return
			if _u == null or _aday: return
			_aday = adres_oku(q.get("k")); bildir("Oda bulundu, bağlanılıyor"); _del_ekle(_aday, PackedByteArray()); _dinle = 8
			if _aday.is_empty(): olmadi.emit("Odaya ulaşılamadı")
		"EXPIRE": if _u and _aday.is_empty(): olmadi.emit("Bu kodla açık oda yok")
		"ERROR", "INVALID-KEY": _ws.close()
func _del_ekle(L: Array, n: PackedByteArray) -> void: for a in L: _del.append({"ip": a[0], "kapi": a[1], "son": _an + 8, "b": PackedByteArray(DELIK) + n}); while _del.size() > 40: _del.pop_front()
# ---- aynı ağ ----
func ara() -> void: # menüde: aynı ağdaki odaları yoklar
	if _ara == null: _ara = PacketPeerUDP.new(); _ara.set_broadcast_enabled(true); if _ara.bind(0): _ara = null; return
	_ara_t = 0
func ara_dur() -> void: if _ara: _ara.close(); _ara = null; odalar.clear()
func _process(dt: float) -> void:
	_an += dt; _istek = 0 if fmod(_an, 10) < dt else _istek
	if _ws:
		_ws.poll(); var s := _ws.get_ready_state()
		while _ws and _ws.get_available_packet_count() > 0:
			var m: Variant = JSON.parse_string(_ws.get_packet().get_string_from_utf8())
			if m is Dictionary: _mesaj(m)
		if _ws == null: return
		if s == WebSocketPeer.STATE_CLOSED: _ws = null; _koptu()
		else:
			_nabiz += dt
			if _acik and _nabiz > 5: _nabiz = 0; _ws.send_text("{\"type\":\"HEARTBEAT\"}")
			elif not _acik and _nabiz > 9: _ws.close(); _ws = null; _koptu()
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
		var m: Variant = JSON.parse_string(_ara.get_packet().get_string_from_utf8()); var ip := _ara.get_packet_ip()
		if m is Dictionary and m.get("o") == "baskin" and m.get("s") == Ag.SURUM and m.get("ad") is String and m.get("kod") is String and m.get("kapi") is float and m.get("var") is float and m.get("en") is float: odalar["%s:%d" % [ip.trim_prefix("::ffff:"), int(m.kapi)]] = {"ad": Ayarlar.ad_duzelt(m.ad), "kod": m.kod.left(5), "var": int(m["var"]), "en": int(m.en), "t": _an}
