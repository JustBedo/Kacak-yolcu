class_name Kaplama
# Silah kaplamaları: kendi çizdiğimiz desenler (atolye/kaplama.py). Seçim tek sayıdır: kaplama, desenin yeri (0-99) ve aşınma (0-100); 0 fabrika çıkışı
# kare: tüfekte bir desen karesinin boyu (m); pu ve me: desenin alfa 0 ve 1 yerlerinde pürüz ve metallik; metal: yalnız metal gövde boyanır
const L := [
	{"ad": "Fabrika", "yaz": "Atölyeden çıktığı gibi"},
	{"ad": "İznik", "d": "cini", "kare": .108, "pu": [.24, .26], "me": [0, .55], "yaz": "Sekiz köşeli yıldız çiniler, araları altın"},
	{"ad": "Kilim", "d": "kilim", "kare": .138, "pu": [.94, .94], "me": [0, 0], "yaz": "Kök boyalı dokuma, göz ve koçboynuzu motifi"},
	{"ad": "Ebru", "d": "ebru", "kare": .25, "pu": [.27, .27], "me": [0, 0], "yaz": "Teknede çekilmiş gelgit, üstü cilalı"},
	{"ad": "Şam çeliği", "d": "sam", "kare": .20, "pu": [.44, .22], "me": [1, 1], "metal": true, "yaz": "Kat kat dövülmüş, asitle açılmış çelik"},
	{"ad": "Rumi altın", "d": "altin", "kare": .118, "pu": [.46, .20], "me": [1, 1], "metal": true, "yaz": "Altın üstüne kabartma kıvrım dal"},
	{"ad": "Köz", "d": "koz", "kare": .21, "pu": [.80, .55], "me": [0, 0], "isi": 2.6, "yaz": "Kabuğun çatlaklarından ateş sızar"},
	{"ad": "Bozkır", "d": "bozkir", "kare": .17, "pu": [.66, .66], "me": [0, 0], "yaz": "Toprak ve ot renginde örtünme deseni"},
	{"ad": "Ayaz", "d": "ayaz", "kare": .145, "pu": [.32, .14], "me": [.05, .45], "yaz": "Donmuş göl, kırağı ve çatlaklar"},
	{"ad": "Gün batımı", "d": "gunbatimi", "kare": 0, "pu": [.24, .24], "me": [1, 1], "metal": true, "yaz": "Boydan boya sarıdan laciverte anodize metal"},
]
const BOY := {"kartal": 1.15, "akrep": .92, "ari": .95, "esek": .88, "fil": 1.15, "atmaca": 1.05, "kumru": .74, "serce": .74, "sahin": .78, "karambit": .60} # küçük silahta desen de küçülür
const TAM := ["kartal", "atmaca"] # metal gövdesi küçük: metal kaplamalar bütün silahı kaplar
static var _d := {}
static func kod(no: int, des := 0, asi := 12) -> int: return no * 10201 + posmod(des, 100) * 101 + clampi(asi, 0, 100) if no > 0 and no < L.size() else 0
static func coz(k: int) -> Array: return [k / 10201, k / 101 % 101, k % 101] if k > 0 else [0, 0, 12]
static func duzelt(x: Variant) -> int: # ağdan ya da kayıttan gelen
	if not (x is int or x is float and is_finite(x)): return 0
	var k := int(x); return 0 if k < 10201 or k >= L.size() * 10201 else kod(k / 10201, k / 101 % 101, k % 101)
static func duzelt_hepsi(d: Variant) -> Dictionary: # {silah: kod}
	var r := {}
	if d is Dictionary: for a in silahlar(): var k := duzelt(d.get(a)); if k: r[a] = k
	return r
static var _b := {}
static func bilgi(model: String) -> Dictionary: # boyanan gruplar ve boyanın namlu boyunca aralığı
	if not _b.has(model): _b[model] = Ayar.bilgi(model).get("kap", {})
	return _b[model]
static var _sil: Array = []
static func silahlar() -> Array: # boyanabilenler, satın alma sırasıyla; bıçak en sonda
	if _sil.is_empty(): _sil = Ayar.v.sira.filter(func(a): return Ayar.model(a) == a and bilgi(a)) + ["bicak"]
	return _sil
static func rastgele() -> Dictionary: # botların seçimi
	var r := {}
	for a in silahlar(): if randf() < .6: r[a] = kod(randi_range(1, L.size() - 1), randi() % 100, int(pow(randf(), 1.6) * 70))
	return r
static func boyali(model: String, grup: String) -> bool: return bilgi(model).get("g", {}).has(grup)
static func ver(o: MeshInstance3D, model: String, k: int, el := false) -> void:
	if k <= 0 or not boyali(model, o.name): Malzeme.ver(o, el); return
	o.gi_mode = GeometryInstance3D.GI_MODE_DYNAMIC
	for i in o.mesh.get_surface_count(): o.set_surface_override_material(i, mal(model, k, el))
static func mal(model: String, k: int, el: bool) -> ShaderMaterial: # aynı kaplamayı taşıyan silahlar malzemeyi paylaşır
	var an := "%s|%d|%d" % [model, k, int(el)]
	if not _d.has(an): _d[an] = yeni(model, el); ayarla(_d[an], model, k)
	return _d[an]
static func yeni(model: String, el: bool) -> ShaderMaterial:
	var m := ShaderMaterial.new(); m.shader = load("res://golge/kaplamael.gdshader" if el else "res://golge/kaplama.gdshader"); m.set_shader_parameter("benek", Malzeme.doku("benek"))
	for t in ["renk", "orm", "nor", "kap"]: m.set_shader_parameter(t, Malzeme.doku("w_%s_%s" % [model, t]))
	return m
static func ayarla(m: ShaderMaterial, model: String, k: int) -> void:
	var c := coz(k); var q: Dictionary = L[c[0]]; var b := bilgi(model); var metal: bool = q.get("metal", false) and not model in TAM
	m.set_shader_parameter("desen", Malzeme.doku("k_" + q.d)); m.set_shader_parameter("bolge", Vector2(1, 0 if metal else 1)); m.set_shader_parameter("asinma", c[2] / 100.0)
	m.set_shader_parameter("puruz", Vector2(q.pu[0], q.pu[1])); m.set_shader_parameter("metal", Vector2(q.me[0], q.me[1])); m.set_shader_parameter("isima", q.get("isi", 0.0))
	if q.kare > 0: m.set_shader_parameter("olcek", 1.0 / (q.kare * BOY.get(model, 1.0))); m.set_shader_parameter("boy", Vector2.ZERO); var r := RandomNumberGenerator.new(); r.seed = c[1] * 7919; m.set_shader_parameter("kayma", Vector3(r.randf(), r.randf(), r.randf()) if c[1] else Vector3.ZERO)
	else: var z: Array = b.m if metal else b.t; m.set_shader_parameter("boy", Vector2(z[1], z[0])); m.set_shader_parameter("kayma", Vector3((c[1] - 50) / 160.0 if c[1] else 0.0, 0, 0))
