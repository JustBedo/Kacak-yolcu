# "Silahlarım" sayfasının resmi: -- <önek> <silah> <kaplama no> [desen] [aşınma]; ayar dosyasına dokunmaz
extends Node
const Olay := preload("res://deneme/olay.gd")
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var m: Control = load("res://ana.tscn").instantiate(); add_child(m); var ol := Olay.new(m); var saklanan: Dictionary = Ayarlar.d.duplicate(true); Ayarlar.d.kap = {"kurt": 10211, "pars": 61216, "kartal": 30613, "sahin": 51015, "bicak": 91814, "serce": 81613}
	await ol.bekle(4); await ol.tikla("SİLAHLARIM"); var c: Cephane = m.cep
	while not c._hazir: await get_tree().process_frame
	for i in range(1, a.size(), 4):
		(c._sl[a[i]][0].get_parent().get_parent() as ScrollContainer).ensure_control_visible(c._sl[a[i]][0]); await ol.bekle(.3); await ol.fare((c._sl[a[i]][0] as Button).get_global_rect().get_center(), MOUSE_BUTTON_LEFT); await ol.fare(c._kl[int(a[i + 1])].get_global_rect().get_center(), MOUSE_BUTTON_LEFT)
		if a.size() > i + 3: c._sec(-1, int(a[i + 2]), int(a[i + 3]))
		await ol.bekle(4); await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s%s.png" % [a[0], a[i]]); print(a[i], " ", Ayarlar.d.kap.get(a[i], 0), " ", c._baslik.text)
	Ayarlar.d = saklanan; Derle.cik(get_tree())
