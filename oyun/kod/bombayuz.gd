class_name BombaYuz
extends Node3D
# Bombanın canlı parçaları: yedi çizgili rakam göstergesi ve lamba. Bombanın "ekran" ve "led" noktalarına oturur
const KOD := "2580174" # kurarken basılan tuşlar (atolye/fp_c4.py: SIRA)
const EGIM := .1834 # panelin yatıklığı (atolye/c4.py: EG)
const BOY := Vector2i(168, 52) # nokta; 84 x 26 mm
const RAKAM := {"0": 63, "1": 6, "2": 91, "3": 79, "4": 102, "5": 109, "6": 125, "7": 7, "8": 127, "9": 111, "-": 64, " ": 0}
const ACIK := Color(1.0, .30, .10)
const SONUK := Color(.085, .030, .018)
const ZEMIN := Color(.022, .012, .010)
var _r := Image.create_empty(BOY.x, BOY.y, false, Image.FORMAT_RGB8)
var _t: ImageTexture
var _lamba: ORMMaterial3D
var _yazi := "?"
var _yanip := 0.0 # yanıp sönen yazının süresi
func _init(nokta: Dictionary, led: MeshInstance3D, el: bool) -> void:
	var m := StandardMaterial3D.new(); _yaz("-------"); _t = ImageTexture.create_from_image(_r); m.albedo_color = Color(.02, .02, .02); m.roughness = .22; m.emission_enabled = true; m.emission_texture = _t; m.emission_energy_multiplier = 1.6
	if el: _el(m)
	var e := MeshInstance3D.new(); var k := QuadMesh.new(); k.size = Vector2(.0835, .0255); e.mesh = k; e.material_override = m; e.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; e.rotation.x = EGIM - PI / 2; var p: Array = nokta.ekran; e.position = Vector3(p[0], p[1], p[2]) + e.basis.z * .0014; add_child(e); if el: e.extra_cull_margin = 2
	_lamba = Malzeme.al("w_c4", el).duplicate(); _lamba.emission = Color(1, .05, .02); _lamba.emission_energy_multiplier = 7; led.set_surface_override_material(0, _lamba)
func _el(m: BaseMaterial3D) -> void: m.use_fov_override = true; m.fov_override = Elde.ACI; m.use_z_clip_scale = true; m.z_clip_scale = .12
func yak(a: bool) -> void: _lamba.emission_enabled = a
func yaz(s: String) -> void: _yanip = 0; _goster(s)
func _goster(s: String) -> void: if s != _yazi: _yaz(s); _t.update(_r)
func _yaz(s: String) -> void:
	_yazi = s; _r.fill(ZEMIN); s = s.lpad(7, " "); var a := 21; var x0 := (BOY.x - 7 * a) / 2
	for i in 7:
		var b: int = RAKAM.get(s[i], 0); var x := x0 + i * a + 3; var g := 14; var y := 7; var u := 19; var k := 4 # g: rakamın eni, u: yarı boyu, k: çizgi
		var P := [Rect2i(x + 2, y, g - 4, k), Rect2i(x + g - k, y + 2, k, u - 3), Rect2i(x + g - k, y + u + 1, k, u - 3), Rect2i(x + 2, y + 2 * u - k, g - 4, k), Rect2i(x, y + u + 1, k, u - 3), Rect2i(x, y + 2, k, u - 3), Rect2i(x + 2, y + u - k / 2, g - 4, k)]
		for q in 7: _r.fill_rect(P[q], ACIK if b >> q & 1 else SONUK)
# kurma hareketinin anları
func olay(a: String) -> void:
	if a.begins_with("c4_tus"): yaz(KOD.left(int(a.trim_prefix("c4_tus")))); yak(false)
	elif a == "c4_onay": _yanip = .9
	elif a == "c4_anahtar": yaz("-------"); yak(true)
	elif a == "c4_al": yaz("-------"); yak(false)
func _process(dt: float) -> void:
	if _yanip > 0: _yanip -= dt; _goster(KOD if fmod(_yanip, .24) < .12 or _yanip <= 0 else " ")
