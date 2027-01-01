class_name Elde
extends Node3D
# Birinci şahıs: kollar + silah. Hazır hareketler (varlik/k_fp_*) üstüne yaylı geri tepme, sallanma ve gecikme biner.
# Bu düğüm kameranın çocuğudur; dar görüş açısı malzemede verilir, böylece dünya açısı değişse de silah bozulmaz
signal olay(ad: String)
const ACI := 54.0 # silahın görüş açısı (dikey)
const KLIP := ["dur", "ates", "cek", "doldur", "doldurbos", "incele", "vur1", "vur2", "agir", "kur", "dolbas", "dolbir", "dolson", "dolsonbos", "pim", "hazir", "at", "altat", "elle", "cekelle"]
const KESILEN := ["cek", "incele"] # yarıda kalırsa sesi de susar
var isk: Skeleton3D
var kol: MeshInstance3D
var silah: Node3D
var oyn: AnimationPlayer
var kit := AnimationLibrary.new()
var ad := "" # modelin adı
var kap := 0 # kaplaması
var bilgi: Dictionary
var parca := {}
var yuz: BombaYuz # bombanın göstergesi
var fitil: Alaz # molotofun yanan bezi
var bos := false # şarjör boş: tabancanın sürgüsü geride kalır
var _kilit := 0.0 # sürgünün geride durduğu yer (m)
var _geri := 0.0
var _fisek := 0.0 # boş şarjör değişirken yenisinin göründüğü an
var _tek := 0 # tek tek doldurulan silahta sıradaki fişekler
var _bosdu := false
var _olaylar: Array = []
var _hareket := ""
var _t0 := 0.0
# yaylar
var ty := Yay.new(900, 38) # geri tepme, yer (m): itme 1 m/sn -> tepe 16 mm, 38 ms'de
var ta := Yay.new(620, 26) # geri tepme, açı (radyan): itme 1 -> tepe 1,23 derece, 48 ms'de
var bir := Vector2.ZERO # seri atışta silahın mermilerle birlikte yükselmesi
var gec := Vector2.ZERO # fare gecikmesi
var boz := 0.0
var zaman := 0.0
var inis := Yay.new(130, 15)
var gor := 1.0

class Yay:
	var x := Vector3.ZERO
	var v := Vector3.ZERO
	var k: float
	var c: float
	func _init(k_: float, c_: float) -> void: k = k_; c = c_
	func it(d: Vector3) -> void: v += d
	func adim(dt: float) -> Vector3:
		var n := ceili(dt / .004); var h := dt / maxi(n, 1)
		for i in n: v += (-k * x - c * v) * h; x += v * h
		return x

func _init() -> void:
	isk = (Depo.al("res://varlik/iskelet.scn") as PackedScene).instantiate(); isk.name = "Iskelet"; add_child(isk)
	kol = MeshInstance3D.new(); kol.skin = Depo.al("res://varlik/deri.res"); kol.extra_cull_margin = 4; kol.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; isk.add_child(kol); kol.skeleton = NodePath("..")
	silah = Node3D.new(); silah.name = "silah"; add_child(silah); oyn = AnimationPlayer.new(); add_child(oyn); oyn.add_animation_library("", kit); oyn.animation_finished.connect(_bitti); oyn.mixer_applied.connect(_surgu)
func takim(tk: String) -> void:
	kol.mesh = Depo.al("res://varlik/fp_%s.res" % ("savunan" if tk == "S" else "saldiran")); Malzeme.ver(kol, true)
func kapla(kp: int) -> void: # aynı silahın kaplaması değişir
	kap = kp
	for g in parca: Kaplama.ver(parca[g], ad, kp, true)
