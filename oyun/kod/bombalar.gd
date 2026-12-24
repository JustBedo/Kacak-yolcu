class_name Bombalar
extends RefCounted
# El bombalarının kuralları: uçuş, patlama anı, sis, yerdeki yangın. Oda sahibinde (ve talim alanında) çalışır; hasarı dinleyen verir
signal haber(m: Dictionary) # herkese giden bildirim
signal patladi(tip: String, p: Vector3, kim: int) # he, flas: hasar ve kör olma
signal yakti(p: Vector3, r: float, kim: int, tip: String, alev: Array) # çeyrek saniyede bir: alevlerin yeri
const GUC := .36 # alttan atışın hızı, tam atışa oranı
const ALEV := 46 # bir yangında en çok alev
const ARA := .72 # alevler arası (m)
const YARI := 3.3
var w: Dunya
var simdi: Callable
var ucan: Array[Dictionary] = [] # {id, tip, a: Atilan, kim}
var duman: Array[Sis] = []
var ates: Array[Dictionary] = [] # {id, tip, kim, bas, son, alev: [[yer, gecikme]], v: son yakma anı}
var _sayac := 1
var S: Dictionary = Ayar.v.sure
func _init(dunya: Dunya, saat: Callable) -> void: w = dunya; simdi = saat
# gözün baktığı yöne göre çıkış yeri ve hız. guc: 0 alttan, 1 tam; hv: atanın hızı
static func cikis(d: Dunya, goz: Vector3, yaw: float, pitch: float, hv: Vector3, guc: float) -> Array:
	var p := pitch + (PI / 2 - absf(pitch)) * .11; var y := Isabet.bakis(yaw, p); var o := goz + y * .32 + Basis(Vector3.UP, yaw) * Vector3(.10, 0, 0) + Vector3(0, lerpf(-.30, -.04, guc), 0); var r := d.isin(goz, o + (o - goz).normalized() * .06)
	if r: o = goz + (r.position - goz) * .7
	return [o, y * Atilan.HIZ * lerpf(GUC, 1.0, guc) + Vector3(hv.x * 1.1, hv.y * .8, hv.z * 1.1)]
func firlat(kim: int, tip: String, o: Vector3, v: Vector3) -> int:
	var id := _sayac; _sayac += 1; ucan.append({"id": id, "tip": tip, "a": Atilan.new(o, v), "kim": kim}); haber.emit({"t": "el", "id": id, "tip": tip, "o": o, "v": v, "i": kim}); return id
static func bitti(tip: String, a: Atilan) -> bool:
	match tip:
		"molotof", "yangin": return a.sek > 0 and a.yerde or a.t > 2.3
		"sis": return a.t > 1.5 and a.dur or a.t > 4.5
	return a.t >= float(Ayar.v.sure.el)
# atılırken: nerede patlayacağı önceden bulunur, sisin kalıbı uçuş sürerken hazırlanır
static func hazirla(d: Dunya, o: Vector3, v: Vector3) -> void:
	var a := Atilan.new(o, v)
	for i in 300:
		if bitti("sis", a): break
		a.adim(d)
	Sis.kalip(a.y, d)
func temizle() -> void: ucan.clear(); duman.clear(); ates.clear()
func suren() -> Array: # sonradan giren için: süren sisler ve yangınlar
	return duman.map(func(s): return {"t": "pat", "tip": "sis", "id": 0, "p": s.p, "i": 0, "son": s.son, "gec": true}) + ates.map(func(a): return {"t": "pat", "tip": a.tip, "id": 0, "p": a.p, "i": a.kim, "alev": a.alev, "son": a.son, "gec": true})
func tik() -> void: # her fizik adımında bir kez (1/64 sn)
	var n: float = simdi.call(); var i := ucan.size() - 1
	while i >= 0:
		var e := ucan[i]; e.a.adim(w)
		if e.tip == "sis" and not e.has("k") and e.a.t > .1: e.k = true; hazirla(w, e.a.y, e.a.h)
		if bitti(e.tip, e.a): ucan.remove_at(i); _patlat(e, n)
		elif e.a.y.y < -20: ucan.remove_at(i)
		i -= 1
	if duman: duman = duman.filter(func(d): return n < d.son)
	i = ates.size() - 1
	while i >= 0:
		var a := ates[i]
		if n >= a.son or a.alev.is_empty(): ates.remove_at(i)
		elif n - a.v >= .25: a.v = n; yakti.emit(a.p, YARI + .8, a.kim, a.tip, a.alev.filter(func(q): return n >= a.bas + q[1]).map(func(q): return q[0]))
		i -= 1
func _patlat(e: Dictionary, n: float) -> void:
	var p: Vector3 = e.a.y; var m := {"t": "pat", "tip": e.tip, "id": e.id, "p": p, "i": e.kim}
	match e.tip:
		"sis":
			var s := Sis.new(Sis.kalip(p, w), p, n, S.sis); duman.append(s); m.son = s.son; haber.emit(m); _sondur(s)
		"molotof", "yangin":
			var L := alevler(p, e.id); L = L.filter(func(q): return not duman.any(func(d): return d.kaplar(q[0] + Vector3(0, .4, 0))))
			if L.is_empty(): m.bos = true; haber.emit(m); return
			ates.append({"id": e.id, "tip": e.tip, "kim": e.kim, "bas": n, "son": n + S.ates, "p": L[0][0], "alev": L, "v": n}); m.p = L[0][0]; m.alev = L.duplicate(); m.son = n + S.ates; haber.emit(m)
		_:
			if e.tip == "he": for d in duman: d.patlat(p, n)
			haber.emit(m); patladi.emit(e.tip, p, e.kim)
