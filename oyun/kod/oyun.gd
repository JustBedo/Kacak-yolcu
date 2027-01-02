class_name Oyun
extends Sahne
# Bomba maçı. Hakem ve botlar oda sahibinde çalışır; her oyuncu kendi gövdesini yürütür, ötekileri gelen durumlardan çizer
static var son_ileti := "" # ana menüde gösterilir: oda kapandı, bağlantı koptu ...
static var kurulum := {"zorluk": 2, "kisi": 5, "taraf": "A", "ad": "Sen", "hedef": 8, "harita": "tashan"}
const NEDEN := {"oldu": "Rakip takım düştü", "sure": "Süre doldu", "patladi": "Bomba patladı", "cozuldu": "Bomba çözüldü"}
const SON_GOR := 5.0 # radarda son görülen yerin kaldığı süre
var harita: Harita
var mac: Mac
var botlar: Botlar
var ben := 1
var d := {} # son maç durumu
var satir := {} # id -> durumdaki satırı
var env := {}
var ot := {} # id -> Oteki
var kendi: Oteki # kendi gövdem: yaşarken yalnız gölgesi, ölünce düşen gövde görünür
var izle: Izle
var bomba: Yerdeki
var yerde := {} # id -> Yerdeki
var dokum := {} # bu tur rakip -> [verdiğim, isabet, aldığım, isabet]
var isaretler := {} # kişi -> {y, k, s, bas, son}: takımın işaretleri
var goruldu := {} # rakip id -> {t, y}: takımın en son gördüğü yer
var ag: Ag # odada oynanıyorsa bağlantı
var hava: OrtamSes # haritanın kendi sesleri
var oda: Oda # yalnız oda sahibinde: kadro
var sesli: Sesli # odada: sesli konuşma
var _sont := {} # sahibinde: konuk -> son konum haberinin anı
var _of: Array[Vector2] = [] # konukta: sahibinin saatiyle arası [yerel an, fark]
var _adim := 0
var kul := "" # basılı tutulan iş: kur, coz
var kuruyor := false # bombayı kuran benim
var _once := "" # E ile bombaya geçmeden önce eldeki silah
var dn := -1
var olduren := {} # beni düşüren: {ad, tk, s, hs, can}
var _bip := 0.0
var _egil := 0.0 # kurarken ve çözerken başkalarının gördüğü çömelme
var _cozen := 0 # bombayı şu an çözen
var _gor_t := 0.0
var telsiz: Telsiz
var magaza: Magaza
var yakin := {} # E ile alınabilecek yerdeki silah
var kursu: Kursu # takım tanıtımı ya da maç sonu sahnesi
var _tur_no := 1
var _son10 := false # bombanın son on saniyesinin müziği başladı
func _alan() -> void:
	ag = Ag.su; if not denemede(): kurulum.merge(Ayarlar.d.mac, true); kurulum.ad = Ayarlar.d.ad
	if konuk(): kurulum.harita = "tashan"; kurulum.merge(ag.kurulum, true) # harita odanınkidir, bizim seçimimiz değil
	elif kurulum.taraf == "?": kurulum.taraf = "A" if randf() < .5 else "S"
	if denemede() and OS.has_environment("HARITA"): kurulum.harita = OS.get_environment("HARITA")
	Harita.sec(str(kurulum.get("harita", "tashan"))); Sis.harita(Harita.ad); harita = await Harita.yukle(self); if harita: Guvercin.kur(self, ses, _insanlar); Kedi.kur(self, ses, w, _insanlar)
func _insanlar() -> Array: # güvercinlerin çekindiği herkes
	var L := []
	if oy and oy.canli: L.append([ben, oy.g.y])
	for o: Oteki in ot.values(): if o.canli: L.append([o.id, o.y])
	return L
func konuk() -> bool: return ag != null and not ag.sahip
func oda_kodu() -> String: return str(ag.kurulum.get("kod", "")) if ag else ""
func _menu_ek(k: VBoxContainer) -> void: # duraklatma penceresinde oda işleri
	if ag == null: return
	var satir_ := func(ad: String, L: Array) -> void:
		var h := HBoxContainer.new(); h.add_theme_constant_override("separation", 14); var l := menu._yaz(ad, 24, Color(Menu.YAZI, .86)); l.custom_minimum_size.x = 140; h.add_child(l)
		for c in L: h.add_child(c)
		k.add_child(h)
	var kod := oda_kodu(); var y := menu._yaz(kod if kod else "alınıyor", 40, Menu.TURUNCU, menu._fk); y.custom_minimum_size.x = 170; var b: Button = menu.dugme("Kopyala", func(): DisplayServer.clipboard_set(kod)); b.disabled = kod == ""; satir_.call("Oda kodu", [y, b])
	var o := "S" if tk() == "A" else "A"; satir_.call("Takım", [menu.dugme("%s takımına geç" % Ayar.v.takim[o], func(): gonder({"t": "tk", "tk": o}); menu.kapat(), 330.0)])
	if not ag.sahip or ag.es.is_empty(): return
	var f := HFlowContainer.new(); f.custom_minimum_size.x = 400
	for no in ag.es: var n: int = no; f.add_child(menu.dugme(satir.get(n, {}).get("ad", ag.es[n].ad), func(): ag.cikar(n); menu.kapat(), 140.0))
	satir_.call("Odadan çıkar", [f])
