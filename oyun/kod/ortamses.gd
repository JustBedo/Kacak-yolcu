class_name OrtamSes
extends Node3D
# Taşhan'ın kendi sesleri. Dönenler yerinde durur; kuş, çekiç, damla, tente seyrek ve rastgele yerlerden gelir. Silah patlayınca kuşlar bir süre susar
const KAMPUS_DON := [["o_su", Vector3(42, 3.0, 29), .46, 3.4, 26.0], ["o_yaprak", Vector3(58, 6.4, 36), .32, 5.0, 24.0], ["o_yaprak", Vector3(57, 5, 53), .30, 5.0, 24.0], ["o_yaprak", Vector3(78, 6, 34), .30, 4.5, 22.0], ["o_yaprak", Vector3(78, 5, 50), .30, 4.5, 22.0], ["o_yaprak", Vector3(36.3, 4, 52), .22, 3.5, 15.0], ["o_yaprak", Vector3(63, 5.6, 23), .22, 3.5, 15.0], ["o_klima", Vector3(24, 9, 4), .30, 3.0, 16.0], ["o_klima", Vector3(26, 4, 35), .22, 1.6, 9.0], ["o_radyo", Vector3(4.6, 3.6, 12), .26, 2.0, 15.0]]
const KAMPUS_ARA := [["o_serce", 1.6, 6.0, .34, 6.0, 48.0, true, [Vector3(58.6, 7, 37.8), Vector3(54, 7, 31.6), Vector3(62.4, 6, 47), Vector3(77, 7, 30), Vector3(79, 6, 49), Vector3(35.2, 5.6, 27.5), Vector3(48.8, 5.6, 33.5), Vector3(63, 5.6, 23), Vector3(36, 4, 49)]], ["o_kumru", 13.0, 34.0, .36, 9.0, 75.0, true, [Vector3(42, 7, 14), Vector3(33, 15, 30), Vector3(75, 10.4, 10), Vector3(20, 17.6, 60)]], ["o_ebabil", 16.0, 45.0, .34, 18.0, 120.0, true, []]]
const HALIC_DON := [["o_su", Vector3(37.25, 3.4, 6.2), .50, 3.2, 26.0], ["o_su", Vector3(16.5, -1.4, 42.5), .16, 3.0, 18.0], ["o_dalga", Vector3(12, -.4, 70.6), .50, 5.0, 26.0], ["o_dalga", Vector3(30, -.4, 70.6), .50, 5.0, 26.0], ["o_dalga", Vector3(48, -.4, 70.6), .50, 5.0, 26.0], ["o_dalga", Vector3(66, -.4, 70.6), .50, 5.0, 26.0], ["o_radyo", Vector3(33.4, 4.2, 26), .24, 1.9, 15.0], ["o_radyo", Vector3(73, 4, 34), .22, 1.9, 15.0]]
const HALIC_ARA := [["o_marti", 2.5, 9.0, .42, 12.0, 110.0, true, []], ["o_marti", 5.0, 15.0, .40, 9.0, 70.0, true, [Vector3(20, 9, 72), Vector3(44, 11, 73), Vector3(62, 7, 76), Vector3(30, 9, 66)]], ["o_vapur", 38.0, 95.0, .55, 34.0, 260.0, false, [Vector3(62, 6, 92), Vector3(110, 6, 130), Vector3(-20, 6, 120)]], ["o_guguk", 7.0, 22.0, .30, 3.2, 30.0, true, [Vector3(30, 8, 3), Vector3(44.6, 8, 9), Vector3(66, 9, 5.4)]], ["o_serce", 3.0, 9.0, .30, 6.0, 40.0, true, [Vector3(56, 9, 4), Vector3(73, 9, 30), Vector3(65, 9, 46), Vector3(40, 9, 54)]],
	["o_damla", 1.2, 4.5, .34, 2.6, 20.0, false, [Vector3(10, 3, 38), Vector3(22, 3, 40), Vector3(16, 3, 46), Vector3(24, 3, 47), Vector3(12, 3, 44)]], ["o_cekic", 8.0, 24.0, .24, 7.0, 50.0, false, [Vector3(42, 4, 31), Vector3(6, 4, 24)]], ["o_tente", 4.0, 12.0, .24, 3.2, 24.0, false, [Vector3(60, 5.4, 23.4), Vector3(50.6, 5.4, 12), Vector3(45, 3, 61)]]]
