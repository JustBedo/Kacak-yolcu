class_name Depo
# Bellekte tutulan örgü, hareket, doku ve sesler. Yükleme ekranında hepsi birden okunur: silah değiştirirken ya da ilk bomba patlarken oyun diske takılmaz
static var _d := {}
static var hazir := false
static var _suruyor := false
static func al(y: String) -> Resource:
	if not _d.has(y): var k := yol(y); _d[y] = load(k) if ResourceLoader.exists(k) else null
	return _d[y]
# küçük güncellemede silah dokusu kayıpsız sıkıştırılmış kopyasıyla gelir (araclar/yama.py), yoksa aslı okunur
static func yol(y: String) -> String:
	if y.begins_with("res://doku/w_"): var k := "res://varlik/dk_%s.res" % y.get_file().get_basename(); if ResourceLoader.exists(k): return k
	return y
static func orgu(model: String, grup: String) -> Mesh: return al("res://varlik/s_%s_%s.res" % [model, grup])
static func modeller() -> Array: # oyunda görünebilen bütün silah ve eşya modelleri
	var L := []
	for a in Ayar.v.silah: var m := Ayar.model(a); if not m in L: L.append(m)
	return L
static func liste() -> Array:
	var L := ["res://varlik/iskelet.scn", "res://varlik/deri.res", "res://doku/benek.png", "res://varlik/guvercin.res", "res://golge/guvercin.gdshader", "res://varlik/kedi_govde.res", "res://varlik/kedi_tuy.res", "res://golge/kedi.gdshader", "res://golge/kedi_tuy.gdshader", "res://golge/kedi_goz.gdshader"]
	for k in ["savunan", "saldiran"]: L.append_array(["res://varlik/%s.res" % k, "res://varlik/fp_%s.res" % k])
	for k in ["savunan_ust", "savunan_alt", "savunan_yelek", "saldiran_ust", "saldiran_alt", "saldiran_yelek", "fp_savunan", "fp_saldiran", "guvercin", "baslik_A", "baslik_S"]: for t in ["renk", "orm", "nor"]: L.append("res://doku/%s_%s.png" % [k, t])
	for q in Karakter.EK.values(): for a in q: if a: L.append("res://varlik/b_%s.res" % a)
	for m: String in modeller():
		for g in Ayar.bilgi(m).gruplar: L.append("res://varlik/s_%s_%s.res" % [m, g])
		for k in Elde.KLIP: L.append("res://varlik/k_fp_%s_%s.res" % [m, k])
		for t in ["renk", "orm", "nor", "kap"]: L.append("res://doku/w_%s_%s.png" % [m, t])
	for q in Kaplama.L: if q.has("d"): L.append("res://doku/k_%s.png" % q.d)
	for s in ["tabanca", "bicak", "c4", "tufek"]: for k in Karakter._adlar(): L.append("res://varlik/k_tp_%s_%s.res" % [s, k])
	for f in DirAccess.get_files_at("res://ses"): var y := "res://ses/" + f.trim_suffix(".import"); if y.ends_with(".wav") and not y in L: L.append(y)
	return L.filter(func(y): return not _d.has(y) and ResourceLoader.exists(yol(y)))
# oran: 0-1 ilerleme. Diskten okuma ve kol hareketlerinin hazırlanması arka plandaki iş parçacıklarında yürür
static func yukle(t: SceneTree, oran: Callable) -> void:
	while _suruyor: await t.process_frame # yüklenirken çıkıp yeniden giren, ilk okumanın bitmesini bekler
	if hazir: return
	_suruyor = true; var L := liste(); var bek := L.duplicate()
	for y in L: ResourceLoader.load_threaded_request(yol(y))
	while bek:
		bek = bek.filter(func(y):
			if ResourceLoader.load_threaded_get_status(yol(y)) == ResourceLoader.THREAD_LOAD_IN_PROGRESS: return true
			_d[y] = ResourceLoader.load_threaded_get(yol(y)); return false)
		if oran.is_valid(): oran.call(.7 * (1 - float(bek.size()) / L.size()))
		await t.process_frame
	for q in [["savunan", "S"], ["saldiran", "A"]]: Bacaklar.orgu(al("res://varlik/%s.res" % q[0]), q[1]); await t.process_frame
	var K := []
	for m: String in modeller(): for k in Elde.KLIP: if _d.get("res://varlik/k_fp_%s_%s.res" % [m, k]): K.append([m, k])
	var S := []; S.resize(K.size()); var g := WorkerThreadPool.add_group_task(func(i: int) -> void: S[i] = Kollar._oku(K[i][0], K[i][1]), K.size())
	while not WorkerThreadPool.is_group_task_completed(g):
		if oran.is_valid(): oran.call(.7 + .3 * WorkerThreadPool.get_group_processed_element_count(g) / K.size())
		await t.process_frame
	WorkerThreadPool.wait_for_group_task_completion(g)
	for i in K.size(): Kollar._kayit["%s_%s" % K[i]] = S[i]
	hazir = true; _suruyor = false
