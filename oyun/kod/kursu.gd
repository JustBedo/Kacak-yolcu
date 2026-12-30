class_name Kursu
extends Node3D
# Kadro sahnesi: takım yan yana durur, kamera ağır ağır geçer. Maçın ve yarının başında kendi takımın tanıtılır, maç bitince kazananlar taç kapının önüne çıkar.
# Kartları (adlar, başarılar) MacGosterge çizer
# yer: ortadakinin ayağı | bak: takımın baktığı yön (°) | kam: kameranın ilk ve son yeri (x: takımın sağına, y: yukarı, z: öne) | hedef: kameranın baktığı yükseklik
# isik: yalnız oyuncuları aydınlatan [ön, arka] ışığın gücü | dur: önem sırasıyla [yan, geri, dönüş (°), çömelme]
const YERLER := {
	"son": {"yer": Vector3(36.2, 1.8, 18.3), "bak": -78.0, "kam": [Vector3(-.9, 1.50, 6.3), Vector3(.5, 1.16, 5.3)], "fov": 38.0, "hedef": .98, "isik": [.5, .7], "dur": [[0.0, 0.0, 6.0, 0.0], [1.06, .50, -12.0, 0.0], [-1.06, .50, 15.0, 0.0], [1.98, .05, -10.0, 1.0], [-1.98, .05, 20.0, 1.0]]},
	"A": {"yer": Vector3(38.4, 0, 56.4), "bak": 180.0, "kam": [Vector3(1.9, 1.35, 4.6), Vector3(-1.3, 1.25, 4.2)], "fov": 42.0, "hedef": 1.05, "isik": [.5, .7], "dur": [[0.0, 0.0, 0.0, 0.0], [1.02, .42, -10.0, 0.0], [-1.02, .42, 12.0, 0.0], [2.0, .80, -18.0, 0.0], [-2.0, .80, 20.0, 0.0]]},
	"S": {"yer": Vector3(37.2, 1.8, 8.6), "bak": 0.0, "kam": [Vector3(1.9, 1.35, 4.6), Vector3(-1.3, 1.25, 4.2)], "fov": 42.0, "hedef": 1.05, "isik": [4.0, 2.6], "dur": [[0.0, 0.0, 0.0, 0.0], [1.02, .42, -10.0, 0.0], [-1.02, .42, 12.0, 0.0], [2.0, .80, -18.0, 0.0], [-2.0, .80, 20.0, 0.0]]}}
const TANIT := 5.0 # takım tanıtımı (sn); hakem ilk turun hazırlık süresini bu kadar uzatır
const SILAH := {"A": ["kurt", "kartal", "akrep", "kirpi", "kurt"], "S": ["pars", "kartal", "akrep", "kirpi", "pars"]} # tanıtımda elde görünenler
var oyn: Oyun
var ad := "son"
var L: Array # [{i, ad, tk, s, b, n, renk}]
var tk := "A"
var bas := 1.8 # sahnenin açılmasına kalan
var sure := 11.5 # sahnenin sonu
var kam := Camera3D.new()
var kisi: Array[Karakter] = []
var gecen := 0.0
var _y: Dictionary
var _t: Transform3D
var _gizli := []
var _acildi := false
var _isik: Array[Light3D] = []
func _init(o: Oyun, a: String, takim: String, l: Array) -> void:
	oyn = o; ad = a; tk = takim; L = l.slice(0, 5).filter(func(p): return Ayar.v.silah.has(p.s)); _y = YERLER[a]; _t = Transform3D(Basis(Vector3.UP, deg_to_rad(_y.bak)), _y.yer)
	if tanitim(): bas = 0; sure = TANIT
func tanitim() -> bool: return ad != "son"
static func tanit(o: Oyun, kp: Dictionary) -> Kursu: # kendi takımın: ortada sen, yanında arkadaşların
	var l := o.satir.values().filter(func(p): return p.tk == o.tk()); l.sort_custom(func(a, b): return a.id == o.ben or b.id != o.ben and (not a.bot and b.bot or a.bot == b.bot and a.id < b.id)); var r := []
	for i in mini(5, l.size()): r.append({"i": l[i].id, "ad": l[i].ad, "tk": l[i].tk, "s": SILAH[l[i].tk][i], "b": "", "n": "", "renk": l[i].renk, "kp": int(kp.get(l[i].id, {}).get(SILAH[l[i].tk][i], 0))})
	return Kursu.new(o, o.tk(), o.tk(), r)
func _ready() -> void:
	kam.fov = _y.fov; kam.near = .05; kam.far = 600; add_child(kam); _kamera(0.0)
	if int(Ayarlar.d.kalite) >= 2: var q := CameraAttributesPractical.new(); q.dof_blur_far_enabled = true; q.dof_blur_far_distance = 9; q.dof_blur_far_transition = 16; q.dof_blur_amount = .05; kam.attributes = q
	for q in [[_y.isik[0], Vector3(-2.4, 2.7, -4.4), Color(1, .93, .83)], [_y.isik[1], Vector3(2.8, 3.0, 3.2), Color(.80, .90, 1)]]:
		var o := OmniLight3D.new(); o.light_energy = q[0]; o.light_color = q[2]; o.omni_range = 11; o.omni_attenuation = .7; o.light_cull_mask = Efekt.KISI_K; o.light_specular = .7; o.light_size = .4; o.visible = false; add_child(o); o.position = _t * q[1]; _isik.append(o)
	for i in L.size():
		var k := Karakter.new(); k.visible = false; add_child(k); k.takim(L[i].tk, L[i].get("renk", 0)); k.sec(L[i].s, L[i].get("kp", 0)); k.position = _t * Vector3(_y.dur[i][0], 0, _y.dur[i][1]); k.kol.rahat = 1; k.kol.tasima = ["omuz", "yukari", "gogus", "omuz", "nisan"][i] if Ayar.durus(L[i].s) == "tufek" else "nisan" if Ayar.durus(L[i].s) == "bicak" else "tabanca"; kisi.append(k); _katman(k)