func bk() -> Dictionary: return satir.get(ben, {})
func tk() -> String: var t: String = bk().get("tk", kurulum.taraf); return "A" if t == "?" else t # rastgele seçen konuğun takımı ilk haberle belli olur
func dostlar() -> Array: return ot.values().filter(func(o): return o.b.tk == tk())
func _hazirla(o: Oyuncu) -> void:
	o.hedefler = _hedefler; o.atti.connect(_atti); o.dustu.connect(func(h): gonder({"t": "dus", "h": h})); o.canli = false; o.elde.visible = false; izle = Izle.new(w); add_child(izle); izle.position = Vector3(38, 14, 44); izle.rotation = Vector3(-.35, 0, 0)
	menu.ek = _menu_ek; if ag: menu.baslik = "ODA"
	menu.onay = func(): return "Sen çıkınca oda kapanır. Eminsen bir daha bas" if ag and ag.sahip and not ag.es.is_empty() else ""
	hava = OrtamSes.new(ses); add_child(hava)
	if ag: sesli = Sesli.new(); add_child(sesli); sesli.ben = ag.no; sesli.paket.connect(_soyle); ag.konusma.connect(_duy)
	if ag: ag.geldi.connect(_agdan); ag.konumlar.connect(_konumdan); ag.ayrildi.connect(_ayrildi)
	if konuk(): ben = ag.no; ag.yolla(Ag.SAHIP, {"t": "hazir", "tk": kurulum.taraf}); return
	var y: Yol = load(Harita.dosya("res://varlik/h_yol.res")); y.kur(); mac = Mac.new(w, y, func(): return _saat); mac.haber.connect(_haber); mac.hedef = kurulum.hedef; botlar = Botlar.new(mac, kurulum.zorluk); mac.ekle(ben, kurulum.ad, kurulum.taraf, false, Ayarlar.d.kap); var no := Oda.BOT; mac.yeniden = true
	if ag: oda = Oda.new(ag, mac, botlar, int(kurulum.kisi)); oda.bos = not kurulum.get("bot", true); ag.katildi.connect(oda.katil); ag.saat = func(): return _saat
	if ag == null or not oda.bos:
		for t in ["A", "S"]:
			for i in int(kurulum.kisi) - (1 if t == kurulum.taraf else 0): botlar.ekle(no, t); no += 1
	if ag: # haritası bizimkinden önce açılan konuklar
		for k in ag.es.keys():
			if ag.es[k].hazir: oda.katil(k, ag.kayit(k))
func _gosterge(o: Oyuncu) -> Gosterge: var q := MacGosterge.new(o, self); magaza = Magaza.new(q); q.add_child(magaza); telsiz = Telsiz.new(q); q.add_child(telsiz); return q
func _exit_tree() -> void:
	super()
	if mac: mac.haber.disconnect(_haber)
	if botlar: botlar.birak()
	if ag: ag.kapat()
# ---- iletişim ----
func gonder(m: Dictionary) -> void:
	if konuk(): ag.yolla(Ag.SAHIP, m.merged({"iz": Paket.iz_yaz(m.iz)}, true) if m.t == "at" else m)
	else: _agdan(ben, m)
func _haber(kime: int, m: Dictionary) -> void: # hakemden: kendime ve konuklara
	if (kime == 0 or kime == ben) and oy: al(m)
	if ag and kime != ben:
		var q := m.merged({"iz": Paket.iz_yaz(m.iz)}, true) if m.t == "at" else m
		if kime: ag.yolla(kime, q)
		else: ag.herkese(q, m.i if m.t == "at" else 0)
func _agdan(no: int, m: Dictionary) -> void: # konukta sahibinin haberi; sahibinde konuğun (ya da benim) isteğim
	if konuk() and m.t == "at": m.iz = Paket.iz_oku(m.iz)
	match m.t:
		_ when konuk(): al(m)
		"soh": if oda: oda.soz(no, m.x, m.tk)
		"tk": if oda: oda.takim(no, m.tk)
		_: mac.mesaj(no, m)
func _konumdan(no: int, b: PackedByteArray) -> void:
	if konuk():
		var q := Paket.anlik_oku(b); if q: _saat_al(q[0]); for p in q[1]: if p[0] != ben and ot.has(p[0]): ot[p[0]].ekle(p[1], _saat)
		return
	var s := Paket.kendim_oku(b); var k: Mac.Kisi = mac.kisiler.get(no)
	if s.is_empty() or k == null or not k.canli or s.dn != k.dn: return
	var t := clampf(s.t, _saat - 2, _saat)
	if t > _sont.get(no, -1.0): _sont[no] = t; mac.konum(no, s); if ot.has(no): ot[no].ekle(_ornek(k).merged({"t": t}), _saat)
