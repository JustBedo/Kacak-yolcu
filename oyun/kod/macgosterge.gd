class_name MacGosterge
extends Gosterge
# Maç göstergeleri: üst şerit (süre, skor, oyuncular), can, mermi, radar, ölüm listesi, iletiler, hasar yönü, takım arkadaşları, puan tablosu
const TK := {"A": Color("#ee7a2f"), "S": Color("#55a9e2"), "I": Color("#b9b6a8")}
const ZEMIN := Color(.035, .04, .05, .60)
const KIRMIZI := Color(.96, .27, .20)
static var RENK: Array = (Ayar.v.tkm as Array).map(func(q): return Color(q)) # takım içindeki oyuncu renkleri
var oyn: Oyun
var radar: Radar
var _ortu := ColorRect.new() # hasar ve az can kızarıklığı
var _ikon := {}
var _olay := [] # {m, t}
var _ileti := {} # {a, b, son, bas, r}
var _ip := {} # {x, son}
var _oldu := 0.0 # öldüğüm an: hasar tablosu 8 sn durur, sonra izlerken görüşü kapatmaz
var _hasar := [] # {yon, t, h}
var _yil := {} # turun yıldızı: {ad, tk, x, bas, son}
var _soz := [] # {ad, x, r, son}
var _kiz := 0.0
var _z := 0.0
var _perde := 0.0
var _k := 1.0
static func buyuk(s: String) -> String: return s.replace("i", "İ").replace("ı", "I").to_upper()
func _init(o: Oyuncu, m: Oyun) -> void:
	super(o); oyn = m; _ortu.set_anchors_preset(PRESET_FULL_RECT); _ortu.mouse_filter = MOUSE_FILTER_IGNORE; _ortu.show_behind_parent = true; var s := ShaderMaterial.new(); s.shader = load("res://golge/kizar.gdshader"); _ortu.material = s; add_child(_ortu); radar = Radar.new(self); add_child(radar); _giris_kur()
func ikon(a: String) -> Texture2D:
	if not _ikon.has(a): var y := "res://ikon/%s.svg" % a; _ikon[a] = load(y) if ResourceLoader.exists(y) else null
	return _ikon[a]
func silah_ikon(a: String) -> Texture2D:
	var k := "#" + a
	if not _ikon.has(k): var y := "res://doku/i_%s.png" % Ayar.MODEL.get(a, a); _ikon[k] = load(y) if ResourceLoader.exists(y) else null
	return _ikon[k]
# ---- dışarıdan gelenler ----
func mesaj(a: String, b: String, sure: float, r := YAZI) -> void: _ileti = {"a": a, "b": b, "bas": _z, "son": _z + sure, "r": r}
func yildiz(p: Dictionary, m: Dictionary) -> void: # turun yıldızı
	var x: String = {"cozuldu": "Bombayı çözdü", "patladi": "Bombayı kurdu"}.get(m.neden, "")
	if m.neden == "patladi" and m.enk > 1 or x == "": x = "%d öldürme" % m.enk if m.enk else "En çok puan"
	_yil = {"ad": "SEN" if p.id == oyn.ben else p.ad, "tk": p.tk, "x": x, "bas": _z + .5, "son": _z + 5}
func ac_perde() -> void: _perde = _z + .4 # sahneden oyuna dönüş: karanlıktan açılır
func ipucu_ver(x: String, sure: float) -> void: _ip = {"x": x, "son": _z + sure}
static var _yavas := false # uyarı oyun boyunca bir kez verilir
var _ks := 0 # sayılan kare
var _kz := 12.0 # sayımın başladığı an
func _hiz_bak() -> void: # oyun ağır kalıyorsa ne yapılacağını söyler
	if _yavas or _z < _kz: return
	_ks += 1
	if _z < _kz + 10: return
	var h := _ks / (_z - _kz); _ks = 0; _kz = _z
	if h > (float(OS.get_environment("HIZ")) if OS.has_environment("HIZ") else 42.0) or Ayarlar.d.kalite == 0 or Ayarlar.d.kare and Ayarlar.d.kare < 60 or not get_window().has_focus() or Sahne.denemede() and not OS.has_environment("HIZ"): return
	_yavas = true; ipucu_ver("Oyun yavaş çalışıyor. Esc'ye bas, Görüntü bölümünde kaliteyi bir basamak indir", 9)
func sohbet(ad: String, x: String, r: Color) -> void:
	_soz.append({"ad": ad, "x": x, "r": r, "son": _z + 9})
	if _soz.size() > 6: _soz.pop_front()
func hasar(h: float, yon: float) -> void: _hasar.append({"yon": yon, "t": 0.0, "h": h}); _kiz = minf(1, _kiz + h / 70)
func olay(m: Dictionary) -> void:
	_olay.append({"m": m, "k": oyn.satir.get(m.k, {}), "o": oyn.satir.get(m.o, {}), "y": oyn.satir.get(m.y, {}), "t": _z})
	if _olay.size() > 7: _olay.pop_front()
# ---- çizim yardımcıları (ölçüler 1080 satıra göre) ----
func kutu(x: float, y: float, g: float, u: float, r: Color) -> void: draw_rect(Rect2(x, y, g, u), r)
func resim(t: Texture2D, x: float, y: float, u: float, r: Color, hiza := 0.0) -> float: # u: yükseklik; dönen: genişlik
	if t == null: return 0.0
	var g := u * t.get_width() / t.get_height(); draw_texture_rect(t, Rect2(x - g * hiza, y, g, u), false, r); return g
func en(f: Font, s: String, b: int) -> float: return f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, b).x
func duz(f: Font, p: Vector2, s: String, b: int, r: Color, hiza := 0.0) -> void: draw_string(f, p - Vector2(en(f, s, b) * hiza, 0), s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, r)
static func kisa(ad: String) -> String: return buyuk(ad.trim_prefix("BOT ")).substr(0, 2)
func _process(dt: float) -> void:
	var z := oyn.izle
	if oy.canli: durbun_ciz(oy.durb, oy.sil, Vector2(oy.yaw, oy.pitch), oy.g.h, oy.g.cuk, oy.g.yer, oy.isi, dt)
	elif z.kim: durbun_ciz(z.durb, z.kim.sil, Vector2(z.kim.yaw, z.kim.pitch), z.kim.h, z.kim.cuk, z.kim.yerde, 0.0, dt)
	else: mercek.visible = false
	_z += dt
	if oy.canli: _oldu = _z
	_hiz_bak(); _kiz = maxf(0, _kiz - dt * 1.1); isaret = maxf(0, isaret - dt * 4)
	for h in _hasar: h.t += dt
	_hasar = _hasar.filter(func(h): return h.t < 1.1); _olay = _olay.filter(func(o): return _z - o.t < 7); _soz = _soz.filter(func(s): return _z < s.son)
	var c := float(oyn.env.get("can", 100)) if oy.canli else 100.0; var az := clampf((38 - c) / 38, 0, 1) * (.55 + .12 * sin(_z * 5)); (_ortu.material as ShaderMaterial).set_shader_parameter(&"guc", 0.0 if oyn.kursu and oyn.kursu.acik() else clampf(maxf(_kiz * .9, az), 0, 1)); _k = size.y / 1080.0; queue_redraw()
