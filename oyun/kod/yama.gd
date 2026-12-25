extends Node
# Küçük güncelleme: oyunun klasöründeki yama<taban>.pck asıl paketin üstüne biner. Değişen dosyalar oradan okunur, büyük paket yeniden indirilmez
const TABAN := 1 # büyük paketin sürümü: yeni büyük paket çıkınca artar, eskisi için yapılmış yama ona binmez
static func yol(ek := ".pck") -> String: return OS.get_executable_path().get_base_dir().path_join("yama%d%s" % [TABAN, ek])
func _init() -> void:
	if FileAccess.file_exists(yol(".yeni")): DirAccess.remove_absolute(yol()); DirAccess.rename_absolute(yol(".yeni"), yol()) # oyun açıkken inmişti, yerine şimdi konur
	if FileAccess.file_exists(yol()) and not ProjectSettings.load_resource_pack(yol()): push_error("güncelleme okunamadı"); DirAccess.remove_absolute(yol())
func _ready() -> void: get_tree().auto_accept_quit = false
func _notification(n: int) -> void: # pencere kapatıldı
	if n == NOTIFICATION_WM_CLOSE_REQUEST: load("res://kod/derle.gd").cik(get_tree())