func _soyle(b: PackedByteArray) -> void: # kendi sesim
	if konuk(): ag.ses_yolla(Ag.SAHIP, b)
	else: _dagit(ben, b)
func _dagit(no: int, b: PackedByteArray) -> void:
	for k in ag.es: if k != no and ag.es[k].hazir: ag.ses_yolla(k, PackedByteArray([no]) + b)
func _duy(no: int, b: PackedByteArray) -> void:
	if not konuk(): sesli.cal(no, b); _dagit(no, b)
	elif b.size() > 1: sesli.cal(b[0], b.slice(1))
func _saat_al(t: float) -> void: # konuk: en az gecikmiş haber, sahibinin saatine en yakın olandır
	var y := Time.get_ticks_usec() / 1e6; _of.append(Vector2(y, t - y))
	while y - _of[0].x > 2.5: _of.pop_front()
func _saat_yurut(dt: float) -> void:
	_saat += dt
	if _of.is_empty(): return
	var f := -INF
	for q in _of: f = maxf(f, q.y)
	var e := Time.get_ticks_usec() / 1e6 + f - _saat; _saat += e if absf(e) > .3 else clampf(e * .1, -dt * .05, dt * .05)
func _ayrildi(no: int, neden: String) -> void:
	if sesli: sesli.sus(no)
	if konuk(): son_ileti = neden; get_tree().change_scene_to_file("res://ana.tscn")
	else: _sont.erase(no); oda.ayril(no)
func _ornek(p: Mac.Kisi) -> Dictionary: return {"y": p.y, "h": p.h, "yaw": p.yaw, "pitch": p.pitch, "cuk": p.cuk, "egik": p.egik, "yerde": p.yerde, "sil": p.sil, "dol": p.dol, "bos": p.bosmu(), "kul": p.kul, "durb": int(p.durb), "eld": int(p.eld)}
func _yayinla() -> void: # sahibinden konuklara bütün yaşayanlar, saniyede 32 kez
	var L := []
	for p: Mac.Kisi in mac.kisiler.values(): if p.canli: L.append([p.id, _sont.get(p.id, _saat), _ornek(p)])
	var b := Paket.anlik(_saat, L)
	for k in ag.es: if ag.es[k].hazir: ag.konum_yolla(k, b)
func al(m: Dictionary) -> void:
	match m.t:
		"durum": _durum(m)
		"env": _env(m)
		"dog": _dog(m)
		"tur": _tur(m)
		"bas": ses.cal("tur", .45)
		"at": _at(m)
		"bic": _bic(m)
		"vur": _vur(m)
		"ac": if m.v != ben and ot.has(m.v): var o: Oteki = ot[m.v]; o.k.vuruldu(m.yon, m.b == 0); ses.cal3("kafa" if m.b == 0 else "vuc", o.y + Vector3(0, 1.3, 0), .7, 3, 35)
		"ol": _ol(m)
		"yere": _yere(m.d)
		"yerden": if yerde.has(m.id): yerde[m.id].queue_free(); yerde.erase(m.id)
		"aldin": _aldin(m.s, m.get("yer", false))
		"iade": ses.cal("para", .4, .8)
		"kuruldu": ses.cal("kuruldu", .55); g().mesaj("BOMBA KURULDU", "%s alanı. %s" % [m.alan, "Çözmek için 40 saniyen var" if tk() == "S" else "Patlayana kadar koru"], 4, Color(.95, .30, .22)); _bip = 0
		"patladi": Muzik.sus(.1, "m_on"); hava.urk(0); Hayvan.gurultu(m.p, 200); ef.patlama(m.p + Vector3(0, .1, 0), 3.2); ses.cal3("bomba", m.p + Vector3(0, .4, 0), 2.2, 26, 300); oy.sars = maxf(oy.sars, 2.2 * maxf(0, 1 - kam().global_position.distance_to(m.p) / 60))
		"devre": get_tree().create_timer(.3).timeout.connect(func(): g().mesaj(("UZATMADA DEVRE" if m.yer else "UZATMA") if m.uz else "DEVRE", "Takımlar yer değiştirdi" if m.yer else "Berabere. %d tur alan kazanır" % d.hedef, 4))
		"son": var en: Dictionary = satir.get(m.en, {}); g().mesaj("%s KAZANDI" % MacGosterge.buyuk(Ayar.v.takim[m.kaz]), NEDEN[m.neden], 5, MacGosterge.TK[m.kaz]); Muzik.cal("m_kazan%d" % (randi() % 3) if m.kaz == tk() else "m_kayip%d" % (randi() % 2)); if en: g().yildiz(en, m)
		"bitti":
			g().mesaj("MAÇI %s KAZANDI" % MacGosterge.buyuk(Ayar.v.takim[m.kaz]), "", 6, MacGosterge.TK[m.kaz]); Muzik.cal("m_son" if m.kaz == tk() else "m_sonk", 1.0, .1)
			kursu_kapat(); kursu = Kursu.new(self, "son", m.kaz, m.get("kur", [])); add_child(kursu)
		"el", "pat", "sondu": bom.al(m)
		"tls": var q: Dictionary = satir.get(m.i, {}); if q: g().sohbet("[Telsiz] " + q.ad, Telsiz.SOZ[m.k], MacGosterge.RENK[mini(q.renk, MacGosterge.RENK.size() - 1)]); ses.cal("telsiz", .5)
		"isa": isaretler[m.i] = {"y": m.y, "k": m.k, "s": m.s, "bas": an(), "son": an() + 7}; ses.cal("isaret2" if m.k else "isaret", .5)
		"yazi": g().sohbet("", m.x, Color(.8, .8, .78))
		"soh": var q: Dictionary = satir.get(m.i, {}); if q: g().sohbet(("[Takım] " if m.tk else "") + q.ad, m.x, MacGosterge.TK[q.tk]); ses.cal("tikla", .25, 1.4)
