class_name Magaza
extends Control
# Satın alma ekranı: beş sütun kart. Sol tık ya da sütun ve kart numarası alır, sağ tık bu tur alınanı geri verir
const YESIL := Color(.62, .87, .50)
const SUTUN := [["EKİPMAN", 236], ["TABANCA", 256], ["ORTA SINIF", 300], ["TÜFEK", 372], ["EL BOMBASI", 214]]
var g: MacGosterge
var oyn: Oyun
var liste := [] # sütun başına eşya adları, takıma göre
var _kut := {} # ad -> çizildiği yer
var _res := {}
var _ust := "" # farenin altındaki
var _secili := -1 # tuşla seçilen sütun
var _isik := {} # ad -> alındıktan sonra sönen parlaklık
var _titre := {} # ad -> alınamayınca titreme
var _t := 0.0
func _init(q: MacGosterge) -> void: g = q; oyn = q.oyn; set_anchors_preset(PRESET_FULL_RECT); visible = false; texture_filter = TEXTURE_FILTER_LINEAR_WITH_MIPMAPS; mouse_filter = MOUSE_FILTER_STOP
# satın alınabilir mi: yaşıyor, süresi var, doğduğu yerde
static func acik(o: Oyun) -> bool:
	return o.oy.canli and o.d.get("faz", "") in ["don", "oyun"] and o.an() < o.env.get("satin", 0.0) and (o.mac == null or o.mac.tum_silah.is_empty()) and (Harita.ALIM[o.tk()] as Rect2).grow(.5).has_point(Vector2(o.oy.g.y.x, o.oy.g.y.z))
func ac() -> void:
	if visible or not acik(oyn): return
	liste = (Ayar.v.satis as Array).map(func(l): return l.filter(func(s): return Ayar.v.ekip.get(s, Ayar.v.silah.get(s, {})).get("tk", oyn.tk()) == oyn.tk()))
	visible = true; _t = 0; _secili = -1; _ust = ""; _kut.clear(); oyn.oy.dukkan = true; oyn.oy.durbun(0); oyn.ses.cal("durbun", .5)
	if not Sahne.denemede(): Input.mouse_mode = Input.MOUSE_MODE_VISIBLE; Input.warp_mouse(get_viewport_rect().size / 2)
func kapat() -> void:
	if not visible: return
	visible = false; oyn.oy.dukkan = false
	if not oyn.menu.visible: Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
func _process(dt: float) -> void:
	if not visible: return
	if not acik(oyn): kapat(); return
	_t += dt
	for q in [_isik, _titre]: for s in q.keys(): q[s] -= dt * 2.2; if q[s] <= 0: q.erase(s)
	queue_redraw()
# ---- kurallar (son sözü hakem söyler) ----
func fiyat(s: String) -> int: return 350 if s == "kask" and oyn.env.get("zirh", 0) >= 100 else int(Ayar.v.ekip[s].fiyat if Ayar.v.ekip.has(s) else Ayar.v.silah[s].fiyat)
func sende(s: String) -> int: # kaç tane var
	var e := oyn.env
	match s:
		"yelek": return int(e.zirh >= 100)
		"kask": return int(e.kask and e.zirh >= 100)
		"kit": return int(e.kit)
	return int(e.el.get(s, 0)) if Ayar.v.silah[s].yuva == 4 else int(e.bir != null and e.bir.s == s or e.iki != null and e.iki.s == s)
func neden(s: String) -> String: # neden alınamaz; boşsa alınır
	var el: bool = Ayar.v.silah.has(s) and Ayar.v.silah[s].yuva == 4; var n := sende(s)
	if el and (n >= Ayar.v.silah[s].azami or oyn.env.el.values().reduce(func(a, b): return a + b, 0) >= Ayar.v.el_azami): return "dolu"
	if not el and n: return "sende"
	return "para" if oyn.env.get("para", 0) < fiyat(s) else ""
func al(s: String) -> void:
	if neden(s): _titre[s] = 1.0; oyn.ses.cal("s_bos", .5); return
	_isik[s] = 1.0; oyn.gonder({"t": "sat", "s": s})
func ver(s: String) -> void:
	if s in oyn.env.get("alis", []): oyn.gonder({"t": "iade", "s": s})
	else: _titre[s] = 1.0
