# Bütün betikleri yükler; hatalı olan varsa söyler. godot --headless --path oyun --script res://araclar/denetle.gd
extends SceneTree
func _init() -> void:
	var k := 0
	for d in ["res://kod", "res://deneme", "res://araclar"]:
		for f in DirAccess.get_files_at(d):
			if f.ends_with(".gd") and f != "denetle.gd":
				var s: Script = load(d + "/" + f)
				if s == null or not s.can_instantiate(): print("BOZUK ", d, "/", f); k += 1
	quit(1 if k else 0)