func _draw() -> void:
	if oyn.d.is_empty(): # konuğun haritası sahibininkinden önce açıldı
		if _z > .8: var g := 560 * _k; var u := size.y * .44; kutu(size.x / 2 - g / 2, u, g, 78 * _k, ZEMIN); duz(f_orta, Vector2(size.x / 2, u + 49 * _k), "Oda sahibinin haritası açılıyor", int(30 * _k), YAZI, .5)
		return
	var k := _k; var d := oyn.d; var biten: bool = d.faz == "bitti"
	if oyn.kursu and oyn.kursu.acik():
		if oyn.kursu.bitti(): _tablo(k)
		else: _kursu(k)
		_sohbet(k); return
	if not oyn.magaza.visible: _dostlar(k); _isaretler(k); _nisan(k)
	_yonler(k); _ust(k); _olaylar(k)
	if oy.canli: _can(k); _silahlar(k)
	elif not biten: _izleme(k)
	if not oyn.magaza.visible: _iletiler(k)
	if _yil and _z > _yil.bas and _z < _yil.son and not oyn.magaza.visible: _yildizi(k)
	if oyn.dokum and not biten and (not oy.canli and _z < _oldu + 8 or d.faz == "son") and not Input.is_action_pressed("skor"): _dokum(k)
	_is(k); _sohbet(k); _oda(k)
	if fps_goster: yazi(f_orta, Vector2(size.x - 14 * k, size.y - 10 * k), "%d kare/sn" % Engine.get_frames_per_second(), int(17 * k), Color(YAZI, .55), 2)
	if Input.is_action_pressed("skor") and oy.girdi or biten and oyn.kursu == null: _tablo(k)
	_karart(maxf((_perde - _z) / .3, 1 - (oyn.kursu.bas - oyn.kursu.gecen) / .25 if oyn.kursu else 0.0))
func _karart(a: float) -> void: if a > 0: draw_rect(Rect2(Vector2.ZERO, size), Color(0, 0, 0, minf(1, a)))
# ---- nişangâh ve hasar yönü ----
func _nisan(k: float) -> void:
	var c := (size / 2).round(); var s := Ayar.silah(oy.sil) if oy.canli and oy.sil else {}
	if oy.canli or oyn.izle.kim:
		var sp := Ayar.sapma(s, oy.g.cuk, oy.g.yer, Vector2(oy.g.h.x, oy.g.h.z).length() / (s.hiz * Ayar.U), false, oy.isi) * 1000 if s.has("sap") else 0.0
		if Ayar.nisanli(s if oy.canli else Ayar.silah(oyn.izle.kim.sil), oy.durb if oy.canli else oyn.izle.durb): Nisangah.ciz(self, c, k, Ayarlar.d.nis, clampf((sp - 4) * .16, 0, 26))
	if isaret > 0:
		for v: Vector2 in [Vector2(1, 1), Vector2(-1, 1), Vector2(1, -1), Vector2(-1, -1)]: draw_line(c + v * 7 * k, c + v * 14 * k, Color(KIRMIZI if isaret_kafa else Color.WHITE, isaret), 2.2 * k, true)
func _yonler(k: float) -> void: # vuranın yönü: nişangâh çevresinde kızıl yay
	var c := size / 2; var by: float = oy.yaw if oy.canli else oyn.izle.rotation.y
	for h in _hasar:
		var a: float = -angle_difference(by, h.yon) - PI / 2; var g := .20 + minf(.35, h.h / 180); var r0 := 150 * k; var al: float = 1 - smoothstep(.35, 1.1, h.t); var P := PackedVector2Array(); var C := PackedColorArray(); var n := 14
		for i in n + 1: var t := a - g + 2 * g * i / n; P.append(c + Vector2.from_angle(t) * r0); C.append(Color(KIRMIZI, al * .85 * sin(PI * i / n)))
		for i in range(n, -1, -1): var t := a - g + 2 * g * i / n; P.append(c + Vector2.from_angle(t) * (r0 + (26 + h.h * .16) * k * sin(PI * i / n) + 2)); C.append(Color(KIRMIZI, 0))
		draw_polygon(P, C)
# ---- sohbet ve oda ----
var giris := LineEdit.new()
var _takima := false
func _giris_kur() -> void:
	giris.visible = false; giris.max_length = 100; giris.add_theme_font_override("font", f_orta); var s := StyleBoxFlat.new(); s.bg_color = Color(.03, .035, .045, .88); s.set_content_margin_all(8); s.border_width_left = 3; s.border_color = Menu.TURUNCU; giris.add_theme_stylebox_override("normal", s); giris.add_theme_stylebox_override("focus", StyleBoxEmpty.new()); add_child(giris)
	giris.text_submitted.connect(func(x): var y: String = x.strip_edges(); if y: oyn.gonder({"t": "soh", "x": y, "tk": _takima}); yaz_kapat()); giris.focus_exited.connect(yaz_kapat)
func yaz_ac(takima: bool) -> void:
	if giris.visible: return
	_takima = takima; giris.text = ""; giris.placeholder_text = "Takımına yaz" if takima else "Herkese yaz"; giris.add_theme_font_size_override("font_size", int(21 * _k)); giris.position = Vector2(22 * _k, size.y - 146 * _k); giris.size = Vector2(520, 40) * _k; giris.visible = true; oy.girdi = false; giris.grab_focus()
func yaz_kapat() -> void:
	if not giris.visible: return
	giris.visible = false; giris.release_focus(); oy.girdi = not oyn.menu.visible
func _sohbet(k: float) -> void:
	var i := 0; var x := 26 * k; var y := size.y - (150 if not giris.visible else 192) * k
	for s in _soz: var al := clampf((s.son - _z) * 1.5, 0, 1); yazi(f_orta, Vector2(x, y - 26 * (_soz.size() - 1 - i) * k), (s.ad + ": " if s.ad else "") + s.x, int(20 * k), Color(s.r, al)); i += 1
