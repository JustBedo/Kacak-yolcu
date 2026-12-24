class_name Dusme
extends RefCounted
# Ölünce düşen gövde: iskeletin ana kemiklerine fizik gövdeleri takılır, eldeki hız ve merminin itmesiyle serbest bırakılır.
# Eklem sınırları iskeletin duruş pozundan hesaplanır, o yüzden hangi harekette ölürse ölsün diz ve dirsek ters bükülmez
const KATMAN := 8 # yalnız haritaya çarpar
const SURE := 7.0 # en geç bu kadar sonra poz donar
# kemik, bağlı olduğu gövde, kütle, biçimler [[uç a, uç b, yarıçap, uçtan sonra]], eklem: koni [merkez yönü, salınım, burulma] ya da menteşe [en az, en çok bükülme]
const G := [
	["pelvis", -1, 13.0, [["thigh_l", "thigh_r", .115, .0]], []],
	["spine_01", 0, 9.0, [["spine_01", "spine_03", .120, .0]], [Vector3(0, 1, -.10), 20.0, 14.0]],
	["spine_03", 1, 17.0, [["spine_03", "neck_01", .130, -.06], ["upperarm_l", "upperarm_r", .085, -.03]], [Vector3(0, 1, -.12), 18.0, 14.0]],
	["head", 2, 5.5, [["head", "", .112, .09]], [Vector3(0, 1, -.15), 38.0, 34.0]],
	["upperarm_l", 2, 2.6, [["upperarm_l", "lowerarm_l", .050, .0]], [Vector3(-.55, -.62, -.56), 82.0, 40.0]],
	["lowerarm_l", 4, 2.2, [["lowerarm_l", "hand_l", .043, .08]], [4.0, 138.0]],
	["upperarm_r", 2, 2.6, [["upperarm_r", "lowerarm_r", .050, .0]], [Vector3(.55, -.62, -.56), 82.0, 40.0]],
	["lowerarm_r", 6, 2.2, [["lowerarm_r", "hand_r", .043, .08]], [4.0, 138.0]],
	["thigh_l", 0, 8.0, [["thigh_l", "calf_l", .078, .0]], [Vector3(-.20, -.86, -.46), 50.0, 22.0]],
	["calf_l", 8, 4.6, [["calf_l", "foot_l", .058, -.02], ["foot_l", "ball_l", .046, .05]], [2.0, 132.0]],
	["thigh_r", 0, 8.0, [["thigh_r", "calf_r", .078, .0]], [Vector3(.20, -.86, -.46), 50.0, 22.0]],
	["calf_r", 10, 4.6, [["calf_r", "foot_r", .058, -.02], ["foot_r", "ball_r", .046, .05]], [2.0, 132.0]]]
