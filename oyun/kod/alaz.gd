class_name Alaz
extends Node3D
# Molotofun yanan bezi ve sol eldeki çakmağın alevi: birkaç küçük alev dili ve titreyen ışık. Elde, başkasının elinde ve havada kullanılır
var _d: MultiMeshInstance3D
var _c: MultiMeshInstance3D
var _i := OmniLight3D.new()
var _t := 0.0
var _y0 := Vector3.INF
var _r := Vector3.ZERO
var yanik := false
static func diller(L: Array, el: bool, hiz: float, guc: float) -> MultiMeshInstance3D: # L: [yer, en, boy, evre, yatıklık]
	var m := MultiMesh.new(); m.transform_format = MultiMesh.TRANSFORM_3D; m.use_custom_data = true; var q := QuadMesh.new(); q.size = Vector2.ONE; m.mesh = q; m.instance_count = L.size()
	for i in L.size(): m.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3(L[i][1], L[i][2], L[i][1])), L[i][0])); m.set_instance_custom_data(i, Color(L[i][3], 0, 1e6, L[i][4]))
	var o := MultiMeshInstance3D.new(); o.multimesh = m; o.material_override = Efekt._mal("alaz", {"gur": Efekt.gurultu(), "guc": guc, "hiz": hiz, "fov": Elde.ACI if el else 0.0}); o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; o.extra_cull_margin = 2; return o
func _init(nokta: Dictionary, el: bool) -> void:
	var a := _v(nokta.fitil); var b := _v(nokta.fitil2); var L := []
	for i in 5: var u := i / 4.0; L.append([a.lerp(b, u) + Vector3(0, -.012, 0), lerpf(.060, .044, u), lerpf(.105, .15, u), randf(), randf_range(-.12, .12)])
	_d = diller(L, el, 2.4, 2.4); add_child(_d)
	if nokta.has("alev"): _c = diller([[_v(nokta.alev), .016, .036, .3, 0.0]], el, 2.0, 2.6); add_child(_c); _c.visible = false
	_i.light_color = Color(1, .58, .22); _i.omni_range = 3.2; _i.omni_attenuation = 1.6; _i.light_energy = 0; _i.position = b + Vector3(0, .05, 0); _i.light_cull_mask = 0xFFFFF; add_child(_i); sondur()
static func _v(q: Array) -> Vector3: return Vector3(q[0], q[1], q[2])
func cakmak(a: bool) -> void:
	if _c: _c.visible = a; _c.material_override.set_shader_parameter(&"saat", 0.0); _t = 0
	set_process(true)
func yak(hemen := false) -> void: yanik = true; _t = 3.0 if hemen else 0.0; _d.visible = true; _i.visible = true; _y0 = Vector3.INF; set_process(true)
func sondur() -> void:
	yanik = false; _d.visible = false; _i.visible = false; set_process(false)
	if _c: _c.visible = false
func _process(dt: float) -> void:
	_t += dt; var p := global_position; var h := (p - _y0) / maxf(dt, .001) if _y0.is_finite() else Vector3.ZERO; _y0 = p; _r = _r.lerp((h * -.011).limit_length(.10), 1 - exp(-dt * 14))
	if yanik: _d.material_override.set_shader_parameter(&"saat", _t); _d.material_override.set_shader_parameter(&"ruzgar", _r); _i.light_energy = minf(1, _t * 3) * (.85 + .25 * sin(_t * 23) + .15 * sin(_t * 41 + 1))
	if _c and _c.visible:
		_c.material_override.set_shader_parameter(&"saat", _t + .3)
		if yanik and _t > .35: _c.visible = false
