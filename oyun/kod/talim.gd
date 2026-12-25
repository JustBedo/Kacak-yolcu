class_name Talim
extends Sahne
# Talim alanı: yürüme, ateş etme ve hareketli hedefler. Yeni silah ve hareketler önce burada denenir
var hed: Array = [] # {id, k: Karakter, y, yaw, cuk, h, can, yol, u, t}
var kural: Bombalar
var beden: Oteki # kendi gövden: gölgesi ve aşağı bakınca görülen bacakların
func _hazirla(o: Oyuncu) -> void:
	Sis.harita(izgara); kural = Bombalar.new(w, func(): return _saat); kural.haber.connect(bom.al); kural.patladi.connect(_patladi); kural.yakti.connect(_yakti); _ellerim(o)
	o.hedefler = _hedefler; o.elde.takim(takim); o.yedek_bitmez = true; o.ver("kurt"); o.ver("kumru" if takim == "S" else "serce"); o.c4 = true; var d := dogus(); o.dog(d[0], d[1]); o.sec("kurt"); o.atti.connect(_atti)
	beden = Oteki.new(0, {"ad": "", "tk": takim}, w); add_child(beden); beden.gizle(true); beden.dogdu(); o.beden = beden
	for q in adamlar():
		var k := Karakter.new(); add_child(k); k.takim(q[0], hed.size() % 5); k.sec("kurt"); hed.append({"id": hed.size() + 1, "k": k, "tk": q[0], "a": q[1], "b": q[2], "v": q[3], "cuk": q[4], "y": q[1], "yaw": 0.0, "u": randf(), "yon": 1.0, "can": 100.0, "t": 0.0})
# 1 ve 2'ye yeniden basınca aynı yuvadaki sıradaki silah gelir: her silah denenebilsin
func _unhandled_input(ev: InputEvent) -> void:
	if oy and oy.girdi and oy.canli and not ev.is_echo():
		for y in 2:
			var e = oy.iki if y else oy.bir
			if ev.is_action_pressed("s%d" % (y + 1)) and e and oy.sil == e.s: var L: Array = Ayar.v.sira.filter(func(a): return Ayar.v.silah[a].yuva == y + 1 and Ayar.model(a) == a); oy.ver(L[(L.find(e.s) + 1) % L.size()]); oy.sec((oy.iki if y else oy.bir).s, true); return
	super(ev)
# ---- el bombaları: attıkça yenisi gelir ----
func _ellerim(o: Oyuncu) -> void: for a in ["he", "flas", "sis", "molotof", "yangin"]: o.el[a] = 9
func _firlatti(b: Dictionary) -> void: kural.firlat(0, b.tip, b.o, b.v); _ellerim(oy)
func _patladi(tip: String, p: Vector3, _kim: int) -> void:
	if tip != "he": return
	for h in hed: if h.can > 0 and h.tk != takim: var c: Vector3 = h.y + Vector3(0, 1, 0); var d := p.distance_to(c); if d < 9.7 and w.gorur(p + Vector3(0, .12, 0), c): _yarala(h, Ayar.zirhla(99 * exp(-d * d / (2 * 3.25 * 3.25)), .575, 100, true)[0], c - p)
func _yakti(_p: Vector3, _r: float, _kim: int, _tip: String, L: Array) -> void:
	for h in hed: if h.can > 0 and h.tk != takim: for q in L: if Vector2(q.x - h.y.x, q.z - h.y.z).length() < .72 and absf(q.y - h.y.y) < 1: _yarala(h, 9, Vector3.UP); break
func _yarala(h: Dictionary, can: float, yon: Vector3) -> void:
	h.can -= can; gos.isaret = 1; gos.isaret_kafa = false; h.k.vuruldu(yon.normalized(), false); ses.cal("oldur" if h.can <= 0 else "vuc", .4)
	if h.can <= 0: h.t = 2.5; h.k.agac.active = false
func _process(dt: float) -> void:
	if oy == null: return
	bom.guncelle(dt); beden.guncelle(an(), dt)
# haritaya göre değişenler
var izgara := "talim" # sisin yayıldığı boşluk ızgarası
var takim := "S" # oyuncunun takımı; karşı takımdakiler vurulur
func dogus() -> Array: return [Vector3(0, .05, 13), 0.0]
func adamlar() -> Array: # [takım, a, b, hız, çömelme]
	return [["A", Vector3(-6, 0, -3), Vector3(6, 0, -3), 5.4, 0.0], ["A", Vector3(-9, 0, -9), Vector3(-2, 0, -12), 2.8, 0.0], ["A", Vector3(3.2, 0, -6), Vector3(3.2, 0, -6), 0.0, 1.0], ["A", Vector3(7, 0, -11), Vector3(7, 0, 2), 5.4, 0.0], ["S", Vector3(-4.5, 0, 9), Vector3(-4.5, 0, 9), 0.0, 0.0], ["A", Vector3(0, 0, -13), Vector3(0, 0, -13), 0.0, 0.0]]
