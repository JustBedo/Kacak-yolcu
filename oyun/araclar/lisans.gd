# Oyunla birlikte dağıtılacak lisans metni: godot --headless --path oyun --script res://araclar/lisans.gd -- <çıktı.txt>
extends SceneTree
func _init() -> void:
	var o := "BASKIN\r\n\r\nBu oyun Godot Engine ile yapıldı.\r\n\r\n" + Engine.get_license_text() + "\r\n\r\n== Kullanılan başka yazılımlar ==\r\n"
	for c in Engine.get_copyright_info():
		o += "\r\n" + c.name + "\r\n"
		for p in c.parts: o += "  (c) " + "\r\n  (c) ".join(p.copyright) + "\r\n  Lisans: " + p.license + "\r\n"
	var L := Engine.get_license_info(); o += "\r\n== Lisans metinleri ==\r\n"
	for a in L: o += "\r\n--- " + a + " ---\r\n" + L[a] + "\r\n"
	o += "\r\n== Yazı tipleri ==\r\nBarlow, Barlow Condensed: Copyright 2017 The Barlow Project Authors, SIL Open Font License 1.1 (https://openfontlicense.org)\r\n\r\n== Dokular, eşya modelleri ve gökyüzü ==\r\nPoly Haven (https://polyhaven.com), CC0\r\n"
	var f := FileAccess.open(OS.get_cmdline_user_args()[0], FileAccess.WRITE); f.store_string(o.replace("\r\n", "\n").replace("\n", "\r\n")); f.close(); quit()