func _oda(k: float) -> void:
	if oyn.ag == null: return
	var kod: String = oyn.oda_kodu(); var faz: String = oyn.d.faz
	if faz == "bekle":
		var c := Vector2(size.x / 2, 92 * k); kutu(c.x - 270 * k, c.y, 540 * k, 158 * k, Color(.03, .035, .045, .80)); kutu(c.x - 270 * k, c.y, 540 * k, 3 * k, Menu.TURUNCU); duz(f_kalin, c + Vector2(0, 36 * k), "ARKADAŞINI BEKLİYORSUN", int(27 * k), YAZI, .5)
		duz(f_kalin, c + Vector2(0, 104 * k), kod if kod else "Kod alınıyor", int((68 if kod else 34) * k), Menu.TURUNCU, .5); duz(f_orta, c + Vector2(0, 139 * k), "Ana menüde KODLA GİR'e basıp bu kodu yazsın" if kod else "Beklerken haritada gezip atış yapabilirsin", int(20 * k), Color(YAZI, .75), .5)
	var y := 330 * k # konuşanlar: radarın altında, sırayla
	for no in oyn.sesli.konusanlar():
		var q: Dictionary = oyn.satir.get(no, {}); if q.is_empty(): continue
		var r: Color = RENK[mini(q.renk, RENK.size() - 1)] if q.tk == oyn.tk() else TK[q.tk]; var g: float = oyn.sesli.konusan[no].guc; var u := en(f_orta, q.ad, int(23 * k)); kutu(20 * k, y, u + 66 * k, 36 * k, ZEMIN); kutu(20 * k, y, 4 * k, 36 * k, r); kutu(20 * k, y + 33 * k, (u + 66 * k) * g, 3 * k, r)
		resim(ikon("ses"), 32 * k, y + 5 * k, 25 * k, Color(YAZI, .55 + .45 * g)); duz(f_orta, Vector2(66 * k, y + 26 * k), q.ad, int(23 * k), YAZI); y += 42 * k
	if oyn.sesli.basili and oyn.sesli.mikrofon_yok: yazi(f_orta, Vector2(26 * k, y + 24 * k), "Mikrofondan ses gelmiyor", int(21 * k), KIRMIZI)
	if kod and faz != "bekle" and (faz == "don" or Input.is_action_pressed("skor")): yazi(f_orta, Vector2(26 * k, 300 * k), "Oda kodu: " + kod, int(21 * k), Color(YAZI, .85))
# ---- takım arkadaşları: başlarının üstünde renkli işaret, yakında ve nişanın üstünde ad ----
func _dostlar(k: float) -> void:
	var K := oyn.kam(); var c := size / 2; var don: bool = oyn.d.faz == "don"
	if oyn.d.faz == "bitti": return
	var L := []; var yazilan: Array[Rect2] = []
	for o: Oteki in oyn.dostlar():
		if o.canli and o.visible and oyn.izle.kim != o and not K.is_position_behind(o.bas): L.append([K.unproject_position(o.bas - Vector3(0, .13 * clampf(1 - (K.global_position.distance_to(o.y) - 1.5) / 5, 0, 1), 0)), o]) # yakındakinin adı başına yaklaşır
	L.sort_custom(func(a, b): return a[0].distance_squared_to(c) < b[0].distance_squared_to(c))
	for q in L:
		var o: Oteki = q[1]; var p: Vector2 = q[0]; var u := K.global_position.distance_to(o.y); var r: Color = RENK[mini(o.b.renk, RENK.size() - 1)]
		if p.x < -50 or p.y < -50 or p.x > size.x + 50 or p.y > size.y + 50: continue
		var gor := oyn.w.gorur(K.global_position, o.y + Vector3(0, 1.5, 0)); var al := .95 if gor else .55; var b := clampf(150 / maxf(u, 4), 6, 11) * k; var P := PackedVector2Array([p + Vector2(-b, -b * 1.15), p + Vector2(b, -b * 1.15), p])
		draw_colored_polygon(PackedVector2Array([P[0] + Vector2(-2, -1.5) * k, P[1] + Vector2(2, -1.5) * k, P[2] + Vector2(0, 3) * k]), Color(0, 0, 0, .5 * al)); draw_colored_polygon(P, Color(r, al))
		if o.b.c4: resim(ikon("bomba"), p.x + b + 5 * k, p.y - b * 1.15 - 4 * k, 17 * k, Color(TK.A, al))
		if don or gor and u < 16 or q == L[0] and p.distance_to(c) < 90 * k:
			var g := en(f_orta, o.b.ad, int(18 * k)) + 10 * k; var kt := Rect2(p.x - g / 2, p.y - b * 1.15 - 24 * k, g, 22 * k)
			if not yazilan.any(func(z): return z.intersects(kt)): yazilan.append(kt); yazi(f_orta, p - Vector2(0, b * 1.15 + 7 * k), o.b.ad, int(18 * k), Color(r, al), 1)
# ---- takımın işaretleri: iğnenin ucu işaretlenen yerdedir, ekran dışındaysa kenarda okla gösterilir ----
func _isaretler(k: float) -> void:
	var K := oyn.kam(); var n := oyn.an(); var c := size / 2; var kenar: Array[Vector2] = []
	for i in oyn.isaretler.keys():
		var q: Dictionary = oyn.isaretler[i]; var p: Dictionary = oyn.satir.get(i, {})
		if n > q.son or p.is_empty(): oyn.isaretler.erase(i); continue
		var yas: float = maxf(0, n - q.bas); var al := clampf((q.son - n) * 1.6, 0, 1); var r: Color = KIRMIZI if q.k else RENK[mini(p.renk, RENK.size() - 1)]; var yr := K.global_transform.affine_inverse() * (q.y as Vector3)
		var v := K.unproject_position(q.y) - c if yr.z < -.05 else Vector2(yr.x, -yr.y).normalized() * size.length(); var s := size / 2 - Vector2(120, 150) * k; var tas := maxf(absf(v.x) / s.x, absf(v.y) / s.y)
		if tas > 1: # kenardaki işaretler üst üste binmez
			var yatay := absf(v.x) / s.x > absf(v.y) / s.y; v /= tas
			while kenar.any(func(z): return z.distance_to(v) < 62 * k): v += Vector2(0, 64 * k) if yatay else Vector2(96 * k, 0)
			kenar.append(v)
		var b := 17 * k * (1 + .9 * exp(-yas * 9)); var e := c + v; var m := e if tas > 1 else e - Vector2(0, b * 1.75)
		if tas <= 1 and m.distance_to(c) < 80 * k and oy.canli and yas > 1: al *= .40
		var on := v.normalized() if tas > 1 else Vector2(0, 1); var yan := Vector2(-on.y, on.x); var P := PackedVector2Array([m + on * b * 1.72, m + on * b * .72 + yan * b * .66, m + on * b * .72 - yan * b * .66])
		if yas < .6: draw_arc(m, b * (1 + yas * 3), 0, TAU, 36, Color(r, (1 - yas / .6) * al), 2.5 * k, true)
		draw_circle(m, b + 1.6 * k, Color(0, 0, 0, .55 * al), true, -1, true); draw_colored_polygon(P, Color(r, al)); draw_circle(m, b, Color(.05, .055, .065, .82 * al), true, -1, true); draw_arc(m, b, 0, TAU, 36, Color(r, al), 3 * k, true)
		if q.k: duz(f_kalin, m + Vector2(0, b * .56), "!", int(b * 1.6), Color(r, al), .5)
		elif q.s == "c4": resim(ikon("bomba"), m.x, m.y - b * .62, b * 1.24, Color(TK.A, al), .5)
		else: draw_circle(m, b * .30, Color(r, al), true, -1, true)
		var ust := m.y - b - 7 * k; var yazi_: String = "%d m" % roundi(K.global_position.distance_to(q.y))
		if yas < 2.5 or e.distance_to(c) < 130 * k: yazi_ = ("SEN" if i == oyn.ben else p.ad) + "  " + yazi_
		yazi(f_orta, Vector2(m.x, ust), yazi_, int(18 * k), Color(r.lerp(Color.WHITE, .3), al), 1)
		if q.s and q.s != "c4": resim(silah_ikon(q.s), m.x, ust - 44 * k, 24 * k, Color(YAZI, al), .5)
