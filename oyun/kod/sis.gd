class_name Sis
extends RefCounted
# Sis bulutu: atıldığı yerin boşluklarını doldurur, duvardan geçmez, köşeden döner, mermiyle delinir, el bombasıyla açılır.
# Kalıp (şekil ve ışık) yere göre bir kez, arka planda hesaplanır; hakem ile görüntü aynı kalıbı paylaşır
const H := .25 # hücre kenarı (m)
const SX := 48
const SY := 28
const SZ := 48
const N := SX * SY * SZ
const YOK := 255
const HACIM := 7800 # en çok dolan hücre (122 m3)
const UZAK := 205 # yol maliyeti: 10 = bir hücre
const KENAR := 42.0 # kenarın yumuşaklığı (maliyet)
const ALT := 6 # bombanın altında kalan hücre katı
const DIREK := 5 # bulut, bombanın üstündeki bu kadar hücrelik direğin çevresinde büyür: kenarları dik, tepesi yuvarlak olur
const AC := 1.15 # açılma süresi
const SON := 2.2 # sonunda dağılma süresi

# ---- haritanın boşluk ızgarası (araclar/doluluk_al.gd) ----
static var _o := Vector3.ZERO
static var _n := Vector3i.ZERO
static var _b := PackedByteArray()
static var gunes := Vector3(.5, .6, .5).normalized() # güneşe doğru
static func harita(ad: String) -> void:
	var f := FileAccess.open("res://veri/d_%s.bin" % ad, FileAccess.READ); _kalip.clear()
	if f == null or f.get_buffer(4).get_string_from_ascii() != "DLK1": _n = Vector3i.ZERO; _b = PackedByteArray(); return
	_o = Vector3(f.get_float(), f.get_float(), f.get_float()); f.get_float(); _n = Vector3i(f.get_32(), f.get_32(), f.get_32()); var s := f.get_32(); _b = f.get_buffer(s).decompress(_n.x * _n.y * _n.z, FileAccess.COMPRESSION_ZSTD)

