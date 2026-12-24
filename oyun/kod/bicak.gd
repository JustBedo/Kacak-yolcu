class_name Bicak
# Bıçak: menzil, süre ve hasar. Diziler [hızlı, ağır] sırasında
const MENZIL := [1.75, 1.45]
const ARA := [.48, 1.02]
const AN := [.115, .285] # tıklamadan bıçağın değdiği ana kadar
const HASAR := [[40.0, 90.0], [65.0, 180.0]] # [önden, arkadan]
const ACIK := [0.0, .12, .24] # önce tam bakılan yer, sonra çevresi (radyan)
const SES := {"tas": "k_tas", "metal": "k_metal", "ahsap": "k_ahsap", "cam": "c_cam", "kum": "c_kum", "su": "c_su"}
# Önündeki insan, yoksa duvar, o da yoksa boş: {kim, ark, p, n, m}
static func vur(w: Dunya, hedef: Array, o: Vector3, yaw: float, pitch: float, agir: bool) -> Dictionary:
	var mx: float = MENZIL[int(agir)]; var duvar := {}
	for h: float in ACIK:
		var en := {}; var enu := INF
		for i in (1 if h == 0 else 8):
			var a := TAU * i / 8; var d := Isabet.bakis(yaw + cos(a) * h / maxf(.3, cos(pitch)), clampf(pitch + sin(a) * h, -1.55, 1.55)); var q := w.isin(o, o + d * mx); var u := o.distance_to(q.position) if q else mx
			for k in hedef:
				var r := Isabet.oyuncu(o, d, k, u)
				if r and r[0] < enu: enu = r[0]; en = {"kim": k.id, "ark": arkadan(k.yaw, yaw), "p": o + d * r[0], "n": -d, "m": ""}
			if q and duvar.is_empty(): duvar = {"kim": null, "ark": false, "p": q.position, "n": q.normal, "m": Dunya.malzeme(q)}
		if en: return en
	return duvar
static func arkadan(kurban: float, vuran: float) -> bool: return cos(kurban - vuran) > .5
static func hasar(agir: bool, ark: bool) -> float: return HASAR[int(agir)][int(ark)]
