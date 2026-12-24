class_name Sesli
extends Node
# Sesli konuşma. V basılıyken mikrofon dinlenir: 16 kHz'e indirilir, örnek başına 4 bite sıkıştırılır (IMA ADPCM), 40 ms'lik paketlerle gider.
# Mikrofon yalnız konuşurken açılır; bırakıldıktan bir süre sonra bütünüyle kapanır.
signal paket(b: PackedByteArray)
const HZ := 16000
const PARCA := 640 # paketteki örnek sayısı
const BOY := 5 + PARCA / 2 # bayt
const ADIM: Array[int] = [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767]
const SIRA: Array[int] = [-1, -1, -1, -1, 2, 4, 6, 8]
var konusan := {} # no -> {son: son sesin anı, guc: 0..1}
var ben := 0
var basili := false
var mikrofon_yok := false
var _mik: AudioStreamPlayer
var _al: AudioEffectCapture
var _bek := PackedFloat32Array() # gönderilecek örnekler
var _poz := 0.0 # yeniden örneklemenin kesirli yeri
var _son := 0.0 # kaynağın son örneği
var _d := [0, 0] # sıkıştırıcının durumu
var _sira := 0
var _kaz := 3.0 # kazanç: kısık mikrofonu kendiliğinden açar
var _kuy := 0.0 # tuş bırakılınca kısa kuyruk
var _bos := 0.0
var _an := 0.0
var _hop := {} # no -> {p, s, bek, git}
func _init() -> void:
	if AudioServer.get_bus_index("Konusma") < 0: AudioServer.add_bus(); AudioServer.set_bus_name(AudioServer.bus_count - 1, "Konusma")
func _exit_tree() -> void: _kapat()
# ---- mikrofon ----
func bas(b: bool) -> void:
	if b == basili: return
	basili = b
	if b: _ac()
	else: _kuy = .15
func _ac() -> void:
	_bos = 0
	if _mik: return
	var i := AudioServer.get_bus_index("Mikrofon")
	if i < 0:
		AudioServer.add_bus(); i = AudioServer.bus_count - 1; AudioServer.set_bus_name(i, "Mikrofon"); AudioServer.set_bus_mute(i, true); var h := AudioEffectHighPassFilter.new(); h.cutoff_hz = 90; AudioServer.add_bus_effect(i, h); var l := AudioEffectLowPassFilter.new(); l.cutoff_hz = 7000; l.db = AudioEffectFilter.FILTER_24DB; AudioServer.add_bus_effect(i, l); var c := AudioEffectCapture.new(); c.buffer_length = .5; AudioServer.add_bus_effect(i, c)
	_al = AudioServer.get_bus_effect(i, 2); _al.clear_buffer(); _mik = AudioStreamPlayer.new(); _mik.stream = AudioStreamMicrophone.new(); _mik.bus = "Mikrofon"; add_child(_mik); _mik.play(); _son = 0; _poz = 0
func _kapat() -> void: if _mik: _mik.stop(); _mik.queue_free(); _mik = null; _al = null; _bek.clear()
func _dinle(dt: float) -> void:
	_kuy = maxf(0, _kuy - dt); var n := _al.get_frames_available(); var soz := basili or _kuy > 0
	if n: _bos = 0 if soz else _bos + dt; mikrofon_yok = false
	else: _bos += dt; if basili and _bos > 1.2: mikrofon_yok = true
	if _bos > 12 and not basili: _kapat(); return
	if n == 0: return
	var b := _al.get_buffer(n)
	if soz: ekle(_indir(b, AudioServer.get_mix_rate()))
	elif _bek: _bek.clear()
func _indir(b: PackedVector2Array, hz: float) -> PackedFloat32Array: # donanımın hızından 16 kHz'e
	var o := PackedFloat32Array(); var oran := hz / HZ; var n := b.size(); var p := _poz
	while p < n: var i := int(p); var a := b[i - 1].x if i else _son; o.append(lerpf(a, b[i].x, p - i)); p += oran
	_poz = p - n; _son = b[n - 1].x; return o
func ekle(x: PackedFloat32Array) -> void: # 16 kHz örnekler (denemede doğrudan buradan verilir)
	_bek.append_array(x)
	while _bek.size() >= PARCA: _gonder(_bek.slice(0, PARCA)); _bek = _bek.slice(PARCA)
