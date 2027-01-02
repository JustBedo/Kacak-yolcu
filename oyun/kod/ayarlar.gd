class_name Ayarlar
# Kullanıcı ayarları: dosyada saklanır, değişince hemen uygulanır
const YOL := "user://ayarlar.json"
const VARS := {"duyarlik": 1.6, "durbun": 1.0, "parlak": 1.0, "nis": {}, "ses": .8, "ortam": 1.0, "muzik": .7, "konusma": 1.0, "mik": "Default", "fov": 106.0, "kalite": 2, "olcek": 1.0, "vsync": false, "kare": 0, "tam": false, "fps": true, "tuslar": {}, "ad": "Oyuncu", "kap": {}, "kur": "", "kod": "", "mac": {"harita": "tashan", "zorluk": 2, "kisi": 5, "taraf": "?", "hedef": 8, "bot": true, "modem": false}}
const KALITE := ["Düşük", "Orta", "Yüksek", "Çok yüksek"]
# msaa, ssaa, gölge haritası, gölge yumuşaklığı, gölge uzaklığı, köşe gölgesi, sıçrayan ışık, ayrıntı eşiği, havadaki ışık huzmeleri
const K := [[0, 1, 2048, 1, 45, 0, false, 2.0, false], [1, 2, 4096, 2, 60, 1, false, 1.0, false], [2, 2, 4096, 3, 80, 2, false, 1.0, true], [3, 2, 8192, 4, 110, 3, true, .7, true]]
static var d := {}
static var tavan := 0 # menüde kare sayısı sınırlanır: ekran kartı boşuna ısınmasın
static func yukle() -> void:
	d = VARS.duplicate(true); var j = JSON.parse_string(FileAccess.get_file_as_string(YOL)) if FileAccess.file_exists(YOL) else null
	if j is Dictionary:
		for k in VARS:
			if j.has(k) and typeof(j[k]) in [typeof(VARS[k]), TYPE_FLOAT if typeof(VARS[k]) == TYPE_INT else -1]: d[k] = j[k]
	elif OS.has_feature("template"): # oyunun ilk açılışı
		d.tam = true
		if RenderingServer.get_video_adapter_type() == RenderingDevice.DEVICE_TYPE_INTEGRATED_GPU: d.kalite = 0; d.olcek = .75
	if d.kur.length() != 16: d.kur = "%08x%08x" % [randi(), randi()]; kaydet() # bu kurulumun rastgele numarası: oyunu kapanıp yeniden giren odadaki yerini bulur
	d.ad = ad_duzelt(d.ad); var m: Dictionary = VARS.mac.duplicate(); var e = d.mac
	if e is Dictionary: m.zorluk = clampi(int(e.get("zorluk", 2)), 1, 4); m.kisi = clampi(int(e.get("kisi", 5)), 1, 5); m.hedef = int(e.get("hedef", 8)) if int(e.get("hedef", 8)) in [5, 8, 13] else 8; m.taraf = e.get("taraf", "?") if e.get("taraf", "?") in ["A", "S", "?"] else "?"; m.bot = e.get("bot", true) == true; m.modem = e.get("modem", false) == true; m.harita = e.get("harita") if e.get("harita") in Haritalar.acik() else "tashan"
	d.mac = m; d.kalite = clampi(int(d.kalite), 0, 3); d.kare = int(d.kare); d.olcek = clampf(d.olcek, .5, 1.0); d.fov = clampf(d.fov, 80, 120); d.duyarlik = clampf(d.duyarlik, .1, 12); d.durbun = clampf(d.durbun, .3, 4); d.parlak = clampf(d.parlak, .7, 1.5); d.nis = Nisangah.oku(d.nis); d.kap = Kaplama.duzelt_hepsi(d.kap)
static func ad_duzelt(a) -> String: var s := str(a).strip_edges().strip_escapes().left(16); return s if s else "Oyuncu"
static func kaydet() -> void:
	var f := FileAccess.open(YOL, FileAccess.WRITE)
	if f: f.store_string(JSON.stringify(d))
# yatay (16:9) görüş açısından dikeye
static func dikey(yatay: float) -> float: return rad_to_deg(2 * atan(tan(deg_to_rad(yatay) / 2) * 9 / 16))
static func sinir(acik := true) -> void: # kare sınırı ve dikey eşitleme
	Engine.max_fps = 0 if not acik else d.kare if tavan == 0 else mini(tavan, d.kare) if d.kare else tavan
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_ENABLED if acik and d.vsync else DisplayServer.VSYNC_DISABLED)
static var _golge := -1 # motora en son verilen gölge kalitesi
static func uygula(vp: Viewport, ort: Ortam = null) -> void:
	var q: Array = K[d.kalite]; vp.msaa_3d = q[0]; ProjectSettings.set_setting("rendering/anti_aliasing/quality/msaa_3d", q[0]) # motor, malzeme programlarını bu ayara bakarak önceden derler; farklı olursa ilk çizimde takılır
	vp.screen_space_aa = q[1]; vp.scaling_3d_scale = d.olcek; vp.scaling_3d_mode = Viewport.SCALING_3D_MODE_FSR if d.olcek < .99 else Viewport.SCALING_3D_MODE_BILINEAR; vp.anisotropic_filtering_level = Viewport.ANISOTROPY_16X if d.kalite > 0 else Viewport.ANISOTROPY_4X; vp.mesh_lod_threshold = q[7]
	if q[3] != _golge: # motor, aynı kalite yeniden verilse bile hazırladığı bütün programları atar: her ayar değişiminde ve yüklemenin sonunda takılma olurdu
		_golge = q[3]; RenderingServer.directional_soft_shadow_filter_set_quality(q[3]); RenderingServer.positional_soft_shadow_filter_set_quality(q[3])
	RenderingServer.directional_shadow_atlas_set_size(q[2], false); RenderingServer.environment_set_ssao_quality([1, 2, 2, 3][d.kalite], d.kalite < 3, .5, 2, 40, 120); RenderingServer.environment_set_ssil_quality(2, true, .5, 4, 40, 120)
	RenderingServer.environment_set_volumetric_fog_volume_size(96 if d.kalite > 2 else 64, 96 if d.kalite > 2 else 64); RenderingServer.environment_set_volumetric_fog_filter_active(true)
	if ort: ort.e.volumetric_fog_enabled = q[8] and ort.huzme; ort.e.tonemap_exposure = d.parlak; ort.e.ssao_enabled = q[5] > 0; ort.e.ssil_enabled = q[6]; ort.gunes.directional_shadow_max_distance = q[4]
	sinir(); AudioServer.set_bus_volume_db(0, linear_to_db(maxf(.0001, d.ses * d.ses)))
	var ko := AudioServer.get_bus_index("Ortam"); if ko >= 0: AudioServer.set_bus_volume_db(ko, linear_to_db(maxf(.0001, d.ortam * d.ortam)))
	Muzik.ses_ver()
	var kn := AudioServer.get_bus_index("Konusma"); if kn >= 0: AudioServer.set_bus_volume_db(kn, linear_to_db(maxf(.0001, d.konusma * d.konusma)))
	if AudioServer.input_device != d.mik and (d.mik == "Default" or d.mik in AudioServer.get_input_device_list()): AudioServer.input_device = d.mik
	var w := DisplayServer.window_get_mode(); var tam := w == DisplayServer.WINDOW_MODE_FULLSCREEN or w == DisplayServer.WINDOW_MODE_EXCLUSIVE_FULLSCREEN
	if DisplayServer.get_name() != "headless" and tam != d.tam: DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN if d.tam else DisplayServer.WINDOW_MODE_WINDOWED)
