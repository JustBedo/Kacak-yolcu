class_name Oyuncu
extends Node3D
# Yerel oyuncu: bakış, hareket, silah kullanma ve kamera. Maç kurallarını bilmez, olanları sinyalle bildirir
signal atti(b: Dictionary) # s: silah, o: göz, iz, vur
signal kesti(b: Dictionary) # bıçak değdi: agir, kim, ark, p, n, m
signal ses(ad: String, guc: float)
signal adim(malzeme: String, guc: float)
signal indi(hiz: float)
signal dustu(hasar: float)
signal silah_degisti(ad: String)
signal mod(uclu: bool) # atış biçimi değişti
signal firlatti(b: Dictionary) # el bombası elden çıktı: tip, o, v
const D2 := PI / 180
var w: Dunya
var g: Govde
var kam := Camera3D.new()
var elde := Elde.new()
var alev: Alev
var ef: Efekt
var bom: BombaGor
var yaw := 0.0
var pitch := 0.0
var bakmaz := false # telsiz tekeri açık: fare onundur
var duyar_d := 1.0 # dürbünle bakarken çarpan
var duyarlik := 1.6 # CS2 ile aynı ölçü: derece = nokta * duyarlık * 0,022
var fov := 73.74 # dikey (16:9'da yatay 106)
var canli := true
var kilit := false # dondurma süresi: yürünmez, ateş edilmez
var girdi := true # menü açıkken false
var dukkan := false # satın alma ekranı açık: yürünür ama bakılmaz, ateş edilmez
var hedefler: Callable # vurulabilecek oyuncular
var yedek_bitmez := false # talim alanı: şarjör biter, yedek bitmez
# çanta: bir, iki {s, m, y}; el {ad: sayı}
var bir = null
var iki = null
var el := {}
var c4 := false # bomba bende
var sil := ""
var onceki := ""
# silah durumu (saniye)
var cek_bit := 0.0
var dol_bas := 0.0
var dol_bit := 0.0
var sonraki := 0.0
var son_at := -9.0
var at_s := 0.0
var isi := 0.0
var pun := Vector2.ZERO # sağ, yukarı (derece)
var vk := Vector2.ZERO # görüş sarsıntısı
var _pk := Vector2.ZERO # kameraya yansıyan sekme: mermiler pun'u hemen, göz iki üç karede izler
var sars := 0.0
var _tet := false
var _tet2 := false
var durb := 0 # dürbün basamağı, 0 kapalı
var _durb_geri := 0 # sürgü çekilirken dürbünden çıkılır, sonra aynı basamağa dönülür
var uclu := {} # silah -> üçlü atış açık
var _seri := 0 # üçlü atıştan kalan mermi
var el_d := 0 # el bombası: 0 elde, 1 pimi çekili, 2 uzağa atılıyor, 3 alttan atılıyor
var _el_t := 0.0 # sıradaki aşamanın anı
var _el_guc := 1.0 # 0 alttan, 1 tam güç
var _el_cik := false
var _erken := 0.0
var _dol_ok := false
var _bic := {} # yolda olan bıçak vuruşu: {t, agir, aci}
var _bic2 := false # hızlı vuruşlar sırayla iki ayrı hareket
# kamera ara değeri
var _y0 := Vector3.ZERO
var _g0 := Govde.GOZ_AYAK
var _g1 := Govde.GOZ_AYAK
var _adim := Vector3.ZERO
var beden: Oteki # kendi gövden: gölgesi ve bacakların
var _fz := 0.0 # atılan adım sayısı (kesirli): her tam sayıda bir ayak basar
var _fz0 := 0.0
var _d := Vector2.ZERO
var _inis := 0.0

func _init(dunya: Dunya, efekt: Efekt) -> void: w = dunya; ef = efekt
func _ready() -> void:
	g = Govde.new(get_world_3d().space); add_child(kam); kam.fov = fov; kam.near = .03; kam.far = 600; kam.add_child(elde); alev = Alev.new(true, Efekt.EL_K); elde.silah.add_child(alev); elde.olay.connect(_olay); kam.make_current()
	_katman(elde)
