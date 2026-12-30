# Gösterge çizimleri için ham veri: silahların yandan üçgenleri ve yürünebilir noktalar (atolye/ikon.py ve atolye/radar.py okur).
# godot --headless --path oyun --script res://araclar/cizim_al.gd -- <çıktı klasörü> <silah...>
extends SceneTree
func _init() -> void:
	var a := OS.get_cmdline_user_args(); var y: Yol = load(a[1] if a.size() > 1 and a[1].ends_with(".res") else "res://varlik/h_yol.res"); var f := FileAccess.open(a[0] + "/yol.bin", FileAccess.WRITE)
	for i in y.nokta.size(): f.store_buffer(PackedFloat32Array([y.nokta[i].x, y.nokta[i].y, y.nokta[i].z, y.uzak[i]]).to_byte_array())
	f.close()
	for ad in Array(a.slice(1)).filter(func(q): return not q.ends_with(".res")):
		var b: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://veri/s_%s.json" % ad))
		for g in b.gruplar.filter(func(q): return q != "fisek" or b.gruplar.has("sarjor")):
			var o: Mesh = load("res://varlik/s_%s_%s.res" % [ad, g]); f = FileAccess.open("%s/ikon_%s_%s.bin" % [a[0], ad, g], FileAccess.WRITE); f.store_buffer(o.get_faces().to_byte_array()); f.close()
	quit()