func _gonder(x: PackedFloat32Array) -> void:
	var t := 0.0
	for v in x: t += v * v
	var g := sqrt(t / PARCA); if g > .004: _kaz = lerpf(_kaz, clampf(.13 / g, 1, 9), .06 if .13 / g > _kaz else .35)
	for i in PARCA: x[i] = clampf(x[i] * _kaz, -.98, .98)
	var b := PackedByteArray(); b.resize(5); b.encode_u16(0, _sira); b.encode_s16(2, _d[0]); b[4] = _d[1]; b.append_array(sikistir(x, _d)); _sira = (_sira + 1) & 65535; konusan[ben] = {"son": _an, "guc": minf(1, g * _kaz * 5)}; paket.emit(b)
# ---- IMA ADPCM ----
static func sikistir(x: PackedFloat32Array, d: Array) -> PackedByteArray:
	var o := PackedByteArray(); o.resize(x.size() / 2); var p: int = d[0]; var k: int = d[1]
	for i in x.size():
		var s := ADIM[k]; var e := s >> 3; var f := int(x[i] * 32767) - p; var q := 0
		if f < 0: q = 8; f = -f
		if f >= s: q |= 4; f -= s; e += s
		s >>= 1
		if f >= s: q |= 2; f -= s; e += s
		s >>= 1
		if f >= s: q |= 1; e += s
		p = clampi(p - e if q & 8 else p + e, -32768, 32767); k = clampi(k + SIRA[q & 7], 0, 88); o[i >> 1] = o[i >> 1] | q << 4 * (i & 1)
	d[0] = p; d[1] = k; return o
static func ac(b: PackedByteArray, bas_: int, p: int, k: int) -> PackedVector2Array:
	var o := PackedVector2Array(); o.resize((b.size() - bas_) * 2); k = clampi(k, 0, 88)
	for i in o.size():
		var q := b[bas_ + (i >> 1)] >> 4 * (i & 1) & 15; var s := ADIM[k]; var e := s >> 3
		if q & 4: e += s
		if q & 2: e += s >> 1
		if q & 1: e += s >> 2
		p = clampi(p - e if q & 8 else p + e, -32768, 32767); k = clampi(k + SIRA[q & 7], 0, 88); var v := p / 32768.0; o[i] = Vector2(v, v)
	return o
# ---- çalma ----
func cal(no: int, b: PackedByteArray) -> void:
	if b.size() != BOY: return
	var h: Dictionary = _hop.get(no, {})
	if h.is_empty():
		var s := AudioStreamGenerator.new(); s.mix_rate = HZ; s.buffer_length = .3; var p := AudioStreamPlayer.new(); p.stream = s; p.bus = "Konusma"; add_child(p); p.play(); h = {"p": p, "s": p.get_stream_playback(), "bek": PackedVector2Array(), "git": false, "kap": 0}; h.kap = h.s.get_frames_available(); _hop[no] = h
	var x := ac(b, 5, b.decode_s16(2), b[4]); var t := 0.0
	for i in range(0, x.size(), 4): t += x[i].x * x[i].x
	konusan[no] = {"son": _an, "guc": minf(1, sqrt(t / (x.size() / 4.0)) * 5)}; h.bek.append_array(x); if h.bek.size() > HZ * .6: h.bek = h.bek.slice(h.bek.size() - int(HZ * .2)) # geride kalırsa yetişir
func sus(no: int) -> void: # odadan çıktı
	if _hop.has(no): _hop[no].p.queue_free(); _hop.erase(no)
	konusan.erase(no)
func konusanlar() -> Array: return konusan.keys().filter(func(k): return _an - konusan[k].son < .3)
func _process(dt: float) -> void:
	_an += dt
	if _mik: _dinle(dt)
	for h in _hop.values():
		var dolu: int = h.kap - h.s.get_frames_available()
		if not h.git: if h.bek.size() >= HZ * .10: h.git = true # dalgalanmaya karşı biraz biriktirir
		if h.git:
			var n := mini(h.bek.size(), int(HZ * .12) - dolu)
			if n > 0: h.s.push_buffer(h.bek.slice(0, n)); h.bek = h.bek.slice(n)
			elif h.bek.is_empty() and dolu < HZ * .005: h.git = false
