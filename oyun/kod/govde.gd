class_name Govde
# Oyuncu gövdesi: yer, hız, çömelme, zıplama. Kutu gövde fizik dünyasında taranır (Quake usulü kayma ve basamak)
const YARI := .36
const H_AYAK := 1.83
const H_CUK := 1.37
const GOZ_AYAK := 1.63
const GOZ_CUK := 1.17
const ADIM := .46
const YERCEKIMI := 800 * Ayar.U
const ZIPLA := 301.99 * Ayar.U
const SURT := 5.2
const DUR := 80 * Ayar.U
const IVME := 5.5
const HAVA_IVME := 12.0
const HAVA_MAX := 30 * Ayar.U
const KATMAN := 1 # dünya
const KATMAN_ENGEL := 2 # yalnız oyuncuyu durduran görünmez duvar
var y := Vector3.ZERO # ayak hizası
var h := Vector3.ZERO
var yer := false
var cuk := 0.0 # 0 ayakta, 1 çömelik
var egik := false
var zip_bas := false
var inis := 0.0 # bu adımda yere iniş hızı
var yorgun := 0.0
var yavas := 0.0
var dusus := 0.0
var kay := Vector3.ZERO # kameranın yumuşatacağı ani yer değişimi (basamak, köşeden sıyrılma)
var zipladi := false
var _b: Array[RID] = []
var _s: Array[RID] = []
var _p := PhysicsTestMotionParameters3D.new()
var _r := PhysicsTestMotionResult3D.new()

func _init(uzay: RID) -> void:
	for boy_ in [H_AYAK, H_CUK]:
		var s := PhysicsServer3D.box_shape_create(); PhysicsServer3D.shape_set_data(s, Vector3(YARI, boy_ / 2, YARI)); var b := PhysicsServer3D.body_create(); PhysicsServer3D.body_set_mode(b, PhysicsServer3D.BODY_MODE_KINEMATIC); PhysicsServer3D.body_add_shape(b, s); PhysicsServer3D.body_set_collision_layer(b, 0); PhysicsServer3D.body_set_collision_mask(b, KATMAN | KATMAN_ENGEL); PhysicsServer3D.body_set_space(b, uzay); _b.append(b); _s.append(s)
	_p.margin = .002; _p.max_collisions = 4
func birak() -> void:
	for b in _b: PhysicsServer3D.free_rid(b)
	for s in _s: PhysicsServer3D.free_rid(s)
	_b.clear(); _s.clear()
var boy: float:
	get: return H_CUK if egik else H_AYAK
var goz: float:
	get: return lerpf(GOZ_AYAK, GOZ_CUK, cuk)
# gövdeyi tarar; dönen: gidilen oran. normal _n, sıkışık _ic
var _n := Vector3.ZERO
var _ic := false
var _git := Vector3.ZERO # taramada gerçekten gidilen yol (içe girmeyi düzelten pay dahil)
func _tara(a: Vector3, m: Vector3, eg := egik) -> float:
	var i := 1 if eg else 0; _p.from = Transform3D(Basis.IDENTITY, a + Vector3(0, (H_CUK if eg else H_AYAK) / 2, 0)); _p.motion = m; _n = Vector3.ZERO; _ic = false
	var c := PhysicsServer3D.body_test_motion(_b[i], _p, _r); _git = _r.get_travel()
	if not c: return 1.0
	if _r.get_collision_count() > 0: _n = _r.get_collision_normal(0); _ic = _r.get_collision_depth(0) > .02
	return clampf(_r.get_collision_safe_fraction(), 0, 1)
func dolu(a: Vector3, eg: bool) -> bool:
	_p.recovery_as_collision = true; var i := 1 if eg else 0; _p.from = Transform3D(Basis.IDENTITY, a + Vector3(0, (H_CUK if eg else H_AYAK) / 2 + .01, 0)); _p.motion = Vector3.ZERO; var c := PhysicsServer3D.body_test_motion(_b[i], _p, _r); var d := c and _r.get_collision_count() > 0 and _r.get_collision_depth(0) > .012; _p.recovery_as_collision = false; return d
var _D: Array[Vector3] = [] # son kaymada çarpılan yüzler
func _kay(dt: float) -> bool:
	var kalan := dt; var v0 := h; var carpti := false; var D: Array[Vector3] = []; _D = D
	for tur in 4:
		if h.length_squared() < 1e-10: break
		var t := _tara(y, h * kalan); y += _git
		if t >= .9999: break
		carpti = true; kalan -= kalan * t
		if D.size() >= 5 or _n == Vector3.ZERO: h = Vector3.ZERO; break
		D.append(_n); var son := Vector3.ZERO; var ok := false
		for i in D.size():
			son = v0 - D[i] * minf(0, v0.dot(D[i])); ok = true
			for j in D.size():
				if j != i and son.dot(D[j]) < -1e-5: ok = false; break
			if ok: break
		if ok: h = son
		elif D.size() == 2: var c := D[0].cross(D[1]).normalized(); h = c * c.dot(h)
		else: h = Vector3.ZERO; break
		if h.dot(v0) <= 0: h = Vector3.ZERO; break
	return carpti
