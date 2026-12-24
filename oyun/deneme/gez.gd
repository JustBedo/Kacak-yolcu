# Taşhan'da gerçek oyuncu gövdesiyle gezinti sınaması (resimsiz): doğuş yerleri, yollar, rastgele koşup zıplama.
# godot --headless --path oyun res://deneme/gez.tscn -- <zemin.bin> [yol sayısı] [rastgele koşu]
# zemin.bin: gidilebilen zemin noktaları (x,y,z float32), 0,4 m aralıklı
extends Node3D
const A := .4
var g: Govde
var ag := AStar3D.new()
var no := {}
var P := PackedVector3Array()
var tak := {}
func gi(o := {}) -> Dictionary: var t := {"ileri": 0.0, "yan": 0.0, "zipla": false, "comel": false, "yuru": false, "kilit": false, "yaw": 0.0, "azami": 215 * Ayar.U}; t.merge(o, true); return t
func koy(y: Vector3) -> void: g.y = y; g.h = Vector3.ZERO; g.yer = true; g.cuk = 0; g.egik = false; g.zip_bas = false
func anahtar(p: Vector3) -> Vector2i: return Vector2i(roundi(p.x / A), roundi(p.z / A))
func yakin(p: Vector3) -> int: return ag.get_closest_point(p)
func yaz(ad: String, p: Vector3) -> void: var k := "%s %.1f %.1f %.1f" % [ad, p.x, p.y, p.z]; tak[k] = tak.get(k, 0) + 1
func git(a: int, b: int, ad := "") -> bool:
	var y := ag.get_point_path(a, b)
	if y.is_empty(): print("YOL YOK ", ad, " ", ag.get_point_position(a), " -> ", ag.get_point_position(b)); return false
	koy(y[0]); var i := 1; var t := gi({"ileri": 1.0}); var bek := 0; var enY := 1e9; var adim := 0; var uz := 0.0
	for k in y.size() - 1: uz += y[k].distance_to(y[k + 1])
	while i < y.size():
		while i < y.size() and Vector2(y[i].x - g.y.x, y[i].z - g.y.z).length() < .45: i += 1; enY = 1e9; bek = 0
		if i >= y.size(): break
		var d := Vector2(y[i].x - g.y.x, y[i].z - g.y.z); t.yaw = atan2(-d.x, -d.y); g.adim(t, 1.0 / 64); adim += 1
		if d.length() < enY - .02: enY = d.length(); bek = 0
		else: bek += 1
		if bek > 64: yaz("takıldı", g.y); return false
		if g.y.y < y[i].y - 2.5: yaz("düştü", g.y); return false
	if ad: print("%-26s %5.1f m, %4.1f sn, ortalama %.2f m/sn" % [ad, uz, adim / 64.0, uz / (adim / 64.0)])
	return true
