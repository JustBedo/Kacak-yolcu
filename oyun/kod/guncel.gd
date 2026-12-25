class_name Guncel
extends PanelContainer
# Ana menünün altındaki "yeni sürüm var" satırı. baskin/yeni klasöründeki surum.json'a bakar, küçük yamayı indirip sağlamasını denetler; yama sonraki açılışta yerine konur (yama.gd)
const NO := 1 # her yayında artar
const _yama := preload("res://kod/yama.gd")
const YAYIN := "https://github.com/JustBedo/Kacak-yolcu/releases/" # oyunun tamamının indiği sayfa
const YAMA := "https://justbedo.github.io/Kacak-yolcu/baskin/yeni/" # küçük güncellemeler: depodaki baskin/yeni klasörü (main dalı)
static var son := {} # surum.json: açılışta bir kez sorulur
static var hazir := false
var _y := Label.new()
var _d := Button.new()
var _is := Callable()
var _h: HTTPRequest
var _inen := -1
var _ilerleme := 0
static func adres() -> String: return OS.get_environment("GUNCEL") if OS.is_debug_build() else YAMA
func _ready() -> void:
	var s := StyleBoxFlat.new(); s.bg_color = Color(.045, .05, .065, .92); s.border_color = Menu.TURUNCU; s.border_width_left = 4; s.content_margin_left = 24; s.content_margin_right = 14; s.content_margin_top = 12; s.content_margin_bottom = 12; add_theme_stylebox_override("panel", s)
	var k := HBoxContainer.new(); k.add_theme_constant_override("separation", 24); add_child(k); visible = false; _y.add_theme_font_size_override("font_size", 22); _y.vertical_alignment = VERTICAL_ALIGNMENT_CENTER; _y.size_flags_horizontal = SIZE_EXPAND_FILL
	for q in ["normal", "hover", "pressed"]: var b := StyleBoxFlat.new(); b.bg_color = Menu.TURUNCU.lightened(.12 if q == "hover" else 0.0); b.set_content_margin_all(10); _d.add_theme_stylebox_override(q, b)
	for q in ["font_color", "font_hover_color", "font_pressed_color"]: _d.add_theme_color_override(q, Color(.07, .05, .03))
	_d.add_theme_font_size_override("font_size", 24); _d.custom_minimum_size = Vector2(220, 50); _d.pressed.connect(func(): _is.call()); k.add_child(_y); k.add_child(_d); set_process(false)
	if hazir: _goster("Güncelleme hazır", "Yeniden başlat", _yeniden)
	elif son: _duyur()
	elif adres(): _sor()
func _goster(x: String, d: String, f: Callable) -> void: _y.text = x; _d.text = d; _d.visible = d != ""; _is = f; visible = true
func _istek(ad: String, sure: float, sinir: int, dosya := "") -> Array:
	_h = HTTPRequest.new(); _h.timeout = sure; _h.body_size_limit = sinir; _h.download_file = dosya; _h.use_threads = true; _h.download_chunk_size = 1 << 18; add_child(_h)
	var q: Array = [-1, 0, PackedStringArray(), PackedByteArray()] if _h.request(adres() + ad) != OK else await _h.request_completed
	_h.queue_free(); _h = null; return q
static func oku(b: PackedByteArray) -> Dictionary: # beklenmeyen her şey boş döner
	var m: Variant = JSON.parse_string(b.get_string_from_utf8())
	if not m is Dictionary: return {}
	for k in ["no", "taban", "boy"]: if not m.get(k) is float or m[k] < 1 or m[k] > 2e9: return {}
	if not m.get("ozet") is String or not m.ozet.is_valid_hex_number() or m.ozet.length() != 64: return {}
	return {"no": int(m.no), "taban": int(m.taban), "boy": int(m.boy), "ozet": m.ozet.to_lower(), "not": str(m.get("not", "")).replace("\n", " ").left(90)}
func _sor() -> void:
	var q := await _istek("surum.json", 10, 1 << 16)
	if q[0] == HTTPRequest.RESULT_SUCCESS and q[1] == 200: son = oku(q[3]); _duyur()
func _duyur() -> void:
	if not son or son.no <= NO: return
	var x: String = "Yeni sürüm: " + (son.not if son.not else str(son.no)); var f := FileAccess.open(_yama.yol(".iniyor"), FileAccess.WRITE) if son.taban == _yama.TABAN else null
	if f == null: _goster(x + "\nBu kez oyunun tamamı yeniden inecek", "İndirme sayfası", func(): OS.shell_open(YAYIN + "tag/baskin")); return
	f.close(); DirAccess.remove_absolute(_yama.yol(".iniyor")); _goster(x, "Güncelle (%s)" % boy(son.boy), _indir)
static func boy(b: int) -> String: return "%d MB" % ceili(b / 1048576.0) if b > 1048576 else "%d KB" % ceili(b / 1024.0)
func _indir() -> void:
	_inen = 0; _ilerleme = Time.get_ticks_msec(); set_process(true); var y: String = _yama.yol(".iniyor"); var q := await _istek("yama%d.pck" % son.taban, 0, son.boy, y); set_process(false); _inen = -1
	if q[0] == HTTPRequest.RESULT_SUCCESS and q[1] == 200 and FileAccess.get_sha256(y) == son.ozet and DirAccess.rename_absolute(y, _yama.yol(".yeni")) == OK: hazir = true; _goster("Güncelleme hazır", "Yeniden başlat", _yeniden)
	else: DirAccess.remove_absolute(y); _goster("Güncelleme inemedi", "Yeniden dene", _indir)
func _yeniden() -> void: OS.set_restart_on_exit(true, OS.get_cmdline_args()); Derle.cik(get_tree())
func _process(_dt: float) -> void:
	if _h == null: return
	var b := _h.get_downloaded_bytes(); var n := Time.get_ticks_msec()
	if b > _inen: _inen = b; _ilerleme = n
	_goster("Güncelleme iniyor: %%%d" % (100.0 * b / son.boy), "", Callable())
	if n - _ilerleme > 25000: _ilerleme = n; _h.cancel_request(); _h.request_completed.emit(HTTPRequest.RESULT_TIMEOUT, 0, PackedStringArray(), PackedByteArray()) # takıldı
