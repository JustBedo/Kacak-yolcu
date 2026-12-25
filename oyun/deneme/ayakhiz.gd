extends Node3D
# Ayaklar düzelticisinin bir karakterdeki süresi (mikrosaniye)
func _ready() -> void:
	var k := Karakter.new(); add_child(k); k.takim("S"); k.sec("kurt")
	for i in 30: k.guncelle(1 / 60.0, Vector3(0, 0, -5.46), 0, 0, 0); await get_tree().process_frame
	olc("koşarken", k, func(): pass)
	olc("yön değişirken", k, func(): k.ayaklar.basla())
	k.ayaklar.kalan = .3; olc("yana dönük koşarken", k, func(): pass); k.ayaklar.kalan = 0
	for i in 60: k.guncelle(1 / 60.0, Vector3.ZERO, 0, 0, 0); await get_tree().process_frame
	olc("dururken", k, func(): pass)
	var y := [0.0]; olc("yerinde dönerken", k, func(): y[0] += .02; k.rotation.y = y[0])
	var t := Time.get_ticks_usec(); for i in 1000: k.nisan._process_modification_with_delta(.016)
	print("karşılaştırma, Nisan: %.1f" % ((Time.get_ticks_usec() - t) / 1000.0)); t = Time.get_ticks_usec(); for i in 1000: k.kol._process_modification_with_delta(.016)
	print("karşılaştırma, Kollar: %.1f" % ((Time.get_ticks_usec() - t) / 1000.0)); get_tree().quit()
func olc(ad: String, k: Karakter, once: Callable) -> void:
	var t := Time.get_ticks_usec()
	for i in 1000: once.call(); k.ayaklar._process_modification_with_delta(1 / 60.0)
	print("%-20s %.1f mikrosn" % [ad, (Time.get_ticks_usec() - t) / 1000.0])
