class_name Uyum
# İlk haritada yükleme ekranının arkasında birkaç geniş görüntü çizilir ve ekran kartının süresi ölçülür. Kart yetişemiyorsa görüntü
# kalitesi, o da yetmezse çözünürlük oranı düşürülür. Oyuncu bunları Ayarlar'dan kendisi seçtiyse karışılmaz (Ayarlar.elle)
const HEDEF := 12.5 # ms. Ölçümde silah, oyuncular ve efektler yok: oyunda süre dörtte bir kadar uzar
const SABIT := .35 # sürenin çözünürlükle değişmeyen payı (gölgeler, köşeler)
const BAKIS := [[Vector3(38.4, 1.63, 57), 0.0], [Vector3(50, 1.63, 61.4), 90.0], [Vector3(16.2, 3.43, 25), 0.0], [Vector3(67.8, 3.43, 20), 180.0]] # yer, yön
static var sonuc := "" # oyuncuya söylenecek söz: maç başlayınca gösterilir
static var _sinama := [float(OS.get_environment("UYUM_MS"))] if OS.has_environment("UYUM_MS") and OS.is_debug_build() else [] # sınama: "Yüksek"te ölçülmüş sayılacak süre
static func gerek() -> bool: return Ayarlar.d.olcum != "elle" and Ayarlar.d.olcum != RenderingServer.get_video_adapter_name()
static func yap(s: Sahne, p: Perde) -> void:
	if Derle.ekransiz() or not s.uc_boyut or not gerek() or Sahne.denemede() and not _sinama: return
	p.yaz("görüntü kalitesi bu bilgisayara göre seçiliyor, yalnız ilk açılışta"); var d := Ayarlar.d; var ilk := [d.kalite, d.olcek]; var ms := await _olc(s)
	while ms > HEDEF and d.kalite > 0:
		d.kalite = 0 if ms > HEDEF * 1.85 else d.kalite - 1; await Isitma.yeniden(s, p)
		if not Harita.sag(s): return
		ms = await _olc(s)
	for i in 2: # en düşük kalitede de yetişemiyor ya da oran baştan düşük (işlemcinin içindeki ekran kartı)
		if ms <= 0 or d.kalite > 0 or not Harita.sag(s): break
		var o := clampf(snappedf(sqrt(maxf(.05, (HEDEF / ms * (SABIT + (1 - SABIT) * d.olcek * d.olcek) - SABIT) / (1 - SABIT))), .05), .6, 1.0)
		if is_equal_approx(o, d.olcek) or i and o > d.olcek: break
		d.olcek = o; Ayarlar.uygula(s.get_viewport(), s.ort); ms = await _olc(s)
	if not Harita.sag(s): return
	print_verbose("Uyum: %.1f ms, kalite %d, oran %.2f" % [ms, d.kalite, d.olcek])
	if ms <= 0: return # bu kart süreyi bildirmiyor
	d.olcum = RenderingServer.get_video_adapter_name(); Ayarlar._ok = [d.kalite, d.olcek]; Ayarlar.kaydet()
	if [d.kalite, d.olcek] != ilk: sonuc = "Görüntü kalitesi bu bilgisayara göre %s yapıldı. Esc'ye basıp Görüntü bölümünden değiştirebilirsin" % Ayarlar.KALITE[d.kalite]
static var _bakiyor := false
static func indir(vp: Viewport, ort: Ortam) -> bool: # maçta kare sayısı düştü (ısınan dizüstü): ekran kartı yetişemiyorsa çözünürlük oranı bir basamak iner. Dönen: bir daha bakılsın mı
	if Ayarlar.d.olcum == "elle" or Ayarlar.d.olcek < .65: return false
	if not _bakiyor: _bakiyor = true; RenderingServer.viewport_set_measure_render_time(vp.get_viewport_rid(), true); return true
	if RenderingServer.viewport_get_measured_render_time_gpu(vp.get_viewport_rid()) < 14: return false # yavaşlık ekran kartından değil
	Ayarlar.d.olcek = snappedf(Ayarlar.d.olcek - .1, .05); Ayarlar._ok = [Ayarlar.d.kalite, Ayarlar.d.olcek]; Ayarlar.kaydet(); Ayarlar.uygula(vp, ort); print_verbose("Uyum: oran %.2f" % Ayarlar.d.olcek); return true
static func _olc(s: Sahne) -> float: # en ağır görüntünün ortanca süresi (ms)
	var t := s.get_tree(); var vp := s.get_viewport(); var no := vp.get_viewport_rid(); var uc := vp.disable_3d; var k := Camera3D.new(); k.fov = Ayarlar.dikey(Ayarlar.d.fov); k.far = 300; s.add_child(k); k.make_current(); vp.disable_3d = false; RenderingServer.viewport_set_measure_render_time(no, true); var en := 0.0
	for i in BAKIS.size():
		k.transform = Transform3D(Basis(Vector3.UP, deg_to_rad(BAKIS[i][1])), BAKIS[i][0]); var L := []; var bos := 0 if _sinama else 30 if i == 0 else 8 # ilk kareler: kart hızlanır, örtülenler hesaplanır
		for n in bos + (1 if _sinama else 9):
			await t.process_frame
			if not Harita.sag(s): return 0.0
			if n >= bos: L.append(RenderingServer.viewport_get_measured_render_time_gpu(no))
		L.sort(); en = maxf(en, L[L.size() / 2]); print_verbose("Uyum: bakış %d %.1f ms" % [i, L[L.size() / 2]])
	RenderingServer.viewport_set_measure_render_time(no, false); _bakiyor = false; vp.disable_3d = uc; k.queue_free()
	return en if not _sinama else _sinama[0] * [.38, .62, 1.0, 1.7][Ayarlar.d.kalite] * (SABIT + (1 - SABIT) * Ayarlar.d.olcek * Ayarlar.d.olcek)
