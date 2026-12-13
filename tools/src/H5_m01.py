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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, f1_score, roc_auc_score\nprint("sepuluh ribu butir latih dan uji dengan sekitar empat persen positif, tiga pembanding sederhana lawan regresi logistik pada data uji, rata rata sepuluh ulangan")\nprint("pembanding | akurasi | F1 | AUC")\nnama = ["selalu kelas mayoritas", "acak seragam", "acak menurut proporsi latih", "regresi logistik"]\nres = {n: [] for n in nama}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 5))\n        y = (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.0, 0.8, 0.5, 0.0, 0.0]) - 4)))).astype(int)\n        return X, y\n    X, y = buat(10000)\n    Xt, yt = buat(10000)\n    p = y.mean()\n    pr = {"selalu kelas mayoritas": np.zeros(len(yt), int),\n          "acak seragam": r.integers(0, 2, len(yt)),\n          "acak menurut proporsi latih": (r.random(len(yt)) < p).astype(int)}\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    sk = {"selalu kelas mayoritas": r.random(len(yt)), "acak seragam": r.random(len(yt)), "acak menurut proporsi latih": r.random(len(yt)), "regresi logistik": m.predict_proba(Xt)[:, 1]}\n    pr["regresi logistik"] = m.predict(Xt)\n    for n in nama:\n        res[n].append((accuracy_score(yt, pr[n]), f1_score(yt, pr[n], zero_division=0), roc_auc_score(yt, sk[n])))\nprint("proporsi positif rata rata", round(float(yt.mean()), 3))\nfor n in nama:\n    print(n, *[round(float(v), 3) for v in np.mean(res[n], axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("lima fitur, satu fitur dominan dan empat lemah, aturan satu fitur dengan ambang median lawan regresi logistik lawan hutan acak, AUC uji, rata rata sepuluh ulangan, tiga ukuran data latih")\nprint("jumlah butir latih | aturan satu fitur | regresi logistik | hutan acak")\nfor n in (100, 500, 3000):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 5))\n            y = (r.random(m) < 1 / (1 + np.exp(-(2.0 * X[:, 0] + 0.4 * X[:, 1] + 0.3 * X[:, 2] + 0.2 * X[:, 3] + 0.2 * X[:, 4])))).astype(int)\n            return X, y\n        X, y = buat(n)\n        Xt, yt = buat(4000)\n        a = roc_auc_score(yt, Xt[:, 0])\n        b = roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1])\n        c = roc_auc_score(yt, RandomForestClassifier(40, min_samples_leaf=5, random_state=s, n_jobs=1).fit(X, y).predict_proba(Xt)[:, 1])\n        res.append((a, b, c))\n    print(n, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LinearRegression\nprint("deret harian dengan tren dan pola mingguan, lima pembanding untuk ramalan satu hari ke depan pada tiga ratus hari uji, RMSE dan MAE, rata rata sepuluh ulangan")\nprint("pembanding | RMSE | MAE")\nnama = ["rata rata latih", "median latih", "nilai kemarin", "nilai tujuh hari lalu", "regresi linear pada tujuh hari terakhir"]\nres = {n: [] for n in nama}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    t = np.arange(1000)\n    y = 50 + 0.02 * t + 8 * np.sin(2 * np.pi * t / 7) + r.normal(0, 2, 1000)\n    lat = 700\n    idx = np.arange(lat, 1000)\n    lag = np.column_stack([y[idx - k] for k in range(1, 8)])\n    lag_lat = np.column_stack([y[np.arange(7, lat) - k] for k in range(1, 8)])\n    reg = LinearRegression().fit(lag_lat, y[7:lat])\n    pred = {"rata rata latih": np.full(300, y[:lat].mean()), "median latih": np.full(300, np.median(y[:lat])), "nilai kemarin": y[idx - 1], "nilai tujuh hari lalu": y[idx - 7], "regresi linear pada tujuh hari terakhir": reg.predict(lag)}\n    for n in nama:\n        e = y[idx] - pred[n]\n        res[n].append((np.sqrt(np.mean(e ** 2)), np.mean(np.abs(e))))\nfor n in nama:\n    print(n, *[round(float(v), 2) for v in np.mean(res[n], axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nprint("label dibalik secara acak dengan peluang tertentu, akurasi pengamat sempurna yang tahu probabilitas sebenarnya lawan akurasi regresi logistik pada label berderau, rata rata sepuluh ulangan")\nprint("peluang label dibalik | akurasi pengamat sempurna | akurasi regresi logistik")\nfor flip in (0.0, 0.1, 0.2, 0.3):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            X = r.normal(0, 1, (n, 3))\n            z = X @ np.array([3.0, 2.0, 1.0])\n            y = (z > 0).astype(int)\n            yb = np.where(r.random(n) < flip, 1 - y, y)\n            return X, y, yb\n        X, y, yb = buat(3000)\n        Xt, yt, ytb = buat(5000)\n        m = LogisticRegression(max_iter=1000).fit(X, yb)\n        res.append(((yt == ytb).mean(), (m.predict(Xt) == ytb).mean()))\n    print(flip, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("hubungan sebenarnya hampir linear dengan sedikit lengkung, regresi logistik lawan hutan acak menurut ukuran data latih, AUC uji, rata rata sepuluh ulangan")\nprint("jumlah butir latih | regresi logistik | hutan acak | selisih hutan dikurangi logistik")\nfor n in (30, 100, 300, 1000, 4000):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 6))\n            z = X @ np.array([1.0, 0.8, 0.6, 0.4, 0.0, 0.0]) + 0.3 * X[:, 0] * X[:, 1]\n            return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(n)\n        Xt, yt = buat(4000)\n        a = roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1])\n        b = roc_auc_score(yt, RandomForestClassifier(40, min_samples_leaf=3, random_state=s, n_jobs=1).fit(X, y).predict_proba(Xt)[:, 1])\n        res.append((a, b, b - a))\n    print(n, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("selisih nyata antara model dan aturan satu fitur adalah kecil, berapa sering model tampak menang pada data uji berukuran berbeda, dua ratus ulangan")\nprint("ukuran data uji | selisih AUC rata rata | porsi ulangan model tampak menang | porsi ulangan model tampak menang dengan selisih lebih dari nol koma nol dua")\nr0 = np.random.default_rng(0)\nw = np.array([1.2, 0.5, 0.3])\ndef buat(r, m):\n    X = r.normal(0, 1, (m, 3))\n    return X, (r.random(m) < 1 / (1 + np.exp(-(X @ w)))).astype(int)\nX, y = buat(r0, 2000)\nmod = LogisticRegression(max_iter=1000).fit(X, y)\nfor n in (100, 400, 2000, 10000):\n    d = []\n    for s in range(200):\n        r = np.random.default_rng(1000 + s)\n        Xt, yt = buat(r, n)\n        d.append(roc_auc_score(yt, mod.predict_proba(Xt)[:, 1]) - roc_auc_score(yt, Xt[:, 0]))\n    d = np.array(d)\n    print(n, round(float(d.mean()), 4), round(float((d > 0).mean()), 3), round(float((d > 0.02).mean()), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("rekomendasi sintetis, sepuluh ribu pengguna dan seratus barang, setiap pengguna punya selera tersembunyi dari lima kelompok, tiga pembanding: barang terpopuler, barang yang paling sering mengikuti barang terakhir, dan gabungan barang yang pernah dibeli, hit rate tiga teratas pada barang yang dibeli berikutnya")\nr = np.random.default_rng(0)\nK, N, U = 5, 100, 10000\npref = r.dirichlet(np.ones(N) * 0.15, K)\npop = np.ones(N) / N\ng = r.integers(0, K, U)\nmix = 0.7 * pref[g] + 0.3 * pop\nhist = np.zeros((U, 3), int)\nnxt = np.zeros(U, int)\ncum = mix.cumsum(1)\nfor j in range(3):\n    hist[:, j] = (r.random(U)[:, None] > cum).sum(1).clip(0, N - 1)\nnxt = (r.random(U)[:, None] > cum).sum(1).clip(0, N - 1)\ntr = np.arange(U) < 6000\nte = ~tr\ntop_pop = np.argsort(-np.bincount(hist[tr].ravel(), minlength=N) - np.bincount(nxt[tr], minlength=N))[:3]\nhit_pop = np.isin(nxt[te], top_pop).mean()\nM = np.zeros((N, N))\nfor a, b in zip(hist[tr][:, 2], nxt[tr]):\n    M[a, b] += 1\ntop_last = np.argsort(-M, axis=1)[:, :3]\nhit_last = np.mean([nxt[i] in top_last[hist[i, 2]] for i in np.where(te)[0]])\ncnt = np.zeros((N, N))\nfor i in np.where(tr)[0]:\n    for a in set(hist[i]):\n        cnt[a, nxt[i]] += 1\nsk = np.array([cnt[list(set(hist[i]))].sum(0) for i in np.where(te)[0]])\nhit_any = np.mean([nxt[i] in np.argsort(-sk[k])[:3] for k, i in enumerate(np.where(te)[0])])\nprint("tiga barang terpopuler", round(float(hit_pop), 3))\nprint("tiga barang paling sering mengikuti barang terakhir", round(float(hit_last), 3))\nprint("tiga barang menurut gabungan barang yang pernah dibeli", round(float(hit_any), 3))\nprint("acak", round(3 / N, 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import average_precision_score, roc_auc_score\nprint("PR AUC pembanding acak sama dengan proporsi positif, jadi tidak sebanding antar data, regresi logistik pada tiga proporsi positif dengan kemampuan pembeda yang sama, rata rata sepuluh ulangan")\nprint("proporsi positif | AUC | PR AUC regresi logistik | PR AUC acak")\nfor b in (-5.0, -2.5, 0.0):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            X = r.normal(0, 1, (n, 3))\n            z = 1.5 * X[:, 0] + 1.0 * X[:, 1] + 0.5 * X[:, 2] + b\n            return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(20000)\n        Xt, yt = buat(20000)\n        p = LogisticRegression(max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1]\n        res.append((yt.mean(), roc_auc_score(yt, p), average_precision_score(yt, p), average_precision_score(yt, r.random(len(yt)))))\n    print(*[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("tiga langkah perbaikan pada baseline regresi logistik default, mengatur C, menambah fitur interaksi, mengumpulkan data empat kali lebih banyak, AUC uji, rata rata sepuluh ulangan")\nprint("langkah | AUC uji")\nres = {"baseline default": [], "mengatur C dengan validasi": [], "menambah fitur interaksi": [], "data empat kali lebih banyak": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X @ np.array([1.0, 0.8, 0.5, 0.3, 0.0, 0.0]) + 0.8 * X[:, 0] * X[:, 1]\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(400)\n    Xv, yv = buat(2000)\n    Xt, yt = buat(5000)\n    def inter(A):\n        return np.column_stack([A, A[:, 0] * A[:, 1]])\n    res["baseline default"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1]))\n    best = max((roc_auc_score(yv, LogisticRegression(C=c, max_iter=1000).fit(X, y).predict_proba(Xv)[:, 1]), c) for c in (0.01, 0.1, 1, 10, 100))[1]\n    res["mengatur C dengan validasi"].append(roc_auc_score(yt, LogisticRegression(C=best, max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1]))\n    res["menambah fitur interaksi"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(inter(X), y).predict_proba(inter(Xt))[:, 1]))\n    X4, y4 = buat(1600)\n    res["data empat kali lebih banyak"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X4, y4).predict_proba(Xt)[:, 1]))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import log_loss\nprint("log loss pembanding yang selalu memprediksi proporsi latih lawan regresi logistik, skor kemampuan satu dikurangi rasio log loss, untuk tiga proporsi positif dan kemampuan pembeda sama, rata rata sepuluh ulangan")\nprint("proporsi positif | log loss pembanding | log loss model | skor kemampuan")\nfor b in (-5.0, -2.5, 0.0):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            X = r.normal(0, 1, (n, 3))\n            z = 1.5 * X[:, 0] + 1.0 * X[:, 1] + 0.5 * X[:, 2] + b\n            return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(20000)\n        Xt, yt = buat(20000)\n        pb = np.full(len(yt), y.mean())\n        lb = log_loss(yt, pb)\n        lm = log_loss(yt, LogisticRegression(max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1])\n        res.append((yt.mean(), lb, lm, 1 - lm / lb))\n    print(*[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LinearRegression\nprint("harga dengan efek kelompok besar, tiga pembanding: rata rata global, rata rata per kelompok, dan regresi linear dengan kelompok sebagai variabel, RMSE uji pada sepuluh kelompok umum dan sepuluh kelompok langka, rata rata sepuluh ulangan")\nprint("pembanding | RMSE kelompok umum | RMSE kelompok langka")\nres = {n: [] for n in ("rata rata global", "rata rata per kelompok", "regresi linear dengan kelompok")}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    G = 20\n    efek = r.normal(0, 10, G)\n    peluang = np.r_[np.full(10, 0.09), np.full(10, 0.01)]\n    def buat(n):\n        g = r.choice(G, n, p=peluang)\n        x = r.normal(0, 1, n)\n        y = 100 + efek[g] + 3 * x + r.normal(0, 3, n)\n        return g, x, y\n    g, x, y = buat(1500)\n    gt, xt, yt = buat(5000)\n    mg = {k: y[g == k].mean() for k in set(g)}\n    glob = y.mean()\n    pg = np.array([mg.get(k, glob) for k in gt])\n    D = lambda a: np.eye(G)[a]\n    lr = LinearRegression().fit(np.column_stack([D(g), x]), y)\n    pl = lr.predict(np.column_stack([D(gt), xt]))\n    umum = gt < 10\n    for n, p in (("rata rata global", np.full(len(yt), glob)), ("rata rata per kelompok", pg), ("regresi linear dengan kelompok", pl)):\n        e = yt - p\n        res[n].append((np.sqrt(np.mean(e[umum] ** 2)), np.sqrt(np.mean(e[~umum] ** 2))))\nfor n, v in res.items():\n    print(n, *[round(float(a), 2) for a in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("k model tanpa kemampuan sebenarnya dibandingkan pada data uji yang sama, yang terbaik dilaporkan, lalu dinilai ulang pada data segar, rata rata enam puluh ulangan")\nprint("jumlah model dibandingkan | AUC terbaik pada data uji | AUC model itu pada data segar")\nfor k in (1, 5, 20, 100):\n    a, b = [], []\n    for s in range(60):\n        r = np.random.default_rng(s)\n        y = r.integers(0, 2, 400)\n        yf = r.integers(0, 2, 4000)\n        sk = r.random((k, 400))\n        v = [roc_auc_score(y, sk[i]) for i in range(k)]\n        i = int(np.argmax(v))\n        a.append(v[i])\n        b.append(roc_auc_score(yf, r.random(4000)))\n    print(k, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'

A1 = """
def akurasi_mayoritas(y):
    if not y:
        return None
    return round(max(y.count(k) for k in set(y)) / len(y), 3)
"""
A2 = """
def f1_skor(y, p):
    tp = sum(1 for a, b in zip(y, p) if a == 1 and b == 1)
    fp = sum(1 for a, b in zip(y, p) if a == 0 and b == 1)
    fn = sum(1 for a, b in zip(y, p) if a == 1 and b == 0)
    if 2 * tp + fp + fn == 0:
        return 0.0
    return round(2 * tp / (2 * tp + fp + fn), 3)
"""
A3 = """
def skor_kemampuan(ll_model, ll_dasar):
    if ll_dasar == 0:
        return None
    return round(1 - ll_model / ll_dasar, 3)
"""
A4 = """
def log_loss_prior(p):
    import math
    if p <= 0 or p >= 1:
        return 0.0
    return round(-(p * math.log(p) + (1 - p) * math.log(1 - p)), 3)
"""
B1 = """
def rmse(y, p):
    if not y:
        return None
    return round((sum((a - b) ** 2 for a, b in zip(y, p)) / len(y)) ** 0.5, 3)
"""
B2 = """
def naif_terakhir(seri, h=1):
    return [seri[t - h] for t in range(h, len(seri))]
"""
B3 = """
def mae_relatif(mae_model, mae_dasar):
    if mae_dasar == 0:
        return None
    return round(mae_model / mae_dasar, 3)
"""
B4 = """
def naif_musiman(seri, periode):
    if periode <= 0:
        return []
    return [seri[t - periode] for t in range(periode, len(seri))]
"""
C1 = """
def prevalensi_ap(y):
    if not y:
        return None
    return round(sum(1 for v in y if v == 1) / len(y), 3)
"""
C2 = """
def indeks_terbaik(skor):
    if not skor:
        return None
    return skor.index(max(skor))
"""
C3 = """
def optimisme(skor_pilih, skor_baru):
    if not skor_pilih or not skor_baru:
        return None
    return round(sum(skor_pilih) / len(skor_pilih) - sum(skor_baru) / len(skor_baru), 3)
"""
C4 = """
def baseline_segmen(seg_latih, y_latih, seg_uji, default):
    jml, n = {}, {}
    for s, v in zip(seg_latih, y_latih):
        jml[s] = jml.get(s, 0.0) + v
        n[s] = n.get(s, 0) + 1
    return [round(jml[s] / n[s], 3) if s in n else default for s in seg_uji]
"""

l1 = lesson(
    "H5-01-1",
    "Mengapa baseline: pembanding acak, aturan sederhana, deret waktu, dan batas label berderau",
    35,
    [
        "Menjelaskan fungsi baseline dalam pengembangan model",
        "Membangun baseline acak, mayoritas, dan aturan satu fitur untuk klasifikasi",
        "Membangun baseline naif untuk deret waktu",
        "Memperkirakan batas atas kualitas dari derau pada label"
    ],
    [
        tb("Model pertama bukan model terbaik", "Godaan terbesar saat memulai proyek adalah langsung memakai model yang paling canggih. Padahal angka sebuah model tidak bermakna tanpa pembanding. Akurasi sembilan puluh persen bisa luar biasa pada satu masalah dan memalukan pada masalah lain. Baseline adalah pembanding sederhana yang memberi skala pada angka itu."),
        tb("Apa yang diberikan baseline", "Baseline memberi tiga hal. Pertama, batas bawah yang harus dilampaui agar model layak dipakai. Kedua, pemeriksaan kewarasan untuk seluruh jalur data dan metrik, karena baseline yang konyol menguji apakah evaluasi bekerja. Ketiga, ukuran biaya: bila aturan sederhana sudah hampir sama baik, model rumit perlu alasan kuat untuk ada."),
        tb("Jenis baseline", "Jenis yang umum: tebakan acak, kelas mayoritas atau nilai rata rata, aturan buatan tangan, model linear sederhana, solusi yang sudah berjalan di perusahaan, dan kinerja manusia. Urutannya dari yang paling murah ke yang paling mahal. Pilih yang paling relevan dengan keputusan yang akan diambil, bukan yang paling mudah dikalahkan."),
        tb("Baseline pada data tidak seimbang", "Pada data dengan kelas langka, baseline mayoritas sangat sulit dikalahkan menurut akurasi. Metrik lain memperlihatkan perbedaan nyata. Karena itu baseline harus dilaporkan pada metrik yang sama dengan model, dan metrik harus sesuai dengan masalah."),
        CC(X1, "Kode membuat data dengan sekitar empat persen kelas positif. Tiga baseline sederhana, yaitu selalu kelas mayoritas, acak seragam, dan acak menurut proporsi latih, dibandingkan dengan regresi logistik pada data uji. Akurasi, skor F satu, dan AUC dilaporkan, rata rata sepuluh ulangan.", "baseline_acak.py"),
        tb("Membaca baseline acak", "Selalu menebak kelas mayoritas memberi akurasi sekitar nol koma sembilan enam satu dan F1 nol. Regresi logistik memberi akurasi sekitar nol koma sembilan enam dua, praktis sama, dan F1 sekitar nol koma nol lima delapan. Tebakan acak seragam memberi akurasi sekitar nol koma lima dan acak menurut proporsi sekitar nol koma sembilan dua enam."),
        tb("Metrik yang membedakan", "Akurasi hampir tidak memisahkan model dari tebakan mayoritas. AUC memisahkannya jelas: sekitar nol koma delapan satu enam untuk regresi logistik lawan sekitar nol koma empat sembilan sampai nol koma lima untuk semua tebakan. F1 pada ambang bawaan juga rendah, sekitar nol koma nol lima delapan, mungkin karena model jarang memberi skor di atas setengah pada kelas yang langka, meskipun hal itu tidak diperiksa di sini. Itu bukan tanda model rusak, melainkan kemungkinan ambang yang belum disesuaikan."),
        tb("Baseline aturan sederhana", "Aturan buatan tangan sering mengejutkan. Satu fitur dengan ambang atau urutan sudah cukup kuat pada banyak masalah, dan jauh lebih mudah dirawat. Bila model kompleks hanya sedikit lebih baik dari aturan itu, selisihnya harus dibandingkan dengan biaya pelatihan, pemantauan, dan penjelasan."),
        CC(X2, "Kode membuat lima fitur dengan satu fitur dominan. Skor satu fitur dominan dipakai langsung sebagai baseline dan dibandingkan dengan regresi logistik dan hutan acak pada ukuran data latih seratus, lima ratus, dan tiga ribu. AUC uji dihitung pada empat ribu butir, rata rata sepuluh ulangan.", "aturan_satu_fitur.py"),
        tb("Membaca aturan satu fitur", "Skor satu fitur memberi AUC sekitar nol koma delapan lima satu sampai nol koma delapan lima dua pada semua ukuran data. Regresi logistik sekitar nol koma delapan lima lima, nol koma delapan enam lima, dan nol koma delapan enam delapan. Hutan acak sekitar nol koma delapan satu delapan, nol koma delapan empat tiga, dan nol koma delapan lima tiga."),
        tb("Arti hasil aturan", "Pada seratus butir latih hutan acak malah kalah dari aturan satu fitur, dan pada tiga ribu butir baru menyamainya. Regresi logistik unggul tipis, dari sekitar nol koma nol nol empat sampai nol koma nol satu tujuh AUC. Bagi proyek nyata, selisih sekecil itu mungkin tidak sebanding dengan kerumitan, dan baseline membuat kita bisa mengatakannya dengan angka, bukan perasaan."),
        tb("Baseline untuk deret waktu", "Pada ramalan deret waktu, baseline klasik adalah nilai terakhir dan nilai pada periode musiman sebelumnya. Rata rata keseluruhan hampir selalu terlalu lemah karena mengabaikan tren dan musim. Baseline naif musiman sangat kuat pada data dengan pola mingguan atau tahunan yang jelas."),
        CC(X3, "Kode membuat deret harian dengan tren pelan, pola mingguan, dan derau. Lima pembanding untuk ramalan satu hari ke depan dibandingkan pada tiga ratus hari uji: rata rata latih, median latih, nilai kemarin, nilai tujuh hari lalu, dan regresi linear pada tujuh hari terakhir. RMSE dan MAE dilaporkan, rata rata sepuluh ulangan.", "baseline_deret.py"),
        tb("Membaca baseline deret", "Rata rata dan median latih memberi RMSE sekitar sebelas koma tujuh sembilan, jauh dari yang lain karena tren naik terus. Nilai kemarin sekitar lima koma enam sembilan, nilai tujuh hari lalu sekitar dua koma delapan dua, dan regresi linear sekitar dua koma empat nol. MAE mengikuti urutan yang sama, dari sekitar sepuluh koma satu dua sampai satu koma sembilan dua."),
        tb("Arti hasil deret", "Baseline musiman memotong galat sekitar separuh dibanding nilai kemarin, sebab polanya mingguan. Model yang hanya dibandingkan dengan nilai kemarin akan tampak jauh lebih baik daripada seharusnya. Pilih baseline yang memanfaatkan struktur data yang diketahui, karena itulah pembanding yang pantas dikalahkan."),
        tb("Baseline probabilistik", "Bila yang dinilai adalah probabilitas, baseline yang wajar adalah selalu memprediksi proporsi positif dari data latih. Log loss baseline itu sama dengan entropi proporsi tersebut. Selisih relatif terhadap angka ini dapat dilaporkan sebagai skor kemampuan, yaitu satu dikurangi rasio log loss model terhadap log loss baseline."),
        tb("Batas atas dari derau label", "Selain batas bawah ada batas atas. Bila label berderau, misalnya manusia berbeda pendapat atau sensor salah catat, tidak ada model yang bisa melebihi kualitas yang diizinkan derau itu. Mengetahui batas ini mencegah kita mengejar perbaikan yang mustahil."),
        CC(X4, "Kode membuat label yang ditentukan penuh oleh tiga fitur, lalu membalik label secara acak dengan peluang nol, sepuluh, dua puluh, dan tiga puluh persen. Akurasi pengamat sempurna yang mengetahui label sebelum dibalik dibandingkan dengan akurasi regresi logistik yang dilatih pada label berderau, keduanya dinilai pada label berderau, rata rata sepuluh ulangan.", "batas_derau.py"),
        tb("Membaca batas derau", "Tanpa derau pengamat sempurna mencapai satu koma nol dan regresi logistik sekitar nol koma sembilan sembilan tujuh. Dengan sepuluh persen derau batasnya sekitar nol koma delapan sembilan sembilan dan model sekitar nol koma delapan sembilan nol. Dengan dua puluh persen sekitar nol koma tujuh sembilan delapan lawan nol koma tujuh delapan delapan, dan dengan tiga puluh persen sekitar nol koma tujuh nol nol lawan nol koma enam delapan delapan."),
        tb("Arti batas derau", "Pada semua tingkat derau model tertinggal dari batas sekitar nol koma nol nol tiga sampai nol koma nol satu dua. Pada tiga puluh persen derau, akurasi tujuh puluh persen adalah yang terbaik yang mungkin, bukan tanda model buruk. Pada praktik nyata kita tidak tahu tingkat deraunya, tetapi perkiraan kasar dari perbedaan antar penilai manusia sering tersedia dan cukup berguna."),
        tb("Kinerja manusia sebagai baseline", "Pada tugas yang dilakukan manusia, kinerja manusia adalah baseline alami. Ukurlah beberapa penilai dan laporkan kesepakatan di antara mereka. Model yang melampaui satu penilai tidak selalu melampaui konsensus penilai, jadi sebutkan mana yang dimaksud."),
        tb("Urutan kerja yang disarankan", "Mulailah dengan baseline yang paling murah dan naikkan satu tingkat tiap kali. Tuliskan angka tiap baseline pada metrik yang sama dalam satu tabel, dengan ukuran data uji dan cara memisahkan data yang sama. Tabel ini menjadi acuan yang dibawa sepanjang proyek, sehingga setiap model baru dibandingkan dengan seluruh baris, bukan hanya dengan model terakhir. Bila ada baris yang tidak dapat dikalahkan oleh model rumit, itu informasi penting yang layak disampaikan kepada tim."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk hubungan yang saya tetapkan, dan angka adalah rata rata sepuluh ulangan dengan benih tetap. Aturan satu fitur kuat di sini karena saya membuat satu fitur dominan. Pada data nyata dominasi seperti itu tidak selalu ada, dan baseline musiman hanya kuat bila polanya benar benar musiman."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menilai model dengan akurasi pada data tidak seimbang tanpa membandingkan tebakan mayoritas, membandingkan dengan baseline yang terlalu lemah, mengabaikan struktur musiman, dan mengejar kualitas yang melampaui batas derau label."),
        tb("Ringkasan pelajaran", "Baseline memberi skala pada angka model, memeriksa jalur evaluasi, dan mengukur manfaat kerumitan. Pilih baseline yang relevan dan cukup kuat. Pada data tidak seimbang akurasi menyesatkan. Derau label menetapkan batas atas."),
        E("H5-01-1-ex1", "mudah", "Tulis fungsi `akurasi_mayoritas(y)` yang mengembalikan akurasi bila selalu menebak kelas paling sering pada daftar `y`, dibulatkan tiga desimal. Kembalikan `None` bila daftar kosong.", ST("akurasi_mayoritas", "y"), PX("""
assert akurasi_mayoritas([0, 0, 0, 1]) == 0.75
assert akurasi_mayoritas([]) is None
assert akurasi_mayoritas([1, 1]) == 1.0
assert akurasi_mayoritas(['a', 'b', 'b']) == 0.667
"""), "Hitung kemunculan tiap kelas dan ambil yang terbesar.", X(A1)),
        E("H5-01-1-ex2", "sedang", "Tulis fungsi `f1_skor(y, p)` untuk label biner dengan kelas positif satu. Hitung `2 * tp / (2 * tp + fp + fn)` dibulatkan tiga desimal, dan kembalikan `0.0` bila penyebutnya nol.", ST("f1_skor", "y, p"), PX("""
assert f1_skor([1, 1, 0, 0], [1, 0, 1, 0]) == 0.5
assert f1_skor([0, 0], [0, 0]) == 0.0
assert f1_skor([1, 1], [1, 1]) == 1.0
assert f1_skor([1, 0], [0, 1]) == 0.0
"""), "Hitung tp, fp, dan fn dari pasangan label dan prediksi.", X(A2)),
        E("H5-01-1-ex3", "sedang", "Tulis fungsi `naif_terakhir(seri, h=1)` yang mengembalikan ramalan naif untuk `seri[h:]`, yaitu nilai `h` langkah sebelumnya untuk tiap posisi dari `h` sampai akhir.", ST("naif_terakhir", "seri, h=1"), PX("""
assert naif_terakhir([1, 2, 3, 4]) == [1, 2, 3]
assert naif_terakhir([1, 2, 3, 4], 2) == [1, 2]
assert naif_terakhir([5]) == []
assert naif_terakhir([]) == []
"""), "Untuk posisi t ambil seri[t - h].", X(B2)),
        E("H5-01-1-ex4", "menantang", "Tulis fungsi `naif_musiman(seri, periode)` yang mengembalikan ramalan naif musiman untuk `seri[periode:]`, yaitu nilai satu periode sebelumnya. Kembalikan daftar kosong bila `periode` tidak positif.", ST("naif_musiman", "seri, periode"), PX("""
assert naif_musiman([1, 2, 3, 4, 5, 6], 3) == [1, 2, 3]
assert naif_musiman([1, 2], 3) == []
assert naif_musiman([1, 2, 3], 0) == []
"""), "Periksa dulu periode yang tidak positif.", X(B4)),
    ],
    [
        M("Menilai model dengan akurasi pada data tidak seimbang tanpa tebakan mayoritas.", "Laporkan baseline mayoritas dan metrik yang sesuai seperti AUC."),
        M("Membandingkan dengan baseline yang terlalu lemah.", "Pakai baseline yang memanfaatkan struktur data, misalnya musiman."),
        M("Mengejar kualitas yang melampaui batas derau label.", "Perkirakan derau dari kesepakatan penilai sebelum menyetel model."),
    ],
    [
        Q("Mengapa akurasi tidak membedakan model dari tebakan mayoritas pada contoh pertama?", ["Kelas positif hanya sekitar empat persen", "Model tidak dilatih", "AUC salah", "Label acak"], 0, "Akurasi mayoritas sekitar nol koma sembilan enam satu dan regresi logistik sekitar nol koma sembilan enam dua, sedangkan AUC sekitar nol koma delapan satu enam lawan sekitar nol koma lima.", hint="Lihat proporsi positif."),
        Q("Apa yang terjadi pada hutan acak lawan aturan satu fitur pada seratus butir latih?", ["Hutan acak kalah dari aturan", "Hutan acak menang jauh", "Sama persis", "Hutan acak gagal dilatih"], 0, "AUC hutan sekitar nol koma delapan satu delapan lawan aturan sekitar nol koma delapan lima satu.", hint="Data sedikit."),
        Q("Mengapa baseline nilai tujuh hari lalu lebih baik dari nilai kemarin pada contoh deret?", ["Data punya pola mingguan", "Data tidak berderau", "Tren menghilang", "Nilai kemarin hilang"], 0, "RMSE sekitar dua koma delapan dua lawan lima koma enam sembilan.", hint="Musiman."),
        Q("Apa arti akurasi tujuh puluh persen pada tiga puluh persen derau label?", ["Mendekati batas yang mungkin dicapai", "Model buruk", "Data bocor", "Label benar"], 0, "Batas pengamat sempurna sekitar nol koma tujuh nol nol dan model sekitar nol koma enam delapan delapan.", hint="Batas atas."),
        Q("Apa yang dikurangkan dari satu pada skor kemampuan?", ["Rasio log loss model terhadap log loss baseline", "Akurasi baseline", "AUC model", "Jumlah fitur"], 0, "Skor kemampuan nol berarti sama dengan baseline dan negatif berarti lebih buruk.", hint="Rasio."),
    ],
    [
        "Baseline memberi skala pada angka model dan menguji jalur evaluasi.",
        "Pada data tidak seimbang akurasi hampir sama dengan tebakan mayoritas.",
        "Pilih baseline yang memanfaatkan struktur data seperti musiman.",
        "Derau label menetapkan batas atas kualitas.",
    ],
    [],
)

l2 = lesson(
    "H5-01-2",
    "Membandingkan dengan baseline: ukuran data, derau perbandingan, solusi yang ada, dan metrik",
    35,
    [
        "Menilai kapan model sederhana mengalahkan model kompleks menurut ukuran data",
        "Menilai seberapa andal kesimpulan menang atas baseline pada data uji kecil",
        "Memakai solusi yang sudah ada sebagai baseline pada masalah rekomendasi",
        "Membandingkan metrik yang punya nilai acak berbeda antar data"
    ],
    [
        tb("Membandingkan dengan benar", "Memiliki baseline belum cukup: perbandingannya juga harus benar. Pelajaran ini membahas empat jebakan. Model kompleks belum tentu menang pada data sedikit. Selisih kecil bisa hanya derau dari data uji. Solusi yang sudah berjalan adalah pembanding yang lebih keras daripada tebakan. Dan beberapa metrik punya nilai acak yang berubah mengikuti data."),
        tb("Kerumitan dan ukuran data", "Model yang fleksibel perlu lebih banyak data untuk belajar bentuk hubungan. Pada data sedikit, model sederhana dengan asumsi yang cukup benar sering lebih baik karena variansnya kecil. Pada data banyak model fleksibel mengejar, dan bila hubungan sebenarnya rumit, melampaui. Titik silangnya bergantung pada masalah, jadi harus diukur."),
        CC(Y1, "Kode membuat data dengan hubungan hampir linear ditambah sedikit interaksi dua fitur. Regresi logistik dan hutan acak dibandingkan menurut ukuran data latih dari tiga puluh sampai empat ribu. AUC dihitung pada empat ribu butir uji, rata rata sepuluh ulangan.", "kerumitan_data.py"),
        tb("Membaca kurva ukuran data", "Regresi logistik memberi AUC sekitar nol koma tujuh satu lima pada tiga puluh butir dan sekitar nol koma delapan nol lima pada empat ribu butir. Hutan acak sekitar nol koma enam delapan tujuh dan nol koma tujuh delapan enam. Selisih hutan dikurangi logistik sekitar minus nol koma nol dua delapan, minus nol koma nol empat delapan, minus nol koma nol tiga sembilan, minus nol koma nol dua enam, dan minus nol koma nol satu sembilan pada lima ukuran itu."),
        tb("Arti kurva", "Pada seluruh ukuran data yang diuji model linear lebih baik, dan selisihnya melebar ke sekitar lima poin pada seratus butir lalu menyempit pelan ke sekitar dua poin pada empat ribu butir. Hutan acak belum menyalip bahkan pada empat ribu butir. Interaksi yang saya tambahkan terlalu kecil untuk dimanfaatkan hutan pada ukuran itu. Itu bukan hukum umum, hanya hasil pengaturan ini."),
        tb("Kesimpulan menang dari data uji kecil", "Bila model sedikit lebih baik dari baseline pada data uji, seberapa yakin kita bahwa selisih itu nyata. Data uji adalah sampel, jadi selisih yang diamati ikut berfluktuasi. Dua model yang selisih sebenarnya kecil dapat terlihat menang atau kalah tergantung sampel."),
        CC(Y2, "Kode melatih satu regresi logistik pada tiga fitur dan membandingkannya dengan aturan satu fitur menurut AUC. Selisih sebenarnya hanya sekitar tiga poin. Untuk ukuran data uji seratus, empat ratus, dua ribu, dan sepuluh ribu, dua ratus sampel uji baru diambil. Dilaporkan selisih rata rata, porsi sampel tempat model tampak menang, dan porsi sampel tempat model unggul lebih dari dua poin.", "selisih_andal.py"),
        tb("Membaca keandalan", "Selisih rata rata hampir tetap sekitar nol koma nol tiga satu pada semua ukuran. Pada seratus butir uji model tampak menang pada sekitar delapan puluh lima koma lima persen sampel, pada empat ratus sekitar sembilan puluh enam koma lima persen, dan pada dua ribu serta sepuluh ribu pada seluruh sampel. Unggul lebih dari dua poin hanya terjadi pada sekitar enam puluh tiga koma lima persen sampel berukuran seratus."),
        tb("Arti keandalan", "Pada data uji seratus butir, sekitar satu dari tujuh sampel menunjukkan model kalah padahal model sebenarnya lebih baik. Keputusan memilih model dari satu pemisahan kecil karena itu berisiko. Gunakan data uji yang lebih besar, validasi silang, atau interval kepercayaan, dan laporkan ketidakpastian selisih bersama selisihnya. Ketika memilih yang tertinggi dari beberapa model, risiko ini bertambah, dan kita bahas di pelajaran ketiga."),
        tb("Solusi yang sudah ada", "Pada banyak proyek sudah ada sesuatu yang berjalan: aturan bisnis, sistem lama, atau pekerjaan manual. Baseline yang paling jujur adalah sistem itu, karena itulah yang digantikan. Mengalahkan tebakan acak mudah dan tidak meyakinkan siapa pun. Mengalahkan sistem lama yang dipakai orang setiap hari adalah ujian sesungguhnya."),
        CC(Y3, "Kode membuat sepuluh ribu pengguna sintetis dengan lima kelompok selera tersembunyi dan seratus barang. Tiga pembanding rekomendasi dinilai pada data uji dengan hit rate tiga teratas: barang terpopuler, tiga barang yang paling sering mengikuti barang terakhir, dan tiga barang menurut gabungan seluruh barang yang pernah dibeli pengguna. Tebakan acak memberi tiga persen sebagai pembanding.", "baseline_rekomendasi.py"),
        tb("Membaca baseline rekomendasi", "Tebakan acak memberi hit rate sekitar nol koma nol tiga. Barang terpopuler memberi sekitar nol koma satu tiga enam. Barang yang paling sering mengikuti barang terakhir memberi sekitar nol koma satu enam tiga, dan gabungan seluruh riwayat sekitar nol koma dua satu delapan."),
        tb("Arti baseline bertingkat", "Popularitas sudah mengalahkan tebakan acak sekitar empat setengah kali lipat, jadi mengalahkan acak tidak berarti apa apa. Baseline yang memakai riwayat pengguna menambah sekitar delapan poin lagi. Model personalisasi yang canggih sebaiknya dibandingkan dengan baris terakhir, bukan baris pertama. Ini simulasi dengan struktur yang saya tetapkan, sehingga angka mutlaknya tidak berlaku pada data nyata."),
        tb("Metrik dengan nilai acak berubah", "Beberapa metrik punya nilai tebakan acak yang tetap, seperti AUC yang selalu sekitar setengah. Metrik lain, seperti PR AUC, punya nilai acak yang sama dengan proporsi positif sehingga berubah mengikuti data. Membandingkan angka PR AUC antar data atau antar periode dengan proporsi positif berbeda dapat menyesatkan."),
        CC(Y4, "Kode melatih regresi logistik pada tiga data dengan kemampuan pembeda serupa tetapi proporsi positif berbeda. AUC, PR AUC model, dan PR AUC tebakan acak dilaporkan, rata rata sepuluh ulangan.", "pr_auc_acak.py"),
        tb("Membaca PR AUC", "Pada proporsi positif sekitar dua koma delapan persen AUC sekitar nol koma delapan delapan delapan, PR AUC model sekitar nol koma dua sembilan tiga dan PR AUC acak sekitar nol koma nol dua sembilan. Pada sekitar enam belas koma empat persen AUC sekitar nol koma delapan enam empat, PR AUC model sekitar nol koma lima sembilan delapan dan acak sekitar nol koma satu enam lima. Pada lima puluh persen AUC sekitar nol koma delapan lima, PR AUC model sekitar nol koma delapan empat sembilan dan acak sekitar nol koma lima nol dua."),
        tb("Arti PR AUC", "AUC bergerak sedikit, dari sekitar nol koma delapan lima sampai nol koma delapan delapan delapan, sedangkan PR AUC bergerak dari sekitar nol koma dua sembilan tiga sampai nol koma delapan empat sembilan. Perubahan besar itu sebagian besar adalah perubahan proporsi positif, bukan kemampuan model. Laporkan PR AUC bersama baseline acaknya, yaitu proporsi positif, atau gunakan rasio terhadapnya."),
        tb("Metrik regresi dan baseline relatif", "Untuk regresi, RMSE dan MAE bergantung pada satuan data. Mengatakan RMSE dua koma empat tidak berarti tanpa pembanding. MAE relatif, yaitu MAE model dibagi MAE baseline, memberi angka tanpa satuan: di bawah satu berarti lebih baik dari baseline dan di atas satu lebih buruk."),
        tb("Memilih pemenang", "Setelah beberapa model dinilai, pemenang biasanya yang tertinggi. Tuliskan aturan penentuan seri sebelumnya, misalnya pilih yang lebih sederhana atau yang lebih murah. Tanpa aturan, pemenang bergantung pada urutan model dalam daftar."),
        tb("Melaporkan perbandingan", "Sajikan perbandingan sebagai tabel kecil: baseline, model, selisih, dan ketidakpastian selisih. Sebutkan ukuran data uji dan cara pemisahannya. Pembaca yang melihat angka tunggal tidak dapat menilai apakah selisih itu berarti, sedangkan tabel dengan ketidakpastian memungkinkan mereka memutuskan sendiri apakah perbaikan sebanding dengan biayanya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, dan angka adalah rata rata sepuluh sampai dua ratus ulangan dengan benih tetap. Keunggulan regresi logistik pada data kecil muncul karena saya membuat hubungan yang hampir linear. Pada hubungan yang sangat tidak linear titik silangnya akan jauh lebih awal."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: berasumsi model kompleks menang pada data sedikit, memilih model dari satu pemisahan uji kecil, membandingkan dengan tebakan acak padahal sudah ada sistem lama, dan membandingkan PR AUC antar data dengan proporsi positif berbeda."),
        tb("Ringkasan pelajaran", "Model sederhana bisa menang pada data sedikit. Selisih kecil pada data uji kecil tidak andal. Solusi yang ada adalah baseline yang paling jujur. Metrik seperti PR AUC punya nilai acak yang bergantung pada data dan harus dilaporkan bersamanya."),
        E("H5-01-2-ex1", "mudah", "Tulis fungsi `rmse(y, p)` yang mengembalikan akar rata rata kuadrat selisih antara `y` dan `p`, dibulatkan tiga desimal, atau `None` bila `y` kosong.", ST("rmse", "y, p"), PX("""
assert rmse([1, 2], [1, 4]) == 1.414
assert rmse([], []) is None
assert rmse([3], [3]) == 0.0
"""), "Jumlahkan kuadrat selisih lalu bagi dengan jumlah data.", X(B1)),
        E("H5-01-2-ex2", "sedang", "Tulis fungsi `mae_relatif(mae_model, mae_dasar)` yang mengembalikan `mae_model / mae_dasar` dibulatkan tiga desimal, atau `None` bila `mae_dasar` nol.", ST("mae_relatif", "mae_model, mae_dasar"), PX("""
assert mae_relatif(2, 4) == 0.5
assert mae_relatif(1, 0) is None
assert mae_relatif(6, 4) == 1.5
"""), "Periksa penyebut nol lebih dulu.", X(B3)),
        E("H5-01-2-ex3", "sedang", "Tulis fungsi `prevalensi_ap(y)` yang mengembalikan nilai PR AUC tebakan acak, yaitu proporsi label satu pada `y`, dibulatkan tiga desimal. Kembalikan `None` bila `y` kosong.", ST("prevalensi_ap", "y"), PX("""
assert prevalensi_ap([0, 0, 0, 1]) == 0.25
assert prevalensi_ap([]) is None
assert prevalensi_ap([1, 1]) == 1.0
"""), "Hitung label yang sama dengan satu lalu bagi panjang daftar.", X(C1)),
        E("H5-01-2-ex4", "menantang", "Tulis fungsi `indeks_terbaik(skor)` yang mengembalikan indeks skor tertinggi dan indeks yang paling kecil bila ada seri. Kembalikan `None` bila daftar kosong.", ST("indeks_terbaik", "skor"), PX("""
assert indeks_terbaik([0.5, 0.7, 0.7]) == 1
assert indeks_terbaik([]) is None
assert indeks_terbaik([0.1]) == 0
"""), "Method index mengembalikan kemunculan pertama.", X(C2)),
    ],
    [
        M("Berasumsi model kompleks pasti menang pada data sedikit.", "Bandingkan dengan model sederhana menurut ukuran data."),
        M("Memilih model dari satu pemisahan uji kecil.", "Pakai data uji lebih besar atau validasi silang dan laporkan ketidakpastian."),
        M("Membandingkan PR AUC antar data dengan proporsi positif berbeda.", "Laporkan PR AUC bersama proporsi positif atau rasio terhadapnya."),
    ],
    [
        Q("Apa yang terjadi pada selisih hutan acak dan regresi logistik saat data bertambah pada contoh ini?", ["Selisih melebar lalu menyempit tetapi hutan belum menyalip", "Hutan langsung menang", "Selisih membesar", "Regresi gagal"], 0, "Selisih berubah dari sekitar minus nol koma nol dua delapan ke minus nol koma nol satu sembilan pada empat ribu butir.", hint="Semua selisih negatif."),
        Q("Mengapa memilih model dari seratus butir uji berisiko?", ["Model yang lebih baik masih tampak kalah pada sekitar satu dari tujuh sampel", "Uji tidak bisa dihitung", "Selisih nol", "AUC tidak bekerja"], 0, "Model tampak menang pada sekitar nol koma delapan lima lima sampel berukuran seratus.", hint="Porsi menang."),
        Q("Mengapa popularitas penting sebagai baseline rekomendasi?", ["Ia sudah jauh di atas tebakan acak", "Ia selalu terbaik", "Ia tidak memakai data", "Ia mahal"], 0, "Hit rate sekitar nol koma satu tiga enam lawan sekitar nol koma nol tiga.", hint="Bandingkan dengan acak."),
        Q("Mengapa PR AUC berubah besar antar data pada contoh ini?", ["Nilai acaknya sama dengan proporsi positif yang berubah", "Model berubah", "AUC rusak", "Fitur berubah"], 0, "PR AUC acak berubah dari sekitar nol koma nol dua sembilan ke nol koma lima nol dua.", hint="Lihat kolom acak."),
        Q("Apa arti MAE relatif satu koma lima?", ["Model lebih buruk dari baseline", "Model lebih baik", "Sama dengan baseline", "Tidak bermakna"], 0, "Nilai di atas satu berarti MAE model lebih besar dari MAE baseline.", hint="Rasio di atas satu."),
    ],
    [
        "Model sederhana dapat menang pada data sedikit.",
        "Selisih kecil pada data uji kecil tidak andal.",
        "Sistem yang ada adalah baseline yang paling jujur.",
        "Laporkan PR AUC bersama baseline acaknya.",
    ],
    [],
)

l3 = lesson(
    "H5-01-3",
    "Memakai baseline untuk memandu kerja: perbaikan, skor kemampuan, segmen, dan pembanding berulang",
    35,
    [
        "Menggunakan baseline untuk memilih jenis perbaikan yang layak dikejar",
        "Menghitung dan membaca skor kemampuan terhadap baseline probabilistik",
        "Membangun baseline per segmen dan membacanya",
        "Mengenali optimisme akibat memilih pemenang dari banyak pembanding"
    ],
    [
        tb("Baseline sebagai peta kerja", "Setelah baseline ada, ia berguna sebagai peta: ke mana usaha sebaiknya diarahkan. Banyak tim menghabiskan minggu untuk menyetel hiperparameter padahal kenaikan yang besar ada di tempat lain. Mengukur dulu seberapa besar tiap jenis perbaikan menghindarkan kita dari bekerja keras pada hal yang kecil."),
        tb("Jenis perbaikan", "Perbaikan dari baseline secara kasar datang dari tiga sumber: pengaturan model, fitur atau representasi yang lebih baik, dan data yang lebih banyak atau lebih bersih. Masing masing punya biaya berbeda. Pengaturan murah tetapi sering kecil, fitur butuh pemahaman masalah, dan data butuh waktu dan uang."),
        CC(Z1, "Kode melatih regresi logistik default pada empat ratus butir sebagai baseline, lalu mencoba tiga perbaikan: mengatur parameter regularisasi dengan data validasi, menambah satu fitur interaksi, dan menambah data latih empat kali lipat. AUC dihitung pada lima ribu butir uji, rata rata sepuluh ulangan.", "sumber_perbaikan.py"),
        tb("Membaca sumber perbaikan", "Baseline default memberi AUC sekitar nol koma tujuh tujuh enam. Mengatur parameter regularisasi memberi nilai yang sama, nol koma tujuh tujuh enam. Menambah data empat kali lipat memberi sekitar nol koma tujuh tujuh sembilan. Menambah fitur interaksi memberi sekitar nol koma delapan nol dua."),
        tb("Arti sumber perbaikan", "Pada contoh ini penyetelan dan data tambahan hampir tidak menggerakkan angka, sedangkan satu fitur interaksi menambah sekitar dua koma enam poin. Alasannya karena saya membuat interaksi itu ada dalam data, sehingga model linear tanpa fitur itu tidak mampu menangkapnya berapa pun datanya. Pada proyek nyata pola ini muncul ketika model dibatasi bentuknya, dan tanda tandanya adalah kurva yang mendatar saat data ditambah."),
        tb("Dua pertanyaan diagnostik", "Dua pertanyaan membantu memilih. Apakah kurva belajar masih naik bila data ditambah, dan seberapa jauh model dari batas yang diketahui seperti kinerja manusia atau batas derau. Bila kurva datar dan jarak ke batas besar, masalahnya di bentuk model atau fitur. Bila kurva masih naik, data tambahan layak."),
        tb("Skor kemampuan", "Untuk model probabilistik, log loss mentah sulit dibandingkan antar masalah karena baseline-nya sendiri berbeda. Skor kemampuan, yaitu satu dikurangi rasio log loss model terhadap log loss baseline yang selalu memprediksi proporsi latih, memberi angka yang tidak bergantung pada proporsi positif. Nol berarti tidak lebih baik dari baseline dan satu berarti sempurna."),
        CC(Z2, "Kode melatih regresi logistik pada tiga data dengan kemampuan pembeda serupa tetapi proporsi positif sekitar dua koma delapan, enam belas koma empat, dan lima puluh persen. Log loss baseline yang selalu memprediksi proporsi latih, log loss model, dan skor kemampuan dilaporkan, rata rata sepuluh ulangan.", "skor_kemampuan.py"),
        tb("Membaca skor kemampuan", "Log loss baseline berubah banyak: sekitar nol koma satu dua tujuh, nol koma empat empat enam, dan nol koma enam sembilan tiga. Log loss model juga berubah: sekitar nol koma nol sembilan satu, nol koma tiga nol sembilan, dan nol koma empat tujuh sembilan. Skor kemampuannya hampir sama pada ketiganya: sekitar nol koma dua delapan tiga, nol koma tiga nol enam, dan nol koma tiga nol delapan."),
        tb("Arti skor kemampuan", "Log loss model empat ratus tujuh puluh sembilan perseribu pada proporsi lima puluh persen tampak jauh lebih buruk daripada sembilan puluh satu perseribu pada proporsi dua koma delapan persen, padahal kemampuan modelnya sama. Skor kemampuan menghilangkan perbedaan itu. Pada pengaturan ini ketiganya sekitar tiga puluh persen perbaikan dari baseline."),
        tb("Baseline per segmen", "Data sering terdiri dari segmen dengan tingkat dasar berbeda, misalnya wilayah, jenis produk, atau jenis pengguna. Baseline global mengabaikan itu. Baseline per segmen, yaitu rata rata atau mayoritas di dalam tiap segmen, jauh lebih kuat dan menunjukkan berapa banyak yang sudah dijelaskan oleh segmen saja."),
        CC(Z3, "Kode membuat harga dengan efek kelompok besar di dua puluh kelompok, sepuluh umum dan sepuluh langka. Tiga pembanding dinilai dengan RMSE pada kelompok umum dan langka: rata rata global, rata rata per kelompok, dan regresi linear dengan kelompok sebagai variabel dan satu fitur numerik. Data latih seribu lima ratus butir, rata rata sepuluh ulangan.", "baseline_segmen.py"),
        tb("Membaca baseline segmen", "Rata rata global memberi RMSE sekitar sepuluh koma tujuh tujuh pada kelompok umum dan sepuluh koma dua dua pada kelompok langka. Rata rata per kelompok memberi sekitar empat koma dua empat dan empat koma tiga lima. Regresi linear dengan kelompok memberi sekitar tiga koma nol nol dan tiga koma nol delapan."),
        tb("Arti baseline segmen", "Hanya dengan mengetahui kelompok, galat turun sekitar enam puluh persen dari baseline global. Model yang menambah satu fitur numerik memotong sekitar tiga puluh persen lagi. Model yang dilaporkan hanya terhadap rata rata global akan tampak jauh lebih baik daripada seharusnya. Pada contoh ini kelompok langka sudah cukup diwakili, sekitar lima belas butir per kelompok, sehingga tidak ada perbedaan besar antara umum dan langka. Dengan data lebih sedikit per kelompok hasilnya bisa berbeda."),
        tb("Segmen yang belum terlihat", "Kelompok baru yang tidak ada saat latih tidak punya rata rata sendiri. Baseline per segmen harus punya aturan cadangan, biasanya rata rata global atau rata rata kelompok induk. Pastikan aturan itu dituliskan, sebab tanpa aturan cadangan program gagal atau mengisi nilai tidak masuk akal."),
        tb("Optimisme dari memilih pemenang", "Jebakan terakhir menyangkut cara memakai data uji. Bila kita mencoba banyak model dan melaporkan skor terbaik pada data uji yang sama, skor itu optimis, karena pemenang sebagian dipilih oleh keberuntungan. Semakin banyak yang dicoba, semakin besar optimisme."),
        CC(Z4, "Kode membandingkan k model tanpa kemampuan sebenarnya, yaitu skor acak, pada empat ratus butir uji yang sama, dan melaporkan AUC model terbaik. AUC itu dinilai ulang pada data segar empat ribu butir. Dilakukan untuk k sama dengan satu, lima, dua puluh, dan seratus, rata rata enam puluh ulangan.", "optimisme_pemenang.py"),
        tb("Membaca optimisme", "Dengan satu model AUC sekitar nol koma empat sembilan enam, sesuai kebetulan. Dengan lima model terbaiknya sekitar nol koma lima tiga lima, dengan dua puluh sekitar nol koma lima lima dua, dan dengan seratus sekitar nol koma lima tujuh enam. Pada data segar semua tetap sekitar nol koma lima."),
        tb("Arti optimisme", "Seratus model acak menghasilkan satu yang tampak punya AUC sekitar nol koma lima tujuh enam pada data uji, padahal tidak punya kemampuan. Bila selisih model sungguhan terhadap baseline lebih kecil dari optimisme ini, hasil itu mungkin hanya keberuntungan. Karena itu simpan data uji akhir yang tidak dipakai memilih, dan sebut jumlah model yang dicoba."),
        tb("Cara mengurangi optimisme", "Pisahkan data menjadi tiga bagian: latih, validasi untuk memilih, dan uji akhir yang hanya dipakai sekali. Atau gunakan validasi silang bersarang. Dan laporkan berapa banyak konfigurasi yang dicoba, sehingga pembaca dapat menilai seberapa besar pilihan itu dipengaruhi keberuntungan."),
        tb("Menentukan prioritas", "Susun daftar perbaikan menurut kenaikan yang diperkirakan dibagi biaya, lalu kerjakan dari atas. Perkiraan itu boleh kasar, diambil dari percobaan kecil seperti pada contoh pertama di atas. Setelah satu perbaikan selesai, ukur ulang jarak ke baseline dan ke batas yang diketahui, karena urutan prioritas dapat berubah. Catat juga perbaikan yang dicoba dan gagal, supaya orang lain tidak mengulanginya."),
        tb("Baseline sebagai dokumentasi", "Baseline yang disimpan dengan kode, data, dan skornya adalah dokumentasi hidup. Ketika data berubah atau model diganti, jalankan ulang baseline pada data baru. Bila baseline yang sederhana tiba tiba mendekati model, itu tanda ada yang berubah pada data atau pada model, dan layak diselidiki lebih awal daripada menunggu keluhan pengguna."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan hubungan yang saya tetapkan, dan angka adalah rata rata sepuluh sampai enam puluh ulangan dengan benih tetap. Besarnya sumber perbaikan bergantung pada apakah interaksi memang ada. Optimisme pada contoh terakhir memakai model acak murni, sehingga ia adalah kasus terburuk yang bersih."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menyetel hiperparameter tanpa mengukur sumber perbaikan lain, membandingkan log loss antar masalah tanpa baseline, melaporkan hanya terhadap baseline global ketika segmen penting, dan melaporkan skor terbaik dari banyak percobaan pada data uji yang sama."),
        tb("Ringkasan pelajaran", "Ukur sumber perbaikan sebelum memilih arah kerja. Skor kemampuan membuat log loss sebanding antar masalah. Baseline per segmen sering jauh lebih kuat dari baseline global. Memilih pemenang dari banyak percobaan menimbulkan optimisme yang harus dikendalikan dengan data uji akhir."),
        E("H5-01-3-ex1", "mudah", "Tulis fungsi `skor_kemampuan(ll_model, ll_dasar)` yang mengembalikan `1 - ll_model / ll_dasar` dibulatkan tiga desimal, atau `None` bila `ll_dasar` nol.", ST("skor_kemampuan", "ll_model, ll_dasar"), PX("""
assert skor_kemampuan(0.3, 0.6) == 0.5
assert skor_kemampuan(0.6, 0.6) == 0.0
assert skor_kemampuan(0.1, 0) is None
assert skor_kemampuan(0.7, 0.6) == -0.167
"""), "Nilai negatif berarti model lebih buruk dari baseline.", X(A3)),
        E("H5-01-3-ex2", "sedang", "Tulis fungsi `log_loss_prior(p)` yang mengembalikan log loss baseline yang selalu memprediksi `p`, yaitu `-(p * ln(p) + (1 - p) * ln(1 - p))` dibulatkan tiga desimal. Bila `p` tidak di antara nol dan satu secara ketat kembalikan `0.0`. Impor `math` di dalam fungsi.", ST("log_loss_prior", "p"), PX("""
assert log_loss_prior(0.5) == 0.693
assert log_loss_prior(0) == 0.0
assert log_loss_prior(1) == 0.0
assert log_loss_prior(0.1) == 0.325
"""), "Logaritma alami tersedia sebagai math.log.", X(A4)),
        E("H5-01-3-ex3", "sedang", "Tulis fungsi `optimisme(skor_pilih, skor_baru)` yang mengembalikan rata rata `skor_pilih` dikurangi rata rata `skor_baru`, dibulatkan tiga desimal. Kembalikan `None` bila salah satu daftar kosong.", ST("optimisme", "skor_pilih, skor_baru"), PX("""
assert optimisme([0.6, 0.7], [0.5, 0.5]) == 0.15
assert optimisme([], [0.5]) is None
assert optimisme([0.5], [0.5]) == 0.0
assert optimisme([0.5], [0.6]) == -0.1
"""), "Hitung dua rata rata terpisah.", X(C3)),
        E("H5-01-3-ex4", "menantang", "Tulis fungsi `baseline_segmen(seg_latih, y_latih, seg_uji, default)` yang menghitung rata rata `y_latih` per segmen, lalu mengembalikan prediksi untuk tiap segmen uji dibulatkan tiga desimal, dengan `default` untuk segmen yang tidak ada pada data latih.", ST("baseline_segmen", "seg_latih, y_latih, seg_uji, default"), PX("""
assert baseline_segmen(['a', 'a', 'b'], [1, 3, 10], ['a', 'b', 'c'], 0) == [2.0, 10.0, 0]
assert baseline_segmen([], [], ['x'], 5) == [5]
assert baseline_segmen(['a'], [1], [], 0) == []
"""), "Simpan jumlah dan banyak data per segmen dalam dua kamus.", X(C4)),
    ],
    [
        M("Menyetel hiperparameter tanpa mengukur sumber perbaikan lain.", "Ukur dulu pengaruh fitur dan data tambahan terhadap baseline."),
        M("Melaporkan hanya terhadap baseline global saat segmen penting.", "Tambahkan baseline per segmen dengan aturan cadangan."),
        M("Melaporkan skor terbaik dari banyak percobaan pada data uji yang sama.", "Simpan data uji akhir dan sebut jumlah konfigurasi yang dicoba."),
    ],
    [
        Q("Perbaikan mana yang terbesar pada contoh sumber perbaikan?", ["Menambah fitur interaksi", "Mengatur regularisasi", "Menambah data empat kali lipat", "Tidak ada perbaikan"], 0, "AUC naik dari sekitar nol koma tujuh tujuh enam ke sekitar nol koma delapan nol dua, sedangkan dua yang lain hampir tidak bergerak.", hint="Interaksi memang ada pada data."),
        Q("Mengapa skor kemampuan berguna?", ["Ia hampir sama pada proporsi positif berbeda", "Ia selalu satu", "Ia tidak memakai baseline", "Ia menggantikan AUC"], 0, "Skor sekitar nol koma dua delapan tiga sampai nol koma tiga nol delapan walau log loss berubah banyak.", hint="Bandingkan tiga baris."),
        Q("Berapa penurunan RMSE dari baseline global oleh rata rata per kelompok pada contoh ini?", ["Sekitar enam puluh persen", "Sekitar nol", "Sekitar sepuluh persen", "Naik"], 0, "RMSE turun dari sekitar sepuluh koma tujuh tujuh ke sekitar empat koma dua empat pada kelompok umum.", hint="Bandingkan dua baris pertama."),
        Q("Berapa AUC terbaik dari seratus model acak pada data uji?", ["Sekitar nol koma lima tujuh enam", "Sekitar satu", "Sekitar nol koma lima nol nol", "Sekitar nol"], 0, "Pada data segar model yang sama kembali ke sekitar nol koma lima.", hint="Optimisme."),
        Q("Bagaimana cara mengurangi optimisme dari memilih pemenang?", ["Menyimpan data uji akhir yang hanya dipakai sekali", "Mencoba lebih banyak model", "Memakai data latih untuk menilai", "Menghapus baseline"], 0, "Data uji akhir tidak ikut memilih sehingga skornya tidak dipengaruhi seleksi.", hint="Tiga bagian data."),
    ],
    [
        "Ukur sumber perbaikan sebelum memilih arah kerja.",
        "Skor kemampuan membuat log loss sebanding antar masalah.",
        "Baseline per segmen sering jauh lebih kuat dari baseline global.",
        "Simpan data uji akhir untuk mengendalikan optimisme dari memilih pemenang.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 1, "Baseline", 105, [
    "Membangun baseline acak, aturan, dan naif yang relevan dan menjelaskan fungsinya",
    "Membandingkan model dengan baseline secara andal dan memilih metrik yang sebanding",
    "Memakai baseline untuk memandu kerja dan mengendalikan optimisme dari memilih pemenang"
], [l1, l2, l3], video, REF)
