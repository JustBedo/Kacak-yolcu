# Silah dokularını ekran kartı biçimini bozmadan, kayıpsız sıkıştırıp varlik/dk_<ad>.res yazar (araclar/yama.py çağırır): -- <doku adı> ...
extends SceneTree
func _init() -> void:
	for a in OS.get_cmdline_user_args():
		var im: Image = (load("res://doku/%s.png" % a) as Texture2D).get_image(); var y := "res://varlik/dk_%s.res" % a
		ResourceSaver.save(ImageTexture.create_from_image(im), y, ResourceSaver.FLAG_COMPRESS)
		var k: Image = (ResourceLoader.load(y, "", ResourceLoader.CACHE_MODE_IGNORE) as ImageTexture).get_image()
		if k.get_format() != im.get_format() or k.get_mipmap_count() != im.get_mipmap_count() or k.get_data() != im.get_data(): push_error("bozuk: " + a); quit(1); return
	print(OS.get_cmdline_user_args().size(), " doku sıkıştı, hepsi aslıyla aynı"); quit()