func _katman(n: Node) -> void:
	if n is VisualInstance3D: n.layers = Efekt.EL_K
	for c in n.get_children(): _katman(c)
func _exit_tree() -> void: g.birak()
func dog(p: Vector3, y: float) -> void:
	cozuyor = false; g.y = p; g.h = Vector3.ZERO; g.yer = true; g.cuk = 0; g.egik = false; yaw = y; pitch = 0; _y0 = p; _g0 = Govde.GOZ_AYAK; _g1 = _g0; _adim = Vector3.ZERO; pun = Vector2.ZERO; _pk = pun; vk = Vector2.ZERO; canli = true; durbun(0); _durb_geri = 0; _seri = 0
static var _penceresiz := DisplayServer.get_name() == "headless" # denemelerde fare yakalanamaz
static var _saat := 100.0 # oyun saati (saniye); kare süreleri birikir
static func simdi() -> float: return _saat
var goz: Vector3:
	get: return kam.global_position
# ---- çanta ----
func mer():
	return bir if bir and bir.s == sil else iki if iki and iki.s == sil else null
func var_mi(a: String) -> bool: return a == "bicak" or (bir and bir.s == a) or (iki and iki.s == a) or el.get(a, 0) > 0 or a == "c4" and c4
func kap(a: String) -> int: return int(bir.get("kp", 0)) if bir and bir.s == a else int(iki.get("kp", 0)) if iki and iki.s == a else int(Ayarlar.d.kap.get(a, 0)) # silahın kaplaması
func kapla() -> void: # ayarlardaki kaplamalar değişti: elindeki silahlar yenilenir
	for e in [bir, iki]: if e: e.kp = int(Ayarlar.d.kap.get(e.s, 0))
	kap_yenile()
func kap_yenile() -> void:
	if sil and elde.kap != kap(sil) and elde.ad == Ayar.model(sil): elde.kapla(kap(sil))
func ver(a: String) -> void:
	var s := Ayar.silah(a); var e := {"s": a, "m": int(s.sar), "y": int(s.yed), "kp": int(Ayarlar.d.kap.get(a, 0))}
	if s.yuva == 1: bir = e
	else: iki = e
func sec(a: String, zorla := false) -> void:
	if a == sil and not zorla or not var_mi(a) or cozuyor: return
	if sil: onceki = sil
	sil = a; el_d = 0; _el_cik = false; var n := simdi(); cek_bit = n + Ayar.silah(a).get("cek", .5); dol_bit = 0; pun *= .3; isi = 0; at_s = 0; _bic = {}; durbun(0); _durb_geri = 0; _seri = 0; elde.sec(a, kap(a)); _katman(elde); silah_degisti.emit(a)
	if elde.bilgi.nokta.has("namlu"): var q: Array = elde.bilgi.nokta.namlu; alev.position = Vector3(q[0], q[1], q[2])
var cozuyor := false
func cozme(a: bool, kitli := false) -> void: # bomba çözülürken silahın yerinde yan keski ya da çıplak eller görünür
	if a == cozuyor: return
	if a: durbun(0); _durb_geri = 0; dol_bit = 0; el_d = 0; _el_cik = false; _seri = 0; cozuyor = true; elde.cozme(kitli); _katman(elde)
	else:
		cozuyor = false; var o := onceki
		if canli and sil: sec(sil, true); onceki = o
func elli() -> void: # 4: çantadaki el bombaları sırayla
	var L: Array = Ayar.v.eller.filter(func(a): return el.get(a, 0) > 0)
	if L: sec(L[(L.find(sil) + 1) % L.size()])
func teker(d: int) -> void: # fare tekerleği: çantadaki sıradaki silah
	var L := []
	if bir: L.append(bir.s)
	if iki: L.append(iki.s)
	L.append("bicak"); L.append_array(Ayar.v.eller.filter(func(k): return el.get(k, 0) > 0))
	if c4: L.append("c4")
	sec(L[posmod(L.find(sil) + d, L.size())])
