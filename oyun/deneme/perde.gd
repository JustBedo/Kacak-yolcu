extends Node
# Yükleme ekranının resmi: -- <çıktı.png> <resim no> [kod]
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Ayarlar.yukle(); Girdi.kur()
	if a.size() > 3:
		var s := Ag.new(); s.sahip = true; s.kurulum = {"kod": a[3]}; Ag.su = s
	get_viewport().disable_3d = true
	var p := Perde.new("TAŞHAN", "Bomba  ·  A ve B alanı", "res://doku/yukle_%s.jpg" % a[2]); add_child(p); p.oran(.62); p.yaz("Işık yerleştiriliyor")
	for i in 6: await get_tree().process_frame
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(a[1])
	Ag.su = null; get_tree().quit()
