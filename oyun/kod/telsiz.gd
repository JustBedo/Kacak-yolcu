class_name Telsiz
extends Control
# Telsiz tekeri: tuş basılıyken fareyle bir söz seçilir, bırakınca takıma söylenir. Botlar da uyar (Botlar.telsiz)
const SOZ := ["A'ya gidelim", "B'ye gidelim", "Beni izleyin", "Burayı tutun", "Yardım lazım", "Silah lazım", "Tamam", "Güzel iş", "Param yetmiyor", "Al, önüme bıraktım"]
const SECMELI := 8 # ilk sekizi tekerdedir, gerisini yalnız botlar söyler
const YER := [2, 1, 3, 5, 6, 7, 4, 0] # en üstten başlayıp saat yönünde
const BOS := 46.0 # ortada bu kadar kaymadıkça seçim yok
var g: MacGosterge
var _y := Vector2.ZERO # farenin ortadan kayması (1080 satırda nokta)
var _a := 0.0 # açılış
func _init(q: MacGosterge) -> void: g = q; set_anchors_preset(PRESET_FULL_RECT); mouse_filter = MOUSE_FILTER_IGNORE; visible = false
func ac() -> void: visible = true; _y = Vector2.ZERO; _a = 0
func oynat(d: Vector2) -> void: _y = (_y + d * .8).limit_length(170); queue_redraw()
func dilim() -> int: return posmod(roundi((_y.angle() + PI / 2) / (TAU / 8)), 8) if _y.length() > BOS else -1
func kapat() -> int: visible = false; var i := dilim(); return YER[i] if i >= 0 else -1
func _process(dt: float) -> void: if visible and _a < 1: _a = minf(1, _a + dt / .10); queue_redraw()
func _draw() -> void:
	var k := size.y / 1080.0; var c := size / 2; var o := .86 + .14 * _a; var r0 := 104 * k * o; var r1 := 268 * k * o; var sec := dilim()
	for i in 8:
		var a := TAU / 8 * i - PI / 2; var p := TAU / 16 - .018; var P := PackedVector2Array(); var on: bool = i == sec; var r := r1 + (10 * k if on else 0.0)
		for j in 11: P.append(c + Vector2.from_angle(a - p + 2 * p * j / 10) * r)
		for j in range(10, -1, -1): P.append(c + Vector2.from_angle(a - p + 2 * p * j / 10) * r0)
		draw_colored_polygon(P, Color(Menu.TURUNCU, .90 * _a) if on else Color(.03, .035, .045, .78 * _a)); draw_polyline(P + PackedVector2Array([P[0]]), Color(1, 1, 1, (.5 if on else .10) * _a), 1.5 * k, true)
		var s: PackedStringArray = SOZ[YER[i]].split(" "); var b := int(26 * k); var m := c + Vector2.from_angle(a) * (r0 + r1) * .5
		for j in s.size(): g.duz_(self, g.f_kalin, m + Vector2(0, (j - (s.size() - 1) * .5) * 29 * k + 9 * k), s[j], b, Color(MacGosterge.YAZI, _a))
	draw_circle(c, r0 - 8 * k, Color(.03, .035, .045, .60 * _a), true, -1, true); draw_line(c + _y.limit_length(60) * k * .4, c + _y.limit_length(74) * k, Color(Menu.TURUNCU, _a), 4 * k, true)
	g.duz_(self, g.f_orta, c + Vector2(0, -34 * k), "TELSİZ", int(20 * k), Color(MacGosterge.YAZI, .7 * _a)); g.duz_(self, g.f_orta, c + Vector2(0, 50 * k), "Bırak, söyle" if sec >= 0 else "Fareyle seç", int(20 * k), Color(MacGosterge.YAZI, .7 * _a))
