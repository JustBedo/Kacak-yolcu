class_name Sahne
extends Node3D
# Oynanan sahnelerin ortak yanı: ortam, çarpışma sorguları, efekt, ses, yerel oyuncu, gösterge, duraklatma menüsü
var w: Dunya
var ef: Efekt
var oy: Oyuncu # her şey hazır olunca atanır
var gos: Gosterge
var ort: Ortam
var ses: Ses
var menu := Menu.new()
var cep: Cephane # duraklatınca açılabilen kaplama sayfası
var bom: BombaGor # el bombalarının görüntüsü
var korl: Korluk
var _saat := 0.0 # sahnenin saati: fizik adımlarıyla ilerler
func an() -> float: return _saat + Engine.get_physics_interpolation_fraction() / Engine.physics_ticks_per_second
func kam() -> Camera3D: return oy.kam
static func denemede() -> bool: return OS.get_cmdline_user_args().has("deneme")
# Yükleme sırasında 3B çizim kapalıdır (bkz. Derle). uc_boyut: sahne açılmadan önce açık mıydı (sınamalar kapatabilir)
var uc_boyut := true
func _exit_tree() -> void: get_viewport().disable_3d = not uc_boyut # yükleme bitmeden çıkılırsa
func _ready() -> void:
	uc_boyut = not get_viewport().disable_3d; get_viewport().disable_3d = true
	Muzik.sus(1.2, "m_menu"); Ayarlar.tavan = 0; Ayarlar.yukle(); Girdi.kur(Ayarlar.d.tuslar); Engine.physics_ticks_per_second = 64; ort = Ortam.new(); add_child(ort); w = Dunya.new(get_world_3d().direct_space_state, get_world_3d().space); ef = Efekt.new(w); add_child(ef); ses = Ses.new(w); add_child(ses); Sis.gunes = ort.gunes.global_basis.z.normalized(); bom = BombaGor.new(ef, ses, an); add_child(bom); await _alan()
	if not is_inside_tree(): return # yüklenirken kapandı
	get_viewport().disable_3d = not uc_boyut
	var o := Oyuncu.new(w, ef); o.bom = bom; add_child(o); ses.dinleyen = o.kam; _sesler(o); _hazirla(o)
	var c := CanvasLayer.new(); add_child(c); korl = Korluk.new(ses); c.add_child(korl); gos = _gosterge(o); c.add_child(gos); bom.gozum = _gozum; bom.kor.connect(korl.vur); bom.sars = _sars
	o.firlatti.connect(_firlatti)
	menu.silahlar = _silahlar; c.add_child(menu); menu.degisti.connect(_ayar); menu.kapandi.connect(func(): oy.girdi = true); oy = o; _ayar()
	if not denemede(): Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
func _silahlar() -> void:
	if cep == null: cep = Cephane.new(); cep.ses = ses; menu.get_parent().add_child(cep); cep.kapandi.connect(func(): menu.modulate.a = 1; _kaplandi())
	menu.modulate.a = 0; cep.ac()
func _kaplandi() -> void: oy.kapla() # kaplama sayfası kapandı
func _gozum() -> Array: return [kam().global_position, oy.yaw, oy.pitch] if oy and oy.canli else [] # flaşın etkileyeceği göz
func _sars(g: float) -> void: if oy: oy.sars = maxf(oy.sars, g)
func _firlatti(_b: Dictionary) -> void: pass # el bombası elden çıktı
func _alan() -> void: pass # harita ya da alan kurulur
func _hazirla(_o: Oyuncu) -> void: pass # oyuncu doğar, silahını alır
func _gosterge(o: Oyuncu) -> Gosterge: return Gosterge.new(o)
func _sesler(o: Oyuncu) -> void:
	o.ses.connect(_ses_cal); o.kesti.connect(_kesti); o.adim.connect(func(m, g): ses.cal("a_" + Dunya.MAL[m].ses, g)); o.indi.connect(func(h): ses.cal("inis", minf(.7, h * .06)))
	ef.kovan_sesi = func(p, _m): ses.cal3("sek", p, .10, 1.5, 12, 2.4)
func _ses_cal(a: String, g: float) -> void:
	if a == "k_sus": ses.sustur("k_don"); ses.sustur("k_cek")
	else: ses.cal(a, g, 1.0, false) # atış seslerinin yankısı kendi içinde
func _kesti(b: Dictionary) -> void: ses.cal("k_et" if b.kim != null else Bicak.SES[Dunya.MAL[b.m].ses], .8 if b.kim != null else .6)
func _ayar() -> void: Ayarlar.uygula(get_viewport(), ort); oy.duyarlik = Ayarlar.d.duyarlik; oy.duyar_d = Ayarlar.d.durbun; oy.fov = Ayarlar.dikey(Ayarlar.d.fov); gos.fps_goster = Ayarlar.d.fps; get_tree().call_group(&"zerre", "set_visible", Ayarlar.d.kalite > 0)
func _unhandled_input(ev: InputEvent) -> void:
	if oy == null: return
	if ev is InputEventKey and ev.pressed and not ev.echo:
		if ev.keycode == KEY_ESCAPE:
			if menu.visible: menu.kapat()
			else: oy.girdi = false; menu.ac()
		elif ev.keycode == KEY_F11: Ayarlar.d.tam = not Ayarlar.d.tam; Ayarlar.kaydet(); _ayar()
	elif ev is InputEventMouseButton and ev.pressed and not menu.visible and Input.mouse_mode != Input.MOUSE_MODE_CAPTURED: Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
func _notification(n: int) -> void:
	if n == NOTIFICATION_APPLICATION_FOCUS_OUT and oy and not menu.visible and not denemede(): oy.girdi = false; menu.ac()
