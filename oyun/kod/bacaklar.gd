class_name Bacaklar
extends RefCounted
# Aşağı bakınca görülen kendi bacakların: gövde örgüsünün pantolon ve bot yüzeyi (saldıranda montun eteği de). Bel üstten bir kumaş kapakla kapanır, içi görünmez.
# Gölgeyi bütün gövde düşürür, bu parça yalnız görünür
const GERI := .13 # gövde gözün bu kadar arkasında durur, yoksa dizler ekranı kaplardı
const DILIM := 40
static var _h := {}
static func orgu(m: ArrayMesh, tk: String) -> ArrayMesh:
	if _h.has(m): return _h[m]
	var o := ArrayMesh.new(); var alt := m.surface_get_arrays(1)
	if tk == "A": o.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, _kapak(_kes(m.surface_get_arrays(0), 1.075), Vector3(0, 1.074, -.047), Vector2(.170, .118)))
	else: alt = _kapak(alt, Vector3(0, 1.034, -.032), Vector2(.187, .151))
	o.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, alt); _h[m] = o; return o
# yüzeyin gövdeye ait, ust'ten aşağıdaki üçgenleri (kollar dışarıda kalır)
static func _kes(r: Array, ust: float) -> Array:
	var v: PackedVector3Array = r[Mesh.ARRAY_VERTEX]; var ix: PackedInt32Array = r[Mesh.ARRAY_INDEX]; var yeni := PackedInt32Array(); var var_ := PackedByteArray(); var_.resize(v.size())
	for i in v.size(): var_[i] = 1 if v[i].y < ust and absf(v[i].x) < .27 else 0
	for i in range(0, ix.size(), 3):
		if var_[ix[i]] and var_[ix[i + 1]] and var_[ix[i + 2]]: yeni.append(ix[i]); yeni.append(ix[i + 1]); yeni.append(ix[i + 2])
	r = r.duplicate(); r[Mesh.ARRAY_INDEX] = yeni; return r
# beli, kemerin de üstünü örten bombeli bir kumaşla kapatır (yeleğin ya da montun alt kenarı gibi durur). o: ortası, r2: yarıçapları
static func _kapak(r: Array, o: Vector3, r2: Vector2) -> Array:
	var v: PackedVector3Array = r[Mesh.ARRAY_VERTEX]; var n: PackedVector3Array = r[Mesh.ARRAY_NORMAL]; var tg: PackedFloat32Array = r[Mesh.ARRAY_TANGENT]; var uv: PackedVector2Array = r[Mesh.ARRAY_TEX_UV]; var b: PackedInt32Array = r[Mesh.ARRAY_BONES]; var w: PackedFloat32Array = r[Mesh.ARRAY_WEIGHTS]; var ix: PackedInt32Array = r[Mesh.ARRAY_INDEX]
	var kul := PackedByteArray(); kul.resize(v.size()); var bel := PackedInt32Array(); var on := PackedInt32Array(); var enb := -INF
	for i in ix: kul[i] = 1
	for i in v.size(): if kul[i] and n[i].z < -.55 and absf(v[i].x) < .22: enb = maxf(enb, v[i].y)
	var ky := minf(enb - .11, .84) # deseni önden düz bir kumaş parçasından alınır
	for i in v.size():
		if not kul[i]: continue
		if absf(v[i].y - o.y) < .035 and absf(v[i].x) < .20: bel.append(i)
		if n[i].z < -.45 and absf(v[i].y - ky) < .10 and absf(v[i].x - .095) < .075: on.append(i)
	if bel.is_empty() or on.is_empty(): return r
	var bas := v.size(); var F := [1.0, .97, .85, .62, .32]; var yak := PackedInt32Array()
	for k in DILIM: # her dilim, yanındaki kumaşla birlikte bükülür
		var a := (k + .5) / DILIM * TAU; var p := Vector2(o.x + cos(a) * r2.x, o.z + sin(a) * r2.y); var en := INF; yak.append(bel[0])
		for i in bel:
			var u := Vector2(v[i].x, v[i].z).distance_squared_to(p)
			if u < en: en = u; yak[k] = i
	for f: float in F:
		for k in DILIM:
			var a := (k + .5) / DILIM * TAU; var q := yak[k]; var e := Vector3(cos(a), 0, sin(a)); v.append(o + Vector3(e.x * r2.x, 0, e.z * r2.y) * f + Vector3(0, .035 * (1 - f * f) - (.022 if f > .99 else 0.0), 0)); n.append((e * (1.2 if f > .99 else f * .5) + Vector3.UP).normalized()); uv.append(uv[_yakin(v, on, Vector2(.095 + e.x * f * .055, ky + e.z * f * .055))])
			for j in 4: tg.append([1.0, 0.0, 0.0, 1.0][j]); b.append(b[q * 4 + j]); w.append(w[q * 4 + j])
	for i in F.size() - 1:
		for k in DILIM: var k2 := (k + 1) % DILIM; var p := bas + i * DILIM; ix.append_array(PackedInt32Array([p + k, p + k2, p + DILIM + k, p + k2, p + DILIM + k2, p + DILIM + k]))
	var son := bas + (F.size() - 1) * DILIM
	for k in range(1, DILIM - 1): ix.append_array(PackedInt32Array([son, son + k, son + k + 1]))
	var c := r.duplicate(); c[Mesh.ARRAY_VERTEX] = v; c[Mesh.ARRAY_NORMAL] = n; c[Mesh.ARRAY_TANGENT] = tg; c[Mesh.ARRAY_TEX_UV] = uv; c[Mesh.ARRAY_BONES] = b; c[Mesh.ARRAY_WEIGHTS] = w; c[Mesh.ARRAY_INDEX] = ix; return c
static func _yakin(v: PackedVector3Array, L: PackedInt32Array, p: Vector2) -> int:
	var en := INF; var s := L[0]
	for i in L:
		var d := Vector2(v[i].x, v[i].y).distance_squared_to(p)
		if d < en: en = d; s = i
	return s
