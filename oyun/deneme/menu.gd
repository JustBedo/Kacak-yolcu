# Ana menü resimleri: -- deneme <önek>
extends Node
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var m: Control = load("res://ana.tscn").instantiate(); add_child(m)
	for i in 8: await get_tree().process_frame
	for q in [["1", func(): pass], ["2", func(): m._oyna()], ["3", func(): m._pan.visible = false; m.menu.ac(true)]]:
		q[1].call()
		for i in 6: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png(a[1] + q[0] + ".png")
	get_tree().quit()