# dürbün: 0 kapat, 1.. basamak. Bakarken silah görünmez
func durbun(b: int) -> void:
	if b != durb: ses.emit("durbun", .5)
	durb = b; elde.visible = canli and b == 0
static func dikey(yatay: float) -> float: return rad_to_deg(2 * atan(tan(deg_to_rad(yatay) / 2) * .75)) # 4:3'teki yatay açı -> dikey
func incele() -> void:
	if durb == 0 and sil and not cozuyor and dol_bit <= 0 and _bic.is_empty() and simdi() >= maxf(cek_bit, sonraki): elde.incele()
func doldur() -> void:
	var e = mer(); var s := Ayar.silah(sil); var n := simdi()
	if e == null or cozuyor or dol_bit > 0 or e.m >= s.sar or e.y <= 0 or n < cek_bit: return
	durbun(0); _durb_geri = 0; _seri = 0; dol_bas = n; _dol_ok = false
	if s.has("tekTek"): var k: int = s.sar - e.m; dol_bit = INF; elde.tek(k if yedek_bitmez else mini(k, e.y), e.m == 0); return
	dol_bit = n + s.dol; elde.oyna("doldurbos" if e.m == 0 and elde.kit.has_animation("doldurbos") else "doldur", .08)
func _olay(a: String) -> void:
	if a == "otur": _doldu()
	elif a == "kovan": _kovan(); return
	elif a == "fisek":
		var e = mer()
		if e: e.m += 1; e.y -= 0 if yedek_bitmez else 1
	ses.emit(Ses.olay(sil, a), .55)
func _kovan() -> void:
	var on := Isabet.bakis(yaw, pitch); var s := Ayar.silah(sil); var b := kam.global_basis
	ef.kovan(el_yeri("kovan") if durb == 0 else kam.global_position + b.x * .16 - b.y * .10 + on * .3, b.x * randf_range(1.8, 2.6) + b.y * randf_range(1.0, 1.8) - on * randf_range(0, .5) + g.h, .62, Efekt.DUNYA_K, s.tur == "pompali")
func _doldu() -> void:
	var e = mer()
	if e and dol_bit > 0 and not _dol_ok: e.m = int(Ayar.silah(sil).sar); e.y -= 0 if yedek_bitmez else 1; _dol_ok = true
# ---- bakış ----
func _unhandled_input(ev: InputEvent) -> void:
	if ev is InputEventMouseMotion and girdi and canli and not bakmaz and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		var d: Vector2 = ev.screen_relative * duyarlik * .022 * D2 * (float(Ayar.silah(sil).durbun[durb - 1]) / 90 * duyar_d if durb else 1.0); yaw = wrapf(yaw - d.x, -PI, PI); pitch = clampf(pitch - d.y, -1.55, 1.55); _d += d
	elif girdi and canli and not dukkan and ev.is_pressed() and not ev.is_echo():
		if ev.is_action("doldur"): doldur()
		elif ev.is_action("s1") and bir: sec(bir.s)
		elif ev.is_action("s2") and iki: sec(iki.s)
		elif ev.is_action("s3"): sec("bicak")
		elif ev.is_action("s4"): elli()
		elif ev.is_action("s5"): sec("c4")
		elif ev.is_action("incele"): incele()
		elif ev.is_action("ust"): teker(-1)
		elif ev.is_action("alt"): teker(1)
		elif ev.is_action("onceki") and var_mi(onceki): sec(onceki)