# ---- üst şerit ----
func _ust(k: float) -> void:
	var d := oyn.d; var biz := oyn.tk(); var on := "S" if biz == "A" else "A"; var x := size.x / 2; var y := 14 * k; var kal := maxf(0, d.son - oyn.an()); var u := 60 * k; var g := 128 * k; var kurulu: bool = d.faz == "kurulu"
	kutu(x - g / 2, y, g, u, ZEMIN)
	if kurulu: var a := .55 + .45 * absf(sin(_z * PI * clampf(1 + (40 - kal) / 9, 1, 5))); resim(ikon("bomba"), x, y + 9 * k, 42 * k, Color(KIRMIZI, a), .5)
	elif d.faz == "bekle": duz(f_orta, Vector2(x, y + 38 * k), "BEKLENİYOR", int(22 * k), YAZI, .5)
	else: var s := ceili(kal); duz(f_kalin, Vector2(x, y + 42 * k), "%d:%02d" % [s / 60, s % 60], int(44 * k), KIRMIZI if d.faz == "oyun" and s <= 10 else Color(1, .82, .45) if d.faz == "don" else YAZI, .5); duz(f_orta, Vector2(x, y + 55 * k), "HAZIRLIK" if d.faz == "don" else "%d. TUR" % d.tur, int(13 * k), Color(YAZI, .6), .5)
	for q in [[biz, -1], [on, 1]]:
		var t: String = q[0]; var yon: int = q[1]; var sx := x + yon * (g / 2 + 32 * k + 3 * k); kutu(sx - 32 * k, y, 64 * k, u, ZEMIN); kutu(sx - 32 * k, y + u - 4 * k, 64 * k, 4 * k, TK[t]); duz(f_kalin, Vector2(sx, y + 43 * k), str(int(d.skor[t])), int(46 * k), TK[t].lerp(Color.WHITE, .25), .5)
		var L: Array = d.kisi.filter(func(p): return p.tk == t); L.sort_custom(func(a, b): return a.renk < b.renk); var i := 0
		for p in L:
			var b := 46 * k; var px := sx + yon * (32 * k + 6 * k + b / 2 + i * (b + 5 * k)) - b / 2; var r: Color = RENK[mini(p.renk, RENK.size() - 1)] if t == biz else TK[t]; i += 1
			kutu(px, y, b, b, ZEMIN if p.canli else Color(.03, .03, .035, .42))
			if p.canli: kutu(px, y, b, b, Color(r, .16)); duz(f_kalin, Vector2(px + b / 2, y + 32 * k), kisa(p.ad) if p.id != oyn.ben else "SEN", int((25 if p.id != oyn.ben else 21) * k), r.lerp(Color.WHITE, .35), .5)
			else: resim(ikon("olu"), px + b / 2, y + 12 * k, 22 * k, Color(YAZI, .28), .5)
			if t == biz and p.canli: kutu(px, y + b + 3 * k, b, 5 * k, Color(0, 0, 0, .45)); kutu(px, y + b + 3 * k, b * p.can / 100.0, 5 * k, r if p.can > 25 else KIRMIZI)
			if t == biz and p.canli and p.c4: resim(ikon("bomba"), px + b / 2, y + b + 12 * k, 17 * k, TK.A, .5)
			if p.canli: kutu(px, y, b, 2 * k, r)
# ---- ölüm listesi ----
func _olaylar(k: float) -> void:
	var y := 20 * k; var b := int(21 * k)
	for o in _olay:
		var m: Dictionary = o.m; var al := clampf(minf((o.t + 7 - _z) * 2, (_z - o.t) * 8), 0, 1); var P := []; var ben: bool = m.k == oyn.ben or m.o == oyn.ben or m.y == oyn.ben
		if o.k and m.k != m.o: P.append([o.k.ad, TK[o.k.tk]])
		if o.y: P.append(["+ " + o.y.ad, TK[o.y.tk]])
		var t := silah_ikon(m.s); P.append([t if t else ikon("bomba" if m.s == "c4" else "olu"), YAZI])
		if m.hs: P.append([ikon("kafa"), YAZI])
		if m.del: P.append([ikon("delme"), YAZI])
		if o.o: P.append([o.o.ad, TK[o.o.tk]])
		var g := 20 * k
		for q in P: g += (en(f_orta, q[0], b) if q[0] is String else 22 * k * q[0].get_width() / q[0].get_height()) + 9 * k
		var x := size.x - 20 * k - g; kutu(x, y, g, 33 * k, Color(ZEMIN, .66 * al))
		if ben: draw_rect(Rect2(x, y, g, 33 * k), Color(KIRMIZI, .9 * al), false, 2 * k)
		x += 14 * k
		for q in P:
			if q[0] is String: duz(f_orta, Vector2(x, y + 24 * k), q[0], b, Color(q[1].lerp(Color.WHITE, .22), al)); x += en(f_orta, q[0], b) + 9 * k
			else: x += resim(q[0], x, y + 5.5 * k, 22 * k, Color(q[1], al)) + 9 * k
		y += 38 * k
