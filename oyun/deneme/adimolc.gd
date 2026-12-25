extends RefCounted
# Maçtaki botların bacakları: ayağın gövdeye göre bir karede aldığı en büyük yol ve yere basarken dünyada kayması
var t: Oyun
var son := {}
var L := []
var kay := {} # hız aralığı -> [toplam, sayı]
var kare := 0
func _init(o: Oyun) -> void:
	t = o
	for p in t.ot.values(): var q: Oteki = p; q.k.isk.skeleton_updated.connect(_bak.bind(q))
func _bak(q: Oteki) -> void:
	if not q.canli or not q.visible: son.erase(q.id); return
	var s := q.k.isk; var y := []
	for a in ["ball_l", "ball_r"]: y.append(s.get_bone_global_pose(s.find_bone(a)).origin)
	var W := q.k.global_transform; var v := q.k.hizi.length(); kare += 1
	if son.has(q.id):
		var e: Array = son[q.id]
		for i in 2:
			var d: float = (y[i] - e[0][i]).length(); L.append([d, "%-18s hız %.1f yön %4.0f° ağırlık %.2f çuk %.2f %s%s%s dön %.1f° t %.2f" % [q.b.ad, v, rad_to_deg(atan2(q.k.hizi.x, q.k.hizi.y)), q.k._yuru, q.k.cuk, "HAVA " if q.k.hava else "", "geri " if q.k._geri else "", "adım " if q.k.ayaklar.adim_ else "", rad_to_deg(angle_difference(e[2], W.basis.get_euler().y)), t.an()]])
			if y[i].y < .05 and e[0][i].y < .05 and not q.k.hava:
				var a: Vector3 = W * y[i]; var b: Vector3 = e[1] * e[0][i]; var h := "dur" if v < .3 else "%d-%d" % [int(v), int(v) + 1]; var z: Array = kay.get_or_add(h, [0.0, 0, 0]); var m := Vector2(a.x - b.x, a.z - b.z).length() * 60; z[0] += m; z[1] += 1; z[2] += 1 if m > 1 else 0
	son[q.id] = [y, W, W.basis.get_euler().y]
func yaz() -> void:
	L.sort_custom(func(a, b): return a[0] > b[0]); print("ölçülen ", kare, " kare; 13 cm'yi geçen ", L.filter(func(x): return x[0] > .13).size(), ", 20 cm'yi geçen ", L.filter(func(x): return x[0] > .20).size())
	for x in L.slice(0, 8): print("  %5.1f cm  %s" % [x[0] * 100, x[1]])
	for h in kay: print("  kayma %-4s ortalama %.2f m/sn, 1 m/sn'yi geçen %%%.1f (%d)" % [h, kay[h][0] / kay[h][1], 100.0 * kay[h][2] / kay[h][1], kay[h][1]])