# ---- kalıp ----
class Kalip extends RefCounted:
	var bas := 0 # başladığı hücre
	var kose := Vector3i.ZERO # pencerenin harita ızgarasındaki köşesi
	var kok := Vector3.ZERO # aynı köşe, dünyada
	var M := PackedByteArray() # hücreye varış maliyeti
	var l := PackedInt32Array() # dolan hücreler, yakından uzağa
	var c := 1.0 # en uzağın maliyeti
	var a := Vector3.ZERO # dolan yerin kutusu
	var b := Vector3.ZERO
	var golge: Array[Transform3D] = [] # gölge düşüren topaklar, yakından uzağa
	var dilim: Array[Image] = []
	var _doku: ImageTexture3D
	var hazir := false # şekil belli
	var isikli := false # doku da belli
	var g: Vector3
	var doku: ImageTexture3D:
		get:
			if _doku == null and isikli: _doku = ImageTexture3D.new(); _doku.create(Image.FORMAT_RGBA8, SX, SY, SZ, false, dilim); dilim = []
			return _doku
	func hesapla() -> void: _yayil(); _isik()
	func _yayil() -> void:
		# her hücrenin açık yönleri: 1 +x, 2 -x, 4 +y, 8 -y, 16 +z, 32 -z. Pencerenin kenarına taşılmaz
		var O := PackedByteArray(); O.resize(N); var nx := Sis._n.x; var nxy := Sis._n.x * Sis._n.y; var D := Sis._b
		for k in range(1, SZ - 1):
			for j in range(1, SY - 1):
				var X := kose.x + 1; var Y := kose.y + j; var Z := kose.z + k
				if Y < 1 or Z < 1 or Y >= Sis._n.y - 1 or Z >= Sis._n.z - 1: continue
				var m := X + Y * nx + Z * nxy; var q := 1 + j * SX + k * SX * SY
				for i in range(1, SX - 1):
					if X >= 1 and X < nx - 1:
						var u := D[m]; var o := 0
						if not u & 1 and i < SX - 2: o |= 1
						if not D[m - 1] & 1 and i > 1: o |= 2
						if not u & 2 and j < SY - 2: o |= 4
						if not D[m - nx] & 2 and j > 1: o |= 8
						if not u & 4 and k < SZ - 2: o |= 16
						if not D[m - nxy] & 4 and k > 1: o |= 32
						O[q] = o
					X += 1; m += 1; q += 1
		var W := PackedInt32Array(); W.resize(N); W.fill(9999); var kova: Array[PackedInt32Array] = []
		for i in UZAK + 24: kova.append(PackedInt32Array())
		var yon: Array[PackedInt32Array] = [] # her komşu: kayma, maliyet, ilk/ikinci/üçüncü eksen adımının biti ve kayması
		for z in [-1, 0, 1]: for y in [-1, 0, 1]: for x in [-1, 0, 1]:
			if x == 0 and y == 0 and z == 0: continue
			var e: Array = []
			if x: e.append([1 if x > 0 else 2, x])
			if y: e.append([4 if y > 0 else 8, y * SX])
			if z: e.append([16 if z > 0 else 32, z * SX * SY])
			var s := PackedInt32Array([x + y * SX + z * SX * SY, roundi(10 * sqrt(x * x + z * z + (1.55 if y > 0 else .9 if y < 0 else 0.0))), e.size()])
			for q in e: s.append(q[0]); s.append(q[1])
			yon.append(s)
		var u := 0; var dir := 0
		for i in DIREK + 1:
			var q := bas + i * SX; W[q] = 0; kova[0].append(q); dir = i
			if not O[q] & 4: break
		while u <= UZAK and l.size() < HACIM * 1.15:
			var s := kova[u]; var i := 0
			while i < s.size():
				var q := s[i]; i += 1
				if W[q] != u: continue
				l.append(q); var o := O[q]
				if o == 0: continue
				for y in yon:
					var h := q + y[0]; var t := u + y[1]
					if W[h] <= t: continue
					var n := y[2]; var ac := false
					if n == 1: ac = o & y[3] != 0
					elif n == 2: ac = o & y[3] and O[q + y[4]] & y[5] or o & y[5] and O[q + y[6]] & y[3]
					else: ac = o & y[3] and O[q + y[4]] & y[5] and O[q + y[4] + y[6]] & y[7] or o & y[7] and O[q + y[8]] & y[5] and O[q + y[8] + y[6]] & y[3]
					if ac and t <= UZAK: W[h] = t; kova[t].append(h)
			u += 1
		# ızgarada yürümenin köşeli uzaklığı yerine gerçek uzaklık; dolanan yolun fazlası olduğu gibi kalır
		var bx := bas % SX; var by := (bas / SX) % SY; var bz := bas / (SX * SY); var say := PackedInt32Array(); say.resize(256); var ilk := l; l = PackedInt32Array(); M.resize(N); M.fill(YOK)
		for q in ilk:
			var x := absi(q % SX - bx); var z := absi(q / (SX * SY) - bz); var y := (q / SX) % SY - by; y = 0 if y >= 0 and y <= dir else y - dir if y > 0 else y; var us := y >= 0; y = absi(y)
			var ger := 10 * sqrt(x * x + z * z + y * y * (1.55 if us else .9)); var n := mini(x, mini(y, z)); var kos := n * (19 if us else 17); x -= n; y -= n; z -= n
			if y == 0: kos += 14 * mini(x, z) + 10 * absi(x - z)
			else: var v := maxi(x, z); n = mini(v, y); kos += n * (16 if us else 14) + (v - n) * 10 + (y - n) * (12 if us else 9)
			var o := clampi(roundi(ger + W[q] - kos), 0, YOK - 1); W[q] = o; say[o] += 1
		var top := 0; c = 0
		while c < UZAK and top < HACIM: top += say[int(c)]; c += 1
		var kat: Array[PackedInt32Array] = []
		for i in int(c): kat.append(PackedInt32Array())
		var mn := Vector3i(SX, SY, SZ); var mx := Vector3i.ZERO
		for q in ilk:
			if W[q] < c: kat[W[q]].append(q); M[q] = W[q]; var v := Vector3i(q % SX, (q / SX) % SY, q / (SX * SY)); mn = mn.min(v); mx = mx.max(v)
		for i in kat: l.append_array(i)
		a = kok + Vector3(mn) * H - Vector3.ONE * .2; b = kok + Vector3(mx + Vector3i.ONE) * H + Vector3.ONE * .2; hazir = true
	func _isik() -> void:
		var d := PackedByteArray(); d.resize(N * 4); d.fill(255); var ga := g / H * .40; var say := 13
		# duvarların gölgesi: yarım metrelik topaklar için güneşe doğru haritada yürünür
		var B := {}; var adim: Array[PackedInt32Array] = _yuru(g); var nx := Sis._n.x; var nxy := nx * Sis._n.y; var D := Sis._b
		for q in l:
			var i := q % SX; var j := (q / SX) % SY; var k := q / (SX * SY); var t := (i >> 1) | (j >> 1) << 6 | (k >> 1) << 12
			if B.has(t): continue
			var m := (kose.x + (i | 1)) + (kose.y + (j | 1)) * nx + (kose.z + (k | 1)) * nxy; var y := kose.y + (j | 1); var isik := 1.0
			for s in adim:
				if s[2] == 1:
					y += 1
					if y >= Sis._n.y - 1: break
				if m + s[0] < 0 or m + s[0] >= D.size(): break
				if D[m + s[3]] & s[1]: isik = 0.0; break
				m += s[0]
			B[t] = isik
			if (i & 2) == 0 and (j & 2) == 0 and (k & 2) == 0: golge.append(Transform3D(Basis.from_scale(Vector3.ONE * 1.05), kok + (Vector3(i & ~3, j & ~3, k & ~3) + Vector3.ONE * 2) * H))
		var son := l.size()
		for x in son:
			var q := l[x]; var i := q % SX; var j := (q / SX) % SY; var k := q / (SX * SY); var p := Vector3(i, j, k) + Vector3.ONE * .5; var kal := 0.0; var u := p
			for s in say:
				u += ga; var X := int(u.x); var Y := int(u.y); var Z := int(u.z)
				if X < 0 or Y < 0 or Z < 0 or X >= SX or Y >= SY or Z >= SZ: break
				var m := M[X + Y * SX + Z * SX * SY]
				if m < YOK: kal += clampf((c - m) / KENAR, .15, 1)
			var gok := 0.0; var h := q
			for s in 12:
				h += SX
				if h >= N or j + s + 1 >= SY: break
				if M[h] < YOK: gok += clampf((c - M[h]) / KENAR, .15, 1)
			# duvar gölgesi: çevredeki sekiz topağın ortalaması
			var w := Vector3(p.x / 2 - .5, p.y / 2 - .5, p.z / 2 - .5); var w0 := Vector3i(w.floor()); var f := w - Vector3(w0); var top := 0.0; var ag := 0.0
			for e in 8:
				var t := (w0.x + (e & 1)) | (w0.y + (e >> 1 & 1)) << 6 | (w0.z + (e >> 2)) << 12
				if B.has(t): var r := (f.x if e & 1 else 1 - f.x) * (f.y if e & 2 else 1 - f.y) * (f.z if e & 4 else 1 - f.z) + .001; top += B[t] * r; ag += r
			var gi := int(255 * exp(-kal * .40 * .62) * (top / maxf(ag, .001))); var go := int(255 * exp(-gok * H * .55)); var y := q * 4; d[y] = M[q]; d[y + 1] = gi; d[y + 2] = go
			for e in [1, -1, SX, -SX, SX * SY, -SX * SY]: # ışık bir hücre dışarı taşar ki kenarda ara değer kararmasın
				if M[q + e] == YOK: var h2: int = y + e * 4; d[h2] = mini(d[h2], M[q] + 24); d[h2 + 1] = gi; d[h2 + 2] = go # duvara değen sis duvarın dibine kadar iner
		for z in SZ: dilim.append(Image.create_from_data(SX, SY, false, Image.FORMAT_RGBA8, d.slice(z * SX * SY * 4, (z + 1) * SX * SY * 4)))
		isikli = true
	func _yuru(y: Vector3) -> Array[PackedInt32Array]: # güneşe doğru hücre adımları: [kayma, bit, yukarı mı, bakılan hücre]
		var L: Array[PackedInt32Array] = []; var t := Vector3(.5 / maxf(absf(y.x), 1e-5), .5 / maxf(absf(y.y), 1e-5), .5 / maxf(absf(y.z), 1e-5)); var K := [1, Sis._n.x, Sis._n.x * Sis._n.y]
		for i in 150:
			var e := t.min_axis_index(); t[e] += 1 / maxf(absf(y[e]), 1e-5); var s: int = K[e] if y[e] > 0 else -K[e]; L.append(PackedInt32Array([s, 1 << e, 1 if e == 1 and y.y > 0 else 0, 0 if y[e] > 0 else s]))
		return L