const BOLGE := {0: 3, 1: 2, 2: 1, 3: 8} # merminin değdiği bölge -> itilen gövde
var k: Karakter
var isk: Skeleton3D
var t := 0.0
var bitti := false
var _g: Array[RID] = []
var _e: Array[RID] = []
var _s: Array[RID] = []
var _kn := PackedInt32Array()
var _a: Array[Transform3D] = []
var _b: Array[Transform3D] = []
static var _bil := {} # iskelete göre bir kez hesaplanan biçimler ve eklem çerçeveleri
static func _cerceve(x: Vector3, y: Vector3) -> Basis: var a := x.normalized(); var c := a.cross(y).normalized(); return Basis(a, c.cross(a), c)
static func _hazirla(s: Skeleton3D) -> Dictionary:
	var d := {}; var R := func(a: String) -> Transform3D: return s.get_bone_global_rest(s.find_bone(a))
	for i in G.size():
		var q: Array = G[i]; var T: Transform3D = R.call(q[0]); var bic := []
		for z in q[3]:
			var a: Vector3 = R.call(z[0]).origin; var u: float = z[3]
			if z[1] == "": bic.append([0.0, z[2], T.affine_inverse() * Transform3D(Basis.IDENTITY, a + Vector3(0, u, 0))]); continue
			var b: Vector3 = R.call(z[1]).origin; var n := (b - a).normalized(); b += n * u; a -= n * minf(u, 0) * float(q[0] == "spine_03"); var c := _cerceve(n, Vector3.FORWARD if absf(n.z) < .9 else Vector3.UP); bic.append([a.distance_to(b), z[2], T.affine_inverse() * Transform3D(Basis(c.y, c.x, -c.z), (a + b) / 2)])
		var ek := []
		if q[1] >= 0:
			var U: Transform3D = R.call(G[q[1]][0]); var uc: String = q[3][0][1]; var yon := Vector3.UP if uc == "" or q[0].begins_with("spine") else ((R.call(uc) as Transform3D).origin - T.origin).normalized()
			if q[4].size() == 3: # koni: üst gövdede merkez yönü, altta kemiğin yönü
				var m: Vector3 = q[4][0].normalized(); var B := _cerceve(yon, Vector3.FORWARD if absf(yon.z) < .9 else Vector3.UP); var A := Basis(Quaternion(yon, m)) * B; ek = [U.basis.inverse() * A, T.basis.inverse() * B, q[4][1], q[4][2]]
			else: # menteşe: eksen z, bükülme artı yönde (motor sınırları ters işaretle alır)
				var ust: Vector3 = (T.origin - U.origin).normalized(); var ek_ := ust.cross(yon).normalized() if q[0].begins_with("lower") else Vector3(-1, 0, 0); var duz := ust.signed_angle_to(yon, ek_); var B := Basis(yon, ek_.cross(yon), ek_).orthonormalized(); ek = [U.basis.inverse() * B, T.basis.inverse() * B, deg_to_rad(q[4][0]) - duz, deg_to_rad(q[4][1]) - duz]
		d[i] = {"bic": bic, "ek": ek}
	return d
