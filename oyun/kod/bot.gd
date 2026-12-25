class_name Bot
extends RefCounted
# Yapay zekâ oyuncu. Oda sahibinde çalışır; insanlarla aynı gövde, görüş ve silah kurallarına uyar. Zaman saniyedir
# tepki: fark etme süresi, hata: nişan kayması (derece), don: dönüş hızı (derece/sn), kafa: kafaya nişan oranı, kon: nişanı oturtma hızı,
# aci: görüşün yarı açısı (radyan), tol: hedefin ne kadar yanındayken de ateş eder, ara: seriler arası bekleme, gor: en uzak görüş (m),
# tut, sap: yerini tutan savunmanın tepki ve nişan çarpanı
const ZOR := [{},
	{"tepki": 1.40, "hata": 10.0, "don": 105.0, "kafa": .00, "kon": 1.00, "aci": .66, "tol": 3.00, "ara": 3.6, "gor": 40.0, "tut": .80, "sap": .90},
	{"tepki": .95, "hata": 6.6, "don": 150.0, "kafa": .02, "kon": 1.25, "aci": .76, "tol": 2.30, "ara": 2.6, "gor": 52.0, "tut": .65, "sap": .80},
	{"tepki": .65, "hata": 3.9, "don": 220.0, "kafa": .07, "kon": 1.80, "aci": .86, "tol": 1.70, "ara": 1.7, "gor": 68.0, "tut": .55, "sap": .75},
	{"tepki": .42, "hata": 1.9, "don": 340.0, "kafa": .22, "kon": 3.00, "aci": .95, "tol": 1.15, "ara": 1.1, "gor": 75.0, "tut": .50, "sap": .90}]
const SAV := .85 # yerini henüz almamış savunmanın tepki çarpanı
static var sal := 1.2 # üstüne yürüyen saldıranın tepki çarpanı
static var tut_k := .75 # yerini tutan savunmanın tepki ve nişanına ek çarpan
const KAY := 1.3 # başka alana gitmek için gereken uyarı farkı
var u: Botlar
var p: Mac.Kisi
var mac: Mac
var w: Dunya
var yol: Yol
var g: Govde
var z := {}
var yaw := 0.0
var pitch := 0.0
var el: BotEl
# algı
var he: Mac.Kisi # gördüğü düşman
var ilk := 0.0 # ateş edebileceği ilk an
var son_g := -9.0
var son_he := 0
var son_kon := {} # düşmanın son bilinen yeri: {y, t, kesin}
var uyar := 0.0 # bu ana kadar tetikte
var alg_t := 0.0
# nişan (derece)
var nis := Vector2.ZERO
var nis_h := Vector2.ZERO
var nis_t := 0.0
var kafa := false
var hed_aci := Vector2.ZERO # hedefin yönü: yaw, pitch
# silah
var ates_t := 0.0
var seri := 0
var sbek := 0.0
var dol_bit := 0.0
var cek_bit := 0.0
var isi := 0.0
var at_s := 0.0
var durb := false
# karar
var kar_t := 0.0
var hedef := {} # {y, neden}
var yol_p := PackedVector3Array()
var yi := 0
var vardi := true
var kul := false
var yavas := false
var bekle := 0.0
var sat_t := 0.0
var emir := {}
var gorev := "A"
var kaydi := 0.0
var rota_no := 0
var rota_i := 0
var hazir := false # toplanma yerinde bekliyor
var yokla := false # tur başında ortayı tek başına yoklar
var tut_no := -1
var tut_t := 0.0
var bakis := Vector3.INF
var bak_t := 0.0
var bak_yaw := 0.0
var kur_yer := Vector3.INF
var kors := {} # bomba çevresindeki yeri
var yer := {} # alandaki yeri
var erken := INF # savunurken girişe erkenden el bombası atacağı an
# hareket
var yan := 0.0
var yan_t := 0.0
var comel := 0.0
var tak := 0
var tak_t := 0.0
var tak_y := Vector3.ZERO
var kac_t := 0.0
var kac_yon := Vector3.ZERO

