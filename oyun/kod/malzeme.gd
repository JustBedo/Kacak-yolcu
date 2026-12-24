class_name Malzeme
# Ortak malzemeler: aynı dokuyu kullanan her şey aynı malzemeyi paylaşır
static var _d := {}
static func doku(ad: String) -> Texture2D:
	return load("res://doku/%s.png" % ad)
static func al(ad: String, el := false) -> ORMMaterial3D:
	var k := ad + ("#el" if el else "")
	if _d.has(k): return _d[k]
	var m := ORMMaterial3D.new(); m.albedo_texture = doku(ad + "_renk"); m.orm_texture = doku(ad + "_orm"); m.normal_enabled = true; m.normal_texture = doku(ad + "_nor"); m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
	m.ao_light_affect = .35; m.roughness = 1.0; m.metallic = 1.0
	if ad.begins_with("fp_"): m.metallic_specular = .30 # kumaş ve mat deri: çevreyi parlak yansıtmasın
	if el: m.use_fov_override = true; m.fov_override = Elde.ACI; m.use_z_clip_scale = true; m.z_clip_scale = .12
	_d[k] = m; return m
static func ver(o: MeshInstance3D, el := false) -> void:
	var m := o.mesh
	for i in m.get_surface_count(): o.set_surface_override_material(i, al(m.surface_get_name(i), el))
