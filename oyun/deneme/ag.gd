# Odada oynama denemesi (ekransız, gerçek zamanlı). İki ayrı süreç: ROL=sahip ya da ROL=konuk
# godot --headless --path oyun --max-fps 60 res://deneme/ag.tscn -- deneme <kapı> "komut;komut;..."
# bekle:<sn> | bak:<yaw>:<pitch> | yer:<x>,<y>,<z> | tus:<ad>:<0/1> | nisan (en yakın rakibe dön) | vurus:<sn> (rakibe dönüp ateş et) | yan:<no>:<m> | sat:<s> | soz:<yazı> | tk:<A/S> | bas | say | yaz:<ifade> | cik[:oyun]
extends Node3D
const Olay := preload("res://deneme/olay.gd")
var rol := OS.get_environment("ROL")
var t: Oyun
var iz: FileAccess
var olay := {}
var _n := 0
func _ready() -> void:
	process_priority = 100
	var a := OS.get_cmdline_user_args(); var kapi := int(a[1]); Ayarlar.yukle(); var ag := Ag.kur(get_tree()); process_priority = 100; Oyun.kurulum.merge(JSON.parse_string(OS.get_environment("KURULUM")) if OS.has_environment("KURULUM") else {}, true); seed(int(OS.get_environment("TOHUM")) if OS.has_environment("TOHUM") else 3)
	Ayarlar.d.kap = Oyun.kurulum.get("kap", {}) # silah kaplamaları kurulumdan
	if OS.has_environment("KIM"): Ag.kim = OS.get_environment("KIM"); Ayarlar.d.kur = OS.get_environment("KIM") + "kurulum"
	else: Ayarlar.d.kur = "%08x" % (OS.get_process_id() * 7919) # aynı makinede birkaç oyuncu denenir
	if OS.has_environment("IZ"): iz = FileAccess.open(OS.get_environment("IZ"), FileAccess.WRITE)
	if OS.has_environment("KOD"): # oda koduyla: tanıştırma sunucusu üzerinden
		ag.kapat(); var bu := Bulus.kur(get_tree()); bu.durum.connect(func(x): yaz("  ", x)); bu.olmadi.connect(func(x): yaz("OLMADI ", x); get_tree().quit()); var yol := OS.get_environment("KOD"); var k := Oyun.kurulum
		if rol == "sahip":
			await bu.sahip_ol(k.ad, {"kisi": k.kisi, "hedef": k.hedef, "zorluk": k.zorluk, "bot": k.get("bot", true)}); ag = bu.ag; yaz("kapı ", bu._kapi, " adresler ", bu._adres)
			while not bu.hazir: await get_tree().process_frame
			var f := FileAccess.open(yol, FileAccess.WRITE); f.store_string(bu.kod); f.close()
		else:
			while not FileAccess.file_exists(yol): await get_tree().create_timer(.1).timeout
			await get_tree().create_timer(.1).timeout; var x := OS.get_environment("YAZ") if OS.has_environment("YAZ") else FileAccess.get_file_as_string(yol); bu.ara(); await bu.konuk_ol(k.ad, x); ag = bu.ag; yaz("aynı ağda ", bu.odalar)
			while ag.no == 0: await get_tree().process_frame
	elif rol == "sahip": yaz("oda ", error_string(ag.ac(kapi, Oyun.kurulum.ad, {"kisi": Oyun.kurulum.kisi, "hedef": Oyun.kurulum.hedef, "zorluk": Oyun.kurulum.zorluk})))
	else:
		yaz("bağlan ", error_string(ag.baglan(0, Oyun.kurulum.ad, "127.0.0.1", kapi, 12.0))); var s := [0]; ag.ulasilamadi.connect(func(): s[0] = -1; yaz("ulaşılamadı")); ag.katildi.connect(func(no, m): s[0] = no; yaz("kabul ", no, " ", m)); ag.ayrildi.connect(func(_no, n): s[0] = -1; yaz("ayrıldı: ", n))
		while s[0] == 0: await get_tree().process_frame
		if s[0] < 0: get_tree().quit(); return
	if rol == "sahip" and OS.has_environment("UYU"): await get_tree().create_timer(float(OS.get_environment("UYU"))).timeout # haritası konuklardan geç açılan sahip
	if OS.has_environment("DON_" + rol): yaz("donuyor"); OS.delay_msec(int(float(OS.get_environment("DON_" + rol)) * 1000)); yaz("çözüldü") # yüklerken takılıp kalan bilgisayar
	if OS.has_environment("EKRAN"): get_viewport().disable_3d = true # ekranlı ama yalnız göstergeler: gerçek kapanış denenir
	t = load("res://oyun.tscn").instantiate(); add_child(t); Ayarlar.d.kap = Oyun.kurulum.get("kap", {}); if rol == "konuk": ag.geldi.connect(func(_no, m): olay[m.t] = olay.get(m.t, 0) + 1; if m.t in (["son", "tur", "bitti", "devre", "dog"] if OS.has_environment("KISA") else ["vur", "ol", "son", "tur", "dog", "bitti", "devre", "aldin", "iade", "soh", "yazi", "el", "pat"]): yaz("  haber ", str(m).left(230)))
	get_viewport().disable_3d = OS.has_environment("RESIM") or OS.has_environment("EKRAN")
	while t.oy == null: await get_tree().process_frame
	if t.mac: t.mac.haber.connect(func(_k, m): if m.t in ["son", "tur", "bitti", "devre", "kuruldu", "yazi"]: yaz("  hakem ", str(m).left(170)))
	yaz("sahne hazır"); var o := t.oy; Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
	for q in a[2].split(";", false):
		var c := q.strip_edges().split(":")
		match c[0]:
			"bekle": await get_tree().create_timer(float(c[1])).timeout
			"tus": bas_(c[1], c[2] == "1"); await get_tree().process_frame
			"maymun": var mm: Node = load("res://deneme/maymun.gd").new(); mm.t = t; add_child(mm); await mm.oyna(float(c[1])) # maymun:<sn>: rastgele oynar
			"bak": o.yaw = deg_to_rad(float(c[1])); o.pitch = deg_to_rad(float(c[2]))
			"yer": var y := c[1].split_floats(","); o.g.y = Vector3(y[0], y[1], y[2]); o.g.h = Vector3.ZERO
			"yan": yan(t.ot[int(c[1])], float(c[2]))
			"oto": # kendi kendine oynar: rakibin yanına geçip ateş eder; sahibi hazırlık süresini kısaltır
				var son := Time.get_ticks_msec() + float(c[1]) * 1000; var sn := 0
				while Time.get_ticks_msec() < son and t.d.get("faz", "") != "bitti":
					if t.mac and t.mac.faz == "don" and t.mac.son - t._saat > 1.5: t.mac.son = t._saat + 1.5
					var R := t.ot.values().filter(func(p): return p.canli and p.visible and p.b.tk != t.tk()); sn += 1
					if o.canli and R and t.d.faz in ["oyun", "kurulu"] and rol == "konuk":
						if sn % 150 == 1: yan(R.pick_random(), 6.0)
						nisan(); bas_("ates", sn % 150 > 40 and sn % 24 < 18)
					else: bas_("ates", false)
					await get_tree().process_frame
				bas_("ates", false)
			"resim": # yalnız göstergeler
				var vp := get_viewport(); vp.disable_3d = true
				for i in 4: await get_tree().process_frame
				await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_png(OS.get_environment("RESIM") + c[1] + ".png")
			"menu": t.oy.girdi = false; t.menu.ac()
			"tikla": await Olay.new(t).tikla(c[1]) # tikla:<düğmenin yazısı> gerçek fare olayı
			"bas_tus": await Olay.new(t).tus(OS.find_keycode_from_string(c[1])) # bas_tus:<Enter|Escape|Y ...>
			"yazi": await Olay.new(t).yaz(":".join(c.slice(1))) # harf harf klavyeden
			"ses": # ses:<sn>:<yol>[:<kanal>] oyunun çıkışındaki sesi dosyaya yazar (gerçek zamanlı)
				var hat := AudioServer.get_bus_index(c[3]) if c.size() > 3 else 0; var r := AudioEffectRecord.new(); AudioServer.add_bus_effect(hat, r); r.set_recording_active(true); await get_tree().create_timer(float(c[1])).timeout; r.set_recording_active(false); var kay := r.get_recording(); kay.save_to_wav(c[2]); AudioServer.remove_bus_effect(hat, AudioServer.get_bus_effect_count(hat) - 1)
			"yazac": t.g().yaz_ac(c[1] == "1"); t.g().giris.text = c[2]
			"konus": # mikrofon yerine kayıttan: 16 kHz örnekler
				var f := FileAccess.get_file_as_bytes("/tmp/konusma.f32").to_float32_array(); var i := 0; var t0 := Time.get_ticks_msec()
				while i < f.size() and Time.get_ticks_msec() - t0 < float(c[1]) * 1000:
					var n := int((Time.get_ticks_msec() - t0) * 16) - i
					if n > 0: t.sesli.ekle(f.slice(i, i + n)); i += n
					await get_tree().process_frame
			"dinle": # gelen sesi yaz
				t.ag.konusma.connect(func(_n, b): var f := FileAccess.open("/tmp/gelen.bin", FileAccess.READ_WRITE if FileAccess.file_exists("/tmp/gelen.bin") else FileAccess.WRITE); f.seek_end(); f.store_buffer(b); f.close())
			"nisan": nisan()
			"vurus":
				var son := Time.get_ticks_msec() + float(c[1]) * 1000
				while Time.get_ticks_msec() < son: nisan(); bas_("ates", fmod(Time.get_ticks_msec() / 1000.0, .4) < .3); await get_tree().process_frame
				bas_("ates", false)
			"sat", "brk": t.gonder({"t": c[0], "s": c[1]})
			"soz": t.gonder({"t": "soh", "x": c[1], "tk": false})
			"tk": t.gonder({"t": "tk", "tk": c[1]})
			"bas": if t.mac: t.mac.son = 0.0
			"say": say()
			"yaz": var e := Expression.new(); c[1] = q.strip_edges().split(":", true, 1)[1]; e.parse(c[1], ["t", "o"]); yaz(c[1], " = ", e.execute([t, o]))
			"cik": # cik:oyun oyunun kendi kapanışı
				if c.size() > 1: Derle.cik(get_tree()); return
				get_tree().quit(); return
	say(); get_tree().quit()