func sec(yeni: String, kp := 0) -> void:
	yeni = Ayar.model(yeni)
	if ad == yeni and kap != kp: kapla(kp)
	kap = kp
	if ad != yeni:
		ad = yeni; bilgi = Ayar.bilgi(ad)
		if yuz: silah.remove_child(yuz); yuz.queue_free(); yuz = null
		if fitil: silah.remove_child(fitil); fitil.queue_free(); fitil = null
		for c in parca.values(): silah.remove_child(c); c.queue_free()
		parca.clear()
		for g in bilgi.gruplar:
			var o := MeshInstance3D.new(); o.name = g; o.mesh = Depo.orgu(ad, g); o.extra_cull_margin = 2; o.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF; silah.add_child(o); Kaplama.ver(o, ad, kap, true); parca[g] = o
		for k in kit.get_animation_list(): kit.remove_animation(k)
		for k in KLIP:
			var h: Animation = Depo.al("res://varlik/k_fp_%s_%s.res" % [ad, k]); if h: kit.add_animation(k, h)
		_kilit = 0
		if kit.has_animation("doldurbos"): var a := kit.get_animation("doldurbos"); var t := a.find_track("silah/mekanizma", Animation.TYPE_POSITION_3D); _kilit = a.position_track_interpolate(t, 0).z if t >= 0 else 0.0
		if ad == "c4": yuz = BombaYuz.new(bilgi.nokta, parca.led, true); silah.add_child(yuz)
		if bilgi.nokta.has("fitil"): fitil = Alaz.new(bilgi.nokta, true); silah.add_child(fitil)
	if fitil: fitil.sondur()
	oyna("cek")
# bomba çözerken: çantası olan yan keskiyle, olmayan eliyle
func cozme(kitli: bool) -> void:
	sec("pense"); _tel()
	for a in ["govde", "cene"]: parca[a].visible = kitli
	if not kitli: oyna("cekelle")
func _tel() -> void: # her seferinde başka renk kablo
	var r := randi() % 3
	for i in 3: parca["tela%d" % i].visible = i == r; parca["telb%d" % i].visible = i == r
func oyna(k: String, gecis := .06, hiz := 1.0) -> void:
	if not kit.has_animation(k): return
	if _hareket in KESILEN and oyn.is_playing(): olay.emit("k_sus")
	oyn.stop(true); oyn.play(k, gecis, hiz); _hareket = k; _olaylar = kit.get_animation(k).get_meta("olay", []).duplicate(); _t0 = 0; _geri = 0; _fisek = 0
	if k == "doldurbos" and parca.has("fisek"):
		for o in _olaylar: if o[1] == "cikar" or o[1] == "tak": _fisek += float(o[0]) / 2 # eskisi gözden çıkmış, yenisi gelmemişken
	if parca.has("fisek"): parca.fisek.visible = _fisek <= 0
func _bitti(k: StringName) -> void:
	match String(k):
		"dur", "kur", "hazir", "at", "altat": pass # kurulan bomba yerde, atan el havada kalır
		"pim": oyna("hazir", .05)
		"cekelle": oyna("elle", .05)
		"dolbas", "dolbir":
			if k == &"dolbir": _tek -= 1
			oyna("dolbir" if _tek > 0 else "dolsonbos" if _bosdu else "dolson", 0)
		_: oyna("dur", .12)
# fişekleri tek tek yükleme: hazırlan, n kez yükle, tutuşa dön (silah boştuysa bir kez pompala). Her fişekte "fisek" olayı gelir
func tek(n: int, bosdu: bool) -> void: _tek = n; _bosdu = bosdu; oyna("dolbas", .10)
func tek_yeter() -> void: _tek = mini(_tek, 1)
var dolduruyor: bool:
	get: return _hareket.begins_with("dol")
# boş şarjörde sürgü son atıştan sonra geride kalır
func _surgu() -> void:
	if not bos or _kilit <= 0 or _hareket == "doldurbos": return
	var p: Node3D = parca.mekanizma; _geri = maxf(_geri, _kilit if _hareket != "ates" or oyn.current_animation_position > .05 else p.position.z); p.position.z = _geri
# elde bakılan silahı incele; ateş, doldurma ve silah değiştirme anında keser
func incele() -> void:
	if _hareket == "dur" or _hareket == "incele": oyna("incele", .10)
func carpti(agir: bool) -> void: # bıçak bir şeye değdi
	var g := 1.5 if agir else 1.0; ty.it(Vector3(-.12, -.05, .22) * g); ta.it(Vector3(-.25, .35, .5) * g)