var don: Array = {"tashan": DON, "kampus": KAMPUS_DON, "halic": HALIC_DON}[Harita.ad]
var ara: Array = {"tashan": ARA, "kampus": KAMPUS_ARA, "halic": HALIC_ARA}[Harita.ad]
const DON := [ # ad, yer, ses, birim (tam duyulduğu uzaklık), azami uzaklık
	["o_su", Vector3(16.2, 3.0, 17.6), .52, 3.2, 27.0], ["o_radyo", Vector3(52.7, 3.1, 4.1), .30, 1.9, 15.0],
	["o_yaprak", Vector3(62.0, 7.4, 9.0), .46, 5.5, 26.0], ["o_yaprak", Vector3(71.4, 7.0, 44.0), .30, 4.0, 18.0], ["o_yaprak", Vector3(64.0, 5.5, 44.0), .24, 3.5, 15.0], ["o_yaprak", Vector3(13.6, 6.0, 33.0), .30, 4.0, 18.0], ["o_yaprak", Vector3(35.0, 6.0, 36.0), .24, 3.5, 15.0], ["o_yaprak", Vector3(56.0, 6.0, 15.2), .26, 3.5, 15.0],
	["o_klima", Vector3(63.95, 4.4, 45.0), .26, 1.5, 9.0], ["o_klima", Vector3(71.65, 4.3, 30.0), .26, 1.5, 9.0], ["o_klima", Vector3(41.75, 4.2, 52.6), .26, 1.5, 9.0], ["o_klima", Vector3(35.15, 4.6, 36.4), .26, 1.5, 9.0], ["o_klima", Vector3(30.6, 4.3, 65.65), .26, 1.5, 9.0], ["o_klima", Vector3(44.8, 4.4, 57.2), .26, 1.5, 9.0]]
const ARA := [ # ad, en az ve en çok bekleme (sn), ses, birim, azami uzaklık, kuş mu, yerler
	["o_serce", 1.6, 6.0, .34, 6.0, 48.0, true, [Vector3(62, 8, 9), Vector3(60.2, 7.2, 11.4), Vector3(64.2, 6.5, 43.5), Vector3(71.6, 8.4, 45), Vector3(34.9, 7.2, 36), Vector3(51, 6.4, 20.8), Vector3(13.3, 6.6, 33), Vector3(28.9, 7.4, 6.5), Vector3(42.2, 8.6, 48), Vector3(18, 9.4, 26.6), Vector3(9.5, 8.2, 52.6), Vector3(26.2, 7.0, 57.6), Vector3(56, 7.6, 58)]],
	["o_kumru", 13.0, 34.0, .36, 9.0, 75.0, true, [Vector3(16, 10.5, 6.4), Vector3(58, 11, 3.2), Vector3(42, 11, 30.4), Vector3(8, 9.5, 50), Vector3(66, 11, 58), Vector3(28, 10, 60)]],
	["o_guguk", 7.0, 22.0, .30, 3.2, 30.0, true, [Vector3(7.7, 11.6, 17), Vector3(20.5, 11.6, 8.9), Vector3(26.6, 8.6, 21), Vector3(37.6, 7.1, 25), Vector3(45.6, 9.7, 29.8), Vector3(13, 7.9, 26.4)]],
	["o_ebabil", 16.0, 45.0, .34, 18.0, 120.0, true, []],
	["o_cekic", 8.0, 24.0, .30, 8.0, 62.0, false, [Vector3(52, 4.5, 38), Vector3(28.4, 5.0, 34)]],
	["o_damla", 2.5, 8.0, .30, 2.6, 18.0, false, [Vector3(9, 3.4, 48), Vector3(8, 3.4, 43.5), Vector3(12.5, 3.2, 41.6), Vector3(24, 2.7, 42), Vector3(31, 2.7, 42)]],
	["o_tente", 3.5, 11.0, .26, 3.2, 24.0, false, [Vector3(44.6, 4.4, 17.5), Vector3(34.3, 4.4, 26.9), Vector3(40.3, 4.4, 21.1), Vector3(41, 7.2, 23), Vector3(64.8, 4.6, 39)]]]