func _init(takim: Botlar, kisi: Mac.Kisi) -> void:
	u = takim; p = kisi; mac = u.mac; w = mac.w; yol = mac.yol; g = Govde.new(w.rid); el = BotEl.new(self); ayarla()
func birak() -> void: g.birak(); p.zeka = null; he = null
func ayarla() -> void:
	z = u.zor.duplicate()
	for k in z: z[k] *= randf_range(.85, 1.15)
func dogdu() -> void:
	var n: float = mac.simdi.call(); he = null; ilk = 0; son_g = -9; son_kon = {}; uyar = 0; alg_t = 0; ates_t = 0; seri = 0; sbek = 0; dol_bit = 0; cek_bit = 0; isi = 0; at_s = 0; kar_t = 0; hedef = {}; yol_p.clear(); yi = 0; vardi = true; kul = false; emir = {}; kaydi = 0; rota_i = 0; hazir = false; tut_no = -1; tut_t = 0; bakis = Vector3.INF; bak_t = 0; kur_yer = Vector3.INF; kors = {}; yer = {}; yan = 0; yan_t = 0; comel = 0; tak = 0; tak_t = 0; kac_t = 0
	g.y = p.y; g.h = Vector3.ZERO; g.yer = true; g.cuk = 0; g.egik = false; g.yorgun = 0; g.yavas = 0; g.dusus = 0; yaw = p.yaw; pitch = 0; sat_t = n + randf_range(.4, 3.0); bekle = randf() * .9; el.sifirla(); erken = n + randf_range(9, 17) if randf() < .45 else INF
func oldu() -> void: he = null; kul = false; el.sifirla()
func kor_oldu(_y: Vector3) -> void: he = null; son_g = -9 # flaş yedi: p.kor geçene kadar göremez
func vuruldu(k: Mac.Kisi) -> void:
	if k == null or k == p: return
	g.yavas = .35
	if he == null: var n: float = mac.simdi.call(); son_kon = {"y": k.y, "t": n, "kesin": true}; uyar = n + 1.5; bak_t = 0
func duy(s: Dictionary, uz: float, n: float) -> void:
	if he: return
	var y := 1 + uz * .12
	if son_kon.is_empty() or n - son_kon.t > .9 or s.tip == "at": son_kon = {"y": s.y + Vector3(randf_range(-.5, .5) * y, -1.4 if s.tip == "at" else 0.0, randf_range(-.5, .5) * y), "t": n, "kesin": false}
	uyar = n + 1.2
	if p.tk == "S": u.bildir(s.y, .16 if s.tip == "adim" else .34, n)
func uzak(q: Vector3) -> float: return Vector2(q.x - p.y.x, q.z - p.y.z).length() + absf(q.y - p.y.y) * .7
static func uzak_y(a: Vector3, b: Vector3) -> float: return Vector2(a.x - b.x, a.z - b.z).length()
func yon(q: Vector3) -> float: return atan2(p.y.x - q.x, p.y.z - q.z)
func bicakli() -> bool: return p.bir == null and p.iki == null
# ---- algı ----
func gorur(q: Mac.Kisi, n: float) -> bool:
	var uz := Vector2(q.y.x - p.y.x, q.y.z - p.y.z).length()
	if uz > z.gor or absf(angle_difference(yaw, yon(q.y))) > (z.aci + .75 if n < uyar else 1.6 if uz < 3 else z.aci): return false
	var e := g.y + Vector3(0, g.goz, 0); var k := 1.15 if q.egik else 1.62
	return (w.gorur(e, q.y + Vector3(0, k, 0)) or w.gorur(e, q.y + Vector3(0, k * .6, 0))) and not mac.sis_keser(e, q.y + Vector3(0, 1.2, 0))
