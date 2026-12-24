class_name Yol
extends Resource
# Botların yol ağı: 0,4 m aralıklı yürünebilir noktalar (araclar/yol_al.gd üretir) ve düzleştirilmiş en kısa yol
const A := .4
const CESIT := 3 # aynı yere giden botlar aynı çizgide yürümesin diye ağırlıkları farklı ağlar
@export var nokta := PackedVector3Array()
@export var bag := PackedInt32Array() # a, b, tür: 0 iki yönlü, 1 a'dan b'ye aşağı atlama
@export var uzak := PackedByteArray() # en yakın kenara uzaklık (hücre)
var _ag: Array[AStar3D] = []
var _iz := {} # Vector2i -> [nokta]
var _dus := {} # atlamalı bağlar: Vector2i(a, b)
static func anahtar(p: Vector3) -> Vector2i: return Vector2i(roundi(p.x / A), roundi(p.z / A))
func kur() -> void:
	if _ag: return
	for i in nokta.size(): _iz.get_or_add(anahtar(nokta[i]), []).append(i)
	for j in range(0, bag.size(), 3): if bag[j + 2] == 1: _dus[Vector2i(bag[j], bag[j + 1])] = true
	for c in CESIT:
		var a := AStar3D.new(); a.reserve_space(nokta.size()); var g := FastNoiseLite.new(); g.seed = 11 + c; g.frequency = .10
		for i in nokta.size(): a.add_point(i, nokta[i], (1.9 if uzak[i] == 0 else 1.3 if uzak[i] == 1 else 1.0) + .55 * (.5 + .5 * g.get_noise_2d(nokta[i].x, nokta[i].z)))
		for j in range(0, bag.size(), 3): a.connect_points(bag[j], bag[j + 1], bag[j + 2] == 0)
		_ag.append(a)
func yakin(p: Vector3, r := 3) -> int:
	var k := anahtar(p); var en := -1; var eu := INF
	for q in r + 1:
		for a in range(-q, q + 1):
			for b in range(-q, q + 1):
				if maxi(absi(a), absi(b)) != q: continue
				for i in _iz.get(k + Vector2i(a, b), []):
					var d := nokta[i] - p; var u := d.x * d.x + d.z * d.z + d.y * d.y * (12.0 if d.y > .6 else 4.0)
					if u < eu: eu = u; en = i
		if en >= 0 and eu < q * A * q * A + .3: break
	return en
# iki nokta arası düz gidilebiliyor mu: çizginin geçtiği hücrelerin hepsi (yanlarıyla) yürünür ve aynı düzlükte
func duz(a: Vector3, b: Vector3) -> bool:
	var u := Vector2(b.x - a.x, b.z - a.z).length(); var n := ceili(u / (A * .5)); var y := a.y; var on := Vector2i(1 << 20, 0)
	for i in n + 1:
		var p := a.lerp(b, float(i) / maxi(n, 1)); var k := anahtar(p)
		if k == on: continue
		on = k; var en := -1; var ey := .30
		for j in _iz.get(k, []): if absf(nokta[j].y - y) < ey: en = j; ey = absf(nokta[j].y - y)
		if en < 0 or uzak[en] == 0 and u > 1.0 and i > 1 and i < n - 1: return false
		y = nokta[en].y
	return absf(y - b.y) < .32
# köşe noktalarına indirilmiş yol. Dönen: [noktalar, atlama işaretleri]
func yol(p: Vector3, q: Vector3, cesit := 0) -> Array:
	var a := yakin(p); var b := yakin(q, 8)
	if a < 0 or b < 0: return []
	var L := _ag[posmod(cesit, CESIT)].get_id_path(a, b)
	if L.is_empty(): return []
	var P := PackedVector3Array(); var D := PackedByteArray(); var i := 0
	while i < L.size() - 1:
		var k := i + 1; var dus := _dus.has(Vector2i(L[i], L[k]))
		if not dus:
			var son := mini(L.size() - 1, i + 40); var ad := 1; var j := i + 2
			while j <= son: # ileriye doğru adımını büyüterek arar, görünmeyince durur
				var kes := false
				for m in range(k, j): if _dus.has(Vector2i(L[m], L[m + 1])): kes = true; break
				if kes or not duz(nokta[L[i]], nokta[L[j]]): break
				k = j; ad = mini(ad + 1, 4); j += ad
		P.append(nokta[L[k]]); D.append(1 if dus else 0); i = k
	if P.is_empty(): P.append(nokta[b]); D.append(0)
	return [P, D]
func uzunluk(p: Vector3, q: Vector3) -> float:
	var y := yol(p, q); var u := 0.0
	if y.is_empty(): return INF
	for k in y[0]: u += p.distance_to(k); p = k
	return u