# alevler yerde merkezden dışarı yayılır: duvardan geçmez, basamaktan iner çıkar. Dönen: [[yer, gecikme]]
func alevler(p: Vector3, tohum: int) -> Array:
	var z := w.isin(p + Vector3(0, .15, 0), p - Vector3(0, 3.4, 0))
	if z.is_empty(): return []
	var r := RandomNumberGenerator.new(); r.seed = tohum * 7919 + 13; var L := [[z.position, 0.0]]; var yer := {Vector2i.ZERO: z.position}; var gor := {Vector2i.ZERO: true}; var sira := [[0.0, Vector2i.ZERO]]
	while sira and L.size() < ALEV:
		var en := 0
		for i in sira.size(): if sira[i][0] < sira[en][0]: en = i
		var c: Vector2i = sira[en][1]; sira.remove_at(en); var a: Vector3 = yer[c]
		for k in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1), Vector2i(1, 1), Vector2i(-1, 1), Vector2i(1, -1), Vector2i(-1, -1)]:
			var d: Vector2i = c + k; var u := Vector2(d).length() * ARA
			if gor.has(d) or u > YARI + r.randf_range(-.7, .25): continue
			gor[d] = true; var q := Vector3(z.position.x + d.x * ARA + r.randf_range(-.2, .2), a.y, z.position.z + d.y * ARA + r.randf_range(-.2, .2))
			if not w.gorur(a + Vector3(0, .4, 0), q + Vector3(0, .4, 0)): continue
			var o := w.isin(q + Vector3(0, .55, 0), q - Vector3(0, 1.1, 0))
			if o.is_empty() or o.normal.y < .55: continue
			yer[d] = o.position; sira.append([u, d]); L.append([o.position, u / 3.4 + r.randf() * .12])
	return L
# sis, ulaştığı alevleri söndürür
func _sondur(s: Sis) -> void:
	for a in ates:
		var l := []; for i in a.alev.size(): if s.kaplar(a.alev[i][0] + Vector3(0, .4, 0)): l.append(i)
		if l.is_empty(): continue
		var kal := []; for i in a.alev.size(): if not i in l: kal.append(a.alev[i])
		haber.emit({"t": "sondu", "id": a.id, "l": l, "hep": kal.is_empty()}); a.alev = kal
func sis_keser(a: Vector3, b: Vector3) -> bool:
	if duman.is_empty(): return false
	var n: float = simdi.call(); var o := 0.0
	for d in duman: o += d.arada(a, b, n, Sis.KAPAR); if o > Sis.KAPAR: return true
	return false
func mermi(o: Vector3, L: Array, s: Dictionary) -> void: Bombalar.del_(duman, o, L, s, simdi.call())
# mermilerin sislerde açtığı tüneller. L: iz listesi
static func del_(D: Array[Sis], o: Vector3, L: Array, s: Dictionary, n: float) -> void:
	if D.is_empty() or L.is_empty() or s.has("bicak"): return
	var y := Vector3.ZERO; var say := 0
	for iz in L: if iz: y += iz[-1].p; say += 1
	if say == 0: return
	var q := Sis.delik(s); for d in D: d.del_(o, y / say, q[0], n, q[1])
# yanan yerin yakınında mı? (botlar içine girmesin)
func yaniyor(p: Vector3, pay := .9) -> bool:
	for a in ates: for q in a.alev: if Vector2(q[0].x - p.x, q[0].z - p.z).length() < pay and absf(q[0].y - p.y) < 1.2: return true
	return false
func kacis(p: Vector3) -> Vector3: # alevlerden uzağa doğru
	var y := Vector3.ZERO
	for a in ates: for q in a.alev: var d := Vector3(p.x - q[0].x, 0, p.z - q[0].z); var u := d.length(); if u < 2.6 and u > .01: y += d / (u * u)
	return y.normalized() if y.length() > .05 else Vector3(1, 0, 0)
# flaşın gözdeki etkisi: [tam beyaz kalan süre, solma süresi, başlangıç gücü]; boşsa etkilemez
static func flas(d: Dunya, p: Vector3, goz: Vector3, yaw: float, pitch: float) -> Array:
	var v := p + Vector3(0, .1, 0) - goz; var u := v.length()
	if u > 38 or not d.gorur(goz, p + Vector3(0, .1, 0)) and not d.gorur(goz, p + Vector3(0, .35, 0)): return []
	var k := 1 - u / 38; var c := v.normalized().dot(Isabet.bakis(yaw, pitch))
	if c > .55: return [2.0 * k, 3.0 * k, 1.0]
	if c > .25: return [1.2 * k, 2.2 * k, 1.0]
	if c > -.25: return [.45 * k, 1.5 * k, .9]
	return [.08 * k, .9 * k, .6]
