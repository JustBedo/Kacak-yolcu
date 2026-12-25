# Yalnız tanıştırma denemesi (harita yüklenmez): ROL=sahip, konuk, lan (aynı ağdaki odaları listeler) ya da kotu (bozuk ve sahte iletiler yollar), KOD=<kodun yazılacağı dosya>, YAZ=<elle kod>, SN=<süre>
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
	if OS.get_environment("ROL") == "lan": # aynı ağdaki odalar listesi
		b.ara(); await get_tree().create_timer(sn).timeout; for k in b.odalar: yaz("%s %s" % [str(k).get_slice(":", 1), b.odalar[k]])
		yaz("%d oda" % b.odalar.size()); get_tree().quit(); return
	var x := OS.get_environment("YAZ")
	while x == "": await get_tree().create_timer(.1).timeout; x = FileAccess.get_file_as_string(yol) if FileAccess.file_exists(yol) else ""
	if OS.get_environment("ROL") == "kotu": await kotu(b, x); get_tree().quit(); return
	b.konuk_ol("Ali", x); await get_tree().create_timer(sn).timeout; yaz("süre doldu"); get_tree().quit(2)
func kotu(b: Bulus, x: String) -> void:
	b._anahtar(x); var y := Bulus.KONU + Crypto.new().generate_random_bytes(12).hex_encode(); var L := [{}, {"t": "gel"}, {"t": 5}, {"t": "gel", "s": Ag.SURUM, "n": 12, "y": y, "k": []}, {"t": "gel", "s": Ag.SURUM, "n": "zzzzzzzzzzzz", "y": y}, {"t": "gel", "s": Ag.SURUM, "n": "0123456789ab", "y": "baska-konu"}, {"t": "gel", "s": Ag.SURUM, "n": "0123456789ab", "y": Bulus.KONU + "../../../../../../../../x"},
		{"t": "gel", "s": Ag.SURUM, "n": "0123456789ab", "y": y, "k": "x"}, {"t": "gel", "s": Ag.SURUM, "n": "0123456789ab", "y": y, "k": [["8.8.8.8", 0], ["8.8.8.8", 1e12], ["evil", 5], [5, 5], [["a"], 3], ["255.255.255.255", 80], ["0.0.0.0", 80], null, {}]}, {"t": "gel", "s": "1", "n": "00000000000a", "y": y}, {"t": "gel", "s": 99, "n": "00000000000b", "y": y}, {"t": "al", "k": [["8.8.8.8", 5]], "n": "0123456789ab"}]
	for q in L: b._yolla(b._konu, q)
	for i in 30: b._yolla(b._konu, {"t": "gel", "s": Ag.SURUM, "n": "%012x" % (i + 4096), "y": y, "k": []}) # sel
	await get_tree().create_timer(3.0).timeout
	for q in ["", "x", "{}", "A".repeat(200), Marshalls.raw_to_base64(Crypto.new().generate_random_bytes(96)), "\t\n", "Z".repeat(4000)]: # şifresiz
		var h := HTTPRequest.new(); add_child(h); h.request("%s/%s" % [Bulus.sunucu(), b._konu], ["Cache: no"], HTTPClient.METHOD_POST, q)
	await get_tree().create_timer(2.0).timeout; yaz("%d ileti yollandı" % (L.size() + 37))
