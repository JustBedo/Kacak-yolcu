# Açılış denemesi: ana menü, sahneye geçiş, pencereyi kapatma. Yükleme donuyor mu, ne kadar sürüyor, oyun gerçekten kapanıyor mu?
# godot --path . res://deneme/acilis.tscn -- deneme [tashan|talim|oyun] [menüde kaç kare beklensin] [ayir: çizerken derlenen programları hangi düğümün istediğini bulur]
extends Node
func _ready() -> void: _oyna(get_tree(), OS.get_cmdline_user_args())
static func _oyna(t: SceneTree, a: PackedStringArray) -> void:
	var b := Time.get_ticks_msec(); var yaz := func(x: String): print("%6.1f sn  %s" % [(Time.get_ticks_msec() - b) / 1000.0, x])
	t.change_scene_to_file.call_deferred(OS.get_environment("ANA") if OS.has_environment("ANA") else "res://ana.tscn"); await t.process_frame; await t.process_frame
	if "provasiz" in a: Isitma._biten.append(Vector3(41.5, 3.2, 19))
	yaz.call("menü"); var bek := int(a[2]) if a.size() > 2 else 30
	for i in bek: await t.process_frame
	yaz.call("sahne seçildi"); t.change_scene_to_file("res://%s.tscn" % (a[1] if a.size() > 1 else "tashan")); var uzun := 0.0; var son := Time.get_ticks_msec()
	while true:
		await t.process_frame; uzun = maxf(uzun, (Time.get_ticks_msec() - son) / 1000.0); son = Time.get_ticks_msec()
		if t.current_scene is Sahne and t.current_scene.oy: break
	yaz.call("sahne açıldı, ekran kartı programları %.1f sn sürdü, en uzun kare %.1f sn" % [Derle.sure, uzun])
	var say := func() -> int: return RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_PIPELINE_COMPILATIONS_DRAW)
	if "ayir" in a: await _ayir(t, say)
	var onc: int = say.call()
	for i in 6:
		await t.process_frame; var vr := t.root.get_viewport_rid(); var RS := RenderingServer
		if "kare" in a: printerr("  kare %d: örgü %d yüzey %d ÇİZİM %d özel %d, görünen nesne %d çizim %d, gölge nesne %d çizim %d" % ([i] + [7, 8, 9, 10].map(func(k): return RS.get_rendering_info(k)) + [[0, 0], [0, 2], [1, 0], [1, 2]].map(func(q): return RS.viewport_get_render_info(vr, q[0], q[1]))))
	if "bellek" in a: await _bellek(t)
	yaz.call("oynanıyor, çizerken derlenen program yüklemede %d, oyunda %d" % [onc, say.call() - onc]); yaz.call("pencere kapatılıyor"); t.root.propagate_notification(NOTIFICATION_WM_CLOSE_REQUEST)
static func _ayir(t: SceneTree, say: Callable) -> void: # her düğüm, haritada her malzeme sırayla görünür olur
	var s := t.current_scene; var L := []; var H := {}
	for c in s.get_children():
		if c is Harita:
			for m: GeometryInstance3D in c.find_children("*", "GeometryInstance3D", true, false):
				var o: Mesh = m.multimesh.mesh if m is MultiMeshInstance3D else m.mesh if m is MeshInstance3D else null; var y: Material = m.material_override if m.material_override else m.get_active_material(0) if m is MeshInstance3D and o and o.get_surface_count() else null
				var k := "%s %s%s%s" % [m.get_class().left(10), Harita._m.find_key(y) if y in Harita._m.values() else str(y), " ışıklı" if m.gi_mode == GeometryInstance3D.GI_MODE_STATIC else "", " gölge%d" % m.cast_shadow]
				if not H.has(k): H[k] = []
				H[k].append(m); m.visible = false
			for k in H: L.append([k, H[k]])
		elif c is Node3D and c.visible and not c is Light3D: L.append([str(c.name), [c]]); c.visible = false
	var hep := func() -> Array: return [7, 8, 9, 10].map(func(k): return RenderingServer.get_rendering_info(k))
	for c in [["boş", []]] + L: # örgü, yüzey: önceden istenen; çizim: o an derlenen; özel: sonradan özelleşen
		var o: Array = hep.call(); var b := Time.get_ticks_msec()
		for m in c[1]: m.visible = true
		await t.process_frame; await RenderingServer.frame_post_draw; var f: Array = hep.call(); f = range(4).map(func(k): return f[k] - o[k])
		printerr("  örgü %d yüzey %d ÇİZİM %d özel %d  %s (%d) %d ms" % (f + [c[0], c[1].size(), Time.get_ticks_msec() - b]))
		for m in c[1]: m.visible = false
static func _bellek(t: SceneTree) -> void: # her kalite basamağında ekran kartı belleği
	var mb := func() -> Array: return [Performance.RENDER_VIDEO_MEM_USED, Performance.RENDER_TEXTURE_MEM_USED, Performance.RENDER_BUFFER_MEM_USED, Performance.MEMORY_STATIC].map(func(m): return Performance.get_monitor(m) / 1048576.0)
	for k in 4:
		Ayarlar.d.kalite = k; Ayarlar.uygula(t.root, t.current_scene.ort)
		for i in 4: await t.process_frame
		printerr("  %s: ekran kartı %.0f MB (doku %.0f, tampon %.0f), oyun %.0f MB" % ([Ayarlar.KALITE[k]] + mb.call()))
