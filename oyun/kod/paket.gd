class_name Paket
# Konum paketleri: oyuncu başına 21 bayt. Yer 4 mm, açı 0,006 derece duyarlıkla gider
static var _sil := []
static func silahlar() -> Array:
	if _sil.is_empty(): _sil = Ayar.v.silah.keys(); for a in ["bicak", "c4"]: if not a in _sil: _sil.append(a); _sil.sort()
	return _sil
static func _yaz(o: StreamPeerBuffer, q: Dictionary) -> void:
	var y: Vector3 = q.y; var h: Vector3 = q.h; var bay := int(q.yerde) | int(q.kul) << 1 | int(q.get("dol", false)) << 2 | int(q.get("bos", false)) << 3 | int(q.get("egik", false)) << 4 | clampi(q.get("durb", 0), 0, 3) << 5
	for k in 3: o.put_16(clampi(roundi(y[k] * 250), -32767, 32767))
	for k in 3: o.put_16(clampi(roundi(h[k] * 1000), -32767, 32767))
	o.put_u16(roundi(fposmod(q.yaw, TAU) / TAU * 65536) & 65535); o.put_16(clampi(roundi(q.pitch * 10000), -32767, 32767)); o.put_u8(clampi(roundi(q.cuk * 255), 0, 255)); o.put_u8(bay); o.put_u8(silahlar().find(q.sil) & 255); o.put_u8(clampi(q.get("eld", 0), 0, 3))
static func _oku(o: StreamPeerBuffer) -> Dictionary:
	var y := Vector3(o.get_16(), o.get_16(), o.get_16()) / 250.0; var h := Vector3(o.get_16(), o.get_16(), o.get_16()) / 1000.0; var yaw := wrapf(o.get_u16() / 65536.0 * TAU, -PI, PI); var pitch := clampf(o.get_16() / 10000.0, -1.56, 1.56); var cuk := o.get_u8() / 255.0; var b := o.get_u8(); var s := o.get_u8(); var L := silahlar()
	return {"y": y, "h": h, "yaw": yaw, "pitch": pitch, "cuk": cuk, "yerde": b & 1 != 0, "kul": b & 2 != 0, "dol": b & 4 != 0, "bos": b & 8 != 0, "egik": b & 16 != 0, "durb": b >> 5 & 3, "sil": L[s] if s < L.size() else "bicak", "eld": o.get_u8() & 3}
# sahipten: bütün yaşayanlar. L: [[no, t, durum]]
static func anlik(t: float, L: Array) -> PackedByteArray:
	var o := StreamPeerBuffer.new(); o.put_u32(int(t * 1000)); o.put_u8(L.size())
	for q in L: o.put_u8(q[0]); o.put_u16(clampi(roundi((t - q[1]) * 1000), 0, 65535)); _yaz(o, q[2])
	return o.data_array
static func anlik_oku(b: PackedByteArray) -> Array: # [t, [[no, durum]]]
	if b.size() < 5: return []
	var o := StreamPeerBuffer.new(); o.data_array = b; var t := o.get_u32() / 1000.0; var n := o.get_u8(); var L := []
	if b.size() != 5 + n * 23: return []
	for i in n: var no := o.get_u8(); var y := o.get_u16() / 1000.0; var q := _oku(o); q.t = t - y; L.append([no, q])
	return [t, L]
# mermi izleri: vuruş başına 17 bayt
static func iz_yaz(L: Array) -> PackedByteArray:
	var o := StreamPeerBuffer.new(); var M := Dunya.MAL.keys(); o.put_u8(L.size())
	for iz in L:
		o.put_u8(iz.size())
		for q in iz:
			for k in 3: o.put_float(q.p[k])
			for k in 3: o.put_8(roundi(q.n[k] * 127))
			o.put_u8(M.find(q.m) & 255); o.put_u8(q.k | int(q.get("b", 15)) << 4)
	return o.data_array
static func iz_oku(b: PackedByteArray) -> Variant: # bozuksa null
	if b.is_empty() or b[0] > 12: return null
	var o := StreamPeerBuffer.new(); o.data_array = b; var M := Dunya.MAL.keys(); var L := []
	for i in o.get_u8():
		if o.get_available_bytes() < 1: return null
		var n := o.get_u8(); var iz := []
		if n > 12 or o.get_available_bytes() < n * 17: return null
		for j in n:
			var p := Vector3(o.get_float(), o.get_float(), o.get_float()); var y := Vector3(o.get_8(), o.get_8(), o.get_8()); var m := o.get_u8(); var a := o.get_u8()
			if not Denet.yer(p) or y == Vector3.ZERO or m != 255 and m >= M.size() or a & 15 > 2: return null
			var q := {"p": p, "n": y.normalized(), "m": M[m] if m < 255 else "", "k": a & 15}
			if a >> 4 < 15: q.b = mini(a >> 4, 3)
			elif q.k == 1: return null
			iz.append(q)
		L.append(iz)
	return L
# konuktan: kendi durumu
static func kendim(t: float, s: Dictionary) -> PackedByteArray:
	var o := StreamPeerBuffer.new(); o.put_u32(int(t * 1000)); o.put_u8(s.dn); o.put_u8(clampi(s.get("m", 255), 0, 255)); o.put_u16(clampi(s.get("yed", 65535), 0, 65535)); _yaz(o, s); return o.data_array
static func kendim_oku(b: PackedByteArray) -> Dictionary:
	if b.size() != 28: return {}
	var o := StreamPeerBuffer.new(); o.data_array = b; var t := o.get_u32() / 1000.0; var dn := o.get_u8(); var m := o.get_u8(); var y := o.get_u16(); var q := _oku(o); q.t = t; q.dn = dn
	if m < 255: q.m = m; q.yed = y
	return q
