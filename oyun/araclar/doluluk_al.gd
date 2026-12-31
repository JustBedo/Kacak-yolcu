# Haritanın boşluk ızgarası: .25 m'lik hücrelerin ortaları arasında duvar var mı? Sis bulutu bununla yayılır, ışığını bununla bulur.
# godot --headless --path oyun --script res://araclar/doluluk_al.gd -- <tashan|talim>   ->  veri/d_<ad>.bin
extends SceneTree
const H := .25
func _initialize() -> void:
	for ad in OS.get_cmdline_user_args(): await _al(ad)
	quit()
func _al(ad: String) -> void:
	var k := Node3D.new(); root.add_child(k); var o: Vector3; var n: Vector3i
	if Haritalar.HEPSI.has(ad):
		Harita.sec(ad)
		for q in Harita.PARCA.filter(func(s): return not s.ends_with("ufuk")):
			var p: Node = load("res://varlik/h_%s.scn" % q).instantiate(); k.add_child(p)
			for g in p.find_children("*", "VisualInstance3D", true, false): g.queue_free()
		o = Vector3(0, -.5, 0); n = Vector3i(304, 48, 288) if ad == "tashan" else Vector3i(340, 60, 304)
		if ad == "halic": o = Vector3(0, -2.5, -4); n = Vector3i(304, 64, 304)
	else: var t := Talim.new(); k.add_child(t); o = Vector3(-15, -.5, -18); n = Vector3i(120, 28, 144)
	for i in 6: await physics_frame
	var w := Dunya.new(k.get_world_3d().direct_space_state, k.get_world_3d().space); var b := PackedByteArray(); b.resize(n.x * n.y * n.z); var t0 := Time.get_ticks_msec(); var say := 0
	var adim := [1, n.x, n.x * n.y]
	for e in 3: # her eksende ızgara çizgileri boyunca iki yönlü ışın: çarpılan yüzeyin iki yanındaki hücreler birbirine kapanır
		var f := (e + 1) % 3; var g := (e + 2) % 3
		for i in n[f]:
			for j in n[g]:
				var a := Vector3.ZERO; a[e] = 0; a[f] = i; a[g] = j; a = o + (a + Vector3.ONE * .5) * H; var c := a; c[e] = o[e] + (n[e] - .5) * H; var taban: int = i * adim[f] + j * adim[g]
				for yon in 2:
					var p := c if yon else a; var son := a if yon else c; var d := (son - p).normalized(); var m := 0
					while m < 400 and (son - p).dot(d) > .001:
						var r := w.isin(p, son)
						if r.is_empty(): break
						var u: float = (r.position[e] - o[e]) / H - .5; var h := floori(u)
						if h >= 0 and h < n[e] - 1: b[taban + h * adim[e]] |= 1 << e; say += 1
						p = r.position + d * .004; m += 1
	var s := b.compress(FileAccess.COMPRESSION_ZSTD); var dy := FileAccess.open("res://veri/d_%s.bin" % ad, FileAccess.WRITE)
	dy.store_buffer("DLK1".to_ascii_buffer()); for v in [o.x, o.y, o.z, H]: dy.store_float(v)
	for v in [n.x, n.y, n.z, s.size()]: dy.store_32(v)
	dy.store_buffer(s); dy.close(); print(ad, " ", n, " yüzey ", say, " ", s.size() / 1024, " KB ", Time.get_ticks_msec() - t0, " ms"); k.queue_free(); await process_frame