func g() -> MacGosterge: return gos
func _aldin(s: String, yerden: bool) -> void:
	ses.cal("s_tak" if yerden else "para", .5)
	if s == "c4": g().ipucu_ver("Bomba sende. A ya da B alanında E'yi basılı tutarak kur", 4); return
	var y: int = Ayar.v.silah[s].yuva if Ayar.v.silah.has(s) else 0
	if not y in [1, 2]: return # el bombaları çantaya girer, elde kalan değişmez
	var q := "bir" if y == 1 else "iki"; var bos: bool = oy.sil == "bicak" or y == 1 and oy.iki != null and oy.sil == oy.iki.s; var e = env.get(q)
	if e: oy.set(q, {"s": e.s, "m": e.m, "y": e.y, "kp": e.get("kp", 0)}); if not yerden or bos or oy.sil == s or not oy.var_mi(oy.sil): oy.sec(s, true)
# en yakındaki ya da bakılan yerdeki silah
func _yakindaki() -> Dictionary:
	var en := {}; var ep := 0.0; var on := Isabet.bakis(oy.yaw, oy.pitch)
	for id in yerde:
		var y: Yerdeki = yerde[id]; var v := y.global_position - oy.goz; var yatay := Vector2(v.x, v.z).length()
		if yatay > 1.9 or absf(y.global_position.y - oy.g.y.y) > 1.6: continue
		var p := maxf(1 - yatay / .9, 0) * .5 + maxf(0, (v.normalized().dot(on) - .86) / .14)
		if p > ep and (oy.bir == null or oy.bir.s != y.ad) and (oy.iki == null or oy.iki.s != y.ad): ep = p; en = {"id": id, "s": y.ad}
	return en
# ---- maç durumu ----
func _durum(m: Dictionary) -> void:
	var es := tk() if satir else ""; d = m; satir = {}
	if kursu and not kursu.tanitim() and m.faz != "bitti": kursu_kapat()
	for q in m.kisi:
		satir[q.id] = q
		if q.id == ben:
			if kendi: kendi.bilgi(q)
			else: kendi = Oteki.new(ben, q, w); add_child(kendi); kendi.gizle(true); oy.beden = kendi; if q.canli: kendi.dogdu()
			continue
		if ot.has(q.id): ot[q.id].bilgi(q)
		else: var o := Oteki.new(q.id, q, w); add_child(o); ot[q.id] = o; o.adim.connect(_ot_adim); o.indi.connect(func(p): ses.cal3("inis", p.y, .6, 2.5, 22)); o.olay.connect(_ot_olay); if q.canli: o.dogdu()
	for id in ot.keys(): if not satir.has(id): ot[id].kalk(); ot[id].queue_free(); ot.erase(id); goruldu.erase(id)
	if tk() != es: oy.elde.takim(tk())
	var c: Dictionary = m.c4; var var_: bool = c.d in ["yer", "kurulu", "coz", "cozuldu"]
	if not var_:
		if bomba: bomba.queue_free(); bomba = null
	elif bomba == null: bomba = Yerdeki.new(w, "c4", c.p, c.get("o", c.p), c.get("v", Vector3.ZERO), c.get("yaw", 0.0)); add_child(bomba)
	elif bomba.position.distance_to(c.p) > .5 and c.d != "yer": bomba.koy(c.p, c.get("yaw", 0.0))
	if c.d == "cozuldu": bomba.sus()
	for o: Oteki in ot.values() + ([kendi] if kendi else []): o.kur = c.d == "kur" and c.kim == o.id; o.coz = c.d == "coz" and c.kim == o.id
	var cz: int = c.kim if c.d == "coz" else 0
	if cz != _cozen: _cozen = cz; if cz: ses.cal3("coz_bas", c.p + Vector3(0, .2, 0), .95, 4, 36)
	var k: bool = c.d == "kur" and c.kim == ben
	if k != kuruyor: kuruyor = k; if oy.sil == "c4": oy.elde.oyna("kur" if k else "dur", .1); if not k and oy.elde.yuz: oy.elde.yuz.olay("c4_al")
	for id in m.yer: if not yerde.has(id): var q: Dictionary = m.yer[id]; _yere(q, true)
	for id in yerde.keys(): if not m.yer.has(id): yerde[id].queue_free(); yerde.erase(id)
