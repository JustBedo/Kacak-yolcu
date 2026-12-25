# Birinci şahıs koşu salınımı (sayısal): silahın yeri kare kare; ivmede sıçrama ve adım sesinin evresi
# godot --headless --fixed-fps 120 --path oyun res://deneme/salinim.tscn
extends Node3D
func _ready() -> void:
	var e := Elde.new(); add_child(e); e.takim("S"); e.sec("kurt")
	for q in [["koşu 5.46", 5.46], ["bıçakla 6.35", 6.35], ["yavaş 2.84", 2.84]]:
		var v: float = q[1]; var fz := 0.0; var L: Array[Vector3] = []; var R: Array[Vector3] = []; var dt := 1 / 120.0
		for i in 240: fz += dt * 3.33 * sqrt(v / 5.46); e.guncelle(dt, {"hiz": minf(1, v / 6.2), "yer": true, "fz": fz, "dx": 0.0, "dy": 0.0, "cuk": 0.0, "inis": 0.0}); L.append(e.transform.origin); R.append(e.transform.basis.get_euler())
		var enb := 0.0; var a0 := Vector3.INF; var x := Vector2(INF, -INF); var y := Vector2(INF, -INF)
		for i in range(130, 238):
			var a := (L[i + 1] - 2 * L[i] + L[i - 1]) / dt / dt; enb = maxf(enb, (a - a0).length()) if a0 != Vector3.INF else 0.0; a0 = a
			x = Vector2(minf(x.x, L[i].x), maxf(x.y, L[i].x)); y = Vector2(minf(y.x, L[i].y), maxf(y.y, L[i].y))
		print("%-14s yana %.1f..%.1f mm, düşey %.1f..%.1f mm, ivmenin bir karede en büyük değişimi %.2f m/s2" % [q[0], x.x * 1000, x.y * 1000, y.x * 1000, y.y * 1000, enb])
	get_tree().quit()
