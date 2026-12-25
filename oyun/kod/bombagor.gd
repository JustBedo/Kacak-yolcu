class_name BombaGor
extends Node3D
# El bombalarının ekrandaki hali: havadaki bomba, patlama, flaş, sis, yangın. Hakemden gelen haberleri çizer, kurala karışmaz
signal kor(e: Array) # flaş bu gözü aldı: [beyaz, solma, güç]
var ef: Efekt
var ses: Ses
var w: Dunya
var saat: Callable
var gozum: Callable # -> [göz, yaw, pitch] ya da boş (ölü, kamera yok)
var sars: Callable # (güç)
var hava := {} # id -> Ucan
var duman: Array[Sis] = []
var _sis: Array[SisGor] = []
var _ates: Array[AtesGor] = []
var _mas: Array[Dictionary] = [] # fırlayan maşalar
class Ucan extends Node3D:
	var a: Atilan
	var tip := ""
	var ic := Node3D.new()
	var alaz: Alaz
	var _y0: Vector3
	var _don: Vector3
	var _kal := INF
	var _iz := 0.0
	func _init(tip_: String, o: Vector3, v: Vector3) -> void:
		tip = tip_; a = Atilan.new(o, v); _y0 = o; position = o; add_child(ic); var b := Ayar.bilgi(Ayar.model(tip))
		for g in b.gruplar:
			if g in ["pim", "halka", "masa", "cakmak"]: continue
			var e := MeshInstance3D.new(); e.mesh = Depo.orgu(tip, g); e.layers = Efekt.KISI_K; ic.add_child(e); Malzeme.ver(e)
		if b.nokta.has("fitil"): alaz = Alaz.new(b.nokta, false); ic.add_child(alaz); alaz.yak(true)
		_don = Vector3(randf_range(-9, -5), randf_range(-3, 3), randf_range(-4, 4)); ic.basis = Basis.from_euler(Vector3(randf(), randf() * TAU, 0))
	func adim(d: Dunya) -> float:
		_y0 = a.y; var s := a.adim(d)
		if s > 0: _don = Vector3(randf_range(-7, 7), randf_range(-7, 7), randf_range(-7, 7)) * clampf(s / 6, .15, 1)
		return s
	func ciz(f: float, dt: float) -> void:
		position = _y0.lerp(a.y, f)
		if a.dur: # yan yatıp durur
			var h := ic.basis.y; h.y = 0; h = h.normalized() if h.length() > .1 else Vector3.RIGHT; var q := Basis(Quaternion(ic.basis.y.normalized(), h)) * ic.basis; ic.basis = ic.basis.orthonormalized().slerp(q.orthonormalized(), 1 - exp(-dt * 12)); ic.position.y = lerpf(ic.position.y, -.012, .2)
		else: ic.basis = (Basis.from_euler(_don * dt) * ic.basis).orthonormalized()
func _init(e: Efekt, s: Ses, saat_: Callable) -> void: ef = e; ses = s; w = e.w; saat = saat_
func al(m: Dictionary) -> void:
	match m.t:
		"el":
			if hava.has(m.id): return
			var u := Ucan.new(m.tip, m.o, m.v); add_child(u); hava[m.id] = u; ses.cal3("e_savur", m.o, .55, 2, 22)
			if m.tip == "sis": Bombalar.hazirla(w, m.o, m.v)
			if not m.tip in ["molotof"]: _masa(m.tip, m.o, m.v)
		"pat":
			var u: Ucan = hava.get(m.id); hava.erase(m.id)
			if u and m.tip != "sis": u.queue_free()
			_pat(m, u)
		"sondu":
			for a in _ates: if a.id == m.id: a.sondur(m.l, saat.call()); if m.l.size() > 3: ses.cal3("e_son", a.alev[0][0], .8, 3, 35)
func _masa(tip: String, o: Vector3, v: Vector3) -> void: # maşa elden çıkınca yana fırlar
	var e := MeshInstance3D.new(); e.mesh = Depo.orgu(tip, "masa"); e.layers = Efekt.KISI_K; Malzeme.ver(e); add_child(e); e.global_position = o; e.basis = Basis.from_euler(Vector3(randf(), randf() * TAU, randf())); var y := v.normalized(); _mas.append({"d": e, "a": Atilan.new(o, v * .22 + y.cross(Vector3.UP).normalized() * randf_range(-1.6, -.8) + Vector3(0, 1.4, 0), .01), "w": Vector3(randf_range(-20, 20), randf_range(-8, 8), randf_range(-20, 20)), "t": 0.0})