# ---- hareket: sabit adım ----
func _physics_process(dt: float) -> void:
	if not canli: return
	var s := Ayar.silah(sil) if sil else {"hiz": 250}; var A := girdi; _y0 = g.y; _g0 = _g1
	var gi := {"ileri": Input.get_axis("geri", "ileri") if A else 0.0, "yan": Input.get_axis("sol", "sag") if A else 0.0, "zipla": A and Input.is_action_pressed("zipla"), "comel": A and Input.is_action_pressed("comel"), "yuru": A and Input.is_action_pressed("yuru"), "kilit": kilit, "yaw": yaw, "azami": (s.get("hizD", s.hiz) if durb else s.hiz) * Ayar.U}
	g.adim(gi, dt); _g1 = g.goz
	if g.kay != Vector3.ZERO: _adim += g.kay; _y0 += g.kay; g.kay = Vector3.ZERO # kamera ara konumu sıçramasın
	if g.inis > 3.2: _inis = g.inis; vk.y -= minf(4, g.inis * .16); indi.emit(g.inis)
	if g.dusus > 0: dustu.emit(g.dusus); g.dusus = 0
	var v := Vector2(g.h.x, g.h.z).length()
	_fz0 = _fz
	if g.yer and v > .25:
		_fz += dt * 3.33 * sqrt(v / 5.46) # tüfekle koşarken adım .30 sn: ötekilerin gördüğü bacaklarla aynı
		if int(_fz) != int(_fz0) and v > 3.4 and not g.egik: adim.emit(altindaki(), .3)
func altindaki() -> String: return Dunya.malzeme(w.isin(g.y + Vector3(0, .3, 0), g.y - Vector3(0, .4, 0)))
func _process(dt: float) -> void:
	_saat += dt; var n := simdi(); var a := Engine.get_physics_interpolation_fraction(); _adim *= exp(-dt * 13)
	if canli:
		var e = mer(); elde.bos = e != null and e.m == 0
		var ay := _y0.lerp(g.y, a) - _adim; kam.global_position = ay + Vector3(0, lerpf(_g0, _g1, a), 0)
		if beden and beden.gizli: beden.k.position = ay + Basis(Vector3.UP, yaw) * Vector3(0, 0, Bacaklar.GERI) # aşağı bakınca görülen bacaklar kamerayla birlikte gider
		if sil: _ates(n)
		var s := Ayar.silah(sil) if sil else {}
		if s.has("rpm"):
			if n - son_at > 60.0 / s.rpm * 1.25: pun *= exp(-dt * (7.5 if s.has("desen") else 6.5)); at_s *= exp(-dt * 6)
			if not s.has("isiA") or n - son_at > .22: isi *= exp(-dt / maxf(.05, s.get("top", .3) * .42))
		if dol_bit > 0:
			if s.has("tekTek"): dol_bit = dol_bit if elde.dolduruyor else 0.0
			elif n >= dol_bit: _doldu(); dol_bit = 0
		if _durb_geri and dol_bit <= 0 and n >= sonraki - .12: durbun(_durb_geri); _durb_geri = 0
	_pk = _pk.lerp(pun, 1 - exp(-dt * 38)); vk *= exp(-dt * 9); sars = maxf(0, sars - dt * 1.7); var r := sars * sars * .05
	kam.rotation = Vector3(pitch + (_pk.y * .45 + vk.y) * D2 + randf_range(-r, r), yaw - (_pk.x * .45 + vk.x * .4) * D2 + randf_range(-r, r), randf_range(-r, r) * .6); kam.fov = lerpf(kam.fov, dikey(Ayar.silah(sil).durbun[durb - 1]) if durb else fov, 1 - exp(-dt * 32)) if durb or absf(kam.fov - fov) > .05 else fov
	elde.guncelle(dt, {"hiz": minf(1, Vector2(g.h.x, g.h.z).length() / 6.2), "yer": g.yer, "fz": lerpf(_fz0, _fz, a), "dx": _d.x, "dy": _d.y, "cuk": g.cuk, "inis": _inis, "pun": pun}); _d = Vector2.ZERO; _inis = 0
