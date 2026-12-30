# Hız ölçümü: kamera sahnede dolaşır, her kalite için kare süreleri ve en yavaş yerler yazılır.
# [SAHNE=tashan] godot --path oyun res://deneme/olc.tscn -- deneme <sonuç klasörü> [kalite,kalite] [saniye]
extends Node3D
const TASHAN := [Vector3(31.7, 0, 58.3), Vector3(38.4, 0, 58), Vector3(38.4, 0, 38.6), Vector3(38.4, 1.8, 32), Vector3(38.4, 1.8, 24), Vector3(46.6, 1.8, 24.6), Vector3(51, 1.8, 24.6), Vector3(56.6, 3.6, 24.6), Vector3(58, 3.6, 17.6), Vector3(53.2, 2.6, 17.4), Vector3(51.6, 1.8, 13.4), Vector3(60, 1.8, 5.4), Vector3(69, 1.8, 9), Vector3(67.8, 1.8, 20), Vector3(67.8, 1.8, 40), Vector3(67.8, 0, 50), Vector3(67.8, 0, 60.6),
	Vector3(50, 0, 61.4), Vector3(28, 0, 60), Vector3(9, 0, 61.4), Vector3(9, 0, 50), Vector3(9, 0, 42.6), Vector3(16.2, 0, 42), Vector3(16.2, 0, 36), Vector3(16.2, 1.8, 30.6), Vector3(16.2, 1.8, 24), Vector3(12.4, 1.8, 17.6), Vector3(16.2, 1.8, 11.6), Vector3(23.6, 1.8, 13), Vector3(24, 1.8, 19.2), Vector3(33.6, 1.8, 19.2), Vector3(37.8, 1.8, 14), Vector3(37.8, 1.8, 7), Vector3(30.6, 1.8, 6.4)]