func _yere(q: Dictionary, hazir := false) -> void:
	if yerde.has(q.id): return
	var y := Yerdeki.new(w, q.s, q.p, q.p if hazir else q.o, Vector3.ZERO if hazir else q.v, q.yaw, q.get("kp", 0)); add_child(y); yerde[q.id] = y; y.carpti.connect(func(p, h): ses.cal3("sek", p, minf(.8, h * .12), 2.5, 30))
func _dog(m: Dictionary) -> void:
	dn = m.dn; oy.dog(m.y, m.yaw); oy.elde.visible = true; oy.kam.make_current(); izle.sec(null); olduren = {}; oy.bir = null; oy.iki = null; oy.el = {}; env = {}; oy.c4 = false; oy.sil = ""; oy.onceki = ""; _once = ""; if kendi: kendi.dogdu(); kendi.gizle(true)
	set_meta(&"sec", m.s)
func _env(m: Dictionary) -> void: # mermi sayısını oyuncu tutar; hakemden yalnız silahlar değişince alınır
	for q in ["bir", "iki"]:
		var a = oy.get(q); var y = m[q]
		oy.set(q, a if a and y and a.s == y.s and not has_meta(&"sec") else {"s": y.s, "m": y.m, "y": y.y, "kp": y.get("kp", 0)} if y else null)
		if oy.get(q): oy.get(q).kp = y.get("kp", 0)
	oy.el = m.el; oy.c4 = m.c4; env = m; oy.kap_yenile()
	if has_meta(&"sec"): var s: String = get_meta(&"sec"); remove_meta(&"sec"); oy.sec(s, true)
	elif oy.canli and not oy.var_mi(oy.sil): oy.sec(_once if _once and oy.var_mi(_once) else en_iyi(), true); _once = ""
func _kaplandi() -> void: gonder({"t": "kap", "kap": Ayarlar.d.kap.duplicate()})
func en_iyi() -> String: return oy.bir.s if oy.bir else oy.iki.s if oy.iki else "bicak"
func _tur(m: Dictionary) -> void:
	ef.temizle(); bom.temizle(); korl.sil(); goruldu.clear(); isaretler.clear(); dokum.clear()
	for y in yerde.values(): y.queue_free()
	yerde.clear()
	for o: Oteki in ot.values(): o.dogdu()
	for g in Guvercin.hepsi: g.yeniden()
	for k in Kedi.hepsi: k.yeniden()
	_tur_no = m.n; _son10 = false; kursu_kapat()
	if m.get("tan", false) and oy.canli: kursu = Kursu.tanit(self, m.get("kap", {})); add_child(kursu); kursu.guncelle(0); Muzik.cal("m_tanit", .9)
	else: _tur_yaz()
func _tur_yaz() -> void: g().mesaj("%d. TUR" % _tur_no, "Bombayı alana kur ya da rakibi bitir" if tk() == "A" else "Bombanın kurulmasını engelle", 4, MacGosterge.TK[tk()])
func kursu_kapat() -> void:
	if kursu == null: return
	var t := kursu.tanitim(); var son_ := kursu.bitti(); kursu.kapat(); kursu = null
	if t: _tur_yaz(); g().ac_perde()
	if t and not son_: Muzik.sus(.5, "m_tanit")
# ---- olaylar ----
func _hedefler() -> Array: return ot.values().filter(func(o): return o.canli and o.visible and o.b.tk != tk()).map(func(o): return {"id": o.id, "y": o.y, "yaw": o.yaw, "cuk": o.cuk})
func telsiz_kapat(soyle := true) -> void:
	var i := telsiz.kapat(); oy.bakmaz = false
	if soyle and i >= 0: gonder({"t": "tls", "k": i})
func _isaretle() -> void: # nişandaki yeri, rakibi, bombayı ya da yerdeki silahı takıma gösterir
	var a := oy.goz; var b := Isabet.bakis(oy.yaw, oy.pitch); var c := w.isin(a, a + b * 160); var u := a.distance_to(c.position) if c else 160.0; var kim := 0; var en := INF
	for q in _hedefler():
		var v: Vector3 = q.y + Vector3(0, 1.2 - .35 * q.cuk, 0) - a; var t := v.dot(b); var s := (v - b * t).length()
		if t > 1 and t < u + .6 and s < .55 + t * .012 and s < en: en = s; kim = q.id
	if c or kim: gonder({"t": "isa", "y": c.position + c.normal * .04 if c else a + b * 10, "k": kim})
func _atti(b: Dictionary) -> void:
	if kendi: kendi.k.ates(Ayar.silah(b.s).has("elKur"))
	if not Ayar.silah(b.s).has("sessiz"): hava.urk(0); Hayvan.gurultu(b.o, 32)
	_carpma_sesi(b.iz); gonder({"t": "at", "s": b.s, "o": b.o, "iz": b.iz, "vur": b.vur})
