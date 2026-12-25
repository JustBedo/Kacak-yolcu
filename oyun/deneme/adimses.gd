extends RefCounted
# Maçtaki botların adım sesi: ses çıktığı anda bir ayak gerçekten yere mi basıyor, saniyede kaç adım
var t: Oyun
var n := 0
var sure := 0.0
var bas := [] # sesin çıktığı karede alçaktaki ayağın yüksekliği (m), öteki ayağınki
var ay := {}
func _init(o: Oyun) -> void:
	t = o
	for p in t.ot.values():
		var q: Oteki = p; q.adim.connect(_ses); q.k.isk.skeleton_updated.connect(_bak.bind(q))
func _bak(q: Oteki) -> void:
	var s := q.k.isk; ay[q.id] = [s.get_bone_global_pose(s.find_bone("ball_l")).origin.y, s.get_bone_global_pose(s.find_bone("ball_r")).origin.y]
	if q.canli and q.yerde and q.cuk < .5 and Vector2(q.h.x, q.h.z).length() > 3.4: sure += q.get_process_delta_time()
func _ses(q: Oteki) -> void:
	n += 1; await t.get_tree().process_frame
	if ay.has(q.id): var e: Array = ay[q.id]; bas.append([minf(e[0], e[1]), maxf(e[0], e[1])])
func yaz() -> void:
	var a := 0.0; var b := 0.0; var k := 0
	for q in bas: a += q[0]; b += q[1]; k += 1 if q[0] < .04 else 0
	print("%d adım sesi, koşulan %.1f sn, saniyede %.2f adım; ses anında alçak ayak ortalama %.1f cm (4 cm altında %%%.0f), öteki ayak %.1f cm" % [n, sure, n / maxf(sure, .01), a * 100 / maxi(1, bas.size()), 100.0 * k / maxi(1, bas.size()), b * 100 / maxi(1, bas.size())])