const KAMPUS := [Vector3(17, 0, 69), Vector3(8, 0, 66), Vector3(8, 0, 47), Vector3(8, 0, 40.6), Vector3(14.4, 0, 36.5), Vector3(14.4, 2.1, 27), Vector3(10, 2.1, 22), Vector3(21, 2.1, 8), Vector3(27, 2.1, 8), Vector3(42, 2.1, 8), Vector3(42, 2.1, 17), Vector3(36, 2.1, 22), Vector3(36, 2.1, 38), Vector3(40, 2.1, 39), Vector3(40, 0, 47), Vector3(42, 0, 58), Vector3(44, 0, 68), Vector3(69, 0, 66), Vector3(70, 0, 47), Vector3(70, 2.1, 38), Vector3(70, 2.1, 22), Vector3(63, 2.1, 19.5), Vector3(55, 2.1, 19.5), Vector3(48, 2.1, 20), Vector3(48, 2.1, 9), Vector3(57, 2.1, 8), Vector3(66, 2.1, 8)]
var TUR: Array = KAMPUS if OS.get_environment("HARITA") == "kampus" else TASHAN
var _u := [0.0]
func _yer(u: float) -> Vector3: # tur üzerinde u metre
	for i in TUR.size() - 1: if u <= _u[i + 1]: return TUR[i].lerp(TUR[i + 1], (u - _u[i]) / (_u[i + 1] - _u[i]))
	return TUR[-1]
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var kl := a[1] if a.size() > 1 else "user://"; var ad := OS.get_environment("SAHNE") if OS.has_environment("SAHNE") else "talim"; var t0 := Time.get_ticks_msec(); var t: Talim = load("res://%s.tscn" % ad).instantiate(); add_child(t)
	while t.oy == null: await get_tree().process_frame
	var o := t.oy; o.set_process(false); o.set_physics_process(false); var vp := get_viewport(); RenderingServer.viewport_set_measure_render_time(vp.get_viewport_rid(), true); DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED); Engine.max_fps = 0
	for i in TUR.size() - 1: _u.append(_u[-1] + TUR[i].distance_to(TUR[i + 1]))
	print("ekran kartı: ", RenderingServer.get_video_adapter_name(), " | çözünürlük: ", vp.get_visible_rect().size, " | pencere: ", DisplayServer.window_get_size(), " | yükleme %.1f sn, bunun %.1f sn'si ekran kartı programları" % [(Time.get_ticks_msec() - t0) / 1000.0, Derle.sure], " | ekran kartı belleği %d MB" % (RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_VIDEO_MEM_USED) / 1048576))
	for i in 90: await get_tree().process_frame
	var sn := (float(a[3]) if a.size() > 3 else (20.0 if ad == "tashan" else 7.0)) * 1e6
	for k in (Array(a[2].split(",")).map(func(x): return int(x)) if a.size() > 2 else range(4)):
		Ayarlar.d.kalite = k; Ayarlar.uygula(vp, t.ort); DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED); Engine.max_fps = 0
		o.kam.global_position = _yer(0) + Vector3(0, 1.63, 0)
		for i in 60: await get_tree().process_frame
		var L := []; var bas := Time.get_ticks_usec(); var son := bas; var ates := 0.0; var cc := 0; var uu := 0
		while Time.get_ticks_usec() - bas < sn:
			var u := (Time.get_ticks_usec() - bas) / sn
			if ad == "tashan":
				var m: float = u * _u[-1]; o.kam.global_position = _yer(m) + Vector3(0, 1.63, 0); var h := _yer(m + 2.5) - _yer(m); o.kam.rotation = Vector3(sin(u * 40) * .08, atan2(-h.x, -h.z) + sin(u * 60) * .5, 0) if h.length() > .1 else o.kam.rotation
			else: o.kam.global_position = Vector3(sin(u * TAU) * 9, 1.63, cos(u * TAU) * 11); o.kam.look_at(Vector3(sin(u * 2 * TAU) * 3, 1.3, -2))
			await get_tree().process_frame; var n := Time.get_ticks_usec(); L.append([(n - son) / 1000.0, RenderingServer.viewport_get_measured_render_time_gpu(vp.get_viewport_rid()), RenderingServer.viewport_get_measured_render_time_cpu(vp.get_viewport_rid()), o.kam.global_position]); son = n; cc = maxi(cc, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)); uu = maxi(uu, RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME))
			if n - ates > 100000: ates = n; var p := t.w.isin(o.kam.global_position, o.kam.global_position - o.kam.global_basis.z * 40); if p: t.ef.carpma(p.position, p.normal, Dunya.malzeme(p)); t.ef.izmermi(o.kam.global_position, p.position)
		var S := [[], [], []]
		for q in L: for i in 3: S[i].append(q[i])
		for q in S: q.sort()
		var or_: float = S[0].reduce(func(x, y): return x + y) / L.size(); var N := L.size()
		print("%-11s ortalama %.0f kare/sn, en yavaş %%1: %.0f kare/sn | kart orta %.2f ms, %%99 %.2f ms | işlemci orta %.2f ms, %%99 %.2f ms | en çok çizim çağrısı %d, üçgen %.1f M" % [Ayarlar.KALITE[k], 1000 / or_, 1000 / S[0][int(N * .99)], S[1][N / 2], S[1][int(N * .99)], S[2][N / 2], S[2][int(N * .99)], cc, uu / 1e6])
		print("   bellek: ekran kartı %.0f MB (doku %.0f, tampon %.0f), oyun %.0f MB" % [Performance.RENDER_VIDEO_MEM_USED, Performance.RENDER_TEXTURE_MEM_USED, Performance.RENDER_BUFFER_MEM_USED, Performance.MEMORY_STATIC].map(func(m): return Performance.get_monitor(m) / 1048576.0))
		if ad == "tashan": # en ağır bölgeler: 8 metrelik karelerde ekran kartı süresi
			var B := {}
			for q in L: var c := Vector2i(int(q[3].x / 8), int(q[3].z / 8)); if not B.has(c): B[c] = []; 
			for q in L: B[Vector2i(int(q[3].x / 8), int(q[3].z / 8))].append(maxf(q[1], q[2]))
			var K := B.keys().map(func(c): B[c].sort(); return [B[c][B[c].size() / 2], c]); K.sort_custom(func(x, y): return x[0] > y[0]); print("   en ağır yerler: ", ", ".join(K.slice(0, 5).map(func(q): return "(%d,%d) %.2f ms" % [q[1].x * 8 + 4, q[1].y * 8 + 4, q[0]])))
		await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_jpg("%s/olc_%d.jpg" % [kl, k], .9)
	print("bitti"); Derle.cik(get_tree())