func _sars(g: float) -> void: super(g); hava.urk(0)
func _firlatti(b: Dictionary) -> void: gonder({"t": "el", "tip": b.tip, "o": b.o, "v": b.v})
func _kesti(b: Dictionary) -> void: super(b); gonder({"t": "bic", "agir": b.agir, "h": b.kim if b.kim != null else 0})
func _carpma_sesi(L: Array) -> void:
	for iz in L:
		if iz and iz[0].m and randf() < 1.4 / L.size(): ses.cal3("c_" + Dunya.mal(iz[0].m).ses, iz[0].p, .5, 3, 45)
func _ot_adim(o: Oteki) -> void: ses.cal3("a_" + Dunya.mal(w.zemin(o.y)).ses, o.y + Vector3(0, .1, 0), .95, 3.2, 26)
func _ot_kovan(o: Oteki) -> void: # başkasının silahından düşen kovan (uzakta görünmez)
	if o.gizli or not o.k.bilgi or not o.k.bilgi.nokta.has("kovan") or kam().global_position.distance_to(o.y) > 22: return
	var b := Basis(Vector3.UP, o.yaw); ef.kovan(o.k.nokta("kovan"), b.x * randf_range(1.8, 2.6) + b.y * randf_range(1.0, 1.8) + b.z * randf_range(0, .5) + o.h, 1.0, Efekt.DUNYA_K, Ayar.silah(o.sil).tur == "pompali")
func _ot_olay(o: Oteki, a: String) -> void: # başkasının silahından gelen ses
	if a == "kovan": _ot_kovan(o); return
	if a == "k_sus" or izle.kim == o and not oy.canli: return
	ses.cal3(Ses.olay(o.sil, a), o.y + Vector3(0, 1.2, 0), .6, 2, 20)
func _at(m: Dictionary) -> void:
	if m.i == ben or not ot.has(m.i): return
	var o: Oteki = ot[m.i]; var s := Ayar.silah(m.s); var goz := izle.kim == o and not oy.canli; var nm := izle.el_yeri("namlu") if goz and izle.elde.bilgi.nokta.has("namlu") else o.namlu(); o.ates(s); var ses_s: bool = s.has("sessiz")
	if not s.has("elKur"): _ot_kovan(o)
	if goz: izle.ates(s)
	if not ses_s: hava.urk(kam().global_position.distance_to(nm)); Hayvan.gurultu(nm, 32); ef.isik(nm, 1.6, .055, Color(1, .68, .36), 7.0, Efekt.DUNYA_K | Efekt.KISI_K)
	Oyuncu.izler(ef, m.iz, nm, s); bom.mermi(m.o, m.iz, s); _carpma_sesi(m.iz); ses.cal3(Ses.atis(s), nm, .55 if ses_s else 1.25, 3.0 if ses_s else 9.0, 60 if ses_s else 170)
	if oy.canli and m.iz and m.iz[0]: # yakından geçen mermi
		var a: Vector3 = nm; var b: Vector3 = m.iz[0][0].p; var L := a.distance_to(b); var k := oy.goz; var t := (k - a).dot(b - a) / maxf(L, .01)
		if t > 3 and t < L and k.distance_to(a + (b - a) / L * t) < 1.6: ses.cal("sallan", .45, 2.6)
func _bic(m: Dictionary) -> void:
	if m.i != ben and ot.has(m.i): ot[m.i].k.kol.oyna("agir" if m.agir else ["vur1", "vur2"].pick_random()); if izle.kim == ot[m.i]: izle.elde.oyna("agir" if m.agir else "vur1", .03)
func _vur(m: Dictionary) -> void:
	if m.v != m.p: var q: Array = dokum.get_or_add(m.p if m.v == ben else m.v, [0.0, 0, 0.0, 0]); var j := 2 if m.v == ben else 0; q[j] += m.h; q[j + 1] += 1
	if m.v == ben:
		env.can = m.can; env.zirh = m.zirh; oy.vuruldum(m.h, m.b == 0); ses.cal("kafa" if m.b == 0 else "vuc", .8)
		if m.p != ben: g().hasar(m.h, atan2(oy.g.y.x - m.y.x, oy.g.y.z - m.y.z))
	elif m.p == ben: gos.isaret = 1; gos.isaret_kafa = m.b == 0 or m.can <= 0; ses.cal("oldur" if m.can <= 0 else "kafa" if m.b == 0 else "vuc", .45)
func _ol(m: Dictionary) -> void:
	goruldu.erase(m.o); g().olay(m)
	if m.o == ben:
		var k: Dictionary = satir.get(m.k, {}); olduren = {"ad": k.ad, "tk": k.tk, "s": m.s, "hs": m.hs, "can": mac.kisiler[m.k].can if mac and mac.kisiler.has(m.k) else k.can} if k else {"s": m.s}; oy.canli = false; oy.elde.visible = false
		if kendi: kendi.gizle(false); kendi.ol(m.yon + Vector3(0, .12, 0), _itme(m.s), m.b)
		izle.ol(kendi, oy.goz, oy.yaw, oy.pitch, oy.fov); return
	if not ot.has(m.o): return
	var o: Oteki = ot[m.o]; o.gizle(false); o.ol(m.yon + Vector3(0, .12, 0), _itme(m.s), m.b); ses.cal3("inis", o.y, .9, 3, 30)
	if izle.kim == o: izle.ol(o, izle.global_position, o.yaw, o.pitch, izle.fov)
