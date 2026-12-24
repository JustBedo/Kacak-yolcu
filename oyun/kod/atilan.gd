class_name Atilan
# Elden çıkan eşyanın uçuşu (bomba, yere atılan silah): oda sahibi ve bütün oyuncular aynı adımla hesaplar
const G := 8.13
const DT := 1.0 / 64
const HIZ := 17.2
var y: Vector3
var h: Vector3
var t := 0.0
var dur := false
var sek := 0
var yerde := false
var r := .05
func _init(o: Vector3, v: Vector3, yaricap := .05) -> void: y = o; h = v; r = yaricap
# bir adım; dönen: bu adımda çarpma hızı (0: yok)
func adim(w: Dunya, geri := .45) -> float:
	t += DT
	if dur: return 0.0
	h.y -= G * DT; var k := DT; var s := 0.0
	for i in 3:
		var m := h * k; var u := m.length()
		if u < 1e-6: break
		var o := w.isin(y, y + m + m / u * r)
		if o.is_empty(): y += m; break
		var git := maxf(0, y.distance_to(o.position) - r); y += m / u * git; k *= 1 - clampf(git / u, 0, 1); var sn := absf(h.dot(o.normal)); h = h.bounce(o.normal) * geri; yerde = o.normal.y > .7
		if sn > 1.2: s = sn
		if yerde and h.length_squared() < .5: dur = true; h = Vector3.ZERO; break
	if s > 0: sek += 1
	return s
# durduğu yer
static func sonuc(w: Dunya, o: Vector3, v: Vector3) -> Vector3:
	var a := Atilan.new(o, v)
	for i in 200:
		if a.dur: break
		a.adim(w, .30)
	var q := w.isin(a.y, a.y - Vector3(0, 30, 0)); return q.position if q else a.y
