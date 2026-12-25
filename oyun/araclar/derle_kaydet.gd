# Kodla kurulan malzeme çeşitlerini varlik/derle/ içine yazar. Paket çıkarılırken motor ekran kartı programlarını yalnız paketteki
# malzemeler için önceden derler; bu örnekler sayesinde oyunun ilk açılışında derlenecek bir şey kalmaz. Malzeme.turler() değişince yeniden çalıştır:
# godot --headless --path . --script res://araclar/derle_kaydet.gd
extends SceneTree
func _init() -> void:
	DirAccess.make_dir_recursive_absolute("res://varlik/derle"); var L: Array = load("res://kod/malzeme.gd").turler()
	for i in L.size(): print(i, " ", error_string(ResourceSaver.save(L[i], "res://varlik/derle/m%02d.res" % i)))
	quit()
