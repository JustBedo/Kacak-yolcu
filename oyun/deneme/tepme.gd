extends Node3D
func _ready() -> void:
	var t: Talim = load("res://talim.tscn").instantiate(); add_child(t)
	while t.oy == null: await get_tree().process_frame
	var o := t.oy; Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
	for i in 90: await get_tree().process_frame
	var T0 := o.kam.global_transform.affine_inverse() * o.elde.silah.global_transform; var s := ""
	var uc := Vector3(0, .02, -.62); var dip := Vector3(0, 0, .30)
	Input.action_press("ates")
	for i in 150:
		if i == int(OS.get_cmdline_user_args()[1]): Input.action_release("ates")
		await get_tree().process_frame
		var T := o.kam.global_transform.affine_inverse() * o.elde.silah.global_transform; var d := T.origin - T0.origin; var r := (T.basis * T0.basis.inverse()).get_euler() * 180 / PI
		if i < 32 or i % 6 == 0: s += "%3d mermi %d geri %5.1f yuk %5.1f yan %5.1f mm | burun %5.2f sola %5.2f yatis %5.2f | kamera %5.2f\n" % [i, o.mer().m, d.z * 1000, d.y * 1000, d.x * 1000, r.x, r.y, r.z, rad_to_deg(o.kam.rotation.x)]
	print(s); get_tree().quit()
