# Rastgele oynayan oyuncu: maçta her tuşa basar, alışveriş eder, el bombası atar, haritanın her yerine düşer, ölünce izler. Betik hatası çıkıyor mu?
# godot --headless --fixed-fps 60 --path . res://deneme/maymun.tscn -- <maç saniyesi> <tohum> [kişi] [zorluk] [oda]
extends Node
var t: Oyun
var bas := {} # basılı tuş -> bırakılacağı an
var an := 0.0
var say := {"olum": 0, "tur": 0, "bomba": 0, "isin": 0}
const TUT := {"ileri": [.4, 2.5, 16], "geri": [.2, 1.0, 4], "sol": [.2, 1.2, 6], "sag": [.2, 1.2, 6], "zipla": [.05, .1, 5], "comel": [.2, 1.2, 3], "yuru": [.3, 1.5, 2], "ates": [.04, 1.4, 14], "ikinci": [.04, .8, 4],
	"kullan": [.1, 7.0, 3], "skor": [.1, .8, 1], "telsiz": [.3, 1.0, 1], "konus": [.2, 1.0, 1], "doldur": [.05, .1, 3], "birak": [.05, .1, 1], "incele": [.05, .1, 1], "onceki": [.05, .1, 2], "magaza": [.05, .1, 2], "isaret": [.05, .1, 2],
	"s1": [.05, .1, 3], "s2": [.05, .1, 2], "s3": [.05, .1, 2], "s4": [.05, .1, 5], "s5": [.05, .1, 1], "ust": [.05, .1, 1], "alt": [.05, .1, 1], "yaz": [.05, .1, 1], "esc": [.05, .1, 1]}
func _ready() -> void:
	if t: return
	var a := OS.get_cmdline_user_args(); var son := float(a[1]); var to := int(a[2]); seed(to); Girdi.kur()
	Oyun.kurulum.merge({"kisi": int(a[3]) if a.size() > 3 else 5, "zorluk": int(a[4]) if a.size() > 4 else 2, "taraf": "AS"[to % 2], "ad": "Maymun", "hedef": 13}, true)
	t = load("res://oyun.tscn").instantiate(); add_child(t)
	while t.oy == null: await get_tree().process_frame
	t.kursu_kapat(); await oyna(son); get_tree().quit()
func oyna(son: float) -> void: # odada konuk da böyle oynatılır (ag.gd, "maymun:<sn>"): hakem onda olmadığı için ışınlanmaz
	var torba := []; for k in TUT: for i in TUT[k][2]: torba.append(k)
	var canli := true; var tur := -1; var sonraki := 0.0; var isin := 20.0; var don := Vector2.ZERO; var kutu := AABB(Vector3(4, 0, 2), Vector3(78, 9, 66)); var hiz := Time.get_ticks_msec()
	while an < son:
		await get_tree().physics_frame; an += 1.0 / 64
		for k in bas.keys(): if an > bas[k]: _tus(k, false); bas.erase(k)
		if not is_instance_valid(t) or t.oy == null or t.d.is_empty(): continue
		var ben: Mac.Kisi = t.mac.kisiler.get(t.ben) if t.mac else null; var o := t.oy; if t.mac and ben == null: continue
		if o.canli != canli: canli = o.canli; say.olum += 0 if canli else 1
		if t.d.tur != tur: tur = t.d.tur; say.tur += 1; if ben: ben.para = [800, 3000, 16000].pick_random()
		if not (o.g.y.is_finite() and o.g.h.is_finite() and is_finite(o.yaw)) or o.g.y.y < -30 or ben and (ben.can > 100 or ben.can < 0): print("BOZUK durum: yer ", o.g.y, " hız ", o.g.h, " can ", ben.can if ben else -1); break
		o.yaw += don.x; o.pitch = clampf(o.pitch + don.y, -1.5, 1.5)
		if ben and an > isin and o.canli: # haritanın rastgele bir yerine, bazen havaya
			isin = an + randf_range(6, 25); var p := kutu.position + Vector3(randf(), randf(), randf()) * kutu.size
			var z := t.w.isin(p + Vector3(0, 8, 0), p - Vector3(0, 12, 0)); if z: o.g.y = z.position + Vector3(0, [.05, 1.0, 5.0].pick_random(), 0); o.g.h = Vector3.ZERO; say.isin += 1
		if an < sonraki: continue
		sonraki = an + randf_range(.05, .6); don = Vector2(randf_range(-.05, .05), randf_range(-.015, .015)) if randf() < .6 else Vector2.ZERO
		if randf() < .25: # en yakın rakibe dön
			var y: Oteki = null
			for q in t.ot.values(): if q.canli and q.b.tk != t.tk() and (y == null or q.y.distance_to(o.g.y) < y.y.distance_to(o.g.y)): y = q
			if y: var v: Vector3 = y.y - o.g.y; o.yaw = atan2(-v.x, -v.z) + randf_range(-.05, .05); o.pitch = atan2(v.y, Vector2(v.x, v.z).length())
		if randf() < .12 and o.canli: t.gonder({"t": "sat", "s": ["he", "flas", "sis", "molotof", "yangin", "kurt", "pars", "akrep", "kirpi", "kartal", "sahin", "ari", "esek", "sirtlan", "vasak", "atmaca", "fil", "zirh", "mig", "kit"].pick_random()}); say.bomba += 1
		var k: String = torba.pick_random()
		if not bas.has(k): _tus(k, true); bas[k] = an + randf_range(TUT[k][0], TUT[k][1])
		if randf() < .02: var e := InputEventMouseMotion.new(); e.screen_relative = Vector2(randf_range(-300, 300), randf_range(-300, 300)); e.relative = e.screen_relative; Input.parse_input_event(e)
	print("bitti: ", say, " skor ", t.d.get("skor", "-"), "  %.0f sn maç, %.0f sn sürdü" % [an, (Time.get_ticks_msec() - hiz) / 1000.0])
func _tus(k: String, b: bool) -> void:
	var e: InputEvent
	if k == "esc": e = InputEventKey.new(); e.keycode = KEY_ESCAPE; e.physical_keycode = KEY_ESCAPE
	else: e = InputMap.action_get_events(k)[0].duplicate()
	e.pressed = b
	if e is InputEventKey and k != "esc": e.keycode = e.physical_keycode
	Input.parse_input_event(e)