func _algila(n: float) -> void:
	if he and not he.canli: he = null; son_kon = {} # vurdu: artık oraya bakmaz
	if n < p.kor: he = null; return
	var en: Mac.Kisi = null; var ep := INF
	for q: Mac.Kisi in mac.kisiler.values():
		if not q.canli or not mac.dusman(p, q) or not gorur(q, n): continue
		var uz := Vector2(q.y.x - p.y.x, q.y.z - p.y.z).length()
		if q != he and uz > 24 and randf() > (24 / uz) ** 3 * (1.0 if q.h.length() > 2 else .5): continue # uzaktaki, hele duran düşman hemen seçilmez
		var s := uz + absf(angle_difference(yaw, yon(q.y))) * 9 - (6.0 if q == he else 0.0)
		if s < ep: ep = s; en = q
	if en == null: he = null; return
	if en != he:
		var uz := uzak(en.y); var taze := n - son_g < 1.2 and son_he == en.id; var tutar := p.tk == "S" and vardi
		ilk = n + z.tepki * (.35 if taze else 1.0) * ((z.tut * tut_k if tutar else SAV) if p.tk == "S" else sal if mac.faz == "oyun" else 1.0) * randf_range(.75, 1.25) * clampf(uz / 24, 1, 1.8)
		var h: float = z.hata * (1.2 if taze else 2.6) * (z.sap * tut_k if tutar else 1.0); var a := randf() * TAU; nis = Vector2(cos(a), sin(a) * .5) * h; kafa = randf() < z.kafa; seri = 0
	he = en; son_he = en.id; son_g = n; son_kon = {"y": en.y, "t": n, "kesin": true}
	if p.tk == "S": u.bildir(en.y, .5, n)
# ---- karar ----
func git(q: Vector3, neden: String, cesit := -1) -> void:
	if hedef and hedef.neden == neden and hedef.y.distance_to(q) < .8 and yi < yol_p.size(): return
	if hedef and hedef.neden == neden and vardi and uzak(q) < 1.0: return
	hedef = {"y": q, "neden": neden}; var r := yol.yol(g.y, q, cesit if cesit >= 0 else p.id); yol_p = r[0] if r else PackedVector3Array(); yi = 0; tak = 0; vardi = yol_p.is_empty()
func dur() -> void: hedef = {}; yol_p.clear(); yi = 0; vardi = true
func _karar(n: float) -> void:
	kul = false; yavas = false
	if he and bicakli(): git(he.y, "bicak%d" % int(n / .4)); return
	if yokla: # görüp çatışana ya da 12 sn dolana kadar
		var q: Vector3 = Harita.ORTA[0 if p.tk == "A" else 1]
		if p.c4 or mac.faz != "oyun" or p.can < 60 or n - (mac.son - Ayar.v.sure.tur) > 14 or uzak(q) < 1.2 and randf() < .06: yokla = false; hazir = false
		else: hazir = true; bakis = Harita.ORTA[1 if p.tk == "A" else 0]; git(q, "yokla"); return
	if emir: # insanın işaretiyle ya da telsizle gelen istek
		var izl: Mac.Kisi = mac.kisiler.get(emir.get("kim", 0))
		if n > emir.t or mac.faz == "kurulu" and emir.faz != "kurulu" or p.c4 and izl == null: emir = {}
		elif izl: # "beni izleyin"
			var al := Harita.alan(p.y)
			if not izl.canli: emir = {}
			elif p.c4 and al and al == Harita.alan(izl.y): u.tahta.A.hedef = al; emir = {} # alana gelindi: bombayı kurar
			elif uzak(izl.y) < emir.ara and w.gorur(p.goz(), izl.goz()): dur(); bakis = izl.y + Vector3(-sin(izl.yaw), 0, -cos(izl.yaw)) * 12; return
			else: bakis = Vector3.INF; git(izl.y, "izle%d" % int(n / .8)); return
		elif emir.no >= 0 and (not mac.yer.has(emir.no) or uzak(emir.y) < 1.6): mac.mesaj(p.id, {"t": "al", "id": emir.no}); emir = {}
		elif emir.has("ara") and uzak(emir.y) < emir.ara and w.gorur(p.goz(), emir.y + Vector3(0, 1.5, 0)): dur(); bakis = emir.bak; return # üst üste durmazlar
		else:
			git(emir.y, "emir"); bakis = emir.bak
			if yol_p.is_empty() and uzak(emir.y) > 4: emir = {}; bakis = Vector3.INF
			else: return
	if _silah_ara(n): return
	if p.tk == "A": _saldir(n)
	else: _savun(n)