func _init(kr: Karakter, w: Dunya, h: Vector3, it: Vector3, bolge: int) -> void:
	k = kr; isk = k.isk; k.dondur(); k.silah.visible = false
	if _bil.is_empty(): _bil = _hazirla(isk)
	var ana := isk.global_transform; var gog := Vector3.ZERO
	for i in G.size():
		var b := isk.find_bone(G[i][0]); _kn.append(b); var T := (ana * isk.get_bone_global_pose(b)).orthonormalized(); var g := PhysicsServer3D.body_create(); _g.append(g); _a.append(T); _b.append(T)
		if i == 0: gog = T.origin + Vector3(0, .35, 0)
		PhysicsServer3D.body_set_mode(g, PhysicsServer3D.BODY_MODE_RIGID)
		for z in _bil[i].bic:
			var s := PhysicsServer3D.capsule_shape_create() if z[0] > 0 else PhysicsServer3D.sphere_shape_create(); PhysicsServer3D.shape_set_data(s, {"radius": z[1], "height": z[0] + z[1] * 1.7} if z[0] > 0 else z[1]); _s.append(s); PhysicsServer3D.body_add_shape(g, s, z[2])
		PhysicsServer3D.body_set_param(g, PhysicsServer3D.BODY_PARAM_MASS, G[i][2]); PhysicsServer3D.body_set_param(g, PhysicsServer3D.BODY_PARAM_FRICTION, .85); PhysicsServer3D.body_set_param(g, PhysicsServer3D.BODY_PARAM_BOUNCE, .02); PhysicsServer3D.body_set_param(g, PhysicsServer3D.BODY_PARAM_LINEAR_DAMP, .12); PhysicsServer3D.body_set_param(g, PhysicsServer3D.BODY_PARAM_ANGULAR_DAMP, 2.4)
		var orta: Vector3 = T * (_bil[i].bic[0][2] as Transform3D).origin; PhysicsServer3D.body_set_collision_layer(g, KATMAN); PhysicsServer3D.body_set_collision_mask(g, 1 if w.gorur(gog, orta) else 0) # duvarın içinde kalan kol takılmasın
		PhysicsServer3D.body_set_enable_continuous_collision_detection(g, true); PhysicsServer3D.body_set_space(g, w.rid); PhysicsServer3D.body_set_state(g, PhysicsServer3D.BODY_STATE_TRANSFORM, T); PhysicsServer3D.body_set_state(g, PhysicsServer3D.BODY_STATE_LINEAR_VELOCITY, h * .9)
	for i in G.size():
		var u: int = G[i][1]
		if u < 0: continue
		var q: Array = _bil[i].ek; var e := PhysicsServer3D.joint_create(); _e.append(e); var A := Transform3D(q[0], _a[u].affine_inverse() * _a[i].origin); var B := Transform3D(q[1], Vector3.ZERO)
		if G[i][4].size() == 3: PhysicsServer3D.joint_make_cone_twist(e, _g[u], A, _g[i], B); PhysicsServer3D.cone_twist_joint_set_param(e, PhysicsServer3D.CONE_TWIST_JOINT_SWING_SPAN, deg_to_rad(q[2])); PhysicsServer3D.cone_twist_joint_set_param(e, PhysicsServer3D.CONE_TWIST_JOINT_TWIST_SPAN, deg_to_rad(q[3]))
		else: PhysicsServer3D.joint_make_hinge(e, _g[u], A, _g[i], B); PhysicsServer3D.hinge_joint_set_flag(e, PhysicsServer3D.HINGE_JOINT_FLAG_USE_LIMIT, true); PhysicsServer3D.hinge_joint_set_param(e, PhysicsServer3D.HINGE_JOINT_LIMIT_LOWER, -q[3]); PhysicsServer3D.hinge_joint_set_param(e, PhysicsServer3D.HINGE_JOINT_LIMIT_UPPER, -q[2])
		PhysicsServer3D.joint_disable_collisions_between_bodies(e, true)
	if it: # mermi değdiği yeri, bir bölümüyle de göğsü iter
		var v: int = BOLGE.get(bolge, 2); PhysicsServer3D.body_apply_central_impulse(_g[v], it * (.45 if v == 3 else .7)); PhysicsServer3D.body_apply_central_impulse(_g[2], it * .55); PhysicsServer3D.body_apply_torque_impulse(_g[2], Vector3(randf_range(-1, 1), randf_range(-2.4, 2.4), randf_range(-1, 1)))
	PhysicsServer3D.body_set_param(_g[3], PhysicsServer3D.BODY_PARAM_ANGULAR_DAMP, 5.0)
func adim(dt: float) -> void: # her fizik adımında
	if bitti: return
	t += dt; var uyur := t > .6
	for i in _g.size(): _a[i] = _b[i]; _b[i] = PhysicsServer3D.body_get_state(_g[i], PhysicsServer3D.BODY_STATE_TRANSFORM); uyur = uyur and PhysicsServer3D.body_get_state(_g[i], PhysicsServer3D.BODY_STATE_SLEEPING)
	if uyur or t > SURE: bitti = true; ciz(1); _sil()
func ciz(f: float) -> void: # pozu iskelete yazar (f: iki fizik adımı arası)
	if _b.is_empty(): return
	var ters := isk.global_transform.affine_inverse()
	for i in _b.size():
		var T := ters * _a[i].interpolate_with(_b[i], f); var b := _kn[i]; var u := isk.get_bone_global_pose(isk.get_bone_parent(b)); var y := u.affine_inverse() * T; isk.set_bone_pose_rotation(b, y.basis.get_rotation_quaternion())
		if i == 0: isk.set_bone_pose_position(b, y.origin)
func _sil() -> void:
	for e in _e: PhysicsServer3D.free_rid(e)
	for g in _g: PhysicsServer3D.free_rid(g)
	for s in _s: PhysicsServer3D.free_rid(s)
	_e.clear(); _g.clear(); _s.clear()
func birak() -> void: _sil(); k.silah.visible = true
