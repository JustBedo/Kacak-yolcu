# Botların yol ağını çıkarır: gerçek oyuncu gövdesiyle doğuş yerlerinden başlayıp yürünebilen her yere yayılır.
# godot --headless --path oyun --script res://araclar/yol_al.gd  ->  varlik/h_yol.res (Yol)
extends SceneTree
const A := .4 # ızgara aralığı (m)
const DUS := 3.4 # tek yönlü atlama: en çok bu kadar aşağı
var g: Govde
var P := PackedVector3Array()
var hucre := {} # Vector2i -> [düğüm]
var bag := PackedInt32Array() # a, b, tür (0 iki yönlü yürüme, 1 aşağı atlama a->b)
func anahtar(p: Vector3) -> Vector2i: return Vector2i(roundi(p.x / A), roundi(p.z / A))
func bul(k: Vector2i, y: float, pay := .30) -> int:
	for i in hucre.get(k, []): if absf(P[i].y - y) < pay: return i
	return -1
func ekle(p: Vector3) -> int:
	var k := anahtar(p); P.append(p)
	if not hucre.has(k): hucre[k] = []
	hucre[k].append(P.size() - 1); return P.size() - 1
# p'den hücre merkezine yürür: önce düz, sonra basamak yüksekliğinden. Dönen: [var mı, yer, düşüş mü]
func git(p: Vector3, k: Vector2i) -> Array:
	var h := Vector3(k.x * A, p.y, k.y * A) - p; h.y = 0
	for yuk in [0.0, Govde.ADIM]:
		var a := p
		if yuk > 0: g._tara(a, Vector3(0, yuk, 0)); a += g._git
		var t := g._tara(a, h); a += g._git
		if t < .999: continue
		t = g._tara(a, Vector3(0, -(yuk + Govde.ADIM), 0)); a.y += g._git.y
		if t < .9999: return [true, a, false] if g._n.y > .7 else [false]
		t = g._tara(a, Vector3(0, -DUS, 0)); a.y += g._git.y
		return [true, a, true] if t < .9999 and g._n.y > .7 else [false]
	return [false]
func _initialize() -> void: _kos()
func _kos() -> void:
	var t0 := Time.get_ticks_msec()
	for a in OS.get_cmdline_user_args(): Harita.sec(a)
	for a in Harita.PARCA.filter(func(q): return not q.ends_with("ufuk")):
		var k: Node = load("res://varlik/h_%s.scn" % a).instantiate(); root.add_child(k)
		for o in k.find_children("*", "VisualInstance3D", true, false): o.queue_free()
	for i in 3: await physics_frame
	g = Govde.new(root.get_world_3d().space); var sira: Array[int] = []
	for q in Harita.DOGUS.A + Harita.DOGUS.S:
		var p := Vector3(roundf(q.x / A) * A, q.y + .3, roundf(q.z / A) * A); g._tara(p, Vector3(0, -.6, 0)); p += g._git
		if not g.dolu(p, false) and bul(anahtar(p), p.y) < 0: sira.append(ekle(p))
	var i := 0; var gor := {}
	while i < sira.size():
		var a := sira[i]; i += 1; var k := anahtar(P[a])
		for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1), Vector2i(1, 1), Vector2i(1, -1), Vector2i(-1, 1), Vector2i(-1, -1)]:
			var r := git(P[a], k + d)
			if not r[0]: continue
			var y: Vector3 = r[1]; var b := bul(k + d, y.y)
			if b < 0: b = ekle(y); sira.append(b)
			var u := Vector2i(mini(a, b), maxi(a, b))
			if r[2]: bag.append_array([a, b, 1])
			elif not gor.has(u): gor[u] = [a]
			elif not gor[u].has(a): gor[u].append(a); bag.append_array([a, b, 0])
	# duvara uzaklık (hücre): kenardan içe doğru halka halka
	var kom := {}
	for j in range(0, bag.size(), 3):
		if bag[j + 2] == 0: kom.get_or_add(bag[j], []).append(bag[j + 1]); kom.get_or_add(bag[j + 1], []).append(bag[j])
	var uz := PackedByteArray(); uz.resize(P.size()); uz.fill(9); var s := []
	for j in P.size(): if kom.get(j, []).size() < 8: uz[j] = 0; s.append(j)
	var n := 0
	while n < s.size():
		var j: int = s[n]; n += 1
		if uz[j] >= 5: continue
		for m in kom.get(j, []): if uz[m] > uz[j] + 1: uz[m] = uz[j] + 1; s.append(m)
	var o := Yol.new(); o.nokta = P; o.bag = bag; o.uzak = uz; ResourceSaver.save(o, Harita.dosya("res://varlik/h_yol.res"), ResourceSaver.FLAG_COMPRESS)
	var e := AABB(P[0], Vector3.ZERO)
	for p in P: e = e.expand(p)
	print("yol ağı: %d nokta, %d bağ (%d atlama), kenar %d, sınır %s, %.1f sn" % [P.size(), bag.size() / 3, range(0, bag.size(), 3).filter(func(j): return bag[j + 2] == 1).size(), uz.count(0), e, (Time.get_ticks_msec() - t0) / 1000.0]); g.birak(); quit()