# yakındaki daha iyi silahı almaya gider
var _ara_t := 0.0
func _silah_ara(n: float) -> bool:
	if he or n < _ara_t or mac.faz == "don" or Botlar.iyi(p.bir) or p.c4 and mac.son - n < 40: return false
	var en := {}; var eu := 10.0
	for d in mac.yer.values():
		var S := Ayar.silah(d.s)
		if S.yuva != 1 or n < d.bas or p.bir and S.fiyat < Ayar.silah(p.bir.s).fiyat + 600: continue
		var q := uzak(d.p)
		if q < eu: eu = q; en = d
	if en.is_empty(): _ara_t = n + 1.0; return false
	if eu < 1.6: mac.mesaj(p.id, {"t": "al", "id": en.id}); return false
	git(en.p, "silah%d" % en.id)
	if yol_p.is_empty(): _ara_t = n + 6; return false # yol yok
	return true
func _yakin_bot(tk: String, q: Vector3) -> Mac.Kisi: # bu noktaya en yakın canlı bot
	var en: Mac.Kisi = null; var eu := INF
	for k: Mac.Kisi in mac.kisiler.values():
		if k.bot and k.canli and k.tk == tk and k.y.distance_squared_to(q) < eu: eu = k.y.distance_squared_to(q); en = k
	return en
func _saldir(n: float) -> void:
	var c: Dictionary = mac.c4; var t: Dictionary = u.tahta.A
	if mac.faz == "kurulu":
		if c.son - n < 7.5 and uzak(c.p) < 24: git(Harita.DOGUS.A[0], "kac"); return
		if c.d == "coz":
			el.bomba(n, c.p); git(c.p, "engelle"); return
		if kors.get("t") != c.son: kors = {"y": pusu(c.p, 5, 13), "t": c.son}
		el.bomba(n, c.p); git(kors.y, "koru"); return
	if c.d == "yer" and _yakin_bot("A", c.p) == p: git(c.p, "bomba"); return
	var ic := Harita.alan(p.y); var L: Array = Harita.ROTA[t.hedef]; var ro: Array = L[rota_no % L.size()]
	if p.c4 and ic and (ic == t.hedef or kur_yer != Vector3.INF):
		if kur_yer == Vector3.INF: kur_yer = u.kurulacak(ic)
		if uzak(kur_yer) < .7 or c.d == "kur":
			dur(); kul = he == null or c.d == "kur" and n - c.bas > 1.9; return
		git(kur_yer, "kur"); return
	if rota_i < ro.size():
		var top: int = Harita.TOPLAN[t.hedef][rota_no % L.size()]
		if mac.son - n < 32 and p.c4: rota_i = ro.size(); _saldir(n); return
		if rota_i == top and not t.git: # birlikte girmek için toplanma yerinin çevresinde bekler
			if yer.get("tur") != mac.tur: yer = {"y": pusu(ro[top], .5, 4.5), "tur": mac.tur, "t": INF}
			hazir = uzak(yer.y) < 1.5; bakis = ro[top + 1]; yavas = uzak(yer.y) < 6; git(yer.y, "toplan"); return
		if hazir: hazir = false; yer = {}; bekle = randf_range(2.6, 4.2) if p.c4 else randf() * 2.2 # sırayla girerler, bomba arkadan gelir
		var q: Vector3 = ro[rota_i]
		if Vector2(q.x - p.y.x, q.z - p.y.z).length() < 2.2 and absf(q.y - p.y.y) < 1.5 or rota_i == top and yer.is_empty() and uzak(q) < 7: rota_i += 1; _saldir(n); return
		if t.git and rota_i >= top and uzak(Harita.alan_orta(t.hedef)) < 31: el.giris(n, t.hedef)
		bakis = Vector3.INF; git(q, "rota%d%s" % [rota_i, t.hedef]); return
	if p.c4: kur_yer = u.kurulacak(t.hedef); git(kur_yer, "kur"); return
	bakis = Vector3.INF
	if yer.get("tur") != mac.tur or n > yer.t: yer = {"y": pusu(Harita.alan_orta(t.hedef), 2, 9), "tur": mac.tur, "t": n + randf_range(6, 12)}
	git(yer.y, "alan")