func ates(s: Dictionary) -> void:
	if not _hareket.begins_with("doldur"): oyna("ates", .0)
	var g: float = {"tabanca": 1.0 + .35 * s.get("itme", 1.0), "pompali": 1.3, "nisanci": 1.2, "agir": .9, "smg": .8}.get(s.tur, 1.0); var r := randf_range(-1, 1); var r2 := randf_range(-1, 1)
	ty.it(Vector3(r * .14, .10 + .06 * r2, .62 + .10 * r2) * g); ta.it(Vector3(.62 + .20 * r2, r * -.30, -.25 - r * .85) * g)
# d: hiz (0-1), yer, fz (atılan adım sayısı, kesirli), dx/dy (bu karedeki bakış farkı, radyan), cuk, inis, pun (mermilerin kaydığı açı, derece)
func guncelle(dt: float, d: Dictionary) -> void:
	zaman += dt; boz = lerpf(boz, d.hiz if d.yer else 0.0, 1 - exp(-dt * 9))
	var hed := Vector2(clampf(d.dx, -.12, .12), clampf(d.dy, -.12, .12)) / maxf(dt, .001) * .0075; gec = gec.lerp(hed.limit_length(.075), 1 - exp(-dt * 11))
	if d.inis > 0: inis.it(Vector3(0, -.055 * minf(d.inis, 9), 0))
	bir = bir.lerp(d.get("pun", Vector2.ZERO), 1 - exp(-dt * 22))
	var i := inis.adim(dt); var p := ty.adim(dt); var a := ta.adim(dt)
	# koşu: silah basan ayağın tarafına kayar, gövdenin en alçak anında en alttadır (çift adım sol, tek adım sağ ayak); hızlandıkça biraz iner ve geri çekilir
	var f: float = d.get("fz", 0.0) * PI - .94; var c1 := cos(f) * boz; var c2 := cos(f * 2) * boz; var s2 := sin(f * 2) * boz
	var y: Vector3 = Vector3(-c1 * .0090, -c2 * .0036 - boz * .0045, boz * .0030 + s2 * .0012) + Vector3(-gec.x * .16, gec.y * .13, 0) + p + i * .06 + Vector3(0, -.006, .008) * d.cuk
	var r: Vector3 = Vector3(gec.y * .55 + s2 * .0045, -gec.x * .62 - c1 * .0080, gec.x * .85 + c1 * .0125) + a + Vector3(i.y * .30, 0, 0) + Vector3(bir.y, -bir.x, bir.x * .35) * .0065
	if not d.yer: r.x += .012; y.y += .004
	# silahın kabzası çevresinde döndür
	var m := Vector3(.10, -.13, -.24); var b := Basis.from_euler(r); transform = Transform3D(b, y + m - b * m)
	if parca.has("kapak") and not dolduruyor: parca.fisek.visible = not bos # şeritli silahta mermi bitince şerit de biter
	if oyn.is_playing():
		var t1 := oyn.current_animation_position
		if t1 < _t0 - .3: _olaylar = kit.get_animation(_hareket).get_meta("olay", []).duplicate() # dönen hareket başa geldi
		_t0 = t1
		while _olaylar.size() and _t0 >= float(_olaylar[0][0]):
			var o: String = _olaylar[0][1]; _olaylar.remove_at(0); olay.emit(o)
			if yuz: yuz.olay(o)
			if o == "tel": _tel()
			if fitil:
				if o == "cakmak": fitil.cakmak(true)
				elif o == "yak": fitil.yak()
				elif o == "firlat": fitil.sondur()
		if _fisek > 0 and _t0 >= _fisek: _fisek = 0; parca.fisek.visible = true
func sure(k: String) -> float: return kit.get_animation(k).length if kit.has_animation(k) else 0.0
func an(k: String, o: String) -> float: # hareketin içindeki bir olayın anı
	for q in (kit.get_animation(k).get_meta("olay", []) if kit.has_animation(k) else []): if q[1] == o: return float(q[0])
	return 0.0
func nokta(k: String) -> Vector3:
	var q: Array = bilgi.nokta[k]; return silah.global_transform * Vector3(q[0], q[1], q[2])
