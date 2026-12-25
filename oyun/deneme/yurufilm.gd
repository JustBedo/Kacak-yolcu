# Yürüyüş şeridi: her satır bir hareket, her sütun aynı döngünün sonraki anı. Sayısal: basan ayağın kayması ve en alçak noktası
# -- <çıktı ya da -> "<hız,yön°,silah,çuk[,bakış°]>;..." [kamera açısı°] [sütun]
extends Node3D
const DT := 1 / 60.0
func _kur(q: PackedStringArray, tk: String) -> Karakter:
	var k := Karakter.new(); add_child(k); k.takim(tk); k.sec(q[2]); k.agac.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL; return k
func _yuru(k: Karakter, q: PackedStringArray, n: int) -> void:
	var a := deg_to_rad(float(q[1])); var h := Vector3(sin(a), 0, -cos(a)) * float(q[0])
	for i in n: k.guncelle(DT, h, 0.0, 0.0, float(q[3])); k.agac.advance(DT)
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var S := a[1].split(";"); var kam := deg_to_rad(float(a[2]) if a.size() > 2 else 90.0); var N := int(a[3]) if a.size() > 3 else 8
	if a[0] == "-": await olc(S); get_tree().quit(); return
	if OS.has_environment("GEC"): await gecis(a, S, kam, N); return
	add_child(Ortam.new()); var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.42, .38, .33); zm.roughness = .95; var vp := get_viewport(); vp.disable_3d = true
	var ust := Basis(Vector3.UP, kam); var L := []; var s := 0
	for x in S:
		var q := x.split(","); var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(80, 80); z.mesh = pm; z.material_override = zm; z.position.y = -s * 30.0; add_child(z)
		for j in N:
			var k := _kur(q, "S" if s % 2 == 0 else "A"); k.position = ust * Vector3((j - (N - 1) / 2.0) * 1.7, 0, 0) + Vector3(0, -s * 30.0, 0); L.append([k, q, j]); s += 0
		s += 1
	await get_tree().process_frame
	for l in L: _yuru(l[0], l[1], 45 + int(l[2] * .64 / N * 60)) # bir döngüye yakın süre boyunca eşit aralıklarla
	var c := Camera3D.new(); add_child(c); c.projection = Camera3D.PROJECTION_ORTHOGONAL; var b := vp.get_visible_rect().size; c.size = maxf(1.7 * N / (b.x / b.y), 2.1); c.current = true; vp.disable_3d = false; var R: Array[Image] = []
	for i in S.size():
		c.position = Vector3(0, .95 - i * 30.0, 0) + ust * Vector3(0, .5, 9); c.look_at(Vector3(0, .95 - i * 30.0, 0))
		for f in 4: await get_tree().process_frame
		await RenderingServer.frame_post_draw; R.append(vp.get_texture().get_image())
	var im := Image.create(R[0].get_width(), R[0].get_height() * R.size(), false, R[0].get_format())
	for i in R.size(): im.blit_rect(R[i], Rect2i(Vector2i.ZERO, R[i].get_size()), Vector2i(0, i * R[0].get_height()))
	im.save_png(a[0]); Derle.cik(get_tree())
