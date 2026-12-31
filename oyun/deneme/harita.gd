# Haritadan resim çeker: -- deneme <önek> <parça,parça> <x,y,z,hx,hy,hz[,fov]; ...>
extends Node3D
func _ready() -> void:
	if OS.has_environment("HARITA"): Harita.sec(OS.get_environment("HARITA"))
	var a := OS.get_cmdline_user_args(); var o := Ortam.new(); add_child(o); var h := Harita.new(a[2].split(",")); add_child(h)
	get_viewport().use_occlusion_culling = not OS.has_environment("PERDESIZ"); var k := Camera3D.new(); add_child(k); k.current = true; k.near = .05; k.far = 600; Ayarlar.yukle(); Ayarlar.d.kalite = int(OS.get_environment("KALITE")) if OS.has_environment("KALITE") else 2; Ayarlar.uygula(get_viewport(), o); var n := 0; print("hazır ", Time.get_ticks_msec()); if a.size() > 4: get_viewport().debug_draw = int(a[4]) as Viewport.DebugDraw
	if OS.has_environment("KEDI"): seed(int(OS.get_environment("KEDI"))); Kedi.kur(self, null, Dunya.new(get_world_3d().direct_space_state, get_world_3d().space), func() -> Array: return [])
	for s in a[3].split(";"):
		var q := s.split_floats(","); k.position = Vector3(q[0], q[1], q[2]); k.look_at(Vector3(q[3], q[4], q[5])); k.fov = q[6] if q.size() > 6 else 58.7
		if OS.has_environment("YANSIMA"):
			var y := h.yansima(k.position); k.far = 1.
			for i in y * 15 + 4: await get_tree().process_frame
			k.far = 600.; print("yansıma ", y, " ", Time.get_ticks_msec())
		for i in 2: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s%d.png" % [a[1], n]); n += 1; print(n, " ", Time.get_ticks_msec())
	print("üçgen ", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME), " çizim ", RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)); get_tree().quit()
