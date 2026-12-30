# Botların kendi aralarında oynadığı maçlar (ekransız, hızlandırılmış): tur sonuçları, süreler, takılınan yerler.
# godot --headless --path oyun res://deneme/mac.tscn -- <tur sayısı> <takımdaki kişi> <zorluk>
extends Node3D
var saat := 0.0
var M: Mac
var B: Botlar
var S := {"tur": 0, "neden": {}, "kaz": {}, "alan": {}, "ol": 0, "hs": 0, "kurulan": 0, "sure": 0.0, "ilk": 0.0, "bicak": 0, "yerde": {}, "silah": {}, "plan": {}, "el": {}, "sapma": [0.0, 0], "flas": {}, "durum": {}}
var hed := {} # atılan el bombası -> botun nişanladığı yer
var bas := 0.0
var ilk := 0.0
var iz := OS.has_environment("IZ") # her olayı yaz
func ner(p: Mac.Kisi) -> String: return "%s%d (%.0f %.0f) %s %s" % [p.tk, p.id, p.y.x, p.y.z, Harita.yer_adi(p.y), p.zeka.hedef.get("neden", "-") if p.zeka else ""]
func say(k: String, a: String) -> void: S[k][a] = S[k].get(a, 0) + 1
func _haber(_kime: int, q: Dictionary) -> void:
	match q.t:
		"bas":
			bas = saat; ilk = 0.0
			for t in B.alim: say("plan", t + " " + B.alim[t])
			if OS.has_environment("PARA"): print("%2d. tur  %s" % [M.tur, "   ".join(["A", "S"].map(func(t): return "%s %s: %s" % [t, B.alim.get(t, "-"), ", ".join(M.hepsi(t).map(func(p): return "%s%s %d₺" % [p.bir.s if p.bir else p.iki.s, "+" if p.kask else "/" if p.zirh else "", p.para]))]))])
		"ol":
			if iz: print("%6.1f  %s  ->  %s  %.0f m, can %d" % [saat - bas, ner(M.kisiler[q.k]) if q.k else "-", ner(M.kisiler[q.o]), M.kisiler[q.k].y.distance_to(M.kisiler[q.o].y) if q.k else 0.0, M.kisiler[q.k].can if q.k else 0])
			for u in [[q.k, "öldürdü"], [q.o, "öldü"]]:
				var v: Mac.Kisi = M.kisiler.get(u[0]); if v == null or v.zeka == null: continue
				var z: Bot = v.zeka; var ne: String = z.hedef.get("neden", "-"); var dv: String = "yerinde" if z.tut_no >= 0 and Bot.uzak_y(Harita.TUT[z.gorev][z.tut_no][0], v.y) < 2.6 else "yolda" if ne.begins_with("tut") else ne.rstrip("0123456789AB") if v.tk == "S" else ""
				if v.tk == "S": say("durum", dv + " " + u[1])
			S.ol += 1; S.hs += int(q.hs); S.bicak += int(q.s == "bicak"); say("yerde", Harita.yer_adi(M.kisiler[q.o].y)); say("silah", q.s if q.k else "-")
			if ilk == 0.0: ilk = saat; S.ilk += saat - bas
		"el": say("el", q.tip); hed[q.id] = B.l[q.i].el.i.get("y", q.o)
		"pat":
			var d: float = q.p.distance_to(hed.get(q.id, q.p)); S.sapma[0] += d; S.sapma[1] += 1; var kr := []
			if q.tip == "flas":
				for v in M.hepsi("", true): var e := Bombalar.flas(M.w, q.p, v.goz(), v.yaw, v.pitch); if e and e[0] > .25: say("flas", "düşman" if v.tk != M.kisiler[q.i].tk else "kendi" if v.id == q.i else "takım"); kr.append("%s%d %.1f" % [v.tk, v.id, e[0]])
			if iz: print("%6.1f  %s patladı (%.0f %.0f) %s, hedeften %.1f m, atan %s %s" % [saat - bas, q.tip, q.p.x, q.p.z, Harita.yer_adi(q.p), d, ner(M.kisiler[q.i]), " ".join(kr)])
		"kuruldu":
			if iz: print("%6.1f  kuruldu %s" % [saat - bas, q.alan])
			S.kurulan += 1; say("alan", q.alan)
		"son":
			if iz: print("%6.1f  TUR BİTTİ %s %s" % [saat - bas, q.kaz, q.neden])
			S.tur += 1; say("neden", q.neden); say("kaz", q.kaz); S.sure += saat - bas
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var hedef := int(a[0]) if a.size() > 0 else 20; var n := int(a[1]) if a.size() > 1 else 5; var z := int(a[2]) if a.size() > 2 else 2; seed(int(a[3]) if a.size() > 3 else 7)
	if OS.has_environment("HARITA"): Harita.sec(OS.get_environment("HARITA"))
	for q in Harita.PARCA.filter(func(x): return not x.ends_with("ufuk")):
		var k: Node = load("res://varlik/h_%s.scn" % q).instantiate(); add_child(k)
		for o in k.find_children("*", "VisualInstance3D", true, false): o.queue_free()
	for i in 3: await get_tree().physics_frame
	var w := Dunya.new(get_world_3d().direct_space_state, get_world_3d().space); var y: Yol = load(Harita.dosya("res://varlik/h_yol.res")); var t0 := Time.get_ticks_msec(); y.kur(); print("yol ağı %d nokta, kurulum %d ms" % [y.nokta.size(), Time.get_ticks_msec() - t0])
	Sis.harita(Harita.ad); var m := Mac.new(w, y, func(): return saat); m.tum_silah = {"A": "kurt", "S": "pars"} if OS.get_environment("HEPSI") == "1" else {}; m.hedef = 999; var b := Botlar.new(m, z); M = m; B = b
	m.haber.connect(_haber)
	for i in n * 2: b.ekle(i + 1, "A" if i % 2 == 0 else "S")
	if OS.has_environment("TUTK"): Bot.tut_k = float(OS.get_environment("TUTK"))
	if OS.has_environment("SAL"): Bot.sal = float(OS.get_environment("SAL"))
	print("oyuncular: ", ", ".join(m.hepsi().map(func(p): return p.ad))); t0 = Time.get_ticks_msec(); var dt := 1.0 / 64; var adim := 0; var tm := 0; var tb := 0; var enb := 0; var git := false
	while S.tur < hedef and adim < 64 * 200 * hedef and Time.get_ticks_msec() - t0 < int(OS.get_environment("SURE") if OS.has_environment("SURE") else "100") * 1000:
		saat += dt; adim += 1; var t := Time.get_ticks_usec(); m.tik(dt); var t2 := Time.get_ticks_usec(); b.tik(saat, dt); var t3 := Time.get_ticks_usec(); 
		if iz and b.tahta.A.git != git: git = b.tahta.A.git; print("%6.1f  %s %s %s" % [saat - bas, "GİRİŞ" if git else "plan", b.tahta.A.hedef, b.tahta.A.tarz])
		tm += t2 - t; tb += t3 - t2; enb = maxi(enb, t3 - t2)
	var N := maxf(1, S.tur); print("%d tur, %.0f sn oyun, gerçek %.1f sn; adım başına hakem %.0f, botlar %.0f mikrosn (en çok %.1f ms)" % [S.tur, saat, (Time.get_ticks_msec() - t0) / 1000.0, tm / float(adim), tb / float(adim), enb / 1000.0])
	print("silahlar ", S.silah, "  planlar ", S.plan); print("el bombaları ", S.el, "  hedeften sapma ort %.1f m, flaşın kör ettiği " % (S.sapma[0] / maxf(1, S.sapma[1])), S.flas)
	print("savunma: ", S.durum); print("kazanan ", S.kaz, "  neden ", S.neden, "  kurulan ", S.kurulan, " ", S.alan); print("tur ort %.1f sn, ilk ölüm ort %.1f sn, tur başına ölüm %.1f, kafadan %%%.0f, bıçak %d" % [S.sure / N, S.ilk / N, S.ol / N, 100.0 * S.hs / maxf(1, S.ol), S.bicak])
	var L: Array = S.yerde.keys(); L.sort_custom(func(p, q): return S.yerde[p] > S.yerde[q]); print("ölüm yerleri: ", ", ".join(L.map(func(k): return "%s %d" % [k, S.yerde[k]]))); L = b.takilan.keys(); L.sort_custom(func(p, q): return b.takilan[p] > b.takilan[q]); print("takılma: ", b.takilan.values().reduce(func(p, q): return p + q, 0), "  ", ", ".join(L.slice(0, 14).map(func(k): return "%s x%d" % [Vector3(k) * 1.2, b.takilan[k]])))
	b.birak(); get_tree().quit()
