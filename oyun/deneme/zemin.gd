# Işının boşa gittiği yerler: sandığın kenarında duran oyuncunun adım sesi ve havada patlayan el bombasının görüntüsü
extends Node3D
class Sayan extends Efekt:
	var sayac := 0
	func at(_t_: String, _p_: Vector3, _h: Vector3, _r: Color, _b: float, _o: float) -> void: sayac += 1
func _ready() -> void:
	var b := StaticBody3D.new(); var s := CollisionShape3D.new(); var k := BoxShape3D.new(); k.size = Vector3(1, 1, 1); s.shape = k; b.add_child(s); b.collision_layer = 1; b.set_meta(&"m", "ahsap"); add_child(b)
	for i in 3: await get_tree().physics_frame
	var w := Dunya.new(get_world_3d().direct_space_state); var ef := Sayan.new(w); add_child(ef); await get_tree().process_frame; var kotu := 0
	for q in [[Vector3(0, .5, 0), "ahsap"], [Vector3(.75, .5, 0), "ahsap"], [Vector3(-.8, .5, .8), "ahsap"], [Vector3(0, .5, -.7), "ahsap"], [Vector3(9, .5, 0), "tas"]]:
		var m := w.zemin(q[0]); if m != q[1]: kotu += 1
		print("  ", q[0], " ", m, "" if m == q[1] else "  YANLIŞ, beklenen " + q[1])
	for y in [.6, 1.5, 4.0, 12.0]:
		ef.sayac = 0; ef.patlama(Vector3(0, y, 0), 1.0); var n := ef.sayac; if n < 60: kotu += 1
		print("  %.1f m yükseklikte patlama: %d parça" % [y, n])
	print("TAMAM" if kotu == 0 else "BOZUK %d" % kotu); get_tree().quit()
