class_name Nisangah
# Nişangâh: her oyuncunun kendi seçtiği biçim. Ölçüler 1080 satırlık ekrana göre noktadır
const VARS := {"renk": 0, "boy": 8.0, "ara": 3.0, "kalin": 2.0, "sayd": .95, "nokta": false, "t": false, "cerceve": true, "oynar": true}
const SINIR := {"renk": [0, 5], "boy": [0, 24], "ara": [-2, 14], "kalin": [1, 6], "sayd": [.3, 1]}
const RENK := [Color(.35, 1, .5), Color(.2, .95, 1), Color(1, .93, .25), Color(1, .45, .9), Color(1, .3, .24), Color(1, 1, 1)]
const HAZIR := {"Klasik": {}, "Küçük": {"boy": 4.0, "ara": 1.0, "oynar": false}, "Nokta": {"boy": 0.0, "kalin": 3.0, "nokta": true, "oynar": false}, "İnce uzun": {"boy": 13.0, "kalin": 1.0, "ara": 4.0}, "T biçimi": {"t": true, "boy": 6.0, "ara": 2.0, "nokta": true}}
static func oku(e) -> Dictionary: # dosyadan gelen değerler sınırlarına çekilir
	var n := VARS.duplicate()
	if not e is Dictionary: return n
	for k in n:
		var v = e.get(k)
		if n[k] is bool:
			if v is bool: n[k] = v
		elif v is float or v is int: n[k] = clampf(v, SINIR[k][0], SINIR[k][1])
	n.renk = int(n.renk); return n
# c orta, k ekran ölçeği, acik: isabetsizlikten gelen ek açıklık (nokta)
static func ciz(ci: CanvasItem, c: Vector2, k: float, n: Dictionary, acik := 0.0) -> void:
	var g := maxf(1, roundf(n.kalin * k)); var u := roundf(n.boy * k); var b := roundf((n.ara + (acik if n.oynar else 0.0)) * k); var o := c.floor() - Vector2.ONE * floorf(g / 2); var L: Array[Rect2] = []
	if u > 0:
		L.append(Rect2(o.x + g + b, o.y, u, g)); L.append(Rect2(o.x - b - u, o.y, u, g)); L.append(Rect2(o.x, o.y + g + b, g, u))
		if not n.t: L.append(Rect2(o.x, o.y - b - u, g, u))
	if n.nokta: L.append(Rect2(o, Vector2(g, g)))
	if n.cerceve:
		for r in L: ci.draw_rect(r.grow(1), Color(0, 0, 0, .58 * n.sayd))
	for r in L: ci.draw_rect(r, Color(RENK[n.renk], n.sayd))
# ayar penceresindeki örnek: açık ve koyu zeminde yan yana
class Ornek extends Control:
	var _t := 0.0
	var res: Texture2D = load("res://doku/ana.jpg")
	func _init() -> void: clip_contents = true
	func _process(dt: float) -> void: _t += dt; queue_redraw()
	func _draw() -> void:
		var en := size.x / 2; var k := get_viewport_rect().size.y / 1080.0; var a := 9.0 * smoothstep(.3, .9, sin(_t * 1.5))
		for i in 2:
			var r := Vector2(en - 4, size.y); var orta := Vector2(.411, .600) if i == 0 else Vector2(.140, .500); draw_texture_rect_region(res, Rect2(Vector2(i * en, 0), r), Rect2(orta * res.get_size() - r * .5, r)); Nisangah.ciz(self, Vector2(i * en, 0) + r / 2, k, Ayarlar.d.nis, a)