func _katman(n: Node) -> void:
	if n is VisualInstance3D: n.layers = Efekt.KISI_K
	for c in n.get_children(): _katman(c)
func _kamera(t: float) -> void:
	var u := clampf(t / (sure - bas), 0, 1.3); u = u if tanitim() else smoothstep(0, 1, u / 1.3); var p: Vector3 = _y.kam[0].lerp(_y.kam[1], u); kam.position = _t * Vector3(p.x, p.y, -p.z); kam.basis = Basis.looking_at(_t * Vector3(0, _y.hedef, 0) - kam.position)
func acik() -> bool: return gecen >= bas and not L.is_empty() # sahne görünüyor
func bitti() -> bool: return L.is_empty() or gecen > sure
func guncelle(dt: float) -> void:
	gecen += dt
	if not acik(): return
	if not _acildi: # oynayanlar gizlenir, sahne açılır
		_acildi = true
		if oyn: for o: Oteki in oyn.ot.values() + ([oyn.kendi] if oyn.kendi else []): o.visible = false; o.sakli = true; _gizli.append(o)
		if oyn: oyn.oy.elde.visible = false; oyn.ef.temizle(); oyn.bom.temizle()
		kam.make_current()
		for k in kisi: k.visible = true
		for o in _isik: o.visible = true
	_kamera(gecen - bas)
	for i in kisi.size(): var d: Array = _y.dur[i]; kisi[i].guncelle(dt, Vector3.ZERO, deg_to_rad(_y.bak + d[2]) + sin(gecen * .7 + i * 1.9) * .014, -.04 + sin(gecen * 1.3 + i * 2.3) * .012, d[3])
func kapat() -> void:
	if oyn and kam.current: oyn.oy.elde.visible = oyn.oy.canli and oyn.oy.durb == 0; oyn.goz_kam().make_current()
	hide()
	while is_inside_tree() and not _gizli.is_empty(): # oynayanlar ekran daha karanlıkken ikişer ikişer görünür: hepsi aynı karede açılınca oyun takılıyordu
		for i in mini(2, _gizli.size()): var o: Variant = _gizli.pop_back(); if is_instance_valid(o): o.sakli = false
		await get_tree().process_frame
	while is_inside_tree() and not kisi.is_empty(): # beş karakter aynı karede silinince oyun takılıyordu: sırayla silinir
		await get_tree().create_timer(.12).timeout
		if not kisi.is_empty(): (kisi.pop_back() as Node).queue_free()
	queue_free()
# ---- hakem tarafı: maç sonunda kim neyle anılır ----
# önce seyrek başarılar; [alan, en az, başlık, yazı]
const BASARI := [["bic", 1, "KARAMBİT USTASI", "%d bıçak"], ["cozk", 2, "BOMBA USTASI", "%d kurma ve çözme"], ["bom", 2, "BOMBACI", "el bombasıyla %d"], ["hs", 3, "KESKİN GÖZ", "%d kafadan"], ["yil", 2, "TUR AVCISI", "%d turun yıldızı"], ["a", 2, "TAKIM OYUNCUSU", "%d asist"], ["k", 1, "EN ÇOK ÖLDÜREN", "%d öldürme"], ["has", 1, "YIPRATAN", "%d hasar"]]
static func sec(H: Array, kaz: String) -> Array: # H: bütün Mac.Kisi'ler
	var al := func(p: Mac.Kisi, k: String) -> int: return p.k if k == "k" else p.a if k == "a" else int(p.ist.get(k, 0))
	var T := H.filter(func(p): return p.tk == kaz); T.sort_custom(func(x, y): return x.puan > y.puan or x.puan == y.puan and x.k > y.k); T = T.slice(0, 5); var R := {}
	if T: R[T[0].id] = ["MAÇIN YILDIZI", "%d öldürme, %d puan" % [T[0].k, T[0].puan]]
	for q in BASARI: # alanın en iyisi kürsüdeyse ve daha anılmadıysa onun olur
		var en: Mac.Kisi = null
		for p in T: if not R.has(p.id) and al.call(p, q[0]) >= q[1] and (en == null or al.call(p, q[0]) > al.call(en, q[0])): en = p
		if en and H.all(func(p): return R.has(p.id) or al.call(p, q[0]) <= al.call(en, q[0])): R[en.id] = [q[2], q[3] % al.call(en, q[0])]
	return T.map(func(p): var s: Dictionary = p.ist.get("sil", {}); var w := s.keys(); w.sort_custom(func(a, b): return s[a] > s[b]); var b: Array = R.get(p.id, ["", "%d öldürme, %d asist" % [p.k, p.a]]); return {"i": p.id, "ad": p.ad, "tk": p.tk, "s": w[0] if w else "serce" if p.tk == "A" else "kumru", "b": b[0], "n": b[1], "renk": p.renk, "kp": p.kap.get(w[0] if w else "serce" if p.tk == "A" else "kumru", 0)})
