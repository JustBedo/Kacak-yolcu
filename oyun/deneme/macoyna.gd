# Maç sahnesini yazılı komutlarla oynatır ve resim çeker: -- deneme <resim öneki> "komut;komut;..."
# bekle:<sn> | tus:<ad>:<0/1> | bak:<yaw>:<pitch> | yer:<x>,<y>,<z> | resim:<ad> (yalnız göstergeler) | resim3:<ad> (3B de) | bomba (bana ver) | can:<n> | oldur | bas (hazırlığı bitir) | isa:<oyuncu>:<x>,<y>,<z>[:<rakip>] | msj:<oyuncu>:<sözlük> | botlar (durumları) | fare:<x>,<y> | yaz:<ifade>
extends Node3D
var _boru := []
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); Oyun.kurulum.merge(JSON.parse_string(OS.get_environment("KURULUM")) if OS.has_environment("KURULUM") else {}, true); seed(int(OS.get_environment("TOHUM")) if OS.has_environment("TOHUM") else 3); var vp := get_viewport(); vp.disable_3d = true; var t: Oyun = load("res://oyun.tscn").instantiate(); add_child(t)
	while t.oy == null: await get_tree().process_frame
	var o := t.oy; vp.disable_3d = true; Input.mouse_mode = Input.MOUSE_MODE_CAPTURED; var t0 := Time.get_ticks_msec()
	for q in a[2].split(";", false):
		var c := q.strip_edges().split(":"); var ben: Mac.Kisi = t.mac.kisiler[t.ben]
		match c[0]:
			"bekle":
				for i in int(float(c[1]) * 60): await get_tree().process_frame
			"tus":
				var e := InputEventAction.new(); e.action = c[1]; e.pressed = c[2] == "1"; Input.parse_input_event(e); await get_tree().process_frame
			"bak": o.yaw = deg_to_rad(float(c[1])); o.pitch = deg_to_rad(float(c[2]))
			"yer": var y := c[1].split_floats(","); o.g.y = Vector3(y[0], y[1], y[2]); o.g.h = Vector3.ZERO; ben.y = o.g.y
			"resim", "resim3":
				vp.disable_3d = c[0] == "resim"
				for i in int(c[2]) if c.size() > 2 else 3: await get_tree().process_frame # resim3:<ad>:1 çabuk bakış
				await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_png(a[1] + c[1] + ".png"); vp.disable_3d = true
			"film": # film:<ad>:<kaç resim>:<kaç karede bir>
				vp.disable_3d = false
				for i in int(c[2]):
					for j in int(c[3]): await get_tree().process_frame
					await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_png("%s%s%02d.png" % [a[1], c[1], i])
				vp.disable_3d = true
			"bomba":
				for p in t.mac.hepsi(): p.c4 = false
				ben.c4 = true; t.mac.c4 = {"d": "tas", "tas": ben.id}; t.mac.env(ben); t.mac.durum()
			"can": ben.can = float(c[1]); t.mac.env(ben)
			"oldur": t.mac.hasar(ben, t.mac.hepsi("S" if ben.tk == "A" else "A", true)[0], 400, "kurt", 0, {})
			"bas": t.mac.son = 0.0
			"isa": var y := c[2].split_floats(","); t.mac.mesaj(int(c[1]), {"t": "isa", "y": Vector3(y[0], y[1], y[2]), "k": int(c[3]) if c.size() > 3 else 0}) # isa:<oyuncu>:<yer>:<rakip>
			"msj": t.mac.mesaj(int(c[1]), str_to_var(q.strip_edges().split(":", true, 2)[2])) # msj:<oyuncu>:<sözlük>
			"botlar": for b in t.botlar.l.values(): print("  ", b.p.ad, " ", b.p.tk, " ", b.p.y.snapped(Vector3.ONE * .1), " uzak ", snappedf(b.uzak(ben.y), .1), " iş ", b.hedef.get("neden", "-"), " görev ", b.gorev, " para ", b.p.para, " bir ", b.p.bir.s if b.p.bir else "-", " c4 ", b.p.c4)
			"fare": var e := InputEventMouseMotion.new(); var y := c[1].split_floats(","); e.screen_relative = Vector2(y[0], y[1]); e.relative = e.screen_relative; Input.parse_input_event(e); await get_tree().process_frame
			"boru": # boru:<etiket>: son ölçümden beri derlenen ekran kartı programları (örgü, yüzey, çizim anında, özelleşen, 2B); "çizim" takılma demektir
				for i in 2: await RenderingServer.frame_post_draw
				var y := []; for k in [7, 8, 9, 10, 6]: y.append(RenderingServer.get_rendering_info(k))
				var f := []; for k in 5: f.append(y[k] - (_boru[k] if _boru else 0))
				_boru = y; print("boru %-14s örgü %3d yüzey %3d ÇİZİM %3d özel %3d 2B %3d" % [c[1], f[0], f[1], f[2], f[3], f[4]])
			"3b": vp.disable_3d = c[1] == "0"
			"kus": # kus:<sürü>:<uzaklık>: yerdeki güvercinlerin yanına geçer ve onlara bakar
				var g := Guvercin.hepsi[int(c[1])]; var L := g.kus.filter(func(q): return q.yer >= 0); var or2: Vector3 = L.reduce(func(a2, q): return a2 + q.y, Vector3.ZERO) / L.size(); L.sort_custom(func(a2, b2): return a2.y.distance_to(or2) < b2.y.distance_to(or2))
				var h2: Vector3 = L[0].y; var en := Vector3.ZERO; var u2 := float(c[2])
				for i in 16: # görüşü açık yön
					var d2 := Vector3(cos(i * TAU / 16), 0, sin(i * TAU / 16)) * u2
					if g._no.has(g._goz(h2 + d2)) and t.w.gorur(h2 + Vector3(0, .5, 0), h2 + d2 + Vector3(0, 1.5, 0)): en = d2; if i > 3: break
				o.g.y = h2 + en + Vector3(0, .05, 0); o.g.h = Vector3.ZERO; ben.y = o.g.y; o.yaw = atan2(en.x, en.z); o.pitch = -atan2(1.45, u2) * .86; print("güvercin ", h2, " göz ", o.g.y)
			"gi": # gi:1 kişileri ve silahları eski ışığa (her yerde açık gökyüzü) alır, gi:2 geri verir: karşılaştırma resmi için
				for m: GeometryInstance3D in t.find_children("*", "GeometryInstance3D", true, false):
					if c[1] == "1" and m.gi_mode == GeometryInstance3D.GI_MODE_DYNAMIC: m.gi_mode = GeometryInstance3D.GI_MODE_STATIC; m.set_meta("gi", 1)
					elif c[1] == "2" and m.has_meta("gi"): m.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; m.remove_meta("gi")
			"kod": # kod:<tuş adı>: gerçek klavye olayı
				for b in [true, false]: var k := InputEventKey.new(); k.keycode = OS.find_keycode_from_string(c[1]); k.physical_keycode = k.keycode; k.pressed = b; Input.parse_input_event(k); await get_tree().process_frame
			"dugme": # dugme:<yazısı>: görünen düğmeye basar
				for b in t.find_children("*", "Button", true, false): if b.is_visible_in_tree() and b.text == c[1]: b.pressed.emit(); print("basıldı ", c[1]); break
				await get_tree().process_frame
			"kare": # kare:<sn>: karelerin süresi (ms): ortanca, yüzde 99, en uzun beş
				var L := []; var t1 := Time.get_ticks_usec()
				var tepe := [0.0, ""]
				for i in int(float(c[1]) * 60):
					await get_tree().process_frame; var t2 := Time.get_ticks_usec(); var kd := (t2 - t1) / 1000.0; L.append(kd); t1 = t2
					if kd > tepe[0]: tepe = [kd, "%d. kare, faz %s, an %.2f, kalan %.2f" % [i, t.d.faz, t.an(), float(t.d.get("son", 0)) - t.an()]]
				L.sort(); print("kare süresi ms: ortanca %.2f  yüzde 99 %.2f  en uzun %s  (%s)" % [L[L.size() / 2], L[int(L.size() * .99)], str(L.slice(-5)), tepe[1]])
			"adim": # adim:<sn>: botların bacakları sıçrıyor mu, ayakları kayıyor mu
				var ao: RefCounted = load("res://deneme/%s.gd" % (c[2] if c.size() > 2 else "adimolc")).new(t); await get_tree().create_timer(float(c[1])).timeout; if ao.has_method("yaz"): ao.call("yaz")
			"yaz": var e := Expression.new(); c[1] = q.strip_edges().split(":", true, 1)[1]; e.parse(c[1], ["t", "o", "ben"]); print(c[1], " = ", e.execute([t, o, ben]))
	print("bitti ", (Time.get_ticks_msec() - t0) / 1000.0, " sn, programlar %.1f sn, faz " % Derle.sure, t.d.faz, " skor ", t.d.skor, " ben ", t.bk()); Derle.cik(get_tree())