func _itme(s: String) -> float: return 62.0 if s == "bicak" else 210.0 if s == "c4" else 46.0 # düşen gövdeyi iten güç (N sn)
# ---- her adım ----
func bolge() -> String: # E ile yapılacak iş
	if not oy.canli or d.is_empty(): return ""
	var c: Dictionary = d.c4
	if tk() == "A": return "kur" if env.get("c4") and d.faz == "oyun" and Harita.alan(oy.g.y) else ""
	return "coz" if d.faz == "kurulu" and c.d in ["kurulu", "coz"] and Vector2(oy.g.y.x - c.p.x, oy.g.y.z - c.p.z).length() < 1.45 and absf(oy.g.y.y - c.p.y) < 1.3 else ""
func _physics_process(dt: float) -> void:
	if oy == null: return
	_adim += 1; _saat_yurut(dt)
	_is_yap(); oy.kilit = kul != "" or d.get("faz", "don") in ["don", "bitti"]
	if d.get("faz", "") == "bekle": for e in [oy.bir, oy.iki]: if e: e.y = int(Ayar.silah(e.s).yed) # beklerken mermi bitmez
	if oy.canli:
		_ayir(dt); _egil = move_toward(_egil, 1.0 if kul else 0.0, dt / .3); var cuk := maxf(oy.g.cuk, smoothstep(0, 1, _egil)); var s := {"dn": dn, "y": oy.g.y, "h": oy.g.h, "yaw": oy.yaw, "pitch": oy.pitch, "cuk": cuk, "egik": oy.g.egik or cuk > .5, "yerde": oy.g.yer, "kul": kul != "", "sil": oy.sil, "dol": oy.dol_bit > 0, "durb": oy.durb, "eld": oy.el_d}; var e = oy.mer()
		if e: s.m = e.m; s.yed = e.y
		if mac: mac.konum(ben, s)
		elif _adim & 1: ag.konum_yolla(Ag.SAHIP, Paket.kendim(_saat, s.merged({"bos": oy.elde.bos})))
		if kendi: kendi.ekle({"t": _saat, "y": oy.g.y, "h": oy.g.h, "yaw": oy.yaw, "pitch": oy.pitch, "cuk": cuk, "yerde": oy.g.yer, "sil": oy.sil, "dol": oy.dol_bit > 0, "bos": oy.elde.bos, "kul": kul != "", "durb": oy.durb, "eld": oy.el_d}, _saat)
	if mac == null: return
	mac.tik(dt); botlar.tik(_saat, dt)
	for p: Mac.Kisi in mac.kisiler.values(): if p.bot and p.canli and ot.has(p.id): ot[p.id].ekle(_ornek(p).merged({"t": _saat}), _saat)
	if oda: oda.tik(_saat); if _adim & 1: _yayinla()
func _is_yap() -> void: # E (ya da bomba eldeyken ateş) basılı tutulunca kurma ve çözme; kurmak için bomba ele alınır
	var ist := bolge() if oy.canli and oy.girdi and oy.g.yer and (Input.is_action_pressed("kullan") or oy.sil == "c4" and Input.is_action_pressed("ates")) else ""
	if ist == "kur" and oy.sil != "c4": _once = oy.sil; oy.sec("c4")
	elif ist == "" and _once and oy.canli: var s := _once; _once = ""; oy.sec(s)
	kul = "" if ist == "kur" and Oyuncu.simdi() < oy.cek_bit else ist; oy.cozme(kul == "coz", env.get("kit", false))
func _ayir(dt: float) -> void: # öteki oyuncularla iç içe geçmez
	for o: Oteki in ot.values():
		if not o.canli or absf(o.y.y - oy.g.y.y) > 1.5: continue
		var u := Vector3(oy.g.y.x - o.y.x, 0, oy.g.y.z - o.y.z); var l := u.length()
		if l < .74 and l > .001: oy.g._tara(oy.g.y, u / l * minf(.74 - l, dt * 5)); oy.g.y += oy.g._git
func goz_kam() -> Camera3D: return oy.kam if oy.canli else izle
func kam() -> Camera3D: return kursu.kam if kursu and kursu.acik() else goz_kam()
func izlenen() -> Array: return dostlar().filter(func(o): return o.canli and o.visible)
func sonraki(yon: int) -> void:
	var L := izlenen(); if L and izle.gecen > .7: izle.sec(L[posmod(L.find(izle.kim) + yon, L.size())])
