class_name Ayar
# Oyunun bütün sayıları (veri/ayar.json) ve ortak hesaplar
const U := .0254 # 1 birim = 1 inç
const HIZ := 250 * U
static var _v: Dictionary
static var v: Dictionary:
	get:
		if _v.is_empty(): _v = JSON.parse_string(FileAccess.get_file_as_string("res://veri/ayar.json"))
		return _v
static func silah(ad: String) -> Dictionary: return v.silah[ad]
# silahın çizim adı: modeli henüz yapılmamış silah, türünün hazır silahıyla görünür
const MODEL := {"bicak": "karambit"}
const YEDEK := {"tabanca": "serce", "c4": "c4"}
static var _model := {}
static func model(ad: String) -> String:
	if not _model.has(ad): var m: String = MODEL.get(ad, ad); _model[ad] = m if FileAccess.file_exists("res://veri/s_%s.json" % m) else YEDEK.get(v.silah.get(ad, {}).get("tur", ""), "kurt")
	return _model[ad]
# başkalarının gördüğü duruş kümesi (varlik/k_tp_<küme>_*)
const DURUS := {"tabanca": "tabanca", "bicak": "bicak", "c4": "c4", "coz": "c4", "el": "bicak"}
static func durus(ad: String) -> String: return DURUS.get(v.silah.get(ad, {}).get("tur", ""), "tufek")
static var _bil := {}
static func bilgi(m: String) -> Dictionary: # parçaları, noktaları, tutuşu
	if not _bil.has(m): _bil[m] = JSON.parse_string(FileAccess.get_file_as_string("res://veri/s_%s.json" % m))
	return _bil[m]
# nişangâh çizilir mi: keskin nişancı tüfeğinde hiç, dürbünlü tüfekte dürbüne bakmıyorken
static func nisanli(s: Dictionary, durb: int) -> bool: return not s.has("durbun") or s.has("tufD") and durb == 0
# uzaklığa göre hasar
static func menzil_hasar(s: Dictionary, m: float) -> float: return s.hasar * pow(s.get("mz", 1.0), m / (500 * U))
# zırh hesabı: [can kaybı, zırh kaybı]
static func zirhla(h: float, oran: float, zirh: float, korunur: bool) -> Array:
	if not korunur or zirh <= 0: return [roundi(h), 0]
	var c := h * oran; var z := (h - c) * .5
	if z > zirh: z = zirh; c = h - z * 2
	return [roundi(c), ceili(z)]
# atış sapması (radyan): hizO = hız / silahın azami hızı, isi = üst üste atışın eklediği sapma
static func sapma(s: Dictionary, cuk: float, yer: bool, hizO: float, durb: bool, isi: float) -> float:
	if not s.has("sap"): return 0.0
	var a: Array = s.sap; var egik := cuk > .5; var q: float = (s.sapD[1] if egik else s.sapD[0]) if durb and s.has("sapD") else (a[1] if egik else a[0])
	if not yer: q += a[3]
	else:
		var k := clampf((hizO - .34) / .61, 0, 1)
		if k > 0: q += a[2] * pow(k, .25) * (.5 if egik else 1.0)
	return maxf(1, q + isi) / 1000
