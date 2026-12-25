class_name Isitma
# Yükleme ekranının arkasında prova: bütün silahlar, iki takım, patlama, sis ve yangın bir kez çizilir.
# Ekran kartı programları ve dokular o sırada hazırlanır; ilk atışta ya da ilk bombada oyun takılmaz
# KAM: provanın yapıldığı boş yer, batıya bakar
static var _biten := []
static func yeniden(s: Sahne, p: Perde) -> void: # görüntü kalitesi değişti: programların çoğu yeniden hazırlanır
	var vp := s.get_viewport(); vp.disable_3d = true; Ayarlar.uygula(vp, s.ort); await Derle.bekle(s.get_tree(), p)
	if Harita.sag(s): _biten.clear(); await yap(s, p)
static func yap(s: Sahne, p: Perde, KAM := Vector3(41.5, 3.2, 19)) -> void:
	if Derle.ekransiz(): return
	if KAM in _biten or not s.uc_boyut and not OS.has_environment("ISITMA"): await Derle.bekle(s.get_tree(), p); return
	print_verbose("Isitma: başladı"); _biten.append(KAM); Ayarlar.uygula(s.get_viewport(), s.ort) # görüntü kalitesi programların parçası: prova oyundaki ayarla yapılır
	var t := s.get_tree(); var vp := s.get_viewport(); var ucb := vp.disable_3d; vp.disable_3d = true; var kam := Camera3D.new(); kam.fov = 74; kam.far = 300; s.add_child(kam); kam.transform = Transform3D(Basis(Vector3.UP, PI / 2), KAM); kam.make_current(); s.ses.sessiz = true
	var i := 0
	for m: String in Depo.modeller():
		for q in ([[true, 0], [false, 0], [true, 1], [false, 1]] if Kaplama.bilgi(m) else [[true, 0], [false, 0]]): # birinci ve üçüncü şahıs; sade ve kaplamalı
			var el: bool = q[0]; var d := Node3D.new(); kam.add_child(d); d.position = Vector3((i % 11 - 5) * .42, .95 - (i / 11) * .40, -3.0); d.scale = Vector3.ONE * .6; i += 1; var kp := Kaplama.kod(1 + i % (Kaplama.L.size() - 1)) if q[1] else 0
			for g in Ayar.bilgi(m).gruplar: var o := MeshInstance3D.new(); o.name = g; o.mesh = Depo.orgu(m, g); o.layers = Efekt.EL_K if el else Efekt.KISI_K; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF if el else GeometryInstance3D.SHADOW_CASTING_SETTING_ON; d.add_child(o); Kaplama.ver(o, m, kp, el)
	for q in [["A", "molotof"], ["S", "c4"]]: # iki takımın gövdesi ve eldivenli kolları, molotofun fitili, bombanın göstergesi
		var k := Karakter.new(); kam.add_child(k); k.position = Vector3(-1.2 if q[0] == "A" else 1.2, -1.6, -4.5); k.takim(q[0], 1); k.sec("kurt" if q[0] == "A" else "pars"); k.guncelle(.016, Vector3.ZERO, 0, 0, 0); _katman(k, Efekt.KISI_K)
		var e := Elde.new(); kam.add_child(e); e.takim(q[0]); e.sec(q[1]); _katman(e, Efekt.EL_K); if e.fitil: e.fitil.yak()
	var gm := MultiMesh.new(); gm.transform_format = MultiMesh.TRANSFORM_3D; gm.use_colors = true; gm.use_custom_data = true; gm.mesh = Depo.al("res://varlik/guvercin.res"); gm.instance_count = 1; gm.set_instance_transform(0, Transform3D.IDENTITY); var gu := MultiMeshInstance3D.new(); gu.multimesh = gm; gu.material_override = Guvercin.mal(); gu.layers = Efekt.KISI_K; gu.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC; kam.add_child(gu); gu.position = Vector3(0, -.9, -2.6)
	await Derle.bekle(t, p)
	if not Harita.sag(s): return
	vp.disable_3d = false # bütün malzemeler kuruldu; çizim, programları bitince başlar
	var on := KAM + Vector3(-6, -1.2, 0); var yer := KAM + Vector3(-5, -1.35, 1.5); var an := s.an(); s.ef.patlama(on, 1.0); s.ef.izmermi(KAM + Vector3(-1, 0, 0), on + Vector3(-20, 1, 0)); s.ef.namlu_dumani(on, Vector3.UP); s.ef.kan(on, Vector3.LEFT, true)
	for a in [false, true]: s.ef.kovan(KAM + Vector3(-2, .3, .3), Vector3.UP, 1.0, Efekt.DUNYA_K, a); var al := Alev.new(a, Efekt.EL_K if a else Efekt.KISI_K); kam.add_child(al); al.position = Vector3(.3, 0, -2); al.yak(.4)
	for m in ["tas", "metal", "ahsap"]: s.ef.carpma(yer + Vector3(-1, 0, -1), Vector3.UP, m)
	s.bom.al({"t": "pat", "tip": "sis", "id": -1, "i": 0, "p": yer + Vector3(-3, 0, 0), "son": an + 30.0}); s.bom.al({"t": "pat", "tip": "molotof", "id": -2, "i": 0, "p": yer, "son": an + 30.0, "alev": [[yer, 0.0], [yer + Vector3(-.7, 0, 0), .0], [yer + Vector3(0, 0, .7), .0], [yer + Vector3(-.7, 0, .7), .0]]})
	var say := -1; var ayni := 0 # yeni program derlenmeyen birkaç kare geçince biter
	for n in 240:
		s.bom.guncelle(.016); await t.process_frame; await RenderingServer.frame_post_draw
		if not Harita.sag(s): return
		var y := 0
		for k in [6, 7, 8, 9, 10]: y += RenderingServer.get_rendering_info(k)
		ayni = ayni + 1 if y == say else 0; say = y
		if n >= 12 and ayni >= 4 and s.bom.sis_hazir(): break
	print_verbose("Isitma: bitti"); s.bom.temizle(); s.ef.sifirla(); s.ses.sessiz = false; kam.queue_free(); vp.disable_3d = ucb
static func _katman(n: Node, k: int) -> void:
	if n is VisualInstance3D: n.layers = k
	for c in n.get_children(): _katman(c, k)
