# Denemelerin kullandığı gerçek fare ve klavye olayları
extends RefCounted
var kap: Node # aranan düğmelerin kökü
func _init(k: Node) -> void: kap = k
func bekle(n: int) -> void: for i in n: await kap.get_tree().process_frame
func dugme(yazi: String) -> Button:
	var L := kap.find_children("*", "Button", true, false).filter(func(b): return b.is_visible_in_tree() and b.text.strip_edges() == yazi); return L[-1] if L else null
func tikla(yazi: String) -> bool:
	var b := dugme(yazi)
	if b == null: print("X düğme yok: ", yazi); return false
	await fare(b.get_global_rect().get_center(), MOUSE_BUTTON_LEFT); return true
func fare(p: Vector2, d: MouseButton) -> void:
	var v := kap.get_viewport(); var h := InputEventMouseMotion.new(); h.position = p; h.global_position = p; v.push_input(h, true); await bekle(1)
	for b in [true, false]: var e := InputEventMouseButton.new(); e.button_index = d; e.pressed = b; e.position = p; e.global_position = p; e.button_mask = MOUSE_BUTTON_MASK_LEFT if b and d == MOUSE_BUTTON_LEFT else 0; v.push_input(e, true); await bekle(1)
	await bekle(2)
func tus(k: Key, ctrl := false, u := 0) -> void:
	for b in [true, false]: var e := InputEventKey.new(); e.keycode = k; e.physical_keycode = k; e.pressed = b; e.ctrl_pressed = ctrl; e.unicode = u; kap.get_viewport().push_input(e, true); await bekle(1)
func yaz(x: String) -> void: for c in x: await tus(OS.find_keycode_from_string(c.to_upper()), false, c.unicode_at(0))