static var _kalip := {}
# p: bombanın durduğu yer. Aynı hücre için kalıp bir kez hesaplanır; atılırken çağrılırsa patladığında hazır olur
static func kalip(p: Vector3, w: Dunya) -> Kalip:
	var u := (p + Vector3(0, .14, 0) - _o) / H; var m := Vector3i(u.floor()); var kose := m - Vector3i(SX / 2, ALT, SZ / 2); var en := Vector3i(SX / 2, ALT, SZ / 2); var ep := INF; var g := p + Vector3(0, .12, 0)
	for z in [0, -1, 1]: for y in [0, 1, 2]: for x in [0, -1, 1]: # hücrenin ortası duvarın öbür yanında kalmasın
		var c := Vector3i(m.x + x, m.y + y, m.z + z); var q := _o + (Vector3(c) + Vector3.ONE * .5) * H; var d := q.distance_squared_to(g)
		if d < ep and w.gorur(g, q): ep = d; en = c - kose
	var ad := [kose, en]
	if _kalip.has(ad): return _kalip[ad]
	var k := Kalip.new(); k.kose = kose; k.kok = _o + Vector3(kose) * H; k.bas = en.x + en.y * SX + en.z * SX * SY; k.g = gunes; _kalip[ad] = k
	if _kalip.size() > 14: _kalip.erase(_kalip.keys()[0])
	if _b: WorkerThreadPool.add_task(k.hesapla, true)
	return k

