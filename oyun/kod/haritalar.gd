class_name Haritalar
extends RefCounted
# Oynanabilen haritalar. ad: menüde görünen, buyuk: yükleme ekranı ve skor tablosu. veri(): oyun noktaları (bkz. Harita.sec)
static var HEPSI := {"tashan": {"ad": "Taşhan", "buyuk": "TAŞHAN", "veri": HrTashan.veri},
	"kampus": {"ad": "Kampüs", "buyuk": "KAMPÜS", "veri": HrKampus.veri},
	"halic": {"ad": "Haliç", "buyuk": "HALİÇ", "veri": HrHalic.veri}}
const GIZLI := ["kampus"] # yapımı süren haritalar: menüde çıkmaz, pakete girmez (export_presets.cfg)
static func acik() -> Array: return HEPSI.keys().filter(func(a): return not a in GIZLI)
