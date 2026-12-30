class_name Tashan
extends Talim
# Taşhan'da serbest dolaşma: gezinen adamlar, F2 ile yer değiştirme
# ad, yer, bakış yönü (derece, 0 kuzey, artı sola)
const YERLER := [["Saldırı doğuşu", Vector3(31.7, .05, 58.3), -52.0], ["Orta sokak", Vector3(38.6, .05, 53), 0.0], ["Çarşı", Vector3(45.4, 1.85, 27), 50.0], ["Han avlusu", Vector3(24.6, 1.85, 24.6), 45.0], ["Çınar Meydanı", Vector3(52.2, 1.85, 13.8), -65.0], ["Balkon", Vector3(58, 3.65, 18), 0.0], ["A uzun", Vector3(68, .05, 56), 0.0], ["Savunma doğuşu", Vector3(32.4, 1.85, 4.8), 180.0], ["Abbara", Vector3(9, .05, 60), 0.0]]
var harita: Harita
var _yer := 0
func _init() -> void: takim = "A"; izgara = "tashan"
func dogus() -> Array: return [YERLER[_yer][1], deg_to_rad(YERLER[_yer][2])]
func adamlar() -> Array:
	return [["S", Vector3(51.6, 1.8, 14), Vector3(70.8, 1.8, 12.8), 5.4, 0.0], ["S", Vector3(54.4, 3.6, 19.2), Vector3(62.8, 3.6, 16), 2.8, 0.0], ["S", Vector3(70, 1.8, 20.4), Vector3(67.6, 1.8, 41.2), 5.4, 0.0], ["S", Vector3(46, 1.8, 26.4), Vector3(31.2, 1.8, 19.2), 5.4, 0.0], ["S", Vector3(9.2, 1.8, 25.2), Vector3(25.6, 1.8, 15.2), 2.8, 0.0],
		["S", Vector3(41.2, 0, 55.6), Vector3(36, 0, 37.6), 2.8, 0.0], ["S", Vector3(29.6, 1.8, 9.6), Vector3(44.8, 1.8, 4.4), 2.8, 0.0], ["A", Vector3(50, 0, 63.2), Vector3(26.4, 0, 59.6), 5.4, 0.0], ["S", Vector3(6.4, 0, 42.8), Vector3(18.8, 0, 41.2), 2.8, 0.0], ["S", Vector3(16.2, 1.8, 28), Vector3(16.2, 1.8, 28), 0.0, 1.0], ["A", Vector3(26, 0, 63.6), Vector3(6.4, 0, 61.2), 2.8, 0.0]]
func _alan() -> void: Harita.sec(izgara); Sis.harita(izgara); harita = await Harita.yukle(self); if harita: Guvercin.kur(self, ses, func() -> Array: return [[1, oy.g.y]] if oy else [])
func _atti(b: Dictionary) -> void: super(b); Guvercin.gurultu(b.o, 32)
func _unhandled_input(ev: InputEvent) -> void:
	if oy == null: return
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_F2 and not menu.visible: _yer = (_yer + 1) % YERLER.size(); var d := dogus(); oy.dog(d[0], d[1]); gos.ipucu = YERLER[_yer][0]; get_tree().create_timer(2.5).timeout.connect(func(): gos.ipucu = "")
	super(ev)