var ses: Ses
var w: Dunya
var _p: Array[AudioStreamPlayer3D] = []
var _i := 0
var _t := 0.0
var _son := [] # her türün bir sonraki sesinin anı
var _sus := 0.0 # kuşlar bu ana kadar susar
var _bas := 0.0
var _d := [] # [çalar, ses]
func _init(s: Ses) -> void:
	ses = s; w = s.w; var i := AudioServer.get_bus_index("Ortam")
	if i < 0: AudioServer.add_bus(); i = AudioServer.bus_count - 1; AudioServer.set_bus_name(i, "Ortam"); AudioServer.set_bus_send(i, "Dunya")
	for q in 5: var p := AudioStreamPlayer3D.new(); p.bus = "Ortam"; p.max_db = 3; add_child(p); _p.append(p)
	for a in ara: _son.append(randf_range(0, a[2] * .6))
func _ready() -> void:
	for q in don: var p := ses.dongu(q[0], q[1], q[3], q[4]); if p: p.bus = "Ortam"; p.attenuation_filter_cutoff_hz = 9000; _d.append([p, q[2]])
	var h := Ses.al("o_hava")
	if h is AudioStreamWAV: h = h.duplicate(); h.loop_mode = AudioStreamWAV.LOOP_FORWARD; h.loop_end = int(h.get_length() * h.mix_rate); var p := AudioStreamPlayer.new(); p.bus = "Ortam"; p.stream = h; p.volume_db = -60; add_child(p); p.play(randf() * h.get_length()); _d.append([p, .25])
func urk(uzak: float) -> void: if uzak < 90: _sus = maxf(_sus, _t + randf_range(6, 11)) # silah ya da patlama
func _process(dt: float) -> void:
	_t += dt
	if _bas < 1: # ilk iki saniyede yavaşça açılır
		_bas = minf(1, _bas + dt / 2)
		for q in _d: q[0].volume_db = linear_to_db(maxf(.001, q[1] * _bas))
	if ses.dinleyen == null: return
	var k := ses.dinleyen.global_position
	for i in ara.size():
		if _t < _son[i]: continue
		var a: Array = ara[i]; _son[i] = _t + randf_range(a[1], a[2])
		if a[6] and _t < _sus: _son[i] = _sus + randf_range(0, a[2] * .5); continue
		var y: Vector3
		if a[7]:
			var L: Array = a[7].filter(func(v): return k.distance_to(v) < a[5])
			if L.is_empty(): continue
			y = L.pick_random()
		else: var f := randf() * TAU; y = k + Vector3(cos(f), 0, sin(f)) * randf_range(8, 34); y.y = randf_range(20, 28) # çatıların üstünden geçer
		_cal(a, y, k)
func _cal(a: Array, y: Vector3, k: Vector3) -> void:
	var s := Ses.al(a[0]); var d := k.distance_to(y); var kap := d > 3 and not w.gorur(k, y + (k - y).normalized() * .4)
	if s == null: return
	var p := _p[_i]; _i = (_i + 1) % _p.size(); p.stream = s; p.global_position = y; p.unit_size = a[4]; p.max_distance = a[5]; p.volume_db = linear_to_db(a[3] * randf_range(.7, 1.0) * (.75 if kap else 1.0)); p.attenuation_filter_cutoff_hz = 3200 if kap else 14000; p.attenuation_filter_db = -18; p.pitch_scale = randf_range(.95, 1.05); p.play()
