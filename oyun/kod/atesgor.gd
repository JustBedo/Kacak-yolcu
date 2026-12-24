class_name AtesGor
extends Node3D
# Yerdeki yangının görüntüsü: alev dilleri, kor, duman, titreyen ışık, yanık izi
var id := 0
var ef: Efekt
var bas := 0.0
var son := 0.0
var alev: Array # [[yer, gecikme]]
var _d: MultiMeshInstance3D
var _m: ShaderMaterial
var _i: Array[OmniLight3D] = []
var _kor := 0.0
var _dum := 0.0
var _sonuk := {}
var _yanik := [] # sırası gelince yere düşecek yanık izleri: [an, yer]
var ses: AudioStreamPlayer3D
const DIL := 5 # alev başına dil; ilki yere yakın, geniş ve alçak
func _init(m: Dictionary, e: Efekt, t: float) -> void:
	id = m.id; ef = e; bas = t; son = m.son; alev = m.alev; var L := []; var sure := son - bas; var orta := Vector3.ZERO
	for q in alev:
		orta += q[0]; var u: float = q[1]
		L.append([q[0] + Vector3(0, -.04, 0), randf_range(1.25, 1.7), randf_range(.30, .46), randf(), 0.0])
		for i in DIL - 1: var a := randf() * TAU; var r := randf_range(.05, .38) if i else 0.0; var kc := randf_range(.75, 1.15) * (1.25 if i == 0 else .85) * (1.15 - u * .28); L.append([q[0] + Vector3(cos(a) * r, -.03, sin(a) * r), .62 * kc, 1.12 * kc, randf(), randf_range(-.16, .16)])
	orta /= alev.size(); _d = Alaz.diller(L, false, 1.0, 2.1); _m = _d.material_override; _d.top_level = true; add_child(_d); _d.global_transform = Transform3D.IDENTITY; _d.sorting_offset = 1.0
	for i in L.size(): var c := Color(L[i][3], alev[i / DIL][1], sure - randf() * .9 - alev[i / DIL][1] * .4, L[i][4]); _d.multimesh.set_instance_custom_data(i, c)
	for i in 3:
		var l := OmniLight3D.new(); l.light_color = Color(1, .50, .17); l.omni_range = 8.5; l.omni_attenuation = 1.25; l.light_energy = 0; l.shadow_enabled = i == 0; l.light_cull_mask = 0xFFFFF; var u := alev[(alev.size() - 1) * (i + 1) / 4][0] as Vector3; l.position = (orta.lerp(u, .8) if i else orta) + Vector3(0, .75, 0); add_child(l); _i.append(l)
	var N := w_normal(alev[0][0]); e.iz(alev[0][0], N, "d_yanik", 3.0, false, randf() * TAU)
	for i in range(2, alev.size(), 3): _yanik.append([alev[i][1] + .8, alev[i][0]])
func w_normal(p: Vector3) -> Vector3: var o := ef.w.isin(p + Vector3(0, .2, 0), p - Vector3(0, .3, 0)); return o.normal if o else Vector3.UP
func sondur(l: Array, t: float) -> void:
	for i in l:
		if i >= alev.size() or _sonuk.has(i): continue
		_sonuk[i] = true
		for j in DIL: var c := _d.multimesh.get_instance_custom_data(i * DIL + j); c.b = minf(c.b, t - bas + randf_range(.5, .9)); _d.multimesh.set_instance_custom_data(i * DIL + j, c)
		if randf() < .5: ef.at("duman", alev[i][0] + Vector3(0, .3, 0), Vector3(randf_range(-.3, .3), randf_range(.5, 1.2), randf_range(-.3, .3)), Color(.55, .54, .52, .6), .28, 1.4)
	if _sonuk.size() >= alev.size(): son = minf(son, t + 1.0)
func guncelle(t: float, dt: float) -> bool:
	if t >= son + .4: return false
	var u := t - bas; _m.set_shader_parameter(&"saat", u); var canli := 1 - float(_sonuk.size()) / alev.size(); var g := clampf(u / .7, 0, 1) * clampf((son - t) / .9, 0, 1) * (.35 + .65 * canli)
	for i in 3: _i[i].light_energy = g * (2.6 + .8 * sin(u * 17 + i * 2.1) + .5 * sin(u * 29 + i * 4.7) + .3 * sin(u * 53 + i)) * (.85 if i == 0 else .55); _i[i].visible = g > .01
	if ses: ses.volume_db = linear_to_db(clampf(g * 1.1, .001, 1))
	while _yanik and u > _yanik[0][0]: var q: Array = _yanik.pop_front(); ef.iz(q[1], w_normal(q[1]), "d_yanik", randf_range(1.6, 2.5), false, randf() * TAU)
	if g > .1:
		_kor -= dt; _dum -= dt
		if _kor <= 0: _kor = .035; var q := _sec(u); if q.is_finite(): ef.at("kor", q + Vector3(randf_range(-.35, .35), randf_range(.2, .8), randf_range(-.35, .35)), Vector3(randf_range(-.8, .8), randf_range(1.2, 3.6), randf_range(-.8, .8)), Color(9, 2.6, .35, 1), randf_range(.012, .026), randf_range(.7, 1.9))
		if _dum <= 0: _dum = .11; var q := _sec(u); if q.is_finite(): var k := randf_range(.05, .10); ef.at("kurum", q + Vector3(randf_range(-.2, .2), randf_range(.9, 1.3), randf_range(-.2, .2)), Vector3(randf_range(-.2, .2), randf_range(1.2, 2.0), randf_range(-.2, .2)), Color(k, k * .96, k * .92, randf_range(.16, .30)), randf_range(.22, .40), randf_range(1.6, 2.6))
	return true
func _sec(u: float) -> Vector3:
	var i := randi() % alev.size(); return alev[i][0] if not _sonuk.has(i) and u > alev[i][1] else Vector3.INF
