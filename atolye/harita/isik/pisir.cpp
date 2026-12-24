// Işık haritası pişirici: gökyüzü ışığı, güneşin ve fenerlerin duvarlardan sekmesi. Embree ile ışın izler, sekmeler önceki turun haritasından okunur.
// Girdi/çıktı düz ikili dizilerdir (isik.py yazar ve okur). g++ -O3 -march=native -std=c++17 pisir.cpp -o pisir -lembree4 -lpthread
#include <embree4/rtcore.h>
#include <atomic>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <thread>
#include <vector>
using namespace std;
struct V { float x, y, z; };
static inline V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
static inline V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
static inline V operator*(V a, float s) { return {a.x * s, a.y * s, a.z * s}; }
static inline V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
static inline V &operator+=(V &a, V b) { a.x += b.x; a.y += b.y; a.z += b.z; return a; }
static inline float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
static inline float boy(V a) { return sqrtf(dot(a, a)); }
static inline V birim(V a) { float l = boy(a); return l > 1e-12f ? a * (1 / l) : V{0, 1, 0}; }
static inline float parlak(V a) { return a.x * .2126f + a.y * .7152f + a.z * .0722f; }
template <class T> vector<T> oku(const string &y) { FILE *f = fopen(y.c_str(), "rb"); if (!f) { fprintf(stderr, "yok: %s\n", y.c_str()); exit(1); } fseek(f, 0, SEEK_END); size_t n = ftell(f) / sizeof(T); rewind(f); vector<T> v(n); if (fread(v.data(), sizeof(T), n, f) != n) exit(1); fclose(f); return v; }
template <class T> void yaz(const string &y, const vector<T> &v) { FILE *f = fopen(y.c_str(), "wb"); fwrite(v.data(), sizeof(T), v.size(), f); fclose(f); }
static uint32_t karis(uint32_t x) { x ^= x >> 16; x *= 0x7feb352du; x ^= x >> 15; x *= 0x846ca68bu; x ^= x >> 16; return x; }
static inline float ters2(uint32_t b) { b = (b << 16) | (b >> 16); b = ((b & 0x55555555u) << 1) | ((b & 0xAAAAAAAAu) >> 1); b = ((b & 0x33333333u) << 2) | ((b & 0xCCCCCCCCu) >> 2); b = ((b & 0x0F0F0F0Fu) << 4) | ((b & 0xF0F0F0F0u) >> 4); b = ((b & 0x00FF00FFu) << 8) | ((b & 0xFF00FF00u) >> 8); return float(b) * 2.3283064365386963e-10f; }
struct Malz { V alb; float gecir; int tur; float bos[3]; }; // tur 0 örtücü, 1 yaprak (saydam doku), 2 gölge kabuğu, 3 derz (ışığını yandaki taşlardan alır)
struct Fener { V yer; V renk; float menzil; float bos; };
struct Ayar { int W, H, sekme, ara, son, gw, gh, aw, ah, golge; float gyon[3], grenk[3]; float gokguc, otele; };
static Ayar A; static vector<V> P, N; static vector<float> UV2, UV, RK; static vector<int32_t> T; static vector<int32_t> MI, ES; static vector<Malz> M; static vector<Fener> F; static vector<V> GOK; static vector<uint8_t> ALFA; static vector<float> SON;
static RTCScene sc; static int nT;
struct Lek { int32_t t; float u, v; }; // ışık haritası noktası: üçgen ve ağırlık merkezi
static vector<Lek> L; static vector<V> LP, LN, LG; static vector<int32_t> idx; static vector<V> B, Bd; static vector<V> D0; static vector<uint8_t> gecerli;
template <class Fn> void kos(size_t n, size_t adim, Fn fn, const char *ad) {
	auto t0 = chrono::steady_clock::now(); atomic<size_t> i{0}; int k = max(1u, thread::hardware_concurrency()); vector<thread> th;
	for (int t = 0; t < k; t++) th.emplace_back([&, t] { for (;;) { size_t a = i.fetch_add(adim); if (a >= n) break; fn(a, min(n, a + adim)); } });
	for (auto &x : th) x.join();
	printf("%s %.1f sn\n", ad, chrono::duration<double>(chrono::steady_clock::now() - t0).count()); fflush(stdout);
}
static inline V gok(V d) { // gök dokusu: oyundaki dönüşle aynı
	float u = atan2f(d.x, -d.z) / (2 * float(M_PI)); u -= floorf(u); float v = acosf(max(-1.f, min(1.f, d.y))) / float(M_PI); int x = min(A.gw - 1, int(u * A.gw)), y = min(A.gh - 1, int(v * A.gh)); return GOK[y * A.gw + x];
}
static inline bool saydam(int t, float u, float v) { // yaprak dokusunun boş yeri mi
	const int32_t *q = &T[t * 3]; float a = 1 - u - v, x = UV[q[0] * 2] * a + UV[q[1] * 2] * u + UV[q[2] * 2] * v, y = UV[q[0] * 2 + 1] * a + UV[q[1] * 2 + 1] * u + UV[q[2] * 2 + 1] * v; y = -y; x -= floorf(x); y -= floorf(y); return ALFA[min(A.ah - 1, int(y * A.ah)) * A.aw + min(A.aw - 1, int(x * A.aw))] < 128;
}
struct Vur { int t; float u, v, d; bool arka; };
static inline Vur isin(V o, V d, float son = 1e9f) {
	RTCRayHit r; float bas = 1e-4f;
	for (int k = 0; k < 40; k++) {
		r.ray.org_x = o.x; r.ray.org_y = o.y; r.ray.org_z = o.z; r.ray.dir_x = d.x; r.ray.dir_y = d.y; r.ray.dir_z = d.z; r.ray.tnear = bas; r.ray.tfar = son; r.ray.mask = -1; r.ray.flags = 0; r.ray.time = 0; r.hit.geomID = RTC_INVALID_GEOMETRY_ID; r.hit.instID[0] = RTC_INVALID_GEOMETRY_ID; rtcIntersect1(sc, &r);
		if (r.hit.geomID == RTC_INVALID_GEOMETRY_ID) return {-1, 0, 0, son, false};
		int t = r.hit.primID; if (M[MI[t]].tur == 1 && saydam(t, r.hit.u, r.hit.v)) { bas = r.ray.tfar + 1e-3f; continue; }
		return {t, r.hit.u, r.hit.v, r.ray.tfar, r.hit.Ng_x * d.x + r.hit.Ng_y * d.y + r.hit.Ng_z * d.z > 0};
	}
	return {-1, 0, 0, son, false};
}
static inline bool kapali(V o, V d, float son) { Vur h = isin(o, d, son); return h.t >= 0; }
static inline V sahne(const Vur &h, V o, V d, bool &arka) { // vurulan yüzeyden gelen ışık
	arka = false; const Malz &m = M[MI[h.t]]; int t = h.t;
	if (m.tur == 2) { arka = true; return {0, 0, 0}; }
	if (m.tur == 1) { const int32_t *q = &T[t * 3]; float ac = (RK[q[0] * 2] + RK[q[1] * 2] + RK[q[2] * 2]) / 3; return m.alb * (1.7f * ac * ac + .25f); } // yapraklar: içleri loş
	if (h.arka) { if (ES[t] >= 0) t = ES[t]; else { arka = true; return {0, 0, 0}; } }
	const int32_t *q = &T[t * 3]; float u = h.u, v = h.v;
	if (t != h.t) { V p = o + d * h.d, a = P[q[0]], e1 = P[q[1]] - a, e2 = P[q[2]] - a, w = p - a; float d00 = dot(e1, e1), d01 = dot(e1, e2), d11 = dot(e2, e2), d20 = dot(w, e1), d21 = dot(w, e2), k = d00 * d11 - d01 * d01; if (fabsf(k) > 1e-20f) { u = (d11 * d20 - d01 * d21) / k; v = (d00 * d21 - d01 * d20) / k; } }
	float a = 1 - u - v, x = (UV2[q[0] * 2] * a + UV2[q[1] * 2] * u + UV2[q[2] * 2] * v), y = (UV2[q[0] * 2 + 1] * a + UV2[q[1] * 2 + 1] * u + UV2[q[2] * 2 + 1] * v); int X = min(A.W - 1, max(0, int(x))), Y = min(A.H - 1, max(0, int(y))); return B[size_t(Y) * A.W + X];
}
static inline void eksen(V n, V &t, V &b) { float s = copysignf(1.f, n.z), a = -1 / (s + n.z), c = n.x * n.y * a; t = {1 + s * n.x * n.x * a, s * c, -s * n.x}; b = {c, s + n.y * n.y * a, -n.y}; }
static const float CP = .7071068f, SP = .7071068f; // eğik normaller 45 derece
static const float PSI[3][2] = {{1, 0}, {-.5f, .8660254f}, {-.5f, -.8660254f}};
struct Top { V a, b[3]; };
static inline void feneriEkle(V p, V n, V t, V b, uint32_t h, Top *top, V &duz, bool yon) {
	for (size_t f = 0; f < F.size(); f++) {
		V w = F[f].yer - p; float d2 = dot(w, w); if (d2 > F[f].menzil * F[f].menzil) continue;
		float d = sqrtf(d2); V l = w * (1 / d); float nl = dot(n, l); if (nl <= 0 && !yon) continue;
		int gor = 0; const int K = 6; for (int k = 0; k < K; k++) { uint32_t q = karis(h + k * 7919u + uint32_t(f) * 104729u); V e = {float(q & 1023) / 1023 - .5f, float((q >> 10) & 1023) / 1023 - .5f, float((q >> 20) & 1023) / 1023 - .5f}; V g = F[f].yer + e * .16f - p; float gd = boy(g); if (!kapali(p, g * (1 / gd), gd - .20f)) gor++; }
		if (!gor) continue;
		float s = d2 / (F[f].menzil * F[f].menzil); s = max(0.f, 1 - s * s); V r = F[f].renk * (float(gor) / K * s * s / (d2 + .05f)); if (nl > 0) duz += r * nl;
		if (top) { if (nl > 0) top->a += r * nl; for (int i = 0; i < 3; i++) { V y = n * CP + (t * PSI[i][0] + b * PSI[i][1]) * SP; float c = dot(y, l); if (c > 0) top->b[i] += r * c; } }
	}
}
int main(int ac, char **av) {
	string K = string(av[1]) + "/"; A = oku<Ayar>(K + "ayar.bin")[0]; P = oku<V>(K + "p.bin"); N = oku<V>(K + "n.bin"); UV2 = oku<float>(K + "uv2.bin"); UV = oku<float>(K + "uv.bin"); RK = oku<float>(K + "renk.bin"); T = oku<int32_t>(K + "t.bin"); MI = oku<int32_t>(K + "mi.bin"); ES = oku<int32_t>(K + "es.bin"); M = oku<Malz>(K + "malz.bin"); F = oku<Fener>(K + "fener.bin"); GOK = oku<V>(K + "gok.bin"); ALFA = oku<uint8_t>(K + "alfa.bin"); vector<V> S = oku<V>(K + "sonda.bin"); nT = int(MI.size()); printf("%d köşe %d üçgen %zu fener %zu sonda, %dx%d\n", int(P.size()), nT, F.size(), S.size(), A.W, A.H); fflush(stdout);
	size_t W = A.W, H = A.H; L.assign(W * H, {-1, 0, 0}); vector<float> uz(W * H, 1e9f); // 1) ışık haritası noktalarını yüzeylere yerleştir
	for (int t = 0; t < nT; t++) {
		if (M[MI[t]].tur == 1 || M[MI[t]].tur == 2) continue;
		const int32_t *q = &T[t * 3]; float x[3], y[3]; for (int i = 0; i < 3; i++) x[i] = UV2[q[i] * 2], y[i] = UV2[q[i] * 2 + 1];
		float D = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0]); if (fabsf(D) < 1e-9f) continue;
		int x0 = max(0, int(floorf(min({x[0], x[1], x[2]}) - 1.2f))), x1 = min(A.W - 1, int(ceilf(max({x[0], x[1], x[2]}) + .7f))), y0 = max(0, int(floorf(min({y[0], y[1], y[2]}) - 1.2f))), y1 = min(A.H - 1, int(ceilf(max({y[0], y[1], y[2]}) + .7f)));
		for (int j = y0; j <= y1; j++) for (int i = x0; i <= x1; i++) {
			float px = i + .5f, py = j + .5f, u = ((px - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (py - y[0])) / D, v = ((x[1] - x[0]) * (py - y[0]) - (px - x[0]) * (y[1] - y[0])) / D, d = 0;
			if (u < 0 || v < 0 || u + v > 1) { // üçgenin en yakın noktası
				float eb = 1e9f, eu = 0, ev = 0; static const float KU[4] = {0, 1, 0, 0}, KV[4] = {0, 0, 1, 0};
				for (int e = 0; e < 3; e++) { int f = (e + 1) % 3; float dx = x[f] - x[e], dy = y[f] - y[e], l = dx * dx + dy * dy, s = l > 1e-12f ? max(0.f, min(1.f, ((px - x[e]) * dx + (py - y[e]) * dy) / l)) : 0, qx = x[e] + dx * s - px, qy = y[e] + dy * s - py, m = qx * qx + qy * qy; if (m < eb) { eb = m; eu = KU[e] + (KU[f] - KU[e]) * s; ev = KV[e] + (KV[f] - KV[e]) * s; } }
				d = sqrtf(eb); u = eu; v = ev; if (d > 1.05f) continue;
			}
			size_t k = size_t(j) * W + i; if (d < uz[k] - 1e-6f) { uz[k] = d; L[k] = {t, u, v}; }
		}
	}
	for (size_t k = 0; k < W * H; k++) if (L[k].t >= 0) idx.push_back(int32_t(k));
	size_t n = idx.size(); LP.resize(n); LN.resize(n); LG.resize(n); printf("%zu nokta (%.0f%%)\n", n, 100. * n / (W * H)); fflush(stdout);
	RTCDevice dv = rtcNewDevice(nullptr); sc = rtcNewScene(dv); rtcSetSceneBuildQuality(sc, RTC_BUILD_QUALITY_HIGH); RTCGeometry g = rtcNewGeometry(dv, RTC_GEOMETRY_TYPE_TRIANGLE); P.push_back({0, 0, 0}); rtcSetSharedGeometryBuffer(g, RTC_BUFFER_TYPE_VERTEX, 0, RTC_FORMAT_FLOAT3, P.data(), 0, 12, P.size() - 1); rtcSetSharedGeometryBuffer(g, RTC_BUFFER_TYPE_INDEX, 0, RTC_FORMAT_UINT3, T.data(), 0, 12, nT); rtcCommitGeometry(g); rtcAttachGeometry(sc, g); rtcReleaseGeometry(g); rtcCommitScene(sc);
	V gy = {A.gyon[0], A.gyon[1], A.gyon[2]}, gr = {A.grenk[0], A.grenk[1], A.grenk[2]}, gt, gb; eksen(gy, gt, gb); B.assign(W * H, {0, 0, 0}); D0.assign(n, {0, 0, 0}); vector<V> ALB(n); gecerli.assign(n, 1);
	kos(n, 4096, [&](size_t a, size_t b) { for (size_t i = a; i < b; i++) { // 2) doğrudan ışık: güneş ve fenerler
		Lek l = L[idx[i]]; const int32_t *q = &T[l.t * 3]; float w = 1 - l.u - l.v; V p = P[q[0]] * w + P[q[1]] * l.u + P[q[2]] * l.v, nn = birim(N[q[0]] * w + N[q[1]] * l.u + N[q[2]] * l.v), ng = birim(cross(P[q[1]] - P[q[0]], P[q[2]] - P[q[0]])); if (dot(ng, nn) < 0) ng = ng * -1; if (dot(nn, ng) < .25f) nn = ng; p = p + ng * A.otele; LP[i] = p; LN[i] = nn; LG[i] = ng; const Malz &m = M[MI[l.t]]; float kir = RK[q[0] * 2] * w + RK[q[1] * 2] * l.u + RK[q[2] * 2] * l.v, ton = RK[q[0] * 2 + 1] * w + RK[q[1] * 2 + 1] * l.u + RK[q[2] * 2 + 1] * l.v; ALB[i] = m.alb * ((.74f + .46f * ton) * (1 - .35f * kir));
		uint32_t h = karis(uint32_t(idx[i]) * 2654435761u); V dz = {0, 0, 0}; float ns = dot(nn, gy); bool ters = ns < 0; if (!ters || m.gecir > 0) { V o = ters ? p - ng * (2 * A.otele) : p; int gor = 0; for (int k = 0; k < A.golge; k++) { uint32_t e = karis(h + k * 31u); float r = sqrtf((k + .5f) / A.golge) * .010f, f = float(e & 65535) / 65536 * 6.2831853f; V d = birim(gy + gt * (r * cosf(f)) + gb * (r * sinf(f))); if (!kapali(o, d, 1e9f)) gor++; } dz = gr * (float(gor) / A.golge * (ters ? -ns * m.gecir * .55f : ns)); }
		V t, bb; eksen(nn, t, bb); V fe = {0, 0, 0}; feneriEkle(p, nn, t, bb, h, nullptr, fe, false); D0[i] = dz + fe; B[idx[i]] = ALB[i] * D0[i]; } }, "doğrudan");
	auto yay = [&](vector<V> &X) { // boş kenarlara komşu değer
		for (int g2 = 0; g2 < 2; g2++) { vector<pair<size_t, V>> e; for (int j = 0; j < A.H; j++) for (int i = 0; i < A.W; i++) { size_t k = size_t(j) * W + i; if (L[k].t >= 0 || (g2 && (X[k].x + X[k].y + X[k].z) > 0)) continue; V s = {0, 0, 0}; int m = 0; for (int a = -1; a <= 1; a++) for (int b = -1; b <= 1; b++) { int x = i + b, y = j + a; if (x < 0 || y < 0 || x >= A.W || y >= A.H) continue; V c = X[size_t(y) * W + x]; if (L[size_t(y) * W + x].t < 0 && !g2) continue; if (c.x + c.y + c.z > 0) s += c, m++; } if (m) e.push_back({k, s * (1.f / m)}); } for (auto &z : e) X[z.first] = z.second; } };
	yay(B); vector<V> SH(n * 4, V{0, 0, 0}); vector<float> arkaPay(n, 0);
	for (int tur = 0; tur <= A.sekme; tur++) { // 3) sekme turları; sonuncusu yönlü ve çok ışınlı
		bool son = tur == A.sekme; int ns = son ? A.son : A.ara; vector<V> yeni(n);
		kos(n, 1024, [&](size_t a, size_t b) { for (size_t i = a; i < b; i++) {
			V p = LP[i], nn = LN[i], t, bb; eksen(nn, t, bb); uint32_t h = karis(uint32_t(idx[i]) * 2654435761u + tur * 977u); float r1 = float(h & 65535) / 65536, r2 = float(h >> 16) / 65536; Top top = {{0, 0, 0}, {{0, 0, 0}, {0, 0, 0}, {0, 0, 0}}}; int ark = 0;
			for (int k = 0; k < ns; k++) {
				float u = (k + .5f) / ns + r1, v = ters2(k) + r2; u -= floorf(u); v -= floorf(v); float z = (sqrtf(1 + 8 * u) - 1) * .5f, r = sqrtf(max(0.f, 1 - z * z)), f = v * 6.2831853f, x = r * cosf(f), y = r * sinf(f); V d = t * x + bb * y + nn * z; if (dot(d, LG[i]) <= 0) { continue; }
				Vur vr = isin(p, d); V l; if (vr.t < 0) l = gok(d); else { bool ar; l = sahne(vr, p, d, ar); if (ar) { ark++; continue; } }
				float w = 2 / (z + .5f) / ns; top.a += l * (w * z); if (son) for (int e = 0; e < 3; e++) { float c = z * CP + (x * PSI[e][0] + y * PSI[e][1]) * SP; if (c > 0) top.b[e] += l * (w * c); }
			}
			arkaPay[i] = float(ark) / ns; yeni[i] = top.a;
			if (son) { V duz = {0, 0, 0}; feneriEkle(p, nn, t, bb, h, &top, duz, true); SH[i * 4] = top.a; for (int e = 0; e < 3; e++) SH[i * 4 + 1 + e] = top.b[e]; }
		} }, son ? "son tur" : "sekme");
		for (size_t i = 0; i < n; i++) gecerli[i] = arkaPay[i] < .30f && M[MI[L[idx[i]].t]].tur != 3; for (size_t i = 0; i < n; i++) B[idx[i]] = gecerli[i] ? ALB[i] * (D0[i] + yeni[i]) : V{0, 0, 0}; yay(B);
	}
	vector<V> PS(S.size() * 9, V{0, 0, 0}); vector<float> PG(S.size(), 0); int sn = max(256, A.son); // 4) hareketli nesneler için ışık noktaları
	kos(S.size(), 16, [&](size_t a, size_t b) { for (size_t i = a; i < b; i++) { int ark = 0; uint32_t h = karis(uint32_t(i) * 9781u + 5); float r1 = float(h & 65535) / 65536, r2 = float(h >> 16) / 65536;
		auto ekle = [&](V d, V l) { float c[9] = {.282095f, .488603f * d.y, .488603f * d.z, .488603f * d.x, 1.092548f * d.x * d.y, 1.092548f * d.y * d.z, .315392f * (3 * d.z * d.z - 1), 1.092548f * d.x * d.z, .546274f * (d.x * d.x - d.y * d.y)}; for (int j = 0; j < 9; j++) PS[i * 9 + j] += l * c[j]; };
		for (int k = 0; k < sn; k++) { float u = (k + .5f) / sn + r1, v = ters2(k) + r2; u -= floorf(u); v -= floorf(v); float z = 1 - 2 * u, r = sqrtf(max(0.f, 1 - z * z)), f = v * 6.2831853f; V d = {r * cosf(f), z, r * sinf(f)}; Vur vr = isin(S[i], d); V l; if (vr.t < 0) l = gok(d); else { bool ar; l = sahne(vr, S[i], d, ar); if (ar) { ark++; continue; } } ekle(d, l * (4.f / sn)); }
		for (auto &q : F) { V w = q.yer - S[i]; float d2 = dot(w, w); if (d2 > q.menzil * q.menzil) continue; float d = sqrtf(d2); V l = w * (1 / d); if (kapali(S[i], l, d - .2f)) continue; float s = d2 / (q.menzil * q.menzil); s = max(0.f, 1 - s * s); ekle(l, q.renk * (s * s / (d2 + .25f))); }
		PG[i] = float(ark) / sn; } }, "sondalar");
	yaz(K + "sh.out", SH); yaz(K + "idx.out", idx); yaz(K + "lp.out", LP); yaz(K + "ln.out", LN); yaz(K + "gecerli.out", gecerli); yaz(K + "ps.out", PS); yaz(K + "pg.out", PG); yaz(K + "d0.out", D0); return 0;
}
