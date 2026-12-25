class_name Ayaklar
extends SkeletonModifier3D
# Bacakların geçişleri. Adım yönü birden değişince (sağdan sola, ileriden geriye) poz sıçramaz: eski pozla yeninin farkı kısa sürede erir.
# Yerinde dönerken ayaklar yere basılı kalır; gövde onlardan uzaklaşınca sırayla kalkıp yeni yerlerine basarlar
const SURE := .27
const KALKIS := .06 # dönerken ayağın yerden yüksekliği
var kalan := 0.0 # klibin yönüyle gidilen yön arasındaki açı: kalçayla bacaklar bu kadar döner, göğüs dönmez (radyan, sağa +)
var duruyor := false # ayaklar yere kilitli
var adim_ := false # şu an bir ayak havada (deneme için)
var _p := -1
var _om := PackedInt32Array()
var _bac := PackedInt32Array() # sol uyluk, baldır, ayak, parmak; sonra sağ
var _of := PackedVector3Array()
var _kok := Quaternion.IDENTITY
var _var := false # önceki kare var
var _iste := false
var _t := 1.0
var _sonk := Quaternion.IDENTITY
var _sony := Vector3.ZERO
var _sonb: Array[Quaternion] = []
var _fk := Quaternion.IDENTITY
var _fy := Vector3.ZERO
var _fb: Array[Quaternion] = []
# yere basan ayakların dünyadaki yeri
var _kil := 0.0
var _kp := PackedVector3Array([Vector3.ZERO, Vector3.ZERO])
var _kd: Array[Quaternion] = [Quaternion.IDENTITY, Quaternion.IDENTITY]
var _bp := PackedVector3Array([Vector3.ZERO, Vector3.ZERO])
var _bd: Array[Quaternion] = [Quaternion.IDENTITY, Quaternion.IDENTITY]
var _u := PackedFloat32Array([-1, -1])
func basla() -> void: _iste = true # poz birazdan sıçrayacak
func sifirla() -> void: _var = false; _iste = false; _t = 1; _kil = 0; _u.fill(-1)
func _kur(s: Skeleton3D) -> void:
	_p = s.find_bone("pelvis"); _kok = s.get_bone_global_rest(s.get_bone_parent(_p)).basis.get_rotation_quaternion()
	for a in ["spine_01", "spine_02", "spine_03"]: _om.append(s.find_bone(a))
	for q in ["_l", "_r"]:
		for a in ["thigh", "calf", "foot", "ball"]: var b := s.find_bone(a + q); _bac.append(b); _of.append(s.get_bone_rest(b).origin)
	_fb.resize(8)
func _process_modification_with_delta(dt: float) -> void:
	var s := get_skeleton()
	if _p < 0: _kur(s)
	var k0 := (_kok * s.get_bone_pose_rotation(_p)).normalized(); var y := _kok * s.get_bone_pose_position(_p); var k := k0; var q: Array[Quaternion] = []; var degis := false
	for b in _bac: q.append(s.get_bone_pose_rotation(b).normalized())
	if absf(kalan) > .0005: var d := Quaternion(Vector3.UP, -kalan); k = (d * k).normalized(); y = d * y; degis = true
	if _iste:
		_iste = false
		if _var:
			_t = 0; _fk = (_sonk * k.inverse()).normalized(); _fy = _sony - y
			for i in 8: _fb[i] = (_sonb[i] * q[i].inverse()).normalized()
	if _t < 1:
		_t = minf(1, _t + dt / SURE); var g := 1 - smoothstep(0, 1, _t); k = (Quaternion.IDENTITY.slerp(_fk, g) * k).normalized(); y += _fy * g; degis = true
		for i in 8: q[i] = (Quaternion.IDENTITY.slerp(_fb[i], g) * q[i]).normalized()
	if duruyor or _kil > 0: degis = _bas(s, dt, k, y, q) or degis
	else: adim_ = false
	_sonk = k; _sony = y; _sonb = q; _var = true
	if not degis: return
	# göğüs klipteki yönünde kalır: kalçanın farkı omurga boyunca erir
	var g1 := k0 * s.get_bone_pose_rotation(_om[0]); var g2 := g1 * s.get_bone_pose_rotation(_om[1]); var g3 := g2 * s.get_bone_pose_rotation(_om[2]); var D := (k * k0.inverse()).normalized(); var n1 := D.slerp(Quaternion.IDENTITY, .22) * g1; var n2 := D.slerp(Quaternion.IDENTITY, .55) * g2
	s.set_bone_pose_rotation(_om[0], (k.inverse() * n1).normalized()); s.set_bone_pose_rotation(_om[1], (n1.inverse() * n2).normalized()); s.set_bone_pose_rotation(_om[2], (n2.inverse() * g3).normalized())
	s.set_bone_pose_rotation(_p, (_kok.inverse() * k).normalized()); s.set_bone_pose_position(_p, _kok.inverse() * y)
	for i in 8: s.set_bone_pose_rotation(_bac[i], q[i])