func tus(no: int) -> void: # önce sütun, sonra kart
	if _secili < 0: _secili = no if no < liste.size() else -1; return
	if no < liste[_secili].size(): al(liste[_secili][no])
	_secili = -1
func _gui_input(ev: InputEvent) -> void:
	if ev is InputEventMouseMotion or ev is InputEventMouseButton:
		_ust = ""
		for s in _kut: if _kut[s].has_point(ev.position): _ust = s
	if ev is InputEventMouseButton and ev.pressed and _ust:
		if ev.button_index == MOUSE_BUTTON_LEFT: al(_ust)
		elif ev.button_index == MOUSE_BUTTON_RIGHT: ver(_ust)
	accept_event()
# ---- çizim ----
static func para(n: int) -> String: return ("%d.%03d ₺" % [n / 1000, n % 1000]) if n >= 1000 else "%d ₺" % n
func _yaz(f: Font, p: Vector2, s: String, b: float, r: Color, hiza := 0.0) -> float: # dönen: genişlik
	var u := f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, int(b)).x; draw_string(f, p - Vector2(u * hiza, 0), s, HORIZONTAL_ALIGNMENT_LEFT, -1, int(b), r); return u
func _resim(s: String) -> Texture2D:
	if not _res.has(s): var y := "res://doku/u_%s.png" % s; _res[s] = load(y) if ResourceLoader.exists(y) else g.silah_ikon(s) if Ayar.v.silah.has(s) else g.ikon(s)
	return _res[s]
func _sigdir(t: Texture2D, r: Rect2, renk: Color) -> void:
	if t == null: return
	var o := minf(r.size.x / t.get_width(), r.size.y / t.get_height()); var b := t.get_size() * o; draw_texture_rect(t, Rect2(r.get_center() - b / 2, b), false, renk)
func _draw() -> void:
	var k := minf(size.y / 1080, size.x / 1860); var tk := oyn.tk(); var V: Color = MacGosterge.TK[tk]; var e := oyn.env; var Y := MacGosterge.YAZI; var gir := 1 - pow(1 - minf(1, _t / .16), 3); var fk := g.f_kalin; var fo := g.f_orta
	modulate.a = gir; draw_rect(Rect2(Vector2.ZERO, size), Color(.015, .02, .03, .58)); var ara := 14 * k; var top := 0.0
	for q in SUTUN: top += q[1] * k + ara
	var tg := 262 * k; var en := top + tg; var x := (size.x - en) / 2; var y := size.y / 2 - 396 * k + (1 - gir) * 26 * k
	# başlık: ad, kalan süre, para
	draw_rect(Rect2(x, y, en, 74 * k), Color(.04, .046, .058, .94)); draw_rect(Rect2(x, y, 6 * k, 74 * k), V); _yaz(fk, Vector2(x + 30 * k, y + 52 * k), "SATIN AL", 46 * k, Y)
	var kal := maxf(0, e.satin - oyn.an()); var tum: float = Ayar.v.sure.don + Ayar.v.sure.satin; var bx := x + 250 * k; _yaz(fo, Vector2(bx, y + 34 * k), "Kalan süre %d sn" % ceili(kal), 21 * k, Color(Y, .75) if kal > 5 else MacGosterge.KIRMIZI); draw_rect(Rect2(bx, y + 46 * k, 420 * k, 6 * k), Color(1, 1, 1, .12)); draw_rect(Rect2(bx, y + 46 * k, 420 * k * clampf(kal / tum, 0, 1), 6 * k), V if kal > 5 else MacGosterge.KIRMIZI)
	_yaz(fk, Vector2(x + en - 28 * k, y + 54 * k), para(int(e.para)), 50 * k, YESIL, 1); y += 74 * k + ara
	# sütunlar
	var cx := x; var boy := 528 * k; var no := 0; var yb := y # her sütunun kartları aynı yüksekliği doldurur
	for l in liste:
		var w: float = SUTUN[no][1] * k; var ky: float = boy / l.size() - 8 * k; var sec := _secili == no; draw_rect(Rect2(cx, y, w, 38 * k), Color(V, .85) if sec else Color(.04, .046, .058, .94)); _yaz(fk, Vector2(cx + 14 * k, y + 27 * k), str(no + 1), 23 * k, Color.WHITE if sec else V); _yaz(fk, Vector2(cx + 36 * k, y + 27 * k), SUTUN[no][0], 22 * k, Y)
		for i in l.size(): _kart(l[i], Rect2(cx, y + 38 * k + 8 * k + i * (ky + 8 * k), w, ky), i + 1, sec, V, k)
		cx += w + ara; no += 1
	_takim(Rect2(cx, y, tg, boy + 38 * k), k, V); y = yb + 38 * k + boy + ara
	_bilgi(Rect2(x, y, en, 128 * k), k, V)
