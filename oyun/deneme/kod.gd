# Yalnız tanıştırma denemesi (harita yüklenmez): ROL=sahip ya da konuk, KOD=<kodun yazılacağı dosya>, YAZ=<elle kod>, SN=<süre>
# godot --headless --path oyun res://deneme/kod.tscn -- deneme
extends Node
var t0 := Time.get_ticks_msec()
func yaz(x: String) -> void: print("[%s %.2f] %s" % [OS.get_environment("ROL"), (Time.get_ticks_msec() - t0) / 1000.0, x])
func _ready() -> void:
	Ayarlar.yukle(); Ayarlar.d.kur = "%08x" % (OS.get_process_id() * 7919); var b := Bulus.kur(get_tree()); var yol := OS.get_environment("KOD"); var sn := float(OS.get_environment("SN")) if OS.has_environment("SN") else 20.0
	b.durum.connect(func(x): yaz(x)); b.olmadi.connect(func(x): yaz("OLMADI: " + x); get_tree().quit(1)); b.girildi.connect(func(): yaz("GİRİLDİ"); await get_tree().create_timer(.5).timeout; get_tree().quit())
	if OS.get_environment("ROL") == "sahip":
		await b.sahip_ol("Bedo", {"kisi": 5, "hedef": 8, "zorluk": 2, "bot": true}); b.ag.katildi.connect(func(no, _m): yaz("katıldı %d" % no)); yaz("kapı %d, %d adres" % [b._kapi, b._adres.size()])
		while true:
			if b.hazir and not FileAccess.file_exists(yol): var f := FileAccess.open(yol, FileAccess.WRITE); f.store_string(b.kod); f.close()
			await get_tree().create_timer(.1).timeout; if Time.get_ticks_msec() - t0 > sn * 1000: yaz("süre doldu, yanıt %s, hak %.0f" % [b._yanit.values(), b._hak]); get_tree().quit(); return
	var x := OS.get_environment("YAZ")
	while x == "": await get_tree().create_timer(.1).timeout; x = FileAccess.get_file_as_string(yol) if FileAccess.file_exists(yol) else ""
	b.konuk_ol("Ali", x); await get_tree().create_timer(sn).timeout; yaz("süre doldu"); get_tree().quit(2)
