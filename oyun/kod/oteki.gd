class_name Oteki
extends Node3D
# Başka bir oyuncunun (insan ya da bot) görüntüsü. Gelen durumlar arasında ara değer alır; hakemden de ağdan da aynı biçimde beslenir
signal adim(o: Oteki) # yere ayak bastı
signal indi(o: Oteki)
signal olay(o: Oteki, ad: String) # elindeki silahın hareketinden ses: şarjör, sürgü, tuş ...
var id := 0
var b := {} # durum bildirimindeki satırı: ad, tk, canli, can, renk ...
var k := Karakter.new()
var alev := Alev.new(false, Efekt.KISI_K)
var dus: Dusme # ölünce düşen gövde
var tam: Array[Dictionary] = [] # {t, y, h, yaw, pitch, cuk, yerde, sil, dol, kul}
# şu anda görünen hal
var y := Vector3.ZERO
var h := Vector3.ZERO
var yaw := 0.0
var pitch := 0.0
var cuk := 0.0
var yerde := true
var sil := ""
var dol := false
var bos := false # şarjörü boş
var _dolbos := false # doldurmaya boşken başladı
var durb := 0 # dürbün basamağı
var eld := 0 # el bombası: 1 pimi çekili, 2 uzağa, 3 alttan atıyor
var kul := false
var kur := false # bombayı kuruyor
var coz := false # bombayı çözüyor
var _kur := 0.0
var _sirt := false
var canli := false
var sakli := false # kadro sahnesi açıkken görünmez
var gizli := false # gözünden izleniyor: yalnız gölgesi görünür
var _yy := 0.0
var _hav := 0.0
var w: Dunya
func _init(no: int, satir: Dictionary, d: Dunya) -> void:
	id = no; w = d; add_child(k); k.takim(satir.tk, satir.get("renk", 0)); k.silah.add_child(alev); k.kol.olay.connect(func(a): olay.emit(self, a)); bilgi(satir); visible = false
func bilgi(satir: Dictionary) -> void:
	if b and (b.tk != satir.tk or b.get("renk", 0) != satir.get("renk", 0)): k.takim(satir.tk, satir.get("renk", 0)); _katman(k); k.bacaklar(gizli)
	b = satir; _bomba()
	if sil and k.kap != kap(): _silah()
func kap() -> int: return int(b.get("kb" if b.get("bir", "") == sil else "ki" if b.get("iki", "") == sil else "kk" if sil == "bicak" else "", 0)) # elindeki silahın kaplaması
func _bomba() -> void: # bombayı taşıyanın sırtında görünür
	var a: bool = b.get("c4", false) and sil != "c4" and canli
	if a != _sirt: _sirt = a; k.sirtta(a); _katman(k)
var gec := 1.0 / 64 # bu kadar geriden çizilir; haberlerin geç kalışına göre kendini ayarlar
var _gerek := 1.0 / 64
func ekle(s: Dictionary, an: float) -> void: # s.t: durumun hakem saatiyle anı, an: şimdi
	if tam:
		if s.t <= tam[-1].t: return
		var g: float = an - s.t + minf(s.t - tam[-1].t, .1)
		if g < .6: _gerek = maxf(_gerek, g)
	if tam and (tam[-1].y as Vector3).distance_to(s.y) > 4: tam.clear()
	tam.append(s)
	if tam.size() > 40: tam.pop_front()
func dogdu() -> void:
	tam.clear(); canli = true; visible = false; kalk()
func kalk() -> void:
	if dus: dus.birak(); dus = null; k.canlan()
func ol(yon: Vector3, guc: float, bolge: int) -> void: # guc: itme (N sn)
	canli = false; _bomba()
	if visible: dus = Dusme.new(k, w, h, yon * guc, bolge)
func _physics_process(dt: float) -> void:
	if dus: dus.adim(dt)