# ---- sis ----
var k: Kalip
var p := Vector3.ZERO
var bas := 0.0 # patladığı an (sn)
var son := 0.0 # dağıldığı an
var dl: Array[Dictionary] = [] # delikler: {a, b, r, t, tut, kap, kure}
func _init(kal: Kalip, yer: Vector3, bas_: float, sure: float) -> void: k = kal; p = yer; bas = bas_; son = bas_ + sure
func cephe(t: float) -> float: var u := clampf((t - bas) / AC, 0, 1); return k.c * (1 - (1 - u) ** 3) - (8.0 if u <= 0 else 0.0) # bu maliyete kadar dolmuş
func sol(t: float) -> float: return clampf((son - t) / SON, 0, 1)
# merminin açtığı tünel; guc: açık kalma çarpanı
func del_(a: Vector3, b: Vector3, r: float, t: float, guc := 1.0) -> void:
	if not k.hazir or not AABB(k.a, k.b - k.a).grow(r).intersects_segment(a, b): return
	while dl.size() >= 16: dl.remove_at(0)
	dl.append({"a": a, "b": b, "r": r, "t": t, "tut": .34 * guc, "kap": .85 * guc, "kure": false})
# el bombası sisi savurur, sonra kenarlardan geri dolar
func patlat(a: Vector3, t: float) -> void:
	if k.hazir and AABB(k.a, k.b - k.a).grow(4.2).has_point(a): dl.append({"a": a, "b": a, "r": 4.3, "t": t, "tut": 1.0, "kap": 2.2, "kure": true})
static func guc(h: Dictionary, t: float) -> float: # deliğin o andaki açıklığı (0-1)
	var u: float = t - h.t; return 0.0 if u < 0 else minf(1, u / (.12 if h.kure else .05)) * (1.0 if u < h.tut else 1 - smoothstep(0, 1, (u - h.tut) / h.kap))
func eskit(t: float) -> void: dl = dl.filter(func(h): return t < h.t + h.tut + h.kap)
func maliyet(q: Vector3) -> int:
	var v := Vector3i(((q - k.kok) / H).floor()); return YOK if v.x < 0 or v.y < 0 or v.z < 0 or v.x >= SX or v.y >= SY or v.z >= SZ else k.M[v.x + v.y * SX + v.z * SX * SY]
func kaplar(q: Vector3) -> bool: return k.hazir and maliyet(q) <= k.c - KENAR * .4
func yog(q: Vector3, t: float) -> float:
	var m := maliyet(q)
	if m == YOK: return 0.0
	var e := clampf((cephe(t) - m) / KENAR, 0, 1)
	for h in dl:
		if e <= 0: break
		var s := guc(h, t); var r: float = h.r * (.45 + .55 * s); var y := Geometry3D.get_closest_point_to_segment(q, h.a, h.b); e *= 1 - s * (1 - smoothstep(.62, 1.15, q.distance_to(y) / r))
	return e * sol(t)
# iki nokta arasında kaç metre yoğun sis var? yeter: bu kadarı bulununca durur
func arada(a: Vector3, b: Vector3, t: float, yeter := INF) -> float:
	if not k.hazir or t >= son: return 0.0
	var kutu := AABB(k.a, k.b - k.a); var u0: Variant = kutu.intersects_segment(a, b) if not kutu.has_point(a) else a; var u1: Variant = kutu.intersects_segment(b, a) if not kutu.has_point(b) else b
	if u0 == null or u1 == null: return 0.0
	var L := (u0 as Vector3).distance_to(u1); var n := ceili(L / .22); var o := 0.0
	for i in n:
		var e := yog((u0 as Vector3).lerp(u1, (i + .5) / n), t)
		if e > .14: o += L / n * (1.0 if e >= .5 else smoothstep(.14, .5, e)); if o > yeter: return o
	return o
const KAPAR := .55 # bu kadar metre yoğun sis görüşü keser
static func delik(s: Dictionary) -> Array: # silahın siste açtığı tünelin yarıçapı ve açık kalma çarpanı
	return [.62, 1.25] if s.has("sacma") else [.52, 1.5] if s.tur == "nisanci" else [.36, 1.0] if s.tur in ["tufek", "agir"] else [.30, .9]
