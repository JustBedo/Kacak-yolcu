class_name Alev
extends Node3D
# Namlu alevi: namlu ekseninde iki çapraz dil ve önden bir yıldız; birkaç kare görünür
var _d: Array[MeshInstance3D] = []
var _t := 0.0
const SURE := .045
func _init(el := false, katman := 1) -> void:
	var m := Efekt._mal("alev", {"doku": Efekt._t("e_alev"), "fov": Elde.ACI if el else 0.0})
	for i in 3:
		var o := MeshInstance3D.new(); var q := QuadMesh.new(); q.size = Vector2.ONE; o.mesh = q; o.material_override = m; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; o.layers = katman; o.extra_cull_margin = 2; add_child(o); _d.append(o)
	visible = false; set_process(false)
func yak(boy: float) -> void:
	var L := boy * randf_range(.75, 1.25); var a := randf() * TAU
	for i in 2: # u ekseni -z boyunca
		var y := Vector3(cos(a + i * PI / 2), sin(a + i * PI / 2), 0); _d[i].transform = Transform3D(Basis(Vector3(0, 0, -L), y * L * .62, Vector3(0, 0, -1).cross(y)), Vector3(0, 0, -L * .47))
	var b := boy * randf_range(.55, .9); _d[2].transform = Transform3D(Basis(Vector3.BACK, randf() * TAU).scaled(Vector3(b, b, b)), Vector3(0, 0, -.02)); var k := randi() % 4
	for i in 3: _d[i].set_instance_shader_parameter(&"kare", Vector4((k + i) % 4, 0 if i < 2 else 1, 1.0 if i < 2 else .55, 0))
	_t = SURE; visible = true; set_process(true)
func _process(dt: float) -> void:
	_t -= dt
	if _t <= 0: visible = false; set_process(false)