func _kart(s: String, r: Rect2, no: int, sec: bool, V: Color, k: float) -> void:
	var nd := neden(s); var uz := _ust == s; var Y := MacGosterge.YAZI; var E: Dictionary = Ayar.v.ekip.get(s, Ayar.v.silah.get(s, {})); var n := sende(s); var al_ := 1.0 if nd != "para" else .42
	if _titre.has(s): r.position.x += sin(_titre[s] * 38) * 5 * k * _titre[s]
	_kut[s] = r; draw_rect(r, Color(.05, .058, .072, .95).lerp(Color(.13, .15, .18, .96), 1.0 if uz else 0.0)); draw_rect(Rect2(Vector2(r.position.x, r.end.y - 38 * k), Vector2(r.size.x, 38 * k)), Color(1, 1, 1, .03))
	if _isik.has(s): draw_rect(r, Color(V, .45 * _isik[s]))
	var ic := Rect2(r.position + Vector2(18, 14) * k, r.size - Vector2(36, 62) * k)
	if s == "kask": _sigdir(_resim("yelek"), Rect2(ic.position, Vector2(ic.size.x * .52, ic.size.y)), Color(1, 1, 1, al_)); _sigdir(_resim("kask"), Rect2(ic.position + Vector2(ic.size.x * .46, 0), Vector2(ic.size.x * .54, ic.size.y)), Color(1, 1, 1, al_))
	else: _sigdir(_resim(s), ic, Color(1, 1, 1, al_))
	_yaz(g.f_kalin, r.position + Vector2(10, 23) * k, str(no), 19 * k, Color(V, 1.0) if sec else Color(Y, .35)); var alt := r.end.y - 12 * k; _yaz(g.f_orta, Vector2(r.position.x + 13 * k, alt), E.ad, 21 * k, Color(Y, al_ if uz or nd == "para" else .92))
	_yaz(g.f_kalin, Vector2(r.end.x - 13 * k, alt), para(fiyat(s)), 21 * k, MacGosterge.KIRMIZI if nd == "para" else YESIL if nd == "" else Color(Y, .4), 1)
	if n: # bende var: köşede işaret, birden çok alınanda sayı
		draw_rect(r, V, false, 2 * k); var az: int = Ayar.v.silah.get(s, {}).get("azami", 1); var m := "SENDE" if az < 2 else "%d / %d" % [n, az]; var b := g.f_kalin.get_string_size(m, HORIZONTAL_ALIGNMENT_LEFT, -1, int(15 * k)).x + 14 * k; draw_rect(Rect2(r.end.x - b, r.position.y, b, 21 * k), V); _yaz(g.f_kalin, Vector2(r.end.x - b / 2, r.position.y + 16 * k), m, 15 * k, Color(.06, .06, .07), .5)
	elif uz: draw_rect(r, Color(1, 1, 1, .35), false, 1.5 * k)
func _takim(r: Rect2, k: float, V: Color) -> void: # takım arkadaşlarının parası ve silahı
	var Y := MacGosterge.YAZI; draw_rect(Rect2(r.position, Vector2(r.size.x, 38 * k)), Color(.04, .046, .058, .94)); _yaz(g.f_kalin, r.position + Vector2(14, 27) * k, "TAKIM", 22 * k, Y); var y := r.position.y + 46 * k
	for o in oyn.d.kisi.filter(func(p): return p.tk == oyn.tk() and p.id != oyn.ben).slice(0, 7):
		var u := 66 * k; var c: Color = MacGosterge.RENK[mini(o.renk, MacGosterge.RENK.size() - 1)]; draw_rect(Rect2(r.position.x, y, r.size.x, u), Color(.05, .058, .072, .92)); draw_rect(Rect2(r.position.x, y, 4 * k, u), c); _yaz(g.f_orta, Vector2(r.position.x + 16 * k, y + 26 * k), (o.ad as String).substr(0, 17), 19 * k, c.lerp(Color.WHITE, .35)); _yaz(g.f_kalin, Vector2(r.position.x + 16 * k, y + 52 * k), para(int(o.para)), 20 * k, YESIL)
		var t: String = o.bir if o.bir else o.iki if o.iki else "bicak"; var i := g.silah_ikon(t)
		if i: var b := 25 * k if o.bir else 21 * k; var q := Vector2(b * i.get_width() / i.get_height(), b); draw_texture_rect(i, Rect2(Vector2(r.end.x - 12 * k - q.x, y + u - 10 * k - q.y), q), false, Color(Y, .85))
		y += u + 6 * k
