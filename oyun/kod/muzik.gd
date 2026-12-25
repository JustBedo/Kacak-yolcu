class_name Muzik
extends Node
# Müzikler (atolye/muzik.py): ağacın kökünde tek düğüm. Yeni parça girerken eskisi yumuşakça çekilir, sahne değişince kesilmez
static var _m: Muzik
var ad := "" # çalan
var _p: Array[AudioStreamPlayer] = []
var _g := [0.0, 0.0] # o anki ses
var _h := [0.0, 0.0] # varacağı ses
var _v := [1.0, 1.0] # saniyede değişim
var _i := 0
static func cal(a: String, guc := 1.0, gir := 0.0, dongu := false, bas := 0.0) -> void: # bas: parçanın kaçıncı saniyesinden
	if _m == null or not is_instance_valid(_m):
		_m = Muzik.new(); _m.name = "Muzik"; _m.process_mode = Node.PROCESS_MODE_ALWAYS
		if AudioServer.get_bus_index("Muzik") < 0: AudioServer.add_bus(); AudioServer.set_bus_name(AudioServer.bus_count - 1, "Muzik"); ses_ver()
		for i in 2: var p := AudioStreamPlayer.new(); p.bus = "Muzik"; _m.add_child(p); _m._p.append(p)
		(Engine.get_main_loop() as SceneTree).root.add_child.call_deferred(_m)
	_m._cal.call_deferred(a, guc, gir, dongu, bas)
static func sus(sure := .8, yalniz := "") -> void: # yalniz: çalan bununla başlıyorsa
	if _m and is_instance_valid(_m) and _m.ad.begins_with(yalniz): _m._sus.call_deferred(sure)
static func ses_ver() -> void: var i := AudioServer.get_bus_index("Muzik"); if i >= 0: AudioServer.set_bus_volume_db(i, linear_to_db(maxf(.0001, Ayarlar.d.get("muzik", .7) ** 2)))
func _cal(a: String, guc: float, gir: float, dongu: bool, bas: float) -> void:
	var y := "res://ses/%s.ogg" % a
	if a == ad and dongu or not ResourceLoader.exists(y): return
	_sus(maxf(.25, gir * .7)); _i = 1 - _i; ad = a; var s: AudioStreamOggVorbis = load(y); s.loop = dongu; _p[_i].stream = s; _h[_i] = guc; _v[_i] = guc / maxf(gir, .001); _g[_i] = guc if gir <= 0 else 0.0; _p[_i].volume_db = linear_to_db(maxf(_g[_i], .0001)); _p[_i].play(bas)
func _sus(sure: float) -> void: _h[_i] = 0.0; _v[_i] = maxf(_g[_i], .05) / maxf(sure, .02); ad = ""
func _process(dt: float) -> void:
	for i in 2:
		if not _p[i].playing: continue
		_g[i] = move_toward(_g[i], _h[i], _v[i] * dt); _p[i].volume_db = linear_to_db(maxf(_g[i], .0001))
		if _h[i] == 0.0 and _g[i] <= 0.0: _p[i].stop()
