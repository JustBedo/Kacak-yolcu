extends Node3D
# Kedi davranışının denemesi (penceresiz, HARITA=halic): dolaşma, sandığa çıkma, kaçma, takılma, zeminden kopma
var kisi := [[1, Vector3(-50, 0, -50)]]
func _ready() -> void:
	seed(int(OS.get_environment("TOHUM")) if OS.has_environment("TOHUM") else 4); Harita.sec("halic"); var L := Kedi.kur(self, null, null, func() -> Array: return kisi); print("kedi ", L.size(), " yer ", L[0].yerler.size())
	for k in L: k.set_process(false)
	var say := {}; var git := 0; var hata := 0; var enh := 0.0; var bekle := {}; var topyol := 0.0
	for f in 60 * 240: # dört dakika sakin
		for k in L:
			var on := k.y; var one := k.ne; k._process(1 / 60.0); var d := on.distance_to(k.y); topyol += d; say[k.klip] = say.get(k.klip, 0) + 1
			if k.ne != Kedi.SICRA: enh = maxf(enh, d * 60)
			if one != Kedi.DUR and k.ne == Kedi.DUR: git += 1; if k.y.distance_to(k.yerler[k.no][0]) > .12: hata += 1; print("yanlış yer ", k.name, " ", k.y, " ", k.yerler[k.no][0])
			bekle[k] = bekle.get(k, 0) + 1 if k.ne in [Kedi.GEZ, Kedi.KAC] else 0
			if bekle[k] == 60 * 75: hata += 1; print("yolda kaldı ", k.name, " ", k.y, " hedef ", k._P[k._pi], " ", k._pi, "/", k._P.size())
			if not k.y.is_finite(): hata += 1
	print("sakin: varış %d, hata %d, en hızlı %.2f m/sn, toplam yol %.0f m, kare payı " % [git, hata, enh, topyol], say.keys().map(func(a): return "%s %.0f%%" % [a, 100.0 * say[a] / (60 * 240 * L.size())]))
	var kac := 0; var var_ := 0; var kis := INF; var onc := {}; var t0 := Time.get_ticks_usec()
	for r in 8: # sekiz ayrı yerde silah sesi
		var p: Vector3 = L[(r * 3) % L.size()].y + Vector3(5, 0, 2)
		for k in L: onc[k] = k.y
		Kedi.gurultu(p, 25)
		for f in 60 * 8:
			for k in L: k._process(1 / 60.0)
		for k in L:
			if (onc[k] as Vector3).distance_to(p) < 25: kac += 1; if k.y.distance_to(p) > (onc[k] as Vector3).distance_to(p): var_ += 1
			if k.ne == Kedi.KAC: print("8 sn sonra hâlâ koşuyor ", k.name, " ", k.y)
	print("silah: duyan %d, uzaklaşan %d; kedi başına kare %.0f µs" % [kac, var_, (Time.get_ticks_usec() - t0) / float(8 * 480 * L.size())]); get_tree().quit()