func _process(dt: float) -> void:
	if oy == null: return
	yakin = _yakindaki() if oy.canli and yerde else {}
	var T := an()
	for o: Oteki in ot.values(): o.guncelle(T, dt)
	if kendi: kendi.guncelle(T, dt)
	if not oy.canli:
		if izle.kim and not izle.kim.canli and izle.gecen > Izle.DUSME or izle.kim == null and izle.gecen > Izle.DUSME: izle.sec(null); sonraki(1)
		izle.guncelle(dt)
	if kursu:
		kursu.guncelle(dt)
		if kursu.tanitim() and kursu.bitti(): kursu_kapat()
	ses.dinleyen = kam(); bom.guncelle(dt)
	if telsiz.visible and (menu.visible or magaza.visible or not oy.girdi): telsiz_kapat(false)
	if T > _gor_t: _gor_t = T + .16; _gorunenler()
	var c: Dictionary = d.get("c4", {})
	if c and c.d in ["kurulu", "coz"] and d.faz == "kurulu" and not _son10 and c.son - T < 10: _son10 = true; Muzik.cal("m_on", .9, .3, false, maxf(0, 10 - (c.son - T)))
	if c and c.d in ["kurulu", "coz"] and d.faz == "kurulu" and T >= _bip: _bip = T + maxf(.1, .08 + .92 * minf(1, (c.son - T) / 38)); ses.cal3("bip", c.p + Vector3(0, .1, 0), .9, 4.5, 70); ef.isik(c.p + Vector3(0, .16, 0), 1.2, .12, Color(1, .12, .06), 2.6, Efekt.DUNYA_K | Efekt.KISI_K); if bomba: bomba.yan()
# takımın gördüğü rakipler radarda çıkar
func _gorunenler() -> void:
	var L := dostlar().filter(func(o): return o.canli).map(func(o): return [o.y + Vector3(0, 1.6, 0), o.yaw])
	if oy.canli: L.append([oy.goz, oy.yaw])
	for o: Oteki in ot.values():
		if not o.canli or o.b.tk == tk(): continue
		for a in L:
			var v: Vector3 = o.y - a[0]
			if Vector2(v.x, v.z).length() < 60 and absf(angle_difference(a[1], atan2(-v.x, -v.z))) < .95 and w.gorur(a[0], o.y + Vector3(0, 1.5, 0)) and not (mac if mac else bom).sis_keser(a[0], o.y + Vector3(0, 1.3, 0)): goruldu[o.id] = {"t": an(), "y": o.y}; break
func _unhandled_input(ev: InputEvent) -> void:
	if kursu and kursu.tanitim() and kursu.gecen > .4 and ev.is_pressed() and not ev.is_echo() and (ev is InputEventMouseButton or ev is InputEventKey and (ev.keycode in [KEY_SPACE, KEY_ENTER, KEY_ESCAPE] or ev.is_action("magaza"))): kursu_kapat() # tanıtım geçilir
	if oy and magaza.visible and ev.is_pressed() and not ev.is_echo():
		if ev is InputEventKey and ev.keycode == KEY_ESCAPE: magaza.kapat(); return
		for i in 5: if ev.is_action_pressed("s%d" % (i + 1)): magaza.tus(i); return
	if ag and gos and g().giris.visible: # yazarken yalnız Esc
		if ev is InputEventKey and ev.pressed and ev.keycode == KEY_ESCAPE: g().yaz_kapat()
		return
	if ag and oy and not menu.visible and not ev.is_echo() and (ev.is_action_pressed("yaz") or ev.is_action_pressed("takimyaz")): g().yaz_ac(ev.is_action_pressed("takimyaz")); get_viewport().set_input_as_handled(); return
	if sesli and oy and (ev.is_action("konus") and not ev.is_echo()): sesli.bas(ev.is_pressed() and oy.girdi); return
	super(ev)
	if oy and ev.is_action("telsiz") and not ev.is_echo():
		if ev.is_pressed() and oy.girdi and satir and d.faz != "bitti": telsiz.ac(); oy.bakmaz = true
		elif telsiz.visible: telsiz_kapat()
	if oy and telsiz.visible and ev is InputEventMouseMotion: telsiz.oynat(ev.screen_relative)
	if oy and oy.canli and oy.girdi and not ev.is_echo():
		if ev.is_action_pressed("birak"):
			if oy.sil == "c4" and env.get("c4") or oy.mer(): gonder({"t": "brk", "s": oy.sil})
		elif ev.is_action_pressed("isaret"): _isaretle()
		elif ev.is_action_pressed("kullan") and yakin and bolge() == "": gonder({"t": "al", "id": yakin.id})
		elif ev.is_action_pressed("magaza"):
			if magaza.visible: magaza.kapat()
			elif Magaza.acik(self): magaza.ac()
			else: g().ipucu_ver("Satın alma yalnız turun başında, doğduğun yerde açılır", 2.5)
	if oy and not oy.canli and not menu.visible and ev is InputEventMouseButton and ev.pressed and ev.button_index in [MOUSE_BUTTON_LEFT, MOUSE_BUTTON_RIGHT]: sonraki(1 if ev.button_index == MOUSE_BUTTON_LEFT else -1)