func _savun(n: float) -> void:
	var c: Dictionary = mac.c4
	if mac.faz == "kurulu":
		var d := uzak(c.p); var sur: float = Ayar.v.sure.kit if p.kit else Ayar.v.sure.coz; var kal: float = c.son - n; var cozen: int = c.kim if c.d == "coz" else 0
		if kal < sur - .3 and cozen == 0 and d < 24: git(Harita.DOGUS.S[0], "kac"); return
		var bizim := mac.hepsi("S", true); var sart := mac.hepsi("A", true).is_empty() or kal < sur + 12 or cozen == p.id or bizim.filter(func(q): return uzak_y(q.y, c.p) < 13).size() >= mini(2, bizim.size()) # tek başına dalmaz
		if sart and _yakin_bot("S", c.p) == p and cozen in [0, p.id]:
			if d < 1.15: dur(); kul = he == null or kal < sur + 2.5; return
			git(c.p, "coz"); return
		if kors.get("t") != c.son: kors = {"y": pusu(c.p, 4, 11), "t": c.son}
		el.bomba(n, c.p); git(kors.y, "cevre"); return
	var al: Dictionary = u.tahta.S.al; var kend: float = al[gorev].k if al.has(gorev) and n - al[gorev].t < 5 else 0.0
	for k in al:
		if k != gorev and al[k].k - kend > KAY and n - al[k].t < 5 and n > kaydi and randf() < .35: gorev = k; tut_no = -1; kaydi = n + 9; break
	var T: Array = Harita.TUT[gorev]
	if tut_no < 0 or n > tut_t:
		var dolu := u.l.values().filter(func(b: Bot): return b != self and b.gorev == gorev and b.p.canli and b.p.tk == "S").map(func(b: Bot): return b.tut_no); var bos := range(T.size()).filter(func(i): return not dolu.has(i)); tut_no = bos.pick_random() if bos else randi() % T.size(); tut_t = n + randf_range(14, 30)
	var q: Array = T[tut_no]; bakis = q[1]
	if vardi and uzak(q[0]) < 2: el.tut(n, q[1], maxf(kend, 9.0 if n > erken else 0.0)); erken = INF if n > erken else erken
	yavas = uzak(q[0]) < 5 and mac.son - n < 80 and randf() < .5; git(q[0], "tut%s%d" % [gorev, tut_no])
# çevrede beklenecek yer: c'yi gören, sırtı duvara yakın bir nokta
func pusu(c: Vector3, a: float, b: float) -> Vector3:
	var en := c; var ep := -1.0
	for i in 40:
		var t := randf() * TAU; var r := randf_range(a, b); var j := yol.yakin(c + Vector3(cos(t) * r, 0, sin(t) * r), 2)
		if j < 0 or absf(yol.nokta[j].y - c.y) > 3.2: continue
		var q := yol.nokta[j]; var s: float = (3.0 if w.gorur(q + Vector3(0, 1.5, 0), c + Vector3(0, .6, 0)) else 0.0) + [1.6, 2.6, 1.6, .6, 0, 0, 0, 0, 0, 0][yol.uzak[j]] + randf() * 1.5
		if s > ep: ep = s; en = q
	return en
# ---- silah ----
func _silah_sec(n: float, uz: float) -> Variant:
	var b = p.bir; var i = p.iki; var s: Variant = b if b and (b.m > 0 or b.y > 0) else i
	if b and b.m == 0 and he and uz < 16 and i and i.m > 0: s = i
	if s == null or s.m == 0 and s.y == 0: p.sil = "bicak"; return null
	if p.sil != s.s: p.sil = s.s; cek_bit = n + Ayar.silah(s.s).cek; dol_bit = 0; isi = 0; at_s = 0
	return s
