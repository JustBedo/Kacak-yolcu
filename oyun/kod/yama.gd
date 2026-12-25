extends Node
# Küçük güncelleme: oyunun klasöründeki yama.pck asıl paketin üstüne biner. Değişen dosyalar oradan okunur, büyük paket yeniden indirilmez
func _init() -> void:
	var y := OS.get_executable_path().get_base_dir().path_join("yama.pck")
	if FileAccess.file_exists(y) and not ProjectSettings.load_resource_pack(y): push_error("yama.pck okunamadı")