func _bilgi(r: Rect2, k: float, V: Color) -> void:
	var Y := MacGosterge.YAZI; draw_rect(r, Color(.04, .046, .058, .94)); var p := r.position + Vector2(24, 0) * k
	if _ust == "":
		_yaz(g.f_orta, p + Vector2(0, 56) * k, "Sol tık satın alır, sağ tık bu tur aldığını geri verir.", 24 * k, Color(Y, .85)); _yaz(g.f_orta, p + Vector2(0, 92) * k, "Klavyeyle: önce sütunun, sonra kartın numarası. B kapatır. Silahını arkadaşına bırakmak için G.", 21 * k, Color(Y, .55)); return
	var s := _ust; var E: Dictionary = Ayar.v.ekip.get(s, Ayar.v.silah.get(s, {})); _yaz(g.f_kalin, p + Vector2(0, 48) * k, E.ad, 36 * k, Y); _yaz(g.f_orta, p + Vector2(0, 78) * k, E.get("acik", ""), 21 * k, Color(Y, .75)); var nd := neden(s); var not_ := ""
	if s in oyn.env.get("alis", []): not_ = "Sağ tık: geri ver"
	elif nd == "para": not_ = "%s eksik" % para(fiyat(s) - int(oyn.env.para))
	elif nd == "dolu": not_ = "Daha fazla taşıyamazsın"
	elif nd == "sende": not_ = "Zaten sende"
	if not_: _yaz(g.f_orta, p + Vector2(0, 108) * k, not_, 20 * k, MacGosterge.KIRMIZI if nd == "para" and not_.ends_with("eksik") else V.lerp(Color.WHITE, .2))
	if not E.has("rpm"): return
	var ist: float = E.get("sapD", E.sap)[0]; var B := [["Hasar", pow(minf(1, E.hasar * E.get("sacma", 1) / 120.0), .6), str(int(E.hasar)) + (" x %d" % E.sacma if E.has("sacma") else "")], ["Zırh delme", E.zirh, "%d%%" % roundi(E.zirh * 100)], ["Atış hızı", E.rpm / 900.0, "%d" % E.rpm], ["İsabet", clampf(1 - sqrt(ist / 45), .06, 1), ""], ["Hareket", clampf((E.hiz - 185) / 65.0, .06, 1), "%d" % E.hiz]]
	var x := r.position.x + 430 * k; var w := 176 * k
	for b in B: _yaz(g.f_orta, Vector2(x, r.position.y + 48 * k), b[0], 20 * k, Color(Y, .7)); _yaz(g.f_kalin, Vector2(x + w, r.position.y + 48 * k), b[2], 20 * k, Y, 1); draw_rect(Rect2(x, r.position.y + 58 * k, w, 7 * k), Color(1, 1, 1, .12)); draw_rect(Rect2(x, r.position.y + 58 * k, w * clampf(b[1], 0, 1), 7 * k), V); x += w + 26 * k
	_yaz(g.f_orta, Vector2(r.position.x + 430 * k, r.position.y + 100 * k), "Şarjör %d, yedek %d       Öldürme ödülü %s" % [E.sar, E.yed * (1 if E.has("tekTek") else E.sar), para(int(E.get("odul", 300)))], 20 * k, Color(Y, .6)); _yaz(g.f_orta, Vector2(x - 26 * k, r.position.y + 100 * k), {"tabanca": "Tabanca", "smg": "Hafif makineli", "pompali": "Pompalı tüfek", "tufek": "Tüfek", "nisanci": "Nişancı tüfeği"}.get(E.tur, ""), 20 * k, Color(Y, .6), 1)
