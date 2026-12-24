class_name Isabet
# Mermi isabeti: oyuncu vuruş bölgeleri ve duvar delme
# [bölge, alt, üst, yarıçap, öne kayma] ayakta ve çömelik
const AY := [[0, 1.655, 1.665, .125, .05], [1, 1.17, 1.40, .23, 0.0], [2, .95, 1.14, .205, 0.0], [3, .20, .86, .19, 0.0]]
const CO := [[0, 1.185, 1.195, .125, .14], [1, .76, .98, .24, .05], [2, .56, .73, .23, 0.0], [3, .20, .46, .27, 0.0]]
const MENZIL := 160.0
static func _kapsul(o: Vector3, d: Vector3, c: Vector2, y0: float, y1: float, r: float, mx: float) -> float:
	var X := o.x - c.x; var Z := o.z - c.y; var a := d.x * d.x + d.z * d.z
	if a > 1e-9:
		var b := X * d.x + Z * d.z; var q := b * b - a * (X * X + Z * Z - r * r)
		if q < 0: return -1.0
		var t := (-b - sqrt(q)) / a; var y := o.y + d.y * t
		if t > 0 and t < mx and y >= y0 and y <= y1: return t
	var en := -1.0
	for cy in [y0, y1]:
		var Y: float = o.y - cy; var b := X * d.x + Y * d.y + Z * d.z; var q := b * b - (X * X + Y * Y + Z * Z - r * r)
		if q < 0: continue
		var t := -b - sqrt(q)
		if t > 0 and t < mx and (en < 0 or t < en): en = t
	return en
# p: id, y (ayak), yaw ve cuk taşıyan sözlük ya da nesne. Dönen [uzaklık, bölge] ya da boş
static func oyuncu(o: Vector3, d: Vector3, p, mx: float) -> Array:
	var k: Vector3 = p.y; var f := k + Vector3(0, .9, 0) - o; var t := f.dot(d)
	if t < -1 or t > mx + 1.2 or (f - d * t).length_squared() > 1.4: return []
	var on := Vector2(-sin(p.yaw), -cos(p.yaw)); var c: float = p.cuk; var en := []
	for i in 4:
		var a: Array = AY[i]; var b: Array = CO[i]; var ö := lerpf(a[4], b[4], c)
		var q := _kapsul(o, d, Vector2(k.x, k.z) + on * ö, k.y + lerpf(a[1], b[1], c), k.y + lerpf(a[2], b[2], c), lerpf(a[3], b[3], c), mx)
		if q >= 0 and (en.is_empty() or q < en[0] + (.12 if i == 0 else 0.0)): en = [q, a[0]]
	return en
# Bir mermi. iz: [{p, n, m, k}] k: 0 giriş, 1 oyuncu, 2 çıkış. vur: [id, bölge, uzaklık, kalan güç]
static func mermi(w: Dunya, hedef: Array, o: Vector3, d: Vector3, s: Dictionary) -> Dictionary:
	var p := o; var carp := 1.0; var yol := 0.0; var guc: float = s.get("del", .5); var mx: float = s.get("menzil", MENZIL); var iz := []; var vur := []
	for k in 4:
		var q := w.isin(p, p + d * mx); var u := p.distance_to(q.position) if q else mx; var en := []; var kim = null
		for h in hedef:
			var r := oyuncu(p, d, h, u)
			if r and (en.is_empty() or r[0] < en[0]): en = r; kim = h.id
		if en: vur.append([kim, en[1], yol + en[0], carp]); iz.append({"p": p + d * en[0], "n": -d, "m": "", "k": 1, "b": en[1]}); break
		if q.is_empty(): iz.append({"p": p + d * u, "n": -d, "m": "", "k": 0}); break
		var m := Dunya.malzeme(q); iz.append({"p": q.position, "n": q.normal, "m": m, "k": 0}); var mt: float = guc * Dunya.MAL[m].del * .7; var th := w.kalinlik(q, d, mt)
		if th > mt: break
		carp *= .72 - .5 * th / mt; guc *= .55
		if carp < .15: break
		yol += u + th; p = q.position + d * (th + .01); iz.append({"p": p, "n": d, "m": m, "k": 2})
	return {"iz": iz, "vur": vur}
# Koni içinde rastgele yön
static func yon(yaw: float, pitch: float, sap: float) -> Vector3:
	var a := randf() * TAU; var r := sap * sqrt(randf()); return bakis(yaw + cos(a) * r / maxf(.2, cos(pitch)), pitch + sin(a) * r)
static func bakis(yaw: float, pitch: float) -> Vector3: var c := cos(pitch); return Vector3(-sin(yaw) * c, sin(pitch), -cos(yaw) * c)
# Bir tetik çekişi (saçmalar birleşir): {iz: [saçma başına iz], vur: [[id, bölge, uzaklık, güç, adet]]}
static func tetik(w: Dunya, hedef: Array, o: Vector3, yaw: float, pitch: float, s: Dictionary, sap: float) -> Dictionary:
	var L := []; var H := []
	for i in int(s.get("sacma", 1)):
		var r := mermi(w, hedef, o, yon(yaw, pitch, sap), s); L.append(r.iz)
		for v in r.vur:
			var b := H.filter(func(q): return q[0] == v[0] and q[1] == v[1] and is_equal_approx(q[3], v[3]))
			if b: b[0][4] += 1
			else: H.append(v + [1])
	return {"iz": L, "vur": H}
