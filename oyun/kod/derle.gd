class_name Derle
# Ekran kartı programlarının (gölgelendiricilerin) önceden hazırlanması.
# Motorda bir kilitlenme var: programı henüz bitmemiş bir yüzey sahneye girince ana iş parçacığı ortak kilidi tutup bekler. O anda
# sırada başka yüzeylerin işi varsa bütün işçiler aynı kilitte durur, derlemeye sıra gelmez ve oyun yükleme ekranında donar.
# Kural: önce bütün malzemeler kurulur (3B çizim kapalıyken), bekle() ile programları bitirilir, 3B çizim ancak ondan sonra açılır
static var _tut := [] # malzemeler bellekte kalsın, programları silinmesin
static var _durum := 0 # 0 başlamadı, 1 sürüyor, 2 bitti
static var sure := 0.0 # beklenen toplam saniye (ölçüm için)
static func ekransiz() -> bool: return DisplayServer.get_name() == "headless"
# Oyunun kendi gölgelendiricileri menüdeyken arka planda derlenmeye başlar
static func basla(t: SceneTree) -> void:
	if ekransiz(): return
	while _durum == 1: await t.process_frame
	if _durum == 2: return
	_durum = 1
	for f in ResourceLoader.list_directory("res://golge"):
		if not f.ends_with(".gdshader"): continue
		var s: Shader = load("res://golge/" + f)
		if s.get_mode() != Shader.MODE_CANVAS_ITEM: var m := ShaderMaterial.new(); m.shader = s; _tut.append(m)
	_tut.append_array(Malzeme.turler())
	await _gelismis(t); _durum = 2
# Pişmiş ışık kullanan programlar ayrı bir öbektir ve ışık haritası olan bir sahne ilk kez çizilince açılır. Küçük bir resimde bir kez çizilip hemen açtırılır
static func _gelismis(t: SceneTree) -> void:
	var v := SubViewport.new(); v.size = Vector2i(32, 32); v.own_world_3d = true; v.render_target_update_mode = SubViewport.UPDATE_ALWAYS; v.add_child(Camera3D.new()); t.root.add_child.call_deferred(v); await v.ready
	var L: Array[Image] = []
	for i in 4: L.append(Image.create_empty(4, 4, false, Image.FORMAT_RGBH))
	var d := Texture2DArray.new(); d.create_from_images(L); var RS := RenderingServer; var i := RS.lightmap_create(); RS.lightmap_set_textures(i, d.get_rid(), true); RS.lightmap_set_probe_bounds(i, AABB(Vector3.ONE * -50, Vector3.ONE * 100))
	var o := RS.instance_create2(i, v.find_world_3d().scenario)
	for n in 3: await t.process_frame
	RS.free_rid(o); RS.free_rid(i); v.queue_free()
# Bütün işçileri aynı anda boşta yakalayana kadar bekler: önceden verilmiş derlemelerin hepsi bitmiş demektir. Yükleme çizgisi bu sırada çizilir
static func bekle(t: SceneTree, p: Perde = null) -> void:
	if ekransiz(): return
	for i in 3: await t.process_frame # yeni malzemelerin programları kare sonunda istenir
	var bas := Time.get_ticks_msec(); var yavas := false; print_verbose("Derle: bekleniyor")
	while Time.get_ticks_msec() < bas + 300000:
		if is_instance_valid(p) and not yavas and Time.get_ticks_msec() > bas + 1500: yavas = true; p.yaz("ekran kartı hazırlanıyor, uzun sürmesi yalnız ilk açılışta olur")
		if await _bosta(t): break
	sure += (Time.get_ticks_msec() - bas) / 1000.0; print_verbose("Derle: bitti")
	if yavas and is_instance_valid(p): p.yaz("yükleniyor")
static func _bosta(t: SceneTree) -> bool:
	var n := OS.get_processor_count(); var k := Mutex.new(); var q := [0, 0]; var g := WorkerThreadPool.add_group_task(_isci.bind(k, q, n), n, n, true)
	while not WorkerThreadPool.is_group_task_completed(g): await t.process_frame
	WorkerThreadPool.wait_for_group_task_completion(g); return q[1] == n
# Oyundan çıkış. İşçilerin sırasında iş varken çıkılırsa motor uyuyan işçileri uyandırmayı unutur ve oyun görünmeden açık kalır: önce işler biter
static var _cikiyor := false
static func cik(t: SceneTree) -> void:
	if _cikiyor: return
	_cikiyor = true
	if not ekransiz():
		t.root.disable_3d = true; var son := Time.get_ticks_msec() + 8000; await t.process_frame
		while not await _bosta(t):
			if Time.get_ticks_msec() > son: OS.kill(OS.get_process_id())
	t.quit()
static func _isci(_i: int, k: Mutex, q: Array, n: int) -> void:
	k.lock(); q[0] += 1; k.unlock(); var son := Time.get_ticks_msec() + 40
	while Time.get_ticks_msec() < son:
		if q[0] == n: k.lock(); q[1] += 1; k.unlock(); return
		OS.delay_usec(100)