# ---- can, silah ----
func _can(k: float) -> void:
	var e := oyn.env; var can := int(e.get("can", 0)); var zirh := int(e.get("zirh", 0)); var y := size.y - 30 * k; var x := 32 * k; kutu(x - 10 * k, y - 56 * k, 372 * k, 66 * k, ZEMIN); var r := YAZI if can > 25 else KIRMIZI
	resim(ikon("can"), x + 2 * k, y - 37 * k, 27 * k, r); duz(f_kalin, Vector2(x + 40 * k, y - 8 * k), str(can), int(50 * k), r); kutu(x + 110 * k, y - 22 * k, 62 * k, 6 * k, Color(1, 1, 1, .16)); kutu(x + 110 * k, y - 22 * k, .62 * k * can, 6 * k, r)
	resim(ikon("kask" if e.get("kask") else "zirh"), x + 190 * k, y - 38 * k, 29 * k, Color(YAZI, .95 if zirh else .35)); duz(f_kalin, Vector2(x + 228 * k, y - 8 * k), str(zirh), int(50 * k), Color(YAZI, 1.0 if zirh else .45)); kutu(x + 296 * k, y - 22 * k, 56 * k, 6 * k, Color(1, 1, 1, .16)); kutu(x + 296 * k, y - 22 * k, .56 * k * zirh, 6 * k, YAZI)
	if e.get("kit"): resim(ikon("kit"), x + 372 * k, y - 42 * k, 32 * k, TK.S)
	if oyn.mac == null or oyn.mac.tum_silah.is_empty(): var pr := Magaza.para(int(e.get("para", 0))); kutu(x - 10 * k, y - 104 * k, en(f_kalin, pr, int(32 * k)) + 22 * k, 42 * k, ZEMIN); duz(f_kalin, Vector2(x + k, y - 72 * k), pr, int(32 * k), Color(.66, .94, .52))
func _silahlar(k: float) -> void:
	var y := size.y - 30 * k; var sx := size.x - 32 * k; var e = oy.mer(); var s := Ayar.silah(oy.sil) if oy.sil else {}
	if e:
		var yed := str(int(e.y * s.sar)) if not s.has("tekTek") else str(e.y); var g := en(f_orta, "/ " + yed, int(30 * k)); kutu(sx - 206 * k, y - 56 * k, 216 * k, 66 * k, ZEMIN); duz(f_kalin, Vector2(sx - 4 * k - g - 12 * k, y - 8 * k), str(e.m), int(54 * k), YAZI if e.m > s.sar * .2 else KIRMIZI, 1); duz(f_orta, Vector2(sx - 4 * k - g, y - 8 * k), "/ " + yed, int(30 * k), Color(YAZI, .7)); if oy.uclu.get(oy.sil): duz(f_orta, Vector2(sx - 200 * k, y - 10 * k), "ÜÇLÜ", int(18 * k), Color(1, .86, .62, .9))
	var L := [] # yuvalar: [tuş, ad, seçili]
	for q in [["1", oy.bir], ["2", oy.iki]]: if q[1]: L.append([q[0], q[1].s])
	L.append(["3", "bicak"]); for a in Ayar.v.eller: if oy.el.get(a, 0) > 0: L.append(["4", a])
	if oyn.env.get("c4"): L.append(["5", "c4"])
	y -= 78 * k; var yuk := 2 * k # listenin arkası: parlak zeminde de okunsun
	for q in L: yuk += ((34.0 if q[1] == oy.sil else 26.0) * (.8 if q[1] == "bicak" else 1.0) + 13) * k
	var ko := [Vector2(sx - 250 * k, y - yuk), Vector2(sx + 10 * k, y - yuk), Vector2(sx + 10 * k, y + 9 * k), Vector2(sx - 250 * k, y + 9 * k)]; draw_polygon(PackedVector2Array(ko), PackedColorArray([Color(ZEMIN, 0), ZEMIN, ZEMIN, Color(ZEMIN, 0)]))
	for i in range(L.size() - 1, -1, -1):
		var sec: bool = L[i][1] == oy.sil; var r := Color(YAZI, 1.0 if sec else .42); var t := silah_ikon(L[i][1]) if L[i][1] != "c4" else ikon("bomba"); var u := (34.0 if sec else 26.0) * k
		if L[i][1] == "bicak": u *= .8
		yazi(f_orta, Vector2(sx - 2 * k, y - 2 * k), L[i][0], int(15 * k), Color(r, r.a * .8), 2)
		if t:
			for q in [Vector2(-1.5, 0), Vector2(1.5, 0), Vector2(0, 1.5)]: resim(t, sx - 22 * k + q.x * k, y - u + q.y * k, u, Color(0, 0, 0, .34 * r.a), 1) # parlak zeminde de seçilsin
			resim(t, sx - 22 * k, y - u, u, r if L[i][1] != "c4" else Color(TK.A, r.a), 1)
		if sec: yazi(f_orta, Vector2(sx - 30 * k - u * (t.get_width() / float(t.get_height()) if t else 0.0), y - 4 * k), Ayar.silah(L[i][1]).ad, int(19 * k), Color(YAZI, .92), 2)
		y -= u + 13 * k
# ---- izleme ----
func _izleme(k: float) -> void:
	var z := oyn.izle; var x := size.x / 2; var y := size.y - 150 * k
	if z.kim:
		var b: Dictionary = z.kim.b; var r: Color = RENK[mini(b.renk, RENK.size() - 1)]; var g := maxf(330 * k, en(f_kalin, b.ad, int(32 * k)) + 190 * k); kutu(x - g / 2, y, g, 58 * k, ZEMIN); kutu(x - g / 2, y, 4 * k, 58 * k, r); resim(ikon("goz"), x - g / 2 + 18 * k, y + 15 * k, 28 * k, Color(YAZI, .75)); duz(f_kalin, Vector2(x - g / 2 + 60 * k, y + 40 * k), b.ad, int(32 * k), r.lerp(Color.WHITE, .25)); duz(f_kalin, Vector2(x + g / 2 - 18 * k, y + 40 * k), str(int(b.can)), int(32 * k), YAZI if b.can > 25 else KIRMIZI, 1); resim(ikon("can"), x + g / 2 - 92 * k, y + 19 * k, 20 * k, Color(YAZI, .75)); duz(f_orta, Vector2(x, y + 80 * k), "Fareye tıkla: sonraki arkadaşın", int(18 * k), Color(YAZI, .6), .5)
	elif oyn.olduren:
		var o := oyn.olduren
		if o.has("ad"): var a: String = "%s seni %s ile indirdi%s" % [o.ad, Ayar.silah(o.s).ad, ", kafadan" if o.hs else ""]; yazi(f_kalin, Vector2(x, y + 20 * k), a, int(34 * k), TK[o.tk].lerp(Color.WHITE, .3), 1); yazi(f_orta, Vector2(x, y + 52 * k), "Kalan canı %d" % ceili(o.can), int(24 * k), Color(YAZI, .85), 1)
		else: yazi(f_kalin, Vector2(x, y + 20 * k), "Bomba patlamasında kaldın" if o.s == "c4" else "Düştün", int(34 * k), YAZI, 1)
