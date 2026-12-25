extends Node3D
# Güvercin davranışının denemesi (penceresiz): gezinme, ürküp çatıya uçma, dönme, konma yerleri, süre
var kisi := [[1, Vector3(-50, 0, -50)]]
func _say(g: Guvercin) -> String:
	var n := [0, 0, 0, 0, 0]
	for q in g.kus: n[4 if q.ne == Guvercin.DUR and q.yer < 0 else q.ne] += 1
	return "duran %d yürüyen %d yemlenen %d uçan %d çatıda %d" % n
func _ready() -> void:
	seed(4); var L := Guvercin.kur(self, null, func() -> Array: return kisi); var hata := 0; var g: Guvercin = L[0]; print("sürü ", L.size(), " ", L.map(func(s): return [s.name, s.kus.size(), s.yer.size(), s.tunek.size()]))
	var ilk: Array = g.kus.map(func(q): return q.y); var yol := 0.0; var enh := 0.0
	for k in 60 * 40:
		var on: Array = g.kus.map(func(q): return q.y); g._process(1 / 60.0)
		for i in g.kus.size():
			var q := g.kus[i]; var d: float = q.y.distance_to(on[i]); yol += d; enh = maxf(enh, d * 60)
			if q.ne != Guvercin.UC and q.yer >= 0 and (absf(q.y.y - g.yer[q.yer].y) > .05 or not is_finite(q.y.x)): hata += 1
		if k % 600 == 0: print("%4.1f sn  " % (k / 60.0), _say(g))
	print("40 saniyede kuş başına yol %.1f m, en hızlı adım %.2f m/sn, hata %d" % [yol / g.kus.size(), enh, hata])
	kisi[0][1] = g.orta + Vector3(9, 0, 0)
	for k in 60 * 3: # koşan biri sürüye giriyor
		kisi[0][1] += Vector3(-5.2 / 60, 0, 0); g._process(1 / 60.0)
		if k % 30 == 0: print("koşan %.1f m  " % (kisi[0][1] as Vector3).distance_to(g.orta), _say(g))
	kisi[0][1] = Vector3(-50, 0, -50)
	Guvercin.gurultu(g.orta + Vector3(12, 0, 0), 32); var sar := 0; var cat := []; enh = 0
	for k in 60 * 6:
		var on: Array = g.kus.map(func(q): return q.y); g._process(1 / 60.0)
		for i in g.kus.size(): enh = maxf(enh, g.kus[i].y.distance_to(on[i]) * 60)
		if k % 45 == 0: print("silah sesinden %.1f sn sonra  " % (k / 60.0), _say(g))
	for q in g.kus: cat.append(q.tun)
	print("tünekler ayrı mı ", cat.size() == Array(cat.reduce(func(a, b): a[b] = 1; return a, {}).keys()).size(), "  en hızlı uçuş %.1f m/sn" % enh)
	for k in 60 * 60:
		g._process(1 / 60.0)
		if k % 600 == 0: print("durulunca %d sn  " % (k / 60), _say(g))
	var t := Time.get_ticks_usec()
	for k in 600:
		for s in L: s._process(1 / 60.0)
	print("iki sürü kare başına %.3f ms" % ((Time.get_ticks_usec() - t) / 600000.0)); get_tree().quit()