func _kesti(b: Dictionary) -> void:
	super(b)
	if b.kim == null: return
	var h: Dictionary = hed[b.kim - 1]; h.can -= Ayar.zirhla(Bicak.hasar(b.agir, b.ark), Ayar.silah("bicak").zirh, 100, true)[0]; gos.isaret = 1; gos.isaret_kafa = false; h.k.vuruldu(Isabet.bakis(oy.yaw, oy.pitch), false)
	if h.can <= 0: ses.cal("oldur", .5); h.t = 2.5; h.k.agac.active = false
func _hedefler() -> Array: return hed.filter(func(h): return h.can > 0 and h.tk != takim)
func _atti(b: Dictionary) -> void:
	var s := Ayar.silah(b.s)
	for iz in b.iz:
		if iz and iz[0].m: ses.cal3("c_" + Dunya.MAL[iz[0].m].ses, iz[0].p, .5, 3, 45)
	for v in b.vur:
		var h: Dictionary = hed[v[0] - 1]
		if h.can <= 0: continue
		var c: float = Ayar.menzil_hasar(s, v[2]) * float(Ayar.v.carpan[v[1]]) * v[3] * v[4]; h.can -= Ayar.zirhla(c, s.zirh, 100, v[1] != 3)[0]; gos.isaret = 1; gos.isaret_kafa = v[1] == 0; ses.cal("oldur" if h.can <= 0 else "kafa" if v[1] == 0 else "vuc", .5); h.k.vuruldu(Isabet.bakis(oy.yaw, oy.pitch), v[1] == 0)
		if h.can <= 0: h.t = 2.5; h.k.agac.active = false
func _physics_process(dt: float) -> void:
	if oy == null: return
	_saat += dt; kural.tik(); beden.ekle({"t": _saat, "y": oy.g.y, "h": oy.g.h, "yaw": oy.yaw, "pitch": oy.pitch, "cuk": oy.g.cuk, "yerde": oy.g.yer, "sil": oy.sil, "dol": oy.dol_bit > 0, "bos": oy.elde.bos, "kul": false, "durb": oy.durb, "eld": oy.el_d}, _saat)
	for h in hed:
		var k: Karakter = h.k
		if h.can <= 0:
			h.t -= dt; k.rotation.x = move_toward(k.rotation.x, PI / 2 * .97, dt * 5)
			if h.t <= 0: h.can = 100.0; k.rotation = Vector3.ZERO; k.agac.active = true
			continue
		var d: Vector3 = h.b - h.a; var L := d.length(); var hiz := Vector3.ZERO
		if L > .1:
			h.u += h.yon * h.v * dt / L
			if h.u > 1 or h.u < 0: h.u = clampf(h.u, 0, 1); h.yon *= -1
			hiz = d / L * h.v * h.yon; h.y = h.a + d * h.u
		var f: Vector3 = oy.g.y - h.y; h.yaw = lerp_angle(h.yaw, atan2(-f.x, -f.z), 1 - exp(-dt * 6)); k.position = h.y; k.guncelle(dt, hiz, h.yaw, atan2(oy.g.y.y + 1.3 - 1.4, Vector2(f.x, f.z).length()), h.cuk)
# ---- alan ----
static func ph(ad: String, olcek := 1.0) -> ORMMaterial3D:
	var m := ORMMaterial3D.new(); m.albedo_texture = load("res://doku/ph_%s_renk.jpg" % ad); m.normal_enabled = true; m.normal_texture = load("res://doku/ph_%s_nor.jpg" % ad); m.orm_texture = load("res://doku/ph_%s_orm.jpg" % ad); m.uv1_scale = Vector3.ONE / olcek; m.ao_light_affect = .3; m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC; return m
static func kutu_orgu(b: Vector3) -> ArrayMesh:
	var s := SurfaceTool.new(); s.begin(Mesh.PRIMITIVE_TRIANGLES)
	for e in 3:
		for i in [-1.0, 1.0]:
			var n := Vector3.ZERO; n[e] = i; var u := Vector3.UP.cross(n) if e != 1 else Vector3(1, 0, 0); var v := Vector3.UP if e != 1 else Vector3(0, 0, -i); var U := absf(u.dot(b)); var V := absf(v.dot(b)); var o := n * b / 2; var k := [[-1, -1], [1, -1], [1, 1], [-1, 1]]
			for t in [0, 2, 1, 0, 3, 2]: s.set_normal(n); s.set_tangent(Plane(u, 1.0)); s.set_uv(Vector2(k[t][0] * U / 2, -k[t][1] * V / 2)); s.add_vertex(o + u * k[t][0] * U / 2 + v * k[t][1] * V / 2)
	return s.commit()
