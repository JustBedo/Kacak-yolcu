class_name Dunya
# Harita sorguları: ışın, delinen duvarın kalınlığı, görüş, malzeme
const MERMI := 4 # yalnız mermi ve bombanın çarptığı ince ayrıntılar
const KATI := 1 | MERMI
const MAL := { # del: merminin geçebileceği pay, ses: adım/isabet sesi, iz: mermi izi türü, toz: çarpma tozunun rengi
	"tas": {"del": .25, "ses": "tas", "iz": "tas", "toz": Color(.63, .57, .48)},
	"siva": {"del": .25, "ses": "tas", "iz": "siva", "toz": Color(.74, .69, .60)},
	"tugla": {"del": .25, "ses": "tas", "iz": "tas", "toz": Color(.55, .36, .27)},
	"kiremit": {"del": .5, "ses": "tas", "iz": "tas", "toz": Color(.58, .33, .23)},
	"toprak": {"del": .2, "ses": "kum", "iz": "toprak", "toz": Color(.47, .37, .27)},
	"cim": {"del": .2, "ses": "kum", "iz": "toprak", "toz": Color(.33, .30, .20)},
	"ahsap": {"del": .8, "ses": "ahsap", "iz": "ahsap", "toz": Color(.52, .40, .27)},
	"metal": {"del": .45, "ses": "metal", "iz": "metal", "toz": Color(.35, .34, .33)},
	"kumas": {"del": 1.0, "ses": "kum", "iz": "", "toz": Color(.55, .52, .47)},
	"cam": {"del": 1.0, "ses": "cam", "iz": "cam", "toz": Color(.8, .85, .88)},
	"yaprak": {"del": 1.0, "ses": "kum", "iz": "", "toz": Color(.25, .33, .13)},
	"su": {"del": 1.0, "ses": "su", "iz": "", "toz": Color(.7, .78, .8)},
}
var uzay: PhysicsDirectSpaceState3D
var rid: RID # gövdelerin gireceği fizik alanı
var _q := PhysicsRayQueryParameters3D.new()
var _n := PhysicsPointQueryParameters3D.new()
func _init(u: PhysicsDirectSpaceState3D, r := RID()) -> void: uzay = u; rid = r; _q.collision_mask = KATI; _n.collision_mask = KATI
# boş sözlük: engel yok. Değilse position, normal, collider
func isin(a: Vector3, b: Vector3) -> Dictionary: _q.from = a; _q.to = b; return uzay.intersect_ray(_q)
func gorur(a: Vector3, b: Vector3) -> bool: return isin(a, b).is_empty()
func dolu(p: Vector3) -> bool: _n.position = p; return not uzay.intersect_point(_n, 1).is_empty()
static func malzeme(o: Dictionary) -> String: return o.collider.get_meta(&"m", "tas") if o else ""
static func mal(m: String) -> Dictionary: return MAL.get(m, MAL.tas) # ışın bir yere çarpmadıysa malzeme boştur
# ayağın altındaki malzeme: gövdenin ortası boşluktaysa (basamağın, sandığın kenarı) köşelerinin altına da bakılır
func zemin(y: Vector3) -> String:
	for k in [Vector3.ZERO, Vector3(.33, 0, .33), Vector3(-.33, 0, -.33), Vector3(.33, 0, -.33), Vector3(-.33, 0, .33)]:
		var o := isin(y + k + Vector3(0, .3, 0), y + k - Vector3(0, .4, 0))
		if o: return malzeme(o)
	return "tas"
# o: çarpma sonucu, d: merminin yönü. En çok azami metre bakılır; aşıyorsa INF
func kalinlik(o: Dictionary, d: Vector3, azami: float) -> float:
	var p: Vector3 = o.position; var u := .03
	while true:
		var q := p + d * u
		if not dolu(q):
			var g := isin(q, p); return p.distance_to(g.position) if g else u
		if u >= azami: return INF
		u = minf(azami, u * 1.35 + .02)
	return INF
