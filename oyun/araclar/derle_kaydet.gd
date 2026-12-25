# Kodla kurulan malzeme çeşitlerini ve oyunun kendi gölgelendiricilerini varlik/derle/ içine malzeme olarak yazar. Paket çıkarılırken motor
# ekran kartı programlarını yalnız paketteki malzemeler için önceden derler; bu örnekler sayesinde ilk açılışta derlenecek bir şey kalmaz.
# Malzeme.turler() ya da golge/ değişince, paketten önce de her zaman çalıştırılır:
# godot --headless --path . --script res://araclar/derle_kaydet.gd
extends SceneTree
const YER := "res://varlik/derle/"
func _init() -> void:
	DirAccess.make_dir_recursive_absolute(YER); var L := {}; var T: Array = load("res://kod/malzeme.gd").turler()
	for i in T.size(): L["m%02d" % i] = T[i]
	for f in DirAccess.get_files_at("res://golge"):
		if f.ends_with(".gdshader"): var m := ShaderMaterial.new(); m.shader = load("res://golge/" + f); L["g_" + f.get_basename()] = m
	L.gok = PanoramaSkyMaterial.new()
	for f in DirAccess.get_files_at(YER):
		if not L.has(f.get_basename()): DirAccess.remove_absolute(YER + f)
	for k in L:
		var h := ResourceSaver.save(L[k], YER + k + ".res")
		if h: print(k, " ", error_string(h))
	print(L.size(), " malzeme yazıldı"); quit()
