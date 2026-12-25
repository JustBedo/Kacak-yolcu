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
	# silah kaplamaları
	var c: Cephane = m.cep; Ayarlar.d.kap = {}; var kapi := func(x: Control, u := .5) -> void: var r2 := x.get_global_rect(); await ol.fare(r2.position + Vector2(r2.size.x * u, r2.size.y / 2), MOUSE_BUTTON_LEFT)
	await ol.tikla("SİLAHLARIM"); _say("silahlarım açıldı", c.visible and not m._sol.visible); await kapi.call(c._sl.pars[0]); _say("Pars seçildi", c._s == "pars", c._baslik.text); await kapi.call(c._kl[3]); _say("ebru seçildi", Ayarlar.d.kap.get("pars", 0) == Kaplama.kod(3, 0, 12), c._baslik.text)
	await kapi.call(c._des, .5); await kapi.call(c._asi, .9); var kk := Kaplama.coz(Ayarlar.d.kap.pars); _say("desen ve aşınma sürgüleri", kk[0] == 3 and absi(kk[1] - 50) < 4 and absi(kk[2] - 90) < 6, str(kk))
	await ol.tikla("Hepsine uygula"); _say("hepsine", Ayarlar.d.kap.size() == Kaplama.silahlar().size() and Ayarlar.d.kap.bicak == Ayarlar.d.kap.pars, c._sl.bicak[1].text); await kapi.call(c._sl.bicak[0]); await kapi.call(c._kl[0]); _say("karambit fabrikaya döndü", not Ayarlar.d.kap.has("bicak") and c._sl.bicak[1].text == "Fabrika" and not c._des.editable)
	await ol.tikla("Rastgele"); _say("rastgele", Ayarlar.d.kap.get("bicak", 0) > 0, c._baslik.text); var once: float = c._yaw; var or_ := c._yer.get_global_rect().get_center(); var bs := InputEventMouseButton.new(); bs.button_index = MOUSE_BUTTON_LEFT; bs.pressed = true; bs.position = or_; bs.global_position = or_; get_viewport().push_input(bs, true)
	for i in 6: var h := InputEventMouseMotion.new(); h.position = or_ + Vector2(i * 20, 0); h.global_position = h.position; h.relative = Vector2(20, 0); h.button_mask = MOUSE_BUTTON_MASK_LEFT; get_viewport().push_input(h, true); await ol.bekle(1)
	_say("sürükleyince döner", c._yaw - once > .4, str(snappedf(c._yaw - once, .01))); var bi := InputEventMouseButton.new(); bi.button_index = MOUSE_BUTTON_LEFT; bi.position = or_; bi.global_position = or_; get_viewport().push_input(bi, true); await ol.fare(or_, MOUSE_BUTTON_WHEEL_UP); _say("tekerlek yaklaştırır", c._uzh > 1.05, str(c._uzh))
	await ol.tus(KEY_ESCAPE); var js: Variant = JSON.parse_string(FileAccess.get_file_as_string(Ayarlar.YOL)); _say("Esc kapatır, seçim dosyada", not c.visible and m._sol.visible and js.kap.size() == Kaplama.silahlar().size()); await ol.tikla("SİLAHLARIM"); await ol.tikla("Geri"); _say("Geri kapatır", not c.visible)
	Ayarlar.d = saklanan; Ayarlar.kaydet(); print("HATA ", hata); get_tree().quit()
func _say(ad: String, ok: bool, ek := "") -> void: print("  " if ok else "X ", ad, "" if ek == "" else " (%s)" % ek); hata += 0 if ok else 1
