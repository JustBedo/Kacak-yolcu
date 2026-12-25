# Menüleri gerçek fare ve klavye olaylarıyla dener (düğmelere yerlerinden tıklar, yazıları harf harf yazar): -- deneme
extends Node
const Olay := preload("res://deneme/olay.gd")
var hata := 0
var ol: Olay
func _ready() -> void:
	Ayarlar.yukle(); var saklanan: Dictionary = Ayarlar.d.duplicate(true); var m: Control = load("res://ana.tscn").instantiate(); add_child(m); ol = Olay.new(m); await ol.bekle(10)
	await ol.tikla("AYARLAR"); _say("ayarlar açıldı", m.menu.visible)
	for q in [["Tuşlar", "tus"], ["Ses", "ses"], ["Görüntü", "goruntu"], ["Nişangâh", "nisan"], ["Genel", "genel"]]: await ol.tikla(q[0]); _say("sekme " + q[0], m.menu._sek == q[1])
	await ol.tikla("Tuşlar"); await ol.tikla(Girdi.ad("zipla")); _say("tuş bekleniyor", m.menu._bekle == "zipla"); await ol.tus(KEY_K); _say("zıplama K oldu", Girdi.ad("zipla") == "K" and InputMap.action_get_events("zipla").any(func(e): return e is InputEventKey and e.physical_keycode == KEY_K))
	await ol.tikla(Girdi.ad("magaza")); await ol.tus(KEY_K); _say("aynı tuş başka işe verilince", Girdi.ad("magaza") == "K" and Girdi.ad("zipla") != "K", "zıplama: " + Girdi.ad("zipla"))
	await ol.tikla(Girdi.ad("doldur")); await ol.tus(KEY_ESCAPE); _say("Esc vazgeçirir", Girdi.ad("doldur") == "R" and m.menu.visible)
	await ol.tikla(Girdi.ad("isaret")); await ol.fare(Vector2(900, 500), MOUSE_BUTTON_XBUTTON1); _say("farenin yan tuşu", InputMap.action_get_events("isaret").any(func(e): return e is InputEventMouseButton and e.button_index == MOUSE_BUTTON_XBUTTON1), Girdi.ad("isaret"))
	await ol.tikla("Baştaki tuşlara dön"); _say("baştaki tuşlar", Ayarlar.d.tuslar.is_empty() and Girdi.ad("magaza") == "B", Girdi.ad("zipla"))
	await ol.tikla("Ses"); var s: HSlider = m.menu.find_children("*", "HSlider", true, false)[1]; var r := s.get_global_rect(); await ol.fare(r.position + Vector2(r.size.x * .25, r.size.y / 2), MOUSE_BUTTON_LEFT); _say("müzik kaydırıcısı", absf(Ayarlar.d.muzik - .25) < .04, str(Ayarlar.d.muzik)); _say("müziğin sesi değişti", absf(AudioServer.get_bus_volume_db(AudioServer.get_bus_index("Muzik")) - linear_to_db(Ayarlar.d.muzik ** 2)) < .1)
	await ol.tus(KEY_ESCAPE); _say("Esc ayarları kapatır", not m.menu.visible)
	await ol.tikla("ODA KUR"); _say("oda penceresi", m._tur == "kur"); await ol.tikla("Zor"); _say("zorluk seçildi", Ayarlar.d.mac.zorluk == 3, str(Ayarlar.d.mac.zorluk))
	await ol.tikla("OYNA"); _say("oyna penceresi", m._tur == "bot"); await ol.tikla("Savunma"); _say("takım seçildi", Ayarlar.d.mac.taraf == "S")
	await ol.tikla("KODLA GİR"); _say("kod penceresi", m._tur == "gir"); await ol.yaz("k7rtb"); _say("kod büyük harfe döndü", m._kod.text == "K7RTB", m._kod.text); await ol.tus(KEY_BACKSPACE); await ol.yaz("z"); _say("silip yazma", m._kod.text == "K7RTZ", m._kod.text)
	await ol.tikla("GİR"); await ol.bekle(5); _say("bağlanıyor", m._mesgul, m._dur.text); await ol.tikla("VAZGEÇ"); _say("vazgeçildi", not m._mesgul)
	for l: LineEdit in m.find_children("*", "LineEdit", true, false):
		if l.placeholder_text == "Adını yaz": await ol.fare(l.get_global_rect().get_center(), MOUSE_BUTTON_LEFT); await ol.tus(KEY_A, true); await ol.yaz("Çığır Öz"); _say("ad Türkçe harflerle", Ayarlar.d.ad == "Çığır Öz", Ayarlar.d.ad)
	Ayarlar.d = saklanan; Ayarlar.kaydet(); print("HATA ", hata); get_tree().quit()
func _say(ad: String, ok: bool, ek := "") -> void: print("  " if ok else "X ", ad, "" if ek == "" else " (%s)" % ek); hata += 0 if ok else 1
