class_name Tashan
extends Talim
# Taşhan'da serbest dolaşma: gezinen adamlar, F2 ile yer değiştirme
# ad, yer, bakış yönü (derece, 0 kuzey, artı sola)
const KAMPUS := [["Kampüs girişi", Vector3(28, .05, 69.4), 60.0], ["Tören yolu", Vector3(44.6, .05, 58.4), 8.0], ["Meydan", Vector3(36, 2.15, 38.6), -24.0], ["Kütüphane terası", Vector3(61.4, 2.15, 25.4), -36.0], ["Uçak hangarı", Vector3(24.4, 2.15, 24.4), 45.0], ["Çamlık yolu", Vector3(70, .05, 58.4), 0.0], ["Mühendislik", Vector3(18.4, .05, 42.4), 45.0], ["Laboratuvar", Vector3(21.4, .05, 38), -80.0], ["Amfi", Vector3(52.6, 2.15, 18.4), -140.0], ["Öğrenci merkezi", Vector3(31, 2.15, 11.6), -60.0]]
const HALIC := [["Karaköy rıhtımı", Vector3(47, .05, 66.6), 70.0], ["Balat yokuşu", Vector3(69, .05, 57.6), 0.0], ["Kule meydanı", Vector3(52.6, 2.45, 20.6), -50.0], ["Çeşme sokağı", Vector3(50, 2.45, 20.6), 90.0], ["Kapalıçarşı", Vector3(38.4, 2.45, 40.6), 0.0], ["Bedesten", Vector3(22.6, 2.45, 24.4), 45.0], ["Sarnıç", Vector3(25.4, -1.75, 47), 60.0], ["Sebil meydanı", Vector3(36, .05, 58.6), -10.0], ["Şadırvanlı avlu", Vector3(30, 2.45, 10), -45.0], ["Batı sokağı", Vector3(7.4, .05, 59), 0.0]]
const YERLER := [["Saldırı doğuşu", Vector3(31.7, .05, 58.3), -52.0], ["Orta sokak", Vector3(38.6, .05, 53), 0.0], ["Çarşı", Vector3(45.4, 1.85, 27), 50.0], ["Han avlusu", Vector3(24.6, 1.85, 24.6), 45.0], ["Çınar Meydanı", Vector3(52.2, 1.85, 13.8), -65.0], ["Balkon", Vector3(58, 3.65, 18), 0.0], ["A uzun", Vector3(68, .05, 56), 0.0], ["Savunma doğuşu", Vector3(32.4, 1.85, 4.8), 180.0], ["Abbara", Vector3(9, .05, 60), 0.0]]
var harita: Harita
var _yer := 0
func yerler() -> Array: return {"tashan": YERLER, "kampus": KAMPUS, "halic": HALIC}[Harita.ad]
func _init() -> void: takim = "A"; izgara = OS.get_environment("HARITA") if OS.has_environment("HARITA") else str(Ayarlar.d.get("mac", {}).get("harita", "tashan"))
func dogus() -> Array: return [yerler()[_yer][1], deg_to_rad(yerler()[_yer][2])]
func adamlar() -> Array:
	if Harita.ad == "halic": return [["S", Vector3(54, 2.4, 20.6), Vector3(70, 2.4, 20), 2.8, 0.0], ["S", Vector3(69, 2.4, 33), Vector3(69, 0, 52), 2.8, 0.0], ["S", Vector3(36, 2.4, 17), Vector3(37.6, 2.4, 39), 5.4, 0.0], ["S", Vector3(8, 2.4, 24), Vector3(22, 2.4, 23.4), 2.8, 0.0], ["S", Vector3(8, -1.8, 44.4), Vector3(25, -1.8, 44.4), 2.8, 0.0], ["A", Vector3(14, 0, 62.4), Vector3(46, 0, 61.6), 5.4, 0.0], ["S", Vector3(31, 2.4, 6), Vector3(44, 2.4, 4.4), 2.8, 0.0]]
	if Harita.ad != "tashan": return [["S", Vector3(34, 2.1, 22), Vector3(50, 2.1, 22.6), 2.8, 0.0], ["S", Vector3(61, 2.1, 20.6), Vector3(73, 2.1, 21), 5.4, 0.0], ["S", Vector3(6.6, 2.1, 20.6), Vector3(23, 2.1, 20.4), 5.4, 0.0], ["A", Vector3(40, 0, 57), Vector3(40, 0, 47), 2.8, 0.0], ["A", Vector3(34, 0, 62), Vector3(58, 0, 63), 5.4, 0.0], ["S", Vector3(69, 2.1, 38.6), Vector3(69, 2.1, 28.6), 2.8, 0.0]]
	return [["S", Vector3(51.6, 1.8, 14), Vector3(70.8, 1.8, 12.8), 5.4, 0.0], ["S", Vector3(54.4, 3.6, 19.2), Vector3(62.8, 3.6, 16), 2.8, 0.0], ["S", Vector3(70, 1.8, 20.4), Vector3(67.6, 1.8, 41.2), 5.4, 0.0], ["S", Vector3(46, 1.8, 26.4), Vector3(31.2, 1.8, 19.2), 5.4, 0.0], ["S", Vector3(9.2, 1.8, 25.2), Vector3(25.6, 1.8, 15.2), 2.8, 0.0],
		["S", Vector3(41.2, 0, 55.6), Vector3(36, 0, 37.6), 2.8, 0.0], ["S", Vector3(29.6, 1.8, 9.6), Vector3(44.8, 1.8, 4.4), 2.8, 0.0], ["A", Vector3(50, 0, 63.2), Vector3(26.4, 0, 59.6), 5.4, 0.0], ["S", Vector3(6.4, 0, 42.8), Vector3(18.8, 0, 41.2), 2.8, 0.0], ["S", Vector3(16.2, 1.8, 28), Vector3(16.2, 1.8, 28), 0.0, 1.0], ["A", Vector3(26, 0, 63.6), Vector3(6.4, 0, 61.2), 2.8, 0.0]]
func _alan() -> void: Harita.sec(izgara); Sis.harita(izgara); harita = await Harita.yukle(self); if harita: Guvercin.kur(self, ses, _gezen); Kedi.kur(self, ses, w, _gezen)
func _gezen() -> Array: return [[1, oy.g.y]] if oy else []
func _atti(b: Dictionary) -> void: super(b); Hayvan.gurultu(b.o, 32)
func _unhandled_input(ev: InputEvent) -> void:
	if oy == null: return
	if ev is InputEventKey and ev.pressed and not ev.echo and ev.keycode == KEY_F2 and not menu.visible: _yer = (_yer + 1) % yerler().size(); var d := dogus(); oy.dog(d[0], d[1]); gos.ipucu = yerler()[_yer][0]; get_tree().create_timer(2.5).timeout.connect(func(): gos.ipucu = "")
	super(ev)