func kutu(p: Vector3, b: Vector3, mal: Material, m: String, donme := 0.0) -> void:
	var o := MeshInstance3D.new(); o.mesh = kutu_orgu(b); o.material_override = mal; var c := StaticBody3D.new(); c.set_meta(&"m", m); var s := CollisionShape3D.new(); var q := BoxShape3D.new(); q.size = b; s.shape = q; c.add_child(s); c.add_child(o); c.position = p; c.rotation.y = donme; add_child(c)
func esya(ad: String, p: Vector3, donme: float, b: Vector3, m: String) -> void:
	var o: Node3D = load("res://model/%s/%s_2k.gltf" % [ad, ad]).instantiate(); var c := StaticBody3D.new(); c.set_meta(&"m", m); var s := CollisionShape3D.new(); var q := BoxShape3D.new(); q.size = b; s.shape = q; s.position.y = b.y / 2; c.add_child(s); c.add_child(o); c.position = p; c.rotation.y = donme; add_child(c)
func _alan() -> void:
	Sis.harita(izgara); var t := get_tree(); var p := Perde.new("TALİM ALANI", "Hedefler, sonsuz mermi", "res://doku/ana.jpg"); add_child(p); await t.process_frame; await t.process_frame; p.dilim(0, .7); p.yaz("silahlar ve karakterler okunuyor"); await Depo.yukle(t, p.oran); await Derle.basla(t)
	if not is_inside_tree(): return
	var yer := ph("cobblestone_floor_08", 2.0); var tas := ph("sandstone_blocks_05", 3.0); var tug := ph("white_sandstone_bricks_03", 2.0)
	kutu(Vector3(0, -.25, 0), Vector3(30, .5, 36), yer, "tas")
	for q in [[Vector3(0, 2.2, -17.75), Vector3(30, 4.4, .5)], [Vector3(0, 2.2, 17.75), Vector3(30, 4.4, .5)], [Vector3(-14.75, 2.2, 0), Vector3(.5, 4.4, 35)], [Vector3(14.75, 2.2, 0), Vector3(.5, 4.4, 35)]]: kutu(q[0], q[1], tas, "tas"); kutu(q[0] + Vector3(0, 2.28, 0), Vector3(q[1].x + .16, .16, q[1].z + .16), tug, "tas")
	for q in [[Vector3(-8, 1.5, 3), Vector3(6, 3, .45)], [Vector3(9, 1.5, 5), Vector3(5, 3, .45)], [Vector3(-3.5, .55, -6.5), Vector3(4, 1.1, .4)], [Vector3(10, 1.5, -7), Vector3(.45, 3, 6)]]: kutu(q[0], q[1], tug, "tas"); kutu(q[0] + Vector3(0, q[1].y / 2 + .05, 0), Vector3(q[1].x + .1, .1, q[1].z + .1), tas, "tas")
	for i in 4: kutu(Vector3(-12.2 + i * .0, .15 + i * .3, -2 - i * .34), Vector3(4.2, .3 + 0 * i, 1.4), tug, "tas") if i < 0 else kutu(Vector3(-12.3, .09 + i * .18, -4 - i * .34), Vector3(4, .18 + i * .0, 3.0 - i * .34), tug, "tas")
	esya("wooden_crate_02", Vector3(4.4, 0, -4.6), .2, Vector3(.53, .46, 1.17), "ahsap"); esya("wooden_crate_02", Vector3(4.5, .46, -4.6), .1, Vector3(.53, .46, 1.17), "ahsap"); esya("wooden_crate_01", Vector3(2.2, 0, -5.4), 1.2, Vector3(.83, .36, .42), "ahsap"); esya("wooden_crate_02", Vector3(-6.5, 0, 4.2), 1.5, Vector3(.53, .46, 1.17), "ahsap")
	esya("wine_barrel_01", Vector3(-7.9, 0, 4.1), .7, Vector3(.6, .87, .6), "ahsap"); esya("wine_barrel_01", Vector3(-8.7, 0, 4.0), 2.1, Vector3(.6, .87, .6), "ahsap"); esya("Barrel_01", Vector3(8.4, 0, -4.6), .4, Vector3(.48, .87, .48), "metal"); esya("Barrel_01", Vector3(9.0, 0, -5.1), 1.4, Vector3(.48, .87, .48), "metal"); esya("Barrel_01", Vector3(-1.2, 0, 2.6), 2.4, Vector3(.48, .87, .48), "metal")
	p.yaz("son hazırlıklar"); await Isitma.yap(self, p, Vector3(10, 2.2, .5)); p.queue_free()
