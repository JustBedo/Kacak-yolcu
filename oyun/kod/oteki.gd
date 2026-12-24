class_name Oteki
extends Node3D
# Başka bir oyuncunun (insan ya da bot) görüntüsü. Gelen durumlar arasında ara değer alır; hakemden de ağdan da aynı biçimde beslenir
signal adim(o: Oteki) # yere ayak bastı
signal indi(o: Oteki)
signal doldurdu(o: Oteki)
const MODEL := {"bicak": "karambit"}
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
var kul := false
var canli := false
var gizli := false # gözünden izleniyor: yalnız gölgesi görünür
var _yy := 0.0
var _yol := 0.0
var _hav := 0.0
var w: Dunya
func _init(no: int, satir: Dictionary, d: Dunya) -> void:
	id = no; w = d; add_child(k); k.takim(satir.tk); k.silah.add_child(alev); bilgi(satir); visible = false
func bilgi(satir: Dictionary) -> void:
	if b and b.tk != satir.tk: k.takim(satir.tk)
	b = satir
func ekle(s: Dictionary) -> void: # s.t: durumun hakem saatiyle anı
	if tam and (tam[-1].y as Vector3).distance_to(s.y) > 4: tam.clear()
	tam.append(s)
	if tam.size() > 40: tam.pop_front()
func dogdu() -> void:
	tam.clear(); canli = true; visible = false; kalk()
func kalk() -> void:
	if dus: dus.birak(); dus = null; k.canlan()
func ol(yon: Vector3, guc: float, bolge: int) -> void: # guc: itme (N sn)
	canli = false
	if visible: dus = Dusme.new(k, w, h, yon * guc, bolge)
func _physics_process(dt: float) -> void:
	if dus: dus.adim(dt)
func guncelle(T: float, dt: float) -> void:
	if dus and not dus.bitti: dus.ciz(Engine.get_physics_interpolation_fraction())
	if not canli or tam.is_empty(): return
	while tam.size() > 2 and tam[1].t <= T: tam.pop_front()
	var a := tam[0]; var c := tam[1] if tam.size() > 1 else a; var u := clampf((T - a.t) / (c.t - a.t), 0, 1.5) if c.t > a.t else 0.0; var v := minf(u, 1)
	y = (a.y as Vector3).lerp(c.y, u); h = (a.h as Vector3).lerp(c.h, v); yaw = lerp_angle(a.yaw, c.yaw, v); pitch = lerpf(a.pitch, c.pitch, v); cuk = lerpf(a.cuk, c.cuk, v); yerde = c.yerde; kul = c.kul
	if c.sil != sil: sil = c.sil; _silah()
	if c.dol and not dol: doldurdu.emit(self)
	dol = c.dol; _yy = lerpf(_yy, y.y, 1 - exp(-dt * 18)) if visible and absf(_yy - y.y) < 1.2 and yerde else y.y
	k.position = Vector3(y.x, _yy, y.z); k.guncelle(dt, h, yaw, pitch, cuk); visible = true; var hz := Vector2(h.x, h.z).length()
	if yerde and hz > 3.4 and cuk < .5:
		_yol += hz * dt
		if _yol > 2.05: _yol = 0; adim.emit(self)
	if not yerde: _hav += dt
	elif _hav > 0: if _hav > .32: indi.emit(self); _hav = 0
func _silah() -> void:
	k.sec(MODEL.get(sil, sil) if ResourceLoader.exists("res://varlik/s_%s_govde.res" % MODEL.get(sil, sil)) else "kurt"); _katman(k)
	if k.bilgi.nokta.has("namlu"): var q: Array = k.bilgi.nokta.namlu; alev.position = Vector3(q[0], q[1], q[2])
func _katman(n: Node) -> void:
	if n is VisualInstance3D:
		n.layers = Efekt.KISI_K
		if n is GeometryInstance3D and not n is Decal and n.get_parent() != alev: n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY if gizli else GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	for c in n.get_children(): _katman(c)
func gizle(g: bool) -> void:
	if gizli != g: gizli = g; _katman(k)
func namlu() -> Vector3: return k.nokta("namlu") if k.bilgi and k.bilgi.nokta.has("namlu") else y + Vector3(0, 1.35, 0) + Isabet.bakis(yaw, pitch) * .5
func ates(s: Dictionary) -> void:
	k.ates()
	if not gizli and not s.has("sessiz"): alev.yak(.34 if s.tur != "tabanca" else .22)
var bas: Vector3: # ad etiketinin yeri
	get: return Vector3(y.x, _yy + lerpf(1.98, 1.52, cuk), y.z)
