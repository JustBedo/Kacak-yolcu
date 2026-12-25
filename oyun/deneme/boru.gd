extends Node3D
# Küçük sahnede hangi efektin çizim anında program derlettiği: aynı şey ikinci kez çizilince 0 olmalı
var _b := []
func say(ad: String) -> void:
	var y := []; for k in [7, 8, 9, 10]: y.append(RenderingServer.get_rendering_info(k))
	if _b: print("%-14s örgü %3d yüzey %3d ÇİZİM %3d özel %3d" % [ad, y[0] - _b[0], y[1] - _b[1], y[2] - _b[2], y[3] - _b[3]])
	_b = y
func kare(n: int) -> void:
	for i in n: await RenderingServer.frame_post_draw
func _ready() -> void:
	Ayarlar.yukle(); var ort := Ortam.new(); add_child(ort); Ayarlar.uygula(get_viewport(), ort); var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(30, 30); z.mesh = pm; add_child(z); var kam := Camera3D.new(); add_child(kam); kam.position = Vector3(0, 1.6, 0); kam.make_current(); say("")
	var w := Dunya.new(get_world_3d().direct_space_state, get_world_3d().space); var ef := Efekt.new(w); add_child(ef); await kare(5); say("boş sahne"); await kare(3); say("boş 2")
	for i in 3: ef.kovan(Vector3(0, 1.8, -2), Vector3.UP, 1.0 if i == 0 else .62, 1, false); await kare(3); say("kovan %d" % i); ef.temizle(); await kare(2)
	for i in 3: ef.izmermi(Vector3(0, 1.6, -1), Vector3(4, 1.6, -40)); await kare(2); say("çizgi %d" % i); ef.temizle(); await kare(2)
	for i in 3: ef.isik(Vector3(0, 1.8, -2), 3, .5); await kare(3); say("ışık %d" % i); await kare(4)
	for i in 3: ef.kovan(Vector3(0, 1.8, -2), Vector3.UP, 1.0, 1, false); ef.isik(Vector3(0, 1.8, -2), 3, .5); await kare(3); say("kovan+ışık %d" % i); ef.temizle(); await kare(4)
	for i in 3: ef.carpma(Vector3(0, .01, -3), Vector3.UP, "metal"); ef.carpma(Vector3(0, .01, -3), Vector3.UP, "tas"); await kare(3); say("çarpma %d" % i); await kare(3)
	for q in [["pars", 0], ["pars", 0], ["pars", 61216], ["pars", 61216], ["kurt", 10211], ["kurt", 0], ["pars", 61216]]:
		for el in [true, false]:
			var d := Node3D.new(); kam.add_child(d); d.position = Vector3(0, -.1, -1.2)
			for g in Ayar.bilgi(q[0]).gruplar: var o := MeshInstance3D.new(); o.name = g; o.mesh = Depo.orgu(q[0], g); o.layers = Efekt.EL_K if el else Efekt.KISI_K; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF if el else GeometryInstance3D.SHADOW_CASTING_SETTING_ON; d.add_child(o); Kaplama.ver(o, q[0], q[1], el)
			await kare(3); say("%s %d %s" % [q[0], q[1], "el" if el else "kişi"]); d.free(); await kare(1)
	var e := Elde.new(); kam.add_child(e); e.takim("A")
	for q in [["pars", 0], ["pars", 61216], ["kurt", 0], ["kurt", 10211], ["pars", 0]]: e.sec(q[0], q[1]); _katman(e, Efekt.EL_K); await kare(4); say("elde %s %d" % q)
	var k := Karakter.new(); add_child(k); k.position = Vector3(0, 0, -3); k.takim("S")
	for q in [["pars", 0], ["pars", 61216], ["kurt", 0], ["kurt", 10211], ["pars", 0]]: k.sec(q[0], q[1]); k.guncelle(.016, Vector3.ZERO, 0, 0, 0); _katman(k, Efekt.KISI_K); await kare(4); say("kişide %s %d" % q)
	for n in [k]: _golge(n); await kare(3); say("yalnız gölge")
	Derle.cik(get_tree())
func _golge(n: Node) -> void:
	if n is GeometryInstance3D: n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
	for c in n.get_children(): _golge(c)
func _katman(n: Node, l: int) -> void:
	if n is VisualInstance3D: n.layers = l
	for c in n.get_children(): _katman(c, l)
