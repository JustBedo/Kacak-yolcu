class_name Denet
# Konuktan gelen mesajların denetimi: yalnız bilinen türler, beklenen türde ve sınırda değerler geçer; gerisi atılır, fazladan anahtarlar silinir
const BEK := {"at": {"s": TYPE_STRING, "o": TYPE_VECTOR3, "iz": TYPE_PACKED_BYTE_ARRAY, "vur": TYPE_ARRAY}, "bic": {"agir": TYPE_BOOL, "h": TYPE_INT}, "sat": {"s": TYPE_STRING}, "iade": {"s": TYPE_STRING}, "brk": {"s": TYPE_STRING},
	"al": {"id": TYPE_INT}, "el": {"tip": TYPE_STRING, "o": TYPE_VECTOR3, "v": TYPE_VECTOR3}, "dus": {"h": TYPE_FLOAT}, "isa": {"y": TYPE_VECTOR3, "k": TYPE_INT}, "tls": {"k": TYPE_INT}, "soh": {"x": TYPE_STRING, "tk": TYPE_BOOL}, "tk": {"tk": TYPE_STRING}, "kap": {"kap": TYPE_DICTIONARY}}
static func konuktan(m: Dictionary) -> Dictionary:
	var B: Variant = BEK.get(m.get("t"))
	if B == null: return {}
	var o := {"t": m.t}
	for k in B:
		var x: Variant = m.get(k)
		if B[k] == TYPE_FLOAT and typeof(x) == TYPE_INT: x = float(x)
		if typeof(x) != B[k] or x is Vector3 and not yer(x) or x is float and not is_finite(x): return {}
		o[k] = x.left(140) if x is String else x
	match m.t:
		"at": return o if _izler(o) and _vurus(o) else {}
		"tk": return o if o.tk in ["A", "S"] else {}
		"kap": o.kap = Kaplama.duzelt_hepsi(o.kap); return o
		"soh": o.x = temiz(o.x); return o if o.x else {}
	return o
static func yer(v: Vector3) -> bool: return v.is_finite() and v.length_squared() < 1e6
static func temiz(x: String) -> String: return x.strip_edges().strip_escapes().left(120)
static func _izler(o: Dictionary) -> bool: # her mermi: [{p, n, m, k[, b]}]
	var L: Variant = Paket.iz_oku(o.iz)
	if L == null: return false
	o.iz = L; return true
static func _vurus(o: Dictionary) -> bool: # [[kim, bölge, uzaklık, güç, adet]]
	if o.vur.size() > 12: return false
	for q in o.vur:
		if not q is Array or q.size() != 5 or not q[0] is int or not q[1] is int or not (q[2] is float or q[2] is int) or not (q[3] is float or q[3] is int) or not q[4] is int: return false
		if q[1] < 0 or q[1] > 3 or not is_finite(q[2]) or q[2] < 0 or not is_finite(q[3]) or q[3] < 0 or q[4] < 1: return false
	return true
