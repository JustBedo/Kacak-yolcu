# Deneme: üçüncü şahıs hareketleri. -- <S|A|ikisi> <hızx,hızy,çuk,eğim[,silah[,hareket,an]];...> <çıktı> [yön°]
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); add_child(Ortam.new()); var L := []; var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.42, .38, .33); zm.roughness = .95; var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(60, 60); z.mesh = pm; z.material_override = zm; add_child(z)
	var P := a[1].split(";"); var i := 0; var yon := deg_to_rad(float(a[3]) if a.size() > 3 else 180.0)
	for p in P:
		var q := p.split(","); var k := Karakter.new(); add_child(k); k.takim(("S" if i % 2 == 0 else "A") if a[0] == "ikisi" else a[0]); k.sec(q[4] if q.size() > 4 else "kurt"); k.sirtta(OS.has_environment("SIRT")); k.hava = OS.has_environment("HAVA"); k.position = Vector3((i - (P.size() - 1) / 2.0) * 1.15, 0, 0); L.append([k, q]); i += 1
	var c := Camera3D.new(); add_child(c); c.fov = 24; var vp := get_viewport().get_visible_rect().size; var u := maxf((P.size() * 1.15 + .3) / (vp.x / vp.y), 2.1) / 2 / tan(deg_to_rad(12)); c.position = Vector3(-u * .10, 1.45, u); c.look_at(Vector3(0, .95, 0)); c.current = true
	get_viewport().disable_3d = true
	for f in 40: _adim(L, yon, 1 / 60.0); await get_tree().process_frame
	for l in L: if l[1].size() > 6: l[0].kol.oyna(l[1][5])
	if OS.has_environment("DON"): # DON=açı,süre,aralık: soldan sağa dönüşün art arda anları
		var D := OS.get_environment("DON").split_floats(","); var n := 0
		for l in L:
			for f in int(n * D[2] * 60): _adim([l], yon + D[0] * minf((f + 1) / 60.0 / D[1], 1), 1 / 60.0); l[0].agac.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL; l[0].agac.advance(1 / 60.0)
			l[0].agac.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL; l[0].kol._hiz = 0; n += 1
	for f in 400: # her biri kendi anında durur
		var biten := 0
		for l in L:
			if l[1].size() > 6 and l[0].kol._t < float(l[1][6]) and l[0].kol._k: _adim([l], yon, 1 / 60.0)
			else: l[0].agac.callback_mode_process = AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL; l[0].kol._hiz = 0; biten += 1
		if biten == L.size(): break
		await get_tree().process_frame
	get_viewport().disable_3d = false
	for f in 3: await get_tree().process_frame
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(a[2]); Derle.cik(get_tree())
func _adim(L: Array, yon: float, dt: float) -> void:
	for l in L: var q: PackedStringArray = l[1]; l[0].guncelle(dt, Basis(Vector3.UP, yon) * Vector3(float(q[0]), 0, -float(q[1])), yon, float(q[3]), float(q[2]))