# duvar dibinde giderken birkaç santimlik çıkıntıya (köşe, boru, kapı pervazı) takılınca yana kayıp yoluna devam eder
const SIYIR := [.03, .06, .10]
func _siyir(v: Vector3, D: Array[Vector3], dt: float) -> bool:
	for n in D:
		if absf(n.y) > .3 or v.dot(n) > -.25 * v.length(): continue
		var t := Vector3(-n.z, 0, n.x).normalized(); var yon := 1.0
		for m in D: if m != n and absf(m.dot(t)) > .5: yon = signf(m.dot(t))
		if D.size() == 1 and absf(v.dot(t)) > .02 * v.length(): yon = signf(v.dot(t))
		for s in SIYIR:
			for i in [yon, -yon]:
				var k: Vector3 = t * i * s
				if _tara(y, k) < .999 or _tara(y + k, n * -.10) < .99: continue
				y += k; kay += k; h = v; _kay(dt); return true
	return false
func _yer_bak(asagi: float) -> float:
	var t := _tara(y, Vector3(0, -asagi, 0)); return t if t < .9999 and _n.y > .7 else -1.0
# gi: ileri, yan (-1..1), zipla, comel, yuru, kilit, yaw, azami (m/s)
func adim(gi: Dictionary, dt: float) -> void:
	if gi.comel:
		cuk = minf(1, cuk + dt / .13)
		if not egik and (cuk >= 1 or not yer): egik = true; y.y += 0.0 if yer else H_AYAK - H_CUK; cuk = 1
	elif egik or cuk > 0:
		if egik:
			if yer: egik = dolu(y, false)
			else:
				_tara(y, Vector3(0, -(H_AYAK - H_CUK), 0)); var a := y + Vector3(0, _git.y, 0)
				if not dolu(a, false): y = a; egik = false
		if not egik: cuk = maxf(0, cuk - dt / .16)
	yorgun = maxf(0, yorgun - dt); yavas = maxf(0, yavas - dt); inis = 0
	var oran := .34 if cuk > .5 else (.52 if gi.yuru else 1.0); var azami: float = gi.azami * oran
	if yorgun > 0: azami *= 1 - .35 * minf(1, yorgun / .3)
	if yavas > 0: azami *= .5
	zipladi = false
	if gi.zipla and not gi.kilit:
		if yer and not zip_bas: h.y = ZIPLA; yer = false; zipladi = true
		zip_bas = true
	else: zip_bas = false
	var w := Vector3(0, 0, 0) if gi.kilit else Basis(Vector3.UP, gi.yaw) * Vector3(gi.yan, 0, -gi.ileri); var wl := w.length(); w = w / wl if wl > 1e-5 else Vector3.ZERO; var wv := azami * minf(1, wl)
	if yer:
		h.y = 0; var hz := h.length()
		if hz > 1e-4: h *= maxf(0, hz - maxf(hz, DUR) * SURT * dt) / hz
		var ek := wv - h.dot(w)
		if ek > 0: h += w * minf(ek, IVME * dt * maxf(Ayar.HIZ * oran, wv))
		h.y = 0; var y0 := y; var h0 := h
		if _kay(dt):
			var D0 := _D; var a := y; var ah := h; y = y0; h = h0; _tara(y, Vector3(0, ADIM, 0)); var yuk := _git.y; y.y += yuk; _kay(dt); var t := _tara(y, Vector3(0, -yuk, 0)); var duz := _n; y.y += _git.y
			if (t < .9999 and duz.y < .7) or Vector2(y.x - y0.x, y.z - y0.z).length_squared() <= Vector2(a.x - y0.x, a.z - y0.z).length_squared() + 1e-9:
				y = a; h = ah
				if wv > 0 and Vector2(y.x - y0.x, y.z - y0.z).length() < .3 * wv * dt: _siyir(w * wv, D0, dt)
		h.y = 0; var o := _yer_bak(ADIM)
		if o >= 0: y.y += _git.y
		else: yer = false
		if absf(y.y - y0.y) > .02: kay.y += y.y - y0.y
	else:
		if wv > 0:
			var ek := minf(wv, HAVA_MAX) - h.dot(w)
			if ek > 0: h += w * minf(ek, HAVA_IVME * wv * dt)
		h.y -= YERCEKIMI * dt * .5; var vy := h.y; _kay(dt); h.y -= YERCEKIMI * dt * .5
		if h.y <= .5:
			var o := _yer_bak(.03)
			if o >= 0:
				y.y += _git.y; yer = true; inis = -vy; h.y = 0; yorgun = .3
				if inis > 14.5: dusus = (inis - 14.5) * 11
