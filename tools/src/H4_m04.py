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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu butir latih, enam fitur informatif, regresi logistik dilatih pada data bersih lalu diuji pada data produksi dengan satu jenis skew pada fitur pertama dan kedua, rata rata sepuluh ulangan")\nprint("jenis skew pada produksi | AUC | akurasi")\nw = np.array([1.5, 1.0, 0.8, 0.6, 0.4, 0.3])\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(2, 1, (n, 6))\n        y = (r.random(n) < 1 / (1 + np.exp(-((X - 2) @ w)))).astype(int)\n        return X, y\n    X, y = buat(5000)\n    Xt, yt = buat(5000)\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    def skew(Z, jenis):\n        Z = Z.copy()\n        if jenis == "satuan berbeda (dua fitur dikali sepuluh)":\n            Z[:, :2] *= 10\n        elif jenis == "nilai hilang diisi nol (tiga puluh persen baris)":\n            h = r.random(len(Z)) < 0.3\n            Z[h, 0] = 0\n        elif jenis == "rata rata bergeser satu simpangan baku":\n            Z[:, :2] += 1\n        elif jenis == "urutan dua kolom tertukar":\n            Z[:, [0, 1]] = Z[:, [1, 0]]\n        elif jenis == "dibulatkan menjadi bilangan bulat":\n            Z[:, :2] = np.round(Z[:, :2])\n        return Z\n    for jenis in ("tanpa skew", "satuan berbeda (dua fitur dikali sepuluh)", "nilai hilang diisi nol (tiga puluh persen baris)", "rata rata bergeser satu simpangan baku", "urutan dua kolom tertukar", "dibulatkan menjadi bilangan bulat"):\n        Z = skew(Xt, jenis)\n        p = m.predict_proba(Z)[:, 1]\n        hasil.setdefault(jenis, []).append((roc_auc_score(yt, p), ((p > 0.5) == yt).mean()))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu butir latih, dua fitur berpusat di lima, sepuluh persen nilai fitur pertama hilang pada pelatihan dan diisi median latih, porsi nilai hilang pada produksi divariasikan, diisi nol lawan median latih, rata rata sepuluh ulangan")\nprint("porsi hilang di produksi | AUC regresi logistik isi nol | AUC regresi logistik isi median | AUC hutan acak isi nol | AUC hutan acak isi median")\nfor hp in (0.0, 0.1, 0.3, 0.5):\n    hasil = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n, hil):\n            X = r.normal(5, 1, (n, 2))\n            y = (r.random(n) < 1 / (1 + np.exp(-(1.5 * (X[:, 0] - 5) + 0.5 * (X[:, 1] - 5))))).astype(int)\n            h = r.random(n) < hil\n            return X, y, h\n        X, y, h = buat(5000, 0.1)\n        med = np.median(X[~h, 0])\n        Xl = X.copy()\n        Xl[h, 0] = med\n        Xt, yt, ht = buat(5000, hp)\n        lr = LogisticRegression(max_iter=1000).fit(Xl, y)\n        rf = RandomForestClassifier(60, min_samples_leaf=10, random_state=s, n_jobs=1).fit(Xl, y)\n        baris = []\n        for isi in (0.0, med):\n            Z = Xt.copy()\n            Z[ht, 0] = isi\n            baris += [roc_auc_score(yt, lr.predict_proba(Z)[:, 1]), roc_auc_score(yt, rf.predict_proba(Z)[:, 1])]\n        hasil.append([baris[0], baris[2], baris[1], baris[3]])\n    print(hp, *[round(float(x), 3) for x in np.mean(hasil, axis=0)])\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.metrics import roc_auc_score\nprint("dua ribu pengguna dengan keadaan yang berubah pelan tiap hari, label bergantung pada keadaan hari ini, fitur di produksi tertunda sejumlah hari, rata rata sepuluh ulangan")\nprint("penundaan fitur dalam hari | AUC")\nhasil = {d: [] for d in (0, 1, 3, 7, 14)}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n, T = 2000, 40\n    S = np.zeros((n, T))\n    S[:, 0] = r.normal(0, 1, n)\n    for t in range(1, T):\n        S[:, t] = 0.9 * S[:, t - 1] + np.sqrt(1 - 0.81) * r.normal(0, 1, n)\n    Y = (r.random((n, T)) < 1 / (1 + np.exp(-2 * S))).astype(int)\n    for d in hasil:\n        y = Y[:, 14:].ravel()\n        f = S[:, 14 - d:T - d].ravel()\n        hasil[d].append(roc_auc_score(y, f))\nfor d, v in hasil.items():\n    print(d, round(float(np.mean(v)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu butir dengan jam dalam sehari, label paling mungkin pada pukul dua puluh menurut waktu pelatihan, model dilatih dengan jam menurut UTC, produksi mengirim jam yang bergeser sejumlah jam, regresi logistik pada sinus dan kosinus, rata rata sepuluh ulangan")\nprint("pergeseran zona waktu dalam jam | AUC")\nhasil = {o: [] for o in (0, 1, 3, 7, 12)}\nf = lambda v: np.column_stack([np.sin(2 * np.pi * v / 24), np.cos(2 * np.pi * v / 24)])\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        j = r.integers(0, 24, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2.5 * np.cos(2 * np.pi * (j - 20) / 24)))).astype(int)\n        return j, y\n    j, y = buat(5000)\n    jt, yt = buat(5000)\n    m = LogisticRegression().fit(f(j), y)\n    for o in hasil:\n        hasil[o].append(roc_auc_score(yt, m.predict_proba(f((jt + o) % 24))[:, 1]))\nfor o, v in hasil.items():\n    print(o, round(float(np.mean(v)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nprint("satu fitur normal baku, label bergantung pada tanda fitur ditambah derau, model regresi logistik dilatih pada data latih, produksi bergeser, PSI dihitung dengan sepuluh kelompok desil dari data latih, rata rata dua puluh ulangan")\nprint("pergeseran rata rata dalam simpangan baku | PSI | akurasi pada produksi")\ndef psi(a, b, batas):\n    pa = np.bincount(np.searchsorted(batas, a), minlength=len(batas) + 1) / len(a)\n    pb = np.bincount(np.searchsorted(batas, b), minlength=len(batas) + 1) / len(b)\n    pa = np.clip(pa, 1e-4, None)\n    pb = np.clip(pb, 1e-4, None)\n    return float(np.sum((pb - pa) * np.log(pb / pa)))\nfor g in (0.0, 0.1, 0.25, 0.5, 1.0):\n    P, A = [], []\n    for s in range(20):\n        r = np.random.default_rng(s)\n        def buat(n, geser):\n            x = r.normal(0, 1, n)\n            y = (x + r.normal(0, 0.7, n) > 0).astype(int)\n            return (x + geser)[:, None], y\n        X, y = buat(5000, 0.0)\n        Xt, yt = buat(5000, g)\n        m = LogisticRegression().fit(X, y)\n        batas = np.quantile(X[:, 0], np.linspace(0.1, 0.9, 9))\n        P.append(psi(X[:, 0], Xt[:, 0], batas))\n        A.append((m.predict(Xt) == yt).mean())\n    print(g, round(float(np.mean(P)), 3), round(float(np.mean(A)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy.stats import ks_2samp\nprint("uji dua sampel Kolmogorov Smirnov antara data latih dan produksi pada pergeseran rata rata kecil, ambang nilai p nol koma nol satu, seratus ulangan")\nprint("pergeseran dalam simpangan baku | n sampel | porsi ulangan yang memberi alarm")\nfor g in (0.0, 0.05, 0.2):\n    for n in (100, 1000, 10000, 50000):\n        al = 0\n        for s in range(100):\n            r = np.random.default_rng(s)\n            a = r.normal(0, 1, n)\n            b = r.normal(g, 1, n)\n            al += ks_2samp(a, b).pvalue < 0.01\n        print(g, n, round(al / 100, 2))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import cross_val_predict\nprint("dua puluh fitur, hanya fitur ke tujuh yang bergeser tiga persepuluh simpangan baku di produksi, validasi adversarial dengan hutan acak antara data latih dan produksi, seribu lima ratus baris tiap sisi, lima ulangan")\nprint("kondisi | AUC adversarial | porsi ulangan yang fitur terpenting adalah fitur yang bergeser")\nfor geser in (0.0, 0.3, 0.6):\n    au, top = [], []\n    for s in range(5):\n        r = np.random.default_rng(s)\n        A = r.normal(0, 1, (1500, 20))\n        B = r.normal(0, 1, (1500, 20))\n        B[:, 7] += geser\n        X = np.vstack([A, B])\n        y = np.r_[np.zeros(1500), np.ones(1500)]\n        rf = RandomForestClassifier(30, min_samples_leaf=20, random_state=s, n_jobs=1)\n        p = cross_val_predict(rf, X, y, cv=3, method="predict_proba")[:, 1]\n        au.append(roc_auc_score(y, p))\n        rf.fit(X, y)\n        top.append(int(np.argmax(rf.feature_importances_) == 7))\n    print(geser, round(float(np.mean(au)), 3), round(float(np.mean(top)), 2))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import log_loss\nprint("sepuluh fitur, fitur nol sangat berpengaruh dan fitur satu lemah, satu fitur bergeser satu simpangan baku di produksi, PSI fitur, PSI skor model, dan log loss, rata rata dua puluh ulangan")\nprint("fitur yang bergeser | PSI fitur | PSI skor | log loss pada produksi | log loss tanpa pergeseran")\ndef psi(a, b, batas):\n    pa = np.bincount(np.searchsorted(batas, a), minlength=len(batas) + 1) / len(a)\n    pb = np.bincount(np.searchsorted(batas, b), minlength=len(batas) + 1) / len(b)\n    pa = np.clip(pa, 1e-4, None)\n    pb = np.clip(pb, 1e-4, None)\n    return float(np.sum((pb - pa) * np.log(pb / pa)))\nw = np.array([2.0, 0.2, 0.5, 0.5, 0.3, 0.3, 0.2, 0.2, 0.1, 0.1])\nhasil = {}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 10))\n        y = (r.random(n) < 1 / (1 + np.exp(-X @ w))).astype(int)\n        return X, y\n    X, y = buat(5000)\n    Xt, yt = buat(5000)\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    s0 = m.predict_proba(X)[:, 1]\n    for nama, j in (("fitur nol yang sangat berpengaruh", 0), ("fitur satu yang lemah", 1)):\n        Z = Xt.copy()\n        Z[:, j] += 1.0\n        sz = m.predict_proba(Z)[:, 1]\n        bf = np.quantile(X[:, j], np.linspace(0.1, 0.9, 9))\n        bs = np.quantile(s0, np.linspace(0.1, 0.9, 9))\n        hasil.setdefault(nama, []).append((psi(X[:, j], Z[:, j], bf), psi(s0, sz, bs), log_loss(yt, sz), log_loss(yt, m.predict_proba(Xt)[:, 1])))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("sinyal asli diukur dengan dua sumber: sumber luring bersih untuk pelatihan dan sumber produksi yang lebih berisik dengan tiga puluh persen nilai tiap fitur hilang dan diisi nol, model dilatih pada data luring lawan data yang dicatat dari produksi, rata rata sepuluh ulangan")\nprint("model dan data pelatihan | AUC pada data produksi")\nhasil = {"regresi logistik dilatih dengan fitur luring bersih": [], "regresi logistik dilatih dengan fitur yang dicatat dari produksi": [], "hutan acak dilatih dengan fitur luring bersih": [], "hutan acak dilatih dengan fitur yang dicatat dari produksi": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        z = r.normal(3, 1, (n, 3))\n        y = (r.random(n) < 1 / (1 + np.exp(-((z - 3) @ np.array([1.5, 1.0, 0.5]))))).astype(int)\n        off = z + r.normal(0, 0.2, z.shape)\n        prod = z + r.normal(0, 1.0, z.shape)\n        h = r.random(prod.shape) < 0.3\n        prod[h] = 0.0\n        return off, prod, y\n    off, prod, y = buat(6000)\n    off_t, prod_t, yt = buat(6000)\n    for nm, Xtr in (("fitur luring bersih", off), ("fitur yang dicatat dari produksi", prod)):\n        lr = LogisticRegression(max_iter=1000).fit(Xtr, y)\n        rf = RandomForestClassifier(60, min_samples_leaf=20, random_state=s, n_jobs=1).fit(Xtr, y)\n        hasil["regresi logistik dilatih dengan " + nm].append(roc_auc_score(yt, lr.predict_proba(prod_t)[:, 1]))\n        hasil["hutan acak dilatih dengan " + nm].append(roc_auc_score(yt, rf.predict_proba(prod_t)[:, 1]))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("dua implementasi fitur yang sama: implementasi B membulatkan ke satu desimal dan memotong pada dua simpangan baku, model dilatih dengan implementasi A, uji paritas dengan toleransi nol koma nol satu, rata rata sepuluh ulangan")\nprint("ukuran | nilai")\nsel, au_a, au_b = [], [], []\ndef impl_a(x, m, sd):\n    return (x - m) / sd\ndef impl_b(x, m, sd):\n    return np.clip(np.round((x - m) / sd, 1), -2, 2)\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(10, 3, (n, 3))\n        y = (r.random(n) < 1 / (1 + np.exp(-((X - 10) / 3 @ np.array([1.2, 0.8, 0.5]))))).astype(int)\n        return X, y\n    X, y = buat(5000)\n    Xt, yt = buat(5000)\n    m, sd = X.mean(0), X.std(0)\n    mod = LogisticRegression(max_iter=1000).fit(impl_a(X, m, sd), y)\n    A, B = impl_a(Xt, m, sd), impl_b(Xt, m, sd)\n    sel.append(np.mean(np.any(np.abs(A - B) > 0.01, axis=1)))\n    au_a.append(roc_auc_score(yt, mod.predict_proba(A)[:, 1]))\n    au_b.append(roc_auc_score(yt, mod.predict_proba(B)[:, 1]))\nprint("porsi baris yang keluarannya berbeda lebih dari toleransi", round(float(np.mean(sel)), 3))\nprint("AUC dengan implementasi A", round(float(np.mean(au_a)), 3))\nprint("AUC dengan implementasi B", round(float(np.mean(au_b)), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("dua fitur, satu berpusat di nol dan satu di sepuluh, aturan pemeriksaan: nilai tidak boleh kosong dan harus berada di rentang minimum dan maksimum data latih, lima ribu baris produksi rusak dengan satu jenis kerusakan, rata rata sepuluh ulangan")\nprint("jenis kerusakan | porsi baris rusak yang tertangkap")\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X = np.column_stack([r.normal(0, 1, 20000), r.normal(10, 2, 20000)])\n    lo, hi = X.min(0), X.max(0)\n    def tangkap(Z):\n        return np.any(np.isnan(Z) | (Z < lo) | (Z > hi), axis=1)\n    def segar():\n        return np.column_stack([r.normal(0, 1, 5000), r.normal(10, 2, 5000)])\n    jenis = {}\n    Z = segar(); Z[:, 1] = np.nan; jenis["nilai kosong"] = Z\n    Z = segar(); Z[:, 1] *= 1000; jenis["satuan salah seribu kali"] = Z\n    Z = segar(); Z[:, 1] *= 10; jenis["satuan salah sepuluh kali"] = Z\n    Z = segar(); Z[:, [0, 1]] = Z[:, [1, 0]]; jenis["dua kolom tertukar"] = Z\n    Z = segar(); Z[:, 1] += 2; jenis["rata rata bergeser satu simpangan baku"] = Z\n    Z = segar(); Z[:, 1] = -Z[:, 1]; jenis["tanda terbalik"] = Z\n    for k, Zk in jenis.items():\n        hasil.setdefault(k, []).append(tangkap(Zk).mean())\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("model lama dan model baru dibandingkan pada baris produksi yang sama dalam mode bayangan, model baru sedikit lebih buruk, uji z berpasangan atas baris yang hasilnya berbeda, alarm bila nilai mutlak z lebih dari satu koma sembilan enam, dua ratus ulangan")\nprint("jumlah baris | penurunan akurasi sebenarnya | porsi ulangan yang memberi alarm")\nfor n in (200, 1000, 5000, 20000):\n    al, sel = 0, []\n    for s in range(200):\n        r = np.random.default_rng(s)\n        a = r.random(n) < 0.85\n        b = np.where(a, r.random(n) < 0.88, r.random(n) < 0.5)\n        bb = int(np.sum(a & ~b))\n        cc = int(np.sum(~a & b))\n        z = (bb - cc) / np.sqrt(bb + cc) if bb + cc else 0.0\n        al += abs(z) > 1.96\n        sel.append(a.mean() - b.mean())\n    print(n, round(float(np.mean(sel)), 3), round(al / 200, 2))\n'

A1 = """
def psi(p, q):
    import math
    t = 0.0
    for a, b in zip(p, q):
        a, b = max(a, 1e-4), max(b, 1e-4)
        t += (b - a) * math.log(b / a)
    return round(t, 3)
"""
A2 = """
def isi_median(x, median):
    return [median if v is None else v for v in x]
"""
A3 = """
def bagi_bin(nilai, batas):
    import bisect
    b = sorted(batas)
    return [bisect.bisect_right(b, v) for v in nilai]
"""
A4 = """
def porsi_bin(nilai, batas):
    import bisect
    b = sorted(batas)
    h = [0] * (len(b) + 1)
    for v in nilai:
        h[bisect.bisect_right(b, v)] += 1
    n = len(nilai)
    return [round(c / n, 3) if n else 0.0 for c in h]
"""
B1 = """
def ks_statistik(a, b):
    if not a or not b:
        return None
    sa, sb = sorted(a), sorted(b)
    titik = sorted(set(sa + sb))
    import bisect
    m = 0.0
    for t in titik:
        fa = bisect.bisect_right(sa, t) / len(sa)
        fb = bisect.bisect_right(sb, t) / len(sb)
        m = max(m, abs(fa - fb))
    return round(m, 3)
"""
B2 = """
def geser_zona(jam, offset):
    return [(h + offset) % 24 for h in jam]
"""
B3 = """
def jumlah_basi(waktu_fitur, waktu_prediksi, batas):
    return sum(1 for f, p in zip(waktu_fitur, waktu_prediksi) if p - f > batas)
"""
B4 = """
def fitur_melampaui(psi_per_fitur, batas):
    ok = [(-v, k) for k, v in psi_per_fitur.items() if v >= batas]
    ok.sort()
    return [k for _, k in ok]
"""
C1 = """
def dalam_rentang(nilai, lo, hi):
    return [v is not None and lo <= v <= hi for v in nilai]
"""
C2 = """
def porsi_pelanggaran(nilai, lo, hi):
    if not nilai:
        return None
    bad = sum(1 for v in nilai if v is None or v < lo or v > hi)
    return round(bad / len(nilai), 3)
"""
C3 = """
def tingkat_peringatan(psi, waspada, bahaya):
    if psi >= bahaya:
        return "bahaya"
    if psi >= waspada:
        return "waspada"
    return "aman"
"""
C4 = """
def z_berpasangan(benar_a, benar_b):
    import math
    b = sum(1 for x, y in zip(benar_a, benar_b) if x and not y)
    c = sum(1 for x, y in zip(benar_a, benar_b) if y and not x)
    if b + c == 0:
        return None
    return round((b - c) / math.sqrt(b + c), 3)
"""

l1 = lesson(
    "H4-04-1",
    "Penyebab train serve skew: jenis skew, nilai hilang, data basi, dan zona waktu",
    35,
    [
        "Menjelaskan apa itu train serve skew dan mengapa sulit terlihat",
        "Membedakan dampak berbagai jenis skew pada metrik",
        "Menangani nilai hilang secara konsisten antara pelatihan dan produksi",
        "Mengenali skew dari data basi dan zona waktu"
    ],
    [
        tb("Dua dunia yang berbeda", "Train serve skew adalah perbedaan antara fitur yang dilihat model saat pelatihan dan saat melayani prediksi. Model dilatih pada tabel yang dibangun luring, sedangkan di produksi fitur dihitung oleh kode lain, dari sumber lain, pada waktu lain. Perbedaan kecil di sini jarang menimbulkan galat, hanya model yang diam diam memburuk."),
        tb("Mengapa sulit terlihat", "Skew tidak muncul sebagai pesan galat. Model tetap memberi prediksi dan sistem tetap berjalan. Penurunan kualitas baru terlihat bila ada metrik bisnis yang dipantau, dan sering terlambat. Karena itu skew harus dicegah dan diuji, bukan ditunggu."),
        tb("Jenis jenis skew", "Penyebab yang umum: satuan atau skala berbeda, nilai hilang yang diisi dengan cara lain, pergeseran rata rata, kolom yang tertukar, pembulatan, data yang basi, dan zona waktu. Setiap jenis merusak metrik dengan cara berbeda, dan beberapa tidak terlihat pada metrik tertentu."),
        CC(X1, "Kode melatih regresi logistik pada enam fitur informatif dengan data bersih. Pada data produksi, enam jenis skew diterapkan pada dua fitur pertama, satu jenis tiap kali: satuan berbeda, nilai hilang diisi nol, pergeseran satu simpangan baku, kolom tertukar, dan pembulatan. AUC dan akurasi dilaporkan, rata rata sepuluh ulangan.", "jenis_skew.py"),
        tb("Membaca jenis skew", "Tanpa skew, AUC sekitar nol koma delapan tujuh dan akurasi sekitar nol koma tujuh delapan enam. Satuan berbeda menjatuhkan AUC ke sekitar nol koma tujuh dua dua dan akurasi ke sekitar nol koma lima nol enam, tidak lebih baik dari menebak. Nilai hilang diisi nol memberi AUC sekitar nol koma tujuh enam tujuh dan akurasi sekitar nol koma tujuh nol enam."),
        tb("Skew yang tidak terlihat pada AUC", "Pergeseran satu simpangan baku tidak mengubah AUC, tetap sekitar nol koma delapan tujuh, tetapi akurasi turun ke sekitar nol koma enam nol sembilan. Pergeseran konstan pada fitur linear menggeser skor semua baris sama banyak sehingga urutannya tetap. Tanpa memantau akurasi atau kalibrasi, skew ini lolos pemantauan yang hanya melihat AUC."),
        tb("Skew ringan", "Kolom tertukar menurunkan AUC ke sekitar nol koma delapan empat tujuh dan akurasi ke sekitar nol koma tujuh enam lima. Pembulatan memberi AUC sekitar nol koma delapan lima enam dan akurasi sekitar nol koma tujuh tujuh tiga. Keduanya terlihat kecil, tetapi bila terjadi bersama sama pada banyak fitur, dampaknya berlipat."),
        tb("Nilai hilang", "Nilai hilang hampir pasti ada di produksi, dan cara menanganinya harus sama dengan pelatihan. Bila pelatihan mengisi dengan median latih, produksi harus memakai median yang sama. Mengisi dengan nol di produksi karena kebiasaan atau nilai bawaan sistem adalah sumber skew yang sangat umum."),
        CC(X2, "Kode melatih regresi logistik dan hutan acak pada dua fitur yang berpusat di lima, dengan sepuluh persen nilai fitur pertama hilang pada pelatihan dan diisi median latih. Di produksi porsi nilai hilang divariasikan dan diisi nol atau diisi median latih, rata rata sepuluh ulangan.", "nilai_hilang.py"),
        tb("Membaca nilai hilang", "Tanpa nilai hilang, kedua cara pengisian sama: AUC regresi logistik sekitar nol koma delapan dua nol. Dengan tiga puluh persen hilang, isi nol memberi sekitar nol koma enam enam lima dan isi median sekitar nol koma tujuh enam sembilan. Dengan lima puluh persen, sekitar nol koma enam nol tujuh lawan sekitar nol koma tujuh dua sembilan. Hutan acak menunjukkan pola yang sama."),
        tb("Arti hasil nilai hilang", "Mengisi dengan nol saat pelatihan memakai median adalah selisih sekitar sepuluh poin AUC pada tiga puluh persen hilang. Sumbernya bukan model, melainkan kode di sisi produksi. Dokumentasikan cara penanganan nilai hilang tiap fitur dan simpan angka pengisinya bersama model."),
        tb("Data basi", "Fitur di produksi sering lebih tua daripada yang disangka. Tabel fitur diperbarui tiap malam, antrean tertunda, atau cache belum kedaluwarsa. Saat pelatihan, fitur dihitung dari data lengkap sampai waktu prediksi, jadi tidak ada keterlambatan."),
        CC(X3, "Kode membuat dua ribu pengguna dengan keadaan yang berubah pelan setiap hari. Label bergantung pada keadaan hari ini, tetapi di produksi fitur tertunda nol, satu, tiga, tujuh, atau empat belas hari. AUC dilaporkan untuk tiap penundaan, rata rata sepuluh ulangan.", "data_basi.py"),
        tb("Membaca data basi", "Tanpa penundaan AUC sekitar nol koma delapan enam tiga. Penundaan satu hari menurunkannya ke sekitar nol koma delapan dua tiga, tiga hari ke sekitar nol koma tujuh lima tujuh, tujuh hari ke sekitar nol koma enam enam empat, dan empat belas hari ke sekitar nol koma lima tujuh delapan. Penurunannya mulus, sehingga tidak ada satu titik yang menandai kegagalan."),
        tb("Zona waktu", "Fitur waktu mudah terkena skew. Jam dalam sehari yang dihitung dalam UTC saat pelatihan dan dalam waktu lokal di produksi menggeser seluruh pola. Pada fitur siklik, pergeseran menggeser puncak ke jam yang salah."),
        CC(X4, "Kode melatih regresi logistik pada sinus dan kosinus jam menurut UTC, dengan label paling mungkin pukul dua puluh. Di produksi, jam digeser nol, satu, tiga, tujuh, atau dua belas jam sebelum diprediksi, rata rata sepuluh ulangan.", "zona_waktu.py"),
        tb("Membaca zona waktu", "Tanpa pergeseran AUC sekitar nol koma delapan tujuh dua. Pergeseran satu jam memberi sekitar nol koma delapan enam, tiga jam sekitar nol koma tujuh enam enam, tujuh jam sekitar nol koma tiga sembilan tujuh, dan dua belas jam sekitar nol koma satu dua delapan. Pada tujuh jam, AUC sudah di bawah kebetulan, dan pada dua belas jam model hampir selalu salah."),
        tb("Pelajaran dari AUC di bawah kebetulan", "AUC jauh di bawah setengah berarti model bekerja terbalik: puncak berpindah ke tengah hari pada produksi, di jam yang menurut model paling tidak mungkin. Hasil seperti ini hampir selalu menandakan skew, bukan model buruk. Bila membalik prediksi memperbaikinya, curigai kode fitur."),
        tb("Menyimpan waktu dengan zona", "Simpan waktu dalam UTC dan ubah ke waktu lokal hanya saat pembuatan fitur, di fungsi yang sama untuk pelatihan dan produksi. Jangan menyimpan teks tanpa zona waktu, karena jam yang sama dapat berarti dua hal. Pada latihan di akhir pelajaran kamu menulis pergeseran jam yang membungkus di sekitar tengah malam."),
        tb("Ringkasan penyebab", "Dari contoh di atas: skew paling merusak adalah satuan salah, kolom tertukar atau zona waktu yang membalik pola, dan nilai hilang yang diisi berbeda. Skew yang paling licin adalah pergeseran rata rata, yang tidak mengubah AUC tetapi merusak akurasi, dan data basi, yang menurun mulus."),
        tb("Dua jalur kode", "Penyebab paling mendasar skew adalah dua jalur kode untuk fitur yang sama: satu di notebook atau pipeline luring untuk pelatihan, satu di layanan produksi yang ditulis ulang oleh tim lain. Setiap penulisan ulang membuka peluang perbedaan kecil pada pembulatan, urutan, nilai kosong, dan satuan. Mengurangi jumlah jalur adalah pencegahan paling kuat."),
        tb("Sumber data yang berbeda", "Skew juga muncul bukan dari kode tetapi dari sumber. Pelatihan memakai gudang data yang sudah dibersihkan, sedangkan produksi membaca basis data operasional yang berisik. Tabel gudang mungkin memperbaiki nilai belakangan, sehingga fitur luring lebih akurat daripada yang tersedia pada waktu prediksi."),
        tb("Fitur dari layanan lain", "Fitur yang berasal dari layanan pihak lain, seperti skor risiko atau data lokasi, dapat berubah versinya tanpa pemberitahuan. Catat versi layanan itu dan pantau distribusi keluarannya, karena pembaruan sepihak dapat menggeser fitur sama seperti kolom yang tertukar."),
        tb("Mengukur dampak sebelum memperbaiki", "Tidak semua skew layak diperbaiki dengan biaya yang sama. Ukur dampaknya pada metrik dengan mensimulasikan skew pada data validasi, seperti pada contoh di atas, lalu urutkan perbaikan menurut dampak. Fitur berpengaruh besar dengan skew besar adalah prioritas pertama."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan model sederhana dan bentuk skew yang saya tetapkan. Besarnya dampak bergantung pada fitur yang terkena, ketergantungan model padanya, dan jenis model. Pada sistem nyata beberapa skew terjadi bersamaan."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: hanya memantau AUC dan melewatkan skew yang tidak mengubah urutan; mengisi nilai hilang dengan angka yang berbeda di produksi; mengabaikan keterlambatan fitur; dan membandingkan jam tanpa memastikan zona waktu."),
        tb("Ringkasan pelajaran", "Skew adalah perbedaan fitur antara pelatihan dan produksi dan tidak menimbulkan galat. Jenisnya beragam dan sebagian tidak terlihat pada AUC. Nilai hilang harus ditangani sama. Data basi dan zona waktu merusak diam diam."),
        E("H4-04-1-ex1", "mudah", "Tulis fungsi `isi_median(x, median)` yang mengganti tiap `None` pada `x` dengan nilai `median` dan membiarkan nilai lain.", ST("isi_median", "x, median"), PX("""
assert isi_median([1, None, 3], 2) == [1, 2, 3]
assert isi_median([], 5) == []
assert isi_median([None, None], 0.5) == [0.5, 0.5]
"""), "Periksa tiap nilai dengan is None.", X(A2)),
        E("H4-04-1-ex2", "sedang", "Tulis fungsi `dalam_rentang(nilai, lo, hi)` yang mengembalikan daftar boolean, benar bila nilai tidak kosong dan berada di antara `lo` dan `hi` inklusif.", ST("dalam_rentang", "nilai, lo, hi"), PX("""
assert dalam_rentang([1, None, 5, 11], 0, 10) == [True, False, True, False]
assert dalam_rentang([], 0, 1) == []
assert dalam_rentang([0, 10], 0, 10) == [True, True]
"""), "Nilai kosong harus salah.", X(C1)),
        E("H4-04-1-ex3", "sedang", "Tulis fungsi `jumlah_basi(waktu_fitur, waktu_prediksi, batas)` yang menghitung pasangan dengan `waktu_prediksi - waktu_fitur` lebih besar dari `batas`.", ST("jumlah_basi", "waktu_fitur, waktu_prediksi, batas"), PX("""
assert jumlah_basi([1, 5, 9], [10, 10, 10], 3) == 2
assert jumlah_basi([], [], 3) == 0
assert jumlah_basi([5], [5], 0) == 0
"""), "Bandingkan selisih tiap pasangan dengan batas.", X(B3)),
        E("H4-04-1-ex4", "menantang", "Tulis fungsi `geser_zona(jam, offset)` yang menambahkan `offset` jam ke tiap jam dan membungkusnya ke selang nol sampai dua puluh tiga dengan sisa bagi dua puluh empat.", ST("geser_zona", "jam, offset"), PX("""
assert geser_zona([22, 23, 0], 3) == [1, 2, 3]
assert geser_zona([], 5) == []
assert geser_zona([5], -7) == [22]
assert geser_zona([10], 24) == [10]
"""), "Operator sisa bagi Python menangani negatif dengan benar.", X(B2)),
    ],
    [
        M("Hanya memantau AUC dan melewatkan skew yang tidak mengubah urutan.", "Pantau juga akurasi, kalibrasi, dan distribusi fitur."),
        M("Mengisi nilai hilang dengan angka berbeda di produksi.", "Simpan angka pengisi bersama model dan pakai yang sama."),
        M("Membandingkan jam tanpa memastikan zona waktu.", "Simpan UTC dan ubah di fungsi fitur yang sama."),
    ],
    [
        Q("Mengapa train serve skew sulit terlihat?", ["Model tetap memberi prediksi tanpa galat", "Skew selalu besar", "Skew hanya terjadi di pelatihan", "Skew mengubah label"], 0, "Skew merusak kualitas diam diam sehingga perlu dicegah dan diuji.", hint="Tidak ada pesan galat."),
        Q("Mengapa pergeseran rata rata tidak mengubah AUC pada contoh ini?", ["Pergeseran konstan tidak mengubah urutan skor", "AUC tidak bisa dihitung", "Label berubah", "Model tidak linear"], 0, "AUC tetap sekitar nol koma delapan tujuh sementara akurasi turun ke sekitar nol koma enam nol sembilan.", hint="Urutan."),
        Q("Berapa selisih AUC antara isi nol dan isi median pada tiga puluh persen nilai hilang?", ["Sekitar sepuluh poin", "Sekitar nol", "Sekitar lima puluh poin", "Tidak terukur"], 0, "Sekitar nol koma enam enam lima lawan nol koma tujuh enam sembilan pada regresi logistik.", hint="Bandingkan dua kolom."),
        Q("Apa arti AUC jauh di bawah kebetulan pada contoh zona waktu?", ["Pola terbalik sehingga curigai skew", "Model luar biasa", "Data terlalu sedikit", "Label hilang"], 0, "Pada pergeseran tujuh jam AUC sekitar nol koma tiga sembilan tujuh.", hint="Model bekerja terbalik."),
        Q("Bagaimana dampak data basi seiring penundaan?", ["Menurun mulus tanpa satu titik kegagalan", "Tiba tiba gagal", "Tidak berpengaruh", "Naik"], 0, "AUC dari sekitar nol koma delapan enam tiga turun ke sekitar nol koma lima tujuh delapan pada empat belas hari.", hint="Kurva."),
    ],
    [
        "Skew adalah perbedaan fitur antara pelatihan dan produksi tanpa galat.",
        "Sebagian skew tidak terlihat pada AUC sehingga perlu metrik lain.",
        "Nilai hilang harus ditangani sama di pelatihan dan produksi.",
        "Data basi dan zona waktu merusak diam diam.",
    ],
    [],
)

l2 = lesson(
    "H4-04-2",
    "Mendeteksi skew: PSI, uji dua sampel, validasi adversarial, dan dampak pada skor",
    35,
    [
        "Menghitung PSI dan membaca ambangnya",
        "Memahami sensitivitas uji dua sampel terhadap ukuran sampel",
        "Menemukan fitur yang bergeser dengan validasi adversarial",
        "Membedakan alarm distribusi dari dampak pada kualitas"
    ],
    [
        tb("Dari mencegah ke mendeteksi", "Pelajaran pertama menunjukkan bahwa skew merusak diam diam. Pencegahan tidak pernah sempurna, jadi kita perlu pemantauan yang membandingkan fitur produksi dengan fitur pelatihan. Pelajaran ini membahas empat alat: PSI, uji dua sampel, validasi adversarial, dan pemantauan skor model."),
        tb("Indeks stabilitas populasi", "PSI membagi nilai fitur ke kelompok berdasarkan batas yang ditetapkan dari data latih, biasanya desil. Lalu ia menjumlahkan selisih proporsi di tiap kelompok dikali logaritma rasionya. Nilai nol berarti distribusi sama, dan semakin besar semakin berbeda. Aturan praktis yang sering dipakai: di bawah nol koma satu aman, nol koma satu sampai nol koma dua puluh lima waspada, dan di atasnya bahaya."),
        CC(Y1, "Kode melatih regresi logistik pada satu fitur normal baku. Di produksi, fitur digeser nol, nol koma satu, nol koma dua puluh lima, nol koma lima, dan satu simpangan baku. PSI dengan sepuluh kelompok desil dari data latih dan akurasi di produksi dilaporkan, rata rata dua puluh ulangan.", "psi.py"),
        tb("Membaca PSI", "Tanpa pergeseran PSI sekitar nol koma nol nol empat dan akurasi sekitar nol koma delapan nol lima. Pergeseran nol koma satu memberi PSI sekitar nol koma nol satu empat dan akurasi sekitar nol koma delapan nol tiga. Pergeseran nol koma dua puluh lima memberi sekitar nol koma nol enam tiga dan akurasi sekitar nol koma tujuh sembilan dua. Pergeseran nol koma lima memberi sekitar nol koma dua empat satu dan akurasi sekitar nol koma tujuh lima lima, dan satu simpangan baku memberi sekitar nol koma sembilan tiga dua dan akurasi sekitar nol koma enam lima satu."),
        tb("Arti ambang", "Ambang waspada nol koma satu belum berbunyi pada pergeseran nol koma dua puluh lima, padahal akurasi sudah turun sekitar satu poin. Ia berbunyi pada pergeseran nol koma lima, ketika akurasi sudah turun sekitar lima poin. Ambang bahaya nol koma dua puluh lima baru terlampaui pada pergeseran satu simpangan baku. Ambang adalah pedoman, bukan hukum, dan harus dikalibrasi pada fitur dan model sendiri."),
        tb("Uji dua sampel", "Alternatif PSI adalah uji statistik dua sampel, seperti Kolmogorov Smirnov yang membandingkan fungsi sebaran empiris. Uji ini memberi nilai p, tetapi nilai p bergantung pada ukuran sampel. Dengan sampel besar, pergeseran sekecil apa pun menjadi signifikan, padahal tidak berdampak."),
        CC(Y2, "Kode membandingkan dua sampel normal dengan uji Kolmogorov Smirnov dan ambang nilai p nol koma nol satu. Pergeseran nol, nol koma nol lima, dan nol koma dua simpangan baku dicoba pada ukuran sampel seratus, seribu, sepuluh ribu, dan lima puluh ribu, dengan seratus ulangan.", "uji_ks.py"),
        tb("Membaca uji dua sampel", "Tanpa pergeseran, alarm palsu sekitar satu sampai dua persen, sesuai ambang. Pada pergeseran nol koma nol lima, alarm hanya empat persen pada seribu baris, enam puluh lima persen pada sepuluh ribu, dan seratus persen pada lima puluh ribu. Pada pergeseran nol koma dua, alarm sembilan persen pada seratus baris dan sembilan puluh lima persen pada seribu."),
        tb("Arti sensitivitas", "Pergeseran nol koma nol lima simpangan baku hampir tidak berdampak, tetapi dengan lima puluh ribu baris selalu memicu alarm. Sebaliknya, dengan seratus baris pergeseran nol koma dua hampir tidak terdeteksi. Karena itu, nilai p saja tidak cocok untuk keputusan operasional. Ukuran efek seperti PSI atau statistik KS lebih berguna, ditambah ukuran sampel yang dijaga tetap."),
        tb("Menjaga ukuran jendela", "Bandingkan jendela produksi dengan ukuran tetap, misalnya sehari terakhir, supaya sensitivitas stabil antar hari. Jendela yang ukurannya berubah membuat alarm lebih sering pada hari sibuk dan tidak berbunyi pada hari sepi, tanpa ada hubungannya dengan skew."),
        tb("Validasi adversarial", "PSI dan KS memeriksa satu fitur satu per satu. Bila fitur banyak, kita dapat melatih model untuk menebak apakah suatu baris berasal dari data latih atau produksi. Bila model dapat menebak, ada pergeseran, dan fitur terpenting model itu menunjuk ke penyebabnya."),
        CC(Y3, "Kode membuat dua puluh fitur normal baku dan menggeser hanya fitur ke tujuh di produksi sebesar nol, nol koma tiga, dan nol koma enam simpangan baku. Hutan acak dilatih membedakan data latih dari produksi dengan tiga lipatan. AUC adversarial dan porsi ulangan yang fitur terpentingnya fitur ke tujuh dilaporkan, seribu lima ratus baris tiap sisi, lima ulangan.", "adversarial_produksi.py"),
        tb("Membaca validasi adversarial", "Tanpa pergeseran, AUC adversarial sekitar nol koma lima satu dan fitur terpenting tidak pernah fitur ke tujuh. Dengan pergeseran nol koma tiga, AUC sekitar nol koma lima lima enam dan fitur ke tujuh terpenting pada semua ulangan. Dengan pergeseran nol koma enam, AUC sekitar nol koma enam empat satu dan fitur ke tujuh tetap terpenting."),
        tb("Arti hasil adversarial", "Pergeseran yang hanya satu fitur dan kecil menaikkan AUC adversarial ringan, tetapi petunjuk penyebabnya jelas. Pengamatan penting adalah menelusuri fitur terpenting model adversarial, bukan hanya nilai AUC. Pada seribu lima ratus baris tiap sisi, ukuran sampel kecil membatasi kepekaan."),
        tb("Alarm bukan dampak", "Terakhir, alarm distribusi tidak sama dengan penurunan kualitas. Fitur yang bergeser besar tetapi hampir tidak dipakai model tidak merusak prediksi, sedangkan pergeseran pada fitur yang kuat merusak banyak. Memantau skor keluaran model memberi gambaran dampak langsung."),
        CC(Y4, "Kode melatih regresi logistik pada sepuluh fitur dengan fitur nol sangat berpengaruh dan fitur satu lemah. Satu fitur digeser satu simpangan baku di produksi, tiap kali satu. PSI fitur, PSI skor model, dan log loss di produksi dibandingkan dengan tanpa pergeseran, rata rata dua puluh ulangan.", "dampak_alarm.py"),
        tb("Membaca dampak", "PSI fitur hampir sama pada kedua kasus, sekitar nol koma sembilan tiga tujuh dan nol koma sembilan tiga lima, jadi alarm fitur berbunyi dua duanya. PSI skor berbeda jauh: sekitar nol koma tujuh delapan satu bila fitur kuat bergeser dan hanya sekitar nol koma nol satu tiga bila fitur lemah bergeser. Log loss naik dari sekitar nol koma empat empat dua ke sekitar nol koma tujuh satu dua pada fitur kuat, dan hampir tidak berubah pada fitur lemah, sekitar nol koma empat empat lima."),
        tb("Gabungan pemantauan", "Susunan yang masuk akal: PSI atau statistik KS pada fitur untuk diagnosis, PSI pada skor model untuk menilai dampak, dan metrik kualitas nyata bila label tiba. Alarm fitur tanpa perubahan skor perlu dicatat dan diamati, sedangkan perubahan skor yang besar perlu ditindak segera."),
        tb("Memilih jumlah kelompok", "PSI bergantung pada jumlah dan batas kelompok. Sepuluh kelompok desil dari data latih adalah pilihan umum. Terlalu sedikit kelompok menyembunyikan perubahan bentuk, terlalu banyak membuat proporsi di tiap kelompok berisik dan menaikkan PSI walau tidak ada pergeseran. Tetapkan batas dari data latih dan pakai batas yang sama selamanya."),
        tb("Fitur kategori", "Untuk fitur kategori, PSI dihitung langsung atas proporsi tiap kategori, dengan kategori baru digabung ke satu kelompok tersendiri. Kategori yang muncul di produksi tetapi tidak pernah di pelatihan adalah sinyal tegas, seperti yang dibahas pada modul penskalaan dan pengkodean."),
        tb("Frekuensi pemantauan", "Pantau tiap fitur pada jendela tetap, misalnya harian, dan simpan riwayat PSI. Tren yang naik pelan lebih berbahaya daripada lonjakan sesaat, karena tidak ada satu hari yang memicu alarm. Grafik riwayat membantu melihat pola itu, dan membedakan musiman dari skew."),
        tb("Menunjuk penyebab", "Setelah alarm berbunyi, urutan penelusuran yang masuk akal: periksa fitur dengan PSI tertinggi, bandingkan distribusinya dengan pelatihan, lalu telusuri sumber dan kode pembuatnya. Validasi adversarial mempercepat langkah pertama saat fiturnya banyak."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan model linear sederhana, pergeseran rata rata, dan satu fitur bergeser. Ambang PSI dan ukuran sampel yang dibahas bukan angka umum, dan pergeseran nyata lebih rumit, termasuk perubahan bentuk dan korelasi antar fitur."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai nilai p tanpa memperhatikan ukuran sampel; memakai ambang PSI tanpa kalibrasi; hanya melihat AUC adversarial tanpa menelusuri fitur terpenting; dan menyamakan alarm fitur dengan penurunan kualitas."),
        tb("Ringkasan pelajaran", "PSI mengukur besarnya pergeseran dan ambangnya perlu dikalibrasi. Uji dua sampel terlalu peka pada sampel besar. Validasi adversarial menunjuk fitur penyebab. PSI skor menilai dampak, bukan hanya alarm fitur."),
        E("H4-04-2-ex1", "mudah", "Tulis fungsi `bagi_bin(nilai, batas)` yang mengembalikan nomor kelompok tiap nilai: jumlah elemen `batas` yang lebih kecil atau sama dengan nilai itu, setelah `batas` diurutkan. Gunakan `bisect_right` dari modul `bisect` di dalam fungsi.", ST("bagi_bin", "nilai, batas"), PX("""
assert bagi_bin([1, 5, 10], [3, 7]) == [0, 1, 2]
assert bagi_bin([3, 7], [3, 7]) == [1, 2]
assert bagi_bin([], [1]) == []
assert bagi_bin([2], []) == [0]
"""), "Nilai yang sama dengan batas masuk kelompok di atasnya.", X(A3)),
        E("H4-04-2-ex2", "sedang", "Tulis fungsi `porsi_bin(nilai, batas)` yang mengembalikan porsi nilai di tiap dari `len(batas) + 1` kelompok, dibulatkan tiga desimal. Daftar nilai kosong menghasilkan nol semua.", ST("porsi_bin", "nilai, batas"), PX("""
assert porsi_bin([1, 2, 5, 9], [3, 7]) == [0.5, 0.25, 0.25]
assert porsi_bin([], [3]) == [0.0, 0.0]
assert porsi_bin([3, 3], [3]) == [0.0, 1.0]
assert porsi_bin([1], []) == [1.0]
"""), "Hitung tiap kelompok lalu bagi dengan jumlah nilai.", X(A4)),
        E("H4-04-2-ex3", "sedang", "Tulis fungsi `psi(p, q)` yang mengembalikan `sum((q - p) * ln(q / p))` atas pasangan proporsi, dengan tiap proporsi dinaikkan ke minimum `1e-4`, dibulatkan tiga desimal. Impor `math` di dalam fungsi.", ST("psi", "p, q"), PX("""
assert psi([0.5, 0.5], [0.5, 0.5]) == 0.0
assert psi([0.5, 0.5], [0.7, 0.3]) == 0.169
assert psi([0.9, 0.1], [0.1, 0.9]) == 3.516
assert psi([1.0, 0.0], [0.5, 0.5]) == 4.604
"""), "Naikkan nol ke batas bawah sebelum logaritma.", X(A1)),
        E("H4-04-2-ex4", "menantang", "Tulis fungsi `ks_statistik(a, b)` yang mengembalikan selisih mutlak terbesar antara fungsi sebaran empiris `a` dan `b`, dibulatkan tiga desimal. Bila salah satu kosong, kembalikan `None`.", ST("ks_statistik", "a, b"), PX("""
assert ks_statistik([1, 2, 3], [1, 2, 3]) == 0.0
assert ks_statistik([1, 2, 3], [4, 5, 6]) == 1.0
assert ks_statistik([], [1]) is None
assert ks_statistik([1, 2, 3, 4], [3, 4, 5, 6]) == 0.5
"""), "Evaluasi kedua fungsi sebaran pada tiap titik gabungan.", X(B1)),
    ],
    [
        M("Memakai nilai p dua sampel tanpa memperhatikan ukuran sampel.", "Pakai ukuran efek seperti PSI atau KS dan jaga ukuran jendela tetap."),
        M("Memakai ambang PSI bawaan tanpa mengkalibrasi.", "Kalibrasi dengan simulasi skew pada data validasi."),
        M("Menyamakan alarm fitur dengan penurunan kualitas.", "Pantau PSI skor model dan metrik kualitas."),
    ],
    [
        Q("Apa yang dihitung PSI?", ["Selisih proporsi tiap kelompok dikali logaritma rasionya", "Rata rata fitur", "Akurasi", "Jumlah nilai hilang"], 0, "PSI sekitar nol koma sembilan tiga dua pada pergeseran satu simpangan baku.", hint="Kelompok desil."),
        Q("Mengapa nilai p uji KS kurang cocok untuk alarm operasional?", ["Sampel besar membuat pergeseran sangat kecil pun signifikan", "Uji tidak dapat dihitung", "Uji mengubah data", "Uji hanya untuk label"], 0, "Pergeseran nol koma nol lima memicu alarm seratus persen pada lima puluh ribu baris.", hint="Bergantung ukuran sampel."),
        Q("Apa gunanya fitur terpenting pada validasi adversarial?", ["Menunjuk fitur yang bergeser", "Menghitung label", "Mengubah model", "Menghapus fitur"], 0, "Fitur ke tujuh terpenting pada semua ulangan saat bergeser.", hint="Petunjuk penyebab."),
        Q("Mengapa PSI skor lebih informatif tentang dampak?", ["Ia berubah besar hanya saat fitur yang berpengaruh bergeser", "Ia selalu nol", "Ia tidak memakai model", "Ia sama dengan PSI fitur"], 0, "PSI skor sekitar nol koma tujuh delapan satu lawan sekitar nol koma nol satu tiga.", hint="Bandingkan dua baris."),
        Q("Apa yang dilakukan jendela pembanding dengan ukuran tetap?", ["Menjaga sensitivitas alarm stabil antar hari", "Menaikkan akurasi", "Menghapus alarm", "Mengubah ambang PSI"], 0, "Ukuran sampel menentukan sensitivitas uji.", hint="Konsistensi."),
    ],
    [
        "PSI mengukur besarnya pergeseran dan ambangnya perlu dikalibrasi.",
        "Uji dua sampel terlalu peka pada sampel besar.",
        "Validasi adversarial menunjuk fitur penyebab.",
        "PSI skor menilai dampak, bukan hanya alarm fitur.",
    ],
    [],
)

l3 = lesson(
    "H4-04-3",
    "Mencegah skew: catat fitur produksi, uji paritas, validasi skema, dan mode bayangan",
    35,
    [
        "Memakai fitur yang dicatat dari produksi untuk pelatihan",
        "Menguji paritas antara dua implementasi fitur",
        "Memvalidasi skema dan rentang pada data produksi",
        "Membandingkan model baru dengan model lama dalam mode bayangan"
    ],
    [
        tb("Dari deteksi ke pencegahan", "Mendeteksi skew setelah terjadi berguna, tetapi lebih baik bila ia tidak terjadi. Pelajaran ini membahas empat praktik pencegahan: mencatat fitur yang dilihat produksi, menguji bahwa dua implementasi memberi hasil sama, memvalidasi data masuk, dan menjalankan model baru dalam mode bayangan sebelum dipasang."),
        tb("Catat fitur yang dilihat produksi", "Cara paling langsung menghapus skew adalah melatih dengan fitur yang benar benar dilihat model di produksi. Layanan mencatat vektor fitur tiap prediksi, dan data pelatihan berikutnya dibangun dari catatan itu, ditambah label yang tiba kemudian. Pendekatan ini sering disebut log and wait."),
        CC(Z1, "Kode mensimulasikan sinyal asli yang diukur dengan dua sumber: sumber luring bersih untuk pelatihan, dan sumber produksi yang berisik dengan tiga puluh persen nilai hilang diisi nol. Regresi logistik dan hutan acak dilatih dengan data luring atau dengan data produksi, lalu diuji pada data produksi, rata rata sepuluh ulangan.", "catat_fitur.py"),
        tb("Membaca fitur yang dicatat", "Regresi logistik memberi hasil hampir sama: AUC sekitar nol koma enam dua tujuh dengan data luring dan sekitar nol koma enam dua enam dengan data produksi. Hutan acak berbeda: sekitar nol koma enam empat delapan dengan data luring dan sekitar nol koma enam delapan dengan data produksi, sekitar tiga poin lebih baik."),
        tb("Mengapa model berbeda", "Penjelasan yang masuk akal, tetapi tidak diuji terpisah di sini, adalah bahwa hutan acak dapat belajar bahwa nilai nol berarti hilang dan menyesuaikan diri dengan keberisikan sumber produksi, sedangkan regresi logistik tidak bisa. Pelatihan pada fitur yang dicatat memberi model kesempatan belajar dari kenyataan itu. Untuk model yang tidak dapat memanfaatkannya, manfaatnya kecil."),
        tb("Biaya mencatat", "Pencatatan butuh penyimpanan dan menunda: data pelatihan baru baru tersedia setelah label tiba. Data lama sebelum pencatatan dimulai tidak punya fitur produksi, sehingga sebagian data tetap dibangun luring. Pantau perbedaan keduanya dan catat tanggal peralihan."),
        tb("Dua implementasi", "Bila pelatihan dan produksi tetap memakai dua jalur kode, uji paritas wajib: jalankan kedua implementasi pada sampel baris yang sama dan bandingkan hasilnya dengan toleransi. Uji ini murah dan menangkap perbedaan sebelum model dipasang."),
        CC(Z2, "Kode membandingkan dua implementasi fitur standar. Implementasi B membulatkan ke satu desimal dan memotong pada dua simpangan baku. Model dilatih dengan implementasi A. Porsi baris yang keluarannya berbeda lebih dari nol koma nol satu dan AUC dengan kedua implementasi dilaporkan, rata rata sepuluh ulangan.", "uji_paritas.py"),
        tb("Membaca uji paritas", "Sekitar sembilan puluh sembilan koma tiga persen baris berbeda lebih dari toleransi, padahal AUC hampir sama: sekitar nol koma delapan satu lima dengan implementasi A dan sekitar nol koma delapan satu empat dengan B. Uji paritas menangkap perbedaan yang tidak terlihat pada metrik."),
        tb("Mengapa paritas tetap penting", "Dampak kecil pada contoh ini bergantung pada model dan data. Perbedaan kecil yang tidak merugikan hari ini bisa merugikan bila model diganti, atau bila perbedaannya bertumpuk dengan perbedaan lain. Uji paritas menjaga agar kejutan itu tidak datang dari kode."),
        tb("Pemeriksaan data masuk", "Banyak skew dapat ditangkap sebelum sampai ke model dengan pemeriksaan sederhana: nilai tidak boleh kosong bila tidak diizinkan, tipe harus sesuai, dan nilai harus berada dalam rentang yang wajar menurut data latih."),
        CC(Z3, "Kode memakai dua fitur, satu berpusat di nol dan satu di sepuluh. Aturan pemeriksaan: nilai tidak boleh kosong dan harus berada di antara minimum dan maksimum data latih. Lima ribu baris produksi dirusak dengan satu jenis kerusakan tiap kali, dan porsi baris rusak yang tertangkap dilaporkan, rata rata sepuluh ulangan.", "validasi_skema.py"),
        tb("Membaca validasi skema", "Nilai kosong, satuan salah seribu kali, satuan salah sepuluh kali, kolom tertukar, dan tanda terbalik tertangkap seratus persen. Pergeseran rata rata satu simpangan baku hanya tertangkap sekitar nol koma dua persen, karena nilainya tetap dalam rentang latih."),
        tb("Batas aturan rentang", "Aturan rentang menangkap kerusakan besar tetapi buta terhadap pergeseran halus. Pergeseran seperti itu harus dipantau dengan PSI atau uji distribusi, seperti pada pelajaran sebelumnya. Kedua pemeriksaan saling melengkapi: aturan menjaga gerbang, pemantauan distribusi menjaga tren."),
        tb("Tindakan saat pemeriksaan gagal", "Tentukan sebelumnya apa yang terjadi bila baris gagal: ditolak, diberi prediksi cadangan, atau diteruskan dengan penanda. Menolak tanpa jalur cadangan dapat menghentikan layanan, dan meneruskan tanpa penanda membuat skew tidak terlihat. Catat jumlah baris gagal sebagai metrik."),
        tb("Mode bayangan", "Sebelum model baru dipasang, jalankan ia dalam mode bayangan: model baru menerima lalu lintas yang sama dengan model lama dan memberi prediksi, tetapi hanya prediksi model lama yang dipakai. Prediksi keduanya dibandingkan pada baris yang sama."),
        CC(Z4, "Kode membandingkan model lama dan model baru pada baris yang sama. Model baru sedikit lebih buruk. Uji z berpasangan atas baris yang hasilnya berbeda dipakai, dengan alarm bila nilai mutlak z lebih dari satu koma sembilan enam. Jumlah baris dua ratus, seribu, lima ribu, dan dua puluh ribu, dengan dua ratus ulangan.", "mode_bayangan.py"),
        tb("Membaca mode bayangan", "Penurunan akurasi sebenarnya sekitar nol koma nol dua tujuh. Dengan dua ratus baris, alarm hanya sekitar empat belas persen ulangan. Dengan seribu baris sekitar lima puluh tiga persen, dan dengan lima ribu baris atau lebih seratus persen."),
        tb("Arti mode bayangan", "Mode bayangan perlu cukup baris sebelum keputusan. Dengan sedikit baris, penurunan nyata sebesar hampir tiga poin sering lolos. Tetapkan sebelumnya jumlah baris atau lama pengamatan, dan jangan memutuskan dari beberapa jam pertama saja. Uji berpasangan lebih peka daripada membandingkan dua akurasi terpisah."),
        tb("Peluncuran bertahap", "Setelah lolos mode bayangan, pasang model baru bertahap pada sebagian kecil lalu lintas dan perbesar bila metrik aman. Peluncuran bertahap membatasi kerugian bila ada skew yang tidak tertangkap, dan memberi label nyata untuk membandingkan kedua model."),
        tb("Fitur yang dicatat dan label", "Fitur yang dicatat harus disimpan bersama pengenal prediksi, supaya label yang tiba berhari hari kemudian dapat dipasangkan ke vektor fitur yang benar. Simpan juga versi model dan versi fitur. Tanpa pengenal itu, data pelatihan berikutnya harus dibangun ulang dan skew kembali masuk."),
        tb("Pencatatan dan privasi", "Mencatat fitur berarti menyimpan data pengguna. Tinjau kebijakan retensi dan privasi sebelum mulai, dan simpan hanya fitur yang diperlukan. Fitur sensitif dapat dicatat dalam bentuk yang sudah diringkas, selama ringkasannya sama dengan yang dilihat model."),
        tb("Uji paritas yang otomatis", "Jalankan uji paritas pada tiap perubahan kode fitur, bukan hanya sekali. Simpan sampel baris acuan dan keluaran yang diharapkan di repositori, lalu bandingkan dengan implementasi produksi pada tiap rilis. Perubahan yang disengaja memperbarui acuan, sedangkan perubahan yang tidak disengaja menggagalkan uji."),
        tb("Skema sebagai kontrak", "Skema data masuk adalah kontrak antara pembuat data dan model. Tuliskan nama kolom, tipe, satuan, rentang, dan aturan nilai kosong, lalu tegakkan di gerbang layanan. Perubahan skema yang disengaja diberi versi dan dikomunikasikan, sehingga model tidak menerima kejutan."),
        tb("Peluncuran dan kembali ke versi lama", "Siapkan jalan kembali sebelum memasang model baru. Bila metrik memburuk, versi lama harus dapat dipulihkan dengan cepat. Menyimpan model lama bersama embedding, statistik penskalaan, dan aturan skema memastikan pemulihan menghasilkan perilaku yang sama dengan sebelumnya."),
        tb("Mengukur manfaat pencegahan", "Catat tiap insiden skew yang tertangkap atau lolos, sebabnya, dan biaya perbaikannya. Catatan itu menunjukkan praktik pencegahan mana yang paling berguna bagi sistem sendiri, dan membantu menentukan prioritas investasi berikutnya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk kerusakan dan perbedaan model yang saya tetapkan. Hasil pencatatan fitur bergantung pada jenis model, dan hasil mode bayangan bergantung pada besarnya penurunan dan korelasi antar model."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: tidak mencatat fitur yang dilihat produksi; mengira aturan rentang cukup; memutuskan dari jumlah baris bayangan yang terlalu sedikit; dan tidak menentukan tindakan saat pemeriksaan gagal."),
        tb("Ringkasan pelajaran", "Melatih dengan fitur yang dicatat dari produksi menghapus skew pada modelnya. Uji paritas menangkap perbedaan implementasi. Aturan rentang menangkap kerusakan besar tetapi tidak pergeseran halus. Mode bayangan perlu cukup baris."),
        E("H4-04-3-ex1", "mudah", "Tulis fungsi `tingkat_peringatan(psi, waspada, bahaya)` yang mengembalikan `\"bahaya\"` bila `psi >= bahaya`, `\"waspada\"` bila `psi >= waspada`, dan `\"aman\"` selain itu.", ST("tingkat_peringatan", "psi, waspada, bahaya"), PX("""
assert tingkat_peringatan(0.05, 0.1, 0.25) == "aman"
assert tingkat_peringatan(0.1, 0.1, 0.25) == "waspada"
assert tingkat_peringatan(0.3, 0.1, 0.25) == "bahaya"
assert tingkat_peringatan(0.25, 0.1, 0.25) == "bahaya"
"""), "Periksa ambang tertinggi lebih dulu.", X(C3)),
        E("H4-04-3-ex2", "sedang", "Tulis fungsi `porsi_pelanggaran(nilai, lo, hi)` yang mengembalikan porsi nilai yang kosong atau di luar `lo` sampai `hi`, dibulatkan tiga desimal. Daftar kosong menghasilkan `None`.", ST("porsi_pelanggaran", "nilai, lo, hi"), PX("""
assert porsi_pelanggaran([1, None, 5, 11], 0, 10) == 0.5
assert porsi_pelanggaran([], 0, 1) is None
assert porsi_pelanggaran([1, 2], 0, 10) == 0.0
"""), "Hitung pelanggaran lalu bagi dengan panjang.", X(C2)),
        E("H4-04-3-ex3", "sedang", "Tulis fungsi `fitur_melampaui(psi_per_fitur, batas)` yang menerima kamus dari nama fitur ke PSI dan mengembalikan nama fitur dengan PSI sekurangnya `batas`, diurutkan menurut PSI menurun dan pada PSI sama menurut nama naik.", ST("fitur_melampaui", "psi_per_fitur, batas"), PX("""
assert fitur_melampaui({'a': 0.3, 'b': 0.05, 'c': 0.3, 'd': 0.4}, 0.25) == ['d', 'a', 'c']
assert fitur_melampaui({}, 0.1) == []
assert fitur_melampaui({'x': 0.1}, 0.1) == ['x']
assert fitur_melampaui({'x': 0.05}, 0.1) == []
"""), "Urutkan pasangan negatif PSI dan nama.", X(B4)),
        E("H4-04-3-ex4", "menantang", "Tulis fungsi `z_berpasangan(benar_a, benar_b)` yang menghitung `b` sebagai jumlah posisi saat A benar dan B salah, `c` saat B benar dan A salah, lalu mengembalikan `(b - c) / sqrt(b + c)` dibulatkan tiga desimal, atau `None` bila `b + c` nol. Impor `math` di dalam fungsi.", ST("z_berpasangan", "benar_a, benar_b"), PX("""
assert z_berpasangan([1, 1, 0, 1], [1, 0, 0, 0]) == 1.414
assert z_berpasangan([1, 1], [1, 1]) is None
assert z_berpasangan([0, 1, 1], [1, 0, 0]) == 0.577
assert z_berpasangan([], []) is None
"""), "Hanya baris dengan hasil berbeda yang dihitung.", X(C4)),
    ],
    [
        M("Tidak mencatat fitur yang dilihat produksi.", "Catat vektor fitur tiap prediksi dan latih dengan catatan itu."),
        M("Mengira aturan rentang cukup untuk menangkap skew.", "Tambahkan pemantauan distribusi untuk pergeseran halus."),
        M("Memutuskan dari jumlah baris bayangan yang terlalu sedikit.", "Tetapkan jumlah baris sebelumnya dan pakai uji berpasangan."),
    ],
    [
        Q("Mengapa melatih dengan fitur yang dicatat membantu hutan acak lebih dari regresi logistik?", ["Hutan dapat belajar pola nilai nol yang berarti hilang", "Hutan lebih lambat", "Regresi tidak punya fitur", "Label berubah"], 0, "AUC hutan naik dari sekitar nol koma enam empat delapan ke nol koma enam delapan, regresi logistik tetap sekitar nol koma enam dua enam.", hint="Model yang fleksibel."),
        Q("Mengapa uji paritas tetap berguna walau AUC hampir sama?", ["Ia menangkap perbedaan yang belum terlihat pada metrik", "Ia menaikkan AUC", "Ia menghapus model", "Ia mengganti fitur"], 0, "Sekitar sembilan puluh sembilan koma tiga persen baris berbeda lebih dari toleransi.", hint="Perbedaan tersembunyi."),
        Q("Apa kelemahan aturan rentang?", ["Tidak menangkap pergeseran halus yang tetap dalam rentang", "Terlalu mahal", "Tidak menangkap nilai kosong", "Hanya untuk teks"], 0, "Pergeseran satu simpangan baku hanya tertangkap sekitar nol koma dua persen.", hint="Masih dalam rentang."),
        Q("Berapa baris cukup untuk mendeteksi penurunan sekitar tiga poin pada mode bayangan contoh ini?", ["Sekitar lima ribu atau lebih", "Sekitar dua ratus", "Sekitar sepuluh", "Tidak mungkin"], 0, "Alarm seratus persen pada lima ribu baris, hanya sekitar empat belas persen pada dua ratus.", hint="Lihat kolom alarm."),
        Q("Mengapa uji berpasangan lebih peka?", ["Ia hanya melihat baris yang hasilnya berbeda", "Ia memakai lebih banyak data", "Ia mengubah label", "Ia memakai model ketiga"], 0, "Baris yang hasilnya sama tidak membawa informasi tentang perbedaan.", hint="Bandingkan pada baris yang sama."),
    ],
    [
        "Melatih dengan fitur yang dicatat dari produksi menghapus skew pada modelnya.",
        "Uji paritas menangkap perbedaan implementasi.",
        "Aturan rentang menangkap kerusakan besar tetapi tidak pergeseran halus.",
        "Mode bayangan memerlukan cukup baris sebelum keputusan.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 4"}]
write_module("H4", 4, "Train serve skew", 105, [
    "Mengenali penyebab dan dampak berbagai jenis skew",
    "Mendeteksi skew dengan PSI, uji dua sampel, dan validasi adversarial",
    "Mencegah skew dengan pencatatan fitur, uji paritas, validasi skema, dan mode bayangan"
], [l1, l2, l3], video, REF)