func _bas(s: Skeleton3D, dt: float, k: Quaternion, y: Vector3, q: Array[Quaternion]) -> bool:
	var G := s.global_transform
	if G.basis.y.y < .98: _kil = 0; return false # devrilen hedef
	var Gq := G.basis.get_rotation_quaternion(); var U := []; var P := PackedVector3Array(); var D: Array[Quaternion] = []; var uzak := PackedFloat32Array()
	for i in 2:
		var a := i * 4; var A := y + k * _of[a]; var Rt := k * q[a]; var B := A + Rt * _of[a + 1]; var Rc := Rt * q[a + 1]; var C := B + Rc * _of[a + 2]; var Rf := (Rc * q[a + 2]).normalized()
		U.append([A, B, C, Rt, Rc, Rf]); P.append(G * C); D.append((Gq * Rf).normalized())
	if _kil <= 0: _kp = P.duplicate(); _kd = D.duplicate(); _u.fill(-1)
	_kil = move_toward(_kil, 1.0 if duruyor else 0.0, dt / .10)
	for i in 2:
		var f := Vector2(P[i].x - _kp[i].x, P[i].z - _kp[i].z).length(); uzak.append(f + .16 * _kd[i].angle_to(D[i]))
		if f > .9: _kp[i] = P[i]; _kd[i] = D[i]; _u[i] = -1; uzak[i] = 0 # başka yere kondu
	var kalk := PackedFloat32Array([0, 0])
	for i in 2:
		if _u[i] < 0: continue
		_u[i] += dt / lerpf(.28, .15, clampf((uzak[i] - .2) / .4, 0, 1)); var t := smoothstep(0, 1, _u[i]); _kp[i] = _bp[i].lerp(P[i], t); _kd[i] = _bd[i].slerp(D[i], t); kalk[i] = sin(PI * clampf(_u[i], 0, 1)) * KALKIS
		if _u[i] >= 1: _u[i] = -1
	adim_ = _u[0] >= 0 or _u[1] >= 0
	if not adim_:
		var n := 0 if uzak[0] > uzak[1] else 1
		if uzak[n] > .075: _u[n] = 0; _bp[n] = _kp[n]; _bd[n] = _kd[n]; adim_ = true
		else:
			var e := 1 - exp(-dt * 3)
			for i in 2: _kp[i] = _kp[i].lerp(P[i], e); _kd[i] = _kd[i].slerp(D[i], e)
			if maxf(uzak[0], uzak[1]) < .003: _kp = P.duplicate(); _kd = D.duplicate(); return false
	var T := G.affine_inverse(); var Tq := Gq.inverse()
	for i in 2:
		var h := T * Vector3(lerpf(P[i].x, _kp[i].x, _kil), P[i].y + kalk[i], lerpf(P[i].z, _kp[i].z, _kil)); var F := Tq * D[i].slerp(_kd[i], _kil); _ik(q, i, k, U[i], h, F)
	return true
# iki kemikli bacak: bilek verilen yere gider, diz kalçayla ayağın arasına bakar
func _ik(q: Array[Quaternion], i: int, k: Quaternion, U: Array, h: Vector3, F: Quaternion) -> void:
	var A: Vector3 = U[0]; var B: Vector3 = U[1]; var C: Vector3 = U[2]; var v := B - A; var w := C - B; var a := v.length(); var c := w.length(); var d := h - A; var m := clampf(d.length(), absf(a - c) + .02, (a + c) * .998); var u := d.normalized()
	var fz := F * (U[5] as Quaternion).inverse(); var burk := wrapf(2 * atan2(fz.y, fz.w), -PI, PI) * .5; var o := (C - A).normalized(); var e := (v - o * v.dot(o)).rotated(Vector3.UP, burk); e = (e - u * e.dot(u)).normalized()
	var x := (a * a + m * m - c * c) / (2 * m); var v1 := u * x + e * sqrt(maxf(0, a * a - x * x)); var w1 := u * m - v1; var n0 := v.cross(w); var n1 := v1.cross(w1)
	if n0.length_squared() < 1e-7 or n1.length_squared() < 1e-7: return
	var Rt := (Kollar._eksen(v1, n1) * Kollar._eksen(v, n0).transposed()).get_rotation_quaternion() * (U[3] as Quaternion); var Rc := (Kollar._eksen(w1, n1) * Kollar._eksen(w, n0).transposed()).get_rotation_quaternion() * (U[4] as Quaternion)
	q[i * 4] = (k.inverse() * Rt).normalized(); q[i * 4 + 1] = (Rt.inverse() * Rc).normalized(); q[i * 4 + 2] = (Rc.inverse() * F).normalized()
