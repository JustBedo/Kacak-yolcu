# Doğuş yerinden kımıldamadan kimse vurulamasın: her takımın doğuş noktasından görünen yerlere düşmanın en erken varış süresi.
# godot --headless --path oyun res://deneme/dogus.tscn
extends Node3D
func _ready() -> void:
	if OS.has_environment("HARITA"): Harita.sec(OS.get_environment("HARITA"))
	for q in Harita.PARCA.filter(func(x): return not x.ends_with("ufuk")):
		var k: Node = load("res://varlik/h_%s.scn" % q).instantiate(); add_child(k)
		for o in k.find_children("*", "VisualInstance3D", true, false): o.queue_free()
	for i in 3: await get_tree().physics_frame
	var w := Dunya.new(get_world_3d().direct_space_state); var y: Yol = load(Harita.dosya("res://varlik/h_yol.res")); y.kur(); var N := y.nokta.size(); var kom := []; kom.resize(N)
	for i in N: kom[i] = []
	for j in range(0, y.bag.size(), 3): kom[y.bag[j]].append(y.bag[j + 1]); if y.bag[j + 2] == 0: kom[y.bag[j + 1]].append(y.bag[j])
	var sure := {}
	for t in ["A", "S"]: # doğuştan her noktaya en kısa koşu (sn): 0,1 m'lik kovalarla Dijkstra
		var d := PackedFloat32Array(); d.resize(N); d.fill(INF); var kova := {}
		for p in Harita.DOGUS[t]: var i := y.yakin(p); d[i] = 0; kova.get_or_add(0, []).append(i)
		var c := 0
		while c < 2500:
			for i in kova.get(c, []):
				if int(d[i] * 10) != c: continue
				for j in kom[i]:
					var u := d[i] + y.nokta[i].distance_to(y.nokta[j])
					if u < d[j] - 1e-4: d[j] = u; kova.get_or_add(int(u * 10), []).append(j)
			kova.erase(c); c += 1
		sure[t] = d
	for t in ["A", "S"]:
		var K := "S" if t == "A" else "A"; var en := INF; var L := []; var gor := 0; var enuz := 0.0
		for p in Harita.DOGUS[t]:
			var e: Vector3 = p + Vector3(0, Govde.GOZ_AYAK, 0)
			for i in N:
				var q := y.nokta[i]
				if not w.gorur(e, q + Vector3(0, 1.62, 0)) and not w.gorur(e, q + Vector3(0, 1.0, 0)): continue
				gor += 1; enuz = maxf(enuz, e.distance_to(q)); var s: float = sure[K][i] / (215 * Ayar.U); L.append([s, q, p])
		L.sort_custom(func(a, b): return a[0] < b[0]); print("%s doğuşu: görünen %d nokta, en uzak görüş %.0f m; düşman en erken %.1f sn sonra görünür: %s (bakan %s)" % [t, gor, enuz, L[0][0], L[0][1], L[0][2]])
		var ad := {}
		for q in L: if q[0] < 15: ad[Harita.yer_adi(q[1])] = minf(ad.get(Harita.yer_adi(q[1]), INF), q[0])
		print("    15 sn'den erken: ", ad)
	if OS.get_cmdline_user_args().has("aday"): # doğuş bölgesindeki bütün noktalar: düşman en erken ne zaman görünür
		for t in ["A", "S"]:
			var K := "S" if t == "A" else "A"; var L := []
			for i in N:
				var q := y.nokta[i]
				if y.uzak[i] < 1 or not (Harita.ALIM[t] as Rect2).has_point(Vector2(q.x, q.z)): continue
				var en := INF
				for j in N: if sure[K][j] < en and (w.gorur(q + Vector3(0, 1.63, 0), y.nokta[j] + Vector3(0, 1.62, 0)) or w.gorur(q + Vector3(0, 1.63, 0), y.nokta[j] + Vector3(0, 1.0, 0))): en = sure[K][j]
				L.append("%.1f %.1f %.1f" % [q.x, q.z, en / (215 * Ayar.U)])
			print("ADAY ", t, " ", ";".join(L))
	if OS.get_cmdline_user_args().has("tut"): # savunma yerleri: girişi gören ama başka yerlerden az görünen noktalar
		var gi: Array = str_to_var(OS.get_environment("GIRIS")) # [alan, girişin ortası]
		for g in gi:
			var r: Rect2 = Harita.HEDEF[g[0]][0].grow(5.5); var L := []; var gn := []; var dis := []
			for i in N:
				var q := y.nokta[i]
				if q.distance_to(g[1]) < 2.2: gn.append(q)
				elif i % 7 == 0 and not r.grow(-3).has_point(Vector2(q.x, q.z)) and sure.A[i] < sure.S[i] + 60: dis.append(q)
			for i in range(0, N, 3):
				var q := y.nokta[i]; var uz: float = q.distance_to(g[1])
				if y.uzak[i] > 2 or not r.has_point(Vector2(q.x, q.z)) or absf(q.y - 2.1) > .3 or uz < 7 or uz > 26: continue
				var e := q + Vector3(0, 1.62, 0); var a := 0
				for k in range(0, gn.size(), 4): if w.gorur(e, gn[k] + Vector3(0, 1.3, 0)): a += 1
				var oran := a / ceilf(gn.size() / 4.0)
				if oran < .3: continue
				var b := 0
				for k in dis: if w.gorur(e, k + Vector3(0, 1.62, 0)): b += 1
				L.append([oran * 1.0 - b * 6.0 / dis.size() + (.25 if y.uzak[i] <= 1 else 0.0), q, oran, b * 100.0 / dis.size(), uz])
			L.sort_custom(func(a, b): return a[0] > b[0]); var sec := []
			for q in L:
				if sec.all(func(t): return t[1].distance_to(q[1]) > 3.0): sec.append(q)
				if sec.size() == 7: break
			print("GİRİŞ ", g); for q in sec: print("   (%.1f, U, %.1f) girişi görme %.2f, açık alan %%%.1f, uzaklık %.0f, puan %.2f" % [q[1].x, q[1].z, q[2], q[3], q[4], q[0]])
	var u := {}
	for a in Harita.HEDEF: var i := y.yakin(Harita.alan_orta(a), 8); u[a] = [sure.A[i] / (215 * Ayar.U), sure.S[i] / (215 * Ayar.U)]
	print("alanlara koşu (saldıran, savunan sn): ", u); get_tree().quit()
