class_name BotEl
extends RefCounted
# Botun el bombaları: neyi, ne zaman, nereye. Atış yayını deneyerek bulur (her adımda bir aday), durup atar, flaştan gözünü kaçırır
const YET := {"flas": 4.5, "he": 3.0, "molotof": 2.4, "yangin": 2.4, "sis": 2.6} # hedefin bu kadar yakınına (m) düşen atış işe yarar
const DIK := [-8, -3, 2, 7, 12, 17, 22, 28, 34, 41, 49, 57] # denenen yükseklikler (derece)
var b: Bot
var i := {} # süren atış: {tip, y, a: aşama (ara, cek, pim, at, son), k, en, yaw, pitch, guc, t}
var bek := 0.0 # yeni bir atış için en erken an
var kac := {} # flaştan göz kaçırma: {y, bas, son}
var eld := 0
func _init(bot: Bot) -> void: b = bot
func sifirla() -> void: i = {}; kac = {}; eld = 0; bek = 0
func mesgul() -> bool: return not i.is_empty() and i.a != "ara"
func var_mi() -> bool: return not b.p.el.is_empty()
# y'ye L'deki türlerden ilk uygun olanını atmayı dener; atış yayı bulunamazsa vazgeçer
func dene(n: float, y: Vector3, L: Array) -> bool:
	if i or n < bek or b.he or b.kul or n < b.p.kor or b.p.el.is_empty() or not b.mac.faz in ["oyun", "kurulu"]: return false
	var uz := Bot.uzak_y(y, b.p.y)
	if uz < 6.5 or uz > 32: return false
	for tip: String in L:
		if b.p.el.get(tip, 0) <= 0 or not b.u.el_bos(tip, y, n, b.p.tk) or tip != "sis" and tip != "flas" and _dost_yakin(y, 4.5): continue
		i = {"tip": tip, "y": y, "a": "ara", "k": 0, "en": INF, "t": n}; b.u.el_ayir(tip, y, n, b.p.tk); return true
	return false
func _dost_yakin(y: Vector3, r: float) -> bool:
	for q: Mac.Kisi in b.mac.kisiler.values(): if q != b.p and q.canli and q.tk == b.p.tk and q.y.distance_to(y) < r: return true
	return false
func _goz() -> Vector3: return b.g.y + Vector3(0, b.g.goz, 0)
func _aday(pt: float, guc: float) -> void: # bir yüksekliği uçurup nerede patladığına bakar
	var yw := b.yon(i.y); var q := Bombalar.cikis(b.w, _goz(), yw, pt, Vector3.ZERO, guc); var a := Atilan.new(q[0], q[1])
	for s in 300:
		if Bombalar.bitti(i.tip, a): break
		a.adim(b.w)
	var y: Vector3 = i.y; var d := a.y.distance_to(y)
	if i.tip in ["flas", "he"] and not b.w.gorur(a.y + Vector3(0, .15, 0), y + Vector3(0, 1.2, 0)): d += 3.5
	if i.tip != "sis" and i.tip != "flas" and a.y.distance_to(b.p.y) < 5.5: d = INF
	if d < i.en: i.en = d; i.yaw = yw; i.pitch = pt; i.guc = guc; i.pat = a.y; i.sure = a.t
# her adımda: atış sürüyorsa true, o zaman bot durur ve bakışı buradan yönetilir
func tik(n: float) -> bool:
	if i.is_empty(): return false
	if b.he and i.a in ["ara", "cek"] or n < b.p.kor and i.a == "ara": i = {}; eld = 0; bek = n + 2.0; return false
	match i.a:
		"ara":
			_aday(deg_to_rad(DIK[i.k % DIK.size()]), 1.0 if i.k < DIK.size() else 0.0); i.k += 1
			if i.k < DIK.size() * (2 if Bot.uzak_y(i.y, b.p.y) < 13 else 1): return false
			if i.en > YET[i.tip]: i = {}; bek = n + randf_range(1.5, 3.0); return false
			b.p.sil = i.tip; i.a = "cek"; i.t = n + Ayar.silah(i.tip).cek; i.k = -3
		"cek":
			if i.k < 4 and b.g.h.length_squared() < .05: # durduğu yerden yayı ince ayarlar
				if i.k == -3: i.orta = i.pitch; i.en = INF
				_aday(i.orta + deg_to_rad(i.k * 2.0), i.guc); i.k += 1
			if n >= i.t and i.k >= 4:
				if i.en > YET[i.tip] * 1.3: i = {}; bek = n + 2.0; return false
				i.a = "pim"; eld = 1; i.t = n + (.78 if i.tip == "molotof" else .56)
		"pim": if n >= i.t and absf(angle_difference(b.yaw, i.yaw)) < .035 and absf(b.pitch - i.pitch) < .035: i.a = "at"; eld = 2 if i.guc > .5 else 3; i.t = n + (.165 if i.guc > .5 else .235)
		"at":
			if n >= i.t:
				var q := Bombalar.cikis(b.w, _goz(), i.yaw, i.pitch, Vector3.ZERO, i.guc); b.mac.mesaj(b.p.id, {"t": "el", "tip": i.tip, "o": q[0], "v": q[1]}); i.a = "son"; i.t = n + .33
				if i.tip == "flas": b.u.flas_uyar(b, i.pat, n + i.sure)
		"son": if n >= i.t: i = {}; eld = 0; bek = n + randf_range(.6, 3.0); return false
	return true
# ---- ne zaman ----
func iz_surdu(n: float, y: Vector3) -> void: # gözden kaybettiği düşmanın saklandığı yere
	if dene(n, y, _karis(["he", "flas", "molotof", "yangin"])): bek = maxf(bek, n + 4)
func giris(n: float, alan: String) -> void: # saldırırken alana girmeden önce: sis, flaş, köşelere ateş
	if n < bek or b.p.el.is_empty(): return
	var c := Harita.alan_orta(alan)
	if b.p.el.has("sis") and dene(n, b.u.sis_yeri(alan), ["sis"]): return
	if b.p.el.has("flas") and randf() < .6 and dene(n, c + Vector3(randf_range(-3, 3), 0, randf_range(-3, 3)), ["flas"]): return
	if dene(n, (Harita.TUT[alan] as Array).pick_random()[0], _karis(["molotof", "he"])): return
	bek = maxf(bek, n + .8)
func tut(n: float, giris_: Vector3, uyari: float) -> void: # savunurken: geldikleri duyulunca girişe
	if n < bek or b.p.el.is_empty(): return
	var y := giris_; var L := _karis(["yangin", "sis", "flas", "he"])
	if b.son_kon and n - b.son_kon.t < 2.0 and Bot.uzak_y(b.son_kon.y, giris_) < 14: y = b.son_kon.y
	elif uyari < .9: return
	if not dene(n, y, L): bek = maxf(bek, n + 1.0)
func bomba(n: float, c: Vector3) -> void: # kurulu bombanın başında
	if n < bek or b.p.el.is_empty(): return
	if b.p.tk == "A":
		if b.mac.c4.d == "coz": dene(n, c, ["molotof", "he", "flas"])
	elif randf() < .5: dene(n, c + Vector3(randf_range(-4, 4), 0, randf_range(-4, 4)), ["flas", "he"])
	elif _dost_yakin(c, 3.0) or Bot.uzak_y(c, b.p.y) < 15: dene(n, c, ["sis"])
	bek = maxf(bek, n + 1.2)
static func _karis(L: Array) -> Array: L.shuffle(); return L
