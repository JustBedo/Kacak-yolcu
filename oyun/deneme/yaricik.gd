# Yükleme bitmeden menüye dönme: 3B çizim kapalı kalmamalı, sonraki sahne düzgün açılmalı. godot --headless --path . res://deneme/yaricik.tscn -- deneme
extends Node
func _ready() -> void: _oyna(get_tree())
static func _oyna(t: SceneTree) -> void:
	for y in ["oyun", "tashan", "talim"]:
		for k in [1, 12, 40]:
			t.change_scene_to_file.call_deferred("res://%s.tscn" % y)
			for i in k: await t.process_frame
			var ara := t.root.disable_3d; t.change_scene_to_file("res://ana.tscn")
			for i in 3: await t.process_frame
			print(y, " ", k, " kare sonra çıkıldı: yüklerken 3B ", "kapalı" if ara else "açık", ", menüde ", "KAPALI" if t.root.disable_3d else "açık")
	t.change_scene_to_file("res://talim.tscn"); while not (t.current_scene is Sahne and t.current_scene.oy): await t.process_frame
	print("talim açıldı, 3B ", "KAPALI" if t.root.disable_3d else "açık"); Derle.cik(t)
