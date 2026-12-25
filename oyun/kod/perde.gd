class_name Perde
extends CanvasLayer
# Yükleme ekranı: haritadan bir resim, adı, oyunla ilgili ipuçları ve ilerleme çizgisi
const IPUCU := ["Dururken ya da çömelirken ateş et: koşarken mermiler dağılır.", "{yuru} basılıyken sessiz yürürsün, rakip ayak sesini duymaz.", "Uzaktaki rakibe tek tek ya da ikişer üçer sık, tüfeğin sekmesi toplansın.", "Bomba sendeyse A ya da B alanında {kullan} tuşunu basılı tutarak kur.", "Çözme kiti bombayı 10 yerine 5 saniyede çözer. Savunurken almaya değer.",
	"Yerdeki silahı {kullan} ile alır, elindekini {birak} ile bırakırsın. Paran varsa arkadaşına silah atabilirsin.", "{konus} basılıyken konuşursun, odadaki herkes duyar.", "{telsiz} basılıyken takımına hazır söz seçersin, {isaret} ile baktığın yeri işaretlersin.", "Sis bombası 18 saniye görüşü keser. Patlayan el bombası sisi kısa bir süre dağıtır.", "Yanan yere sis atarsan ateş söner.", "{incele} ile elindeki silahı çevirip incelersin. Kaplamasını Silahlarım sayfasından değiştirirsin.",
	"Nişangâhını duraklatma penceresindeki Nişangâh bölümünden kendine göre yapabilirsin.", "Arkadan sağ tıkla saplanan bıçak tek vuruşta bitirir.", "Köşeyi dönmeden önce nişangâhını kafa yüksekliğinde tut.", "Kask kafanı da korur ama Kurt, Şahin ve Kartal'ın kafa vuruşu kaska bakmaz."]
var _oran := ColorRect.new()
var _alt: Label
var _ip: Label
var _kod: Label # oda sahibi, haritası yüklenirken kodu arkadaşlarına söyleyebilsin
var _t := 0.0
var _no := randi() % IPUCU.size()
func _init(ad: String, konu := "", resim := "") -> void:
	layer = 20; var z := ColorRect.new(); z.color = Color(.05, .05, .06); z.set_anchors_preset(Control.PRESET_FULL_RECT); add_child(z)
	if resim and ResourceLoader.exists(resim):
		var r := TextureRect.new(); r.texture = load(resim); r.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; r.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED; r.set_anchors_preset(Control.PRESET_FULL_RECT); z.add_child(r)
		var g := Gradient.new(); g.set_color(0, Color(.03, .03, .04, .06)); g.set_color(1, Color(.03, .03, .04, .92)); g.add_point(.54, Color(.03, .03, .04, .10)); g.add_point(.76, Color(.03, .03, .04, .58)); var d := GradientTexture2D.new(); d.gradient = g; d.fill_to = Vector2(0, 1); var k := TextureRect.new(); k.texture = d; k.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; k.set_anchors_preset(Control.PRESET_FULL_RECT); z.add_child(k)
	_kod = _yaz(z, "", 58, .08, Menu.TURUNCU, true); _kod.add_theme_color_override("font_outline_color", Color(.03, .03, .04, .9)); _kod.add_theme_constant_override("outline_size", 14)
	_yaz(z, ad, 112, .772, Menu.YAZI, true); _yaz(z, konu, 30, .87, Menu.TURUNCU); _ip = _yaz(z, "", 28, .925, Color(Menu.YAZI, .88)); _alt = _yaz(z, "yükleniyor", 24, .925, Color(Menu.YAZI, .55)); _alt.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	var c := ColorRect.new(); c.color = Color(1, 1, 1, .12); c.anchor_right = 1; c.anchor_top = 1; c.anchor_bottom = 1; c.offset_top = -6; z.add_child(c); _oran.color = Menu.TURUNCU; _oran.anchor_bottom = 1; c.add_child(_oran); oran(.05); _ipucu()
func _yaz(z: Control, x: String, boy: int, y: float, r: Color, kalin := false) -> Label:
	var l := Label.new(); l.text = x; l.add_theme_font_override("font", load("res://yazi/BarlowCondensed-%s.ttf" % ("Bold" if kalin else "SemiBold"))); l.add_theme_font_size_override("font_size", boy); l.add_theme_color_override("font_color", r); l.anchor_left = .045; l.anchor_right = .955; l.anchor_top = y; l.anchor_bottom = y; l.grow_vertical = Control.GROW_DIRECTION_BOTH; z.add_child(l); return l
func _ipucu() -> void:
	var x: String = IPUCU[_no]; _no = (_no + 1) % IPUCU.size()
	for a in Girdi.VARS: if x.contains("{" + a + "}"): x = x.replace("{" + a + "}", Girdi.ad(a))
	_ip.text = x
func _process(dt: float) -> void:
	_t += minf(dt, .2) # uzun karelerde ipucu atlanmasın
	if _t > 7: _t = 0; _ipucu()
	if _kod.text == "" and Ag.su and Ag.su.sahip and Ag.su.kurulum.get("kod"): _kod.text = "Oda kodu   " + str(Ag.su.kurulum.kod)
var _a := 0.0
var _b := 1.0
func dilim(a: float, b: float) -> void: _a = a; _b = b # işin çizgideki payı
func oran(o: float) -> void: _oran.anchor_right = lerpf(_a, _b, o)
func yaz(x: String) -> void: _alt.text = x
func yazi() -> String: return _alt.text