# birinci şahıs silahındaki bir noktanın dünyada göründüğü yer (silahın görüş açısı dardır)
func el_yeri(k: String) -> Vector3:
	var v := kam.global_transform.affine_inverse() * elde.nokta(k); var o := tan(fov * D2 / 2) / tan(Elde.ACI * D2 / 2); return kam.global_transform * Vector3(v.x * o, v.y * o, v.z)
# ---- ateş ----
func _ates(n: float) -> void:
	var s := Ayar.silah(sil); var acik := girdi and not dukkan and (Input.mouse_mode == Input.MOUSE_MODE_CAPTURED or _penceresiz); var bas := acik and Input.is_action_pressed("ates"); var ilk := bas and not _tet; _tet = bas; var bas2 := acik and Input.is_action_pressed("ikinci"); var ilk2 := bas2 and not _tet2; _tet2 = bas2; var e = mer()
	if s.tur == "bicak": _kes(n, bas, acik and Input.is_action_pressed("ikinci")); return
	if s.tur == "el": _elle(n, bas, bas2); return
	if e == null or not s.has("rpm"): return
	if ilk2 and not kilit and n >= cek_bit and dol_bit <= 0:
		if s.has("durbun"):
			if n < sonraki - .12: _durb_geri = 0 if _durb_geri else 1
			else: durbun((durb + 1) % (s.durbun.size() + 1))
		elif s.has("seri"): uclu[sil] = not uclu.get(sil, false); ses.emit("durbun", .5); mod.emit(uclu[sil])
	if e.m <= 0:
		_seri = 0
		if ilk and n >= sonraki: ses.emit("bos", .5); sonraki = n + .2
		if dol_bit <= 0 and n > sonraki + .06: doldur()
		return
	if _seri <= 0 and not (bas and (s.has("oto") or ilk or _erken > 0 and n - _erken < .12)): return
	if n < sonraki or n < cek_bit:
		if ilk: _erken = n
		return
	if kilit: return
	if dol_bit > 0: # tek tek doldurulan silahta ateş, doldurmayı keser
		if not (s.has("tekTek") and ilk): return
		dol_bit = 0
	_erken = 0; var ar: float = 60.0 / s.rpm
	if s.has("seri") and uclu.get(sil, false): _seri = (_seri if _seri > 0 else int(s.seri[0])) - 1; ar = 60.0 / s.seri[1] if _seri > 0 and e.m > 1 else .42
	var baktim := durb; sonraki = maxf(n - .008, sonraki if sonraki + ar > n else 0.0) + ar; son_at = n; e.m -= 1
	var hO: float = Vector2(g.h.x, g.h.z).length() / (s.hiz * Ayar.U); var sp := Ayar.sapma(s, g.cuk, g.yer, hO, durb > 0, isi); var o := kam.global_position; var t := Isabet.tetik(w, hedefler.call() if hedefler else [], o, yaw - pun.x * D2, clampf(pitch + pun.y * D2, -1.55, 1.55), s, sp)
	if durb and s.has("elKur"): _durb_geri = durb; durbun(0)
	elde.ates(s)
	var nm := el_yeri("namlu") if baktim == 0 else o + Isabet.bakis(yaw, pitch) * .9 - kam.global_basis.y * .06
	var on := Isabet.bakis(yaw, pitch)
	if not s.has("sessiz"):
		alev.yak(.30 if s.tur != "tabanca" else .2)
		ef.isik(o + on * .6 + kam.global_basis.x * .12, 1.5, .055, Color(1, .68, .36), 7.0, Efekt.DUNYA_K | Efekt.KISI_K); ef.isik(o + on * .75 + kam.global_basis.x * .14, .22, .05, Color(1, .72, .44), 3.0, Efekt.EL_K)
	ef.namlu_dumani(nm, on)
	if not s.has("elKur"): _kovan()
	izler(ef, t.iz, nm, s)
	if bom: bom.mermi(o, t.iz, s)
	if s.has("desen"):
		var L: Array = s.desen; var i := mini(L.size() - 1, int(at_s)); var A: Array = L[i]; var B: Array = L[mini(L.size() - 1, i + 1)]; pun += Vector2(B[0] - A[0] + randf_range(-.08, .08), B[1] - A[1] + (.25 if i == 0 else 0.0))
	else: pun += Vector2(randf_range(-.5, .5) * s.get("itme", 1.0) * .35, s.get("itme", 1.0))
	at_s += 1; isi = minf(120, maxf(s.get("isiA", 0), isi + s.sap[4])); ses.emit(s.ses, .85); atti.emit({"s": sil, "o": o, "iz": t.iz, "vur": t.vur})