func _ates(n: float, dt: float) -> void:
	var uz := uzak(he.y) if he else 99.0; var e = _silah_sec(n, uz); durb = false
	if e == null:
		if he and uz < 1.75 and n > ates_t and absf(angle_difference(yaw, hed_aci.x)) < .5: ates_t = n + randf_range(.52, .72); mac.mesaj(p.id, {"t": "bic", "agir": false, "h": he.id})
		return
	var s := Ayar.silah(e.s); isi = maxf(0, isi - dt * s.sap[4] * 6 / maxf(.2, s.top))
	if n - ates_t > .35: at_s = maxf(0, at_s - dt * 22)
	var tek: bool = s.has("tekTek")
	if dol_bit > 0:
		if n < dol_bit:
			if not (tek and he and e.m > 0): return
			dol_bit = 0
		else:
			e.m = e.m + 1 if tek else int(s.sar); e.y -= 1; dol_bit = n + s.dol if tek and e.m < s.sar and e.y > 0 and he == null else 0.0
	if e.m <= 0 or he == null and e.m < s.sar * (.75 if tek else .3) and n - son_g > 1.8:
		if e.y > 0: dol_bit = n + s.dol + (.25 if tek else 0.0)
		return
	durb = s.has("durbun") and he != null and uz > 7
	if he == null or n < ilk or n < cek_bit or mac.faz == "don" or n < ates_t or n < sbek: return
	var tol := atan(.42 * z.tol / maxf(1, uz)) + .008; var hv := Vector2(g.h.x, g.h.z).length()
	if absf(angle_difference(yaw, hed_aci.x)) > tol or absf(hed_aci.y - pitch) > tol * 1.3 or durb and hv > 1.2: return
	var sp := Ayar.sapma(s, g.cuk, g.yer, hv / (s.hiz * Ayar.U), durb, isi) + (.002 if uz > 20 else 0.0); var d: Array = s.desen[mini(s.desen.size() - 1, int(at_s))] if s.has("desen") else [0, 0]; var kt := deg_to_rad(1 - minf(.92, .45 + z.kon * .08))
	var o := g.y + Vector3(0, g.goz, 0); var t := Isabet.tetik(w, mac.kisiler.values().filter(func(q): return q.canli and mac.dusman(p, q)), o, yaw - d[0] * kt, pitch + d[1] * kt, s, sp); mac.atis(p, {"s": e.s, "o": o, "iz": t.iz, "vur": t.vur}); isi += s.sap[4]; at_s += 1
	var ar: float = 60.0 / s.rpm; ates_t = (ates_t if n - ates_t < dt * 1.5 else n) + (ar if s.has("oto") else ar * randf_range(1.15, 1.65) * (.6 + z.ara * .4) + (.09 * z.ara if uz > 14 else 0.0))
	if s.has("oto"):
		if seri <= 0: seri = roundi(randf_range(9, 19) if uz < 8 else randf_range(4, 9) if uz < 18 else randf_range(2, 5))
		seri -= 1
		if seri <= 0: sbek = n + randf_range(.17, .59 if uz > 18 else .39) * z.ara
# ---- her adım ----
func tik(n: float, dt: float) -> void:
	if not p.canli: return
	if sat_t > 0 and (n > sat_t or mac.faz != "don"): sat_t = 0; u.satin_al(p)
	if mac.faz in ["don", "bekle", "bitti"]:
		if n > bak_t: bak_t = n + randf_range(1.2, 3.0); bak_yaw = p.yaw + randf_range(-.5, .5)
		_don(bak_yaw, 0.0, 2.5, dt); _yaz(); return
	if n > alg_t: alg_t = n + randf_range(.09, .13); _algila(n)
	if n > kar_t and u.sira(): kar_t = n + randf_range(.26, .38); _karar(n)
	bekle = maxf(0, bekle - dt)
	if el.tik(n): _don(el.i.yaw, el.i.pitch, 9.0, dt)
	else: _bak(n, dt); _ates(n, dt)
	if p.canli: _yurut(n, dt); _yaz()
func _don(iy: float, ip: float, hiz: float, dt: float, kat := 1.0) -> void:
	var mx: float = deg_to_rad(z.don) * dt * kat; var k := minf(1, dt * hiz); var dy := angle_difference(yaw, iy)
	yaw = wrapf(yaw + clampf(dy * k + signf(dy) * minf(absf(dy), .004), -mx, mx), -PI, PI); pitch = clampf(pitch + clampf((ip - pitch) * k, -mx, mx), -1.4, 1.4)