func guncelle(an: float, dt: float) -> void:
	_gerek = maxf(1.0 / 64, _gerek - dt * .02); gec = _gerek if absf(_gerek - gec) > .25 else gec + clampf(_gerek - gec, -dt * .06, dt * .25); var T := an - gec
	if dus and not dus.bitti: dus.ciz(Engine.get_physics_interpolation_fraction())
	if not canli or tam.is_empty(): return
	while tam.size() > 2 and tam[1].t <= T: tam.pop_front()
	var a := tam[0]; var c := tam[1] if tam.size() > 1 else a; var u := clampf((T - a.t) / (c.t - a.t), 0, 1.5) if c.t > a.t else 0.0; var v := minf(u, 1)
	y = (a.y as Vector3).lerp(c.y, u); h = (a.h as Vector3).lerp(c.h, v); yaw = lerp_angle(a.yaw, c.yaw, v); pitch = lerpf(a.pitch, c.pitch, v); cuk = lerpf(a.cuk, c.cuk, v); yerde = c.yerde; kul = c.kul
	var elde: String = "c4" if kur else "pense" if coz else c.sil; bos = c.get("bos", false); durb = c.get("durb", 0)
	if elde != sil: var ilk := sil == ""; sil = elde; eld = 0; _silah(); if not ilk: k.kol.oyna("kur" if kur else ("dur" if b.get("kit", false) else "elle") if coz else "cek")
	if c.get("eld", 0) != eld:
		eld = c.get("eld", 0)
		if eld: k.kol.oyna(["pim", "at", "altat"][eld - 1])
	if c.dol != dol:
		dol = c.dol; var tek := Ayar.silah(sil).has("tekTek")
		if dol: _dolbos = bos; k.kol.oyna("dolbas" if tek else "doldurbos" if bos and Kollar.kayit(k.model, "doldurbos") else "doldur")
		elif tek: k.kol.yeter(_dolbos)
	_kur = move_toward(_kur, 1.0 if kur or coz else 0.0, dt / .3)
	if _kur > 0: var z := smoothstep(0, 1, _kur); cuk = maxf(cuk, z); pitch = lerpf(pitch, -.85 if coz else -.70, z)
	_yy = lerpf(_yy, y.y, 1 - exp(-dt * 18)) if visible and absf(_yy - y.y) < 1.2 and yerde else y.y
	k.position = Vector3(y.x, _yy, y.z) + (Basis(Vector3.UP, yaw) * Vector3(0, 0, Bacaklar.GERI) if gizli else Vector3.ZERO); k.guncelle(dt, h, yaw, pitch, cuk); visible = not sakli; var hz := Vector2(h.x, h.z).length(); k.hava = not yerde and (_hav > .05 or absf(h.y) > 1.2)
	if k.basti and yerde and hz > 3.4 and cuk < .5: adim.emit(self)
	if not yerde: _hav += dt
	elif _hav > 0: if _hav > .32: indi.emit(self); _hav = 0
func _silah() -> void:
	k.sec(sil, kap()); _katman(k); _bomba()
	if k.bilgi.nokta.has("namlu"): var q: Array = k.bilgi.nokta.namlu; alev.position = Vector3(q[0], q[1], q[2])
func _katman(n: Node) -> void:
	if n == k.bacak: k.bacak.layers = Efekt.KISI_K; return
	if n is VisualInstance3D:
		n.layers = Efekt.KISI_K
		if n is GeometryInstance3D and not n is Decal and n.get_parent() != alev: n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY if gizli else GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	for c in n.get_children(): _katman(c)
func gizle(g: bool) -> void:
	if gizli != g: gizli = g; _katman(k); k.bacaklar(g)
func namlu() -> Vector3: return k.nokta("namlu") if k.bilgi and k.bilgi.nokta.has("namlu") else y + Vector3(0, 1.35, 0) + Isabet.bakis(yaw, pitch) * .5
func ates(s: Dictionary) -> void:
	k.ates(s.has("elKur"))
	if not gizli and not s.has("sessiz"): alev.yak(.34 if s.tur != "tabanca" else .22)
var bas: Vector3: # ad etiketinin yeri
	get: return Vector3(y.x, _yy + lerpf(1.98, 1.52, cuk), y.z)
