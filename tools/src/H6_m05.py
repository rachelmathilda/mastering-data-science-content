import sys
import subprocess
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lib import T, K, C, E, Q, M, lesson, write_module

REF = []

def tb(h, s):
    return T("## " + h + "\n\n" + s)


def ind(s):
    return textwrap.indent(s.strip("\n"), "            ")


def X(c):
    return textwrap.dedent(c).strip("\n")


def ST(name, args):
    return ind("def " + name + "(" + args + "):\n    # TODO: implementasikan\n    pass\n")


def PX(body):
    return ind(textwrap.dedent(body).strip("\n"))


def CC(body, expl, fn):
    code = PX(body)
    r = subprocess.run([sys.executable, "-I", "-c", textwrap.dedent(code)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return C(code, ind(r.stdout.rstrip("\n")), expl, filename=fn)

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.metrics import roc_auc_score, log_loss\nprint("selisih pelatihan dan pelayanan pada praproses: model dilatih pada fitur yang distandarkan, lalu dilayani dengan tiga cara: skala dari data latih yang sama, skala dihitung ulang dari tiap kelompok lima puluh permintaan, dan tanpa standarisasi, AUC dan log loss pada sepuluh ribu data, rata rata lima ulangan")\nprint("cara melayani | AUC | log loss")\nres = {}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    mu = np.array([50, 5, 200, 0.1, 30, 8.0]); sd = np.array([10, 1, 40, 0.02, 6, 2.0])\n    def buat(n):\n        X = r.normal(mu, sd, (n, 6)); Z = (X - mu) / sd\n        return X, (r.random(n) < 1 / (1 + np.exp(-(Z @ np.array([1.0, 0.8, 0.6, 0.5, 0.4, 0.3]) - 0.3)))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(10000)\n    sc = StandardScaler().fit(X)\n    m = LogisticRegression(max_iter=1000).fit(sc.transform(X), y)\n    p1 = m.predict_proba(sc.transform(Xt))[:, 1]\n    p2 = np.zeros(len(yt))\n    for i in range(0, len(yt), 50):\n        b = Xt[i:i + 50]\n        z = (b - b.mean(0)) / b.std(0)\n        p2[i:i + 50] = m.predict_proba(z)[:, 1]\n    p3 = m.predict_proba(Xt)[:, 1]\n    for nama, p in (("skala latih", p1), ("skala per kelompok lima puluh", p2), ("tanpa standarisasi", p3)):\n        res.setdefault(nama, []).append((roc_auc_score(yt, p), log_loss(yt, np.clip(p, 1e-6, 1 - 1e-6))))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("selisih satuan: satu fitur durasi dilatih dalam menit tetapi sebagian lalu lintas mengirimnya dalam detik, kali enam puluh, AUC dan rata rata prediksi untuk porsi lalu lintas bersatuan salah nol, sepuluh, lima puluh, dan seratus persen, serta rasio rata rata fitur layan terhadap rata rata fitur latih, rata rata sepuluh ulangan")\nprint("porsi satuan salah | AUC | rata rata prediksi | rasio rata rata fitur")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 5)); X[:, 0] = r.gamma(4.0, 2.0, n)\n        z = X[:, 0] / 8 - 1 + X[:, 1:] @ np.array([0.8, 0.6, 0.4, 0.2])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(10000)\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    for q in (0.0, 0.1, 0.5, 1.0):\n        Xs = Xt.copy(); salah = r.random(len(yt)) < q\n        Xs[salah, 0] *= 60\n        p = m.predict_proba(Xs)[:, 1]\n        res.setdefault(q, []).append((roc_auc_score(yt, p), p.mean(), Xs[:, 0].mean() / X[:, 0].mean()))\nfor q, v in res.items():\n    print(q, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("kolom yang hilang pada permintaan: satu fitur dari enam yang berbeda tiap baris hilang dengan peluang q, fitur berpusat di nilai lima, tiga cara menangani: isi nol diam diam, isi rata rata latih, atau tolak dan jawab dengan laju dasar konstan, AUC pada semua permintaan, rata rata sepuluh ulangan")\nprint("q | isi nol | isi rata rata latih | tolak dan konstan")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(5, 2, (n, 6))\n        z = (X - 5) / 2 @ np.array([1.0, 0.9, 0.8, 0.7, 0.6, 0.5]) - 0.3\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(10000)\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    mu = X.mean(0)\n    for q in (0.05, 0.2, 0.5):\n        hilang = r.random(len(yt)) < q\n        kol = r.integers(0, 6, len(yt))\n        A = Xt.copy(); B = Xt.copy()\n        A[hilang, kol[hilang]] = 0.0\n        B[hilang, kol[hilang]] = mu[kol[hilang]]\n        pA = m.predict_proba(A)[:, 1]; pB = m.predict_proba(B)[:, 1]\n        pC = np.where(hilang, y.mean(), m.predict_proba(Xt)[:, 1])\n        res.setdefault(q, []).append((roc_auc_score(yt, pA), roc_auc_score(yt, pB), roc_auc_score(yt, pC)))\nfor q, v in res.items():\n    print(q, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import HistGradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("nilai hilang saat pelayanan: dua boosting histogram dengan hiperparameter sama, satu dilatih pada data lengkap dan satu dilatih dengan dua puluh persen nilai hilang acak per sel, AUC untuk porsi sel hilang saat melayani nol, sepuluh, tiga puluh, dan lima puluh persen, rata rata tiga ulangan")\nprint("porsi hilang | dilatih lengkap | dilatih dengan hilang")\nres = {}\nfor s in range(3):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 8))\n        z = X[:, 0] * X[:, 1] + 0.8 * X[:, 2] + 0.6 * np.sin(2 * X[:, 3]) + 0.5 * X[:, 4]\n        return X, (r.random(n) < 1 / (1 + np.exp(-1.5 * z))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(8000)\n    h1 = HistGradientBoostingClassifier(max_iter=60, random_state=0).fit(X, y)\n    Xm = X.copy(); Xm[r.random(X.shape) < 0.2] = np.nan\n    h2 = HistGradientBoostingClassifier(max_iter=60, random_state=0).fit(Xm, y)\n    for f in (0.0, 0.1, 0.3, 0.5):\n        Xs = Xt.copy(); Xs[r.random(Xs.shape) < f] = np.nan\n        res.setdefault(f, []).append((roc_auc_score(yt, h1.predict_proba(Xs)[:, 1]), roc_auc_score(yt, h2.predict_proba(Xs)[:, 1])))\nfor f, v in res.items():\n    print(f, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("urutan kolom: model dilatih dengan enam fitur bernama dalam satu urutan, lalu dilayani dengan urutan benar, dua kolom tertukar, urutan terbalik, dan pemetaan berdasarkan nama, AUC pada sepuluh ribu data, rata rata sepuluh ulangan")\nnames = ["a", "b", "c", "d", "e", "f"]\nprint("cara | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.5, 1.0, 0.6, 0.3, 0.1, 0.0]))))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(10000)\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    baris = [dict(zip(names, row)) for row in Xt[:2000]]\n    yb = yt[:2000]\n    benar = np.array([[b[n] for n in names] for b in baris])\n    tukar = benar[:, [1, 0, 2, 3, 4, 5]]\n    balik = benar[:, ::-1]\n    pn = np.array([[b[n] for n in names] for b in baris])\n    for nama, A in (("urutan benar", benar), ("dua kolom tertukar", tukar), ("urutan terbalik", balik), ("dipetakan dari nama", pn)):\n        res.setdefault(nama, []).append(roc_auc_score(yb, m.predict_proba(A)[:, 1]))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("ketelitian dan serialisasi: probabilitas regresi logistik dua ratus ribu butir dihitung dengan float enam puluh empat bit, float tiga puluh dua bit, dan dengan fitur dibulatkan ke dua dan satu desimal sebelum dikirim, selisih mutlak maksimum dan porsi keputusan pada ambang nol koma lima yang berubah")\nr = np.random.default_rng(0)\nn = 200000\nX = r.normal(0, 1, (n, 20)); w = r.normal(0, 0.5, 20); b = -0.2\ndef prob(Xa, wa, ba):\n    z = Xa @ wa + ba\n    return 1 / (1 + np.exp(-z))\np64 = prob(X, w, b)\np32 = prob(X.astype(np.float32), w.astype(np.float32), np.float32(b)).astype(np.float64)\nprint("cara | selisih maksimum | porsi keputusan berubah")\nprint("float tiga puluh dua bit", "%.2e" % float(np.abs(p64 - p32).max()), round(float(((p64 > 0.5) != (p32 > 0.5)).mean()), 6))\nfor d in (2, 1):\n    pr = prob(np.round(X, d), w, b)\n    print("fitur dibulatkan ke", d, "desimal", round(float(np.abs(p64 - pr).max()), 4), round(float(((p64 > 0.5) != (pr > 0.5)).mean()), 4))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("mode bayangan: model baru dengan enam fitur berjalan di samping model lama dengan tiga fitur pada permintaan yang sama, selisih AUC yang diukur dari sampel n permintaan berlabel, rata rata dan deviasi baku dari seratus lima puluh ulangan serta porsi ulangan yang memberi tanda selisih benar")\nr = np.random.default_rng(0)\ndef buat(n):\n    X = r.normal(0, 1, (n, 6))\n    return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.0, 0.8, 0.6, 0.35, 0.3, 0.25]))))).astype(int)\nX, y = buat(10000)\nlama = LogisticRegression(max_iter=500).fit(X[:, :3], y)\nbaru = LogisticRegression(max_iter=500).fit(X, y)\nXt, yt = buat(100000)\npl = lama.predict_proba(Xt[:, :3])[:, 1]; pb = baru.predict_proba(Xt)[:, 1]\nprint("selisih AUC pada seratus ribu", round(float(roc_auc_score(yt, pb) - roc_auc_score(yt, pl)), 4), "kesepakatan keputusan", round(float(((pl > 0.5) == (pb > 0.5)).mean()), 3), "selisih probabilitas rata rata", round(float(np.abs(pl - pb).mean()), 3))\nprint("n | rata rata selisih | deviasi baku | porsi bertanda benar")\nfor n in (500, 2000, 10000):\n    d = []\n    for _ in range(150):\n        i = r.choice(100000, n, replace=False)\n        d.append(roc_auc_score(yt[i], pb[i]) - roc_auc_score(yt[i], pl[i]))\n    d = np.array(d)\n    print(n, round(float(d.mean()), 4), round(float(d.std()), 4), round(float((d > 0).mean()), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("keandalan rantai tahap: tiap tahap berhasil dengan peluang p nol koma sembilan sembilan, rantai k tahap gagal bila satu tahap gagal, lawan kebijakan dengan nilai bawaan untuk tahap non kritis yang gagal, dua ratus ribu permintaan, hanya satu dari k tahap yang kritis")\nr = np.random.default_rng(0)\nn = 200000; p = 0.99\nprint("k | porsi gagal tanpa bawaan | porsi gagal teori | porsi gagal dengan bawaan | porsi menggunakan bawaan")\nfor k in (3, 6, 10):\n    ok = r.random((n, k)) < p\n    gagal_a = ~ok.all(axis=1)\n    gagal_b = ~ok[:, 0]\n    dipakai = (~ok[:, 1:]).any(axis=1) & ok[:, 0]\n    print(k, round(float(gagal_a.mean()), 4), round(1 - p ** k, 4), round(float(gagal_b.mean()), 4), round(float(dipakai.mean()), 4))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pengambilan fitur dari beberapa penyimpanan: tiap pengambilan lognormal dengan median delapan milidetik dan sigma nol koma lima, dua ratus ribu permintaan, serial berarti penjumlahan dan paralel berarti maksimum, median dan persentil sembilan lima dan sembilan sembilan")\nr = np.random.default_rng(0)\nn = 200000\nprint("k | cara | median | p95 | p99")\nfor k in (1, 3, 6):\n    a = r.lognormal(math.log(8), 0.5, (n, k))\n    for nama, v in (("serial", a.sum(axis=1)), ("paralel", a.max(axis=1))):\n        print(k, nama, round(float(np.median(v)), 1), round(float(np.percentile(v, 95)), 1), round(float(np.percentile(v, 99)), 1))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("bias pencatatan: model lama hanya menyetujui permintaan dengan x nol positif dan label hanya terlihat untuk yang disetujui, pelatihan model baru dari catatan itu ditambah porsi eksplorasi acak dari yang ditolak, AUC pada populasi penuh, rata rata tiga ulangan")\nprint("porsi eksplorasi | ukuran data latih rata rata | AUC populasi penuh")\nres = {}\nfor s in range(3):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 5))\n        z = 1.5 * X[:, 0] ** 2 - 1.2 + 0.8 * X[:, 1] + 0.5 * X[:, 2]\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(12000); Xt, yt = buat(12000)\n    setuju = X[:, 0] > 0\n    for e in (0.0, 0.05, 0.2, 1.0):\n        pilih = setuju | (r.random(len(y)) < e)\n        m = GradientBoostingClassifier(n_estimators=60, max_depth=3, random_state=0).fit(X[pilih], y[pilih])\n        res.setdefault(e, []).append((pilih.sum(), roc_auc_score(yt, m.predict_proba(Xt)[:, 1])))\nfor e, v in res.items():\n    print(e, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("nilai ekstrem dari sensor rusak: tiap nilai fitur diganti dengan angka lima puluh kali lebih besar dengan peluang q, dibandingkan tanpa perlindungan dan dengan pemotongan ke persentil nol koma lima dan sembilan puluh sembilan koma lima data latih, AUC pada sepuluh ribu data, rata rata sepuluh ulangan")\nprint("q | tanpa perlindungan | dipotong")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.0, 0.8, 0.6, 0.5, 0.4, 0.3]))))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(10000)\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    lo, hi = np.percentile(X, [0.5, 99.5], axis=0)\n    for q in (0.0, 0.01, 0.05):\n        A = Xt.copy(); mask = r.random(A.shape) < q\n        A[mask] = A[mask] * 50 + 50 * np.sign(r.normal(0, 1, mask.sum()))\n        res.setdefault(q, []).append((roc_auc_score(yt, m.predict_proba(A)[:, 1]), roc_auc_score(yt, m.predict_proba(np.clip(A, lo, hi))[:, 1])))\nfor q, v in res.items():\n    print(q, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("kejadian ganda akibat coba ulang: fitur jumlah kejadian dalam jendela dihitung dari aliran di mana tiap kejadian terkirim dua kali dengan peluang d, model dilatih pada hitungan bersih, AUC dengan hitungan mentah lawan hitungan setelah deduplikasi berdasarkan id, rata rata sepuluh ulangan")\nprint("d | AUC mentah | AUC deduplikasi | rata rata prediksi mentah | rata rata prediksi deduplikasi | porsi positif mentah | porsi positif deduplikasi")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        lam = r.gamma(2.0, 2.0, n)\n        c = r.poisson(lam)\n        y = (r.random(n) < 1 / (1 + np.exp(-(0.4 * (c - 4))))).astype(int)\n        return c, y\n    c, y = buat(5000); ct, yt = buat(10000)\n    m = LogisticRegression(max_iter=500).fit(c.reshape(-1, 1), y)\n    for d in (0.0, 0.1, 0.3, 0.5):\n        mentah = ct + r.binomial(ct, d)\n        pm = m.predict_proba(mentah.reshape(-1, 1))[:, 1]; pc = m.predict_proba(ct.reshape(-1, 1))[:, 1]\n        res.setdefault(d, []).append((roc_auc_score(yt, pm), roc_auc_score(yt, pc), pm.mean(), pc.mean(), (pm > 0.5).mean(), (pc > 0.5).mean()))\nfor d, v in res.items():\n    print(d, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'

A1 = """
def standarisasi(x, mu, sd):
    if sd == 0:
        return [0.0 for _ in x]
    return [round((v - mu) / sd, 4) for v in x]
"""
A2 = """
def rasio_rata_rata(layan, latih):
    if not layan or not latih:
        return None
    m = sum(latih) / len(latih)
    if m == 0:
        return None
    return round(sum(layan) / len(layan) / m, 3)
"""
A3 = """
def isi_hilang(baris, rata):
    return [rata[i] if v is None else v for i, v in enumerate(baris)]
"""
A4 = """
def valid_baris(baris, batas):
    if len(baris) != len(batas):
        return False
    for v, (lo, hi) in zip(baris, batas):
        if v is None or v < lo or v > hi:
            return False
    return True
"""
B1 = """
def petakan_nama(baris, urutan):
    out = []
    for n in urutan:
        if n not in baris:
            return None
        out.append(baris[n])
    return out
"""
B2 = """
def keputusan_beda(p1, p2, ambang=0.5):
    if not p1:
        return 0.0
    return round(sum(1 for a, b in zip(p1, p2) if (a >= ambang) != (b >= ambang)) / len(p1), 4)
"""
B3 = """
import math
def sd_untuk_n(sd_ref, n_ref, n):
    return round(sd_ref * math.sqrt(n_ref / n), 4)
"""
B4 = """
def hitung_unik(kejadian):
    lihat = set()
    out = {}
    for i, u in kejadian:
        if (i, u) in lihat:
            continue
        lihat.add((i, u))
        out[u] = out.get(u, 0) + 1
    return out
"""
C1 = """
def gagal_rantai(p, k):
    return round(1 - p ** k, 4)
"""
C2 = """
def latensi_gabungan(daftar, paralel):
    if not daftar:
        return 0.0
    return round(max(daftar) if paralel else sum(daftar), 2)
"""
C3 = """
def potong(x, lo, hi):
    return [min(max(v, lo), hi) for v in x]
"""
C4 = """
def ukuran_catatan(total, setuju, e):
    return round(setuju + e * (total - setuju), 1)
"""

l1 = lesson(
    "H6-05-1",
    "Selisih pelatihan dan pelayanan: standarisasi, satuan, nilai hilang, dan model yang tahu nilai hilang",
    35,
    [
        "Menjelaskan apa itu selisih pelatihan dan pelayanan dan mengapa ia sulit terlihat",
        "Mengukur dampak praproses yang berbeda dan satuan yang salah pada AUC dan prediksi",
        "Membandingkan cara menangani nilai hilang saat melayani",
        "Memeriksa masukan sebelum model dengan pemeriksaan sederhana"
    ],
    [
        tb("Model hanya satu bagian", "Sistem penyajian prediksi terdiri dari beberapa tahap: menerima permintaan, memeriksanya, menyiapkan fitur, menjalankan model, dan memproses hasil. Model yang bagus dapat gagal bukan karena modelnya, tetapi karena tahap lain di sekitarnya berperilaku berbeda dari saat pelatihan. Kegagalan seperti ini tidak menimbulkan galat. Sistem tetap menjawab, hanya jawabannya salah. Pelajaran ini mengukur empat sumber selisih pelatihan dan pelayanan yang paling umum."),
        tb("Selisih pelatihan dan pelayanan", "Selisih pelatihan dan pelayanan terjadi bila fitur yang diterima model saat melayani dihitung atau diwakili berbeda dari fitur saat pelatihan. Contohnya skala yang berbeda, satuan yang berbeda, nilai hilang yang diisi lain, atau urutan kolom yang tertukar. Karena pelatihan dan pelayanan sering ditulis oleh orang atau kode berbeda, selisih seperti ini sangat umum."),
        CC(X1, "Kode melatih regresi logistik pada enam fitur berskala sangat berbeda yang distandarkan dengan rata rata dan simpangan baku data latih. Saat melayani dibandingkan tiga cara: standarisasi dengan skala data latih, standarisasi yang dihitung ulang dari tiap kelompok lima puluh permintaan, dan tanpa standarisasi sama sekali. Dihitung AUC dan log loss pada sepuluh ribu data, rata rata lima ulangan.", "praproses_pelayanan.py"),
        tb("Membaca praproses", "Dengan skala data latih AUC sekitar nol koma delapan dua satu dan log loss sekitar nol koma lima satu empat. Dengan skala per kelompok lima puluh AUC sekitar nol koma delapan satu lima dan log loss sekitar nol koma lima dua nol. Tanpa standarisasi AUC sekitar nol koma lima nol nol dan log loss sekitar tujuh koma enam empat enam."),
        tb("Arti praproses", "Menghitung skala ulang dari kelompok kecil hanya sedikit mengurangi kualitas, sekitar enam per seribu AUC pada contoh ini, karena rata rata dan simpangan baku kelompok lima puluh berisik. Tanpa standarisasi, probabilitas jenuh pada nol atau satu sehingga urutan hilang dan AUC jatuh ke acak, sedangkan log loss meledak. Jadi praproses yang dipelajari dari data latih, seperti rata rata dan simpangan baku, harus disimpan bersama model dan dipakai ulang persis saat melayani."),
        tb("Satuan yang salah", "Kesalahan satuan adalah selisih klasik. Satu klien mengirim durasi dalam detik sementara data latih memakai menit, atau mata uang berbeda. Karena hanya sebagian lalu lintas yang salah, rata rata prediksi dan metrik agregat dapat bergeser pelan, dan penyebabnya baru terlihat bila fitur dipantau."),
        CC(X2, "Kode melatih regresi logistik dengan fitur pertama berupa durasi dalam menit. Saat melayani sebagian lalu lintas mengirim durasi dikali enam puluh, untuk porsi nol, sepuluh, lima puluh, dan seratus persen. Dihitung AUC, rata rata prediksi, dan rasio rata rata fitur layan terhadap rata rata fitur latih, rata rata sepuluh ulangan.", "satuan_salah.py"),
        tb("Membaca satuan salah", "Tanpa satuan salah AUC sekitar nol koma tujuh tujuh satu, rata rata prediksi sekitar nol koma lima, dan rasio fitur sekitar satu. Dengan sepuluh persen salah, AUC sekitar nol koma tujuh dua dua, rata rata prediksi sekitar nol koma lima empat sembilan, dan rasio fitur sekitar enam koma delapan sembilan. Dengan lima puluh persen, AUC sekitar nol koma lima delapan satu, rata rata prediksi nol koma tujuh lima, dan rasio sekitar tiga puluh koma lima. Dengan seratus persen, AUC sekitar nol koma lima enam empat, rata rata prediksi satu, dan rasio sekitar enam puluh."),
        tb("Arti satuan salah", "Hanya sepuluh persen lalu lintas yang salah satuan sudah mengurangi AUC sekitar lima poin dan menaikkan rata rata prediksi sekitar lima poin. Tetapi rasio rata rata fitur melonjak dari satu ke hampir tujuh, sinyal yang sangat jelas dan murah dipantau. Karena itu pemantauan sederhana pada rata rata tiap fitur, dibandingkan dengan data latih, menangkap kesalahan jenis ini jauh lebih awal daripada metrik model, yang membutuhkan label."),
        tb("Kolom yang hilang", "Permintaan nyata sering tidak lengkap. Ada beberapa cara menanganinya: mengisi nol, mengisi rata rata data latih, atau menolak permintaan dan menjawab dengan nilai konstan. Pilihan yang tampak kecil dapat berpengaruh besar bila fitur tidak berpusat di nol."),
        CC(X3, "Kode melatih regresi logistik pada enam fitur yang berpusat di nilai lima. Pada permintaan, satu fitur acak hilang dengan peluang q, untuk q nol koma nol lima, nol koma dua, dan nol koma lima. Dibandingkan isi nol diam diam, isi rata rata data latih, dan menolak lalu menjawab dengan laju dasar konstan. AUC dihitung pada semua permintaan, rata rata sepuluh ulangan.", "kolom_hilang.py"),
        tb("Membaca kolom hilang", "Dengan q nol koma nol lima, isi nol memberi AUC sekitar nol koma delapan empat tiga, isi rata rata sekitar nol koma delapan lima satu, dan tolak sekitar nol koma delapan empat empat. Dengan q nol koma dua, sekitar nol koma delapan satu enam, nol koma delapan empat enam, dan nol koma delapan satu dua. Dengan q nol koma lima, sekitar nol koma tujuh delapan sembilan, nol koma delapan tiga enam, dan nol koma tujuh dua empat."),
        tb("Arti kolom hilang", "Mengisi rata rata data latih adalah yang terbaik di semua nilai q. Pada separuh permintaan yang kehilangan satu fitur, isi nol kalah sekitar empat koma tujuh poin dari isi rata rata, dan menolak kalah sekitar sebelas koma dua poin karena membuang seluruh informasi permintaan itu. Isi nol diam diam paling berbahaya karena tampak berfungsi, dan akibatnya hanya terlihat sebagai penurunan kualitas. Contoh ini memakai fitur dengan pusat jauh dari nol dan data yang hilang acak murni."),
        tb("Model yang tahu nilai hilang", "Sebagian model, seperti boosting histogram, dapat menerima nilai hilang secara langsung. Pertanyaannya adalah apakah melatihnya dengan nilai hilang membuatnya lebih tahan saat nilai hilang muncul saat melayani."),
        CC(X4, "Kode melatih dua boosting histogram dengan hiperparameter sama, satu pada data lengkap dan satu pada data dengan dua puluh persen nilai hilang acak per sel. Keduanya dilayani dengan porsi sel hilang nol, sepuluh, tiga puluh, dan lima puluh persen. AUC pada delapan ribu data, rata rata tiga ulangan.", "model_nilai_hilang.py"),
        tb("Membaca model nilai hilang", "Model yang dilatih lengkap memberi AUC sekitar nol koma delapan dua sembilan, nol koma delapan nol empat, nol koma tujuh lima enam, dan nol koma tujuh nol satu untuk porsi hilang nol, sepuluh, tiga puluh, dan lima puluh persen. Model yang dilatih dengan nilai hilang memberi sekitar nol koma delapan satu delapan, nol koma tujuh sembilan lima, nol koma tujuh empat empat, dan nol koma enam sembilan empat."),
        tb("Arti model nilai hilang", "Pada simulasi ini, melatih dengan nilai hilang tidak membantu: model itu sedikit lebih buruk di semua porsi, sekitar satu poin. Hasil ini tidak sesuai dengan harapan umum, dan alasan yang masuk akal tetapi tidak diuji adalah bahwa nilai hilang yang acak murni hanya menambah derau pada pelatihan, sedangkan arah bawaan untuk nilai hilang pada boosting histogram sudah cukup baik saat melayani. Nilai hilang yang tidak acak, misalnya hilang karena nilainya tinggi, dapat menghasilkan kesimpulan berbeda, dan itu tidak diukur."),
        tb("Pemeriksaan masukan", "Karena selisih sering tidak menimbulkan galat, pemeriksaan eksplisit pada masukan sangat berguna: jumlah kolom benar, tidak ada nilai kosong yang tak terduga, nilai dalam rentang yang wajar, dan tipe sesuai. Pemeriksaan murah ini menangkap kesalahan sebelum mencapai model."),
        tb("Mengapa selisih sulit terlihat", "Selisih pelatihan dan pelayanan sulit dilihat karena tiga hal. Sistem tidak menimbulkan galat, jadi tidak ada peringatan. Metrik model membutuhkan label yang datang terlambat. Dan penyebabnya sering berada di kode yang tidak dimiliki tim model, misalnya layanan fitur milik tim lain. Karena itu pemeriksaan yang tidak membutuhkan label, seperti membandingkan distribusi fitur layan dengan data latih, adalah pertahanan pertama yang murah."),
        tb("Satu jalur kode untuk fitur", "Cara paling kuat mencegah selisih adalah memakai satu jalur kode untuk menghitung fitur pada pelatihan dan pelayanan, atau paling tidak satu definisi yang diuji. Bila dua jalur harus ada, uji kesetaraannya: ambil sampel permintaan nyata, hitung fitur dengan kedua jalur, dan bandingkan hasilnya. Pengujian ini dijalankan tiap kali kode salah satu jalur berubah."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan modelnya sederhana. Nilai hilang pada contoh dibuat acak murni. Kesalahan satuan dibuat pada satu fitur dengan faktor enam puluh. Hasil tentang model yang tahu nilai hilang tidak berlaku untuk semua model atau pola hilang."),
        E("H6-05-1-ex1", "mudah", "Tulis fungsi `standarisasi(x, mu, sd)` yang mengembalikan daftar `(v - mu) / sd` dibulatkan empat desimal untuk tiap nilai. Bila `sd` nol, kembalikan daftar `0.0` dengan panjang sama.", ST("standarisasi", "x, mu, sd"), PX("""
assert standarisasi([50, 60], 50, 10) == [0.0, 1.0]
assert standarisasi([5], 2, 0) == [0.0]
assert standarisasi([], 0, 1) == []
assert standarisasi([1, 2, 3], 2, 1) == [-1.0, 0.0, 1.0]
"""), "Tangani simpangan baku nol sebelum membagi.", X(A1)),
        E("H6-05-1-ex2", "sedang", "Tulis fungsi `rasio_rata_rata(layan, latih)` yang mengembalikan rata rata `layan` dibagi rata rata `latih`, dibulatkan tiga desimal. Kembalikan `None` bila salah satu daftar kosong atau rata rata `latih` nol.", ST("rasio_rata_rata", "layan, latih"), PX("""
assert rasio_rata_rata([2, 4], [1, 1]) == 3.0
assert rasio_rata_rata([1], [2]) == 0.5
assert rasio_rata_rata([], [1]) is None
assert rasio_rata_rata([1], [0]) is None
"""), "Hitung dua rata rata lebih dulu.", X(A2)),
        E("H6-05-1-ex3", "sedang", "Tulis fungsi `isi_hilang(baris, rata)` yang menggantikan tiap `None` pada `baris` dengan nilai `rata` pada posisi yang sama dan mengembalikan daftar baru.", ST("isi_hilang", "baris, rata"), PX("""
assert isi_hilang([1, None, 3], [9, 8, 7]) == [1, 8, 3]
assert isi_hilang([None], [5]) == [5]
assert isi_hilang([], []) == []
assert isi_hilang([1, 2], [0, 0]) == [1, 2]
"""), "Nol bukan None, jadi bandingkan dengan `None` secara eksplisit.", X(A3)),
        E("H6-05-1-ex4", "menantang", "Tulis fungsi `valid_baris(baris, batas)` yang mengembalikan `True` bila panjang `baris` sama dengan panjang `batas`, tidak ada nilai `None`, dan setiap nilai berada dalam rentang `(lo, hi)` pada posisinya (batas ikut termasuk). Selain itu `False`.", ST("valid_baris", "baris, batas"), PX("""
assert valid_baris([1, 2], [(0, 5), (0, 5)]) is True
assert valid_baris([1, 9], [(0, 5), (0, 5)]) is False
assert valid_baris([1], [(0, 5), (0, 5)]) is False
assert valid_baris([None, 1], [(0, 5), (0, 5)]) is False
"""), "Periksa panjang dulu, lalu tiap nilai bersama pasangan batasnya.", X(A4)),
    ],
    [
        M("Menghitung ulang praproses dari data permintaan saat melayani.", "Simpan rata rata dan simpangan baku dari data latih bersama model dan pakai ulang persis."),
        M("Mengisi nilai hilang dengan nol karena mudah.", "Isi dengan nilai yang sama dengan yang dipakai saat pelatihan, misalnya rata rata data latih, dan catat porsi nilai hilang."),
        M("Hanya memantau metrik model yang membutuhkan label.", "Pantau juga rata rata dan rentang tiap fitur terhadap data latih, yang tidak membutuhkan label."),
    ],
    [
        Q("Apa yang terjadi bila model dilayani tanpa standarisasi padahal dilatih dengan standarisasi pada contoh?", ["AUC jatuh ke sekitar nol koma lima dan log loss meledak", "AUC naik", "Tidak ada perubahan", "Model lebih cepat"], 0, "Probabilitas jenuh sehingga urutan hilang.", hint="Baris tanpa standarisasi."),
        Q("Mengapa memantau rata rata fitur berguna untuk satuan salah?", ["Rasionya melonjak dari satu ke hampir tujuh pada sepuluh persen lalu lintas salah", "Karena label tersedia", "Karena AUC tidak berubah", "Karena rata rata selalu sama"], 0, "Sinyal ini jelas dan murah dibanding metrik model.", hint="Kolom rasio rata rata."),
        Q("Cara menangani kolom hilang mana yang terbaik pada contoh?", ["Isi rata rata data latih", "Isi nol", "Tolak dan konstan", "Abaikan"], 0, "Pada q nol koma lima AUC sekitar nol koma delapan tiga enam lawan nol koma tujuh delapan sembilan dan nol koma tujuh dua empat.", hint="Bandingkan tiga kolom."),
        Q("Apa hasil melatih boosting histogram dengan nilai hilang pada simulasi?", ["Tidak membantu, sedikit lebih buruk sekitar satu poin", "Jauh lebih baik", "Sama persis", "Gagal berjalan"], 0, "Hasil ini tidak sesuai dengan harapan umum dan hanya berlaku untuk nilai hilang acak murni.", hint="Dua kolom hasil."),
        Q("Mengapa pemeriksaan masukan eksplisit berguna?", ["Selisih sering tidak menimbulkan galat sehingga sistem tetap menjawab dengan salah", "Agar model lebih besar", "Agar tidak ada log", "Agar pelatihan lebih cepat"], 0, "Pemeriksaan murah menangkap kesalahan sebelum mencapai model.", hint="Tanpa galat."),
    ],
    [
        "Praproses dari data latih harus disimpan dan dipakai ulang persis saat melayani.",
        "Pantau rata rata dan rentang tiap fitur untuk menangkap satuan salah tanpa label.",
        "Isi nilai hilang dengan nilai yang sama dengan saat pelatihan, bukan nol diam diam.",
        "Periksa masukan secara eksplisit karena selisih tidak menimbulkan galat.",
    ],
    [],
)

l2 = lesson(
    "H6-05-2",
    "Antarmuka model: urutan kolom, ketelitian angka, mode bayangan, dan rantai tahap yang bisa gagal",
    35,
    [
        "Menunjukkan bahaya urutan kolom yang tidak dipetakan dengan nama",
        "Mengukur efek ketelitian angka dan serialisasi pada keputusan",
        "Menentukan ukuran sampel mode bayangan untuk membandingkan dua model",
        "Menghitung keandalan rantai tahap dan manfaat nilai bawaan"
    ],
    [
        tb("Sambungan antar tahap", "Banyak kegagalan penyajian terjadi di sambungan antar tahap: format data yang diteruskan, urutan kolom, ketelitian angka, dan perilaku saat salah satu tahap gagal. Pelajaran ini mengukur empat sambungan itu, lalu cara membandingkan model baru dengan model lama sebelum menggantinya."),
        tb("Urutan kolom", "Model biasanya menerima larik angka, bukan kolom bernama. Bila tahap sebelumnya mengirim kolom dalam urutan berbeda, model tetap berjalan, tetapi tiap koefisien mengalikan fitur yang salah. Pemetaan berdasarkan nama menghilangkan masalah ini."),
        CC(Y1, "Kode melatih regresi logistik pada enam fitur bernama a sampai f dengan bobot berbeda. Dibandingkan AUC bila fitur dikirim dalam urutan benar, dua kolom pertama tertukar, urutan terbalik, dan dipetakan dari kamus berdasarkan nama, pada dua ribu permintaan, rata rata sepuluh ulangan.", "urutan_kolom.py"),
        tb("Membaca urutan kolom", "Urutan benar dan pemetaan nama sama sama memberi AUC sekitar nol koma delapan lima satu. Dua kolom tertukar memberi sekitar nol koma delapan dua empat. Urutan terbalik memberi sekitar nol koma lima empat dua."),
        tb("Arti urutan kolom", "Menukar hanya dua kolom pertama mengurangi sekitar dua koma tujuh poin, dan membalik seluruh urutan membuat AUC hampir acak, tanpa galat apa pun. Tingkat kerusakan bergantung pada bobot fitur yang tertukar: bobot kolom pertama dan kedua pada contoh ini besar, jadi pertukaran itu terasa. Pemetaan berdasarkan nama mengembalikan kualitas sepenuhnya, dan pemeriksaan bahwa nama kolom sesuai dengan yang dicatat saat pelatihan murah dilakukan."),
        tb("Ketelitian angka", "Model dilatih dan dilayani dengan pustaka dan perangkat keras berbeda, sehingga ketelitian angka dapat berbeda, misalnya tiga puluh dua bit lawan enam puluh empat bit. Fitur juga dapat dibulatkan saat diserialkan, misalnya ke dua desimal dalam format teks."),
        CC(Y2, "Kode menghitung probabilitas regresi logistik dua ratus ribu butir dengan float enam puluh empat bit, lalu dengan float tiga puluh dua bit untuk fitur dan bobot, dan dengan fitur dibulatkan ke dua dan satu desimal. Dilaporkan selisih mutlak maksimum dan porsi keputusan pada ambang nol koma lima yang berubah.", "ketelitian_angka.py"),
        tb("Membaca ketelitian", "Float tiga puluh dua bit memberi selisih maksimum sekitar dua kali sepuluh pangkat minus tujuh dan tidak ada keputusan yang berubah dalam dua ratus ribu butir. Pembulatan ke dua desimal memberi selisih maksimum sekitar nol koma nol nol enam tiga dan sekitar nol koma nol sembilan persen keputusan berubah. Pembulatan ke satu desimal memberi selisih maksimum sekitar nol koma nol lima delapan empat dan sekitar nol koma sembilan persen keputusan berubah."),
        tb("Arti ketelitian", "Perbedaan float tiga puluh dua bit dan enam puluh empat bit tidak mengubah satu pun keputusan di sini, sehingga tidak perlu dikhawatirkan pada model sederhana ini. Pembulatan fitur jauh lebih berpengaruh: satu desimal mengubah hampir satu persen keputusan. Jadi serialisasi yang memotong angka adalah sumber selisih yang lebih mungkin daripada tipe float. Hasil ini untuk regresi logistik dua puluh fitur, dan model yang sensitif seperti pohon dengan ambang tepat dapat bereaksi berbeda."),
        tb("Mode bayangan", "Sebelum mengganti model, model baru dapat dijalankan dalam mode bayangan: ia menerima permintaan yang sama dengan model lama dan hasilnya dicatat tanpa dikirim ke pengguna. Setelah label datang, kedua model dibandingkan pada permintaan yang sama. Pertanyaannya adalah berapa permintaan berlabel yang dibutuhkan untuk yakin bahwa model baru lebih baik."),
        CC(Y3, "Kode membuat model lama dengan tiga fitur dan model baru dengan enam fitur. Selisih AUC sebenarnya diukur pada seratus ribu data. Lalu seratus lima puluh kali diambil sampel berlabel n permintaan, n lima ratus, dua ribu, dan sepuluh ribu, dan selisih AUC dari sampel dicatat. Dilaporkan rata rata, deviasi baku, dan porsi ulangan yang memberi tanda benar.", "mode_bayangan.py"),
        tb("Membaca mode bayangan", "Selisih AUC sebenarnya sekitar nol koma nol dua satu delapan. Kesepakatan keputusan antar dua model sekitar delapan puluh tujuh koma sembilan persen dan selisih probabilitas rata rata sekitar nol koma nol delapan. Dengan lima ratus permintaan, selisih sampel rata rata sekitar nol koma nol dua dua empat dengan deviasi baku sekitar nol koma nol nol sembilan empat. Dengan dua ribu, sekitar nol koma nol dua dua satu dengan deviasi baku nol koma nol nol empat delapan. Dengan sepuluh ribu, sekitar nol koma nol dua satu delapan dengan deviasi baku nol koma nol nol satu sembilan. Pada ketiganya tanda selisih selalu benar dalam seratus lima puluh ulangan."),
        tb("Arti mode bayangan", "Selisih sekitar dua poin AUC sudah terdeteksi dengan tanda benar pada lima ratus permintaan berlabel, karena deviasi baku sekitar sembilan per seribu, kurang dari separuh selisihnya. Deviasi baku turun sekitar lima kali dari lima ratus ke sepuluh ribu permintaan, sesuai dengan kira kira akar jumlah sampel. Selisih yang lebih kecil, misalnya setengah poin, akan butuh jauh lebih banyak sampel, dan di sini tidak diukur. Kesepakatan keputusan sekitar delapan puluh delapan persen berarti sekitar dua belas persen keputusan akan berbeda bila model diganti."),
        tb("Rantai tahap dan kegagalan", "Permintaan melewati beberapa tahap, dan tiap tahap dapat gagal. Bila satu kegagalan membuat seluruh permintaan gagal, peluang berhasil adalah hasil kali peluang tiap tahap, sehingga makin banyak tahap makin sering gagal. Alternatifnya adalah nilai bawaan: tahap yang tidak kritis, bila gagal, diganti dengan nilai bawaan dan permintaan tetap dijawab dengan kualitas sedikit berkurang."),
        CC(Y4, "Kode mensimulasikan dua ratus ribu permintaan yang melewati k tahap, dengan tiap tahap berhasil dengan peluang nol koma sembilan sembilan. Dibandingkan kebijakan yang gagal bila satu tahap gagal dengan kebijakan di mana hanya tahap pertama yang kritis dan tahap lain memakai nilai bawaan, untuk k tiga, enam, dan sepuluh.", "rantai_tahap.py"),
        tb("Membaca rantai tahap", "Dengan tiga tahap, kebijakan gagal bila satu gagal memberi porsi gagal sekitar nol koma nol tiga nol dua dan teori nol koma nol dua sembilan tujuh. Dengan enam tahap sekitar nol koma nol lima delapan lima dan teori yang sama. Dengan sepuluh tahap sekitar nol koma nol sembilan empat satu dan teori nol koma nol sembilan lima enam. Dengan nilai bawaan, porsi gagal tetap sekitar satu persen di semua k, dan porsi permintaan yang memakai nilai bawaan sekitar nol koma nol satu sembilan delapan, nol koma nol empat delapan enam, dan nol koma nol delapan empat satu."),
        tb("Arti rantai tahap", "Tiap tahap yang hanya gagal satu persen terasa kecil, tetapi sepuluh tahap membuat hampir sepuluh persen permintaan gagal. Dengan nilai bawaan, kegagalan turun ke satu persen, yaitu kegagalan tahap kritis saja, dengan harga sekitar delapan persen permintaan dijawab dengan kualitas berkurang pada sepuluh tahap. Simulasi mengasumsikan kegagalan bebas antar tahap. Pada kenyataannya kegagalan sering berkorelasi, dan kualitas pada jawaban bawaan tidak diukur di sini."),
        tb("Menghubungkan keempatnya", "Keempat sambungan di atas saling melengkapi. Pemetaan nama dan pemeriksaan masukan mencegah selisih di pintu masuk. Pengujian ketelitian memastikan bahwa angka yang sama menghasilkan keputusan yang sama di dua lingkungan. Mode bayangan menangkap perbedaan perilaku model baru sebelum pengguna merasakannya. Dan nilai bawaan membatasi dampak kegagalan satu tahap. Tidak satu pun dari ini menggantikan evaluasi model, tetapi tanpa semuanya evaluasi yang baik pun dapat sia sia."),
        tb("Rencana mundur", "Mode bayangan memberi bukti sebelum rilis, tetapi rencana mundur tetap dibutuhkan. Versi lama harus dapat diaktifkan kembali dengan satu perubahan konfigurasi, dan perubahan itu diuji sebelum dibutuhkan. Karena rilis bertahap dibahas pada pelajaran berikutnya, di sini cukup diingat bahwa kemampuan mundur adalah bagian dari rancangan sambungan, bukan tambahan di belakang."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi. Contoh urutan kolom memakai regresi logistik dengan bobot yang saya pilih. Contoh ketelitian memakai model linear sederhana. Mode bayangan memakai dua model linear dan satu pasang selisih AUC. Rantai tahap mengasumsikan kegagalan bebas dan satu tahap kritis."),
        E("H6-05-2-ex1", "mudah", "Tulis fungsi `petakan_nama(baris, urutan)` yang menerima kamus nama ke nilai dan daftar nama, lalu mengembalikan daftar nilai menurut urutan itu. Bila ada nama yang tidak ada di kamus, kembalikan `None`.", ST("petakan_nama", "baris, urutan"), PX("""
assert petakan_nama({'a': 1, 'b': 2}, ['b', 'a']) == [2, 1]
assert petakan_nama({'a': 1}, ['a', 'b']) is None
assert petakan_nama({}, []) == []
assert petakan_nama({'a': 1, 'b': 2, 'c': 3}, ['c']) == [3]
"""), "Periksa keberadaan nama sebelum mengambil nilainya.", X(B1)),
        E("H6-05-2-ex2", "sedang", "Tulis fungsi `keputusan_beda(p1, p2, ambang=0.5)` yang mengembalikan porsi indeks di mana keputusan `p >= ambang` berbeda antara dua daftar probabilitas, dibulatkan empat desimal. Kembalikan `0.0` bila daftar kosong.", ST("keputusan_beda", "p1, p2, ambang=0.5"), PX("""
assert keputusan_beda([0.4, 0.6], [0.6, 0.4]) == 1.0
assert keputusan_beda([0.5], [0.49]) == 1.0
assert keputusan_beda([0.1, 0.9], [0.2, 0.8]) == 0.0
assert keputusan_beda([], []) == 0.0
"""), "Bandingkan dua nilai boolean elemen demi elemen.", X(B2)),
        E("H6-05-2-ex3", "sedang", "Tulis fungsi `sd_untuk_n(sd_ref, n_ref, n)` yang memperkirakan deviasi baku pada `n` sampel dari deviasi baku `sd_ref` pada `n_ref` sampel, dengan aturan `sd_ref * sqrt(n_ref / n)`, dibulatkan empat desimal.", ST("sd_untuk_n", "sd_ref, n_ref, n"), PX("""
assert sd_untuk_n(0.0094, 500, 2000) == 0.0047
assert sd_untuk_n(0.0048, 2000, 10000) == 0.0021
assert sd_untuk_n(1, 100, 100) == 1.0
assert sd_untuk_n(1, 100, 400) == 0.5
"""), "Impor `math` di dalam fungsi.", X(B3)),
        E("H6-05-2-ex4", "menantang", "Tulis fungsi `hitung_unik(kejadian)` yang menerima daftar pasangan `(id, pengguna)` dan mengembalikan kamus dari pengguna ke jumlah pasangan unik. Pasangan yang sama persis dihitung sekali.", ST("hitung_unik", "kejadian"), PX("""
assert hitung_unik([(1, 'a'), (1, 'a'), (2, 'a'), (3, 'b')]) == {'a': 2, 'b': 1}
assert hitung_unik([]) == {}
assert hitung_unik([(1, 'a'), (1, 'b')]) == {'a': 1, 'b': 1}
assert hitung_unik([(5, 'x'), (5, 'x'), (5, 'x')]) == {'x': 1}
"""), "Simpan pasangan yang sudah terlihat dalam himpunan.", X(B4)),
    ],
    [
        M("Mengirim fitur sebagai larik tanpa nama dan berharap urutannya sama.", "Kirim kolom bernama dan petakan berdasarkan nama, lalu periksa nama saat model dimuat."),
        M("Mengganti model hanya berdasarkan metrik offline.", "Jalankan mode bayangan lebih dulu dan bandingkan pada permintaan yang sama dengan jumlah sampel yang cukup."),
        M("Menyerahkan nasib seluruh permintaan pada tahap yang tidak kritis.", "Sediakan nilai bawaan untuk tahap yang tidak kritis dan ukur kualitas jawabannya."),
    ],
    [
        Q("Apa yang terjadi pada AUC bila seluruh urutan kolom dibalik pada simulasi?", ["Turun ke sekitar nol koma lima empat dua tanpa galat", "Tetap sama", "Naik", "Model berhenti"], 0, "Urutan benar dan pemetaan nama memberi sekitar nol koma delapan lima satu.", hint="Baris urutan terbalik."),
        Q("Mana yang lebih berpengaruh pada keputusan pada contoh ketelitian?", ["Pembulatan fitur ke satu desimal", "Float tiga puluh dua bit", "Keduanya sama", "Tidak ada"], 0, "Pembulatan satu desimal mengubah sekitar nol koma sembilan persen keputusan, sedangkan float tiga puluh dua bit tidak mengubah satu pun.", hint="Kolom porsi keputusan berubah."),
        Q("Berapa deviasi baku selisih AUC pada lima ratus permintaan berlabel pada mode bayangan?", ["Sekitar nol koma nol nol sembilan empat", "Sekitar nol koma lima", "Sekitar nol", "Sekitar satu"], 0, "Selisih sebenarnya sekitar nol koma nol dua dua.", hint="Baris n sama dengan lima ratus."),
        Q("Berapa porsi gagal rantai sepuluh tahap dengan peluang berhasil nol koma sembilan sembilan tiap tahap?", ["Sekitar sembilan persen", "Sekitar satu persen", "Sekitar nol", "Sekitar lima puluh persen"], 0, "Satu dikurangi nol koma sembilan sembilan pangkat sepuluh sekitar nol koma nol sembilan lima enam.", hint="Hasil kali peluang."),
        Q("Apa harga nilai bawaan pada tahap tidak kritis?", ["Sebagian permintaan dijawab dengan kualitas berkurang", "Rantai gagal lebih sering", "Tidak ada harga", "Model berhenti"], 0, "Sekitar delapan persen permintaan memakai nilai bawaan pada sepuluh tahap.", hint="Porsi menggunakan bawaan."),
    ],
    [
        "Petakan fitur berdasarkan nama, karena urutan yang tertukar tidak menimbulkan galat.",
        "Pembulatan saat serialisasi lebih berbahaya daripada perbedaan tipe float pada model sederhana.",
        "Mode bayangan dengan beberapa ratus permintaan berlabel sudah mendeteksi selisih sekitar dua poin AUC.",
        "Nilai bawaan pada tahap non kritis menurunkan kegagalan rantai dengan harga kualitas.",
    ],
    [],
)

l3 = lesson(
    "H6-05-3",
    "Pengambilan fitur, catatan untuk pelatihan, nilai ekstrem, dan kejadian ganda",
    35,
    [
        "Membandingkan pengambilan fitur serial dan paralel dari beberapa penyimpanan",
        "Menjelaskan bias pencatatan saat hanya keputusan yang disetujui yang berlabel",
        "Melindungi model dari nilai ekstrem dengan pemotongan",
        "Mengukur dampak kejadian ganda pada fitur hitungan dan keputusan"
    ],
    [
        tb("Bagian yang sering terlupa", "Dua pelajaran sebelumnya membahas sambungan antar tahap. Pelajaran ini membahas empat bagian lain dari alur penyajian yang sering terlupa: dari mana fitur diambil dan berapa lama, apa yang dicatat untuk pelatihan berikutnya, bagaimana model dilindungi dari nilai aneh, dan bagaimana kejadian ganda memengaruhi fitur yang dihitung dari aliran."),
        tb("Mengambil fitur dari beberapa tempat", "Fitur untuk satu permintaan sering berasal dari beberapa penyimpanan: profil pengguna, riwayat, dan fitur kontekstual. Bila diambil satu per satu, waktunya dijumlahkan. Bila diambil bersamaan, waktunya ditentukan oleh yang paling lambat."),
        CC(Z1, "Kode mensimulasikan pengambilan fitur dari k penyimpanan, tiap pengambilan berdistribusi lognormal dengan median delapan milidetik dan sigma nol koma lima, untuk k satu, tiga, dan enam. Dibandingkan pengambilan serial, yaitu jumlah waktu, dengan paralel, yaitu waktu terlama. Dilaporkan median, persentil sembilan lima, dan persentil sembilan sembilan dari dua ratus ribu permintaan.", "ambil_fitur.py"),
        tb("Membaca pengambilan fitur", "Dengan satu penyimpanan, serial dan paralel sama: median sekitar delapan, persentil sembilan lima sekitar delapan belas koma dua, dan persentil sembilan sembilan sekitar dua puluh lima koma tujuh milidetik. Dengan tiga penyimpanan, serial memberi sekitar dua puluh enam, empat puluh dua koma enam, dan lima puluh dua koma tujuh. Paralel memberi sekitar dua belas koma satu, dua puluh tiga koma satu, dan tiga puluh satu koma nol. Dengan enam penyimpanan, serial memberi sekitar lima puluh tiga koma satu, tujuh puluh lima koma delapan, dan delapan puluh tujuh koma sembilan. Paralel memberi sekitar empat belas koma delapan, dua puluh enam koma empat, dan tiga puluh empat koma enam."),
        tb("Arti pengambilan fitur", "Pada enam penyimpanan, paralel menurunkan median sekitar tiga setengah kali dan persentil sembilan sembilan sekitar dua setengah kali. Waktu paralel tetap naik dengan jumlah penyimpanan karena yang terlama dari banyak pengambilan cenderung lebih lama, yaitu efek kipas keluar yang dibahas sebelumnya. Paralel membutuhkan klien yang dapat melakukan banyak panggilan sekaligus dan penanganan bila salah satu gagal. Simulasi mengasumsikan penyimpanan bebas satu sama lain, dan tidak memodelkan antrean di penyimpanan."),
        tb("Mencatat untuk pelatihan berikutnya", "Sistem yang menyajikan prediksi juga menghasilkan data untuk pelatihan berikutnya. Tetapi data itu terbentuk oleh keputusan sistem sendiri. Bila label hanya terlihat untuk permintaan yang disetujui, model baru dilatih hanya dari yang disetujui, dan tidak pernah belajar tentang yang ditolak. Ini disebut bias pencatatan atau bias seleksi."),
        CC(Z2, "Kode membuat populasi di mana hubungan fitur pertama dengan label berbentuk kuadrat. Model lama hanya menyetujui permintaan dengan fitur pertama positif dan label hanya terlihat untuk yang disetujui. Model baru berupa boosting dilatih pada catatan itu ditambah porsi eksplorasi acak dari yang ditolak, untuk porsi nol, lima persen, dua puluh persen, dan seratus persen. AUC dihitung pada populasi penuh, rata rata tiga ulangan.", "bias_pencatatan.py"),
        tb("Membaca bias pencatatan", "Tanpa eksplorasi, data latih sekitar lima ribu delapan ratus sembilan puluh sembilan baris dan AUC pada populasi penuh sekitar nol koma tujuh tiga delapan. Dengan eksplorasi lima persen dari yang ditolak, data sekitar enam ribu dua ratus empat baris dan AUC sekitar nol koma delapan dua enam. Dengan dua puluh persen, sekitar tujuh ribu seratus empat puluh satu baris dan AUC nol koma delapan tiga nol. Dengan seratus persen, dua belas ribu baris dan AUC sekitar nol koma delapan tiga tiga."),
        tb("Arti bias pencatatan", "Menambah sekitar tiga ratus baris acak dari yang ditolak, sekitar lima persen dari yang ditolak, menaikkan AUC populasi penuh sekitar sembilan poin, hampir seluruh jarak ke melatih dengan semua data. Tanpa eksplorasi model tidak pernah melihat sisi negatif fitur pertama dan memperlakukannya seperti sisi positif. Dalam contoh ini hubungannya sengaja berbentuk kuadrat sehingga bias terasa, dan besarnya pada data nyata bergantung pada seberapa berbeda daerah yang ditolak. Eksplorasi punya biaya nyata, yaitu menyetujui permintaan yang model lama anggap buruk, dan biaya itu harus ditimbang."),
        tb("Nilai ekstrem", "Sensor rusak, kesalahan konversi, atau permintaan jahat dapat menghasilkan nilai yang jauh di luar rentang data latih. Model linear akan mengikuti nilai itu secara proporsional. Pemotongan nilai ke rentang yang wajar, misalnya persentil data latih, membatasi dampak satu nilai aneh."),
        CC(Z3, "Kode melatih regresi logistik pada enam fitur normal. Saat melayani, tiap nilai fitur diganti dengan angka lima puluh kali lebih besar dengan peluang q, q nol, nol koma nol satu, dan nol koma nol lima. Dibandingkan tanpa perlindungan dengan pemotongan ke persentil nol koma lima dan sembilan puluh sembilan koma lima data latih, rata rata sepuluh ulangan.", "pemotongan_ekstrem.py"),
        tb("Membaca pemotongan", "Tanpa nilai ekstrem, keduanya memberi AUC sekitar nol koma delapan dua dua. Dengan satu persen nilai ekstrem, tanpa perlindungan sekitar nol koma tujuh sembilan empat dan dipotong sekitar nol koma delapan satu lima. Dengan lima persen, tanpa perlindungan sekitar nol koma tujuh nol enam dan dipotong sekitar nol koma tujuh delapan delapan."),
        tb("Arti pemotongan", "Dengan lima persen nilai ekstrem, pemotongan menyelamatkan sekitar delapan poin AUC dari kehilangan sekitar sebelas poin tanpa perlindungan, tetapi masih kehilangan sekitar tiga koma empat poin dari kondisi tanpa gangguan, karena nilai yang dipotong tetap berada di batas dan salah. Pemotongan tidak memulihkan nilai asli. Pada data berekor berat wajar, pemotongan ke persentil ekstrem dapat menghilangkan informasi nyata, dan itu tidak diukur di sini. Pemotongan juga baru layak bila disertai penghitungan seberapa sering ia terjadi."),
        tb("Kejadian ganda", "Pada sistem yang mencoba ulang, satu kejadian dapat terkirim lebih dari sekali. Fitur yang dihitung dari aliran, seperti jumlah klik dalam jendela, akan membengkak bila duplikat dihitung. Deduplikasi berdasarkan id kejadian mengatasi ini bila id tersedia dan stabil."),
        CC(Z4, "Kode membuat fitur hitungan dari proses Poisson dan label yang bergantung pada hitungan bersih. Saat melayani, tiap kejadian dikirim ganda dengan peluang d, yaitu nol, nol koma satu, nol koma tiga, dan nol koma lima. Dibandingkan hitungan mentah dengan hitungan yang sudah dideduplikasi, dengan AUC, rata rata prediksi, dan porsi keputusan positif pada ambang nol koma lima, rata rata sepuluh ulangan.", "kejadian_ganda.py"),
        tb("Membaca kejadian ganda", "AUC hitungan mentah sekitar nol koma tujuh tujuh delapan, nol koma tujuh tujuh lima, nol koma tujuh tujuh empat, dan nol koma tujuh tujuh empat untuk d nol, nol koma satu, nol koma tiga, dan nol koma lima, sedangkan AUC hitungan bersih tetap nol koma tujuh tujuh delapan. Rata rata prediksi mentah sekitar nol koma empat tujuh empat, nol koma empat sembilan delapan, nol koma lima empat dua, dan nol koma lima delapan satu, sedangkan yang bersih tetap nol koma empat tujuh empat. Porsi positif mentah sekitar nol koma tiga delapan dua, nol koma empat dua tiga, nol koma empat sembilan tiga, dan nol koma lima empat sembilan, sedangkan yang bersih tetap nol koma tiga delapan dua."),
        tb("Arti kejadian ganda", "AUC hampir tidak berubah, hanya turun sekitar empat per seribu, karena menggandakan hitungan secara acak hampir mempertahankan urutan. Tetapi keputusan pada ambang tetap berubah banyak: pada d nol koma lima porsi positif naik dari sekitar tiga puluh delapan ke sekitar lima puluh lima persen. Pelajarannya penting: metrik berbasis urutan seperti AUC dapat tidak mendeteksi masalah yang jelas mengubah keputusan, sehingga pemantauan juga harus mencakup rata rata prediksi dan porsi keputusan."),
        tb("Daftar periksa sambungan", "Sebelum rilis, periksa hal hal ini. Apakah fitur diambil paralel dan apakah kegagalan satu penyimpanan ditangani? Apakah catatan pelatihan memuat sebagian keputusan yang dieksplorasi? Apakah nilai ekstrem dibatasi dan seberapa sering terjadi? Apakah kejadian ganda dideduplikasi dengan id yang stabil? Dan apakah pemantauan mencakup rata rata prediksi, bukan hanya AUC?"),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan parameter pilihan saya. Pengambilan fitur mengasumsikan penyimpanan bebas. Bias pencatatan memakai hubungan kuadrat yang sengaja dirancang. Nilai ekstrem dibangkitkan dengan satu pola. Kejadian ganda dibangkitkan secara acak murni dan bukan dari pola coba ulang nyata."),
        E("H6-05-3-ex1", "mudah", "Tulis fungsi `gagal_rantai(p, k)` yang mengembalikan peluang rantai `k` tahap gagal bila tiap tahap berhasil dengan peluang `p`, yaitu `1 - p ** k`, dibulatkan empat desimal.", ST("gagal_rantai", "p, k"), PX("""
assert gagal_rantai(0.99, 3) == 0.0297
assert gagal_rantai(0.99, 10) == 0.0956
assert gagal_rantai(1, 5) == 0
assert gagal_rantai(0.5, 1) == 0.5
"""), "Peluang semua berhasil adalah `p ** k`.", X(C1)),
        E("H6-05-3-ex2", "sedang", "Tulis fungsi `latensi_gabungan(daftar, paralel)` yang mengembalikan waktu terlama bila `paralel` benar dan jumlah waktu bila salah, dibulatkan dua desimal. Kembalikan `0.0` bila daftar kosong.", ST("latensi_gabungan", "daftar, paralel"), PX("""
assert latensi_gabungan([8, 10, 12], True) == 12
assert latensi_gabungan([8, 10, 12], False) == 30
assert latensi_gabungan([], True) == 0.0
assert latensi_gabungan([5.5], False) == 5.5
"""), "Pakai `max` untuk paralel dan `sum` untuk serial.", X(C2)),
        E("H6-05-3-ex3", "sedang", "Tulis fungsi `potong(x, lo, hi)` yang mengembalikan daftar nilai `x` yang dipotong ke rentang dari `lo` sampai `hi`.", ST("potong", "x, lo, hi"), PX("""
assert potong([-5, 0, 5, 50], -1, 10) == [-1, 0, 5, 10]
assert potong([], 0, 1) == []
assert potong([3], 3, 3) == [3]
assert potong([1.5], 0, 1) == [1]
"""), "Gabungkan `min` dan `max` untuk tiap nilai.", X(C3)),
        E("H6-05-3-ex4", "menantang", "Tulis fungsi `ukuran_catatan(total, setuju, e)` yang mengembalikan jumlah baris catatan pelatihan bila semua `setuju` permintaan yang disetujui tercatat ditambah porsi `e` dari sisanya `total - setuju` yang dieksplorasi, dibulatkan satu desimal.", ST("ukuran_catatan", "total, setuju, e"), PX("""
assert ukuran_catatan(1000, 500, 0) == 500
assert ukuran_catatan(1000, 500, 0.05) == 525.0
assert ukuran_catatan(1000, 500, 1.0) == 1000.0
assert ukuran_catatan(1000, 1000, 0.2) == 1000.0
"""), "Sisa yang ditolak dikali porsi eksplorasi ditambahkan ke yang disetujui.", X(C4)),
    ],
    [
        M("Mengambil fitur dari beberapa penyimpanan satu per satu.", "Ambil paralel dan tangani kegagalan sebagian serta ukur persentil tinggi."),
        M("Melatih model baru hanya dari keputusan model lama.", "Sisihkan sebagian kecil eksplorasi acak dan catat kebijakan yang dipakai."),
        M("Hanya memantau AUC padahal keputusan pada ambang dapat bergeser.", "Pantau rata rata prediksi dan porsi keputusan positif juga."),
    ],
    [
        Q("Berapa kali lebih rendah persentil sembilan sembilan paralel dibanding serial pada enam penyimpanan di simulasi?", ["Sekitar dua setengah kali", "Sama", "Sepuluh kali", "Tidak berbeda"], 0, "Sekitar tiga puluh empat koma enam lawan delapan puluh tujuh koma sembilan milidetik.", hint="Baris k sama dengan enam."),
        Q("Berapa kenaikan AUC populasi penuh dari eksplorasi lima persen dari yang ditolak?", ["Sekitar sembilan poin", "Nol", "Sekitar satu poin", "Sekitar tiga puluh poin"], 0, "Dari sekitar nol koma tujuh tiga delapan ke nol koma delapan dua enam.", hint="Bandingkan baris nol dan lima persen."),
        Q("Mengapa pemotongan nilai ekstrem tidak memulihkan seluruh kualitas?", ["Nilai yang dipotong tetap berada di batas dan salah", "Pemotongan menambah derau", "Model lupa", "Data hilang"], 0, "Pada lima persen nilai ekstrem, AUC dipotong sekitar nol koma tujuh delapan delapan lawan nol koma delapan dua dua tanpa gangguan.", hint="Nilai asli tidak kembali."),
        Q("Apa pelajaran dari contoh kejadian ganda?", ["AUC hampir tidak berubah tetapi porsi keputusan positif berubah banyak", "AUC selalu mendeteksi masalah", "Kejadian ganda tidak berpengaruh", "Hitungan tidak berubah"], 0, "Porsi positif naik dari sekitar tiga puluh delapan ke sekitar lima puluh lima persen pada d nol koma lima.", hint="Bandingkan AUC dan porsi positif."),
        Q("Apa yang perlu ada agar deduplikasi bekerja?", ["Id kejadian yang stabil", "Model lebih besar", "Lebih banyak fitur", "Waktu lebih cepat"], 0, "Pasangan id dan pengguna yang sama dihitung sekali.", hint="Pengenal unik."),
    ],
    [
        "Ambil fitur dari beberapa penyimpanan secara paralel dan tangani kegagalan sebagian.",
        "Eksplorasi acak kecil mencegah model dilatih hanya dari keputusannya sendiri.",
        "Pemotongan membatasi dampak nilai ekstrem tetapi tidak memulihkan nilai asli.",
        "Pantau rata rata prediksi dan porsi keputusan, bukan hanya AUC, karena kejadian ganda tidak terlihat pada AUC.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 6"}]
write_module("H6", 5, "Pipeline serving", 105, [
    "Menjelaskan dan mengukur selisih pelatihan dan pelayanan dari praproses, satuan, dan nilai hilang",
    "Menjaga sambungan antar tahap: pemetaan nama, ketelitian angka, mode bayangan, dan rantai tahap",
    "Mengelola pengambilan fitur, catatan pelatihan, nilai ekstrem, dan kejadian ganda"
], [l1, l2, l3], video, REF)
