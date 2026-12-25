# Güncellemeden sonraki "Yeniden başlat": oyun kapanıp aynı bağımsız değişkenlerle bir kez yeniden açılmalı
# GUNLUK=<dosya> [HARITA=1] godot --path . res://deneme/yeniden.tscn
extends Node3D
func _ready() -> void:
	var y: String = OS.get_environment("GUNLUK"); var f := FileAccess.open(y, FileAccess.READ_WRITE if FileAccess.file_exists(y) else FileAccess.WRITE); f.seek_end(); f.store_line("açıldı %d %s" % [OS.get_process_id(), " ".join(OS.get_cmdline_args())]); f.close()
	var n := FileAccess.get_file_as_string(y).count("açıldı")
	if OS.has_environment("HARITA") and n == 1: var h: Harita = await Harita.yukle(self); print("harita ", h != null)
	for i in 30: await get_tree().process_frame
	if n == 1: OS.set_restart_on_exit(true, OS.get_cmdline_args()); Derle.cik(get_tree())
	else: Derle.cik(get_tree())