func _pat(m: Dictionary, u: Ucan) -> void:
	var p: Vector3 = m.p; var t: float = saat.call(); var gec: bool = m.has("gec") # gec: odaya sonradan girene bildirilen eski sis ya da yangın
	if gec: t = float(m.son) - float(Ayar.v.sure.sis if m.tip == "sis" else Ayar.v.sure.ates)
	match m.tip:
		"he":
			for d in duman: d.patlat(p, t)
			ef.patlama(p + Vector3(0, .1, 0), 1.0); ses.cal3("e_he", p, 1.9, 13, 190); Guvercin.gurultu(p, 60); _uzak("e_heu", p, 22, 210)
			var g: Array = gozum.call() if gozum else []
			if g and sars: sars.call(1.25 * maxf(0, 1 - (g[0] as Vector3).distance_to(p) / 24))
		"flas":
			ef.isik(p + Vector3(0, .25, 0), 95, .16, Color(.93, .96, 1), 26); ses.cal3("e_flas", p, 1.8, 11, 160); Guvercin.gurultu(p, 45)
			for i in 26: var d := Efekt._rv(1).normalized(); ef.at("kivilcim", p + d * .1, d * randf_range(6, 22), Color(18, 18, 20, 1), randf_range(.012, .026), randf_range(.18, .5))
			for i in 9: ef.at("duman", p + Efekt._rv(.15), Efekt._rv(1.6) + Vector3(0, .7, 0), Color(.80, .81, .84, .65), randf_range(.22, .42), randf_range(1.2, 2.6))
			var g: Array = gozum.call() if gozum else []
			if g: var e := Bombalar.flas(w, p, g[0], g[1], g[2]); if e: kor.emit(e)
		"sis":
			var s := Sis.new(Sis.kalip(p, w), p, t, float(m.son) - t); duman.append(s); var q := SisGor.new(s); add_child(q); _sis.append(q); if gec: return
			ses.cal3("e_sis", p, 1.2, 5, 60); Guvercin.gurultu(p, 9)
			for i in 14: var d := Efekt._rv(1); d.y = absf(d.y) * .8 + .1; ef.at("duman", p + d * .1, d * randf_range(2.0, 6.0), Color(.80, .80, .79, .8), randf_range(.28, .55), randf_range(.7, 1.5))
			if u: u._kal = s.son; _yatan.append(u)
		_:
			if gec: pass
			elif m.tip == "molotof": ses.cal3("e_cam", p, 1.3, 6, 80); for i in 18: var d := Efekt._rv(1); d.y = absf(d.y) + .3; ef.at("kirinti", p + Vector3(0, .1, 0), d * randf_range(1.5, 4.5), Color(.16, .30, .20, 1), randf_range(.010, .028), randf_range(.4, .9))
			else: ses.cal3("e_yanpat", p, 1.2, 6, 80)
			if m.get("bos", false): ses.cal3("e_son", p, .8, 3, 35); return
			var a := AtesGor.new(m, ef, t); add_child(a); _ates.append(a); a.ses = ses.dongu("e_yan", p + Vector3(0, .4, 0), 5, 45)
			if gec: return
			ses.cal3("e_ates", p, 1.4, 6, 80); Guvercin.gurultu(p, 20); ef.isik(p + Vector3(0, .8, 0), 16, .35, Color(1, .55, .2), 12)
			for i in 12: var d := Efekt._rv(1); d.y = absf(d.y) * .7 + .2; ef.at("ates", p + d * .25, d * randf_range(1.5, 5.0), Color(1, randf_range(1.6, 2.4), .06, .9), randf_range(.35, .7), randf_range(.35, .7))
var _yatan: Array[Ucan] = [] # duman çıkaran, yerde yatan bombalar
func _uzak(ad: String, p: Vector3, birim: float, azami: float) -> void:
	if ses.dinleyen and ses.dinleyen.global_position.distance_to(p) > 26: ses.cal3(ad, p, 1.3, birim, azami)
func mermi(o: Vector3, L: Array, s: Dictionary) -> void:
	if duman: Bombalar.del_(duman, o, L, s, saat.call())
func sis_keser(a: Vector3, b: Vector3) -> bool:
	var o := 0.0
	for d in duman: o += d.arada(a, b, saat.call(), Sis.KAPAR); if o > Sis.KAPAR: return true
	return false
func _physics_process(_dt: float) -> void:
	for u: Ucan in hava.values():
		var s := u.adim(w)
		if s > 0: ses.cal3("e_sek" if u.tip != "molotof" else "c_cam", u.a.y, clampf(s * .09, .1, .9), 3, 38)
	var i := _mas.size() - 1
	while i >= 0:
		var q := _mas[i]; q.t += _dt; var s: float = q.a.adim(w, .35); q.d.global_position = q.a.y
		if s > 0: q.w *= .4; if q.a.sek == 1: ses.cal3("sek", q.a.y, .16, 1.5, 12, 2.2)
		if not q.a.dur: q.d.basis = (Basis.from_euler(q.w * _dt) * q.d.basis).orthonormalized()
		if q.t > 9: q.d.queue_free(); _mas.remove_at(i)
		i -= 1
func guncelle(dt: float) -> void: # her karede
	var t: float = saat.call(); var f := Engine.get_physics_interpolation_fraction()
	for u: Ucan in hava.values():
		u.ciz(f, dt)
		if u.alaz: u._iz -= dt; if u._iz <= 0: u._iz = .03; ef.at("ates", u.position, Efekt._rv(.3), Color(.95, 3.0, .05, .5), .10, .28); ef.at("kurum", u.position, Efekt._rv(.2) + Vector3(0, .4, 0), Color(.12, .11, .10, .25), .10, .8)
	for u in _yatan.duplicate():
		u.ciz(1, dt); u._iz -= dt
		if u._iz <= 0 and t < u._kal - 3: u._iz = .05; ef.at("duman", u.position + Vector3(0, .05, 0), Vector3(randf_range(-.4, .4), randf_range(1.0, 1.9), randf_range(-.4, .4)), Color(.80, .80, .79, .5), .13, .7)
		if t > u._kal + 3: _yatan.erase(u); u.queue_free()
	if duman: duman = duman.filter(func(d): return t < d.son)
	for q in _sis.duplicate(): if not q.guncelle(t): _sis.erase(q); q.queue_free()
	for a in _ates.duplicate():
		if not a.guncelle(t, dt):
			_ates.erase(a); if a.ses: a.ses.queue_free()
			a.queue_free()
func sis_hazir() -> bool: return _sis.all(func(q): return q._kuruldu)
func temizle() -> void:
	for u in hava.values() + _yatan + _sis: u.queue_free()
	for a in _ates: if a.ses: a.ses.queue_free()
	for a in _ates: a.queue_free()
	for q in _mas: q.d.queue_free()
	hava.clear(); _yatan.clear(); _sis.clear(); _ates.clear(); _mas.clear(); duman.clear()