func yan(p: Oteki, uz: float) -> void:
	for i in 24:
		var y := p.y + Basis(Vector3.UP, i * TAU / 24) * Vector3(0, .05, uz)
		if t.w.gorur(p.y + Vector3(0, 1.4, 0), y + Vector3(0, 1.4, 0)) and t.w.isin(y + Vector3(0, .5, 0), y - Vector3(0, .5, 0)): t.oy.g.y = y; t.oy.g.h = Vector3.ZERO; return
func bas_(ad: String, b: bool) -> void: var e := InputEventAction.new(); e.action = ad; e.pressed = b; Input.parse_input_event(e)
func nisan() -> void:
	var L := t.ot.values().filter(func(p): return p.canli and p.b.tk != t.tk() and p.visible); if L.is_empty(): return
	L.sort_custom(func(p, q): return p.y.distance_to(t.oy.goz) < q.y.distance_to(t.oy.goz)); var p: Oteki = L[0]; var v: Vector3 = p.y + Vector3(0, 1.25, 0) - t.oy.goz; t.oy.yaw = atan2(-v.x, -v.z); t.oy.pitch = atan2(v.y, Vector2(v.x, v.z).length())
func yaz(...a) -> void: print("[%s %.2f] " % [rol, Time.get_ticks_msec() / 1000.0], "".join(a.map(func(x): return str(x))))
func say() -> void:
	yaz("saat %.2f faz %s skor %s oyuncu %d canlı %d" % [t._saat, t.d.get("faz"), t.d.get("skor"), t.satir.size(), t.satir.values().filter(func(p): return p.canli).size()]); yaz("ben ", t.bk()); if rol == "konuk": yaz("olaylar ", olay)
	yaz("gecikmeler ", ", ".join(t.ot.values().map(func(p): return "%d:%.0f/%d" % [p.id, p.gec * 1000, p.tam.size()])), " fark ", t._of.size(), " ping ", t.bk().get("ping")); if t.gos: yaz("sohbet ", (t.g()._soz as Array).map(func(s): return s.ad + ": " + s.x))
func _process(_dt: float) -> void:
	_n += 1
	if iz == null or t == null or t.oy == null or _n % 3: return
	if t.mac:
		for p: Mac.Kisi in t.mac.kisiler.values(): if p.canli: iz.store_line("%.4f %d %.3f %.3f %.3f %.3f" % [t._sont.get(p.id, t._saat), p.id, p.y.x, p.y.y, p.y.z, p.yaw])
		return
	for q: Oteki in t.ot.values(): if q.canli and q.visible: iz.store_line("%.4f %d %.3f %.3f %.3f %.3f" % [t.an() - q.gec, q.id, q.y.x, q.y.y, q.y.z, q.yaw])
