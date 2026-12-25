# Bacak geçişleri (sayısal): ayağın gövdeye göre bir karedeki en büyük yer değişimi. 5.46 m/sn'de düz koşuda 9 cm; 13 cm'yi geçmemeli
# godot --headless --fixed-fps 60 --path oyun res://deneme/yurugecis.tscn -- [silah] [yalnız geçişler]
extends Node3D
const DT := 1 / 60.0
var k: Karakter
var _son := {}
var enb := 0.0
var enba := 0.0
var yer := ""
var _ad := ""
func _an(ad: String) -> void:
	var s := k.isk
	for t in ["l", "r"]:
		var p := s.get_bone_global_pose(s.find_bone("ball_" + t)); var c := s.get_bone_global_pose(s.find_bone("calf_" + t))
		if _son.has(t):
			var d: float = (p.origin - _son[t][0].origin).length(); if d > enb: enb = d; yer = ad
			enba = maxf(enba, rad_to_deg((c.basis.get_rotation_quaternion()).angle_to(_son[t][1].basis.get_rotation_quaternion())))
		_son[t] = [p, c]
func yuru(ad: String, n: int, hiz: Callable, yaw := Callable()) -> void:
	for i in n: k.guncelle(DT, hiz.call(i / float(n)), yaw.call(i / float(n)) if yaw else 0.0, 0.0, 0.0); k.agac.advance(DT); _ad = "%s %.2f" % [ad, i / float(n)]; await get_tree().process_frame
func dene(ad: String, bas: Vector3, son: Vector3, sn := .2, y0 := 0.0, y1 := 0.0) -> void:
	_son = {}; await yuru("önce", 50, func(_u): return bas, func(_u): return y0); enb = 0; enba = 0; yer = ""
	await yuru("geçiş", maxi(1, int(sn * 60)), func(u): return bas.lerp(son, u), func(u): return lerpf(y0, y1, u)); await yuru("sonra", 40, func(_u): return son, func(_u): return y1)
	print("%-34s ayak %5.1f cm/kare  baldır %5.1f°/kare  %s%s" % [ad, enb * 100, enba, yer, "   <<<" if enb > .13 else ""])
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); k = Karakter.new(); add_child(k); k.takim("S"); k.sec(a[0] if a else "kurt"); k.agac.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL; k.isk.skeleton_updated.connect(func(): _an(_ad))
	await get_tree().process_frame; var V := 5.46; var y := func(d: float, v := V) -> Vector3: return Vector3(sin(deg_to_rad(d)), 0, -cos(deg_to_rad(d))) * v
	for v in ([] if a.size() > 1 else [5.46, 2.84]):
		for d in [0, 45, 90, 100, 112, 124, 135, 157, 180, 202, 225, 248, 270, 292, 315]: await dene("sabit %d° %.2f" % [d, v], y.call(d, v), y.call(d, v))
	await dene("ileri -> geri", y.call(0), y.call(180)); await dene("geri -> ileri", y.call(180), y.call(0)); await dene("sağ -> sol", y.call(90), y.call(270), .25); await dene("sol -> sağ", y.call(270), y.call(90), .25)
	await dene("sağ -> geri sağ", y.call(90), y.call(135)); await dene("geri sağ -> sağ", y.call(135), y.call(90)); await dene("ileri sağ -> geri sol", y.call(45), y.call(225)); await dene("ileri -> sağ", y.call(0), y.call(90))
	await dene("dur -> koş", Vector3.ZERO, y.call(0)); await dene("koş -> dur", y.call(0), Vector3.ZERO, .3); await dene("yan -> dur", y.call(90), Vector3.ZERO, .3); await dene("koşarken 180° dön", y.call(0), y.call(180), .3, 0, PI)
	for q in [["serce", "tüfek -> tabanca"], ["bicak", "tabanca -> bıçak"], ["kurt", "bıçak -> tüfek"], ["c4", "tüfek -> bomba"], ["kurt", "bomba -> tüfek"]]: # koşarken silah değişince adım yarıda kesilmemeli
		for d in [0.0, 137.0, 90.0]:
			var ilk := k.ad; _son = {}; await yuru("önce", 47, func(_u): return y.call(d)); enb = 0; enba = 0; yer = ""; k.sec(q[0]); await yuru("sonra", 50, func(_u): return y.call(d))
			print("%-34s ayak %5.1f cm/kare  baldır %5.1f°/kare  %s%s" % ["%s, %d°" % [q[1], int(d)], enb * 100, enba, yer, "   <<<" if enb > .13 else ""])
			if d < 100 and d > 80: break
			k.sec(ilk); await yuru("ara", 20, func(_u): return y.call(d))
	for d in [0.0, 137.0, -1.0]: # zıplayış ve iniş; -1: yerinde
		var h: Vector3 = y.call(d) if d >= 0 else Vector3.ZERO; _son = {}; await yuru("önce", 50, func(_u): return h); enb = 0; enba = 0; yer = ""; k.hava = true; await yuru("havada", 40, func(_u): return h); var e1 := enb; enb = 0; k.hava = false; await yuru("indi", 45, func(_u): return h)
		print("%-34s ayak kalkışta %5.1f, inişte %5.1f cm/kare  baldır %5.1f°/kare  %s" % ["zıpla %d°" % int(d), e1 * 100, enb * 100, enba, yer])
	await dene("yerinde 90° dön", Vector3.ZERO, Vector3.ZERO, .3, 0, PI / 2); await dene("yerinde 180° dön", Vector3.ZERO, Vector3.ZERO, .5, 0, PI * .99); get_tree().quit()