# ---- iletiler ----
func _iletiler(k: float) -> void:
	var x := size.x / 2
	if _ileti and _z < _ileti.son:
		var al := clampf(minf((_ileti.son - _z) * 2, (_z - _ileti.bas) * 6), 0, 1); var y := size.y * .215; var g := maxf(en(f_kalin, _ileti.a, int(58 * k)), en(f_orta, _ileti.b, int(25 * k))) + 90 * k; var P := PackedVector2Array(); var C := PackedColorArray()
		for q in [[-1.0, 0.0], [-.6, .62], [.6, .62], [1.0, 0.0]]: P.append(Vector2(x + g * .75 * q[0], y - 60 * k)); C.append(Color(.02, .025, .03, q[1] * al))
		for q in [[1.0, 0.0], [.6, .62], [-.6, .62], [-1.0, 0.0]]: P.append(Vector2(x + g * .75 * q[0], y + (50 if _ileti.b else 18) * k)); C.append(Color(.02, .025, .03, q[1] * al))
		for i in 3: draw_polygon([P[i], P[i + 1], P[6 - i], P[7 - i]], [C[i], C[i + 1], C[6 - i], C[7 - i]])
		duz(f_kalin, Vector2(x, y), _ileti.a, int(58 * k), Color(_ileti.r.lerp(Color.WHITE, .15), al), .5); if _ileti.b: duz(f_orta, Vector2(x, y + 36 * k), _ileti.b, int(25 * k), Color(YAZI, .9 * al), .5)
	var ip: String = _ip.x if _ip and _z < _ip.son else ""
	if oy.canli and oyn.kul == "":
		match oyn.bolge():
			"kur": ip = "Bombayı kurmak için E'yi basılı tut"
			"coz": ip = "Bombayı çözmek için E'yi basılı tut"
			_: if oyn.yakin: ip = "E: %s" % Ayar.silah(oyn.yakin.s).ad
	if ip == "" and oyn.d.faz == "don" and not oyn.magaza.visible and Magaza.acik(oyn): ip = "B: Satın al"
	if ip: var g := en(f_orta, ip, int(25 * k)) + 44 * k; kutu(x - g / 2, size.y * .735, g, 42 * k, ZEMIN); duz(f_orta, Vector2(x, size.y * .735 + 29 * k), ip, int(25 * k), YAZI, .5)
# kadro sahnesi: üstte takım, oyuncuların altında ad ve başarı
func _kursu(k: float) -> void:
	var q := oyn.kursu; var tan := q.tanitim(); var t := q.gecen - q.bas; var kal := q.sure - q.gecen; var a := clampf(minf(t * 2.2, 9.0 if tan else kal * 3), 0, 1); var x := size.x / 2; var r: Color = TK[q.tk]; var kr := Color(.01, .012, .018); var y0 := size.y - 330 * k
	draw_polygon([Vector2.ZERO, Vector2(size.x, 0), Vector2(size.x, 250 * k), Vector2(0, 250 * k)], [Color(kr, .80 * a), Color(kr, .80 * a), Color(kr, 0), Color(kr, 0)]); draw_polygon([Vector2(0, y0), Vector2(size.x, y0), size, Vector2(0, size.y)], [Color(kr, 0), Color(kr, 0), Color(kr, .86 * a), Color(kr, .86 * a)])
	duz(f_orta, Vector2(x, 62 * k), "TAKIMIN" if tan else "MAÇI KAZANAN", int(26 * k), Color(YAZI, .75 * a), .5); duz(f_kalin, Vector2(x, 134 * k), buyuk(Ayar.v.takim[q.tk]), int(84 * k), Color(r.lerp(Color.WHITE, .12), a), .5)
	if tan: duz(f_orta, Vector2(x, 176 * k), "Bombayı A ya da B alanına kurun" if q.tk == "A" else "Bomba alanlarını koruyun", int(28 * k), Color(YAZI, .9 * a), .5); duz(f_orta, Vector2(size.x - 36 * k, size.y - 34 * k), "Geçmek için boşluk tuşu", int(21 * k), Color(YAZI, .55 * a), 1)
	else: duz(f_kalin, Vector2(x, 184 * k), "%d : %d" % [oyn.d.skor[q.tk], oyn.d.skor["S" if q.tk == "A" else "A"]], int(40 * k), Color(YAZI, a), .5)
	for i in q.L.size():
		var p: Dictionary = q.L[i]; var u := clampf((t - (.35 if tan else .7) - i * (.14 if tan else .28)) * 3, 0, 1); var al := a * u; var ad: String = "SEN" if p.i == oyn.ben else p.ad; var uz := (92.0 if p.b else 70.0 if p.n else 46.0) * k; var e := q.kam.unproject_position(q.kisi[i].position + Vector3(0, -.05, 0)); var y := minf(e.y + 22 * k, size.y - uz - 74 * k) + (1 - u) * 26 * k
		var g := maxf(190 * k, maxf(en(f_kalin, ad, int(27 * k)), en(f_orta, p.n, int(20 * k))) + 34 * k); var on := Color(1, .80, .28) if i == 0 and not tan else r.lerp(Color.WHITE, .25); var s := y + 31 * k
		kutu(e.x - g / 2, y, g, uz, Color(.03, .035, .045, .84 * al)); kutu(e.x - g / 2, y, g, 4 * k, Color(RENK[mini(p.renk, RENK.size() - 1)] if tan else on, al))
		if p.b: duz(f_kalin, Vector2(e.x, s - 3 * k), p.b, int(20 * k), Color(on, al), .5); s += 26 * k
		duz(f_kalin, Vector2(e.x, s), ad, int(27 * k), Color(YAZI, al), .5)
		if p.n: duz(f_orta, Vector2(e.x, s + 25 * k), p.n, int(20 * k), Color(YAZI, .7 * al), .5)
	_karart(maxf(1 - t / .35, 1 - kal / .2 if tan else 0.0))
# turu kazandıran oyuncunun kartı, büyük yazının altında
func _yildizi(k: float) -> void:
	var a := clampf(minf((_yil.son - _z) * 2, (_z - _yil.bas) * 4), 0, 1); var g := maxf(420 * k, en(f_kalin, _yil.ad, int(34 * k)) + en(f_orta, _yil.x, int(23 * k)) + 150 * k); var u := 68 * k; var x := size.x / 2 - g / 2 + (1 - a) * 30 * k; var y := size.y * .215 + 72 * k; var r: Color = TK[_yil.tk]
	kutu(x, y, g, u, Color(.03, .035, .045, .86 * a)); kutu(x, y, 5 * k, u, Color(r, a)); var c := Vector2(x + 42 * k, y + u / 2); var P := PackedVector2Array(); var d: float = (_z - _yil.bas) * .5
	for i in 10: P.append(c + Vector2.from_angle(TAU * i / 10 - PI / 2 + .25 * sin(d * 3) * exp(-d * 2)) * (22.0 if i % 2 == 0 else 9.4) * k)
	draw_colored_polygon(P, Color(1, .80, .28, a)); duz(f_orta, Vector2(x + 78 * k, y + 24 * k), "TURUN YILDIZI", int(17 * k), Color(1, .80, .28, .9 * a)); duz(f_kalin, Vector2(x + 78 * k, y + 56 * k), _yil.ad, int(34 * k), Color(r.lerp(Color.WHITE, .45), a)); duz(f_orta, Vector2(x + g - 20 * k, y + 54 * k), _yil.x, int(23 * k), Color(YAZI, .85 * a), 1)
