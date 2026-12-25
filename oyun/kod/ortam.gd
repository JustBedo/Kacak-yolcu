class_name Ortam
extends Node3D
# Gökyüzü, güneş, sis ve renk ayarı
var e := Environment.new()
var gunes := DirectionalLight3D.new()
var huzme := false # güneşin havada görünen huzmeleri: yalnız Taşhan'da
const DON := 71.8 # gökyüzünü (ve güneşi) düşeyde döndürme: güneş haritanın güneydoğusunda
func _init(gok := "gok") -> void:
	var j: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://veri/%s.json" % gok)); var o := WorldEnvironment.new(); var s := Sky.new(); var m := PanoramaSkyMaterial.new()
	m.panorama = load("res://doku/%s.hdr" % gok); s.sky_material = m; s.radiance_size = Sky.RADIANCE_SIZE_256; e.background_mode = Environment.BG_SKY; e.sky = s; e.sky_rotation = Vector3(0, deg_to_rad(DON), 0); e.ambient_light_source = Environment.AMBIENT_SOURCE_SKY; e.ambient_light_energy = 1.0
	e.tonemap_mode = Environment.TONE_MAPPER_AGX; e.tonemap_exposure = 1.0; e.ssao_enabled = true; e.ssao_radius = .7; e.ssao_intensity = 2.2; e.ssao_power = 1.5; e.glow_enabled = true; e.glow_intensity = .35; e.glow_bloom = .02; e.glow_hdr_threshold = 1.4; o.environment = e; add_child(o)
	e.fog_enabled = true; e.fog_density = .0015; e.fog_light_color = Color(.63, .68, .74); e.fog_light_energy = .85; e.fog_sky_affect = 0.0; e.fog_aerial_perspective = .35; e.fog_sun_scatter = .12 # uzaklık pusu: 40 m'de %6, uzak tepelerde yarı yarıya
	e.volumetric_fog_density = .0045; e.volumetric_fog_albedo = Color(1, .96, .90); e.volumetric_fog_anisotropy = .55; e.volumetric_fog_length = 46; e.volumetric_fog_detail_spread = 1.6; e.volumetric_fog_ambient_inject = .04; e.volumetric_fog_sky_affect = 0.0; e.volumetric_fog_temporal_reprojection_enabled = true; e.volumetric_fog_temporal_reprojection_amount = .92
	gunes.transform = Transform3D.IDENTITY.looking_at(-Vector3(j.yon[0], j.yon[1], j.yon[2]).rotated(Vector3.UP, deg_to_rad(DON)), Vector3.UP); gunes.light_energy = 3.4; gunes.light_color = Color(1, .925, .81); gunes.light_angular_distance = .53; gunes.shadow_enabled = true; gunes.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS; gunes.directional_shadow_max_distance = 80; gunes.directional_shadow_blend_splits = true; gunes.shadow_bias = .03; gunes.shadow_normal_bias = 1.2; add_child(gunes)
