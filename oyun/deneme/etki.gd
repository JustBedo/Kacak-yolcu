# Patlama, sis, yangın ve flaşı küçük bir düzlükte dener ve resim çeker: -- deneme <resim öneki> "komut;komut;..."
# canli:<sn> (3B açık bekle) | kam:<x,y,z>:<x,y,z>[:<açı>] | at:<tür>:<x,y,z>[:<hız x,y,z>] | bekle:<sn> | resim:<ad> | del:<x,y,z>:<x,y,z> | adam:<takım>:<x,y,z> | sade (parlama ve köşe gölgesi yok)
extends Node3D
var t := 0.0
var bom: BombaGor
var kural: Bombalar
var kam := Camera3D.new()
var gorme := []
func _v(a: String) -> Vector3: var y := a.split_floats(","); return Vector3(y[0], y[1], y[2])
func _kutu(p: Vector3, b: Vector3, renk: Color, doku := "") -> void:
	var o := MeshInstance3D.new(); var q := BoxMesh.new(); q.size = b; o.mesh = q; o.position = p; var m: Material = Malzeme.al(doku) if doku else null
	if m == null: var s := StandardMaterial3D.new(); s.albedo_color = renk; s.roughness = .9; m = s
	o.material_override = m; add_child(o); var g := StaticBody3D.new(); g.collision_layer = 1 | 4; var c := CollisionShape3D.new(); var k := BoxShape3D.new(); k.size = b; c.shape = k; g.add_child(c); o.add_child(g)
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); seed(4); var vp := get_viewport(); vp.disable_3d = true; var ort := Ortam.new(); add_child(ort); Engine.physics_ticks_per_second = 64
	_kutu(Vector3(0, -.5, 0), Vector3(60, 1, 60), Color(.42, .39, .34)); _kutu(Vector3(0, 1.5, -9), Vector3(24, 3, .5), Color(.62, .55, .44))
	for i in 5: _kutu(Vector3(-8 + i * 4, .9, -4.5), Vector3(.12, 1.8, .12), Color(.5, .12, .08)) # derinlik için kazıklar
	add_child(kam); kam.position = Vector3(0, 1.6, 9); kam.fov = 60; kam.current = true
	var w := Dunya.new(get_world_3d().direct_space_state, get_world_3d().space); var ef := Efekt.new(w); add_child(ef); var ses := Ses.new(); add_child(ses); Sis.harita("talim"); Sis.gunes = ort.gunes.global_basis.z
	bom = BombaGor.new(ef, ses, func(): return t); add_child(bom); bom.gozum = func(): return [kam.global_position, kam.rotation.y, kam.rotation.x]; bom.sars = func(_g): pass; bom.kor.connect(func(e): gorme = e; print("kör ", e))
	kural = Bombalar.new(w, func(): return t); kural.haber.connect(bom.al); kural.patladi.connect(func(tip, p, _k): print("%.2f patladı " % t, tip, p)); kural.yakti.connect(func(_p, _r, _k, _t, _L): pass)
	for i in 4: await get_tree().physics_frame
	var bas := Time.get_ticks_msec()
	for q in a[2].split(";", false):
		var c := q.strip_edges().split(":")
		match c[0]:
			"kam": kam.look_at_from_position(_v(c[1]), _v(c[2])); if c.size() > 3: kam.fov = float(c[3])
			"at": kural.firlat(0, c[1], _v(c[2]), _v(c[3]) if c.size() > 3 else Vector3.ZERO)
			"bekle":
				for i in int(float(c[1]) * 60): await get_tree().process_frame
			"canli": # parçacıklar yalnız çizilirken yürür: patlama gibi şeylere bakmadan önce
				vp.disable_3d = false
				for i in int(float(c[1]) * 60): await get_tree().process_frame
				vp.disable_3d = true
			"del": bom.mermi(_v(c[1]), [[{"p": _v(c[2])}]], Ayar.silah("kurt"))
			"sade": ort.e.ssao_enabled = false; ort.e.glow_enabled = false
			"adam": var k := Karakter.new(); add_child(k); k.takim(c[1]); k.sec("kurt"); k.position = _v(c[2])
			"resim":
				vp.disable_3d = false
				for i in 2: await get_tree().process_frame
				await RenderingServer.frame_post_draw; vp.get_texture().get_image().save_png(a[1] + c[1] + ".png"); vp.disable_3d = true; print("resim %s %.1f sn" % [c[1], (Time.get_ticks_msec() - bas) / 1000.0])
	print("bitti"); Derle.cik(get_tree())
func _physics_process(dt: float) -> void: t += dt; if kural: kural.tik()
func _process(dt: float) -> void: if bom: bom.guncelle(dt)