# ölünce ve tur sonunda: kime ne kadar vurdun, kimden ne yedin
func _dokum(k: float) -> void:
	var L: Array = oyn.dokum.keys().filter(func(i): return oyn.satir.has(i)); L.sort_custom(func(a, b): return oyn.dokum[a][0] + oyn.dokum[a][2] > oyn.dokum[b][0] + oyn.dokum[b][2]); L = L.slice(0, 5)
	if L.is_empty(): return
	var g := 400 * k; var S := 34 * k; var x := size.x - 20 * k - g; var y := size.y * .40; kutu(x, y, g, 40 * k + L.size() * S + 6 * k, Color(.03, .035, .045, .74)); kutu(x, y, g, 3 * k, Menu.TURUNCU); duz(f_kalin, Vector2(x + 16 * k, y + 29 * k), "HASAR", int(22 * k), YAZI)
	for q in [["Verdiğin", .66], ["Aldığın", .88]]: duz(f_orta, Vector2(x + g * q[1], y + 28 * k), q[0], int(18 * k), Color(YAZI, .6), .5)
	y += 40 * k
	for i in L:
		var p: Dictionary = oyn.satir[i]; var q: Array = oyn.dokum[i]; var ol: bool = not p.canli; duz(f_orta, Vector2(x + 16 * k, y + 24 * k), p.ad, int(21 * k), Color((TK[p.tk] as Color).lerp(Color.WHITE, .3), .55 if ol else 1.0))
		if ol: resim(ikon("olu"), x + 24 * k + en(f_orta, p.ad, int(21 * k)), y + 8 * k, 17 * k, Color(YAZI, .5))
		for j in 2:
			var v: Array = [q[j * 2], q[j * 2 + 1]]; var m := Vector2(x + g * [.66, .88][j], y + 24 * k)
			if v[1] == 0: duz(f_orta, m, "0", int(21 * k), Color(YAZI, .3), .5)
			else: duz(f_kalin, m, "%d" % roundi(v[0]), int(23 * k), YAZI if j == 0 else Color(1, .55, .45), .5); duz(f_orta, m + Vector2(17 * k, 0), "x%d" % v[1], int(16 * k), Color(YAZI, .5))
		y += S
# bomba kurma ve çözme çubuğu: yapan ya da onu izleyen görür
func _is(k: float) -> void:
	var c: Dictionary = oyn.d.c4
	if not c.d in ["kur", "coz"] or c.kim != (oyn.ben if oy.canli else oyn.izle.kim.id if oyn.izle.kim else -1): return
	var x := size.x / 2; var y := size.y * .37; var g := 340 * k; var o := clampf((oyn.an() - c.bas) / c.sure, 0, 1); kutu(x - g / 2 - 14 * k, y - 40 * k, g + 28 * k, 66 * k, ZEMIN); duz(f_orta, Vector2(x - g / 2, y - 12 * k), "Bomba kuruluyor" if c.d == "kur" else "Bomba çözülüyor" + (" (kit)" if c.sure < 6 else ""), int(23 * k), YAZI); duz(f_orta, Vector2(x + g / 2, y - 12 * k), "%.1f" % (c.sure * (1 - o)), int(23 * k), Color(YAZI, .8), 1); kutu(x - g / 2, y, g, 10 * k, Color(1, 1, 1, .16)); kutu(x - g / 2, y, g * o, 10 * k, TK.A if c.d == "kur" else TK.S)
# ---- puan tablosu ----
func _tablo(k: float) -> void:
	var d := oyn.d; var g := 1120 * k; var x := (size.x - g) / 2; var S := 38 * k; var L := {}
	for t in ["A", "S"]: L[t] = d.kisi.filter(func(p): return p.tk == t); L[t].sort_custom(func(a, b): return a.puan > b.puan or a.puan == b.puan and a.k > b.k)
	var u: float = (L.A.size() + L.S.size()) * S + 196 * k; var y := maxf(90 * k, (size.y - u) / 2); kutu(x, y, g, u, Color(.03, .035, .045, .90)); duz(f_kalin, Vector2(x + 28 * k, y + 46 * k), Haritalar.HEPSI[Harita.ad].buyuk, int(34 * k), YAZI); duz(f_orta, Vector2(x + 150 * k, y + 45 * k), "Bomba, %d tur alan kazanır" % d.hedef, int(22 * k), Color(YAZI, .6)); duz(f_kalin, Vector2(x + g - 28 * k, y + 46 * k), ("Yeni maç %d sn sonra" % maxi(0, ceili(d.son - oyn.an()))) if d.faz == "bitti" else "%d. TUR" % d.tur, int(30 * k), Color(YAZI, .85), 1); y += 66 * k; var biz := oyn.tk()
	for t in [biz, "S" if biz == "A" else "A"]:
		kutu(x, y, g, 46 * k, Color(TK[t], .20)); kutu(x, y, 5 * k, 46 * k, TK[t]); duz(f_kalin, Vector2(x + 28 * k, y + 34 * k), str(int(d.skor[t])), int(38 * k), TK[t].lerp(Color.WHITE, .3)); duz(f_kalin, Vector2(x + 84 * k, y + 32 * k), buyuk(Ayar.v.takim[t]), int(28 * k), TK[t].lerp(Color.WHITE, .3))
		var B := [["Puan", .955], ["Ölüm", .87], ["Asist", .785], ["Öldürme", .69], ["Silah", .52], ["Ping", .40]]
		for b in B: duz(f_orta, Vector2(x + g * b[1], y + 30 * k), b[0], int(18 * k), Color(YAZI, .6), .5)
		y += 46 * k
		for p in L[t]:
			var al := 1.0 if p.canli else .45; var r: Color = RENK[mini(p.renk, RENK.size() - 1)] if t == biz else TK[t]; kutu(x, y, g, S - 2 * k, Color(1, 1, 1, .10 if p.id == oyn.ben else .035)); kutu(x + 28 * k, y + 10 * k, 16 * k, 16 * k, Color(r, al)); duz(f_orta, Vector2(x + 58 * k, y + 27 * k), p.ad, int(24 * k), Color(YAZI, al))
			if not p.canli: resim(ikon("olu"), x + 66 * k + en(f_orta, p.ad, int(24 * k)), y + 9 * k, 18 * k, Color(YAZI, .4))
			if t == biz and p.c4: resim(ikon("bomba"), x + 66 * k + en(f_orta, p.ad, int(24 * k)), y + 9 * k, 19 * k, TK.A)
			var t2 := silah_ikon(p.bir if p.bir else p.iki if p.iki else "bicak")
			if t == biz and p.canli and t2: resim(t2, x + g * .52, y + 7 * k, 23 * k, Color(YAZI, .8), .5)
			for q in [[p.puan, .955], [p.d, .87], [p.a, .785], [p.k, .69], ["bot" if p.bot else str(int(p.ping)), .40]]: duz(f_orta, Vector2(x + g * q[1], y + 27 * k), str(q[0]), int(24 * k), Color(YAZI, al), .5)
			y += S
		y += 14 * k
