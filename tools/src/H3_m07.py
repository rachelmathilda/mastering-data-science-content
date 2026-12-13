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

X1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("sepuluh fitur lemah ditambah satu fitur bocor yang baru ada setelah hasil diketahui, regresi logistik, rata rata sepuluh ulangan")\nprint("model | AUC uji riwayat | AUC saat dipasang (fitur bocor belum ada)")\nhasil = {"tanpa fitur bocor": [], "dengan fitur bocor": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        y = (r.random(n) < 0.3).astype(int)\n        X = r.normal(0, 1, (n, 10))\n        X[:, :3] += y[:, None] * 0.4\n        bocor = y * 2.0 + r.normal(0, 0.5, n)\n        return X, bocor, y\n    X, b, y = buat(5000)\n    Xt, bt, yt = buat(5000)\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    hasil["tanpa fitur bocor"].append((roc_auc_score(yt, m.predict_proba(Xt)[:, 1]),) * 2)\n    Xb = np.column_stack([X, b])\n    m = LogisticRegression(max_iter=500).fit(Xb, y)\n    riw = roc_auc_score(yt, m.predict_proba(np.column_stack([Xt, bt]))[:, 1])\n    dep = roc_auc_score(yt, m.predict_proba(np.column_stack([Xt, np.full(len(yt), b.mean())]))[:, 1])\n    hasil["dengan fitur bocor"].append((riw, dep))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.metrics import roc_auc_score\nr = np.random.default_rng(22)\nn = 4000\ny = (r.random(n) < 0.3).astype(int)\nX = r.normal(0, 1, (n, 30))\nX[:, :4] += y[:, None] * 0.4\nX[:, 17] = y * 2.0 + r.normal(0, 0.5, n)\nX[:, 22] = y * 0.9 + r.normal(0, 1, n)\nauc = np.array([roc_auc_score(y, X[:, j]) for j in range(30)])\nsk = np.abs(auc - 0.5) + 0.5\nurut = np.argsort(-sk)\nprint("tiga puluh fitur, empat lemah informatif, satu bocor di indeks tujuh belas, satu kuat sungguhan di indeks dua puluh dua")\nprint("peringkat | indeks fitur | AUC satu fitur")\nfor k, j in enumerate(urut[:7]):\n    print(k + 1, int(j), round(float(sk[j]), 3))\nsisa = [j for j in range(30) if j not in (17, 22)]\nprint("AUC satu fitur terbesar di luar dua fitur itu", round(float(sk[sisa].max()), 3))\nprint("median AUC satu fitur", round(float(np.median(sk)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nimport pandas as pd\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("tiga ribu pelanggan, belanja bulanan dua puluh empat bulan, yang berhenti pada bulan tiga belas belanjanya nol sejak itu, prediksi dilakukan di akhir bulan dua belas")\nprint("fitur | AUC uji dengan data lengkap dua puluh empat bulan | AUC uji saat dipasang (hanya dua belas bulan)")\nr = np.random.default_rng(23)\ndef buat(n):\n    y = (r.random(n) < 0.3).astype(int)\n    level = r.uniform(50, 150, n)\n    belanja = level[:, None] + r.normal(0, 25, (n, 24))\n    belanja[:, :12] *= np.where(y[:, None] == 1, np.linspace(1.0, 0.85, 12)[None, :], 1.0)\n    belanja[y == 1, 12:] = 0.0\n    return belanja, y\nB, y = buat(3000)\nBt, yt = buat(3000)\nlengkap = B.mean(axis=1, keepdims=True)\nlengkap_t = Bt.mean(axis=1, keepdims=True)\nsampai = B[:, :12].mean(axis=1, keepdims=True)\nsampai_t = Bt[:, :12].mean(axis=1, keepdims=True)\nm = LogisticRegression(max_iter=500).fit(lengkap / 100, y)\nprint("rata rata seluruh dua puluh empat bulan (bocor)", round(roc_auc_score(yt, m.predict_proba(lengkap_t / 100)[:, 1]), 3), round(roc_auc_score(yt, m.predict_proba(sampai_t / 100)[:, 1]), 3))\nm = LogisticRegression(max_iter=500).fit(sampai / 100, y)\nprint("rata rata sampai bulan dua belas", round(roc_auc_score(yt, m.predict_proba(sampai_t / 100)[:, 1]), 3), round(roc_auc_score(yt, m.predict_proba(sampai_t / 100)[:, 1]), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import cross_val_score, KFold\nprint("lima ribu butir, berkas diekspor terurut menurut label, nomor baris ikut menjadi fitur, hutan acak, rata rata lima ulangan")\nprint("kondisi | akurasi")\na, b, c = [], [], []\nfor s in range(5):\n    r = np.random.default_rng(s)\n    n = 5000\n    y = np.r_[np.zeros(n // 2), np.ones(n // 2)].astype(int)\n    X = r.normal(0, 1, (n, 5))\n    X[:, 0] += y * 0.5\n    idx = np.arange(n)[:, None].astype(float)\n    cv = KFold(5, shuffle=True, random_state=s)\n    m = RandomForestClassifier(30, random_state=s, n_jobs=1)\n    a.append(cross_val_score(m, X, y, cv=cv).mean())\n    b.append(cross_val_score(m, np.hstack([X, idx]), y, cv=cv).mean())\n    acak = r.permutation(n)\n    c.append(cross_val_score(m, np.hstack([X, acak[:, None].astype(float)]), y, cv=cv).mean())\nprint("tanpa nomor baris", round(float(np.mean(a)), 3))\nprint("dengan nomor baris sebagai fitur", round(float(np.mean(b)), 3))\nprint("dengan nomor baris yang sudah diacak", round(float(np.mean(c)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.feature_selection import SelectKBest, f_classif\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.pipeline import make_pipeline\nprint("seratus butir, lima ribu fitur acak, label acak tanpa sinyal, pilih dua puluh fitur terbaik, regresi logistik, validasi silang lima lipatan, rata rata sepuluh ulangan")\nprint("cara | akurasi (nilai jujur sekitar nol koma lima)")\na, b = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X = r.normal(0, 1, (100, 5000))\n    y = r.integers(0, 2, 100)\n    Xs = SelectKBest(f_classif, k=20).fit_transform(X, y)\n    a.append(cross_val_score(LogisticRegression(max_iter=500), Xs, y, cv=5).mean())\n    p = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression(max_iter=500))\n    b.append(cross_val_score(p, X, y, cv=5).mean())\nprint("seleksi pada seluruh data sebelum validasi silang", round(float(np.mean(a)), 3))\nprint("seleksi di dalam tiap lipatan", round(float(np.mean(b)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import KFold\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.datasets import make_classification\nprint("dua ratus butir, dua puluh fitur, normalisasi di seluruh data lawan di dalam tiap lipatan, regresi logistik, rata rata dua puluh ulangan")\na, b = [], []\nfor s in range(20):\n    X, y = make_classification(n_samples=200, n_features=20, n_informative=5, random_state=s)\n    X = X * np.random.default_rng(s).uniform(0.5, 5, 20)\n    Xs = StandardScaler().fit_transform(X)\n    ka, kb = [], []\n    for tr, te in KFold(5, shuffle=True, random_state=s).split(X):\n        ka.append(LogisticRegression(max_iter=500).fit(Xs[tr], y[tr]).score(Xs[te], y[te]))\n        sc = StandardScaler().fit(X[tr])\n        kb.append(LogisticRegression(max_iter=500).fit(sc.transform(X[tr]), y[tr]).score(sc.transform(X[te]), y[te]))\n    a.append(np.mean(ka))\n    b.append(np.mean(kb))\nprint("normalisasi di seluruh data", round(float(np.mean(a)), 4))\nprint("normalisasi di dalam lipatan", round(float(np.mean(b)), 4))\nprint("selisih rata rata", round(float(np.mean(a) - np.mean(b)), 4), "simpangan baku selisih", round(float(np.std(np.array(a) - np.array(b))), 4))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import KFold\nprint("seribu butir, dua ratus kategori (lima butir per kategori), label acak tidak bergantung pada kategori, encoding rata rata target, hutan acak, rata rata sepuluh ulangan")\nprint("cara encoding | akurasi validasi silang (nilai jujur sekitar nol koma lima)")\nhasil = {"rata rata target di seluruh data": [], "rata rata target di luar lipatan": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 1000\n    kat = np.repeat(np.arange(200), 5)\n    y = r.integers(0, 2, n)\n    m = np.array([y[kat == k].mean() for k in range(200)])[kat]\n    ka = []\n    kb = []\n    for tr, te in KFold(5, shuffle=True, random_state=s).split(kat):\n        rf = RandomForestClassifier(30, random_state=s, n_jobs=1)\n        rf.fit(m[tr, None], y[tr])\n        ka.append(rf.score(m[te, None], y[te]))\n        prior = y[tr].mean()\n        enc = {k: (y[tr][kat[tr] == k].mean() if (kat[tr] == k).any() else prior) for k in range(200)}\n        ftr = np.array([enc[k] for k in kat[tr]])\n        fte = np.array([enc[k] for k in kat[te]])\n        rf = RandomForestClassifier(30, random_state=s, n_jobs=1).fit(ftr[:, None], y[tr])\n        kb.append(rf.score(fte[:, None], y[te]))\n    hasil["rata rata target di seluruh data"].append(np.mean(ka))\n    hasil["rata rata target di luar lipatan"].append(np.mean(kb))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import cross_val_score\nprint("dua ribu butir, satu fitur lemah dengan empat puluh persen nilai hilang acak, imputasi dengan rata rata per kelas lawan rata rata keseluruhan, hutan acak, rata rata sepuluh ulangan")\nprint("cara imputasi | akurasi validasi silang lima lipatan | akurasi pada data baru yang nilainya hilang juga")\na, b, c, d = [], [], [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        y = r.integers(0, 2, n)\n        x = y * 0.5 + r.normal(0, 1, n)\n        hilang = r.random(n) < 0.4\n        return x, y, hilang\n    x, y, h = buat(2000)\n    xb, yb, hb = buat(20000)\n    xa = x.copy()\n    for k in (0, 1):\n        xa[h & (y == k)] = x[~h & (y == k)].mean()\n    xo = x.copy()\n    xo[h] = x[~h].mean()\n    xbo = xb.copy()\n    xbo[hb] = x[~h].mean()\n    a.append(cross_val_score(RandomForestClassifier(40, min_samples_leaf=5, random_state=s, n_jobs=1), xa[:, None], y, cv=5).mean())\n    b.append(RandomForestClassifier(40, min_samples_leaf=5, random_state=s, n_jobs=1).fit(xa[:, None], y).score(xbo[:, None], yb))\n    c.append(cross_val_score(RandomForestClassifier(40, min_samples_leaf=5, random_state=s, n_jobs=1), xo[:, None], y, cv=5).mean())\n    d.append(RandomForestClassifier(40, min_samples_leaf=5, random_state=s, n_jobs=1).fit(xo[:, None], y).score(xbo[:, None], yb))\nprint("rata rata per kelas (memakai label)", round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\nprint("rata rata keseluruhan", round(float(np.mean(c)), 3), round(float(np.mean(d)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.inspection import permutation_importance\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu butir, lima belas fitur, uji hapus fitur terpenting, regresi logistik, rata rata sepuluh ulangan")\nprint("data | AUC semua fitur | porsi kepentingan fitur teratas | AUC setelah fitur teratas dihapus")\nhasil = {"tanpa fitur bocor": [], "dengan fitur bocor": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n, bocor):\n        y = (r.random(n) < 0.3).astype(int)\n        X = r.normal(0, 1, (n, 15))\n        X[:, :4] += y[:, None] * 0.4\n        if bocor:\n            X[:, 9] = y * 2.0 + r.normal(0, 0.5, n)\n        return X, y\n    for nama, bocor in [("tanpa fitur bocor", False), ("dengan fitur bocor", True)]:\n        X, y = buat(5000, bocor)\n        Xt, yt = buat(5000, bocor)\n        m = LogisticRegression(max_iter=500).fit(X, y)\n        auc = roc_auc_score(yt, m.predict_proba(Xt)[:, 1])\n        pi = permutation_importance(m, Xt, yt, scoring="roc_auc", n_repeats=3, random_state=s).importances_mean\n        pi = np.maximum(pi, 0)\n        top = int(np.argmax(pi))\n        keep = [j for j in range(15) if j != top]\n        m2 = LogisticRegression(max_iter=500).fit(X[:, keep], y)\n        auc2 = roc_auc_score(yt, m2.predict_proba(Xt[:, keep])[:, 1])\n        hasil[nama].append((auc, pi[top] / pi.sum(), auc2))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.feature_selection import SelectKBest, f_classif\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.pipeline import make_pipeline\nprint("sembilan puluh butir, dua ribu fitur, tiga fitur punya sinyal lemah, uji permutasi label dua puluh kali, rata rata lima dataset")\nprint("pipeline | skor asli | skor rata rata dengan label diacak (jujur sekitar nol koma lima)")\nres = {"seleksi sebelum validasi silang (bocor)": ([], []), "seleksi di dalam lipatan": ([], [])}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    X = r.normal(0, 1, (90, 2000))\n    y = r.integers(0, 2, 90)\n    X[:, :3] += y[:, None] * 0.8\n    def bocor(yy):\n        Xs = SelectKBest(f_classif, k=20).fit_transform(X, yy)\n        return cross_val_score(LogisticRegression(max_iter=500), Xs, yy, cv=5).mean()\n    def benar(yy):\n        p = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression(max_iter=500))\n        return cross_val_score(p, X, yy, cv=5).mean()\n    for nama, f in [("seleksi sebelum validasi silang (bocor)", bocor), ("seleksi di dalam lipatan", benar)]:\n        res[nama][0].append(f(y))\n        res[nama][1].append(np.mean([f(r.permutation(y)) for _ in range(20)]))\nfor nama, (a, b) in res.items():\n    print(nama, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nimport pandas as pd\nfrom sklearn.metrics import roc_auc_score\nr = np.random.default_rng(33)\nn_u = 2000\nprint("dua ribu pengguna, tiap pengguna punya satu peristiwa dan fitur saldo yang diperbarui tiap hari, saldo melonjak setelah peristiwa bila hasilnya positif")\nprint("cara menggabungkan | AUC satu fitur saldo")\nev = pd.DataFrame({"u": np.arange(n_u), "t": r.integers(30, 60, n_u)})\nev["y"] = (r.random(n_u) < 0.3).astype(int)\nbaris = []\nfor u, t, y in ev[["u", "t", "y"]].itertuples(index=False):\n    for hari in range(0, 90):\n        v = 100 + r.normal(0, 10)\n        if hari > t and y == 1:\n            v += 40\n        baris.append((u, hari, v))\nfit = pd.DataFrame(baris, columns=["u", "hari", "saldo"])\nnaif = fit.sort_values("hari").groupby("u").tail(1)[["u", "saldo"]].rename(columns={"saldo": "naif"})\nasof = pd.merge_asof(ev.sort_values("t"), fit.sort_values("hari"), left_on="t", right_on="hari", by="u", direction="backward")[["u", "saldo"]].rename(columns={"saldo": "asof"})\nd = ev.merge(naif, on="u").merge(asof, on="u")\nprint("fitur terbaru di tabel (bocor)", round(roc_auc_score(d["y"], d["naif"]), 3))\nprint("fitur sampai saat peristiwa (as of)", round(roc_auc_score(d["y"], d["asof"]), 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.feature_selection import SelectKBest, f_classif\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.pipeline import make_pipeline\nprint("seratus butir, label acak, dua puluh fitur terbaik dipilih, rata rata sepuluh ulangan")\nprint("jumlah fitur | rasio fitur terhadap butir | akurasi bila seleksi sebelum validasi silang | akurasi bila di dalam lipatan")\nfor pf in [20, 100, 1000, 5000]:\n    a, b = [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        X = r.normal(0, 1, (100, pf))\n        y = r.integers(0, 2, 100)\n        k = min(20, pf)\n        Xs = SelectKBest(f_classif, k=k).fit_transform(X, y)\n        a.append(cross_val_score(LogisticRegression(max_iter=500), Xs, y, cv=5).mean())\n        p = make_pipeline(SelectKBest(f_classif, k=k), LogisticRegression(max_iter=500))\n        b.append(cross_val_score(p, X, y, cv=5).mean())\n    print(pf, round(pf / 100, 1), round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'

A1 = """
def korelasi_label(x, y):
    import math
    n = len(x)
    if n < 2:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    if sxx == 0 or syy == 0:
        return None
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return round(sxy / math.sqrt(sxx * syy), 3)
"""
A2 = """
def fitur_curiga(daftar_auc, batas):
    return [i for i, a in enumerate(daftar_auc) if max(a, 1 - a) >= batas]
"""
A3 = """
def waktu_valid(waktu_fitur, waktu_prediksi):
    return [a <= b for a, b in zip(waktu_fitur, waktu_prediksi)]
"""
A4 = """
def rata_sampai(waktu, nilai, t):
    v = [n for w, n in zip(waktu, nilai) if w < t]
    if not v:
        return None
    return round(sum(v) / len(v), 3)
"""
B1 = """
def standarisasi_latih(latih, uji):
    import math
    if not latih:
        return ([], [round(float(v), 3) for v in uji])
    m = sum(latih) / len(latih)
    s = math.sqrt(sum((v - m) ** 2 for v in latih) / len(latih))
    if s == 0:
        return ([0.0 for _ in latih], [0.0 for _ in uji])
    return ([round((v - m) / s, 3) for v in latih], [round((v - m) / s, 3) for v in uji])
"""
B2 = """
def pilih_top_k(skor, k):
    urut = sorted(range(len(skor)), key=lambda i: (-abs(skor[i]), i))
    return urut[:max(k, 0)]
"""
B3 = """
def loo_rata_target(kategori, y):
    tot, cnt = {}, {}
    for k, v in zip(kategori, y):
        tot[k] = tot.get(k, 0) + v
        cnt[k] = cnt.get(k, 0) + 1
    out = []
    for k, v in zip(kategori, y):
        if cnt[k] == 1:
            out.append(0.0)
        else:
            out.append(round((tot[k] - v) / (cnt[k] - 1), 3))
    return out
"""
B4 = """
def encoding_luar_lipatan(kategori, y, lipatan, prior):
    out = []
    for i in range(len(y)):
        v = [y[j] for j in range(len(y)) if kategori[j] == kategori[i] and lipatan[j] != lipatan[i]]
        out.append(round(sum(v) / len(v), 3) if v else prior)
    return out
"""
C1 = """
def curiga_bocor(skor_perm, kebetulan, toleransi):
    if not skor_perm:
        return False
    return sum(skor_perm) / len(skor_perm) > kebetulan + toleransi
"""
C2 = """
def gabung_titik_waktu(waktu_baris, waktu_fitur, nilai_fitur):
    pasang = sorted(zip(waktu_fitur, nilai_fitur), key=lambda p: p[0])
    out = []
    for t in waktu_baris:
        hasil = None
        for w, v in pasang:
            if w <= t:
                hasil = v
            else:
                break
        out.append(hasil)
    return out
"""
C3 = """
def rasio_p_n(p, n):
    if n <= 0:
        return None
    return round(p / n, 3)
"""
C4 = """
def nilai_p_permutasi(skor_asli, skor_perm):
    lebih = sum(1 for s in skor_perm if s >= skor_asli)
    return round((1 + lebih) / (1 + len(skor_perm)), 3)
"""

l1 = lesson(
    "H3-07-1",
    "Kebocoran target: fitur dari masa depan, agregat bocor, dan nomor baris",
    35,
    [
        "Mengenali fitur yang baru ada setelah hasil diketahui",
        "Mendeteksi fitur bocor lewat AUC satu fitur",
        "Menghitung fitur agregat yang memakai data sesudah waktu prediksi",
        "Mengenali nomor baris atau urutan berkas yang membawa label"
    ],
    [
        tb("Apa itu kebocoran", "Kebocoran data terjadi ketika model memakai informasi saat pelatihan atau evaluasi yang tidak akan tersedia saat model dipakai. Akibatnya skor evaluasi tampak bagus, tetapi performa nyata jauh lebih rendah. Kebocoran adalah salah satu penyebab paling umum model yang gagal di produksi, dan sering tidak menimbulkan pesan galat apa pun."),
        tb("Tiga pertanyaan", "Untuk tiap fitur, tanyakan tiga hal. Apakah nilainya sudah ada pada saat prediksi dibuat? Apakah ia dihitung dengan data yang sudah ada saat itu saja? Apakah ia dapat berubah sebagai akibat dari hasil yang kita prediksi? Satu jawaban yang meragukan sudah cukup untuk menyelidiki lebih jauh."),
        tb("Fitur yang muncul setelah hasil", "Contoh klasik: memprediksi gagal bayar dengan fitur jumlah pengingat tagihan. Pengingat dikirim setelah peminjam telat, jadi fitur itu mencerminkan hasil, bukan penyebabnya. Contoh lain: memprediksi diagnosis dengan fitur hasil pemeriksaan lanjutan yang hanya dilakukan setelah dokter curiga."),
        CC(X1, "Kode membuat sepuluh fitur lemah dan satu fitur bocor yang hanya ada setelah hasil diketahui. Regresi logistik dilatih dengan dan tanpa fitur bocor, lalu diuji pada data riwayat dan pada kondisi saat dipasang, ketika fitur bocor belum ada dan diganti rata rata latih. Hasilnya dirata ratakan pada sepuluh ulangan.", "fitur_bocor.py"),
        tb("Membaca fitur bocor", "Model tanpa fitur bocor mencapai AUC sekitar nol koma enam sembilan pada kedua kondisi. Model dengan fitur bocor mencapai sekitar nol koma sembilan sembilan delapan pada data riwayat, hampir sempurna, tetapi hanya sekitar nol koma enam tujuh empat saat dipasang, bahkan sedikit lebih rendah daripada model tanpa fitur bocor."),
        tb("Pelajaran dari angka sempurna", "Nilai hampir sempurna pada masalah yang sulit adalah tanda bahaya, bukan kabar baik. Bila tugasnya memprediksi perilaku manusia dan skor validasi mendekati satu, periksa dulu kebocoran sebelum merayakannya. Model dengan fitur bocor juga lebih buruk di produksi, karena ia belajar bergantung pada sinyal yang tidak ada di sana."),
        tb("Mencari fitur bocor", "Cara cepat mencarinya adalah menghitung AUC tiap fitur terhadap label. Fitur yang sangat berguna secara sah jarang melebihi sekitar tujuh puluh sampai delapan puluh persen pada masalah nyata. Fitur dengan AUC mendekati satu hampir selalu bocor."),
        CC(X2, "Kode membuat tiga puluh fitur: empat lemah informatif, satu kuat yang sah, dan satu bocor. AUC satu fitur dihitung untuk semuanya, diurutkan, dan dibandingkan dengan median.", "pindai_fitur.py"),
        tb("Membaca pindaian", "Fitur bocor di peringkat pertama dengan AUC satu fitur sekitar nol koma sembilan sembilan tujuh. Fitur kuat yang sah berada di peringkat kedua dengan sekitar nol koma tujuh empat. Fitur lemah berkisar sekitar nol koma enam dua, dan median seluruh fitur sekitar nol koma lima satu dua. Satu fitur menonjol jauh dari yang lain, dan menonjolnya itulah petunjuk."),
        tb("Tindak lanjut pindaian", "Fitur dengan AUC tinggi perlu diperiksa maknanya: kapan nilainya dibuat, oleh sistem apa, dan apakah bergantung pada hasil. Fitur yang kuat tetapi sah, seperti fitur kedua di contoh, juga lewat pemeriksaan itu. Bila tidak ada penjelasan yang masuk akal mengapa fitur sekuat itu ada sebelum prediksi, anggap bocor sampai terbukti sebaliknya."),
        tb("Agregat dengan waktu yang salah", "Kebocoran juga datang dari agregat. Rata rata belanja pelanggan sepanjang tahun terdengar wajar, tetapi bila dipakai untuk memprediksi apakah pelanggan berhenti di bulan ketiga belas, rata rata itu sudah memuat bulan sesudahnya, ketika belanja berubah menjadi nol."),
        CC(X3, "Kode mensimulasikan tiga ribu pelanggan dengan belanja bulanan dua puluh empat bulan. Pelanggan yang berhenti pada bulan tiga belas memiliki belanja nol sejak itu. Dua fitur dibandingkan: rata rata seluruh dua puluh empat bulan dan rata rata sampai bulan dua belas, diuji pada data lengkap dan pada kondisi saat dipasang, ketika hanya dua belas bulan tersedia.", "agregat_bocor.py"),
        tb("Membaca agregat", "Rata rata seluruh dua puluh empat bulan mencapai AUC sekitar nol koma sembilan lima tujuh pada data lengkap, tetapi hanya sekitar nol koma lima delapan satu saat dipasang dan hanya dua belas bulan yang ada. Rata rata sampai bulan dua belas mencapai sekitar nol koma lima delapan satu pada keduanya. Selisih nol koma tiga tujuh enam adalah murni kebocoran waktu."),
        tb("Aturan titik waktu", "Tiap fitur untuk satu butir harus dihitung hanya dari data yang sudah ada pada waktu prediksi butir itu. Tulis waktu prediksi sebagai kolom tersendiri, dan hitung agregat dengan batas waktu yang eksplisit. Pelajaran ketiga menunjukkan cara menggabungkan tabel berdasarkan waktu agar aturan ini terjaga."),
        tb("Nomor baris yang membawa label", "Kebocoran bisa sangat sepele. Bila berkas diekspor terurut menurut label dan nomor baris ikut menjadi fitur, model dapat membaca label dari nomor baris."),
        CC(X4, "Kode membuat lima ribu butir yang diekspor terurut menurut label, setengah pertama kelas nol dan setengah kedua kelas satu, dengan lima fitur lemah. Hutan acak dievaluasi tanpa nomor baris, dengan nomor baris sebagai fitur, dan dengan nomor baris yang diacak.", "nomor_baris.py"),
        tb("Membaca nomor baris", "Tanpa nomor baris, akurasi sekitar nol koma lima enam tiga. Dengan nomor baris, akurasi sekitar satu koma nol nol nol. Dengan nomor baris yang diacak, kembali sekitar nol koma lima enam lima. Model yang tampak sempurna itu tidak belajar apa pun tentang fitur."),
        tb("Sumber kebocoran serupa", "Pola yang sama muncul pada kolom identitas yang urutannya mengikuti label, nama berkas gambar yang memuat nama kelas, metadata kamera yang berbeda antar kelas, dan kolom tanggal yang berkorelasi dengan label karena pengumpulan data bertahap. Curigai kolom apa pun yang tidak punya hubungan sebab akibat dengan label tetapi tetap membuat model sangat akurat."),
        tb("Kebocoran lewat pelabelan", "Label sendiri dapat bocor ke fitur. Bila label dibuat oleh aturan yang memakai fitur tertentu, model hanya belajar menirukan aturan itu. Contohnya label penipuan yang ditetapkan oleh sistem aturan, lalu model dilatih dengan fitur yang sama dengan aturannya. Skor tinggi, tetapi model tidak menemukan apa pun yang belum diketahui aturan."),
        tb("Kebocoran lewat proses bisnis", "Proses bisnis meninggalkan jejak yang bergantung pada hasil. Pelanggan yang akan ditagih mendapat telepon, pasien yang dicurigai diberi tes tambahan, transaksi yang ditolak memiliki kode galat. Semua jejak itu muncul sesudah keputusan, dan bila masuk ke fitur, model belajar jejak keputusan manusia, bukan pola yang mendasarinya."),
        tb("Memeriksa dengan pemilik data", "Cara paling andal menemukan kebocoran adalah bertanya kepada orang yang mengerti proses datanya. Bawa daftar fitur dan tanyakan kapan tiap nilai dibuat. Pemilik data sering langsung mengenali kolom yang diisi belakangan. Jadwalkan pemeriksaan ini sebelum pelatihan, bukan setelah model gagal."),
        tb("Kebocoran dan hasil yang terlalu jelas", "Kebocoran tidak selalu menghasilkan skor hampir sempurna. Kebocoran lemah menaikkan skor beberapa poin dan mudah terlewat. Karena itu penilaian kewajaran tidak cukup. Bandingkan skor dengan baseline sederhana, dengan hasil penelitian atau pengalaman pada masalah serupa, dan dengan kinerja model setelah fitur mencurigakan dibuang."),
        tb("Dokumentasi fitur", "Catat untuk tiap fitur sumber datanya, waktu pembuatannya, dan jeda dari kejadian yang diprediksi. Dokumentasi ini sering ditulis sebagai katalog fitur. Dengan katalog, kebocoran lebih mudah dicegah karena setiap fitur baru harus lolos tiga pertanyaan di awal pelajaran sebelum dipakai."),
        tb("Kebocoran dan evaluasi di produksi", "Kebocoran baru terlihat jelas setelah model berjalan. Pantau skor produksi dan bandingkan dengan skor validasi. Selisih besar yang muncul sejak awal, bukan perlahan seiring waktu, adalah ciri kebocoran. Selisih yang tumbuh perlahan lebih mungkin pergeseran data."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan kebocorannya dibuat tegas supaya mudah terlihat. Kebocoran nyata biasanya lebih halus, dan pindaian AUC hanya mendeteksi yang kuat. Kebocoran lemah memerlukan pemeriksaan makna fitur satu per satu."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: merayakan skor hampir sempurna; memakai fitur tanpa tahu kapan nilainya dibuat; menghitung agregat dari seluruh riwayat; dan menyertakan nomor baris atau identitas sebagai fitur."),
        tb("Ringkasan pelajaran", "Kebocoran muncul bila model memakai informasi yang tidak ada saat prediksi. Skor hampir sempurna adalah tanda bahaya. AUC satu fitur membantu menemukan fitur bocor. Agregat harus dihitung hanya dari data sebelum waktu prediksi."),
        E("H3-07-1-ex1", "mudah", "Tulis fungsi `korelasi_label(x, y)` yang mengembalikan korelasi Pearson antara `x` dan `y`, dibulatkan tiga desimal. Kembalikan `None` bila ada kurang dari dua butir atau salah satu daftar tidak bervariasi. Impor `math` di dalam fungsi.", ST("korelasi_label", "x, y"), PX("""
assert korelasi_label([1, 2, 3], [2, 4, 6]) == 1.0
assert korelasi_label([1, 2, 3], [1, 0, 1]) == 0.0
assert korelasi_label([1, 1, 1], [1, 2, 3]) is None
assert korelasi_label([1], [1]) is None
"""), "Hitung kovarians dibagi akar hasil kali jumlah kuadrat.", X(A1)),
        E("H3-07-1-ex2", "sedang", "Tulis fungsi `fitur_curiga(daftar_auc, batas)` yang mengembalikan indeks fitur dengan `max(a, 1 - a)` sekurangnya `batas`, dalam urutan naik.", ST("fitur_curiga", "daftar_auc, batas"), PX("""
assert fitur_curiga([0.5, 0.97, 0.03, 0.6], 0.95) == [1, 2]
assert fitur_curiga([], 0.9) == []
assert fitur_curiga([0.9], 0.9) == [0]
"""), "AUC di bawah setengah juga curiga bila dibalik.", X(A2)),
        E("H3-07-1-ex3", "sedang", "Tulis fungsi `waktu_valid(waktu_fitur, waktu_prediksi)` yang mengembalikan daftar boolean, benar bila waktu fitur tidak melebihi waktu prediksi pada posisi yang sama.", ST("waktu_valid", "waktu_fitur, waktu_prediksi"), PX("""
assert waktu_valid([1, 5, 3], [2, 4, 3]) == [True, False, True]
assert waktu_valid([], []) == []
assert waktu_valid([3], [3]) == [True]
"""), "Bandingkan tiap pasangan dengan zip.", X(A3)),
        E("H3-07-1-ex4", "menantang", "Tulis fungsi `rata_sampai(waktu, nilai, t)` yang mengembalikan rata rata `nilai` hanya pada posisi yang `waktu`nya kurang dari `t` secara ketat, dibulatkan tiga desimal, dan `None` bila tidak ada.", ST("rata_sampai", "waktu, nilai, t"), PX("""
assert rata_sampai([1, 2, 3, 4], [10, 20, 30, 40], 3) == 15.0
assert rata_sampai([5], [1], 3) is None
assert rata_sampai([], [], 1) is None
"""), "Saring pasangan dengan waktu kurang dari t.", X(A4)),
    ],
    [
        M("Merayakan skor hampir sempurna.", "Anggap itu tanda bahaya dan periksa kebocoran."),
        M("Menghitung agregat dari seluruh riwayat.", "Hitung hanya dari data sebelum waktu prediksi."),
        M("Menyertakan nomor baris atau identitas sebagai fitur.", "Buang kolom yang tidak punya makna sebab akibat."),
    ],
    [
        Q("Mengapa skor validasi hampir sempurna pada masalah sulit mencurigakan?", ["Sering tanda kebocoran", "Pasti model terbaik", "Data terlalu sedikit", "Label salah"], 0, "Model dengan fitur bocor mencapai sekitar nol koma sembilan sembilan delapan pada riwayat tetapi sekitar nol koma enam tujuh empat saat dipasang.", hint="Bandingkan dua kondisi."),
        Q("Bagaimana pindaian AUC satu fitur membantu?", ["Fitur bocor menonjol jauh dari yang lain", "Semua fitur sama", "AUC selalu setengah", "Menghapus fitur"], 0, "Fitur bocor sekitar nol koma sembilan sembilan tujuh, median sekitar nol koma lima satu dua.", hint="Satu menonjol."),
        Q("Mengapa rata rata dua puluh empat bulan bocor untuk prediksi di bulan dua belas?", ["Memuat bulan sesudah waktu prediksi", "Terlalu kecil", "Terlalu halus", "Selalu benar"], 0, "AUC turun dari sekitar nol koma sembilan lima tujuh ke nol koma lima delapan satu saat dipasang.", hint="Waktu."),
        Q("Apa yang terjadi bila nomor baris menjadi fitur pada berkas terurut menurut label?", ["Model mencapai akurasi sempurna tanpa belajar", "Model gagal", "Akurasi turun", "Tidak ada efek"], 0, "Akurasi satu koma nol nol nol lawan sekitar nol koma lima enam tiga tanpa nomor baris.", hint="Urutan."),
        Q("Apa tiga pertanyaan untuk tiap fitur?", ["Sudah ada saat prediksi, dihitung dari data saat itu, tidak berubah akibat hasil", "Besar, kecil, sedang", "Numerik, kategorik, teks", "Cepat, lambat, mahal"], 0, "Satu jawaban meragukan cukup untuk menyelidiki.", hint="Waktu dan sebab."),
    ],
    [
        "Kebocoran terjadi bila model memakai informasi yang tidak ada saat prediksi.",
        "Skor hampir sempurna pada masalah sulit adalah tanda bahaya.",
        "AUC satu fitur membantu menemukan fitur bocor.",
        "Agregat harus dihitung hanya dari data sebelum waktu prediksi.",
    ],
    [],
)

l2 = lesson(
    "H3-07-2",
    "Kebocoran pra pemrosesan: seleksi fitur, normalisasi, encoding target, dan imputasi",
    35,
    [
        "Menunjukkan bahwa seleksi fitur sebelum validasi silang menghasilkan skor palsu",
        "Mengukur seberapa besar normalisasi di seluruh data berpengaruh",
        "Menunjukkan kebocoran encoding rata rata target",
        "Menunjukkan kebocoran imputasi yang memakai label"
    ],
    [
        tb("Langkah yang belajar dari data", "Kebocoran tidak hanya dari fitur. Setiap langkah pra pemrosesan yang belajar sesuatu dari data, seperti seleksi fitur, normalisasi, imputasi, dan encoding, ikut menjadi bagian dari model. Bila langkah itu dijalankan pada seluruh data sebelum membagi, bagian uji ikut memengaruhi apa yang dipelajari."),
        tb("Aturan umum", "Semua langkah yang menghitung sesuatu dari data harus dipelajari hanya dari bagian latih, lalu diterapkan ke bagian uji. Dalam validasi silang, itu berarti langkah dijalankan ulang di dalam tiap lipatan. Cara termudah adalah merangkai langkah dan model dalam satu pipeline sehingga validasi silang mengurus urutannya."),
        tb("Seleksi fitur", "Kasus paling terkenal adalah memilih fitur terbaik memakai seluruh data dan baru kemudian menjalankan validasi silang. Fitur yang dipilih sudah melihat label bagian uji, sehingga lipatan uji tidak lagi asing."),
        CC(Y1, "Kode memakai seratus butir, lima ribu fitur acak, dan label acak tanpa sinyal. Dua puluh fitur terbaik dipilih dengan uji F, lalu regresi logistik dievaluasi dengan validasi silang lima lipatan. Dua cara dibandingkan: seleksi pada seluruh data sebelum validasi silang, dan seleksi di dalam tiap lipatan lewat pipeline. Hasilnya dirata ratakan sepuluh ulangan.", "seleksi_bocor.py"),
        tb("Membaca seleksi", "Karena label sepenuhnya acak, nilai jujur adalah sekitar nol koma lima. Seleksi sebelum validasi silang melaporkan akurasi sekitar nol koma delapan tujuh dua, hampir sembilan puluh persen untuk data tanpa sinyal sama sekali. Seleksi di dalam lipatan melaporkan sekitar nol koma lima satu empat, sesuai kenyataan."),
        tb("Mengapa ini terjadi", "Dari lima ribu fitur acak, selalu ada dua puluh yang kebetulan berkorelasi dengan label di seluruh seratus butir. Memilihnya memakai semua label menjamin fitur itu juga cocok pada butir yang kemudian menjadi uji. Di dalam lipatan, fitur yang dipilih dari bagian latih tidak membawa informasi tentang bagian uji, sehingga hasilnya jujur."),
        tb("Normalisasi", "Standarisasi memakai rata rata dan simpangan baku. Bila keduanya dihitung dari seluruh data, bagian uji ikut menentukan skala. Efeknya sering kecil, tetapi tidak nol dan bisa jadi besar pada data kecil atau berpencilan."),
        CC(Y2, "Kode memakai dua ratus butir dengan dua puluh fitur berskala berbeda. Regresi logistik dievaluasi dengan validasi silang lima lipatan, dengan normalisasi dihitung pada seluruh data dan dengan normalisasi dihitung di dalam tiap lipatan, rata rata dua puluh ulangan.", "normalisasi_bocor.py"),
        tb("Membaca normalisasi", "Akurasi dengan normalisasi pada seluruh data sekitar nol koma tujuh delapan tujuh tiga, dan di dalam lipatan sekitar nol koma tujuh delapan tujuh tujuh. Selisih rata ratanya sekitar nol koma nol nol nol lima dengan simpangan baku sekitar nol koma nol nol satu lima. Pada contoh ini normalisasi hampir tidak membocorkan apa pun."),
        tb("Tetap lakukan dengan benar", "Hasil kecil itu tidak berarti boleh diabaikan. Pada data yang sedikit atau berpencilan ekstrem, atau pada transformasi yang lebih kuat seperti seleksi atau reduksi dimensi, efeknya bisa jauh lebih besar. Karena menjalankan langkah di dalam pipeline hampir tidak menambah usaha, lakukan selalu, dan jangan bergantung pada dugaan bahwa efeknya kecil."),
        tb("Encoding rata rata target", "Untuk kategori dengan banyak nilai, kita sering mengganti kategori dengan rata rata target pada kategori itu. Bila rata rata dihitung dari seluruh data termasuk butir yang sedang dikodekan, label butir itu sendiri ikut masuk ke fiturnya."),
        CC(Y3, "Kode memakai seribu butir dengan dua ratus kategori berisi lima butir, dan label acak yang tidak bergantung pada kategori. Rata rata target per kategori dipakai sebagai satu satunya fitur untuk hutan acak. Dua cara dibandingkan: rata rata dihitung dari seluruh data, dan dihitung hanya dari lipatan latih.", "encoding_target.py"),
        tb("Membaca encoding", "Dengan rata rata dari seluruh data, akurasi validasi silang sekitar nol koma enam sembilan satu, padahal label sepenuhnya acak dan nilai jujur sekitar nol koma lima. Dengan rata rata hanya dari lipatan latih, akurasi sekitar nol koma lima nol empat. Label tiap butir ikut membentuk nilai fiturnya, dan model dapat membacanya kembali."),
        tb("Pencegahan encoding", "Hitung encoding target hanya dari data latih, atau lebih aman lagi, dari lipatan lain di dalam data latih. Tambahkan penghalusan menuju rata rata global untuk kategori yang jarang. Atau gunakan encoding yang tidak memakai label, seperti frekuensi kategori atau representasi yang dipelajari."),
        tb("Imputasi yang memakai label", "Imputasi nilai hilang dengan rata rata per kelas terlihat masuk akal: nilai yang hilang diisi dengan rata rata kelas butir itu. Tetapi pada saat prediksi, kelasnya tidak diketahui, sehingga cara itu tidak bisa dipakai."),
        CC(Y4, "Kode memakai dua ribu butir dengan satu fitur lemah dan empat puluh persen nilai hilang acak. Imputasi dengan rata rata per kelas dibandingkan dengan rata rata keseluruhan. Akurasi diukur pada validasi silang lima lipatan dan pada data baru yang nilainya juga hilang, rata rata sepuluh ulangan.", "imputasi_label.py"),
        tb("Membaca imputasi", "Imputasi rata rata per kelas memberi akurasi validasi silang sekitar nol koma tujuh dua delapan, tetapi pada data baru hanya sekitar nol koma lima dua sembilan. Imputasi rata rata keseluruhan memberi sekitar nol koma lima tiga dua pada validasi silang dan sekitar nol koma lima tiga pada data baru. Cara pertama memasukkan label ke dalam nilai yang diisi, sehingga model membaca kelas dari nilai isian."),
        tb("Pipeline sebagai kebiasaan", "Biasakan merangkai semua langkah pra pemrosesan dan model dalam satu pipeline lalu mengevaluasinya dengan validasi silang. Pipeline memastikan tiap langkah hanya belajar dari bagian latih tiap lipatan, dan pipeline yang sama dapat disimpan untuk produksi, sehingga pemrosesan saat pelatihan dan saat layanan identik."),
        tb("Reduksi dimensi", "Reduksi dimensi seperti PCA yang dipelajari dari seluruh data membawa informasi tentang bagian uji ke dalam komponennya. Pada reduksi tanpa label, kebocorannya biasanya kecil, tetapi tetap mencampur distribusi uji ke dalam latih. Pada reduksi yang memakai label, seperti analisis diskriminan, kebocorannya sebesar seleksi fitur. Jadikan reduksi bagian dari pipeline."),
        tb("Penyetelan hiperparameter", "Penyetelan hiperparameter dengan validasi silang yang sama dengan evaluasi akhir menghasilkan optimisme, seperti dibahas pada pelajaran tentang pembagian data. Pisahkan lingkar penyetelan dari lingkar evaluasi, atau gunakan set uji terpisah yang tidak disentuh sampai laporan akhir."),
        tb("Pembersihan data", "Pembersihan seperti membuang pencilan atau baris yang dianggap salah juga bisa membocorkan. Bila pencilan ditentukan dari seluruh data termasuk uji, maka butir uji yang sulit hilang dan skor tampak lebih baik. Aturan pembersihan yang berbasis statistik harus dipelajari dari data latih, sedangkan aturan berbasis pengetahuan domain, seperti nilai mustahil, boleh diterapkan pada semua."),
        tb("Ambang dan kalibrasi", "Ambang keputusan dan kalibrasi peluang adalah langkah yang belajar dari data. Bila keduanya dipilih memakai data uji, skor uji menjadi optimistis. Pilih di validasi, kemudian laporkan di uji. Ini sejalan dengan prinsip yang sama: tiap kali sesuatu dipilih memakai sebuah set, set itu tidak boleh dipakai sebagai bukti akhir."),
        tb("Kebocoran dari urutan operasi", "Urutan operasi sering menentukan kebocoran. Menggandakan data sebelum membagi, mengisi nilai hilang sebelum membagi, atau menggabungkan tabel sebelum menentukan waktu prediksi adalah contoh. Tulis urutan langkah di awal proyek, tandai langkah yang belajar dari data, dan pastikan semuanya setelah pembagian."),
        tb("Menguji pipeline", "Pipeline dapat diuji dengan label yang diacak: bila skor validasi silang pada label acak jauh di atas peluang kebetulan, ada kebocoran. Pelajaran berikutnya membahas uji ini lebih rinci beserta cara lain mendeteksi dan mencegah kebocoran."),
        tb("Batas contoh", "Contoh ini terbatas. Data adalah simulasi dengan label acak atau sinyal lemah supaya kebocoran terlihat jelas, dan besar efek pada data nyata bergantung pada kekuatan sinyal serta jumlah kandidat fitur atau kategori. Efek normalisasi di contoh kecil, tetapi itu bukan jaminan untuk data lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih fitur sebelum validasi silang; menghitung statistik normalisasi dari seluruh data; encoding target memakai butir yang sama; dan mengimputasi dengan label."),
        tb("Ringkasan pelajaran", "Langkah yang belajar dari data harus dipelajari dari bagian latih saja. Seleksi fitur dan encoding target paling berbahaya. Imputasi tidak boleh memakai label. Pipeline menjaga urutan itu secara otomatis."),
        E("H3-07-2-ex1", "mudah", "Tulis fungsi `standarisasi_latih(latih, uji)` yang menghitung rata rata dan simpangan baku populasi dari `latih`, lalu mengembalikan pasangan `(latih_z, uji_z)` berisi nilai terstandar dibulatkan tiga desimal. Bila simpangan baku nol, kedua daftar berisi nol. Bila `latih` kosong, kembalikan `([], uji dalam bentuk float)`. Impor `math` di dalam fungsi.", ST("standarisasi_latih", "latih, uji"), PX("""
assert standarisasi_latih([1, 2, 3], [4]) == ([-1.225, 0.0, 1.225], [2.449])
assert standarisasi_latih([2, 2], [5]) == ([0.0, 0.0], [0.0])
assert standarisasi_latih([], [1]) == ([], [1.0])
"""), "Hanya data latih yang menentukan rata rata dan simpangan baku.", X(B1)),
        E("H3-07-2-ex2", "sedang", "Tulis fungsi `pilih_top_k(skor, k)` yang mengembalikan indeks `k` skor dengan nilai mutlak terbesar, diurutkan dari yang terbesar, dengan indeks lebih kecil lebih dulu bila seri. Bila `k` nol atau negatif kembalikan daftar kosong.", ST("pilih_top_k", "skor, k"), PX("""
assert pilih_top_k([0.1, -0.9, 0.5, 0.9], 2) == [1, 3]
assert pilih_top_k([], 3) == []
assert pilih_top_k([1, 2], 0) == []
assert pilih_top_k([0.5, 0.5], 1) == [0]
"""), "Urutkan dengan kunci pasangan nilai mutlak negatif dan indeks.", X(B2)),
        E("H3-07-2-ex3", "sedang", "Tulis fungsi `loo_rata_target(kategori, y)` yang untuk tiap butir mengembalikan rata rata `y` pada butir lain dalam kategori yang sama, dibulatkan tiga desimal. Bila kategori hanya punya satu butir, hasilnya `0.0`.", ST("loo_rata_target", "kategori, y"), PX("""
assert loo_rata_target(['a', 'a', 'b'], [1, 0, 1]) == [0.0, 1.0, 0.0]
assert loo_rata_target([], []) == []
assert loo_rata_target(['a', 'a', 'a'], [1, 1, 0]) == [0.5, 0.5, 1.0]
"""), "Hitung jumlah dan cacah per kategori lebih dulu.", X(B3)),
        E("H3-07-2-ex4", "menantang", "Tulis fungsi `encoding_luar_lipatan(kategori, y, lipatan, prior)` yang untuk tiap butir mengembalikan rata rata `y` pada butir dengan kategori sama dan nomor lipatan berbeda, dibulatkan tiga desimal. Bila tidak ada butir seperti itu, kembalikan `prior`.", ST("encoding_luar_lipatan", "kategori, y, lipatan, prior"), PX("""
assert encoding_luar_lipatan(['a', 'a', 'a', 'b'], [1, 0, 1, 1], [0, 1, 0, 0], 0.5) == [0.0, 1.0, 0.0, 0.5]
assert encoding_luar_lipatan([], [], [], 0.5) == []
assert encoding_luar_lipatan(['a', 'a'], [1, 0], [0, 1], 0.5) == [0.0, 1.0]
"""), "Untuk tiap butir, saring butir lain dengan kategori sama dan lipatan berbeda.", X(B4)),
    ],
    [
        M("Memilih fitur sebelum validasi silang.", "Pakai pipeline agar seleksi dijalankan di dalam tiap lipatan."),
        M("Menghitung encoding target dari butir yang sama.", "Hitung dari lipatan lain atau hanya dari data latih."),
        M("Mengimputasi nilai hilang dengan rata rata per kelas.", "Imputasi dengan statistik yang tidak memakai label."),
    ],
    [
        Q("Mengapa seleksi fitur sebelum validasi silang menghasilkan akurasi palsu?", ["Fitur terpilih sudah melihat label bagian uji", "Fitur terlalu sedikit", "Model berubah", "Data hilang"], 0, "Akurasi sekitar nol koma delapan tujuh dua pada label acak, padahal jujur sekitar nol koma lima satu empat.", hint="Label uji."),
        Q("Seberapa besar efek normalisasi pada seluruh data di contoh?", ["Hampir nol", "Sangat besar", "Negatif besar", "Satu"], 0, "Selisih rata rata sekitar nol koma nol nol nol lima.", hint="Selisih."),
        Q("Mengapa encoding rata rata target dari seluruh data bocor?", ["Label butir ikut membentuk nilai fiturnya", "Kategori hilang", "Data berkurang", "Fitur berubah"], 0, "Akurasi sekitar nol koma enam sembilan satu pada label acak.", hint="Label sendiri."),
        Q("Mengapa imputasi rata rata per kelas tidak bisa dipakai di produksi?", ["Kelas tidak diketahui saat prediksi", "Terlalu lambat", "Terlalu halus", "Menghapus fitur"], 0, "Akurasi pada data baru sekitar nol koma lima dua sembilan.", hint="Label di produksi."),
        Q("Apa manfaat pipeline?", ["Tiap langkah hanya belajar dari bagian latih tiap lipatan", "Model lebih besar", "Data lebih banyak", "Fitur lebih sedikit"], 0, "Pipeline menjaga urutan dan dapat dipakai ulang di produksi.", hint="Urutan."),
    ],
    [
        "Langkah yang belajar dari data harus dipelajari dari bagian latih saja.",
        "Seleksi fitur dan encoding target adalah sumber kebocoran yang besar.",
        "Imputasi tidak boleh memakai label.",
        "Pipeline menjaga urutan pembelajaran dan dapat dipakai di produksi.",
    ],
    [],
)

l3 = lesson(
    "H3-07-3",
    "Mendeteksi dan mencegah kebocoran: hapus fitur, uji permutasi, penggabungan waktu, dan rasio fitur",
    35,
    [
        "Memakai uji hapus fitur teratas untuk mencurigai fitur bocor",
        "Memakai uji permutasi label untuk memeriksa pipeline",
        "Menggabungkan tabel menurut titik waktu dengan benar",
        "Memahami bagaimana rasio fitur terhadap butir memperbesar kebocoran"
    ],
    [
        tb("Mencegah lebih baik", "Pencegahan terbaik adalah disiplin sejak awal: katalog fitur, pipeline, dan pembagian yang meniru produksi. Tetapi kebocoran tetap lolos, jadi kita memerlukan alat deteksi. Pelajaran ini membahas empat: uji hapus fitur teratas, uji permutasi label, penggabungan menurut titik waktu, dan pemahaman kapan kebocoran paling berbahaya."),
        tb("Uji hapus fitur teratas", "Latih model dan hitung kepentingan tiap fitur. Hapus fitur terpenting, latih ulang, dan lihat berapa skor turun. Pada data tanpa kebocoran, kepentingan tersebar dan menghapus satu fitur menurunkan skor sedikit. Pada data dengan fitur bocor, satu fitur memikul hampir seluruh kepentingan dan skor jatuh jauh begitu ia dihapus."),
        CC(Z1, "Kode melatih regresi logistik pada data lima belas fitur dengan dan tanpa fitur bocor. Kepentingan permutasi dihitung pada data uji, porsi kepentingan fitur teratas dicatat, lalu model dilatih ulang tanpa fitur itu. Hasilnya dirata ratakan sepuluh ulangan.", "hapus_teratas.py"),
        tb("Membaca uji hapus", "Tanpa fitur bocor, AUC sekitar nol koma tujuh nol delapan, fitur teratas memikul sekitar dua puluh delapan persen kepentingan, dan setelah dihapus AUC sekitar nol koma enam delapan. Dengan fitur bocor, AUC sekitar nol koma sembilan sembilan delapan, fitur teratas memikul hampir seluruh kepentingan, dan setelah dihapus AUC turun ke sekitar nol koma tujuh satu dua."),
        tb("Menafsirkan uji hapus", "Penurunan skor sekitar tiga poin versus hampir tiga puluh poin membedakan dua keadaan. Satu fitur yang memikul hampir seluruh kepentingan dan hilangnya menjatuhkan skor adalah pola khas kebocoran. Tetapi pola itu juga muncul bila satu fitur memang sangat kuat dan sah, jadi uji ini hanya menunjuk fitur untuk diperiksa, bukan membuktikan kebocoran."),
        tb("Uji permutasi label", "Uji lain memeriksa seluruh pipeline: acak label, jalankan pipeline yang sama dengan validasi silang, dan lihat skornya. Pada pipeline bersih, skor dengan label acak mendekati peluang kebetulan. Bila skornya jauh di atas, ada informasi dari label yang bocor ke fitur atau pemrosesan."),
        CC(Z2, "Kode memakai sembilan puluh butir dengan dua ribu fitur, tiga di antaranya punya sinyal lemah. Dua pipeline dibandingkan: seleksi fitur sebelum validasi silang dan seleksi di dalam lipatan. Tiap pipeline dijalankan pada label asli dan pada dua puluh kali label yang diacak, rata rata lima dataset.", "uji_permutasi.py"),
        tb("Membaca uji permutasi", "Pipeline yang bocor mencapai skor asli sekitar nol koma sembilan, dan dengan label acak masih sekitar nol koma delapan lima sembilan, jauh di atas kebetulan. Pipeline yang benar mencapai sekitar nol koma enam tiga tiga pada label asli dan sekitar nol koma lima nol sembilan pada label acak, dekat peluang kebetulan."),
        tb("Nilai p permutasi", "Uji ini dapat dijadikan angka. Hitung berapa kali skor label acak sekurangnya sama dengan skor asli, tambahkan satu pada pembilang dan penyebut, lalu bagi. Hasilnya nilai p. Nilai p kecil berarti skor asli sulit terjadi kebetulan. Tetapi pipeline bocor menghasilkan skor label acak yang tinggi, sehingga uji permutasi harus memakai pipeline yang sama persis dengan evaluasi asli."),
        tb("Penggabungan menurut titik waktu", "Banyak fitur berasal dari tabel yang diperbarui berkala, seperti saldo, harga, atau status. Menggabungkannya dengan tabel peristiwa memakai kunci saja mengambil nilai terakhir di tabel, yang bisa berasal dari sesudah peristiwa. Cara yang benar menggabungkan nilai terbaru pada atau sebelum waktu peristiwa."),
        CC(Z3, "Kode membuat dua ribu pengguna dengan satu peristiwa tiap pengguna dan saldo yang diperbarui tiap hari. Pada pengguna dengan hasil positif, saldo melonjak setelah peristiwa. Dua penggabungan dibandingkan: mengambil saldo terakhir di tabel, dan penggabungan as of dengan pandas yang mengambil saldo terakhir pada atau sebelum waktu peristiwa.", "gabung_titik_waktu.py"),
        tb("Membaca penggabungan", "Saldo terakhir di tabel memberi AUC sekitar nol koma sembilan sembilan tujuh, hampir sempurna karena lonjakan setelah peristiwa. Penggabungan as of memberi sekitar nol koma empat sembilan tiga, tanpa sinyal, yang jujur: pada contoh ini saldo sebelum peristiwa memang tidak membawa informasi tentang hasil."),
        tb("Kebiasaan penggabungan", "Tuliskan selalu waktu prediksi tiap butir sebagai kolom, dan gabungkan setiap tabel fitur dengan batas waktu. Pustaka seperti pandas menyediakan penggabungan as of untuk ini. Uji kecil yang berguna: ambil satu butir, cetak waktu prediksinya dan waktu tiap fitur yang dipakai, dan pastikan tidak ada yang lebih baru."),
        tb("Rasio fitur terhadap butir", "Semakin banyak fitur dibanding butir, semakin besar peluang ada fitur yang kebetulan cocok dengan label. Karena itu kebocoran dari seleksi fitur paling parah pada data dengan fitur jauh lebih banyak dari butir, seperti genomik atau teks dengan kosakata besar."),
        CC(Z4, "Kode memakai seratus butir dengan label acak dan jumlah fitur dua puluh, seratus, seribu, dan lima ribu. Dua puluh fitur terbaik dipilih, lalu akurasi validasi silang dihitung bila seleksi dilakukan sebelum validasi silang dan bila di dalam lipatan, rata rata sepuluh ulangan.", "rasio_fitur.py"),
        tb("Membaca rasio", "Dengan dua puluh fitur, seluruh fitur terpilih, sehingga kedua cara sama sekitar nol koma empat sembilan empat. Dengan seratus fitur, cara bocor memberi sekitar nol koma tujuh nol delapan dan cara benar sekitar nol koma lima tiga empat. Dengan seribu fitur, sekitar nol koma delapan tiga lima lawan nol koma lima nol dua. Dengan lima ribu fitur, sekitar nol koma delapan tujuh dua lawan nol koma lima satu empat."),
        tb("Arti hasil rasio", "Kebocoran naik cepat ketika fitur melampaui butir, lalu melandai. Pada data seperti itu, hati hati dengan angka validasi silang yang tinggi, selalu pakai pipeline, dan sisihkan set uji murni yang tidak dipakai untuk memilih apa pun. Rasio sebesar sepuluh fitur per butir sudah cukup untuk memalsukan hasil sebesar tiga puluh poin."),
        tb("Urutan pemeriksaan", "Saat skor terlihat terlalu bagus, jangan langsung merayakan. Mulailah dari yang termurah: periksa apakah pembagian meniru produksi, lalu apakah ada satu fitur yang mendominasi, lalu jalankan uji permutasi pada pipeline lengkap. Langkah murah sering cukup menemukan sumbernya. Bila ketiganya bersih tetapi skor produksi tetap jauh lebih rendah, penyebabnya mungkin pergeseran data, bukan kebocoran, dan itu persoalan yang berbeda."),
        tb("Mencatat temuan", "Setiap kebocoran yang ditemukan layak dicatat: fitur apa, bagaimana ia bocor, dan berapa skor turun setelah diperbaiki. Catatan itu menjadi bahan daftar periksa tim berikutnya. Tim yang tidak mencatat akan mengulang kesalahan yang sama pada proyek baru, karena kebocoran jarang terasa mencurigakan pada saat fitur dibuat."),
        tb("Skor turun itu baik", "Setelah menambal kebocoran, skor hampir selalu turun. Itu tanda bahwa pengukuran menjadi jujur, bukan tanda model memburuk. Siapkan pemangku kepentingan untuk hal ini sejak awal, dan jelaskan bahwa angka yang lebih rendah tetapi dapat dipercaya lebih berguna daripada angka tinggi yang runtuh di produksi. Contoh pada pelajaran ini memperlihatkan selisih sebesar itu."),
        tb("Pemisahan tanggung jawab", "Jika memungkinkan, biarkan orang yang tidak membangun model menjaga set uji akhir dan menjalankan evaluasi terakhir. Pemisahan ini mengurangi godaan untuk menyetel apa pun terhadap set uji, sadar maupun tidak, dan memberi pemeriksaan independen terhadap seluruh pipeline."),
        tb("Daftar periksa", "Daftar periksa singkat: pembagian meniru produksi; semua langkah yang belajar dari data berada di pipeline; tiap fitur lolos tiga pertanyaan waktu dan sebab; skor yang terlalu bagus ditelusuri dengan uji hapus fitur dan uji permutasi; dan skor produksi dibandingkan dengan skor validasi sejak minggu pertama."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan kebocoran dibuat besar agar terlihat. Uji hapus fitur dan uji permutasi hanya mendeteksi kebocoran yang cukup kuat, dan tidak menggantikan pemeriksaan makna fitur bersama pemilik data."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menganggap fitur terpenting yang kuat pasti sah; menjalankan uji permutasi pada pipeline yang berbeda dari evaluasi asli; menggabungkan tabel tanpa batas waktu; dan mengabaikan rasio fitur terhadap butir."),
        tb("Ringkasan pelajaran", "Uji hapus fitur teratas menunjuk fitur yang mencurigakan. Uji permutasi label memeriksa seluruh pipeline. Penggabungan as of mencegah kebocoran waktu. Kebocoran seleksi fitur naik cepat dengan rasio fitur terhadap butir."),
        E("H3-07-3-ex1", "mudah", "Tulis fungsi `curiga_bocor(skor_perm, kebetulan, toleransi)` yang mengembalikan `True` bila rata rata `skor_perm` lebih besar dari `kebetulan + toleransi`. Daftar kosong menghasilkan `False`.", ST("curiga_bocor", "skor_perm, kebetulan, toleransi"), PX("""
assert curiga_bocor([0.8, 0.9], 0.5, 0.1) is True
assert curiga_bocor([0.5, 0.55], 0.5, 0.1) is False
assert curiga_bocor([], 0.5, 0.1) is False
"""), "Bandingkan rata rata dengan ambang.", X(C1)),
        E("H3-07-3-ex2", "sedang", "Tulis fungsi `gabung_titik_waktu(waktu_baris, waktu_fitur, nilai_fitur)` yang untuk tiap waktu baris mengembalikan nilai fitur dengan waktu terbesar yang tidak melebihi waktu baris, atau `None` bila belum ada. Daftar fitur belum tentu terurut.", ST("gabung_titik_waktu", "waktu_baris, waktu_fitur, nilai_fitur"), PX("""
assert gabung_titik_waktu([5, 1, 10], [0, 4, 9], [10, 20, 30]) == [20, 10, 30]
assert gabung_titik_waktu([1], [], []) == [None]
assert gabung_titik_waktu([4], [4], [7]) == [7]
"""), "Urutkan pasangan waktu dan nilai lebih dulu.", X(C2)),
        E("H3-07-3-ex3", "sedang", "Tulis fungsi `rasio_p_n(p, n)` yang mengembalikan `p / n` dibulatkan tiga desimal, dan `None` bila `n` tidak positif.", ST("rasio_p_n", "p, n"), PX("""
assert rasio_p_n(5000, 100) == 50.0
assert rasio_p_n(10, 0) is None
assert rasio_p_n(20, 100) == 0.2
"""), "Periksa n sebelum membagi.", X(C3)),
        E("H3-07-3-ex4", "menantang", "Tulis fungsi `nilai_p_permutasi(skor_asli, skor_perm)` yang mengembalikan `(1 + jumlah skor_perm yang sekurangnya skor_asli) / (1 + len(skor_perm))` dibulatkan tiga desimal.", ST("nilai_p_permutasi", "skor_asli, skor_perm"), PX("""
assert nilai_p_permutasi(0.9, [0.5, 0.6, 0.95]) == 0.5
assert nilai_p_permutasi(0.9, []) == 1.0
assert nilai_p_permutasi(0.9, [0.1] * 19) == 0.05
"""), "Tambahkan satu pada pembilang dan penyebut.", X(C4)),
    ],
    [
        M("Menganggap fitur terpenting yang kuat pasti sah.", "Periksa makna dan waktu pembuatan fitur bersama pemilik data."),
        M("Menjalankan uji permutasi pada pipeline yang berbeda dari evaluasi asli.", "Pakai pipeline yang sama persis."),
        M("Menggabungkan tabel tanpa batas waktu.", "Gunakan penggabungan as of dengan batas waktu prediksi."),
    ],
    [
        Q("Apa pola khas kebocoran pada uji hapus fitur teratas?", ["Satu fitur memikul hampir seluruh kepentingan dan skor jatuh saat dihapus", "Semua fitur setara", "Skor naik", "Tidak ada perubahan"], 0, "Dengan fitur bocor AUC turun dari sekitar nol koma sembilan sembilan delapan ke sekitar nol koma tujuh satu dua.", hint="Satu fitur."),
        Q("Berapa skor yang diharapkan pada label acak untuk pipeline bersih?", ["Mendekati peluang kebetulan", "Mendekati satu", "Nol", "Selalu enam puluh persen"], 0, "Pipeline benar menghasilkan sekitar nol koma lima nol sembilan pada label acak.", hint="Kebetulan."),
        Q("Mengapa penggabungan dengan saldo terakhir di tabel menghasilkan AUC hampir sempurna?", ["Saldo sesudah peristiwa ikut tergabung", "Saldo kosong", "Model kuat", "Label berubah"], 0, "As of memberi AUC sekitar nol koma empat sembilan tiga.", hint="Waktu."),
        Q("Kapan kebocoran seleksi fitur paling parah?", ["Saat fitur jauh lebih banyak daripada butir", "Saat butir banyak", "Saat fitur sedikit", "Saat label seimbang"], 0, "Dengan lima ribu fitur akurasi palsu sekitar nol koma delapan tujuh dua.", hint="Rasio."),
        Q("Apa kelemahan uji hapus fitur teratas?", ["Fitur kuat yang sah juga menunjukkan pola yang sama", "Terlalu mahal", "Tidak bisa dihitung", "Menghapus label"], 0, "Uji ini menunjuk fitur untuk diperiksa, bukan membuktikan kebocoran.", hint="Sah atau bocor."),
    ],
    [
        "Uji hapus fitur teratas menunjuk fitur yang perlu diperiksa.",
        "Uji permutasi label memeriksa seluruh pipeline.",
        "Penggabungan as of mencegah kebocoran waktu.",
        "Kebocoran seleksi fitur naik cepat saat fitur jauh melebihi butir.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 7, "Kebocoran data", 105, [
    "Mengenali kebocoran target, waktu, dan identitas pada fitur",
    "Mencegah kebocoran dari seleksi fitur, normalisasi, encoding, dan imputasi",
    "Mendeteksi kebocoran dengan uji hapus fitur dan uji permutasi serta menggabungkan data menurut waktu"
], [l1, l2, l3], video, REF)
