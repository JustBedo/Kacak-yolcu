# Açılış denemesi: ana menü, sahneye geçiş, pencereyi kapatma. Yükleme donuyor mu, ne kadar sürüyor, oyun gerçekten kapanıyor mu?
# godot --path . res://deneme/acilis.tscn -- deneme [tashan|talim|oyun] [menüde kaç kare beklensin]
extends Node
func _ready() -> void: _oyna(get_tree(), OS.get_cmdline_user_args())
static func _oyna(t: SceneTree, a: PackedStringArray) -> void:
	var b := Time.get_ticks_msec(); var yaz := func(x: String): print("%6.1f sn  %s" % [(Time.get_ticks_msec() - b) / 1000.0, x])
	t.change_scene_to_file.call_deferred("res://ana.tscn"); await t.process_frame; await t.process_frame
	yaz.call("menü"); var bek := int(a[2]) if a.size() > 2 else 30
	for i in bek: await t.process_frame
	yaz.call("sahne seçildi"); t.change_scene_to_file("res://%s.tscn" % (a[1] if a.size() > 1 else "tashan")); var uzun := 0.0; var son := Time.get_ticks_msec()
	while true:
		await t.process_frame; uzun = maxf(uzun, (Time.get_ticks_msec() - son) / 1000.0); son = Time.get_ticks_msec()
		if t.current_scene is Sahne and t.current_scene.oy: break
	yaz.call("sahne açıldı, ekran kartı programları %.1f sn sürdü, en uzun kare %.1f sn" % [Derle.sure, uzun])
	var say := func() -> int: return RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_PIPELINE_COMPILATIONS_DRAW)
	var onc: int = say.call()
	for i in 6: await t.process_frame
	yaz.call("oynanıyor, çizerken derlenen program yüklemede %d, oyunda %d" % [onc, say.call() - onc]); yaz.call("pencere kapatılıyor"); t.root.propagate_notification(NOTIFICATION_WM_CLOSE_REQUEST)