# ---- el bombası ---- sol tuş uzağa, sağ tuş ayak ucuna, ikisi birden orta uzaklığa. Tuş bırakılınca atılır
func _elle(n: float, sol: bool, sag: bool) -> void:
	var hed := .5 if sol and sag else 1.0 if sol else 0.0
	match el_d:
		0:
			if (sol or sag) and not kilit and n >= cek_bit and el.get(sil, 0) > 0: el_d = 1; _el_guc = hed; elde.oyna("pim", .08); _el_t = n + elde.sure("pim") - .04
		1:
			if sol or sag: _el_guc = move_toward(_el_guc, hed, get_process_delta_time() * 2.2)
			elif n >= _el_t: el_d = 3 if _el_guc < .25 else 2; var k := "altat" if el_d == 3 else "at"; elde.oyna(k, .05); _el_t = n + elde.an(k, "firlat"); _el_cik = true
		_:
			if _el_cik:
				if n < _el_t: return
				_el_cik = false; el[sil] = el.get(sil, 1) - 1; var c := Bombalar.cikis(w, kam.global_position, yaw, pitch, g.h, _el_guc); _el_t = n + .30; vk.y -= .5; firlatti.emit({"tip": sil, "o": c[0], "v": c[1]})
			elif n >= _el_t: # aynısından varsa yenisi, yoksa önceki silah gelir
				if el.get(sil, 0) > 0: sec(sil, true)
				else: el.erase(sil); var o: String = onceki if var_mi(onceki) and Ayar.silah(onceki).yuva != 4 else bir.s if bir else iki.s if iki else "bicak"; sil = ""; sec(o)
# ---- bıçak ----
func _kes(n: float, hizli: bool, agir: bool) -> void:
	if _bic and n >= _bic.t:
		var b := Bicak.vur(w, hedefler.call() if hedefler else [], kam.global_position, yaw, pitch, _bic.agir)
		if b:
			b.agir = _bic.agir; elde.carpti(b.agir)
			if b.kim == null: ef.kesik(b.p, b.n, b.m, _bic.aci)
			else: ef.kan(b.p, -b.n, b.agir)
			kesti.emit(b)
		_bic = {}
	if not (hizli or agir) or kilit or n < sonraki or n < cek_bit: return
	sonraki = n + Bicak.ARA[int(agir)]; _bic2 = not _bic2; elde.oyna("agir" if agir else "vur1" if _bic2 else "vur2", .03); _bic = {"t": n + Bicak.AN[int(agir)], "agir": agir, "aci": -.55 if agir else -.1 if _bic2 else .7}
# çarpma izleri ve mermi çizgisi (kendi atışım, başkaları ve botlar için ortak)
static func izler(ef_: Efekt, L: Array, namlu: Vector3, s: Dictionary) -> void:
	for iz in L:
		var a := namlu
		for q in iz:
			if q.k != 2 and randf() < (.35 if s.has("sacma") else .75): ef_.izmermi(a, q.p, .3 if s.has("sessiz") else 1.0)
			if q.k == 1: ef_.kan(q.p, -q.n, q.b == 0)
			elif q.m: ef_.carpma(q.p, q.n, q.m, q.k == 2)
			a = q.p
func vuruldum(h: float, kafa: bool) -> void: vk += Vector2(randf_range(-1, 1), minf(3, h * .035) * (1.6 if kafa else 1.0)); g.yavas = .35