func _bak(n: float, dt: float) -> void:
	var goz := g.y + Vector3(0, g.goz, 0); var iy := yaw; var ip := 0.0
	if n < p.kor: iy = yaw + sin(n * 5.9) * .4
	elif he:
		if n > nis_t: nis_t = n + randf_range(.26, .56); var a := randf() * TAU; nis_h = Vector2(cos(a) * randf(), sin(a) * randf() * .6) * z.hata * (z.sap if p.tk == "S" and vardi else 1.0)
		nis = nis.lerp(nis_h, minf(1, dt * z.kon)); var d := he.y + Vector3(0, ((1.17 if kafa else .8) if he.egik else (1.64 if kafa else 1.12)), 0) - goz; var uz := Vector2(d.x, d.z).length()
		hed_aci = Vector2(atan2(-d.x, -d.z), atan2(d.y, maxf(.3, uz))); var f := deg_to_rad(minf(1, 9 / maxf(3, uz) + .25)); iy = hed_aci.x + nis.x * f; ip = hed_aci.y + nis.y * f
	elif el.kac and n > el.kac.bas and n < el.kac.son: var fy := yon(el.kac.y); _don(fy + 1.95 * (signf(angle_difference(fy, yaw)) if absf(angle_difference(fy, yaw)) > .02 else 1.0), 0.0, 14.0, dt, 2.6); return # flaştan başını çevirir
	elif son_kon and n - son_kon.t < (3.2 if son_kon.kesin else 1.8):
		if son_kon.kesin and n - son_kon.t > .5 and n - son_kon.t < 1.3 and randf() < dt * 1.6: el.iz_surdu(n, son_kon.y)
		iy = yon(son_kon.y); ip = atan2(son_kon.y.y + 1.3 - goz.y, maxf(2, uzak(son_kon.y)))
	elif not vardi and yi < yol_p.size(): # yolda ileriye bakar
		var a := g.y; var kal := 6.0; var i := yi; var h := yol_p[yi]
		while i < yol_p.size() and kal > 0: var b := yol_p[i]; var s: float = a.distance_to(b); h = b if s <= kal else a.lerp(b, kal / s); kal -= s; a = b; i += 1
		var d := h + Vector3(0, 1.5, 0) - goz
		if Vector2(d.x, d.z).length() > .8: iy = atan2(-d.x, -d.z); ip = atan2(d.y, Vector2(d.x, d.z).length()) * .6
	else:
		if n > bak_t:
			bak_t = n + randf_range(1.3, 3.5); var b: Vector3 = mac.c4.p if mac.faz == "kurulu" else bakis if bakis != Vector3.INF else p.y + Vector3(randf_range(-10, 10), 0, randf_range(-10, 10))
			bak_yaw = yon(b) + randf_range(-.5, .5) * (.5 if bakis != Vector3.INF else 1.6)
		iy = bak_yaw
	_don(iy, ip, 11.0 if he else 6.0, dt)
