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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import roc_auc_score\nimport copy\ndef data(seed, n=4000, nt=10000):\n    r = np.random.default_rng(seed)\n    def buat(m):\n        X = r.normal(0, 1, (m, 20))\n        s = X[:, :6] @ np.array([1.0, 0.8, -0.7, 0.6, 0.5, -0.4]) + 0.8 * X[:, 0] * X[:, 1] + 0.6 * np.abs(X[:, 2]) - 0.5\n        return X, (r.random(m) < 1 / (1 + np.exp(-s))).astype(int)\n    X, y = buat(n); Xt, yt = buat(nt)\n    return X, y, Xt, yt\ndef latih(seed):\n    X, y, Xt, yt = data(seed)\n    m = MLPClassifier((32,), max_iter=300, random_state=seed).fit(X, y)\n    return m, Xt, yt\ndef kuantisasi(w, bits):\n    mx = np.abs(w).max()\n    if mx == 0:\n        return w.copy()\n    q = 2 ** (bits - 1) - 1\n    return np.round(w / mx * q) / q * mx\ndef skor(m, W, Xt):\n    h = np.maximum(Xt @ W[0] + m.intercepts_[0], 0)\n    z = h @ W[1] + m.intercepts_[1]\n    return 1 / (1 + np.exp(-z.ravel()))\n\nprint("jaringan kecil satu lapis tersembunyi tiga puluh dua unit, bobot dikuantisasi simetris per tensor ke b bit setelah pelatihan, AUC pada sepuluh ribu data uji dan ukuran bobot dalam byte, rata rata lima benih")\nprint("bit | AUC | ukuran bobot byte")\nres = {}\nfor s in range(5):\n    m, Xt, yt = latih(s)\n    for b in (32, 8, 6, 4, 3, 2):\n        W = [w if b == 32 else kuantisasi(w, b) for w in m.coefs_]\n        n = sum(w.size for w in W)\n        res.setdefault(b, []).append((roc_auc_score(yt, skor(m, W, Xt)), n * b / 8))\nfor b, v in res.items():\n    print(b, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("kuantisasi satu matriks bobot dua ratus lima puluh enam kali enam puluh empat dengan satu kolom yang skalanya dua puluh kali lebih besar, per tensor lawan per kolom, galat mutlak rata rata relatif terhadap rata rata nilai mutlak bobot, rata rata sepuluh ulangan")\ndef kuant(w, bits, axis=None):\n    q = 2 ** (bits - 1) - 1\n    if axis is None:\n        mx = np.abs(w).max()\n    else:\n        mx = np.abs(w).max(axis=axis, keepdims=True)\n    return np.round(w / mx * q) / q * mx\nprint("bit | galat per tensor | galat per kolom")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    w = r.normal(0, 1, (256, 64)); w[:, 0] *= 20\n    base = np.abs(w[:, 1:]).mean()\n    for b in (8, 4):\n        e1 = np.abs(kuant(w, b)[:, 1:] - w[:, 1:]).mean() / base\n        e2 = np.abs(kuant(w, b, axis=0)[:, 1:] - w[:, 1:]).mean() / base\n        res.setdefault(b, []).append((e1, e2))\nprint("galat dihitung pada enam puluh tiga kolom biasa saja")\nfor b, v in res.items():\n    print(b, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import roc_auc_score\nimport copy\ndef data(seed, n=4000, nt=10000):\n    r = np.random.default_rng(seed)\n    def buat(m):\n        X = r.normal(0, 1, (m, 20))\n        s = X[:, :6] @ np.array([1.0, 0.8, -0.7, 0.6, 0.5, -0.4]) + 0.8 * X[:, 0] * X[:, 1] + 0.6 * np.abs(X[:, 2]) - 0.5\n        return X, (r.random(m) < 1 / (1 + np.exp(-s))).astype(int)\n    X, y = buat(n); Xt, yt = buat(nt)\n    return X, y, Xt, yt\ndef latih(seed):\n    X, y, Xt, yt = data(seed)\n    m = MLPClassifier((32,), max_iter=300, random_state=seed).fit(X, y)\n    return m, Xt, yt\ndef kuantisasi(w, bits):\n    mx = np.abs(w).max()\n    if mx == 0:\n        return w.copy()\n    q = 2 ** (bits - 1) - 1\n    return np.round(w / mx * q) / q * mx\ndef skor(m, W, Xt):\n    h = np.maximum(Xt @ W[0] + m.intercepts_[0], 0)\n    z = h @ W[1] + m.intercepts_[1]\n    return 1 / (1 + np.exp(-z.ravel()))\n\nprint("pemangkasan besaran global tanpa pelatihan ulang pada jaringan kecil, porsi bobot yang dinolkan lawan AUC, rata rata lima benih")\nprint("porsi dipangkas | AUC")\nres = {}\nfor s in range(5):\n    m, Xt, yt = latih(s)\n    allw = np.concatenate([np.abs(w).ravel() for w in m.coefs_])\n    for f in (0.0, 0.5, 0.8, 0.9, 0.95, 0.99):\n        th = np.quantile(allw, f) if f > 0 else -1\n        W = [np.where(np.abs(w) > th, w, 0.0) for w in m.coefs_]\n        res.setdefault(f, []).append(roc_auc_score(yt, skor(m, W, Xt)))\nfor f, v in res.items():\n    print(f, round(float(np.mean(v)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("regresi logistik dengan penalti L satu pada seratus fitur dengan lima fitur informatif, kekuatan penalti C lawan jumlah koefisien bukan nol dan AUC uji, rata rata sepuluh ulangan")\nprint("C | koefisien bukan nol | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 100))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(X[:, :5] @ np.array([1.0, 0.9, 0.8, 0.7, 0.6]))))).astype(int)\n    X, y = buat(1000); Xt, yt = buat(10000)\n    for C in (1.0, 0.1, 0.03, 0.01):\n        m = LogisticRegression(penalty="l1", C=C, solver="liblinear", max_iter=500).fit(X, y)\n        res.setdefault(C, []).append(((m.coef_ != 0).sum(), roc_auc_score(yt, m.decision_function(Xt))))\nfor C, v in res.items():\n    print(C, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor\nfrom sklearn.metrics import roc_auc_score\nprint("distilasi: guru pohon boosting dua ratus pohon, murid pohon tunggal kedalaman empat dilatih dari label asli atau dari probabilitas guru, AUC uji, rata rata lima ulangan")\nprint("model | AUC")\nres = {}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 10))\n        sc = X[:, 0] * X[:, 1] + np.sin(2 * X[:, 2]) + 0.7 * X[:, 3] - 0.5 * (X[:, 4] > 0.5)\n        return X, (r.random(n) < 1 / (1 + np.exp(-1.5 * sc))).astype(int)\n    X, y = buat(4000); Xt, yt = buat(10000)\n    Xu = r.normal(0, 1, (20000, 10))\n    g = GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=s).fit(X, y)\n    pg = g.predict_proba\n    res.setdefault("guru", []).append(roc_auc_score(yt, pg(Xt)[:, 1]))\n    res.setdefault("murid dari label", []).append(roc_auc_score(yt, DecisionTreeClassifier(max_depth=4, random_state=0).fit(X, y).predict_proba(Xt)[:, 1]))\n    res.setdefault("murid dari probabilitas guru", []).append(roc_auc_score(yt, DecisionTreeRegressor(max_depth=4, random_state=0).fit(np.vstack([X, Xu]), np.r_[pg(X)[:, 1], pg(Xu)[:, 1]]).predict(Xt)))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("hutan acak dengan jumlah pohon berbeda, daya minimal daun sepuluh, AUC uji dan jumlah simpul total sebagai ukuran model, rata rata tiga ulangan")\nprint("pohon | AUC | simpul total")\nres = {}\nfor s in range(3):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 10))\n        sc = X[:, 0] * X[:, 1] + np.sin(2 * X[:, 2]) + 0.7 * X[:, 3]\n        return X, (r.random(n) < 1 / (1 + np.exp(-1.5 * sc))).astype(int)\n    X, y = buat(4000); Xt, yt = buat(10000)\n    for k in (1, 5, 20, 100):\n        m = RandomForestClassifier(k, min_samples_leaf=10, random_state=s, n_jobs=1).fit(X, y)\n        res.setdefault(k, []).append((roc_auc_score(yt, m.predict_proba(Xt)[:, 1]), sum(t.tree_.node_count for t in m.estimators_)))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("aproksimasi peringkat rendah lewat SVD pada matriks bobot dua ratus lima puluh enam kali dua ratus lima puluh enam, satu matriks dengan spektrum meluruh dan satu matriks acak Gauss, peringkat r lawan galat relatif Frobenius dan jumlah parameter relatif")\nr = np.random.default_rng(0)\nU, _ = np.linalg.qr(r.normal(0, 1, (256, 256))); V, _ = np.linalg.qr(r.normal(0, 1, (256, 256)))\nsv = 1.0 / (1 + np.arange(256)) ** 1.0\nA = (U * sv) @ V.T\nB = r.normal(0, 1, (256, 256))\nprint("peringkat | parameter relatif | galat spektrum meluruh | galat matriks acak")\nfor k in (8, 16, 32, 64, 128):\n    out = []\n    for M in (A, B):\n        u, s, vt = np.linalg.svd(M)\n        Mk = (u[:, :k] * s[:k]) @ vt[:k]\n        out.append(np.linalg.norm(M - Mk) / np.linalg.norm(M))\n    print(k, round(k * 512 / 65536, 3), round(float(out[0]), 3), round(float(out[1]), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("kuantisasi aktivasi berekor berat dengan rentang dari nilai minimum dan maksimum lawan rentang dari persentil sembilan sembilan koma sembilan, galat kuadrat rata rata relatif, rata rata sepuluh ulangan")\ndef kuant(x, lo, hi, bits):\n    n = 2 ** bits - 1\n    xc = np.clip(x, lo, hi)\n    return np.round((xc - lo) / (hi - lo) * n) / n * (hi - lo) + lo\nprint("bit | galat minimum maksimum | galat persentil")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    x = r.standard_t(3, 50000)\n    for b in (8, 6, 4):\n        e1 = np.mean((kuant(x, x.min(), x.max(), b) - x) ** 2) / np.mean(x ** 2)\n        lo, hi = np.percentile(x, [0.05, 99.95])\n        e2 = np.mean((kuant(x, lo, hi, b) - x) ** 2) / np.mean(x ** 2)\n        res.setdefault(b, []).append((e1, e2))\nfor b, v in res.items():\n    print(b, *[round(float(a), 4) for a in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nimport zlib, struct\nprint("ukuran berkas bobot setelah kompresi zlib, satu matriks lima ratus dua belas kali dua ratus lima puluh enam, empat varian: pecahan tiga puluh dua bit, bilangan bulat delapan bit, bilangan bulat delapan bit dengan sembilan puluh persen nol, dan empat bit dikemas dua per byte")\nr = np.random.default_rng(0)\nw = r.normal(0, 1, (512, 256))\nq8 = np.round(w / np.abs(w).max() * 127).astype(np.int8)\nth = np.quantile(np.abs(w), 0.9)\nq8s = np.where(np.abs(w) > th, q8, 0).astype(np.int8)\nq4 = np.round(w / np.abs(w).max() * 7).astype(np.int8) + 8\nq4 = q4.ravel().astype(np.uint8)\npak = (q4[0::2] << 4 | q4[1::2]).astype(np.uint8)\nprint("varian | byte mentah | byte setelah zlib")\nfor nama, arr in (("fp32", w.astype(np.float32)), ("int8", q8), ("int8 sembilan puluh persen nol", q8s), ("int4 dikemas", pak)):\n    b = arr.tobytes()\n    print(nama, len(b), len(zlib.compress(b, 9)))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("kuantisasi tiga bit per tensor pada regresi logistik, fitur dipisah per kelompok sehingga kelompok besar memakai lima kolom berbobot besar dan kelompok kecil sepuluh persen memakai lima kolom lain yang masing masing berbobot kecil, AUC keseluruhan lawan AUC kelompok kecil sebelum dan sesudah kuantisasi, simulasi rancangan, rata rata sepuluh ulangan")\nprint("kelompok | AUC penuh | AUC tiga bit")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        g = (r.random(n) < 0.1).astype(int)\n        X = r.normal(0, 1, (n, 10))\n        sc = np.where(g == 0, X[:, :5] @ np.array([4.0, 3.0, 2.0, 2.0, 1.0]), X[:, 5:] @ np.full(5, 0.5))\n        return X, g, (r.random(n) < 1 / (1 + np.exp(-sc))).astype(int)\n    X, g, y = buat(30000); Xt, gt, yt = buat(40000)\n    f = lambda X, g: np.c_[(1 - g)[:, None] * X[:, :5], g[:, None] * X[:, 5:]]\n    m = LogisticRegression(C=100, max_iter=2000).fit(f(X, g), y)\n    w = m.coef_.ravel().copy()\n    mx = np.abs(w).max(); q = 3\n    wq = np.round(w / mx * q) / q * mx\n    Z = f(Xt, gt)\n    for nama, mask in (("semua", np.ones(len(yt), bool)), ("kelompok kecil", gt == 1)):\n        res.setdefault(nama, []).append((roc_auc_score(yt[mask], Z[mask] @ w), roc_auc_score(yt[mask], Z[mask] @ wq)))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import roc_auc_score\nimport copy\ndef data(seed, n=4000, nt=10000):\n    r = np.random.default_rng(seed)\n    def buat(m):\n        X = r.normal(0, 1, (m, 20))\n        s = X[:, :6] @ np.array([1.0, 0.8, -0.7, 0.6, 0.5, -0.4]) + 0.8 * X[:, 0] * X[:, 1] + 0.6 * np.abs(X[:, 2]) - 0.5\n        return X, (r.random(m) < 1 / (1 + np.exp(-s))).astype(int)\n    X, y = buat(n); Xt, yt = buat(nt)\n    return X, y, Xt, yt\ndef latih(seed):\n    X, y, Xt, yt = data(seed)\n    m = MLPClassifier((32,), max_iter=300, random_state=seed).fit(X, y)\n    return m, Xt, yt\ndef kuantisasi(w, bits):\n    mx = np.abs(w).max()\n    if mx == 0:\n        return w.copy()\n    q = 2 ** (bits - 1) - 1\n    return np.round(w / mx * q) / q * mx\ndef skor(m, W, Xt):\n    h = np.maximum(Xt @ W[0] + m.intercepts_[0], 0)\n    z = h @ W[1] + m.intercepts_[1]\n    return 1 / (1 + np.exp(-z.ravel()))\n\nprint("jaringan kecil dikuantisasi ke b bit, porsi keputusan pada ambang nol koma lima yang berubah dan selisih probabilitas rata rata dibandingkan model asli, serta selisih AUC, rata rata lima benih")\nprint("bit | porsi keputusan berubah | selisih probabilitas | selisih AUC")\nres = {}\nfor s in range(5):\n    m, Xt, yt = latih(s)\n    p0 = skor(m, m.coefs_, Xt)\n    for b in (8, 6, 4, 3):\n        W = [kuantisasi(w, b) for w in m.coefs_]\n        p = skor(m, W, Xt)\n        res.setdefault(b, []).append((np.mean((p > 0.5) != (p0 > 0.5)), np.abs(p - p0).mean(), roc_auc_score(yt, p) - roc_auc_score(yt, p0)))\nfor b, v in res.items():\n    print(b, *[round(float(a), 4) for a in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import roc_auc_score\nimport copy\ndef data(seed, n=4000, nt=10000):\n    r = np.random.default_rng(seed)\n    def buat(m):\n        X = r.normal(0, 1, (m, 20))\n        s = X[:, :6] @ np.array([1.0, 0.8, -0.7, 0.6, 0.5, -0.4]) + 0.8 * X[:, 0] * X[:, 1] + 0.6 * np.abs(X[:, 2]) - 0.5\n        return X, (r.random(m) < 1 / (1 + np.exp(-s))).astype(int)\n    X, y = buat(n); Xt, yt = buat(nt)\n    return X, y, Xt, yt\ndef latih(seed):\n    X, y, Xt, yt = data(seed)\n    m = MLPClassifier((32,), max_iter=300, random_state=seed).fit(X, y)\n    return m, Xt, yt\ndef kuantisasi(w, bits):\n    mx = np.abs(w).max()\n    if mx == 0:\n        return w.copy()\n    q = 2 ** (bits - 1) - 1\n    return np.round(w / mx * q) / q * mx\ndef skor(m, W, Xt):\n    h = np.maximum(Xt @ W[0] + m.intercepts_[0], 0)\n    z = h @ W[1] + m.intercepts_[1]\n    return 1 / (1 + np.exp(-z.ravel()))\n\nprint("pemangkasan lalu kuantisasi digabung pada jaringan kecil: pangkas porsi f dengan besaran, kuantisasi delapan bit, ukuran simpan sebagai bobot bukan nol dikali tiga byte (nilai satu byte dan indeks dua byte) lawan padat tiga puluh dua bit, AUC, rata rata lima benih")\nprint("porsi dipangkas | AUC | ukuran relatif terhadap padat fp32")\nres = {}\nfor s in range(5):\n    m, Xt, yt = latih(s)\n    allw = np.concatenate([np.abs(w).ravel() for w in m.coefs_])\n    n = allw.size\n    for f in (0.0, 0.5, 0.8, 0.9):\n        th = np.quantile(allw, f) if f > 0 else -1\n        W = [kuantisasi(np.where(np.abs(w) > th, w, 0.0), 8) for w in m.coefs_]\n        nz = sum(int((w != 0).sum()) for w in W)\n        res.setdefault(f, []).append((roc_auc_score(yt, skor(m, W, Xt)), nz * 3 / (n * 4)))\nfor f, v in res.items():\n    print(f, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'

A1 = """
import math
def ukuran_byte(n_param, bit):
    return math.ceil(n_param * bit / 8)
"""
A2 = """
def kuantisasi_simetris(w, bit):
    if not w:
        return []
    mx = max(abs(x) for x in w)
    if mx == 0:
        return [0.0 for _ in w]
    q = 2 ** (bit - 1) - 1
    return [round(round(x / mx * q) / q * mx, 4) for x in w]
"""
A3 = """
def pangkas(w, porsi):
    k = int(porsi * len(w))
    urut = sorted(range(len(w)), key=lambda i: (abs(w[i]), i))
    nol = set(urut[:k])
    return [0.0 if i in nol else w[i] for i in range(len(w))]
"""
A4 = """
def galat_relatif(asli, kuant):
    if not asli:
        return 0.0
    rata = sum(abs(a) for a in asli) / len(asli)
    if rata == 0:
        return 0.0
    gal = sum(abs(a - b) for a, b in zip(asli, kuant)) / len(asli)
    return round(gal / rata, 4)
"""
B1 = """
def parameter_peringkat(m, n, r):
    return r * (m + n)
"""
B2 = """
def porsi_parameter(m, n, r):
    return round(r * (m + n) / (m * n), 4)
"""
B3 = """
def rentang_terpangkas(x, persen):
    s = sorted(x)
    k = int(len(s) * persen / 100)
    return (s[k], s[len(s) - 1 - k])
"""
B4 = """
def kuantisasi_per_kolom(matriks, bit):
    q = 2 ** (bit - 1) - 1
    n_kol = len(matriks[0])
    mx = [max(abs(baris[j]) for baris in matriks) for j in range(n_kol)]
    out = []
    for baris in matriks:
        o = []
        for j, v in enumerate(baris):
            if mx[j] == 0:
                o.append(0.0)
            else:
                o.append(round(round(v / mx[j] * q) / q * mx[j], 4))
        out.append(o)
    return out
"""
C1 = """
def pilih_opsi(opsi, toleransi):
    if not opsi:
        return None
    terbaik = max(a for _, _, a in opsi)
    layak = [(u, n) for n, u, a in opsi if a + 1e-9 >= terbaik - toleransi]
    return min(layak, key=lambda t: t[0])[1]
"""
C2 = """
def ukuran_relatif_sparse(n_total, nonzero, byte_nilai, byte_indeks):
    return round(nonzero * (byte_nilai + byte_indeks) / (n_total * 4), 4)
"""
C3 = """
def selisih_prob_rata(p1, p2):
    if not p1:
        return 0.0
    return round(sum(abs(a - b) for a, b in zip(p1, p2)) / len(p1), 4)
"""
C4 = """
def penurunan_terburuk(auc_penuh, auc_kuant):
    terbaik = None
    for nama in auc_penuh:
        d = round(auc_penuh[nama] - auc_kuant[nama], 4)
        if terbaik is None or d > terbaik[1]:
            terbaik = (nama, d)
    return terbaik
"""

l1 = lesson(
    "H6-02-1",
    "Kuantisasi, pemangkasan, dan ukuran model: bit, per kolom, bobot nol, dan penalti L satu",
    35,
    [
        "Menghitung ukuran model dari jumlah parameter dan jumlah bit",
        "Mengukur dampak kuantisasi bobot pada AUC dan memilih tingkat bit",
        "Membedakan kuantisasi per tensor dan per kolom saat ada bobot berskala besar",
        "Menilai pemangkasan bobot dan penalti L satu sebagai cara mengecilkan model"
    ],
    [
        tb("Mengapa model perlu dikecilkan", "Model yang akurat belum tentu dapat dilayani. Ukuran model menentukan memori yang dipakai, waktu memuatnya, lama unduhan ke perangkat pengguna, dan sering juga lama perhitungan. Kompresi model adalah kumpulan cara mengecilkan model dengan sedikit mengorbankan kualitas. Pelajaran ini membahas dua cara paling sederhana, yaitu mengurangi jumlah bit tiap bobot dan membuang bobot yang kecil."),
        tb("Ukuran dari jumlah bit", "Ukuran bobot sama dengan jumlah parameter dikali jumlah bit per parameter dibagi delapan. Bobot pecahan tiga puluh dua bit memakai empat byte per parameter, bilangan bulat delapan bit memakai satu byte, dan empat bit memakai setengah byte. Hitungan ini hanya mencakup bobot, bukan struktur model, bobot lain, atau kode yang memuatnya."),
        tb("Kuantisasi bobot", "Kuantisasi menggantikan bobot pecahan dengan nilai dari himpunan kecil yang berjarak sama. Pada kuantisasi simetris, nilai mutlak terbesar dalam tensor dipetakan ke bilangan bulat terbesar, dan bobot lain dibulatkan ke bilangan bulat terdekat pada skala itu. Saat dipakai, bilangan bulat dikalikan kembali dengan skala. Sesudah pelatihan, kuantisasi ini murah karena tidak perlu melatih ulang."),
        CC(X1, "Kode melatih jaringan kecil dengan satu lapis tersembunyi tiga puluh dua unit pada data dua puluh fitur, lalu mengkuantisasi kedua matriks bobotnya secara simetris per tensor ke tiga puluh dua, delapan, enam, empat, tiga, dan dua bit. Bias tidak dikuantisasi. AUC dihitung pada sepuluh ribu data uji dan dilaporkan bersama ukuran bobot dalam byte, rata rata lima benih.", "kuantisasi_bobot.py"),
        tb("Membaca kuantisasi bobot", "Dengan tiga puluh dua bit AUC sekitar nol koma delapan satu nol dan bobot memakai dua ribu enam ratus delapan puluh delapan byte. Dengan delapan dan enam bit AUC tetap sekitar nol koma delapan satu nol, dengan enam ratus tujuh puluh dua dan lima ratus empat byte. Dengan empat bit AUC sekitar nol koma delapan nol satu dan tiga ratus tiga puluh enam byte. Dengan tiga bit sekitar nol koma tujuh tujuh nol dan dua ratus lima puluh dua byte. Dengan dua bit sekitar nol koma enam tujuh satu dan seratus enam puluh delapan byte."),
        tb("Arti kuantisasi bobot", "Dari tiga puluh dua ke delapan bit ukuran turun menjadi seperempat tanpa perubahan AUC pada tiga desimal. Dari delapan ke empat bit ukuran turun lagi separuhnya dengan kehilangan sekitar satu poin AUC. Di bawah itu kualitas jatuh cepat: tiga bit kehilangan sekitar empat poin dan dua bit sekitar empat belas poin. Pola ini bergantung pada model dan data. Model yang lebih besar sering lebih tahan, tetapi itu tidak diukur di sini."),
        tb("Per tensor dan per kolom", "Kuantisasi per tensor memakai satu skala untuk seluruh matriks. Bila ada satu kolom berbobot jauh lebih besar, skala ditentukan oleh kolom itu dan kolom lain yang kecil kehilangan hampir semua ketelitian. Kuantisasi per kolom memberi tiap kolom skalanya sendiri, dengan biaya menyimpan satu skala tambahan per kolom."),
        CC(X2, "Kode membuat matriks bobot dua ratus lima puluh enam kali enam puluh empat berdistribusi normal, lalu mengalikan satu kolom dengan dua puluh. Dibandingkan kuantisasi per tensor dan per kolom pada delapan dan empat bit. Galat mutlak rata rata dibagi rata rata nilai mutlak bobot, dihitung hanya pada enam puluh tiga kolom biasa, rata rata sepuluh ulangan.", "kuantisasi_per_kolom.py"),
        tb("Membaca per tensor dan per kolom", "Pada delapan bit galat relatif per tensor sekitar nol koma satu empat tujuh dan per kolom sekitar nol koma nol nol tujuh. Pada empat bit galat per tensor sekitar satu koma nol nol nol dan per kolom sekitar nol koma satu tiga enam."),
        tb("Arti per tensor dan per kolom", "Pada empat bit satu kolom besar membuat skala per tensor begitu kasar sehingga semua bobot kolom biasa dibulatkan menjadi nol, dan itu terlihat dari galat relatif yang tepat satu. Per kolom menurunkan galat sekitar tujuh kali pada empat bit dan sekitar dua puluh satu kali pada delapan bit. Matriks ini dirancang dengan kolom besar yang ekstrem. Pada model nyata tingkat keparahannya berbeda dan harus diukur."),
        tb("Pemangkasan bobot", "Cara lain mengecilkan model adalah memangkas: bobot dengan besaran kecil diganti nol dengan anggapan sumbangannya kecil. Pemangkasan global memilih ambang dari seluruh bobot model. Ukuran file hanya mengecil bila nol disimpan secara hemat, misalnya dengan format jarang atau kompresi, dan kecepatan hanya naik bila perangkat keras memanfaatkan nol itu."),
        CC(X3, "Kode memakai jaringan kecil yang sama dan menolkan sebagian bobot dengan besaran terkecil secara global, tanpa pelatihan ulang. Porsi yang dipangkas adalah nol, lima puluh persen, delapan puluh persen, sembilan puluh persen, sembilan puluh lima persen, dan sembilan puluh sembilan persen. AUC dilaporkan, rata rata lima benih.", "pemangkasan_bobot.py"),
        tb("Membaca pemangkasan", "Tanpa pemangkasan AUC sekitar nol koma delapan satu nol. Pada lima puluh persen sekitar nol koma tujuh sembilan satu, pada delapan puluh persen sekitar nol koma tujuh empat delapan, pada sembilan puluh persen sekitar nol koma enam sembilan enam, pada sembilan puluh lima persen sekitar nol koma enam dua delapan, dan pada sembilan puluh sembilan persen sekitar nol koma empat tujuh sembilan."),
        tb("Arti pemangkasan", "Tanpa pelatihan ulang, membuang separuh bobot saja sudah mengurangi sekitar dua poin AUC, dan delapan puluh persen mengurangi sekitar enam poin. Pada sembilan puluh sembilan persen AUC turun di bawah nol koma lima, yang berarti sisa bobot menghasilkan urutan yang lebih buruk daripada acak pada data uji. Jaringan sekecil ini tidak punya banyak bobot berlebih. Model yang jauh lebih besar biasanya lebih tahan, dan pelatihan ulang setelah memangkas biasanya memulihkan sebagian kualitas, tetapi keduanya tidak diukur di sini."),
        tb("Penalti L satu", "Cara yang berbeda adalah membuat model jarang sejak pelatihan. Penalti L satu pada regresi logistik mendorong banyak koefisien menjadi tepat nol. Kekuatan penalti diatur oleh C, dan C yang lebih kecil berarti penalti lebih kuat. Koefisien nol tidak perlu disimpan atau dihitung."),
        CC(X4, "Kode membuat seratus fitur dengan hanya lima yang informatif, melatih regresi logistik berpenalti L satu dengan C satu, nol koma satu, nol koma nol tiga, dan nol koma nol satu, lalu menghitung jumlah koefisien bukan nol dan AUC pada sepuluh ribu data uji, rata rata sepuluh ulangan.", "penalti_l1.py"),
        tb("Membaca penalti L satu", "Dengan C satu ada sekitar sembilan puluh empat koma tujuh koefisien bukan nol dan AUC sekitar nol koma delapan satu tiga. Dengan nol koma satu sekitar empat puluh tiga koma enam dan AUC nol koma delapan tiga tiga. Dengan nol koma nol tiga sekitar enam koma dua dan AUC nol koma delapan empat nol. Dengan nol koma nol satu sekitar tiga koma tujuh dan AUC nol koma tujuh sembilan nol."),
        tb("Arti penalti L satu", "Model dengan sekitar enam koefisien bukan nol lebih akurat daripada model yang hampir padat, karena fitur noise ikut terbuang. Ini berbeda dari pemangkasan sesudah pelatihan: di sini kualitas dapat naik, bukan hanya turun. Pada C paling kecil sekitar tiga koma tujuh koefisien tersisa dan sebagian fitur informatif ikut hilang, sehingga AUC turun sekitar lima poin dari yang terbaik. Contoh ini sengaja dirancang dengan banyak fitur noise, jadi pada data yang semua fiturnya berguna hasilnya tidak akan sebaik itu."),
        tb("Memilih di antara cara", "Kuantisasi mengecilkan tiap bobot dan tidak mengubah jumlah bobot. Pemangkasan mengubah jumlah bobot menjadi lebih sedikit. Penalti L satu mengubahnya sejak pelatihan. Ketiganya dapat digabung, dan pilihan bergantung pada apa yang dibatasi: ukuran unduhan, memori, atau waktu perhitungan. Karena tiap cara punya titik jatuh sendiri, titik itu perlu diukur pada model dan data yang akan dilayani."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan jaringan yang dipakai sangat kecil. Ukuran dihitung dari bobot saja. Kecepatan perhitungan tidak diukur karena bergantung pada perangkat keras. Matriks per kolom dirancang dengan kolom ekstrem. Contoh L satu dirancang dengan banyak fitur noise."),
        E("H6-02-1-ex1", "mudah", "Tulis fungsi `ukuran_byte(n_param, bit)` yang mengembalikan ukuran bobot dalam byte, yaitu `n_param * bit / 8` dibulatkan ke atas.", ST("ukuran_byte", "n_param, bit"), PX("""
assert ukuran_byte(1000, 32) == 4000
assert ukuran_byte(1000, 4) == 500
assert ukuran_byte(3, 3) == 2
assert ukuran_byte(0, 8) == 0
"""), "Gunakan `math.ceil` dari pustaka math.", X(A1)),
        E("H6-02-1-ex2", "sedang", "Tulis fungsi `kuantisasi_simetris(w, bit)` yang menerima daftar bobot dan mengembalikan daftar bobot terkuantisasi: `mx` adalah nilai mutlak terbesar, `q = 2 ** (bit - 1) - 1`, dan tiap nilai menjadi `round(x / mx * q) / q * mx` dibulatkan empat desimal. Kembalikan daftar kosong bila `w` kosong dan nol bila `mx` nol.", ST("kuantisasi_simetris", "w, bit"), PX("""
assert kuantisasi_simetris([1.0, 0.2, -0.6], 3) == [1.0, 0.3333, -0.6667]
assert kuantisasi_simetris([0, 0], 4) == [0.0, 0.0]
assert kuantisasi_simetris([2.0, -0.4], 8) == [2.0, -0.3937]
assert kuantisasi_simetris([], 8) == []
"""), "Hitung `mx` dari nilai mutlak, lalu bulatkan dua kali: ke bilangan bulat, lalu hasil akhir ke empat desimal.", X(A2)),
        E("H6-02-1-ex3", "sedang", "Tulis fungsi `pangkas(w, porsi)` yang menolkan `int(porsi * len(w))` bobot dengan nilai mutlak terkecil dan mengembalikan daftar baru. Bila nilai mutlak sama, pilih indeks yang lebih kecil lebih dulu. Bobot yang dipangkas menjadi `0.0`.", ST("pangkas", "w, porsi"), PX("""
assert pangkas([0.1, -0.5, 0.3, -0.2], 0.5) == [0.0, -0.5, 0.3, 0.0]
assert pangkas([1, 2], 0) == [1, 2]
assert pangkas([1, 2, 3], 1.0) == [0.0, 0.0, 0.0]
assert pangkas([5, -4, 3, 2], 0.25) == [5, -4, 3, 0.0]
"""), "Urutkan indeks berdasarkan pasangan nilai mutlak dan indeks.", X(A3)),
        E("H6-02-1-ex4", "menantang", "Tulis fungsi `galat_relatif(asli, kuant)` yang mengembalikan galat mutlak rata rata antara dua daftar dibagi rata rata nilai mutlak `asli`, dibulatkan empat desimal. Kembalikan `0.0` bila `asli` kosong atau rata rata nilai mutlaknya nol.", ST("galat_relatif", "asli, kuant"), PX("""
assert galat_relatif([1, -1], [1, -1]) == 0.0
assert galat_relatif([2, 2], [1, 3]) == 0.5
assert galat_relatif([0, 0], [1, 1]) == 0.0
assert galat_relatif([1, 2, 3], [1, 2, 4]) == 0.1667
"""), "Hitung penyebut lebih dulu dan tangani nol sebelum membagi.", X(A4)),
    ],
    [
        M("Mengira kuantisasi selalu aman pada delapan bit untuk semua model.", "Ukur AUC dan keputusan pada model yang akan dilayani, jangan hanya mengandalkan hasil model lain."),
        M("Memakai satu skala untuk seluruh matriks yang punya kolom berskala sangat besar.", "Pakai skala per kolom atau per kelompok dan bandingkan galatnya."),
        M("Memangkas banyak bobot lalu mengira file otomatis mengecil dan lebih cepat.", "Simpan nol dengan format hemat dan ukur ukuran serta waktu sebenarnya pada perangkat keras tujuan."),
    ],
    [
        Q("Berapa byte bobot dari seribu parameter dengan empat bit?", ["Lima ratus", "Empat ribu", "Seribu", "Dua ratus lima puluh"], 0, "Seribu dikali empat dibagi delapan sama dengan lima ratus.", hint="Bit dibagi delapan."),
        Q("Apa yang terjadi pada AUC jaringan kecil saat bobot dikuantisasi ke empat bit pada simulasi?", ["Turun sekitar satu poin dari nol koma delapan satu nol ke nol koma delapan nol satu", "Tetap persis sama", "Turun menjadi acak", "Naik sepuluh poin"], 0, "Pada tiga bit penurunan menjadi sekitar empat poin dan pada dua bit sekitar empat belas poin.", hint="Lihat baris empat bit."),
        Q("Mengapa kuantisasi per kolom jauh lebih akurat pada matriks dengan satu kolom berskala besar?", ["Tiap kolom memakai skala sendiri sehingga kolom kecil tidak dibulatkan menjadi nol", "Karena memakai lebih banyak bit", "Karena kolom besar dibuang", "Karena bobot dilatih ulang"], 0, "Pada empat bit galat per tensor tepat satu karena semua bobot kolom biasa menjadi nol.", hint="Skala ditentukan oleh nilai terbesar."),
        Q("Apa kekurangan pemangkasan tanpa pelatihan ulang pada jaringan sekecil itu?", ["AUC turun cepat, sekitar dua poin pada lima puluh persen dan enam poin pada delapan puluh persen", "Tidak ada kekurangan", "AUC naik", "Ukuran bertambah"], 0, "Pada sembilan puluh sembilan persen AUC bahkan di bawah nol koma lima.", hint="Lihat tabel pemangkasan."),
        Q("Mengapa penalti L satu dapat menaikkan AUC pada contoh?", ["Fitur noise terbuang dan hanya fitur informatif yang tersisa", "Karena model menjadi lebih besar", "Karena data bertambah", "Karena bit berkurang"], 0, "Dengan sekitar enam koefisien bukan nol AUC sekitar nol koma delapan empat nol, lebih tinggi daripada model padat.", hint="Seratus fitur, lima informatif."),
    ],
    [
        "Ukuran bobot sama dengan parameter dikali bit dibagi delapan.",
        "Kuantisasi sesudah pelatihan murah, tetapi titik jatuhnya harus diukur pada model sendiri.",
        "Skala per kolom menyelamatkan kuantisasi saat ada kolom berskala besar.",
        "Pemangkasan dan penalti L satu mengurangi jumlah bobot, dan ukuran file hanya turun bila nol disimpan dengan hemat.",
    ],
    [],
)

l2 = lesson(
    "H6-02-2",
    "Distilasi, ukuran ansambel, peringkat rendah, dan kalibrasi rentang aktivasi",
    35,
    [
        "Melatih model murid kecil dari probabilitas model guru dan membandingkannya",
        "Mengukur hasil menurun saat jumlah pohon ansambel ditambah",
        "Menghitung penghematan parameter dari aproksimasi peringkat rendah",
        "Memilih rentang kuantisasi aktivasi dari data yang berekor berat"
    ],
    [
        tb("Mengubah struktur, bukan hanya presisi", "Pelajaran sebelumnya mengecilkan model dengan mengubah presisi bobot atau membuang bobot. Cara lain mengubah struktur: melatih model yang lebih kecil untuk meniru model besar, memakai lebih sedikit anggota ansambel, atau mengganti matriks besar dengan dua matriks kecil. Pelajaran ini mengukur ketiganya, lalu kembali ke kuantisasi untuk bagian yang paling sering salah, yaitu rentang aktivasi."),
        tb("Distilasi", "Pada distilasi, model besar yang akurat disebut guru dan model kecil yang akan dilayani disebut murid. Murid dilatih agar keluarannya mendekati probabilitas guru, bukan hanya label asli. Probabilitas guru memuat informasi yang lebih kaya daripada label nol atau satu, dan guru dapat memberi label pada data tanpa label sehingga murid melihat lebih banyak contoh."),
        CC(Y1, "Kode melatih guru pohon boosting dua ratus pohon pada empat ribu butir dengan aturan label non linear. Dua murid berupa pohon tunggal kedalaman empat dibandingkan: satu dilatih dari label asli dan satu dilatih dari probabilitas guru pada data latih ditambah dua puluh ribu butir tanpa label. AUC dihitung pada sepuluh ribu data uji, rata rata lima ulangan.", "distilasi.py"),
        tb("Membaca distilasi", "Guru memberi AUC sekitar nol koma delapan satu empat. Murid dari label asli memberi sekitar nol koma tujuh tiga lima dan murid dari probabilitas guru sekitar nol koma tujuh empat empat."),
        tb("Arti distilasi", "Murid dari guru lebih baik sekitar satu poin daripada murid dari label, tetapi masih sekitar tujuh poin di bawah guru. Pada contoh ini distilasi membantu sedikit dan tidak menutup jarak, karena pohon kedalaman empat memang terlalu sederhana untuk aturan yang dipelajari guru. Distilasi memindahkan kemampuan guru hanya sejauh kapasitas murid memungkinkan. Besarnya manfaat pada tugas lain tidak dapat disimpulkan dari satu simulasi ini."),
        tb("Ukuran ansambel", "Ansambel seperti hutan acak memperbaiki akurasi dengan merata ratakan banyak pohon, dan ukuran model tumbuh sebanding dengan jumlah pohon. Karena hasil menurun, ada titik di mana menambah pohon hanya menambah ukuran dan waktu prediksi."),
        CC(Y2, "Kode melatih hutan acak dengan satu, lima, dua puluh, dan seratus pohon dengan daun minimal sepuluh butir pada empat ribu butir latih. Dilaporkan AUC pada sepuluh ribu data uji dan jumlah simpul total sebagai ukuran model, rata rata tiga ulangan.", "ukuran_ansambel.py"),
        tb("Membaca ukuran ansambel", "Satu pohon memberi AUC sekitar nol koma enam delapan empat dengan sekitar tiga ratus enam puluh delapan simpul. Lima pohon memberi nol koma tujuh enam tujuh dengan sekitar seribu delapan ratus tiga puluh enam simpul. Dua puluh pohon memberi nol koma delapan nol nol dengan sekitar tujuh ribu dua ratus lima puluh tiga simpul. Seratus pohon memberi nol koma delapan satu satu dengan sekitar tiga puluh enam ribu tiga ratus sembilan belas simpul."),
        tb("Arti ukuran ansambel", "Dari lima ke dua puluh pohon AUC naik sekitar tiga koma tiga poin. Dari dua puluh ke seratus pohon ukuran naik lima kali lipat tetapi AUC hanya naik sekitar satu koma satu poin. Bila anggaran ukuran ketat, memotong ansambel dari seratus ke dua puluh pohon menghemat sekitar delapan puluh persen simpul dengan biaya sekitar satu poin AUC pada simulasi ini. Titik yang tepat bergantung pada data."),
        tb("Peringkat rendah", "Matriks bobot besar sering dapat didekati oleh hasil kali dua matriks yang lebih sempit. Untuk matriks dengan m baris dan n kolom, aproksimasi peringkat r menyimpan r dikali jumlah m dan n parameter, bukan m dikali n. Penghematan hanya nyata bila r jauh lebih kecil dari separuh ukuran matriks, dan galat bergantung pada seberapa cepat nilai singular meluruh."),
        CC(Y3, "Kode membuat dua matriks dua ratus lima puluh enam kali dua ratus lima puluh enam: satu dengan nilai singular yang meluruh seperti satu per indeks, dan satu berisi bilangan acak normal. Aproksimasi peringkat delapan, enam belas, tiga puluh dua, enam puluh empat, dan seratus dua puluh delapan dihitung dengan SVD. Dilaporkan porsi parameter dan galat relatif Frobenius.", "peringkat_rendah.py"),
        tb("Membaca peringkat rendah", "Untuk spektrum meluruh, peringkat delapan memakai sekitar enam koma dua persen parameter dengan galat sekitar nol koma dua enam tiga. Peringkat tiga puluh dua memakai dua puluh lima persen dengan galat sekitar nol koma satu dua delapan. Peringkat enam puluh empat memakai lima puluh persen dengan galat sekitar nol koma nol delapan empat. Untuk matriks acak, galat pada peringkat tiga puluh dua sekitar nol koma tujuh delapan sembilan dan pada peringkat seratus dua puluh delapan sekitar nol koma tiga dua enam."),
        tb("Arti peringkat rendah", "Spektrum yang meluruh dapat dikompres dengan galat kecil, tetapi matriks acak hampir tidak dapat: pada seperempat parameter galatnya sekitar tujuh puluh sembilan persen dari norma matriks. Pada peringkat seratus dua puluh delapan jumlah parameter sama dengan matriks asli, jadi tidak ada penghematan walau galat tinggal sekitar tiga puluh tiga persen. Matriks bobot nyata ada di antara dua kasus ini, dan hanya pengukuran pada bobot sendiri yang menunjukkan di mana. Galat Frobenius juga bukan galat AUC, jadi aproksimasi harus dinilai ulang pada metrik tugas."),
        tb("Kalibrasi rentang aktivasi", "Selain bobot, aktivasi sering ikut dikuantisasi, dan rentangnya tidak diketahui sebelumnya sehingga diperkirakan dari data kalibrasi. Memakai nilai minimum dan maksimum membuat rentang ditentukan oleh nilai ekstrem. Memotong pada persentil membuang ekstrem itu dengan anggapan jarang terjadi."),
        CC(Y4, "Kode membangkitkan lima puluh ribu aktivasi dari distribusi t dengan tiga derajat kebebasan, yang berekor berat. Dibandingkan kuantisasi ke delapan, enam, dan empat bit dengan rentang dari nilai minimum dan maksimum lawan rentang dari persentil nol koma nol lima sampai sembilan puluh sembilan koma sembilan lima. Galat kuadrat rata rata dibagi daya sinyal, rata rata sepuluh ulangan.", "rentang_aktivasi.py"),
        tb("Membaca rentang aktivasi", "Pada delapan bit galat minimum maksimum sekitar nol koma nol nol empat tiga dan persentil sekitar nol koma nol empat nol sembilan. Pada enam bit sekitar nol koma nol tujuh satu satu dan nol koma nol empat lima tiga. Pada empat bit sekitar satu koma nol dua enam sembilan dan nol koma satu dua empat."),
        tb("Arti rentang aktivasi", "Hasilnya tidak searah. Pada delapan bit rentang penuh lebih baik sekitar sepuluh kali, karena galat pemotongan pada persentil lebih besar daripada galat pembulatan. Pada empat bit rentang penuh membuat galat melebihi daya sinyal, dan memotong ekstrem menurunkan galat sekitar delapan kali. Jadi pilihan rentang bergantung pada jumlah bit dan ekor data, dan tidak ada aturan yang selalu benar. Ekstrem yang dipotong juga bisa penting bagi model, dan itu tidak diukur di sini."),
        tb("Memilih cara mengecilkan", "Ketiga cara di atas menjawab pertanyaan yang berbeda. Distilasi menjawab bagaimana model kecil dapat belajar dari model besar. Pengurangan ansambel menjawab berapa anggota yang layak dipertahankan. Peringkat rendah menjawab matriks mana yang punya struktur yang dapat dimampatkan. Karena itu urutan kerja yang masuk akal adalah mengukur dulu di mana ukuran model terkonsentrasi, lalu memilih cara yang menyasar bagian itu, bukan mencoba semua cara sekaligus."),
        tb("Menggabungkan cara", "Cara kompresi dapat ditumpuk: murid hasil distilasi dapat dikuantisasi, dan matriks peringkat rendah dapat dikuantisasi juga. Setiap tumpukan menambah galat, dan galat itu tidak selalu bisa dijumlahkan dari galat tiap cara, karena satu cara dapat memperbesar efek cara lain. Karena itu model akhir tetap harus dinilai penuh pada data uji, bukan hanya dihitung dari hasil tiap tahap."),
        tb("Menilai dengan metrik tugas", "Ukuran seperti galat Frobenius atau galat kuadrat aktivasi mudah dihitung, tetapi hanya perantara. Yang dipedulikan pengguna adalah metrik tugas, misalnya AUC atau keputusan yang berubah. Dua aproksimasi dengan galat bobot yang sama dapat menghasilkan AUC yang berbeda, dan sebaliknya. Karena itu metrik perantara dipakai untuk menyaring pilihan, dan metrik tugas dipakai untuk memutuskan."),
        tb("Batas contoh", "Contoh ini terbatas. Guru, murid, dan data adalah simulasi dengan model pohon sederhana. Ukuran ansambel dihitung dalam simpul, bukan byte atau waktu. Dua matriks pada peringkat rendah dirancang untuk memperlihatkan kedua ujung spektrum. Aktivasi dibangkitkan dari satu distribusi dan bukan dari jaringan nyata."),
        E("H6-02-2-ex1", "mudah", "Tulis fungsi `parameter_peringkat(m, n, r)` yang mengembalikan jumlah parameter aproksimasi peringkat `r` untuk matriks `m` kali `n`, yaitu `r * (m + n)`.", ST("parameter_peringkat", "m, n, r"), PX("""
assert parameter_peringkat(256, 256, 8) == 4096
assert parameter_peringkat(10, 5, 1) == 15
assert parameter_peringkat(4, 4, 0) == 0
assert parameter_peringkat(100, 50, 3) == 450
"""), "Kalikan peringkat dengan jumlah m dan n.", X(B1)),
        E("H6-02-2-ex2", "sedang", "Tulis fungsi `porsi_parameter(m, n, r)` yang mengembalikan jumlah parameter peringkat `r` dibagi `m * n`, dibulatkan empat desimal.", ST("porsi_parameter", "m, n, r"), PX("""
assert porsi_parameter(256, 256, 8) == 0.0625
assert porsi_parameter(10, 10, 5) == 1.0
assert porsi_parameter(100, 50, 3) == 0.09
assert porsi_parameter(4, 4, 0) == 0.0
"""), "Pakai `round` dengan empat desimal.", X(B2)),
        E("H6-02-2-ex3", "sedang", "Tulis fungsi `rentang_terpangkas(x, persen)` yang mengurutkan `x`, mengambil `k = int(len(x) * persen / 100)`, lalu mengembalikan pasangan `(nilai ke k, nilai ke len(x) - 1 - k)` dari daftar terurut.", ST("rentang_terpangkas", "x, persen"), PX("""
assert rentang_terpangkas(list(range(1, 11)), 10) == (2, 9)
assert rentang_terpangkas(list(range(10)), 0) == (0, 9)
assert rentang_terpangkas([5], 0) == (5, 5)
assert rentang_terpangkas([3, 1, 2], 40) == (2, 2)
"""), "Urutkan dulu dan gunakan indeks dari kedua ujung.", X(B3)),
        E("H6-02-2-ex4", "menantang", "Tulis fungsi `kuantisasi_per_kolom(matriks, bit)` yang menerima matriks sebagai daftar baris dan mengkuantisasi tiap kolom secara simetris dengan nilai mutlak terbesar kolom itu sebagai skala: `q = 2 ** (bit - 1) - 1` dan tiap nilai menjadi `round(round(v / mx * q) / q * mx, 4)`. Kolom dengan `mx` nol menjadi `0.0`.", ST("kuantisasi_per_kolom", "matriks, bit"), PX("""
assert kuantisasi_per_kolom([[1.0, 10.0], [-0.4, 4.0]], 3) == [[1.0, 10.0], [-0.3333, 3.3333]]
assert kuantisasi_per_kolom([[0, 0], [0, 0]], 4) == [[0.0, 0.0], [0.0, 0.0]]
assert kuantisasi_per_kolom([[2.0]], 8) == [[2.0]]
assert kuantisasi_per_kolom([[1.0, -1.0]], 2) == [[1.0, -1.0]]
"""), "Hitung daftar skala per kolom lebih dulu.", X(B4)),
    ],
    [
        M("Mengira murid hasil distilasi akan menyamai guru.", "Ukur jarak murid ke guru pada data uji dan pastikan kapasitas murid cukup."),
        M("Menambah anggota ansambel tanpa melihat kenaikan ukuran dan waktu.", "Buat kurva AUC terhadap ukuran lalu pilih titik yang masih memenuhi anggaran."),
        M("Memakai rentang minimum dan maksimum atau rentang persentil tanpa membandingkan.", "Bandingkan keduanya pada jumlah bit yang dipakai dan data aktivasi sebenarnya."),
    ],
    [
        Q("Apa selisih AUC murid dari probabilitas guru dengan murid dari label pada simulasi?", ["Sekitar satu poin lebih baik, dan masih sekitar tujuh poin di bawah guru", "Sama dengan guru", "Lebih buruk lima poin", "Tidak ada perbedaan sama sekali"], 0, "Nol koma tujuh empat empat lawan nol koma tujuh tiga lima, sedangkan guru nol koma delapan satu empat.", hint="Bandingkan tiga baris."),
        Q("Berapa kenaikan AUC dari dua puluh ke seratus pohon pada hutan acak simulasi?", ["Sekitar satu koma satu poin dengan simpul lima kali lebih banyak", "Sekitar sepuluh poin", "Tidak naik", "Turun"], 0, "Dari nol koma delapan nol nol ke nol koma delapan satu satu, simpul dari sekitar tujuh ribu ke tiga puluh enam ribu.", hint="Hasil menurun."),
        Q("Berapa parameter aproksimasi peringkat tiga puluh dua untuk matriks dua ratus lima puluh enam kali dua ratus lima puluh enam, dibanding matriks asli?", ["Seperempat", "Separuh", "Sama", "Seperdelapan"], 0, "Tiga puluh dua dikali lima ratus dua belas dibagi enam puluh lima ribu lima ratus tiga puluh enam sama dengan nol koma dua lima.", hint="Peringkat dikali jumlah m dan n."),
        Q("Mengapa matriks acak tidak cocok untuk peringkat rendah?", ["Nilai singularnya tidak meluruh sehingga galat tetap besar", "Terlalu kecil", "Bilangannya negatif", "SVD gagal"], 0, "Pada seperempat parameter galatnya sekitar nol koma tujuh sembilan.", hint="Lihat kolom matriks acak."),
        Q("Kapan rentang persentil lebih baik daripada rentang penuh pada simulasi aktivasi?", ["Pada empat bit, ketika ekstrem membuat langkah terlalu kasar", "Pada delapan bit saja", "Tidak pernah", "Pada semua bit"], 0, "Pada empat bit galat turun dari sekitar satu koma nol dua tujuh ke nol koma satu dua empat, tetapi pada delapan bit rentang penuh lebih baik.", hint="Bandingkan baris empat dan delapan bit."),
    ],
    [
        "Distilasi memindahkan kemampuan guru hanya sejauh kapasitas murid memungkinkan.",
        "Ansambel punya hasil menurun, jadi pilih ukuran dari kurva AUC terhadap ukuran.",
        "Peringkat rendah hanya menghemat bila spektrum bobot meluruh dan peringkat jauh di bawah separuh.",
        "Rentang kuantisasi aktivasi perlu dibandingkan pada jumlah bit yang dipakai, karena pemenangnya berubah.",
    ],
    [],
)

l3 = lesson(
    "H6-02-3",
    "Menilai model terkompresi: ukuran setelah kompresi berkas, kelompok kecil, keputusan yang berubah, dan gabungan pemangkasan dengan kuantisasi",
    35,
    [
        "Membandingkan ukuran berkas bobot setelah kompresi umum untuk beberapa format",
        "Memeriksa dampak kompresi pada kelompok kecil, bukan hanya pada AUC keseluruhan",
        "Mengukur porsi keputusan yang berubah setelah kuantisasi",
        "Menggabungkan pemangkasan dan kuantisasi lalu memilih opsi dari anggaran ukuran dan toleransi AUC"
    ],
    [
        tb("Dari angka ke keputusan", "Dua pelajaran sebelumnya mengukur satu cara kompresi pada satu waktu. Pelajaran ini membahas cara menilai hasilnya sebelum model terkompresi dilayani: ukuran berkas yang sebenarnya, siapa yang dirugikan, berapa keputusan yang berubah, dan bagaimana menggabungkan cara cara itu dengan pilihan yang masuk akal."),
        tb("Ukuran berkas yang sebenarnya", "Jumlah bit dikali parameter hanyalah ukuran teoretis. Berkas yang dikirim biasanya dimampatkan lagi oleh kompresi umum, dan hasilnya bergantung pada isi. Bobot pecahan acak hampir tidak termampatkan, sedangkan bobot yang banyak nol sangat termampatkan."),
        CC(Z1, "Kode membuat satu matriks bobot lima ratus dua belas kali dua ratus lima puluh enam berdistribusi normal, lalu menyimpannya dalam empat bentuk: pecahan tiga puluh dua bit, bilangan bulat delapan bit, bilangan bulat delapan bit dengan sembilan puluh persen bobot terkecil dinolkan, dan empat bit dikemas dua nilai per byte. Dilaporkan ukuran mentah dan ukuran setelah dimampatkan dengan zlib.", "ukuran_berkas.py"),
        tb("Membaca ukuran berkas", "Pecahan tiga puluh dua bit berukuran lima ratus dua puluh empat ribu dua ratus delapan puluh delapan byte dan menjadi sekitar empat ratus delapan puluh tujuh ribu seratus dua puluh setelah zlib. Delapan bit berukuran seratus tiga puluh satu ribu tujuh puluh dua byte dan menjadi sekitar seratus tiga belas ribu tiga ratus. Delapan bit dengan sembilan puluh persen nol tetap seratus tiga puluh satu ribu tujuh puluh dua byte mentah dan menjadi sekitar dua puluh dua ribu empat ratus lima puluh delapan. Empat bit dikemas berukuran enam puluh lima ribu lima ratus tiga puluh enam byte dan menjadi sekitar empat puluh tujuh ribu enam ratus."),
        tb("Arti ukuran berkas", "Kompresi umum hampir tidak membantu bobot pecahan acak karena hanya menghemat sekitar tujuh persen. Kuantisasi delapan bit dan zlib bersama memberi berkas sekitar empat kali lebih kecil daripada pecahan yang dimampatkan. Nol yang banyak mengubah gambarnya: berkas delapan bit dengan sembilan puluh persen nol menjadi sekitar lima kali lebih kecil daripada delapan bit tanpa pemangkasan. Bobot di sini acak normal tanpa struktur, jadi bobot nyata dapat termampatkan berbeda, dan hanya mengukur berkas yang akan dikirim yang memberi angka sebenarnya."),
        tb("Kelompok kecil", "AUC keseluruhan dapat menyembunyikan kerugian pada kelompok kecil. Kuantisasi per tensor membulatkan bobot kecil menjadi nol, dan bobot kecil itu bisa saja satu satunya sinyal bagi kelompok yang jarang. Evaluasi berbasis slice yang dibahas sebelumnya berlaku juga untuk model terkompresi."),
        CC(Z2, "Kode merancang simulasi dengan kelompok besar yang memakai lima kolom berbobot besar dan kelompok kecil sebesar sepuluh persen yang memakai lima kolom lain dengan bobot sekitar nol koma lima. Regresi logistik dilatih, lalu bobotnya dikuantisasi ke tiga bit per tensor. AUC dihitung untuk semua butir dan untuk kelompok kecil sebelum dan sesudah kuantisasi, rata rata sepuluh ulangan.", "kompresi_kelompok_kecil.py"),
        tb("Membaca kelompok kecil", "AUC keseluruhan sekitar nol koma sembilan enam dua sebelum dan nol koma sembilan empat tujuh sesudah kuantisasi tiga bit. AUC kelompok kecil sekitar nol koma tujuh lima sembilan sebelum dan nol koma lima nol nol sesudahnya."),
        tb("Arti kelompok kecil", "AUC keseluruhan turun sekitar satu setengah poin, yang tampak dapat diterima, sedangkan kelompok kecil kehilangan sekitar dua puluh enam poin dan menjadi sama dengan acak. Sebabnya dalam simulasi ini jelas: seluruh bobot kelompok kecil lebih kecil dari separuh langkah kuantisasi dan dibulatkan menjadi nol. Ini rancangan untuk memperlihatkan mekanisme, jadi besar kerugian pada model nyata tidak dapat disimpulkan. Pelajarannya adalah menghitung metrik per kelompok sebelum dan sesudah kompresi, bukan hanya yang keseluruhan."),
        tb("Keputusan yang berubah", "AUC mengukur urutan, tetapi sistem mengambil keputusan pada ambang tertentu. Dua model dengan AUC yang hampir sama dapat memutuskan berbeda pada banyak butir. Setelah kompresi, porsi keputusan yang berubah menunjukkan seberapa besar perilaku sistem bergeser walau metrik agregat nyaris tetap."),
        CC(Z3, "Kode mengkuantisasi jaringan kecil ke delapan, enam, empat, dan tiga bit, lalu membandingkan keluarannya dengan model asli pada sepuluh ribu data uji. Dilaporkan porsi keputusan pada ambang nol koma lima yang berubah, selisih probabilitas rata rata, dan selisih AUC, rata rata lima benih.", "keputusan_berubah.py"),
        tb("Membaca keputusan berubah", "Pada delapan bit sekitar nol koma nol nol empat tujuh keputusan berubah, selisih probabilitas nol koma nol nol tiga enam, dan selisih AUC nol. Pada enam bit sekitar nol koma nol satu delapan tiga, nol koma nol satu empat enam, dan selisih AUC sekitar nol koma nol nol nol satu. Pada empat bit sekitar nol koma nol delapan empat tujuh, nol koma nol enam tujuh tujuh, dan selisih AUC sekitar minus nol koma nol nol delapan enam. Pada tiga bit sekitar nol koma satu tujuh tujuh empat, nol koma satu empat tiga empat, dan selisih AUC sekitar minus nol koma nol tiga sembilan delapan."),
        tb("Arti keputusan berubah", "Pada enam bit AUC praktis tidak berubah tetapi sekitar satu koma delapan persen keputusan berbeda dari model asli. Pada empat bit, AUC hanya turun kurang dari satu poin tetapi sekitar delapan setengah persen keputusan berbeda. Bila keputusan itu berdampak pada pengguna, misalnya persetujuan atau penolakan, angka ini sama pentingnya dengan AUC. Butir yang berubah biasanya yang dekat ambang, tetapi itu tidak diperiksa di sini."),
        tb("Menggabungkan pemangkasan dan kuantisasi", "Pemangkasan dan kuantisasi dapat dipakai bersama: bobot yang tersisa dikuantisasi, dan yang nol tidak disimpan. Format jarang menyimpan tiap nilai bukan nol bersama indeksnya, sehingga bila nilai memakai satu byte dan indeks dua byte, tiap bobot tersisa memakai tiga byte."),
        CC(Z4, "Kode memangkas jaringan kecil secara global lalu mengkuantisasi sisa bobot ke delapan bit. Ukuran dihitung sebagai jumlah bobot bukan nol dikali tiga byte, dibandingkan dengan ukuran padat pecahan tiga puluh dua bit. Porsi yang dipangkas adalah nol, lima puluh persen, delapan puluh persen, dan sembilan puluh persen, rata rata lima benih.", "pangkas_dan_kuantisasi.py"),
        tb("Membaca gabungan", "Tanpa pemangkasan AUC sekitar nol koma delapan satu nol dan ukuran relatif sekitar nol koma tujuh empat. Pada lima puluh persen AUC sekitar nol koma tujuh sembilan satu dengan ukuran nol koma tiga tujuh lima. Pada delapan puluh persen AUC sekitar nol koma tujuh empat delapan dengan ukuran nol koma satu lima satu. Pada sembilan puluh persen AUC sekitar nol koma enam sembilan enam dengan ukuran nol koma nol tujuh enam."),
        tb("Arti gabungan", "Format jarang dengan tiga byte per bobot baru menguntungkan bila lebih dari dua pertiga bobot nol. Pada lima puluh persen pemangkasan, ukuran nol koma tiga tujuh lima justru lebih besar daripada kuantisasi delapan bit yang padat, yaitu sekitar nol koma dua lima. Pada delapan puluh persen ukuran turun ke sekitar nol koma satu lima, tetapi AUC turun sekitar enam poin dibanding model awal. Jadi gabungan tidak otomatis menang, dan perlu dibandingkan dengan pilihan sederhana seperti hanya kuantisasi."),
        tb("Memilih dengan anggaran", "Keputusan akhir biasanya berbentuk: pilih opsi terkecil yang penurunan AUC-nya masih dalam toleransi. Toleransi ditetapkan dari tujuan produk, bukan dari kenyamanan. Bila tidak ada opsi yang memenuhi, jawabannya adalah model yang lebih kecil dari awal, atau melatih ulang setelah kompresi, bukan melonggarkan toleransi diam diam."),
        tb("Memeriksa sebelum rilis", "Daftar periksa singkat sebelum model terkompresi dilayani: ukuran berkas yang sebenarnya, AUC keseluruhan dan per kelompok, porsi keputusan yang berubah, dan waktu respons pada perangkat tujuan. Dua yang terakhir bergantung pada perangkat keras dan tidak dapat disimpulkan dari simulasi pada pelajaran ini."),
        tb("Mengapa pelatihan ulang membantu", "Semua kompresi pada pelajaran ini dilakukan sesudah pelatihan, tanpa melatih lagi. Pelatihan ulang dengan bobot terkompresi, atau pelatihan yang sadar kuantisasi, memberi model kesempatan menyesuaikan sisa bobot terhadap pembulatan atau pemangkasan. Praktik umum menunjukkan itu sering memulihkan sebagian kualitas, tetapi besarnya bergantung pada model dan tidak diukur di sini. Karena itu angka di atas sebaiknya dibaca sebagai batas bawah kualitas yang masih dapat diperbaiki, bukan sebagai batas akhir."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi. Bobot pada contoh berkas acak normal. Kelompok kecil dirancang agar bobotnya dibulatkan menjadi nol. Biaya format jarang memakai asumsi tiga byte per bobot. Waktu respons dan memori nyata pada perangkat tidak diukur."),
        E("H6-02-3-ex1", "mudah", "Tulis fungsi `ukuran_relatif_sparse(n_total, nonzero, byte_nilai, byte_indeks)` yang mengembalikan ukuran format jarang dibanding ukuran padat pecahan tiga puluh dua bit, yaitu `nonzero * (byte_nilai + byte_indeks) / (n_total * 4)`, dibulatkan empat desimal.", ST("ukuran_relatif_sparse", "n_total, nonzero, byte_nilai, byte_indeks"), PX("""
assert ukuran_relatif_sparse(1000, 100, 1, 2) == 0.075
assert ukuran_relatif_sparse(1000, 1000, 1, 2) == 0.75
assert ukuran_relatif_sparse(10, 0, 1, 2) == 0.0
assert ukuran_relatif_sparse(8, 4, 2, 2) == 0.5
"""), "Penyebutnya empat byte per bobot padat.", X(C2)),
        E("H6-02-3-ex2", "sedang", "Tulis fungsi `selisih_prob_rata(p1, p2)` yang mengembalikan selisih mutlak rata rata antara dua daftar probabilitas, dibulatkan empat desimal. Kembalikan `0.0` bila daftar kosong.", ST("selisih_prob_rata", "p1, p2"), PX("""
assert selisih_prob_rata([0.5, 0.5], [0.7, 0.3]) == 0.2
assert selisih_prob_rata([], []) == 0.0
assert selisih_prob_rata([1], [1]) == 0.0
assert selisih_prob_rata([0.1, 0.9], [0.2, 0.7]) == 0.15
"""), "Jumlahkan selisih mutlak lalu bagi dengan panjang daftar.", X(C3)),
        E("H6-02-3-ex3", "sedang", "Tulis fungsi `penurunan_terburuk(auc_penuh, auc_kuant)` yang menerima dua kamus nama kelompok ke AUC dan mengembalikan pasangan `(nama, selisih)` dengan selisih `auc_penuh - auc_kuant` terbesar, dibulatkan empat desimal. Bila seri, pilih nama yang muncul lebih dulu. Kembalikan `None` bila kosong.", ST("penurunan_terburuk", "auc_penuh, auc_kuant"), PX("""
assert penurunan_terburuk({'semua': 0.962, 'kecil': 0.759}, {'semua': 0.947, 'kecil': 0.5}) == ('kecil', 0.259)
assert penurunan_terburuk({'a': 0.8}, {'a': 0.85}) == ('a', -0.05)
assert penurunan_terburuk({}, {}) is None
assert penurunan_terburuk({'a': 0.8, 'b': 0.9}, {'a': 0.7, 'b': 0.8}) == ('a', 0.1)
"""), "Perbarui hasil hanya bila selisih lebih besar secara ketat.", X(C4)),
        E("H6-02-3-ex4", "menantang", "Tulis fungsi `pilih_opsi(opsi, toleransi)` yang menerima daftar tupel `(nama, ukuran, auc)` dan mengembalikan nama opsi dengan ukuran terkecil di antara opsi yang AUC-nya tidak lebih rendah dari AUC terbaik dikurangi `toleransi`. Pakai `a + 1e-9 >= terbaik - toleransi` sebagai pembanding. Kembalikan `None` bila daftar kosong.", ST("pilih_opsi", "opsi, toleransi"), PX("""
o = [('fp32', 100, 0.81), ('int8', 25, 0.81), ('int4', 12, 0.80), ('int2', 6, 0.67)]
assert pilih_opsi(o, 0.01) == 'int4'
assert pilih_opsi(o, 0) == 'int8'
assert pilih_opsi(o, 0.2) == 'int2'
assert pilih_opsi([], 0.1) is None
"""), "Cari AUC terbaik dulu, saring yang layak, lalu ambil ukuran terkecil.", X(C1)),
    ],
    [
        M("Menilai kompresi hanya dari AUC keseluruhan.", "Hitung AUC per kelompok dan porsi keputusan yang berubah sebelum dan sesudah kompresi."),
        M("Mengira format jarang selalu lebih kecil dari format padat berbit rendah.", "Bandingkan ukuran sebenarnya, termasuk biaya indeks, dengan pilihan padat sederhana."),
        M("Menghitung ukuran dari jumlah bit saja.", "Ukur berkas yang akan dikirim setelah kompresi umum dan setelah memuat model pada perangkat."),
    ],
    [
        Q("Apa yang terjadi pada AUC kelompok kecil setelah kuantisasi tiga bit pada simulasi?", ["Turun dari sekitar nol koma tujuh lima sembilan menjadi sekitar nol koma lima nol nol", "Tetap sama", "Naik", "Turun satu poin"], 0, "Sementara AUC keseluruhan hanya turun sekitar satu setengah poin.", hint="Bandingkan baris semua dan kelompok kecil."),
        Q("Berapa porsi keputusan yang berubah pada empat bit di simulasi?", ["Sekitar delapan setengah persen", "Nol persen", "Sekitar enam puluh persen", "Sekitar nol koma lima persen"], 0, "Walau AUC hanya turun kurang dari satu poin.", hint="Kolom porsi keputusan berubah."),
        Q("Mengapa bobot pecahan acak hampir tidak mengecil dengan zlib?", ["Isinya hampir acak sehingga tidak ada pola untuk dimampatkan", "zlib hanya untuk teks", "Bobot terlalu kecil", "Karena memakai delapan bit"], 0, "Penghematan hanya sekitar tujuh persen pada simulasi.", hint="Bandingkan ukuran mentah dan setelah zlib."),
        Q("Kapan format jarang dengan tiga byte per bobot lebih kecil daripada delapan bit padat?", ["Bila lebih dari dua pertiga bobot nol", "Selalu", "Bila lebih dari separuh bobot nol", "Tidak pernah"], 0, "Delapan bit padat memakai satu byte per bobot, jadi jarang menang bila bobot tersisa kurang dari sepertiga.", hint="Tiga byte lawan satu byte."),
        Q("Bagaimana memilih opsi terkompresi dengan benar?", ["Pilih yang terkecil dengan penurunan AUC dalam toleransi yang ditetapkan dari tujuan produk", "Pilih yang paling kecil apa pun hasilnya", "Pilih yang AUC-nya tertinggi saja", "Pilih secara acak"], 0, "Bila tidak ada yang memenuhi, perkecil model awal atau latih ulang, bukan melonggarkan toleransi diam diam.", hint="Toleransi dari tujuan."),
    ],
    [
        "Ukur ukuran berkas setelah kompresi umum, bukan hanya jumlah bit.",
        "Hitung AUC per kelompok dan porsi keputusan yang berubah, selain AUC keseluruhan.",
        "Format jarang baru untung bila sebagian besar bobot nol.",
        "Pilih opsi terkecil dalam toleransi yang ditetapkan dari tujuan produk.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 6"}]
write_module("H6", 2, "Kompresi model", 105, [
    "Mengecilkan model dengan kuantisasi, pemangkasan, penalti L satu, distilasi, pengurangan ansambel, dan peringkat rendah",
    "Memilih rentang dan skala kuantisasi serta memahami kapan satu cara lebih baik dari yang lain",
    "Menilai model terkompresi dari ukuran berkas, kelompok kecil, keputusan yang berubah, dan anggaran ukuran"
], [l1, l2, l3], video, REF)