# ---- radar ----
class Radar extends Control:
	const EN := 250.0 # 1080 satırda kenar
	const GOR := 42.0 # radarın gösterdiği genişlik (m)
	var g: MacGosterge
	var t: Texture2D = load(Harita.dosya("res://doku/radar.png"))
	var b: Dictionary = JSON.parse_string(FileAccess.get_file_as_string(Harita.dosya("res://veri/radar.json")))
	func _init(q: MacGosterge) -> void: g = q; clip_contents = true; mouse_filter = MOUSE_FILTER_IGNORE
	func _process(_dt: float) -> void: var k := g._k; position = Vector2(20, 20) * k; size = Vector2(EN, EN) * k; visible = g.oyn.d.get("faz", "bitti") != "bitti" and not (g.oyn.kursu and g.oyn.kursu.acik()); queue_redraw()
	func _draw() -> void:
		var o := g.oyn
		if o.d.is_empty(): return
		var K := o.kam(); var c := size / 2; var m := size.x / GOR; var yaw := K.rotation.y; var p0 := Vector2(K.global_position.x, K.global_position.z); draw_rect(Rect2(Vector2.ZERO, size), Color(.03, .035, .045, .66))
		var yer := func(y: Vector3) -> Vector2: return c + ((Vector2(y.x, y.z) - p0) * m).rotated(yaw)
		draw_set_transform_matrix(Transform2D(yaw, c) * Transform2D(0, Vector2.ONE * m, 0, -p0 * m)); draw_texture_rect(t, Rect2(b.x, b.z, t.get_width() / b.olcek, t.get_height() / b.olcek), false, Color(1, 1, 1, .95)); draw_set_transform_matrix(Transform2D.IDENTITY); var k := g._k
		for a in Harita.HEDEF: var q: Vector2 = yer.call(Harita.alan_orta(a)); q = q.clamp(Vector2.ONE * 14 * k, size - Vector2.ONE * 14 * k); g.duz_(self, g.f_kalin, q + Vector2(0, 11 * k), a, int(31 * k), Color(1, .86, .62, .9))
		for x: Oteki in o.ot.values():
			if x.b.tk != o.tk() or o.izle.kim == x and not o.oy.canli: continue
			var r: Color = MacGosterge.RENK[mini(x.b.renk, MacGosterge.RENK.size() - 1)]; var q: Vector2 = (yer.call(x.y) as Vector2).clamp(Vector2.ONE * 7 * k, size - Vector2.ONE * 7 * k)
			if x.canli:
				_ok(q, yaw - x.yaw, r, 7.2 * k)
				if x.b.c4: draw_texture_rect(g.ikon("bomba"), Rect2(q + Vector2(5, -15) * k, Vector2.ONE * 13 * k), false, TK.A)
			elif x.b and o.d.faz != "don": for s in [-1, 1]: draw_line(q + Vector2(-5, -5 * s) * k, q + Vector2(5, 5 * s) * k, Color(r, .7), 2 * k, true)
		var n := o.an()
		for id in o.goruldu:
			var s: Dictionary = o.goruldu[id]; var gec: float = n - s.t
			if gec > Oyun.SON_GOR: continue
			var q: Vector2 = yer.call(o.ot[id].y if gec < .3 and o.ot.has(id) else s.y); if gec < .3: draw_circle(q, 6.4 * k, Color(0, 0, 0, .6), true, -1, true); draw_circle(q, 5 * k, KIRMIZI, true, -1, true)
			else: g.duz_(self, g.f_kalin, q + Vector2(0, 8 * k), "?", int(23 * k), Color(KIRMIZI, minf(1, (Oyun.SON_GOR - gec) / 1.8)))
		for i in o.isaretler:
			var s: Dictionary = o.isaretler[i]; var yas: float = maxf(0, n - s.bas); var r: Color = KIRMIZI if s.k else MacGosterge.RENK[mini(o.satir.get(i, {}).get("renk", 0), MacGosterge.RENK.size() - 1)]; var q: Vector2 = (yer.call(s.y) as Vector2).clamp(Vector2.ONE * 9 * k, size - Vector2.ONE * 9 * k); var z := fmod(yas, 1.2) / 1.2
			draw_arc(q, (4 + z * 11) * k, 0, TAU, 24, Color(r, 1 - z), 2 * k, true); draw_circle(q, 5 * k, Color(0, 0, 0, .6), true, -1, true); draw_circle(q, 3.6 * k, r, true, -1, true)
		var c4: Dictionary = o.d.c4
		if c4.d in ["kurulu", "coz"] or c4.d == "yer" and o.tk() == "A": var q: Vector2 = (yer.call(c4.p) as Vector2).clamp(Vector2.ONE * 11 * k, size - Vector2.ONE * 11 * k); draw_texture_rect(g.ikon("bomba"), Rect2(q - Vector2.ONE * 10 * k, Vector2.ONE * 20 * k), false, KIRMIZI if c4.d != "yer" and fmod(n, .6) < .3 else TK.A)
		_ok(c, 0, Color.WHITE, 8.6 * k); draw_rect(Rect2(Vector2.ZERO, size), Color(1, 1, 1, .16), false, 2); var ad := Harita.yer_adi(K.global_position)
		if ad: var u := g.en(g.f_orta, ad, int(18 * k)) + 16 * k; draw_rect(Rect2(0, size.y - 26 * k, u, 26 * k), Color(.02, .025, .03, .72)); draw_string(g.f_orta, Vector2(8 * k, size.y - 8 * k), ad, HORIZONTAL_ALIGNMENT_LEFT, -1, int(18 * k), Color(YAZI, .9))
	func _ok(p: Vector2, a: float, r: Color, b_: float) -> void: # yön oklu daire
		var u := Vector2(0, -1).rotated(a); var s := Vector2(-u.y, u.x); draw_circle(p, b_ * .86 + 1.4 * g._k, Color(0, 0, 0, .55), true, -1, true); draw_colored_polygon(PackedVector2Array([p + u * b_ * 1.75, p + u * b_ * .45 + s * b_ * .82, p + u * b_ * .45 - s * b_ * .82]), r); draw_circle(p, b_ * .80, r, true, -1, true)
static func duz_(c: CanvasItem, f: Font, p: Vector2, s: String, b: int, r: Color) -> void: var u := f.get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, b).x; c.draw_string_outline(f, p - Vector2(u / 2, 0), s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, 5, Color(0, 0, 0, .6)); c.draw_string(f, p - Vector2(u / 2, 0), s, HORIZONTAL_ALIGNMENT_LEFT, -1, b, r)
