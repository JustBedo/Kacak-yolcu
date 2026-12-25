# İlk açılıştaki görüntü ölçümü: UYUM_MS=<Yüksek'te sürecek ms> [KALITE=<0-3>] [ORAN=<.5-1>] godot --path oyun res://deneme/uyum.tscn -- deneme
extends Node3D
func _ready() -> void:
	Ayarlar.yukle(); var once := Ayarlar.d.duplicate(true); Ayarlar.d.olcum = ""; Ayarlar.d.kalite = int(OS.get_environment("KALITE")) if OS.has_environment("KALITE") else 2; Ayarlar.d.olcek = float(OS.get_environment("ORAN")) if OS.has_environment("ORAN") else 1.0; Ayarlar.kaydet()
	Oyun.kurulum.merge({"kisi": 1, "zorluk": 0, "taraf": "A", "ad": "Bedo", "hedef": 8}, true); var t0 := Time.get_ticks_msec(); var t: Oyun = load("res://oyun.tscn").instantiate(); add_child(t)
	while t.oy == null: await get_tree().process_frame
	print("yükleme %.0f sn | kalite %d oran %.2f ölçüm '%s' | söz: %s" % [(Time.get_ticks_msec() - t0) / 1000.0, Ayarlar.d.kalite, Ayarlar.d.olcek, Ayarlar.d.olcum, Uyum.sonuc]); var ip := t.gos as MacGosterge; var n := 0
	while Uyum.sonuc and n < 4000: n += 1; await get_tree().process_frame
	print("söz gösterildi: ", ip._ip); Ayarlar.d = once; Ayarlar.kaydet(); Derle.cik(get_tree())
