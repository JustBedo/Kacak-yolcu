class_name Malzeme
# Ortak malzemeler: aynı dokuyu kullanan her şey aynı malzemeyi paylaşır
static var _d := {}
static func doku(ad: String) -> Texture2D:
	return Depo.al("res://doku/%s.png" % ad)
static func al(ad: String, el := false) -> BaseMaterial3D:
	var k := ad + ("#el" if el else "")
	if _d.has(k): return _d[k]
	if ad.begins_with("saydam_"): return _saydam(k, ad, el)
	var m := _orm(el); m.albedo_texture = doku(ad + "_renk"); m.orm_texture = doku(ad + "_orm"); m.normal_texture = doku(ad + "_nor")
	if ad.begins_with("fp_"): m.metallic_specular = .30 # kumaş ve mat deri: çevreyi parlak yansıtmasın
	_d[k] = m; return m
static func tonlu(ad: String, ton: Color) -> BaseMaterial3D: # aynı dokunun hafif renklendirilmişi: program aynıdır, yeniden derlenmez
	if ton == Color.WHITE: return al(ad)
	var k := ad + "#" + ton.to_html(false)
	if not _d.has(k): var m: BaseMaterial3D = al(ad).duplicate(); m.albedo_color = ton; _d[k] = m
	return _d[k]
static func _orm(el: bool) -> ORMMaterial3D:
	var m := ORMMaterial3D.new(); m.normal_enabled = true; m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC; m.ao_light_affect = .35; m.roughness = 1.0; m.metallic = 1.0
	if el: elde(m)
	return m
static func elde(m: BaseMaterial3D) -> void: m.use_fov_override = true; m.fov_override = Elde.ACI; m.use_z_clip_scale = true; m.z_clip_scale = .12 # birinci şahısta kendi görüş açısı var, duvara girmez
# Kodla kurulan malzeme çeşitlerinden dokusuz birer örnek: programları önceden hazırlanır (bkz. Derle, araclar/derle_kaydet.gd)
static func turler() -> Array[Material]:
	var L: Array[Material] = []
	for el in [false, true]:
		for isik in [false, true]: var m := _orm(el); m.emission_enabled = isik; L.append(m)
		L.append_array([al("saydam_cam", el), al("saydam_benzin", el), BombaYuz.ekran(el)])
	for i in 3: var m := StandardMaterial3D.new(); m.cull_mode = BaseMaterial3D.CULL_DISABLED if i == 1 else BaseMaterial3D.CULL_BACK; m.emission_enabled = i == 2; L.append(m)
	return L
# molotofun şişesi ve içindeki benzin
static func _saydam(k: String, ad: String, el: bool) -> BaseMaterial3D:
	var m := StandardMaterial3D.new(); m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; var cam := ad == "saydam_cam"
	m.albedo_color = Color(.10, .30, .17, .42) if cam else Color(.42, .17, .02, .80); m.roughness = .05 if cam else .12; m.metallic_specular = .85 if cam else .5; m.render_priority = 1 if cam else 0
	if cam: m.rim_enabled = true; m.rim = .55; m.rim_tint = .4
	if el: elde(m)
	_d[k] = m; return m
static func ver(o: MeshInstance3D, el := false) -> void:
	var m := o.mesh; o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC # haritanın pişmiş ışığını bulunduğu yerden alır: kemer altında kararır, güneşte açılır
	for i in m.get_surface_count(): o.set_surface_override_material(i, al(m.surface_get_name(i), el))
