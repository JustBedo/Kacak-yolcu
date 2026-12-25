class_name Girdi
# Tuşlar: ad -> varsayılan. Ayarlardan değiştirilir. Harfler klavye dizilişinden bağımsız, yerine göre okunur
const VARS := {
	"ileri": KEY_W, "geri": KEY_S, "sol": KEY_A, "sag": KEY_D, "zipla": KEY_SPACE, "comel": KEY_CTRL, "yuru": KEY_SHIFT, "doldur": KEY_R, "kullan": KEY_E, "birak": KEY_G, "incele": KEY_Y, "onceki": KEY_Q, "magaza": KEY_B, "skor": KEY_TAB, "isaret": -MOUSE_BUTTON_MIDDLE, "telsiz": KEY_X, "konus": KEY_V, "yaz": KEY_ENTER, "takimyaz": KEY_U,
	"s1": KEY_1, "s2": KEY_2, "s3": KEY_3, "s4": KEY_4, "s5": KEY_5, "ates": -MOUSE_BUTTON_LEFT, "ikinci": -MOUSE_BUTTON_RIGHT, "ust": -MOUSE_BUTTON_WHEEL_UP, "alt": -MOUSE_BUTTON_WHEEL_DOWN}
static func kur(degisen := {}) -> void:
	for a in VARS:
		if InputMap.has_action(a): InputMap.action_erase_events(a)
		else: InputMap.add_action(a, .5)
		var k := int(degisen.get(a, VARS[a])); var e: InputEvent
		if k < 0: e = InputEventMouseButton.new(); e.button_index = -k
		else: e = InputEventKey.new(); e.physical_keycode = k
		InputMap.action_add_event(a, e)
static func kod(a: String) -> int: return int(Ayarlar.d.tuslar.get(a, VARS[a]))
static func ad(a: String) -> String: # ekranda görünen adı (q 0: klavye dizilişi okunamadı, tuşun kendi adı yazılır)
	var k := kod(a)
	if k < 0: return {1: "Sol tık", 2: "Sağ tık", 3: "Orta tık", 4: "Tekerlek yukarı", 5: "Tekerlek aşağı"}.get(-k, "Fare %d" % -k)
	var q: int = DisplayServer.keyboard_get_keycode_from_physical(k) if DisplayServer.get_name() != "headless" else 0; var s := OS.get_keycode_string(q if q else k); return {"Space": "Boşluk", "CapsLock": "Caps Lock", "Up": "Yukarı", "Down": "Aşağı", "Left": "Sol ok", "Right": "Sağ ok"}.get(s, s)
static func degistir(a: String, k: int) -> void: # aynı tuşu kullanan başka iş varsa yerleri değişir
	var eski := kod(a)
	for b in VARS: if b != a and kod(b) == k: Ayarlar.d.tuslar[b] = eski
	Ayarlar.d.tuslar[a] = k; kur(Ayarlar.d.tuslar)
