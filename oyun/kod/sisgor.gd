class_name SisGor
extends MeshInstance3D
# Sis bulutunun görüntüsü: hacim kutusu ve yere düşürdüğü gölge
var s: Sis
var _m: ShaderMaterial
var _g: MultiMeshInstance3D
var _kuruldu := false
static var kalite := 1.0
func _init(sis: Sis) -> void: s = sis; cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; visible = false
func _kur() -> void:
	_kuruldu = true; var a := s.k.a; var b := s.k.b; var o := BoxMesh.new(); o.size = b - a; mesh = o; position = (a + b) / 2; sorting_offset = 1.5
	_m = Efekt._mal("sis", {"hacim": s.k.doku, "gur": Efekt.gurultu(), "kok": s.k.kok, "boy": Vector3(Sis.SX, Sis.SY, Sis.SZ) * Sis.H, "ka": a, "kb": b, "kenar": Sis.KENAR, "gunes": Sis.gunes, "adim": kalite}); material_override = _m
	var g := MultiMesh.new(); g.transform_format = MultiMesh.TRANSFORM_3D; var q := SphereMesh.new(); q.radius = .82; q.height = 1.64; q.radial_segments = 10; q.rings = 5; g.mesh = q; g.instance_count = s.k.golge.size()
	for i in s.k.golge.size(): g.set_instance_transform(i, s.k.golge[i])
	g.visible_instance_count = 0; _g = MultiMeshInstance3D.new(); _g.multimesh = g; _g.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY; _g.top_level = true; add_child(_g); _g.global_transform = Transform3D.IDENTITY; visible = true
func guncelle(t: float) -> bool: # false: bitti
	if t >= s.son: return false
	if not s.k.isikli: return true
	if not _kuruldu: _kur()
	s.eskit(t); var c := s.cephe(t); _m.set_shader_parameter(&"cephe", c); _m.set_shader_parameter(&"sol", s.sol(t)); _m.set_shader_parameter(&"saat", t - s.bas); _g.multimesh.visible_instance_count = int(_g.multimesh.instance_count * clampf((c / s.k.c) ** 3, 0, 1) * clampf(s.sol(t) * 1.6, 0, 1))
	var A := PackedVector4Array(); var B := PackedVector4Array(); var K := PackedVector4Array(); var G := Vector4.ZERO
	for h in s.dl:
		var g := Sis.guc(h, t)
		if h.kure:
			if K.size() < 4: G[K.size()] = g; K.append(Vector4(h.a.x, h.a.y, h.a.z, h.r))
		else: A.append(Vector4(h.a.x, h.a.y, h.a.z, h.r)); B.append(Vector4(h.b.x, h.b.y, h.b.z, g))
	_m.set_shader_parameter(&"tun_say", A.size()); A.resize(16); B.resize(16); K.resize(4); _m.set_shader_parameter(&"tun_a", A); _m.set_shader_parameter(&"tun_b", B); _m.set_shader_parameter(&"kure", K); _m.set_shader_parameter(&"kure_guc", G); return true