func _ready() -> void:
	var arg := OS.get_cmdline_user_args(); var t0 := Time.get_ticks_msec()
	for a in ["han", "sokak", "esya"]: var k: Node = load("res://varlik/h_%s.scn" % a).instantiate(); add_child(k); for o in k.find_children("*", "VisualInstance3D", true, false): o.queue_free()
	for i in 3: await get_tree().physics_frame
	g = Govde.new(get_world_3d().space); print("yüklendi %.1f sn" % ((Time.get_ticks_msec() - t0) / 1000.0))
	var F := FileAccess.get_file_as_bytes(arg[0]).to_float32_array(); var dolu := 0
	for i in F.size() / 3:
		var p := Vector3(F[i * 3], F[i * 3 + 1], F[i * 3 + 2]); var u := p + Vector3(0, .50, 0) # gövde altındaki en yüksek basamağa oturur
		if g.dolu(u, false): dolu += 1; continue
		g._tara(u, Vector3(0, -.75, 0)); p.y = u.y + g._git.y
		P.append(p); ag.add_point(P.size() - 1, p); var k := anahtar(p)
		if not no.has(k): no[k] = []
		no[k].append(P.size() - 1)
	for i in P.size():
		var k := anahtar(P[i])
		for d in [Vector2i(1, 0), Vector2i(0, 1), Vector2i(1, 1), Vector2i(1, -1)]:
			for j in no.get(k + d, []): if absf(P[j].y - P[i].y) < .44: ag.connect_points(i, j)
	print("zemin %d nokta, gövdenin sığmadığı %d (kenarlar)" % [P.size(), dolu])
	# doğuş yerleri
	var D := {"A": [], "B": []}
	for q in [[26.4, 48.6], [24.9, 50], [23.1, 51.2], [25.2, 52.7], [37.4, 48.6], [39.6, 49], [38.2, 50.9], [40.4, 51.3]]: D.A.append(Vector3(q[0] * 1.2, 0, q[1] * 1.2))
	for q in [[27, 4], [29.5, 3.6], [32, 4], [34.5, 3.6], [28.2, 6.6], [30.8, 6.8], [33.4, 6.6], [25.6, 6.2]]: D.B.append(Vector3(q[0] * 1.2, 1.8, q[1] * 1.2))
	for t in D: for p in D[t]: if g.dolu(p + Vector3(0, .05, 0), false): print("DOĞUŞ DOLU ", t, " ", p)
	# başlıca yollar
	var Y := {"çarşı": Vector3(38.4, 1.8, 25), "A meydanı": Vector3(57, 1.8, 6.6), "balkon": Vector3(58, 3.6, 17), "B avlusu": Vector3(16.2, 1.8, 23), "havuz başı": Vector3(20.5, 1.8, 17.6), "A uzun": Vector3(67.8, 1.8, 30), "abbara": Vector3(9, 0, 55.6), "alt geçit": Vector3(27, 0, 42), "dükkan": Vector3(28.8, 1.8, 25)}
	for ad in Y: git(yakin(D.A[0]), yakin(Y[ad]), "saldıran -> " + ad)
	for ad in Y: git(yakin(D.B[2]), yakin(Y[ad]), "savunan -> " + ad)
	# rastgele yollar
	seed(5); var n := int(arg[1]) if arg.size() > 1 else 150; var iyi := 0; var t1 := Time.get_ticks_msec()
	for i in n: if git(randi() % P.size(), randi() % P.size()): iyi += 1
	print("rastgele yol %d/%d (%.1f sn)" % [iyi, n, (Time.get_ticks_msec() - t1) / 1000.0])
	# rastgele koşma, zıplama, çömelme: duvardan geçme, haritadan çıkma, sıkışma
	var m := int(arg[2]) if arg.size() > 2 else 1500; t1 = Time.get_ticks_msec(); var dis := 0; var cok := 0.0; var izs := 0
	for i in m:
		var iz := []; koy(P[randi() % P.size()]); var t := gi({"ileri": 1.0, "yaw": randf() * TAU}); var zip := randf() < .5; var com := randf() < .3
		for k in 160:
			if k % 40 == 39: t.yaw += randf_range(-1.5, 1.5)
			t.zipla = zip and k % 30 < 2; t.comel = com and k % 60 > 30; var b := Time.get_ticks_usec(); g.adim(t, 1.0 / 64); cok = maxf(cok, Time.get_ticks_usec() - b)
			iz.append(g.y); if g.y.y > iz[0].y + 1.9 and izs < 6: izs += 1; print("YÜKSELDİ ", iz.slice(-50).filter(func(q): return iz.find(q) % 5 == 0).map(func(q): return "%.2f %.2f %.2f" % [q.x, q.y, q.z])); break
			if g.y.y < -1.5: break
		var e := P[yakin(g.y)]; var u := Vector2(e.x - g.y.x, e.z - g.y.z).length()
		if g.y.y < -1.: dis += 1; yaz("ALTA DÜŞTÜ", g.y)
		elif u > 1.4: dis += 1; yaz("DIŞARI", g.y)
		elif g.y.y > e.y + 1.4 and g.yer: yaz("yüksekte", g.y)
		if g.dolu(g.y + Vector3(0, .01, 0), g.egik): yaz("sıkıştı", g.y)
	print("rastgele koşu %d, dışarı çıkan %d, adım başına en çok %.0f mikrosn, toplam %.1f sn" % [m, dis, cok, (Time.get_ticks_msec() - t1) / 1000.0])
	var L := tak.keys(); L.sort_custom(func(a, b): return tak[a] > tak[b])
	for k in L.slice(0, 40): print("  %3d  %s" % [tak[k], k])
	g.birak(); get_tree().quit()
