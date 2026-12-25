class_name Ses
extends Node
# Sesler: konumlu (3B) ve düz. Aynı adlı birden çok kayıt varsa rastgele biri çalınır (ad0, ad1 ...)
var w: Dunya
var dinleyen: Node3D
var sessiz := false # yükleme ekranının arkasındaki prova duyulmaz
var _3: Array[AudioStreamPlayer3D] = []
var _2: Array[AudioStreamPlayer] = []
var _i3 := 0
var _i2 := 0
static var _b := {}
# silah hareketindeki anın sesi: bıçak ve bombanınki kendi adıyla gelir, tabancayla tüfeğinki ayrıdır
static func olay(silah: String, a: String) -> String:
	if a == "tel": return "" # kablonun rengi değişti
	if a.begins_with("k_") or a.begins_with("c4_") or a.begins_with("coz_") or a == "cek" and Ayar.silah(silah).tur != "el": return a
	return {"tabanca": "t_", "el": "e_"}.get(Ayar.silah(silah).tur, "s_") + a
static func atis(s: Dictionary) -> String: return s.ses + "u" if al(s.ses + "u") else s.ses # başkasının atışı: yankısı bol, tek kanallı
func _init(d: Dunya = null) -> void:
	w = d
	if AudioServer.get_bus_index("Dunya") < 0:
		AudioServer.add_bus(); var i := AudioServer.bus_count - 1; AudioServer.set_bus_name(i, "Dunya"); var y := AudioEffectReverb.new(); y.room_size = .55; y.damping = .6; y.spread = .8; y.hipass = .12; y.dry = 1.0; y.wet = .10; y.predelay_msec = 38; y.predelay_feedback = .25; AudioServer.add_bus_effect(i, y)
		var l := AudioEffectLowPassFilter.new(); l.cutoff_hz = 20500; AudioServer.add_bus_effect(i, l)
		var k := AudioEffectHardLimiter.new(); k.ceiling_db = -.6; AudioServer.add_bus_effect(0, k)
	for i in 36: var p := AudioStreamPlayer3D.new(); p.bus = "Dunya"; p.attenuation_filter_db = -20; p.panning_strength = 1.25; add_child(p); _3.append(p)
	for i in 14: var p := AudioStreamPlayer.new(); add_child(p); _2.append(p)
static func bogukluk(x: float) -> void: # flaştan sonra dış sesler boğulur (0-1)
	var i := AudioServer.get_bus_index("Dunya")
	if i < 0: return
	AudioServer.set_bus_volume_db(i, -11 * x); (AudioServer.get_bus_effect(i, AudioServer.get_bus_effect_count(i) - 1) as AudioEffectLowPassFilter).cutoff_hz = 20500 * pow(.025, x)
static func al(ad: String) -> AudioStream:
	if not _b.has(ad):
		var l := []; var y := "res://ses/%s.wav" % ad
		if ResourceLoader.exists(y): l.append(load(y))
		else:
			while ResourceLoader.exists("res://ses/%s%d.wav" % [ad, l.size()]): l.append(load("res://ses/%s%d.wav" % [ad, l.size()]))
		_b[ad] = l
	return _b[ad].pick_random() if _b[ad] else null
func cal(ad: String, guc := 1.0, hiz := 1.0, yanki := false) -> void:
	var s := al(ad)
	if s == null or sessiz: return
	var p := _2[_i2]; _i2 = (_i2 + 1) % _2.size(); p.stream = s; p.bus = "Dunya" if yanki else "Master"; p.volume_db = linear_to_db(maxf(guc, .001)); p.pitch_scale = hiz * randf_range(.97, 1.03); p.play()
# yarıda kesilen hareketin düz çalan sesini kapatır
func sustur(on: String) -> void:
	for p in _2:
		if p.playing and p.stream and p.stream.resource_path.get_file().begins_with(on): p.stop()
# birim: sesin tam duyulduğu uzaklık; azami: duyulmaz olduğu uzaklık
func cal3(ad: String, k: Vector3, guc := 1.0, birim := 4.0, azami := 70.0, hiz := 1.0) -> void:
	var s := al(ad); var d := dinleyen.global_position.distance_to(k) if dinleyen else 0.0
	if s == null or sessiz or d > azami: return
	var kap := w != null and dinleyen != null and d > 1.5 and not w.gorur(dinleyen.global_position, k + (dinleyen.global_position - k).normalized() * .15)
	var p := _3[_i3]; _i3 = (_i3 + 1) % _3.size(); p.stream = s; p.global_position = k; p.unit_size = birim; p.max_distance = azami; p.max_db = 3; p.volume_db = linear_to_db(maxf(guc * (.7 if kap else 1.0), .001)); p.attenuation_filter_cutoff_hz = clampf(20000 * exp(-d / 30) * (.3 if kap else 1.0), 500, 20000); p.pitch_scale = hiz * randf_range(.97, 1.03); p.play()
# susturulana kadar dönen konumlu ses; bitince çağıran siler
func dongu(ad: String, k: Vector3, birim := 4.0, azami := 40.0) -> AudioStreamPlayer3D:
	var s := al(ad)
	if s == null or sessiz: return null
	if s is AudioStreamWAV: s = s.duplicate(); s.loop_mode = AudioStreamWAV.LOOP_FORWARD; s.loop_begin = 0; s.loop_end = int(s.get_length() * s.mix_rate)
	var p := AudioStreamPlayer3D.new(); p.bus = "Dunya"; p.stream = s; p.unit_size = birim; p.max_distance = azami; p.max_db = 3; p.volume_db = -60; add_child(p); p.global_position = k; p.play(randf() * s.get_length()); return p