func olc(S: PackedStringArray) -> void:
	var L := []
	for x in S: var q := x.split(","); L.append([_kur(q, "S"), q, {}])
	await get_tree().process_frame
	for l in L: _yuru(l[0], l[1], 60)
	for l in L:
		var k: Karakter = l[0]; var q: PackedStringArray = l[1]; var y := deg_to_rad(float(q[1])); var h := Vector3(sin(y), 0, -cos(y)) * float(q[0]); var sk := k.isk; var iz := {"l": [], "r": []}; var pel := []; var diz := {"l": [], "r": []}
		sk.skeleton_updated.connect(func():
			for t in ["l", "r"]: iz[t].append(k.global_transform * sk.get_bone_global_pose(sk.find_bone("ball_" + t)).origin); var A := sk.get_bone_global_pose(sk.find_bone("thigh_" + t)).origin; var B := sk.get_bone_global_pose(sk.find_bone("calf_" + t)).origin; var C := sk.get_bone_global_pose(sk.find_bone("foot_" + t)).origin; diz[t].append(rad_to_deg((A - B).angle_to(C - B)))
			pel.append(sk.get_bone_global_pose(sk.find_bone("pelvis")).origin))
		for i in 90: k.position += h * DT; _yuru(k, q, 1); await get_tree().process_frame
		var s := "%-26s" % ",".join(q)
		for t in ["l", "r"]:
			var P: Array = iz[t]; var alt := INF; var ust := -INF
			for p in P: alt = minf(alt, p.y); ust = maxf(ust, p.y)
			var kay := 0.0; var n := 0; var enk := 0.0
			for i in range(1, P.size()):
				if P[i].y < alt + .02 and P[i - 1].y < alt + .02: var d := Vector2(P[i].x - P[i - 1].x, P[i].z - P[i - 1].z).length() / DT; kay += d; enk = maxf(enk, d); n += 1
			s += "  %s: alt %.3f üst %.3f basış %%%d kayma %.2f/%.2f m/sn diz %.0f-%.0f" % [t, alt, ust, 100 * n / P.size(), kay / maxi(n, 1), enk, diz[t].min(), diz[t].max()]
		print(s, " kare ", iz.l.size())

# GEC=1: geçiş şeridi. Satır: "<yön1°>,<yön2°>,<hız1>,<hız2>,<bakış2°>,<silah>,<ilk an>,<aralık>": 1. saniyede geçiş başlar, .2 sn sürer. Sütunlar ardışık anlar (--fixed-fps 60 ile)
func gecis(a: PackedStringArray, S: PackedStringArray, kam: float, N: int) -> void:
	add_child(Ortam.new()); var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.42, .38, .33); zm.roughness = .95; var vp := get_viewport(); vp.disable_3d = true; var ust := Basis(Vector3.UP, kam); var L := []; var son := 0
	for i in S.size():
		var q := S[i].split(","); var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(80, 80); z.mesh = pm; z.material_override = zm; z.position.y = -i * 30.0; add_child(z)
		for j in N:
			var k := _kur(PackedStringArray(["", "", q[5]]), "S" if i % 2 == 0 else "A"); k.position = ust * Vector3((j - (N - 1) / 2.0) * 1.7, 0, 0) + Vector3(0, -i * 30.0, 0); var f := 60 + int((float(q[6]) + j * float(q[7])) * 60); L.append([k, q, f]); son = maxi(son, f)
	for f in son + 1:
		for l in L:
			var k: Karakter = l[0]; var q: PackedStringArray = l[1]
			if f > l[2]: k.isk.modifier_callback_mode_process = Skeleton3D.MODIFIER_CALLBACK_MODE_PROCESS_MANUAL; continue
			var u := clampf((f - 60) / 12.0, 0, 1); var h1 := Vector3(sin(deg_to_rad(float(q[0]))), 0, -cos(deg_to_rad(float(q[0])))) * float(q[2]); var h2 := Vector3(sin(deg_to_rad(float(q[1]))), 0, -cos(deg_to_rad(float(q[1])))) * float(q[3]); k.guncelle(DT, h1.lerp(h2, u), deg_to_rad(float(q[4])) * u, 0, 0); k.agac.advance(DT)
		await get_tree().process_frame
	var c := Camera3D.new(); add_child(c); c.projection = Camera3D.PROJECTION_ORTHOGONAL; var b := vp.get_visible_rect().size; c.size = maxf(1.7 * N / (b.x / b.y), 2.1); c.current = true; vp.disable_3d = false; var R: Array[Image] = []
	for i in S.size():
		c.position = Vector3(0, .95 - i * 30.0, 0) + ust * Vector3(0, .5, 9); c.look_at(Vector3(0, .95 - i * 30.0, 0))
		for f in 4: await get_tree().process_frame
		await RenderingServer.frame_post_draw; R.append(vp.get_texture().get_image())
	var im := Image.create(R[0].get_width(), R[0].get_height() * R.size(), false, R[0].get_format())
	for i in R.size(): im.blit_rect(R[i], Rect2i(Vector2i.ZERO, R[i].get_size()), Vector2i(0, i * R[0].get_height()))
	im.save_png(a[0]); Derle.cik(get_tree())
