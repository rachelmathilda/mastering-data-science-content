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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef jaringan(X, y, bug, lr, langkah, benih=0, lebar=32):\n    r = np.random.default_rng(benih)\n    n, d = X.shape\n    W1 = r.normal(0, 0.5, (d, lebar)); b1 = np.zeros(lebar)\n    W2 = r.normal(0, 0.5, (lebar, 1)); b2 = np.zeros(1)\n    for _ in range(langkah):\n        h = np.tanh(X @ W1 + b1)\n        p = 1 / (1 + np.exp(-(h @ W2 + b2)))[:, 0] if False else (1 / (1 + np.exp(-(h @ W2 + b2))))[:, 0]\n        dz2 = ((p - y) / n)[:, None]\n        gW2 = h.T @ dz2; gb2 = dz2.sum(0)\n        dh = dz2 @ W2.T\n        dz1 = dh * (1 - h ** 2)\n        gW1 = X.T @ dz1; gb1 = dz1.sum(0)\n        if bug == "tanda":\n            gW1 = -gW1\n        W1 -= lr * gW1; b1 -= lr * gb1; W2 -= lr * gW2; b2 -= lr * gb2\n    h = np.tanh(X @ W1 + b1)\n    p = (1 / (1 + np.exp(-(h @ W2 + b2))))[:, 0]\n    loss = float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12)))\n    return loss, float(np.mean((p > 0.5) == y))\n\nprint("jaringan kecil dilatih menghafal enam belas butir berlabel acak, tiga ribu langkah, rata rata tiga benih, menguji versi benar, galat tanda pada gradien lapisan pertama, laju belajar terlalu besar, dan laju belajar terlalu kecil")\nprint("versi | loss akhir | akurasi latih")\nr = np.random.default_rng(0)\nX = r.normal(0, 1, (16, 4))\ny = r.integers(0, 2, 16).astype(float)\nfor nama, bug, lr in (("benar", None, 0.5), ("galat tanda", "tanda", 0.5), ("laju belajar terlalu besar", None, 60.0), ("laju belajar terlalu kecil", None, 0.0005)):\n    hasil = [jaringan(X, y, bug, lr, 3000, benih=s) for s in range(3)]\n    print(nama, round(float(np.mean([h[0] for h in hasil])), 4), round(float(np.mean([h[1] for h in hasil])), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("uji gradien: gradien analitik dibandingkan dengan beda hingga pada lima belas entri bobot, galat relatif terbesar untuk versi benar, turunan tanh yang salah, dan gradien yang lupa dibagi banyak butir")\nr = np.random.default_rng(1)\nn, d, m = 12, 3, 5\nX = r.normal(0, 1, (n, d)); y = r.integers(0, 2, n).astype(float)\nW1 = r.normal(0, 0.5, (d, m)); W2 = r.normal(0, 0.5, (m, 1))\ndef muat(W1):\n    h = np.tanh(X @ W1)\n    p = (1 / (1 + np.exp(-(h @ W2))))[:, 0]\n    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)), h, p\ndef analitik(mode):\n    _, h, p = muat(W1)\n    dz2 = ((p - y) / (1 if mode == "lupa bagi" else n))[:, None]\n    dh = dz2 @ W2.T\n    turun = (1 - h) if mode == "turunan salah" else (1 - h ** 2)\n    return X.T @ (dh * turun)\ndef numerik():\n    g = np.zeros_like(W1)\n    for i in range(d):\n        for j in range(m):\n            A = W1.copy(); A[i, j] += 1e-5\n            B = W1.copy(); B[i, j] -= 1e-5\n            g[i, j] = (muat(A)[0] - muat(B)[0]) / 2e-5\n    return g\ngn = numerik()\nprint("versi | galat relatif terbesar")\nfor mode in ("benar", "turunan salah", "lupa bagi"):\n    ga = analitik(mode)\n    gal = np.abs(ga - gn) / np.maximum(np.abs(ga) + np.abs(gn), 1e-12)\n    print(mode, float(gal.max()))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("loss awal jaringan tiga kelas seimbang pada skala inisialisasi berbeda, rata rata dua puluh inisialisasi, bandingkan dengan logaritma natural tiga")\nr = np.random.default_rng(0)\nn, d, k = 600, 8, 3\nX = r.normal(0, 1, (n, d))\ny = np.arange(n) % 3\ndef loss_awal(skala, s):\n    q = np.random.default_rng(s)\n    W1 = q.normal(0, skala, (d, 16)); W2 = q.normal(0, skala, (16, k))\n    z = np.tanh(X @ W1) @ W2\n    z = z - z.max(1, keepdims=True)\n    lp = z - np.log(np.exp(z).sum(1, keepdims=True))\n    return -float(np.mean(lp[np.arange(n), y]))\nprint("logaritma natural tiga", round(math.log(3), 4))\nfor skala in (0.01, 0.3, 1.0, 5.0):\n    print("skala inisialisasi", skala, round(float(np.mean([loss_awal(skala, s) for s in range(20)])), 4))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.feature_selection import SelectKBest, f_classif\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import StratifiedKFold\nprint("uji label acak: label murni acak tanpa sinyal, seratus butir dan lima ratus fitur derau, pemilihan sepuluh fitur terbaik di dalam lipatan lawan di luar lipatan, AUC validasi silang lima lipatan, rata rata sepuluh ulangan")\nprint("pipeline | AUC pada label acak")\nres = {"seleksi di dalam lipatan": [], "seleksi di luar lipatan sebelum membagi": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X = r.normal(0, 1, (100, 500)); y = r.integers(0, 2, 100)\n    Xp = SelectKBest(f_classif, k=10).fit_transform(X, y)\n    for nama in res:\n        aucs = []\n        for tr, te in StratifiedKFold(5, shuffle=True, random_state=s).split(X, y):\n            if nama.startswith("seleksi di dalam"):\n                sel = SelectKBest(f_classif, k=10).fit(X[tr], y[tr])\n                A, B = sel.transform(X[tr]), sel.transform(X[te])\n            else:\n                A, B = Xp[tr], Xp[te]\n            aucs.append(roc_auc_score(y[te], LogisticRegression(max_iter=300).fit(A, y[tr]).predict_proba(B)[:, 1]))\n        res[nama].append(np.mean(aucs))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("kurva belajar: AUC latih dan validasi untuk pohon kedalaman satu dan pohon tanpa batas pada tiga ukuran data latih, rata rata sepuluh ulangan, simulasi dengan hubungan non linear dan sedikit derau")\nprint("model | n latih | AUC latih | AUC validasi | selisih")\nfor nama, kw in (("pohon kedalaman satu", {"max_depth": 1}), ("pohon tanpa batas", {})):\n    for n in (50, 200, 800):\n        a, b = [], []\n        for s in range(10):\n            r = np.random.default_rng(s)\n            def buat(m):\n                X = r.normal(0, 1, (m, 4))\n                z = 1.5 * np.sin(2 * X[:, 0]) + X[:, 1] * X[:, 2]\n                return X, (r.random(m) < 1 / (1 + np.exp(-2 * z))).astype(int)\n            X, y = buat(n); Xv, yv = buat(3000)\n            m = DecisionTreeClassifier(random_state=0, **kw).fit(X, y)\n            a.append(roc_auc_score(y, m.predict_proba(X)[:, 1])); b.append(roc_auc_score(yv, m.predict_proba(Xv)[:, 1]))\n        print(nama, n, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3), round(float(np.mean(a) - np.mean(b)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("kurva validasi: regresi logistik dengan penalti berbeda, enam puluh butir latih dan empat puluh fitur, rata rata sepuluh ulangan, nilai C kecil berarti penalti kuat")\nprint("C | AUC latih | AUC validasi")\nfor C in (0.00001, 0.001, 0.1, 10.0, 1000.0):\n    a, b = [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 40))\n            z = X[:, :4] @ np.array([1.0, 0.8, 0.6, 0.4])\n            return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(60); Xv, yv = buat(3000)\n        m = LogisticRegression(C=C, max_iter=2000).fit(X, y)\n        a.append(roc_auc_score(y, m.predict_proba(X)[:, 1])); b.append(roc_auc_score(yv, m.predict_proba(Xv)[:, 1]))\n    print(C, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import cross_val_predict\nprint("mencari label salah: sepuluh persen label latih dibalik, loss per butir dari prediksi di luar lipatan, enam puluh butir dengan loss terbesar, rata rata sepuluh ulangan")\npres, aucp, aucs = [], [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 5))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.6])\n        return X, (r.random(m) < 1 / (1 + np.exp(-2 * z))).astype(int)\n    X, y = buat(600); Xt, yt = buat(3000)\n    flip = r.random(600) < 0.1\n    yn = np.where(flip, 1 - y, y)\n    p = cross_val_predict(RandomForestClassifier(40, min_samples_leaf=5, random_state=0, n_jobs=1), X, yn, cv=5, method="predict_proba")[:, 1]\n    loss = -(yn * np.log(p + 1e-6) + (1 - yn) * np.log(1 - p + 1e-6))\n    atas = np.argsort(-loss)[:60]\n    pres.append(flip[atas].mean())\n    keep = np.setdiff1d(np.arange(600), atas)\n    m1 = RandomForestClassifier(40, min_samples_leaf=5, random_state=0, n_jobs=1).fit(X, yn)\n    m2 = RandomForestClassifier(40, min_samples_leaf=5, random_state=0, n_jobs=1).fit(X[keep], yn[keep])\n    aucp.append(roc_auc_score(yt, m1.predict_proba(Xt)[:, 1])); aucs.append(roc_auc_score(yt, m2.predict_proba(Xt)[:, 1]))\nprint("porsi label salah di antara enam puluh teratas", round(float(np.mean(pres)), 3), "porsi dasar", 0.1)\nprint("AUC uji sebelum membuang", round(float(np.mean(aucp)), 3), "setelah membuang enam puluh butir", round(float(np.mean(aucs)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("fitur salah gabung: kolom kedua pada data latih bergeser satu baris, AUC univariat tiap fitur dan AUC model pada data uji bersih, rata rata sepuluh ulangan")\nprint("kondisi | AUC univariat fitur nol, satu, dua, tiga, empat | AUC model pada data uji bersih")\nres = {"benar": ([], []), "kolom satu bergeser": ([], [])}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 5))\n        z = X[:, :3] @ np.array([1.0, 0.9, 0.8])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(1500); Xt, yt = buat(3000)\n    for nama in res:\n        A = X.copy()\n        if nama != "benar":\n            A[:, 1] = np.roll(A[:, 1], 1)\n        uni = [roc_auc_score(y, A[:, j]) for j in range(5)]\n        res[nama][0].append(uni)\n        res[nama][1].append(roc_auc_score(yt, LogisticRegression(max_iter=500).fit(A, y).predict_proba(Xt)[:, 1]))\nfor nama, (u, m) in res.items():\n    print(nama, [round(float(v), 3) for v in np.mean(u, axis=0)], round(float(np.mean(m)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nprint("uji perilaku: fitur nol dan satu informatif positif, fitur dua sampai empat derau, uji invarians dengan derau pada fitur derau dan uji arah dengan menaikkan fitur nol satu satuan, porsi keputusan atau probabilitas yang melanggar, rata rata sepuluh ulangan")\nprint("model | porsi keputusan berubah oleh derau pada fitur derau | porsi probabilitas turun saat fitur nol naik")\nres = {"regresi logistik": ([], []), "hutan acak": ([], [])}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 5))\n        z = X[:, :2] @ np.array([1.2, 0.8])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(300); Xt, _ = buat(2000)\n    ms = {"regresi logistik": LogisticRegression(max_iter=500).fit(X, y), "hutan acak": RandomForestClassifier(40, random_state=0, n_jobs=1).fit(X, y)}\n    Xd = Xt.copy(); Xd[:, 2:] += r.normal(0, 1, (2000, 3))\n    Xu = Xt.copy(); Xu[:, 0] += 1.0\n    for nama, m in ms.items():\n        p0 = m.predict_proba(Xt)[:, 1]\n        res[nama][0].append(np.mean((m.predict_proba(Xd)[:, 1] > 0.5) != (p0 > 0.5)))\n        res[nama][1].append(np.mean(m.predict_proba(Xu)[:, 1] < p0 - 1e-9))\nfor nama, (a, b) in res.items():\n    print(nama, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("stabilitas numerik: softmax naif lawan softmax stabil pada logit dengan skala satu, seratus, dan seribu, eksponen seribu, dan logaritma nol")\ndef naif(z):\n    e = np.exp(z)\n    return e / e.sum()\ndef stabil(z):\n    e = np.exp(z - z.max())\n    return e / e.sum()\nbase = np.array([2.0, 1.0, 0.1])\nfor skala in (1, 100, 1000):\n    z = base * skala\n    a, b = naif(z), stabil(z)\n    print("skala", skala, "naif", [round(float(v), 4) for v in a], "stabil", [round(float(v), 4) for v in b], "jumlah stabil", round(float(b.sum()), 4))\nprint("exp seribu secara langsung", float(np.exp(1000.0)))\np = np.array([1.0, 0.0])\nprint("log langsung pada nol", float(np.log(p[1])), "dengan pemotongan", round(float(np.log(max(p[1], 1e-12))), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy import stats\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("deteksi kerusakan masukan: statistik Kolmogorov Smirnov tiap fitur antara data latih dan data produksi, fitur dua berubah satuan seratus kali lipat, fitur tiga bergeser kecil, fitur empat tidak berubah, dan AUC model pada kedua data")\nr = np.random.default_rng(0)\ndef buat(m, rusak):\n    X = r.normal(0, 1, (m, 5))\n    z = X[:, :3] @ np.array([1.0, 0.8, 0.6])\n    y = (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    if rusak:\n        X[:, 2] = X[:, 2] * 100\n        X[:, 3] = X[:, 3] + 0.1\n    return X, y\nX, y = buat(3000, False); Xp, yp = buat(3000, True)\nfor j in range(5):\n    t = stats.ks_2samp(X[:, j], Xp[:, j])\n    print("fitur", j, "statistik", round(float(t.statistic), 3), "p", round(float(t.pvalue), 4))\nm = LogisticRegression(max_iter=500).fit(X, y)\nXs, ys = buat(3000, False)\nprint("AUC pada data serupa data latih", round(roc_auc_score(ys, m.predict_proba(Xs)[:, 1]), 3))\nprint("AUC pada data produksi rusak", round(roc_auc_score(yp, m.predict_proba(Xp)[:, 1]), 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("uji set emas: dua versi boosting beda hanya pada subsample satu lawan nol koma delapan setelah refaktor, AUC pada data uji lawan perbedaan prediksi pada dua ratus butir emas, rata rata sepuluh ulangan")\ndauc, mad, porsi = [], [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.0, 0.8, 0.6]) + 0.5 * np.sin(2 * X[:, 3])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(500); Xt, yt = buat(3000); Xe, _ = buat(200)\n    a = GradientBoostingClassifier(n_estimators=60, subsample=1.0, random_state=0).fit(X, y)\n    b = GradientBoostingClassifier(n_estimators=60, subsample=0.8, random_state=0).fit(X, y)\n    dauc.append(roc_auc_score(yt, b.predict_proba(Xt)[:, 1]) - roc_auc_score(yt, a.predict_proba(Xt)[:, 1]))\n    d = np.abs(a.predict_proba(Xe)[:, 1] - b.predict_proba(Xe)[:, 1])\n    mad.append(d.mean()); porsi.append(np.mean(d > 0.05))\nprint("selisih AUC uji versi baru dikurangi lama", round(float(np.mean(dauc)), 4))\nprint("rata rata selisih mutlak prediksi pada set emas", round(float(np.mean(mad)), 4))\nprint("porsi butir emas yang prediksinya bergeser lebih dari nol koma nol lima", round(float(np.mean(porsi)), 3))\n'

A1 = """
def cek_loss_awal(k):
    import math
    return round(math.log(k), 3)
"""
A2 = """
def galat_relatif(analitik, numerik):
    return round(abs(analitik - numerik) / max(abs(analitik) + abs(numerik), 1e-12), 6)
"""
A3 = """
def uji_label_acak(auc, toleransi=0.05):
    return abs(auc - 0.5) <= toleransi
"""
A4 = """
def gradien_numerik(f, x, h=1e-5):
    return round((f(x + h) - f(x - h)) / (2 * h), 4)
"""
B1 = """
def kesenjangan(latih, val):
    return round(latih - val, 3)
"""
B2 = """
def diagnosis(latih, val, target):
    if latih < target:
        return "bias tinggi"
    if latih - val > 0.05:
        return "varians tinggi"
    return "sehat"
"""
B3 = """
def presisi_atas(skor, salah, k):
    n = len(skor)
    k = min(k, n)
    if k <= 0:
        return 0.0
    urut = sorted(range(n), key=lambda i: (-skor[i], i))[:k]
    return round(sum(1 for i in urut if salah[i]) / k, 3)
"""
B4 = """
def fitur_tak_selaras(auc, harapan, batas=0.03):
    return [i for i, (a, h) in enumerate(zip(auc, harapan)) if h and abs(a - 0.5) < batas]
"""
C1 = """
def porsi_berubah(a, b, ambang=0.5):
    if not a:
        return 0.0
    return round(sum(1 for x, y in zip(a, b) if (x > ambang) != (y > ambang)) / len(a), 3)
"""
C2 = """
def softmax_stabil(z):
    import math
    m = max(z)
    e = [math.exp(v - m) for v in z]
    t = sum(e)
    return [round(v / t, 4) for v in e]
"""
C3 = """
def selisih_emas(lama, baru, toleransi):
    return sum(1 for x, y in zip(lama, baru) if abs(x - y) > toleransi)
"""
C4 = """
def ks_statistik(a, b):
    if not a or not b:
        return None
    na, nb = len(a), len(b)
    terbesar = 0.0
    for x in sorted(set(a) | set(b)):
        fa = sum(1 for v in a if v <= x) / na
        fb = sum(1 for v in b if v <= x) / nb
        terbesar = max(terbesar, abs(fa - fb))
    return round(terbesar, 3)
"""

l1 = lesson(
    "H5-05-1",
    "Mendebug model: mulai sederhana, menghafal data kecil, uji gradien, dan uji label acak",
    35,
    [
        "Menjelaskan mengapa model yang gagal sulit didebug dan bagaimana mempersempit penyebabnya",
        "Memakai uji menghafal data kecil untuk menemukan galat implementasi",
        "Memakai uji gradien dan loss awal untuk memeriksa pelatihan",
        "Memakai uji label acak untuk mendeteksi kebocoran"
    ],
    [
        tb("Mengapa model sulit didebug", "Perangkat lunak biasa yang salah sering gagal dengan keras: ada galat, ada tampilan yang rusak. Model pembelajaran mesin yang salah biasanya tetap berjalan dan tetap mengeluarkan angka, hanya saja angkanya kurang baik. Karena tidak ada pesan galat, orang cenderung menyalahkan hal yang paling mudah dijelaskan, misalnya data kurang banyak, padahal penyebabnya bisa saja tanda yang terbalik pada satu baris kode."),
        tb("Penyebab kegagalan yang umum", "Kegagalan model dapat dikelompokkan menjadi beberapa penyebab: batasan teoretis seperti asumsi model yang tidak cocok dengan data, implementasi yang keliru, hiperparameter yang buruk, masalah data seperti label salah atau kebocoran, dan pilihan fitur yang buruk. Debugging adalah proses mempersempit daftar ini dengan uji yang murah dan tegas, mulai dari yang paling mudah menyingkirkan penyebab."),
        tb("Mulai dari yang sederhana", "Prinsip pertama adalah memulai dari model paling sederhana yang masuk akal, memastikannya bekerja, lalu menambah kompleksitas sedikit demi sedikit. Bila model kompleks langsung dibangun dan hasilnya buruk, ada terlalu banyak tempat yang mungkin salah. Model sederhana yang sudah benar menjadi titik acuan untuk membandingkan, dan galat yang muncul setelah satu tambahan kecil mudah ditelusuri ke tambahan itu."),
        tb("Menghafal data kecil", "Prinsip kedua adalah menguji apakah model sanggup menghafal sekumpulan kecil data. Model dengan kapasitas cukup harus mampu mencapai akurasi mendekati seratus persen pada belasan butir, bahkan bila labelnya acak. Bila tidak sanggup, ada yang rusak pada kode pelatihan, bukan pada data atau hiperparameter lanjutan."),
        CC(X1, "Kode melatih jaringan saraf kecil buatan sendiri dengan satu lapisan tersembunyi tiga puluh dua unit pada enam belas butir berlabel acak, tiga ribu langkah, rata rata tiga benih. Empat versi dibandingkan: benar, galat tanda pada gradien lapisan pertama, laju belajar terlalu besar, dan laju belajar terlalu kecil.", "uji_menghafal.py"),
        tb("Membaca uji menghafal", "Versi yang benar mencapai loss akhir sekitar nol koma nol nol nol delapan dan akurasi latih satu, sempurna. Versi dengan galat tanda hanya mencapai loss sekitar nol koma enam satu delapan dan akurasi sekitar nol koma enam delapan delapan. Laju belajar terlalu besar memberi loss sekitar satu koma satu lima satu tiga dan akurasi sekitar nol koma sembilan lima delapan. Laju belajar terlalu kecil memberi loss sekitar nol koma empat satu lima delapan dan akurasi sekitar nol koma tujuh tujuh satu."),
        tb("Arti uji menghafal", "Ketiga versi yang salah gagal menghafal, sehingga uji ini menangkap ketiganya tanpa menyentuh data uji sama sekali. Laju belajar terlalu kecil kemungkinan besar akan mencapai hasil sama dengan versi benar bila diberi langkah jauh lebih banyak, meski itu tidak saya uji, jadi ia lebih tepat disebut lambat daripada rusak, dan perbedaannya baru terlihat dari kurva loss. Uji ini murah: enam belas butir dan kurang dari satu detik."),
        tb("Uji gradien", "Galat yang paling licik adalah gradien yang salah, karena model tetap belajar sedikit. Cara memeriksanya adalah membandingkan gradien hasil turunan yang ditulis tangan dengan beda hingga, yaitu mengubah satu bobot sedikit ke dua arah dan melihat perubahan loss. Bila keduanya cocok, galat relatif sangat kecil, kira kira sebesar galat pembulatan."),
        CC(X2, "Kode membandingkan gradien analitik dengan beda hingga pada lima belas bobot jaringan kecil. Tiga versi dicoba: benar, turunan tanh yang salah, dan gradien yang lupa dibagi banyak butir. Dilaporkan galat relatif terbesar.", "uji_gradien.py"),
        tb("Membaca uji gradien", "Versi benar memberi galat relatif terbesar sekitar satu koma tujuh per satu miliar. Turunan tanh yang salah memberi sekitar nol koma empat lima lima, dan gradien yang lupa dibagi banyak butir memberi sekitar nol koma delapan empat enam. Jurangnya sekitar delapan tingkat besaran, sehingga ambang apa pun yang wajar memisahkan versi benar dari yang salah dengan jelas."),
        tb("Arti uji gradien", "Uji gradien hanya perlu dijalankan pada jaringan kecil dengan beberapa butir, karena beda hingga mahal. Uji ini penting setiap kali menulis lapisan atau fungsi loss baru. Pada kerangka kerja yang sudah matang, turunan dihitung otomatis dan galat seperti ini jarang muncul, tetapi fungsi buatan sendiri tetap perlu diuji."),
        tb("Loss awal", "Pemeriksaan murah lain adalah loss pada langkah pertama. Untuk klasifikasi dengan k kelas seimbang dan bobot awal kecil, probabilitas tiap kelas kira kira satu per k, sehingga loss awal mendekati logaritma natural k. Loss awal yang jauh lebih besar menandakan inisialisasi terlalu besar, label salah, atau lapisan akhir keliru."),
        CC(X3, "Kode menghitung loss entropi silang awal jaringan tiga kelas seimbang pada empat skala inisialisasi bobot: nol koma nol satu, nol koma tiga, satu, dan lima. Dilaporkan rata rata dua puluh inisialisasi dan dibandingkan dengan logaritma natural tiga.", "loss_awal.py"),
        tb("Membaca loss awal", "Logaritma natural tiga sekitar satu koma nol sembilan delapan enam. Skala nol koma nol satu memberi loss awal sekitar satu koma nol sembilan delapan enam, tepat sama. Skala nol koma tiga memberi sekitar satu koma dua dua enam tujuh, skala satu sekitar dua koma sembilan tiga satu, dan skala lima sekitar lima belas koma enam delapan tiga."),
        tb("Arti loss awal", "Loss awal jauh di atas logaritma natural k menunjukkan jaringan mulai dengan keyakinan salah yang besar. Itu bukan galat, melainkan tanda inisialisasi buruk yang memperlambat awal pelatihan. Pemeriksaan ini hanya perlu satu langkah maju dan satu angka pembanding."),
        tb("Uji label acak", "Kebocoran data adalah salah satu penyebab paling mahal karena hasil validasi tampak bagus. Uji label acak mengocok label sehingga tidak ada sinyal sama sekali, lalu menjalankan seluruh pipeline. Hasil yang sehat adalah AUC sekitar setengah. Bila hasilnya jauh di atas setengah, pipeline memakai informasi yang seharusnya tidak dipakai."),
        CC(X4, "Kode membuat label acak murni pada seratus butir dengan lima ratus fitur derau, lalu menjalankan validasi silang lima lipatan dengan memilih sepuluh fitur terbaik dengan dua cara: seleksi di dalam tiap lipatan, dan seleksi pada seluruh data sebelum membagi. Rata rata sepuluh ulangan.", "uji_label_acak.py"),
        tb("Membaca uji label acak", "Seleksi di dalam lipatan memberi AUC sekitar nol koma lima nol satu, sesuai harapan karena tidak ada sinyal. Seleksi di luar lipatan memberi AUC sekitar nol koma delapan lima empat pada data yang isinya derau. Selisih tiga puluh lima poin ini sepenuhnya berasal dari kebocoran, karena fitur dipilih dengan melihat label lipatan uji."),
        tb("Arti uji label acak", "Uji ini murah dan mengungkap kebocoran yang tidak terlihat dari kode. Ingat bahwa sinyal yang tidak ada memberi setengah pada pipeline yang bersih, jadi apa pun yang jauh di atas itu patut dicurigai. Lakukan uji ini setiap kali pipeline baru dibuat atau diubah besar."),
        tb("Urutan debugging yang disarankan", "Urutan kerja yang murah dulu: jalankan model sederhana, uji menghafal belasan butir, periksa loss awal, uji gradien bila ada kode buatan sendiri, dan jalankan uji label acak pada seluruh pipeline. Baru setelah semua lolos, curigai hiperparameter, data, dan fitur. Urutan ini menghemat waktu karena uji awal memakan detik dan menyingkirkan kelompok penyebab yang paling membingungkan."),
        tb("Catat hasil uji", "Simpan hasil tiap uji bersama catatan run seperti yang dibahas pada modul pencatatan eksperimen. Dengan begitu, ketika model gagal lagi bulan depan, daftar uji yang sudah lolos dan angka pembandingnya tersedia, dan pemeriksaan tidak perlu dimulai dari nol."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata tiga sampai sepuluh ulangan. Uji menghafal memakai jaringan kecil yang saya tulis sendiri, dan hasil laju belajar terlalu besar bergantung pada nilai yang saya pilih. Uji label acak memakai kondisi ekstrem dengan lima ratus fitur dan seratus butir supaya efek kebocoran terlihat jelas, dan pada data nyata efeknya lebih halus."),
        E("H5-05-1-ex1", "mudah", "Tulis fungsi `cek_loss_awal(k)` yang mengembalikan loss awal yang diharapkan untuk klasifikasi `k` kelas seimbang, yaitu logaritma natural `k` dibulatkan tiga desimal.", ST("cek_loss_awal", "k"), PX("""
assert cek_loss_awal(2) == 0.693
assert cek_loss_awal(3) == 1.099
assert cek_loss_awal(10) == 2.303
assert cek_loss_awal(1) == 0.0
"""), "Gunakan `math.log`.", X(A1)),
        E("H5-05-1-ex2", "sedang", "Tulis fungsi `galat_relatif(analitik, numerik)` yang mengembalikan nilai mutlak selisih dibagi `max(abs(analitik) + abs(numerik), 1e-12)`, dibulatkan enam desimal.", ST("galat_relatif", "analitik, numerik"), PX("""
assert galat_relatif(1.0, 1.0) == 0.0
assert galat_relatif(1, 1.1) == 0.047619
assert galat_relatif(0, 0) == 0.0
assert galat_relatif(2, 0) == 1.0
"""), "Penyebut diberi batas bawah agar tidak membagi nol.", X(A2)),
        E("H5-05-1-ex3", "sedang", "Tulis fungsi `uji_label_acak(auc, toleransi=0.05)` yang mengembalikan benar bila `auc` berada dalam `toleransi` dari nilai setengah, tanda pipeline tidak bocor.", ST("uji_label_acak", "auc, toleransi=0.05"), PX("""
assert uji_label_acak(0.51) is True
assert uji_label_acak(0.85) is False
assert uji_label_acak(0.45) is True
assert uji_label_acak(0.56, 0.1) is True
"""), "Bandingkan nilai mutlak selisih dari setengah.", X(A3)),
        E("H5-05-1-ex4", "menantang", "Tulis fungsi `gradien_numerik(f, x, h=1e-5)` yang menghitung turunan `f` di titik `x` dengan beda pusat, yaitu `(f(x + h) - f(x - h)) / (2 * h)`, dibulatkan empat desimal.", ST("gradien_numerik", "f, x, h=1e-5"), PX("""
import math
assert gradien_numerik(lambda x: x * x, 3) == 6.0
assert gradien_numerik(lambda x: x ** 3, 2) == 12.0
assert gradien_numerik(lambda x: 5, 1) == 0.0
assert gradien_numerik(math.sin, 0) == 1.0
"""), "Beda pusat lebih akurat dari beda maju.", X(A4)),
    ],
    [
        M("Langsung membangun model besar dan bingung saat hasilnya buruk.", "Mulai dari model sederhana yang benar lalu tambah kompleksitas sedikit demi sedikit."),
        M("Menyalahkan data kurang banyak sebelum menguji implementasi.", "Uji dulu apakah model sanggup menghafal belasan butir, dan periksa gradien serta loss awal."),
        M("Melakukan seleksi fitur pada seluruh data sebelum validasi silang.", "Lakukan seleksi di dalam tiap lipatan dan jalankan uji label acak."),
    ],
    [
        Q("Apa hasil yang diharapkan dari uji menghafal data kecil pada model yang benar?", ["Akurasi latih mendekati seratus persen", "Akurasi uji tinggi", "Loss naik", "Tidak ada perubahan"], 0, "Versi benar mencapai akurasi latih satu dan loss sekitar nol koma nol nol nol delapan.", hint="Lihat versi benar."),
        Q("Apa yang diperiksa uji gradien?", ["Kecocokan turunan tulis tangan dengan beda hingga", "Kecepatan pelatihan", "Jumlah parameter", "Ukuran data"], 0, "Versi benar memberi galat relatif sekitar satu koma tujuh per satu miliar, sedangkan versi salah sekitar nol koma empat sampai nol koma delapan.", hint="Dua cara hitung gradien."),
        Q("Berapa loss awal yang diharapkan pada tiga kelas seimbang dengan bobot awal kecil?", ["Sekitar logaritma natural tiga, kira kira satu koma satu", "Nol", "Sekitar lima belas", "Sekitar satu per tiga"], 0, "Skala kecil memberi loss awal tepat sekitar satu koma nol sembilan delapan enam.", hint="Probabilitas sama untuk tiga kelas."),
        Q("Apa arti AUC jauh di atas setengah pada uji label acak?", ["Ada kebocoran informasi label ke dalam pipeline", "Model sangat baik", "Data terlalu besar", "Benih terkunci"], 0, "Seleksi di luar lipatan memberi sekitar nol koma delapan lima empat pada label yang murni acak.", hint="Tidak ada sinyal."),
        Q("Mengapa laju belajar terlalu kecil diduga bukan benar benar rusak?", ["Dengan langkah jauh lebih banyak ia dapat mencapai hasil sama, tetapi ini tidak diuji di sini", "Ia selalu gagal", "Ia mengubah label", "Ia membuang data"], 0, "Pada tiga ribu langkah akurasi sekitar nol koma tujuh tujuh satu dan loss belum mendekati nol.", hint="Lambat bukan rusak."),
    ],
    [
        "Mulai dari model sederhana yang benar lalu tambah kompleksitas.",
        "Model sehat sanggup menghafal belasan butir data.",
        "Uji gradien dan loss awal memeriksa kode pelatihan dengan murah.",
        "Uji label acak mendeteksi kebocoran, hasil sehat mendekati setengah.",
    ],
    [],
)

l2 = lesson(
    "H5-05-2",
    "Mencari penyebab: kurva belajar, hiperparameter, label salah, dan fitur salah gabung",
    35,
    [
        "Membaca kurva belajar untuk membedakan bias tinggi dan varians tinggi",
        "Membaca kurva validasi untuk hiperparameter dengan hati hati",
        "Menemukan kandidat label salah lewat loss di luar lipatan",
        "Mendeteksi fitur salah gabung lewat AUC univariat"
    ],
    [
        tb("Setelah kode lolos uji dasar", "Bila model sanggup menghafal data kecil, gradien benar, dan uji label acak sehat, kode kemungkinan besar tidak punya galat berat. Pertanyaan berikutnya adalah mengapa hasilnya belum baik. Di sini penyebabnya biasanya terletak pada kapasitas model, hiperparameter, kualitas data, atau fitur, dan tiap penyebab punya tanda yang dapat diukur."),
        tb("Bias dan varians pada kurva belajar", "Kurva belajar memplot skor latih dan skor validasi terhadap ukuran data latih. Model dengan bias tinggi, yang terlalu sederhana, memberi skor latih dan validasi yang sama sama sedang dan mendekat. Model dengan varians tinggi, yang menghafal, memberi skor latih sangat tinggi dan skor validasi jauh lebih rendah, dengan kesenjangan yang menyempit pelan seiring bertambahnya data."),
        CC(Y1, "Kode membandingkan pohon kedalaman satu dan pohon tanpa batas pada data simulasi non linear dengan tiga ukuran data latih: lima puluh, dua ratus, dan delapan ratus butir. AUC latih dan validasi dihitung pada tiga ribu butir validasi, rata rata sepuluh ulangan.", "kurva_belajar.py"),
        tb("Membaca kurva belajar", "Pohon kedalaman satu memberi AUC latih sekitar nol koma tujuh lima delapan, nol koma tujuh dua delapan, dan nol koma tujuh dua satu untuk tiga ukuran data, dengan AUC validasi sekitar nol koma tujuh satu nol, nol koma tujuh satu enam, dan nol koma tujuh satu enam. Kesenjangannya mengecil dari sekitar nol koma nol empat delapan ke nol koma nol nol lima. Pohon tanpa batas selalu memberi AUC latih satu, dengan AUC validasi sekitar nol koma tujuh nol satu, nol koma tujuh dua, dan nol koma tujuh empat dua, dan kesenjangan sekitar nol koma dua sembilan sembilan, nol koma dua delapan, dan nol koma dua lima delapan."),
        tb("Arti kurva belajar", "Pohon kedalaman satu menunjukkan bias tinggi: skor latih dan validasi bertemu di sekitar nol koma tujuh dua, dan data tambahan tidak menolong. Pohon tanpa batas menunjukkan varians tinggi: data tambahan menaikkan skor validasi dari sekitar nol koma tujuh nol ke nol koma tujuh empat, tetapi kesenjangan masih lebar. Obat bagi kedua kasus berbeda: bias tinggi perlu model yang lebih mampu atau fitur lebih baik, varians tinggi perlu regularisasi atau data lebih banyak."),
        tb("Hiperparameter", "Hiperparameter yang buruk adalah penyebab yang umum tetapi sering dibesar besarkan. Kurva validasi memplot skor latih dan validasi terhadap satu hiperparameter. Berguna untuk melihat di mana model mulai menghafal atau terlalu kaku. Hati hati: bentuk kurva bergantung pada metrik dan model, dan tidak selalu mirip gambar buku teks."),
        CC(Y2, "Kode melatih regresi logistik dengan kekuatan penalti berbeda, nilai C sepuluh pangkat min lima sampai seribu, pada enam puluh butir latih dan empat puluh fitur. AUC latih dan validasi dihitung pada tiga ribu butir, rata rata sepuluh ulangan.", "kurva_validasi.py"),
        tb("Membaca kurva validasi", "AUC latih naik dari sekitar nol koma sembilan dua enam pada penalti terkuat ke satu pada penalti terlemah. AUC validasi hampir datar di sekitar nol koma enam empat lima sampai nol koma enam empat enam untuk tiga nilai C terkecil, lalu turun ke sekitar nol koma enam satu sembilan dan nol koma enam dua tiga pada dua nilai C terbesar."),
        tb("Arti kurva validasi", "Pada contoh ini penalti yang sangat kuat tidak membuat AUC validasi turun, tidak seperti bentuk huruf U pada buku. Penyebab yang masuk akal, tetapi tidak saya uji, adalah bahwa AUC hanya mengukur urutan skor sedangkan penalti kuat terutama mengecilkan skala koefisien. Pelajarannya: periksa kurva untuk metrik yang sebenarnya dipakai, dan jangan berharap bentuk tertentu. Penalti lemah memang merugikan, sekitar dua koma tujuh poin AUC dibanding yang terkuat."),
        tb("Label salah", "Data adalah penyebab ketiga. Label salah umum pada data yang dilabeli manusia atau otomatis. Cara menemukan kandidatnya adalah menghitung loss tiap butir dari prediksi di luar lipatan, yaitu dari model yang tidak melihat butir itu, lalu memeriksa butir dengan loss terbesar. Butir yang modelnya sangat yakin tetapi labelnya berlawanan paling mungkin salah label."),
        CC(Y3, "Kode membalik sepuluh persen label latih pada enam ratus butir, menghitung loss tiap butir dengan prediksi di luar lipatan dari hutan acak, dan memeriksa enam puluh butir dengan loss terbesar. Kemudian model dilatih ulang tanpa butir itu dan AUC uji dibandingkan. Rata rata sepuluh ulangan.", "cari_label_salah.py"),
        tb("Membaca pencarian label salah", "Di antara enam puluh butir dengan loss terbesar sekitar lima puluh tiga persen benar benar berlabel terbalik, padahal porsi dasarnya sepuluh persen. Itu lebih dari lima kali lipat. Namun membuang enam puluh butir itu tidak menaikkan AUC uji: sekitar nol koma delapan delapan delapan sebelum dan nol koma delapan delapan sembilan sesudah."),
        tb("Arti pencarian label salah", "Loss besar adalah petunjuk yang baik tetapi bukan bukti, karena hampir separuh butir teratas sebenarnya berlabel benar. Penjelasan yang masuk akal, tetapi tidak diuji, adalah bahwa hutan acak dengan daun minimum lima sudah cukup tahan derau, sehingga membuang butir itu tidak menolong. Pada model yang lebih mudah menghafal derau, dampaknya mungkin berbeda, tetapi itu tidak saya ukur. Cara yang aman adalah meninjau butir teratas secara manual dan hanya membetulkan yang memang salah."),
        tb("Fitur salah gabung", "Penyebab keempat adalah fitur. Salah satu galat yang licik adalah fitur yang tergabung dengan baris yang salah, misalnya karena urutan baris berbeda antara dua tabel. Nilai tetap tampak masuk akal tetapi tidak berhubungan dengan label. Pemeriksaan murah adalah menghitung AUC univariat tiap fitur terhadap label dan mencocokkannya dengan harapan."),
        CC(Y4, "Kode membuat data dengan tiga fitur informatif dan dua fitur derau. Pada data latih kolom kedua digeser satu baris untuk meniru salah gabung. AUC univariat tiap fitur dan AUC model pada data uji bersih dibandingkan dengan versi benar, rata rata sepuluh ulangan.", "fitur_salah_gabung.py"),
        tb("Membaca fitur salah gabung", "Pada data benar, AUC univariat lima fitur sekitar nol koma enam sembilan lima, nol koma enam tujuh enam, nol koma enam lima satu, nol koma empat sembilan enam, dan nol koma lima nol tiga. Setelah kolom satu digeser, AUC univariatnya turun dari sekitar nol koma enam tujuh enam ke nol koma empat sembilan tujuh, sedangkan fitur lain tidak berubah. AUC model pada data uji bersih turun dari sekitar nol koma delapan dua satu ke nol koma tujuh lima delapan."),
        tb("Arti fitur salah gabung", "Fitur yang seharusnya informatif tetapi memberi AUC univariat sekitar setengah patut dicurigai salah gabung, salah satuan, atau salah ambil. Pemeriksaan ini hanya berguna untuk fitur yang diharapkan punya hubungan satu per satu dengan label. Fitur yang hanya berguna dalam interaksi dapat tampak sebagai derau pada uji ini."),
        tb("Satu perubahan sekali jalan", "Saat memperbaiki, ubah satu hal lalu ukur ulang. Bila beberapa hal diubah sekaligus, perbaikan atau kemunduran tidak dapat dikaitkan dengan penyebabnya. Catat tiap perubahan dengan metrik sebelum dan sesudah, dan bandingkan dengan derau antar benih seperti yang dibahas pada modul sebelumnya, karena perbaikan kecil sering hanya derau."),
        tb("Membedakan penyebab dengan eksperimen kecil", "Tiap penyebab punya eksperimen murah yang membedakannya. Tambah separuh data dan lihat apakah skor validasi naik, untuk menguji varians. Ganti dengan model yang lebih mampu, untuk menguji bias. Bersihkan label pada sampel kecil, untuk menguji kualitas label. Ganti fitur dengan versi baru, untuk menguji kualitas fitur. Pilih eksperimen yang paling murah dan paling tegas untuk dikerjakan lebih dulu."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata sepuluh ulangan. Pohon yang dipakai adalah dua kasus ekstrem untuk memperjelas bias dan varians. Pada kurva validasi kesimpulan tentang AUC tidak berlaku untuk metrik lain. Contoh label salah memakai pembalikan acak yang seragam, sedangkan label salah nyata sering sistematis dan lebih sulit ditemukan."),
        E("H5-05-2-ex1", "mudah", "Tulis fungsi `kesenjangan(latih, val)` yang mengembalikan selisih skor latih dikurangi skor validasi dibulatkan tiga desimal.", ST("kesenjangan", "latih, val"), PX("""
assert kesenjangan(0.9, 0.7) == 0.2
assert kesenjangan(0.5, 0.5) == 0.0
assert kesenjangan(0.6, 0.7) == -0.1
"""), "Kurangkan lalu bulatkan.", X(B1)),
        E("H5-05-2-ex2", "sedang", "Tulis fungsi `diagnosis(latih, val, target)` yang mengembalikan `\"bias tinggi\"` bila `latih` kurang dari `target`, `\"varians tinggi\"` bila tidak demikian tetapi `latih - val` lebih dari `0.05`, dan `\"sehat\"` bila tidak keduanya.", ST("diagnosis", "latih, val, target"), PX("""
assert diagnosis(0.7, 0.68, 0.9) == "bias tinggi"
assert diagnosis(1.0, 0.7, 0.9) == "varians tinggi"
assert diagnosis(0.95, 0.93, 0.9) == "sehat"
assert diagnosis(0.9, 0.84, 0.9) == "varians tinggi"
"""), "Periksa bias dulu lalu varians.", X(B2)),
        E("H5-05-2-ex3", "sedang", "Tulis fungsi `presisi_atas(skor, salah, k)` yang mengambil `k` butir dengan `skor` terbesar, dengan urutan indeks lebih awal menang saat seri, dan mengembalikan porsi butir itu yang nilai `salah` benar, dibulatkan tiga desimal. Batasi `k` pada panjang daftar, dan kembalikan `0.0` bila `k` nol atau kurang.", ST("presisi_atas", "skor, salah, k"), PX("""
assert presisi_atas([0.9, 0.1, 0.8, 0.7], [True, False, True, False], 2) == 1.0
assert presisi_atas([0.9, 0.1, 0.8, 0.7], [True, False, True, False], 3) == 0.667
assert presisi_atas([0.9], [True], 0) == 0.0
assert presisi_atas([0.9, 0.1, 0.8, 0.7], [True, False, True, False], 10) == 0.5
assert presisi_atas([], [], 2) == 0.0
"""), "Urutkan indeks menurut skor menurun lalu ambil `k` pertama.", X(B3)),
        E("H5-05-2-ex4", "menantang", "Tulis fungsi `fitur_tak_selaras(auc, harapan, batas=0.03)` yang mengembalikan daftar indeks fitur yang diharapkan informatif (`harapan` benar) tetapi AUC univariatnya berada kurang dari `batas` dari setengah.", ST("fitur_tak_selaras", "auc, harapan, batas=0.03"), PX("""
assert fitur_tak_selaras([0.7, 0.5, 0.65, 0.51], [True, True, True, False]) == [1]
assert fitur_tak_selaras([0.7], [True]) == []
assert fitur_tak_selaras([0.5, 0.49], [False, True]) == [1]
"""), "Gabungkan `enumerate` dan `zip` lalu saring.", X(B4)),
    ],
    [
        M("Menambah data tanpa melihat apakah masalahnya bias.", "Baca kurva belajar dulu, bias tinggi tidak membaik oleh data tambahan."),
        M("Menganggap loss besar pasti berarti label salah.", "Perlakukan sebagai kandidat dan tinjau manual."),
        M("Tidak memeriksa hubungan tiap fitur dengan label setelah penggabungan data.", "Hitung AUC univariat tiap fitur dan cocokkan dengan harapan."),
    ],
    [
        Q("Apa tanda bias tinggi pada kurva belajar?", ["Skor latih dan validasi sama sama sedang dan mendekat", "Skor latih sempurna dan validasi rendah", "Skor validasi lebih tinggi dari latih", "Kurva naik tajam"], 0, "Pohon kedalaman satu bertemu di sekitar nol koma tujuh dua dan kesenjangan menyempit ke nol koma nol nol lima.", hint="Model terlalu sederhana."),
        Q("Apa tanda varians tinggi pada kurva belajar?", ["Skor latih sangat tinggi dengan kesenjangan lebar ke validasi", "Kedua skor rendah", "Kedua skor sama", "Skor latih rendah"], 0, "Pohon tanpa batas memberi AUC latih satu dan kesenjangan sekitar nol koma dua lima delapan sampai nol koma dua sembilan sembilan.", hint="Menghafal."),
        Q("Apa yang ditunjukkan kurva validasi regresi logistik pada contoh?", ["Penalti sangat kuat tidak menurunkan AUC validasi, bentuk kurva tidak selalu seperti huruf U", "AUC selalu naik", "Penalti tidak berpengaruh sama sekali", "Data bocor"], 0, "AUC validasi sekitar nol koma enam empat lima sampai nol koma enam empat enam untuk tiga nilai C terkecil.", hint="Lihat tiga nilai pertama."),
        Q("Seberapa besar porsi label salah di antara enam puluh butir loss terbesar?", ["Sekitar lima puluh tiga persen, jauh di atas porsi dasar", "Sepuluh persen", "Nol", "Seratus persen"], 0, "Porsi dasar sepuluh persen, dan butir teratas lebih dari lima kali lebih sering salah label.", hint="Bandingkan dengan sepuluh persen."),
        Q("Apa gejala fitur salah gabung pada AUC univariat?", ["AUC fitur yang seharusnya informatif turun ke sekitar setengah", "AUC naik ke satu", "AUC negatif", "Tidak ada gejala"], 0, "AUC univariat kolom satu turun dari sekitar nol koma enam tujuh enam ke nol koma empat sembilan tujuh.", hint="Bandingkan dua baris."),
    ],
    [
        "Kurva belajar membedakan bias tinggi dan varians tinggi.",
        "Kurva validasi tidak selalu berbentuk U, periksa pada metrik yang dipakai.",
        "Loss di luar lipatan memberi kandidat label salah, bukan bukti.",
        "AUC univariat menemukan fitur yang salah gabung.",
    ],
    [],
)

l3 = lesson(
    "H5-05-3",
    "Menelusuri perilaku: uji perilaku, stabilitas numerik, masukan rusak, dan set emas",
    35,
    [
        "Menulis uji perilaku berupa uji invarians dan uji arah",
        "Mengenali masalah numerik pada softmax dan logaritma",
        "Mendeteksi masukan yang rusak dengan statistik Kolmogorov Smirnov",
        "Memakai set emas untuk menangkap perubahan yang tidak terlihat pada metrik"
    ],
    [
        tb("Metrik rata rata tidak menceritakan perilaku", "Setelah model lolos uji dasar, masih ada kegagalan yang tidak tampak pada satu angka metrik: model bereaksi aneh pada perubahan masukan kecil, perhitungan menjadi tidak stabil pada nilai ekstrem, masukan produksi rusak, atau perubahan kode yang diam diam mengubah prediksi. Pelajaran ini membahas pemeriksaan yang menangkap kegagalan semacam itu."),
        tb("Uji perilaku", "Uji perilaku menyatakan harapan sederhana tentang model dalam bentuk yang dapat diuji otomatis. Uji invarians menyatakan bahwa mengubah hal yang tidak relevan tidak boleh mengubah keputusan. Uji arah menyatakan bahwa menaikkan fitur yang diketahui berhubungan positif tidak boleh menurunkan skor. Pelanggaran dihitung sebagai porsi kasus yang gagal."),
        CC(Z1, "Kode melatih regresi logistik dan hutan acak pada tiga ratus butir dengan dua fitur informatif positif dan tiga fitur derau. Uji invarians menambah derau pada fitur derau dan menghitung porsi keputusan yang berubah. Uji arah menaikkan fitur nol sebesar satu dan menghitung porsi probabilitas yang justru turun. Rata rata sepuluh ulangan.", "uji_perilaku.py"),
        tb("Membaca uji perilaku", "Regresi logistik mengubah sekitar nol koma nol empat dua keputusan akibat derau pada fitur derau dan tidak pernah menurunkan probabilitas saat fitur nol naik, porsi nol. Hutan acak mengubah sekitar nol koma satu empat tujuh keputusan dan menurunkan probabilitas pada sekitar nol koma satu tiga enam kasus."),
        tb("Arti uji perilaku", "Uji ini memberi informasi yang tidak ada pada satu angka metrik. Regresi logistik monoton terhadap fitur, sehingga uji arah selalu lolos. Hutan acak yang berbentuk tangga dari tiga ratus butir memberi lonjakan turun yang tidak masuk akal pada sekitar satu dari tujuh kasus. Bila hubungan nyatanya monoton, uji arah mengungkap kelemahan itu, yang tidak terlihat pada AUC. Untuk fitur seperti usia atau pendapatan, batasan monoton dapat dipasang langsung pada beberapa model pohon, tetapi itu tidak saya uji di sini."),
        tb("Masalah numerik", "Komputer menyimpan bilangan desimal dengan ketelitian terbatas. Eksponen besar melimpah menjadi tak hingga, logaritma nol menjadi minus tak hingga, dan pembagian tak hingga dengan tak hingga menghasilkan bukan bilangan. Kerangka kerja menyembunyikan ini dengan versi stabil, tetapi kode buatan sendiri sering terjebak."),
        CC(Z2, "Kode membandingkan softmax naif dengan softmax yang mengurangi nilai terbesar pada logit berskala satu, seratus, dan seribu. Kode juga menunjukkan eksponen seribu yang langsung dan logaritma nol dengan serta tanpa pemotongan.", "kestabilan_numerik.py"),
        tb("Membaca kestabilan numerik", "Pada skala satu dan seratus softmax naif dan stabil memberi hasil sama. Pada skala seribu softmax naif menghasilkan bukan bilangan untuk dua kelas pertama, sedangkan versi stabil memberi satu, nol, dan nol dengan jumlah tepat satu. Eksponen seribu langsung menjadi tak hingga, dan logaritma nol menjadi minus tak hingga, sedangkan dengan pemotongan nilainya sekitar minus dua puluh tujuh koma enam tiga satu."),
        tb("Arti kestabilan numerik", "Mengurangi nilai terbesar sebelum eksponen tidak mengubah hasil secara matematis tetapi menghindari limpahan. Pemotongan probabilitas pada nilai terkecil yang wajar menghindari logaritma nol. Satu bukan bilangan pada satu butir dapat merusak rata rata loss seluruh kumpulan data, dan karena itu pemeriksaan nilai bukan bilangan pada loss patut dipasang sebagai uji otomatis."),
        tb("Masukan rusak", "Di produksi masukan dapat rusak tanpa ada yang memberi tahu: satuan berubah dari meter ke sentimeter, kolom bergeser, nilai hilang diisi nol. Model tetap menjawab, hanya jawabannya buruk. Cara murah mendeteksinya adalah membandingkan distribusi tiap fitur antara data latih dan data produksi."),
        CC(Z3, "Kode membuat data latih dan data produksi dengan lima fitur. Pada produksi fitur dua dikalikan seratus untuk meniru perubahan satuan, fitur tiga digeser nol koma satu, dan fitur empat tidak berubah. Statistik Kolmogorov Smirnov dua sampel dihitung per fitur, dan AUC model dibandingkan pada data serupa data latih dan pada data produksi.", "deteksi_masukan_rusak.py"),
        tb("Membaca deteksi masukan rusak", "Statistik fitur yang tidak berubah berkisar sekitar nol koma nol dua satu sampai nol koma nol dua lima. Fitur dua yang satuannya berubah memberi statistik sekitar nol koma empat delapan delapan dengan p sangat kecil. Fitur tiga yang bergeser nol koma satu memberi sekitar nol koma nol empat lima dengan p sekitar nol koma nol nol lima. AUC model turun dari sekitar nol koma delapan nol lima pada data serupa data latih ke sekitar nol koma enam satu enam pada data produksi rusak."),
        tb("Arti deteksi masukan rusak", "Perubahan satuan terdeteksi jelas, dan geseran kecil sebesar nol koma satu juga lolos ambang lima persen pada tiga ribu butir tetapi nilai p tipis. Dengan data yang lebih sedikit geseran sekecil itu tidak akan terdeteksi, dan dengan banyak fitur beberapa fitur akan lolos ambang hanya karena kebetulan. Karena itu statistik dan nilai p dibaca bersama, dan ambang disesuaikan dengan ukuran data."),
        tb("Set emas", "Set emas adalah sekumpulan kecil masukan tetap yang prediksinya disimpan sebagai acuan. Setelah perubahan kode, prediksi pada set emas dihitung ulang dan dibandingkan. Perubahan yang tidak disengaja terlihat sebagai perbedaan prediksi, bahkan bila metrik agregat hampir tidak bergerak."),
        CC(Z4, "Kode melatih dua versi boosting yang hanya berbeda pada parameter subsample, satu lawan nol koma delapan, meniru refaktor yang tidak sengaja. Dibandingkan selisih AUC pada tiga ribu butir uji dengan selisih prediksi pada dua ratus butir emas, rata rata sepuluh ulangan.", "set_emas.py"),
        tb("Membaca set emas", "Selisih AUC uji versi baru dikurangi versi lama hanya sekitar nol koma nol nol lima tiga, setengah poin yang mudah dikira derau. Namun prediksi pada set emas bergeser rata rata sekitar nol koma nol lima enam, dan sekitar empat puluh satu persen butir emas bergeser lebih dari nol koma nol lima."),
        tb("Arti set emas", "Metrik agregat melaporkan perubahan kecil sehingga perubahan tampak aman. Set emas menunjukkan bahwa model yang sebenarnya berbeda dan banyak keputusan individual berubah. Bila perubahan tidak disengaja, set emas menangkapnya. Bila disengaja, set emas memberi daftar butir yang berubah untuk ditinjau. Toleransi perlu dipilih sesuai penggunaan model: sistem yang memakai ambang tetap sangat peka pada pergeseran probabilitas dekat ambang."),
        tb("Uji perilaku sebagai uji otomatis", "Uji perilaku paling berguna bila dijalankan otomatis pada setiap versi model, seperti uji unit pada perangkat lunak. Tulis harapan sebagai fungsi yang menerima model dan mengembalikan porsi pelanggaran, lalu tetapkan batas porsi yang dapat diterima. Mulailah dari harapan yang paling jelas bagi pengguna, misalnya kota yang sama dengan penulisan huruf besar berbeda tidak boleh mengubah keputusan, dan tambah uji tiap kali ada laporan kegagalan baru."),
        tb("Memantau, bukan hanya menguji sekali", "Uji sebelum rilis tidak cukup, karena masukan produksi berubah sesudah rilis. Jalankan pemeriksaan distribusi fitur secara berkala dan simpan hasilnya bersama catatan run. Peringatan yang terlalu sering diabaikan orang, jadi pilih ambang yang jarang berbunyi palsu, dan tinjau ambang itu bila ukuran data berubah."),
        tb("Menuju modul berikutnya", "Pemeriksaan di pelajaran ini mencari galat pada model dan alirannya. Modul berikutnya membahas evaluasi offline, yaitu bagaimana menyusun dan membaca metrik dengan benar, sehingga keputusan memilih model tidak bertumpu pada angka yang menyesatkan."),
        tb("Menyimpan pelajaran dari kegagalan", "Tiap kegagalan yang ditemukan sebaiknya menjadi uji baru. Label salah yang ditemukan menjadi aturan validasi label, perubahan satuan menjadi pemeriksaan rentang nilai, dan refaktor yang mengubah prediksi menjadi entri pada set emas. Dengan cara ini debugging mengurangi pekerjaan debugging berikutnya dan tidak habis sebagai satu kali usaha."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata sepuluh ulangan atau satu pembangkitan tunggal untuk contoh numerik dan deteksi masukan. Uji perilaku memakai satu pilihan derau dan satu besar kenaikan fitur. Contoh set emas mengubah satu parameter yang saya pilih, dan pada refaktor nyata perubahan dapat lebih kecil atau lebih besar. Deteksi masukan memakai statistik per fitur, yang tidak menangkap perubahan hubungan antar fitur."),
        E("H5-05-3-ex1", "mudah", "Tulis fungsi `porsi_berubah(a, b, ambang=0.5)` yang membandingkan dua daftar probabilitas dan mengembalikan porsi posisi yang keputusannya berbeda, yaitu satu sisi lebih besar dari `ambang` dan sisi lain tidak, dibulatkan tiga desimal. Kembalikan `0.0` bila daftar kosong.", ST("porsi_berubah", "a, b, ambang=0.5"), PX("""
assert porsi_berubah([0.6, 0.4, 0.9], [0.4, 0.6, 0.8]) == 0.667
assert porsi_berubah([], []) == 0.0
assert porsi_berubah([0.5], [0.5]) == 0.0
assert porsi_berubah([0.2, 0.8], [0.2, 0.8]) == 0.0
"""), "Bandingkan dua nilai benar salah dengan `!=`.", X(C1)),
        E("H5-05-3-ex2", "sedang", "Tulis fungsi `softmax_stabil(z)` yang mengurangi nilai terbesar dari tiap logit sebelum eksponen, lalu mengembalikan daftar probabilitas dibulatkan empat desimal.", ST("softmax_stabil", "z"), PX("""
assert softmax_stabil([1000, 1000]) == [0.5, 0.5]
assert softmax_stabil([0, 0, 0]) == [0.3333, 0.3333, 0.3333]
assert softmax_stabil([2, 1, 0.1]) == [0.659, 0.2424, 0.0986]
assert softmax_stabil([1000, 0]) == [1.0, 0.0]
"""), "Gunakan `math.exp(v - max(z))`.", X(C2)),
        E("H5-05-3-ex3", "sedang", "Tulis fungsi `selisih_emas(lama, baru, toleransi)` yang mengembalikan banyak posisi pada dua daftar prediksi yang selisih mutlaknya lebih besar dari `toleransi`.", ST("selisih_emas", "lama, baru, toleransi"), PX("""
assert selisih_emas([0.1, 0.5], [0.1, 0.7], 0.1) == 1
assert selisih_emas([], [], 0.1) == 0
assert selisih_emas([1], [1], 0) == 0
assert selisih_emas([0.1, 0.5, 0.9], [0.1, 0.6, 0.7], 0.05) == 2
"""), "Hitung dengan `sum` dan perbandingan tegas.", X(C3)),
        E("H5-05-3-ex4", "menantang", "Tulis fungsi `ks_statistik(a, b)` yang menghitung statistik Kolmogorov Smirnov dua sampel, yaitu selisih mutlak terbesar antara fungsi sebaran empiris kedua daftar pada seluruh nilai yang ada, dibulatkan tiga desimal. Kembalikan `None` bila salah satu daftar kosong.", ST("ks_statistik", "a, b"), PX("""
assert ks_statistik([1, 2, 3], [1, 2, 3]) == 0.0
assert ks_statistik([1, 2, 3], [4, 5, 6]) == 1.0
assert ks_statistik([1, 2, 3, 4], [3, 4, 5, 6]) == 0.5
assert ks_statistik([], [1]) is None
"""), "Untuk tiap nilai gabungan hitung porsi yang kurang dari atau sama dengan nilai itu pada kedua daftar.", X(C4)),
    ],
    [
        M("Hanya melihat metrik agregat sesudah perubahan kode.", "Bandingkan juga prediksi pada set emas tetap."),
        M("Menulis softmax dan logaritma tanpa kestabilan numerik.", "Kurangi nilai terbesar dan potong probabilitas, serta pasang uji bukan bilangan."),
        M("Tidak memantau distribusi fitur produksi.", "Bandingkan tiap fitur dengan data latih memakai statistik dan nilai p, lalu sesuaikan ambang dengan ukuran data."),
    ],
    [
        Q("Apa yang diungkap uji arah pada hutan acak?", ["Probabilitas turun saat fitur positif naik pada sekitar tiga belas persen kasus", "Hutan acak selalu monoton", "Tidak ada pelanggaran", "Data bocor"], 0, "Regresi logistik memberi porsi nol, hutan acak sekitar nol koma satu tiga enam.", hint="Bandingkan dua model."),
        Q("Mengapa softmax naif gagal pada logit berskala seribu?", ["Eksponen melimpah menjadi tak hingga sehingga hasil bagi menjadi bukan bilangan", "Logit terlalu kecil", "Jumlah kelas salah", "Benih berbeda"], 0, "Dua kelas pertama menjadi bukan bilangan sedangkan versi stabil memberi satu, nol, dan nol.", hint="Eksponen seribu."),
        Q("Apa tanda masukan rusak pada contoh Kolmogorov Smirnov?", ["Statistik sekitar nol koma empat delapan delapan pada fitur yang satuannya berubah", "Statistik nol pada semua fitur", "AUC naik", "p sama pada semua fitur"], 0, "Fitur tanpa perubahan memberi statistik sekitar nol koma nol dua.", hint="Bandingkan fitur dua dengan lainnya."),
        Q("Mengapa set emas berguna walau AUC hampir tidak berubah?", ["Prediksi individual dapat bergeser banyak walau metrik agregat hampir sama", "AUC tidak pernah berubah", "Set emas menggantikan data uji", "Set emas mempercepat pelatihan"], 0, "Selisih AUC sekitar nol koma nol nol lima tiga tetapi sekitar empat puluh satu persen butir emas bergeser lebih dari nol koma nol lima.", hint="Bandingkan dua ukuran."),
        Q("Mengapa statistik dan nilai p dibaca bersama pada deteksi masukan?", ["Ukuran data memengaruhi nilai p, sehingga geseran kecil bisa terdeteksi atau tidak, dan pada banyak fitur sebagian lolos karena kebetulan", "Nilai p selalu satu", "Statistik tidak berguna", "Fitur selalu rusak"], 0, "Geseran nol koma satu memberi p sekitar nol koma nol nol lima pada tiga ribu butir.", hint="Ukuran data."),
    ],
    [
        "Uji invarians dan uji arah menyatakan harapan perilaku model.",
        "Softmax dan logaritma perlu versi yang stabil secara numerik.",
        "Statistik Kolmogorov Smirnov per fitur menemukan masukan rusak.",
        "Set emas menangkap perubahan yang tidak terlihat pada metrik agregat.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 5, "Debugging model", 105, [
    "Menyempitkan penyebab kegagalan dengan uji menghafal, uji gradien, loss awal, dan uji label acak",
    "Membedakan bias, varians, hiperparameter, label salah, dan fitur salah gabung dari ukuran yang dapat diukur",
    "Memakai uji perilaku, pemeriksaan numerik, deteksi masukan rusak, dan set emas"
], [l1, l2, l3], video, REF)