func _yurut(n: float, dt: float) -> void:
	var ist := Vector3.ZERO; var zip := false; var com := false; var yv := false; var s := Ayar.silah(p.sil)
	if he and bicakli():
		ist = _yolda(n)
		if ist == Vector3.ZERO and uzak(he.y) > 1: ist = he.y - p.y
	elif he and n > ilk - .25 and not kul: # çatışma: ateş ederken durur, arada yana kayar
		var uz := uzak(he.y); var uzun: bool = s.tur in ["tufek", "nisanci"]
		if n > yan_t: yan_t = n + randf_range(.28, .90); yan = 0.0 if uzun and uz > 9 and randf() < .62 else [-1.0, 1.0].pick_random(); comel = n + .7 if uz > 9 and randf() < .22 else 0.0
		if s.tur == "smg" or not ((s.has("oto") or uzun) and n - ates_t < .06 and uz > 7): ist = Vector3(cos(yaw), 0, -sin(yaw)) * yan
		if s.tur == "pompali" and uz > 5: ist += Vector3(-sin(yaw), 0, -cos(yaw))
		com = n < comel
		if ist != Vector3.ZERO: # uçurumdan düşmesin
			var q := g.y + ist.normalized() * .7
			if w.gorur(q + Vector3(0, .6, 0), q - Vector3(0, 1.1, 0)): ist = Vector3.ZERO; yan = -yan
	elif kul: com = true
	elif el.mesgul(): pass # durup atar
	elif n < p.kor: ist = Vector3(cos(yaw), 0, -sin(yaw)) * yan * .5; com = p.id % 2 == 0 # gözü görmezken sokulmaz
	elif bekle <= 0: ist = _yolda(n); zip = ist.y > 0; yv = yavas
	if mac.bomb.ates: # alevin içinden kaçar, önündekine girmez
		if mac.bomb.yaniyor(g.y, .85): ist = mac.bomb.kacis(g.y); com = false; yv = false
		elif ist != Vector3.ZERO and mac.bomb.yaniyor(g.y + Vector3(ist.x, 0, ist.z).normalized() * .95, .85): ist = Vector3.ZERO; zip = false; tak = 0; tak_t = n + .45
	ist.y = 0; ist = ist.limit_length(1); var on := Vector3(-sin(yaw), 0, -cos(yaw))
	g.adim({"ileri": ist.dot(on), "yan": ist.dot(Vector3(cos(yaw), 0, -sin(yaw))), "zipla": zip, "comel": com, "yuru": yv, "kilit": false, "yaw": yaw, "azami": (s.hizD if durb and s.has("hizD") else s.hiz) * Ayar.U}, dt); g.kay = Vector3.ZERO
	if g.dusus > 0:
		var d := g.dusus; g.dusus = 0; mac.mesaj(p.id, {"t": "dus", "h": d})
		if not p.canli: return
	for q: Mac.Kisi in mac.kisiler.values(): # iç içe geçmesinler
		if q == p or not q.canli or absf(q.y.y - g.y.y) > 1.5: continue
		var d := Vector3(g.y.x - q.y.x, 0, g.y.z - q.y.z); var l := d.length()
		if l < .72 and l > .001: g._tara(g.y, d / l * minf(.72 - l, dt * 2.2)); g.y += g._git
# yoldaki sıradaki köşeye doğru yön; y > 0 ise zıplar. Vardıysa sıfır
func _yolda(n: float) -> Vector3:
	while yi < yol_p.size():
		var d := yol_p[yi] - g.y
		if Vector2(d.x, d.z).length() < (.5 if yi == yol_p.size() - 1 else .4) and absf(d.y) < .8: yi += 1
		else: break
	vardi = yi >= yol_p.size()
	if vardi: tak = 0; return Vector3.ZERO
	var y := yol_p[yi] - g.y; y.y = 0; y = y.normalized()
	if n > tak_t: # ilerlemiyorsa: zıpla, başka yoldan dene, rastgele kaç
		tak = tak + 1 if Vector2(g.y.x - tak_y.x, g.y.z - tak_y.z).length() < .25 else maxi(0, tak - 1); tak_y = g.y; tak_t = n + .45
		if tak == 0 and g.yer and absf(yol_p[yi].y - g.y.y) < 1.2 and randf() < .5 and not yol.duz(g.y, yol_p[yi]) and hedef: _yeniden(p.id) # itildi ya da savruldu
		elif tak == 4: u.takildi(g.y); _yeniden(randi() % 97)
		elif tak > 7: tak = 0; kac_t = n + .5; var a := randf() * TAU; kac_yon = Vector3(cos(a), 0, sin(a))
	if n < kac_t: y = kac_yon
	if tak >= 2 and g.yer and randf() < .08: y.y = 1
	return y
func _yeniden(cesit: int) -> void:
	if hedef: var h := hedef; hedef = {}; var t := tak; git(h.y, h.neden, cesit); tak = t
func _yaz() -> void:
	p.y = g.y; p.h = g.h; p.yaw = yaw; p.pitch = pitch; p.cuk = g.cuk; p.egik = g.egik; p.yerde = g.yer; p.kul = kul; p.dol = dol_bit > 0; p.durb = int(durb); p.eld = el.eld; p.kon_t = mac.simdi.call()
