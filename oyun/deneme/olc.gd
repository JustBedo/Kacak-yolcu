# Hız ölçümü: kamera talim alanında dolaşır, her kalite için kare süreleri yazılır. -- deneme <sonuç klasörü>
extends Node3D
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var kl := a[1] if a.size() > 1 else "user://"; var t: Talim = load("res://talim.tscn").instantiate(); add_child(t); var o := t.oy; o.set_process(false); o.set_physics_process(false); var vp := get_viewport(); RenderingServer.viewport_set_measure_render_time(vp.get_viewport_rid(), true); DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED); Engine.max_fps = 0
	print("ekran kartı: ", RenderingServer.get_video_adapter_name(), " | çözünürlük: ", vp.get_visible_rect().size, " | pencere: ", DisplayServer.window_get_size())
	for i in 90: await get_tree().process_frame
	for k in 4:
		Ayarlar.d.kalite = k; Ayarlar.uygula(vp, t.ort); DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED); Engine.max_fps = 0
		for i in 60: await get_tree().process_frame
		var L := []; var G := []; var bas := Time.get_ticks_usec(); var son := bas; var ates := 0.0
		while Time.get_ticks_usec() - bas < 7000000:
			var u := (Time.get_ticks_usec() - bas) / 7e6 * TAU; o.kam.global_position = Vector3(sin(u) * 9, 1.63, cos(u) * 11); o.kam.look_at(Vector3(sin(u * 2) * 3, 1.3, -2)); await get_tree().process_frame; var n := Time.get_ticks_usec(); L.append((n - son) / 1000.0); G.append(RenderingServer.viewport_get_measured_render_time_gpu(vp.get_viewport_rid())); son = n
			if n - ates > 100000: ates = n; var p := t.w.isin(o.kam.global_position, o.kam.global_position - o.kam.global_basis.z * 40); if p: t.ef.carpma(p.position, p.normal, Dunya.malzeme(p)); t.ef.izmermi(o.kam.global_position, p.position)
		L.sort(); G.sort(); var or_: float = L.reduce(func(x, y): return x + y) / L.size(); print("%-11s ortalama %.0f kare/sn, en yavaş %%1: %.0f kare/sn, ekran kartı %.2f ms (orta), %.2f ms (%%99), çizim çağrısı %d, üçgen %d" % [Ayarlar.KALITE[k], 1000 / or_, 1000 / L[int(L.size() * .99)], G[G.size() / 2], G[int(G.size() * .99)], RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)])
		await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_jpg("%s/olc_%d.jpg" % [kl, k], .9)
	print("bitti"); get_tree().quit()
