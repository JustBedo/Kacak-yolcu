# Hareket sınaması (resimsiz): düz koşu, duvar boyu kayma, basamak, zıplama, çömelme. Eski oyunun değerleriyle karşılaştırılır
extends Node3D
var _g: Govde
func kutu(p: Vector3, b: Vector3) -> void:
	var c := StaticBody3D.new(); var s := CollisionShape3D.new(); var q := BoxShape3D.new(); q.size = b; s.shape = q; c.add_child(s); c.position = p; add_child(c)
func dene(ad: String, y: Vector3, n: int, gi: Dictionary, her := Callable()) -> void:
	_g.y = y; _g.h = Vector3.ZERO; _g.yer = true; _g.cuk = 0; _g.egik = false; _g.zip_bas = false; var az := 0.0; var t := {"ileri": 0.0, "yan": 0.0, "zipla": false, "comel": false, "yuru": false, "kilit": false, "yaw": 0.0, "azami": 215 * Ayar.U}; t.merge(gi, true); var hv := 0.0; var bas := Time.get_ticks_usec()
	for i in n:
		if her: her.call(i, t)
		_g.adim(t, 1.0 / 64); az = maxf(az, _g.y.y); hv = maxf(hv, Vector2(_g.h.x, _g.h.z).length())
	print("%-14s yer (%.3f %.3f %.3f) hız %.2f en hızlı %.2f en yüksek %.3f yerde %s  %.0f mikrosn/adım" % [ad, _g.y.x, _g.y.y, _g.y.z, Vector2(_g.h.x, _g.h.z).length(), hv, az, _g.yer, (Time.get_ticks_usec() - bas) / float(n)])
func _ready() -> void:
	kutu(Vector3(0, -.5, 0), Vector3(100, 1, 100)); kutu(Vector3(20, 2, 0), Vector3(1, 4, 100)); kutu(Vector3(0, 1.5, -20), Vector3(4, 3, 1))
	for i in 8: kutu(Vector3(-20, .09 + i * .18, -5 - i * .34 - 1.5), Vector3(4, .18 + i * .36, 3))
	kutu(Vector3(-30, .55, -6), Vector3(4, 1.1, 2)); kutu(Vector3(-40, 1.9, -6), Vector3(6, .6, 6))
	for i in 3: await get_tree().physics_frame
	_g = Govde.new(get_world_3d().space)
	dene("dur", Vector3.ZERO, 64, {}); dene("koş", Vector3(0, 0, 10), 128, {"ileri": 1.0}); dene("yürü", Vector3(0, 0, 10), 128, {"ileri": 1.0, "yuru": true}); dene("çömel yürü", Vector3(0, 0, 10), 128, {"ileri": 1.0, "comel": true}); dene("duvar boyu", Vector3(18, 0, 10), 128, {"ileri": 1.0, "yan": 1.0}); dene("duvara dik", Vector3(0, 0, -17), 128, {"ileri": 1.0})
	dene("basamak çık", Vector3(-20, 0, 0), 128, {"ileri": 1.0}); dene("zıpla", Vector3.ZERO, 64, {}, func(i, t): t.zipla = i < 3); dene("çömel zıpla", Vector3.ZERO, 64, {}, func(i, t): t.zipla = i < 3; t.comel = i > 5); dene("kutuya zıpla", Vector3(-30, 0, -2.5), 90, {"ileri": 1.0}, func(i, t): t.zipla = i > 20 and i < 24; t.comel = i > 26 and i < 60); dene("alçak geçit", Vector3(-40, 0, 0), 200, {"ileri": 1.0, "comel": true}); dene("altta kalk", Vector3(-40, 0, -5), 64, {"comel": true}, func(i, t): t.comel = i < 20)
	_g.birak(); get_tree().quit()
