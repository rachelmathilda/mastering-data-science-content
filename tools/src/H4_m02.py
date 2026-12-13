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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.pipeline import make_pipeline\nprint("seribu lima ratus butir, satu fitur informatif berskala satu dan tiga fitur derau berskala seribu, akurasi validasi silang lima lipatan, rata rata lima ulangan")\nprint("model | tanpa penskalaan | dengan standardisasi")\nhasil = {"k tetangga terdekat": [], "regresi logistik": [], "hutan acak": []}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    n = 1500\n    y = r.integers(0, 2, n)\n    X = np.column_stack([y * 1.5 + r.normal(0, 1, n), r.normal(0, 1000, (n, 3))])\n    mod = {"k tetangga terdekat": KNeighborsClassifier(15), "regresi logistik": LogisticRegression(max_iter=2000), "hutan acak": RandomForestClassifier(40, random_state=s, n_jobs=1)}\n    for k, m in mod.items():\n        a = cross_val_score(m, X, y, cv=5).mean()\n        b = cross_val_score(make_pipeline(StandardScaler(), m), X, y, cv=5).mean()\n        hasil[k].append((a, b))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.model_selection import cross_val_score\nprint("dua ribu butir, dua fitur informatif, satu persen nilai fitur pertama diganti pencilan sangat besar dan fitur kedua bersih, k tetangga terdekat, rata rata sepuluh ulangan")\nprint("penskalaan | simpangan baku fitur pertama pada nilai biasa setelah diskalakan | akurasi validasi silang")\nhasil = {"min maks": [], "standardisasi": [], "median dan MAD": []}\nsb = {"min maks": [], "standardisasi": [], "median dan MAD": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 2000\n    y = r.integers(0, 2, n)\n    X = np.column_stack([y * 1.2 + r.normal(0, 1, n) for _ in range(2)])\n    biasa = np.ones(n, bool)\n    idx = r.choice(n, 20, replace=False)\n    X[idx, 0] = 1000 + r.normal(0, 50, 20)\n    biasa[idx] = False\n    mn, mx = X.min(0), X.max(0)\n    A = (X - mn) / (mx - mn)\n    B = (X - X.mean(0)) / X.std(0)\n    med = np.median(X, 0)\n    mad = np.median(np.abs(X - med), 0)\n    Cc = (X - med) / mad\n    for k, M in (("min maks", A), ("standardisasi", B), ("median dan MAD", Cc)):\n        sb[k].append(M[biasa, 0].std())\n        hasil[k].append(cross_val_score(KNeighborsClassifier(15), M, y, cv=5).mean())\nfor k in hasil:\n    print(k, round(float(np.mean(sb[k])), 3), round(float(np.mean(hasil[k])), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy.stats import skew\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score, log_loss\nprint("lima ribu butir, fitur menyebar lognormal, peluang label bergantung pada logaritma fitur, regresi logistik, rata rata sepuluh ulangan")\nprint("masukan | kemencengan | AUC uji | log loss uji")\na, b, sa, sb_ = [], [], [], []\nla, lb = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        lx = r.normal(0, 1.2, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-1.5 * lx))).astype(int)\n        return np.exp(lx), y\n    x, y = buat(5000)\n    xt, yt = buat(5000)\n    m = LogisticRegression(max_iter=1000).fit(x[:, None], y)\n    a.append(roc_auc_score(yt, m.predict_proba(xt[:, None])[:, 1]))\n    la.append(log_loss(yt, m.predict_proba(xt[:, None])[:, 1]))\n    m = LogisticRegression(max_iter=1000).fit(np.log(x)[:, None], y)\n    b.append(roc_auc_score(yt, m.predict_proba(np.log(xt)[:, None])[:, 1]))\n    lb.append(log_loss(yt, m.predict_proba(np.log(xt)[:, None])[:, 1]))\n    sa.append(skew(x))\n    sb_.append(skew(np.log(x)))\nprint("nilai asli", round(float(np.mean(sa)), 3), round(float(np.mean(a)), 3), round(float(np.mean(la)), 3))\nprint("logaritma", round(float(np.mean(sb_)), 3), round(float(np.mean(b)), 3), round(float(np.mean(lb)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import KBinsDiscretizer\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu butir, label bernilai satu bila nilai fitur jauh dari nol di kedua arah, regresi logistik, rata rata sepuluh ulangan")\nprint("masukan | AUC uji")\na, b, c = [], [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        z = r.normal(0, 1, n)\n        y = (np.abs(z) + r.normal(0, 0.3, n) > 1.0).astype(int)\n        return z[:, None], y\n    X, y = buat(5000)\n    Xt, yt = buat(5000)\n    a.append(roc_auc_score(yt, LogisticRegression().fit(X, y).predict_proba(Xt)[:, 1]))\n    kb = KBinsDiscretizer(10, encode="onehot-dense", strategy="quantile").fit(X)\n    b.append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(kb.transform(X), y).predict_proba(kb.transform(Xt))[:, 1]))\n    c.append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(np.column_stack([X, X ** 2]), y).predict_proba(np.column_stack([Xt, Xt ** 2]))[:, 1]))\nprint("nilai mentah", round(float(np.mean(a)), 3))\nprint("sepuluh kelompok kuantil satu panas", round(float(np.mean(b)), 3))\nprint("nilai ditambah kuadratnya", round(float(np.mean(c)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("tiga puluh kategori tanpa urutan alami, efek tiap kategori acak, enam ribu butir latih dan enam ribu uji, rata rata sepuluh ulangan")\nprint("pengkodean dan model | AUC uji")\nhasil = {"kode bilangan bulat dengan regresi logistik": [], "satu panas dengan regresi logistik": [], "kode bilangan bulat dengan hutan acak": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    efek = r.normal(0, 1, 30)\n    def buat(n):\n        k = r.integers(0, 30, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-efek[k]))).astype(int)\n        return k, y\n    k, y = buat(6000)\n    kt, yt = buat(6000)\n    hasil["kode bilangan bulat dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(k[:, None], y).predict_proba(kt[:, None])[:, 1]))\n    oh = OneHotEncoder(handle_unknown="ignore").fit(k[:, None])\n    hasil["satu panas dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(oh.transform(k[:, None]), y).predict_proba(oh.transform(kt[:, None]))[:, 1]))\n    hasil["kode bilangan bulat dengan hutan acak"].append(roc_auc_score(yt, RandomForestClassifier(60, min_samples_leaf=20, random_state=s, n_jobs=1).fit(k[:, None], y).predict_proba(kt[:, None])[:, 1]))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("lima ratus kategori dengan frekuensi menurun, efek tiap kategori acak, lima ribu butir latih dan lima ribu uji, kategori latih yang jarang digabung menjadi satu, rata rata sepuluh ulangan")\nprint("batas kemunculan | jumlah kolom | porsi baris uji dengan kategori tak dikenal | AUC uji")\nfor batas in (1, 5, 20, 60):\n    kol, tak, au = [], [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        p = 1 / np.arange(1, 501) ** 0.9\n        p /= p.sum()\n        efek = r.normal(0, 0.8, 500)\n        def buat(n):\n            k = r.choice(500, n, p=p)\n            y = (r.random(n) < 1 / (1 + np.exp(-efek[k]))).astype(int)\n            return k, y\n        k, y = buat(5000)\n        kt, yt = buat(5000)\n        cnt = np.bincount(k, minlength=500)\n        def peta(v):\n            return np.where(cnt[v] >= batas, v, 999)\n        a, b = peta(k), peta(kt)\n        oh = OneHotEncoder(handle_unknown="ignore").fit(a[:, None])\n        m = LogisticRegression(max_iter=1000).fit(oh.transform(a[:, None]), y)\n        au.append(roc_auc_score(yt, m.predict_proba(oh.transform(b[:, None]))[:, 1]))\n        kol.append(len(oh.categories_[0]))\n        tak.append(np.mean(~np.isin(b, oh.categories_[0])))\n    print(batas, round(float(np.mean(kol)), 1), round(float(np.mean(tak)), 3), round(float(np.mean(au)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nimport zlib\nfrom scipy.sparse import csr_matrix\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("tiga ribu kategori, efek tiap kategori acak, dua puluh ribu butir latih dan uji, kategori dipetakan ke sejumlah ember dengan crc tiga puluh dua, regresi logistik, rata rata lima ulangan")\nprint("jumlah ember | porsi kategori yang berbagi ember | AUC uji")\ndef sparse(ids, m):\n    n = len(ids)\n    return csr_matrix((np.ones(n), (np.arange(n), ids)), shape=(n, m))\nfor m in (16, 64, 256, 1024, 3000):\n    au, sh = [], []\n    for s in range(5):\n        r = np.random.default_rng(s)\n        efek = r.normal(0, 1, 3000)\n        if m == 3000:\n            peta = np.arange(3000)\n        else:\n            peta = np.array([zlib.crc32(("kat" + str(i)).encode()) % m for i in range(3000)])\n        cnt = np.bincount(peta, minlength=m)\n        sh.append(np.mean(cnt[peta] > 1))\n        def buat(n):\n            k = r.integers(0, 3000, n)\n            y = (r.random(n) < 1 / (1 + np.exp(-efek[k]))).astype(int)\n            return peta[k], y\n        a, y = buat(20000)\n        b, yt = buat(20000)\n        mod = LogisticRegression(max_iter=1000).fit(sparse(a, m), y)\n        au.append(roc_auc_score(yt, mod.predict_proba(sparse(b, m))[:, 1]))\n    print(m, round(float(np.mean(sh)), 3), round(float(np.mean(au)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import KFold\nfrom sklearn.metrics import roc_auc_score\nprint("tiga ratus kategori, delapan ratus butir latih dan lima ribu uji, efek kategori acak, encoding rata rata target di luar lipatan dengan penghalusan, regresi logistik, rata rata sepuluh ulangan")\nprint("kekuatan penghalusan | AUC uji")\nhasil = {m: [] for m in (0, 2, 10, 50)}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    efek = r.normal(0, 0.8, 300)\n    def buat(n):\n        k = r.integers(0, 300, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-efek[k]))).astype(int)\n        return k, y\n    k, y = buat(800)\n    kt, yt = buat(5000)\n    prior = y.mean()\n    def enc(kk, yy, target, m):\n        tot = np.bincount(kk, weights=yy, minlength=300)\n        cnt = np.bincount(kk, minlength=300)\n        with np.errstate(invalid="ignore", divide="ignore"):\n            e = (tot + m * prior) / (cnt + m)\n        e = np.where(np.isnan(e), prior, e)\n        return e[target]\n    for m in hasil:\n        f = np.zeros(len(k))\n        for tr, te in KFold(5, shuffle=True, random_state=s).split(k):\n            f[te] = enc(k[tr], y[tr], k[te], m)\n        ft = enc(k, y, kt, m)\n        lr = LogisticRegression(max_iter=1000).fit(f[:, None], y)\n        hasil[m].append(roc_auc_score(yt, lr.predict_proba(ft[:, None])[:, 1]))\nfor m, v in hasil.items():\n    print(m, round(float(np.mean(v)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\nprint("satu fitur dengan label bergantung padanya, dua kejadian saat produksi, statistik penskalaan dari data latih lawan dihitung ulang pada tiap kelompok data baru, rata rata sepuluh ulangan")\nprint("kejadian | cara penskalaan | akurasi | rata rata peluang prediksi | porsi positif sebenarnya")\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n, geser, prev_naik):\n        y = (r.random(n) < (0.5 if not prev_naik else 0.8)).astype(int)\n        x = y * 2.0 + r.normal(0, 1, n) + geser\n        return x[:, None], y\n    X, y = buat(4000, 0.0, False)\n    sc = StandardScaler().fit(X)\n    m = LogisticRegression().fit(sc.transform(X), y)\n    for nama, geser, naik in (("sensor bergeser tiga satuan", 3.0, False), ("positif memang naik", 0.0, True)):\n        Xb, yb = buat(4000, geser, naik)\n        for cara in ("statistik latih", "dihitung ulang"):\n            Z = sc.transform(Xb) if cara == "statistik latih" else StandardScaler().fit_transform(Xb)\n            p = m.predict_proba(Z)[:, 1]\n            hasil.setdefault((nama, cara), []).append(((p > 0.5).astype(int) == yb).mean() * 1.0), \n            hasil.setdefault((nama, cara, "p"), []).append(p.mean())\n            hasil.setdefault((nama, cara, "y"), []).append(yb.mean())\nfor (nama, cara), v in [(k, v) for k, v in hasil.items() if len(k) == 2]:\n    print(nama, cara, round(float(np.mean(v)), 3), round(float(np.mean(hasil[(nama, cara, "p")])), 3), round(float(np.mean(hasil[(nama, cara, "y")])), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("dua ratus kategori dengan efek acak, model dilatih hanya pada seratus lima puluh kategori pertama, pada produksi sebagian baris berasal dari lima puluh kategori baru, satu panas dengan abaikan kategori tak dikenal, rata rata sepuluh ulangan")\nprint("porsi baris kategori baru | AUC seluruh baris | AUC baris kategori dikenal")\nfor u in (0.0, 0.1, 0.3):\n    A, B = [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        efek = r.normal(0, 1, 200)\n        def buat(n, ub):\n            baru = r.random(n) < ub\n            k = np.where(baru, r.integers(150, 200, n), r.integers(0, 150, n))\n            y = (r.random(n) < 1 / (1 + np.exp(-efek[k]))).astype(int)\n            return k, y, baru\n        k, y, _ = buat(6000, 0.0)\n        kt, yt, bt = buat(6000, u)\n        oh = OneHotEncoder(handle_unknown="ignore").fit(k[:, None])\n        m = LogisticRegression(max_iter=1000).fit(oh.transform(k[:, None]), y)\n        p = m.predict_proba(oh.transform(kt[:, None]))[:, 1]\n        A.append(roc_auc_score(yt, p))\n        B.append(roc_auc_score(yt[~bt], p[~bt]))\n    print(u, round(float(np.mean(A)), 3), round(float(np.mean(B)), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\nprint("tiga ribu butir, lima fitur dengan skala berbeda sampai sepuluh ribu, regresi logistik lbfgs dengan batas seratus iterasi, rata rata sepuluh ulangan")\nprint("masukan | iterasi dipakai | porsi pelatihan yang tidak konvergen | akurasi uji")\nhasil = {"tanpa penskalaan": [], "standardisasi": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    skala = np.array([1, 10, 100, 1000, 10000.0])\n    def buat(n):\n        Z = r.normal(0, 1, (n, 5))\n        y = (Z[:, :3].sum(1) * 0.8 + r.normal(0, 1, n) > 0).astype(int)\n        return Z * skala, y\n    X, y = buat(3000)\n    Xt, yt = buat(3000)\n    for nama in hasil:\n        if nama == "standardisasi":\n            sc = StandardScaler().fit(X)\n            A, B = sc.transform(X), sc.transform(Xt)\n        else:\n            A, B = X, Xt\n        with warnings.catch_warnings(record=True) as w:\n            warnings.simplefilter("always")\n            m = LogisticRegression(max_iter=100).fit(A, y)\n        nk = int(any("converge" in str(x.message).lower() for x in w))\n        hasil[nama].append((int(m.n_iter_[0]), nk, m.score(B, yt)))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu butir, jam dalam sehari, peluang label tertinggi sekitar tengah malam dan terendah siang, rata rata sepuluh ulangan")\nprint("pengkodean jam | AUC uji")\nhasil = {"jam mentah dengan regresi logistik": [], "sinus dan kosinus dengan regresi logistik": [], "satu panas dengan regresi logistik": [], "jam mentah dengan hutan acak": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        j = r.integers(0, 24, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2.0 * np.cos(2 * np.pi * j / 24)))).astype(int)\n        return j, y\n    j, y = buat(5000)\n    jt, yt = buat(5000)\n    hasil["jam mentah dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression().fit(j[:, None], y).predict_proba(jt[:, None])[:, 1]))\n    f = lambda v: np.column_stack([np.sin(2 * np.pi * v / 24), np.cos(2 * np.pi * v / 24)])\n    hasil["sinus dan kosinus dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression().fit(f(j), y).predict_proba(f(jt))[:, 1]))\n    oh = OneHotEncoder(handle_unknown="ignore").fit(j[:, None])\n    hasil["satu panas dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(oh.transform(j[:, None]), y).predict_proba(oh.transform(jt[:, None]))[:, 1]))\n    hasil["jam mentah dengan hutan acak"].append(roc_auc_score(yt, RandomForestClassifier(60, min_samples_leaf=20, random_state=s, n_jobs=1).fit(j[:, None], y).predict_proba(jt[:, None])[:, 1]))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'

A1 = """
def minmax(x):
    if not x:
        return []
    lo, hi = min(x), max(x)
    if hi == lo:
        return [0.0 for _ in x]
    return [round((v - lo) / (hi - lo), 3) for v in x]
"""
A2 = """
def standarisasi(x):
    import math
    if not x:
        return []
    m = sum(x) / len(x)
    s = math.sqrt(sum((v - m) ** 2 for v in x) / len(x))
    if s == 0:
        return [0.0 for _ in x]
    return [round((v - m) / s, 3) for v in x]
"""
A3 = """
def skala_median(x):
    import statistics
    if not x:
        return []
    med = statistics.median(x)
    mad = statistics.median([abs(v - med) for v in x])
    if mad == 0:
        return [0.0 for _ in x]
    return [round((v - med) / mad, 3) for v in x]
"""
A4 = """
def kuantil_bin(x, k):
    n = len(x)
    urut = sorted(range(n), key=lambda i: (x[i], i))
    out = [0] * n
    for rank, i in enumerate(urut):
        out[i] = rank * k // n
    return out
"""
B1 = """
def one_hot(nilai, kategori):
    return [[1 if v == c else 0 for c in kategori] for v in nilai]
"""
B2 = """
def ordinal_urutan(nilai, urutan):
    peta = {c: i for i, c in enumerate(urutan)}
    return [peta.get(v, -1) for v in nilai]
"""
B3 = """
def bucket_hash(teks, m):
    import zlib
    return zlib.crc32(teks.encode()) % m
"""
B4 = """
def target_halus(kategori, y, m, prior):
    tot, cnt = {}, {}
    for k, v in zip(kategori, y):
        tot[k] = tot.get(k, 0) + v
        cnt[k] = cnt.get(k, 0) + 1
    return [round((tot[k] + m * prior) / (cnt[k] + m), 3) for k in kategori]
"""
C1 = """
def sin_cos_jam(jam, periode):
    import math
    a = 2 * math.pi * jam / periode
    return (round(math.sin(a), 3), round(math.cos(a), 3))
"""
C2 = """
def porsi_tak_dikenal(baru, lihat):
    if not baru:
        return None
    s = set(lihat)
    return round(sum(1 for v in baru if v not in s) / len(baru), 3)
"""
C3 = """
def skala_dengan_statistik(x, rata, simpangan):
    if simpangan == 0:
        return [0.0 for _ in x]
    return [round((v - rata) / simpangan, 3) for v in x]
"""
C4 = """
def kemencengan(x):
    n = len(x)
    if n < 2:
        return None
    m = sum(x) / n
    m2 = sum((v - m) ** 2 for v in x) / n
    if m2 == 0:
        return None
    m3 = sum((v - m) ** 3 for v in x) / n
    return round(m3 / m2 ** 1.5, 3)
"""

l1 = lesson(
    "H4-02-1",
    "Penskalaan numerik: skala fitur, pencilan, kemencengan, dan pengelompokan nilai",
    35,
    [
        "Menjelaskan model mana yang peka terhadap skala fitur",
        "Memilih penskalaan yang tahan terhadap pencilan",
        "Memakai logaritma pada fitur yang sangat miring dan membaca efeknya dengan benar",
        "Mengelompokkan nilai untuk menangkap hubungan yang bukan garis lurus"
    ],
    [
        tb("Mengapa skala penting", "Fitur numerik datang dengan skala yang sangat berbeda: umur dalam puluhan, pendapatan dalam jutaan, rasio antara nol dan satu. Sebagian model tidak peduli, sebagian lain sangat bergantung pada skala. Memahami perbedaannya menentukan kapan penskalaan wajib, kapan sekadar membantu, dan kapan tidak berpengaruh."),
        tb("Model yang peka dan yang tidak", "Model berbasis jarak, seperti k tetangga terdekat, menghitung jarak dari semua fitur sekaligus sehingga fitur berskala besar mendominasi. Model linear dengan regularisasi dan model yang dilatih dengan penurunan gradien peka terhadap skala dalam proses pelatihannya. Pohon dan hutan acak hanya melihat urutan nilai, sehingga tidak terpengaruh."),
        CC(X1, "Kode membuat satu fitur informatif berskala satu dan tiga fitur derau berskala seribu. Tiga model dinilai dengan validasi silang lima lipatan, tanpa penskalaan dan dengan standardisasi di dalam pipeline, rata rata lima ulangan.", "model_dan_skala.py"),
        tb("Membaca perbandingan", "K tetangga terdekat turun ke akurasi sekitar nol koma empat delapan delapan tanpa penskalaan, sedikit di bawah kebetulan, dan naik ke sekitar nol koma tujuh empat delapan setelah standardisasi. Regresi logistik memberi sekitar nol koma tujuh tujuh satu pada keduanya, dan hutan acak sekitar nol koma tujuh empat dua pada keduanya."),
        tb("Mengapa regresi logistik tidak berubah", "Pada contoh ini akurasi regresi logistik sama karena penyelesai yang dipakai mampu menyesuaikan koefisien dengan skala. Ia tidak berubah dalam akurasi, tetapi pada pelajaran ketiga terlihat bahwa jumlah iterasi dan konvergensinya sangat dipengaruhi skala. Regularisasi yang kuat juga membuat model linear peka skala, dan contoh ini tidak memakainya."),
        tb("Dua penskalaan umum", "Penskalaan min maks memetakan nilai ke selang nol sampai satu dengan rumus nilai dikurangi minimum dibagi rentang. Standardisasi mengurangi rata rata lalu membagi dengan simpangan baku. Keduanya memakai statistik yang dapat ditarik oleh nilai ekstrem, sehingga pencilan menjadi masalah."),
        CC(X2, "Kode membuat dua fitur informatif. Satu persen nilai fitur pertama diganti pencilan sangat besar, sedangkan fitur kedua bersih. Tiga penskalaan dibandingkan: min maks, standardisasi, dan median dengan MAD, lalu k tetangga terdekat dinilai dengan validasi silang, rata rata sepuluh ulangan.", "pencilan_skala.py"),
        tb("Membaca pencilan", "Setelah min maks, simpangan baku fitur pertama pada nilai biasa tinggal sekitar nol koma nol nol satu, artinya seluruh nilai biasa terjepit di satu titik. Standardisasi memberi sekitar nol koma nol satu dua. Median dengan MAD memberi sekitar satu koma empat tiga delapan. Akurasi masing masing sekitar nol koma tujuh empat dua, nol koma tujuh lima sembilan, dan nol koma tujuh delapan sembilan."),
        tb("Arti hasil pencilan", "Fitur yang terjepit hampir tidak berkontribusi pada jarak, sehingga model bergantung pada fitur kedua saja. Penskalaan yang memakai median dan MAD tidak terseret pencilan dan mempertahankan peran kedua fitur. Pencilan hanya satu persen, tetapi cukup menurunkan akurasi sekitar lima poin dibanding median dengan MAD."),
        tb("Kapan pencilan harus dipertahankan", "Pencilan tidak otomatis kesalahan. Nilai ekstrem kadang justru sinyal, seperti transaksi penipuan. Karena itu, pilih penskalaan yang tahan terhadap pencilan dan bukan menghapusnya, atau potong dengan batas yang ditetapkan dari data latih bila pencilan memang kesalahan pengukuran."),
        tb("Fitur yang sangat miring", "Banyak fitur seperti pendapatan, harga, atau jumlah klik menyebar sangat miring ke kanan: sebagian besar nilai kecil dan sedikit nilai sangat besar. Transformasi logaritma menekan ekor panjang itu dan sering membuat hubungan dengan label lebih mendekati garis lurus."),
        CC(X3, "Kode membuat fitur lognormal dengan peluang label yang bergantung pada logaritmanya. Regresi logistik dilatih pada nilai asli dan pada logaritma, lalu AUC, log loss, dan kemencengan dilaporkan, rata rata sepuluh ulangan.", "transformasi_log.py"),
        tb("Membaca logaritma", "Kemencengan turun dari sekitar tujuh koma enam enam tiga menjadi sekitar nol, tepatnya negatif nol koma nol nol dua. AUC sama pada kedua masukan, sekitar nol koma delapan empat tiga. Log loss membaik dari sekitar nol koma lima dua dua menjadi sekitar nol koma empat delapan delapan."),
        tb("Mengapa AUC tidak berubah", "AUC hanya melihat urutan skor. Transformasi yang menaikkan atau menurunkan nilai secara monoton pada satu fitur tidak mengubah urutan, sehingga AUC sama. Kalibrasi, yang diukur log loss, berubah karena bentuk hubungan berubah. Jangan menyimpulkan transformasi tidak berguna hanya dari AUC satu fitur."),
        tb("Hubungan yang bukan garis lurus", "Model linear hanya dapat menangkap hubungan monoton pada satu fitur. Bila label bernilai satu ketika nilai fitur jauh dari nol di kedua arah, garis lurus tidak berguna. Mengelompokkan nilai menjadi beberapa selang dan memberi tiap selang kolom sendiri membuat model linear dapat menggambar hubungan bentuk apa pun."),
        CC(X4, "Kode membuat fitur yang labelnya bernilai satu bila nilai mutlaknya besar. Regresi logistik dibandingkan pada nilai mentah, sepuluh kelompok kuantil dengan satu panas, dan nilai beserta kuadratnya, rata rata sepuluh ulangan.", "kelompok_nilai.py"),
        tb("Membaca pengelompokan", "Nilai mentah memberi AUC sekitar nol koma empat sembilan empat, tidak lebih baik dari kebetulan. Sepuluh kelompok kuantil memberi sekitar nol koma sembilan tiga delapan, dan menambahkan kuadrat memberi sekitar nol koma sembilan lima satu. Kuadrat lebih baik di sini karena bentuk sebenarnya memang simetris."),
        tb("Memilih jumlah kelompok", "Jumlah kelompok adalah pilihan. Terlalu sedikit membuang detail, terlalu banyak membuat tiap kelompok berisi sedikit butir. Kuantil menjamin tiap kelompok berisi jumlah butir yang kira kira sama, sedangkan lebar sama lebih mudah dijelaskan. Tetapkan batas kelompok dari data latih saja."),
        tb("Memilih penskalaan", "Ringkasan pilihan: pohon tidak perlu penskalaan. Model jarak dan neural network membutuhkan standardisasi atau min maks. Bila ada pencilan, pakai median dengan MAD atau transformasi logaritma. Bila hubungan bukan garis lurus, tambahkan kelompok nilai atau suku kuadrat pada model linear."),
        tb("Penskalaan dan interpretasi", "Penskalaan mengubah satuan koefisien model linear. Setelah standardisasi, koefisien berarti perubahan keluaran untuk kenaikan satu simpangan baku, sehingga koefisien antar fitur dapat dibandingkan. Tanpa standardisasi, koefisien fitur berskala besar tampak kecil walaupun fiturnya penting. Simpan statistik penskalaan agar koefisien dapat dikembalikan ke satuan asli."),
        tb("Urutan transformasi", "Bila beberapa transformasi dipakai, urutannya penting. Logaritma biasanya dilakukan lebih dulu untuk meredam ekor panjang, lalu standardisasi pada hasilnya. Membalik urutan memberi hasil yang berbeda dan statistik yang dihitung menjadi tidak bermakna. Tulis urutan itu sebagai bagian pipeline agar sama di pelatihan dan produksi."),
        tb("Nilai nol dan negatif", "Logaritma tidak terdefinisi untuk nol dan bilangan negatif. Untuk hitungan yang boleh nol, tambahkan satu sebelum logaritma. Untuk nilai yang boleh negatif, pakai transformasi lain seperti akar kubik atau transformasi simetris. Pilih satu cara dan terapkan sama di pelatihan dan produksi."),
        tb("Memeriksa hasil penskalaan", "Setelah penskalaan, periksa ringkasan sederhana: rata rata mendekati nol dan simpangan baku mendekati satu pada data latih untuk standardisasi, atau nilai minimum dan maksimum pada selang yang diharapkan untuk min maks. Pemeriksaan ini menangkap kesalahan seperti kolom yang terlewat atau satuan yang tercampur."),
        tb("Pemilihan yang pragmatis", "Tidak ada penskalaan yang terbaik untuk semua kasus. Mulailah dengan standardisasi untuk model yang peka skala, ganti ke median dengan MAD bila ada pencilan, dan bandingkan pilihan dengan validasi silang. Perbedaan yang kecil tidak perlu dikejar, karena dampak penskalaan sering lebih kecil daripada dampak fitur atau data."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk hubungan yang saya tetapkan, dan besar selisih bergantung pada pilihan itu. Pada data nyata, skala, pencilan, dan bentuk hubungan bercampur, dan penskalaan terbaik perlu dipilih dengan validasi yang jujur."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai k tetangga terdekat tanpa penskalaan; memakai min maks pada data dengan pencilan; menilai transformasi hanya dari AUC satu fitur; dan menetapkan batas kelompok dari seluruh data."),
        tb("Ringkasan pelajaran", "Model jarak peka terhadap skala, pohon tidak. Pencilan merusak min maks dan standardisasi, sedangkan median dengan MAD lebih tahan. Logaritma meredam kemencengan dan memperbaiki kalibrasi. Pengelompokan nilai membuat model linear menangkap bentuk yang bukan garis lurus."),
        E("H4-02-1-ex1", "mudah", "Tulis fungsi `minmax(x)` yang memetakan nilai ke selang nol sampai satu dengan rumus `(v - min) / (max - min)`, dibulatkan tiga desimal. Daftar kosong menghasilkan daftar kosong dan daftar konstan menghasilkan nol semua.", ST("minmax", "x"), PX("""
assert minmax([2, 4, 6]) == [0.0, 0.5, 1.0]
assert minmax([]) == []
assert minmax([5, 5]) == [0.0, 0.0]
assert minmax([1, 3]) == [0.0, 1.0]
"""), "Tangani rentang nol sebelum membagi.", X(A1)),
        E("H4-02-1-ex2", "sedang", "Tulis fungsi `standarisasi(x)` yang mengurangi rata rata dan membagi simpangan baku populasi, dibulatkan tiga desimal. Daftar kosong menghasilkan daftar kosong dan simpangan nol menghasilkan nol semua. Impor `math` di dalam fungsi.", ST("standarisasi", "x"), PX("""
assert standarisasi([1, 2, 3]) == [-1.225, 0.0, 1.225]
assert standarisasi([4, 4]) == [0.0, 0.0]
assert standarisasi([]) == []
assert standarisasi([0, 10]) == [-1.0, 1.0]
"""), "Simpangan baku populasi membagi dengan n.", X(A2)),
        E("H4-02-1-ex3", "sedang", "Tulis fungsi `skala_median(x)` yang mengurangi median lalu membagi dengan MAD, yaitu median dari selisih mutlak terhadap median, dibulatkan tiga desimal. MAD nol atau daftar kosong menghasilkan nol semua atau daftar kosong. Impor `statistics` di dalam fungsi.", ST("skala_median", "x"), PX("""
assert skala_median([1, 2, 3, 4, 100]) == [-2.0, -1.0, 0.0, 1.0, 97.0]
assert skala_median([5, 5, 5]) == [0.0, 0.0, 0.0]
assert skala_median([]) == []
assert skala_median([1, 2, 3]) == [-1.0, 0.0, 1.0]
"""), "Hitung median dua kali.", X(A3)),
        E("H4-02-1-ex4", "menantang", "Tulis fungsi `kuantil_bin(x, k)` yang memberi nomor kelompok dari nol sampai `k - 1` menurut peringkat nilai: butir berperingkat `r` dari `n` butir masuk kelompok `r * k // n`. Nilai yang sama diurutkan menurut posisi aslinya.", ST("kuantil_bin", "x, k"), PX("""
assert kuantil_bin([10, 20, 30, 40], 2) == [0, 0, 1, 1]
assert kuantil_bin([40, 10, 30, 20], 2) == [1, 0, 1, 0]
assert kuantil_bin([], 3) == []
assert kuantil_bin([5], 2) == [0]
assert kuantil_bin([1, 2, 3, 4, 5, 6], 3) == [0, 0, 1, 1, 2, 2]
"""), "Urutkan indeks menurut nilai dan posisi lalu hitung peringkat.", X(A4)),
    ],
    [
        M("Memakai k tetangga terdekat tanpa penskalaan.", "Standarkan fitur di dalam pipeline sebelum model jarak."),
        M("Memakai min maks pada data dengan pencilan.", "Pakai median dengan MAD atau potong pencilan dengan batas dari data latih."),
        M("Menyimpulkan transformasi tidak berguna karena AUC satu fitur tidak berubah.", "Periksa juga log loss dan kalibrasi."),
    ],
    [
        Q("Model mana yang tidak terpengaruh skala fitur?", ["Hutan acak", "K tetangga terdekat", "Jaringan saraf", "Regresi dengan regularisasi kuat"], 0, "Hutan acak memberi akurasi sama, sekitar nol koma tujuh empat dua, dengan dan tanpa standardisasi.", hint="Hanya urutan nilai yang dipakai."),
        Q("Mengapa min maks bermasalah dengan pencilan?", ["Pencilan menjepit nilai biasa ke selang yang sangat sempit", "Min maks mengubah label", "Ia menghapus pencilan", "Ia hanya untuk data kecil"], 0, "Simpangan baku nilai biasa setelah min maks sekitar nol koma nol nol satu.", hint="Rentang ditentukan nilai terbesar."),
        Q("Mengapa AUC sama pada fitur mentah dan logaritma?", ["Transformasi monoton pada satu fitur tidak mengubah urutan skor", "Logaritma tidak berguna", "Data terlalu kecil", "Model rusak"], 0, "AUC sama sekitar nol koma delapan empat tiga, tetapi log loss membaik dari sekitar nol koma lima dua dua ke nol koma empat delapan delapan.", hint="AUC melihat urutan."),
        Q("Bagaimana model linear menangkap hubungan yang simetris di sekitar nol?", ["Dengan kelompok nilai atau suku kuadrat", "Dengan menambah iterasi", "Dengan mengubah label", "Tidak mungkin"], 0, "AUC naik dari sekitar nol koma empat sembilan empat ke nol koma sembilan tiga delapan dengan kelompok nilai.", hint="Beri model bentuk yang bukan garis lurus."),
        Q("Dari mana batas kelompok kuantil sebaiknya ditentukan?", ["Dari data latih saja", "Dari seluruh data", "Dari data uji", "Secara acak"], 0, "Statistik apa pun yang dipelajari dari seluruh data membawa informasi uji ke pelatihan.", hint="Seperti semua statistik pra pemrosesan."),
    ],
    [
        "Model jarak peka terhadap skala, pohon tidak.",
        "Pencilan merusak min maks dan standardisasi, median dengan MAD lebih tahan.",
        "Logaritma meredam kemencengan dan memperbaiki kalibrasi.",
        "Pengelompokan nilai membuat model linear menangkap bentuk yang bukan garis lurus.",
    ],
    [],
)

l2 = lesson(
    "H4-02-2",
    "Pengkodean kategori: satu panas, kategori jarang, hashing, dan rata rata target",
    35,
    [
        "Membedakan pengkodean bilangan bulat dari satu panas",
        "Menangani kategori yang sangat banyak dan kategori jarang",
        "Memakai trik hashing dan memahami tabrakan",
        "Memakai encoding rata rata target dengan penghalusan"
    ],
    [
        tb("Kategori adalah bahasa lain", "Model menerima angka, sedangkan kota, merek, atau kode produk adalah kategori. Cara kita mengubah kategori menjadi angka menentukan apa yang dapat dipelajari model. Pilihan yang keliru memberi model urutan yang tidak ada, atau membuat fitur membengkak hingga ribuan kolom."),
        tb("Bilangan bulat lawan satu panas", "Pengkodean bilangan bulat memberi tiap kategori satu nomor. Itu menyiratkan urutan dan jarak: kategori sepuluh dianggap lebih besar dari kategori sembilan. Satu panas membuat satu kolom per kategori, bernilai satu bila butir termasuk kategori itu, sehingga tidak ada urutan semu."),
        CC(Y1, "Kode membuat tiga puluh kategori tanpa urutan alami dengan efek acak pada peluang label. Regresi logistik dengan kode bilangan bulat, regresi logistik dengan satu panas, dan hutan acak dengan kode bilangan bulat dibandingkan pada data uji, rata rata sepuluh ulangan.", "bilangan_atau_satu_panas.py"),
        tb("Membaca pengkodean", "Regresi logistik dengan kode bilangan bulat hanya mencapai AUC sekitar nol koma lima tiga sembilan, karena ia dipaksa menarik satu garis lurus melalui nomor yang tidak bermakna. Dengan satu panas, AUC sekitar nol koma tujuh dua enam. Hutan acak dengan kode bilangan bulat juga sekitar nol koma tujuh dua enam, karena pohon dapat memotong nomor berkali kali."),
        tb("Aturan pengkodean", "Kategori tanpa urutan wajib memakai satu panas untuk model linear dan jaringan saraf. Pohon dapat memakai kode bilangan bulat, dengan catatan membutuhkan kedalaman yang cukup. Pengkodean bilangan bulat hanya cocok untuk kategori yang punya urutan nyata, seperti kecil, sedang, dan besar, yang disebut ordinal."),
        tb("Kategori yang banyak dan jarang", "Satu panas pada ratusan atau ribuan kategori menghasilkan ratusan atau ribuan kolom, dan kebanyakan kategori hanya muncul beberapa kali. Cara lazim adalah menggabungkan kategori yang jarang ke satu kategori lain, dengan batas kemunculan yang dihitung dari data latih."),
        CC(Y2, "Kode membuat lima ratus kategori dengan frekuensi menurun dan efek acak. Kategori latih yang muncul kurang dari batas digabung menjadi satu kategori. Satu panas dengan abaikan kategori tak dikenal dipakai, dan jumlah kolom serta AUC uji dilaporkan, rata rata sepuluh ulangan.", "kategori_jarang.py"),
        tb("Membaca penggabungan", "Tanpa penggabungan, batas kemunculan satu, ada sekitar empat ratus delapan puluh dua kolom dan AUC sekitar nol koma enam lima tujuh. Batas lima menyisakan sekitar dua ratus dua puluh sembilan kolom dengan AUC sekitar nol koma enam empat sembilan. Batas dua puluh menyisakan sekitar empat puluh satu kolom dengan AUC sekitar nol koma enam satu enam, dan batas enam puluh sekitar dua belas kolom dengan AUC sekitar nol koma lima delapan lima."),
        tb("Menafsirkan penggabungan", "Pada simulasi ini penggabungan justru menurunkan AUC, karena setiap kategori punya efek sendiri dan menggabungkan berarti membuang informasi itu. Manfaat penggabungan bukan akurasi, melainkan ukuran dan kestabilan: lebih sedikit kolom dan tidak ada kolom yang dilatih dari satu dua butir. Pada data sungguhan dengan efek kategori jarang yang lemah, hasilnya bisa berbeda."),
        tb("Kategori yang tidak dikenal", "Di produksi akan muncul kategori yang belum pernah dilihat saat pelatihan. Pada simulasi ini, dengan batas satu, sekitar nol koma nol nol sembilan baris uji punya kategori tak dikenal. Satu panas dengan opsi mengabaikan memberi semua kolom nol pada baris itu, sehingga prediksinya hanya berasal dari bagian konstan model."),
        tb("Trik hashing", "Alternatif untuk kategori yang sangat banyak adalah hashing. Tiap kategori dipetakan oleh fungsi hash ke satu dari m ember, dan satu panas dilakukan pada ember. Jumlah kolom tetap m berapa pun jumlah kategori, dan kategori baru langsung punya ember tanpa daftar yang harus disimpan."),
        CC(Y3, "Kode membuat tiga ribu kategori dengan efek acak dan dua puluh ribu butir latih dan uji. Kategori dipetakan ke sejumlah ember dengan fungsi crc tiga puluh dua yang stabil, lalu regresi logistik dilatih dan diuji. Ember tiga ribu pada keluaran berarti tanpa hashing, satu kolom per kategori.", "hashing.py"),
        tb("Membaca hashing", "Dengan enam belas ember, hampir semua kategori berbagi ember dan AUC hanya sekitar nol koma lima satu satu. Dengan enam puluh empat ember sekitar nol koma lima dua enam, dengan dua ratus lima puluh enam ember sekitar nol koma lima empat sembilan, dan dengan seribu dua puluh empat ember sekitar nol koma enam. Tanpa hashing, AUC sekitar nol koma enam delapan."),
        tb("Tabrakan itu biaya", "Setiap ember menampung banyak kategori yang efeknya bercampur, sehingga semakin sedikit ember, semakin sedikit informasi yang bertahan. Hashing menukar akurasi dengan ukuran dan kecepatan. Gunakan fungsi hash yang stabil antar proses, seperti crc tiga puluh dua, bukan fungsi bawaan yang dapat berubah antar eksekusi."),
        tb("Rata rata target", "Cara lain untuk kategori banyak adalah mengganti tiap kategori dengan rata rata label pada kategori itu. Hasilnya satu kolom saja. Tetapi kategori dengan sedikit butir menghasilkan rata rata yang sangat berisik, dan, seperti dibahas pada modul sebelumnya, rata rata itu harus dihitung di luar lipatan agar tidak bocor."),
        CC(Y4, "Kode membuat tiga ratus kategori dengan delapan ratus butir latih. Rata rata target dihitung di luar lipatan dengan penghalusan berbagai kekuatan, yang menarik rata rata kategori ke rata rata umum. Regresi logistik diuji pada lima ribu butir, rata rata sepuluh ulangan.", "target_halus.py"),
        tb("Membaca penghalusan", "Tanpa penghalusan AUC sekitar nol koma lima sembilan tiga. Dengan kekuatan dua sekitar nol koma enam, dengan sepuluh sekitar nol koma enam nol satu, dan dengan lima puluh sekitar nol koma enam. Perbaikannya kecil, sekitar tujuh perseribu, dan hampir tidak berbeda antara dua kekuatan terbesar."),
        tb("Rumus penghalusan", "Nilai halus untuk satu kategori adalah jumlah label ditambah m kali rata rata umum, dibagi jumlah butir ditambah m. Kategori dengan sedikit butir hampir mengikuti rata rata umum, sedangkan kategori dengan banyak butir mengikuti datanya sendiri. Pada latihan di akhir pelajaran kamu menulis rumus ini."),
        tb("Memilih pengkodean", "Ringkasan pilihan: satu panas untuk kategori sedikit, ordinal untuk kategori berurutan, penggabungan kategori jarang bila ukuran penting, hashing bila kategori sangat banyak atau tidak diketahui sebelumnya, dan rata rata target halus di luar lipatan bila kategori banyak dan satu kolom ingin dipertahankan."),
        tb("Kategori ordinal sungguhan", "Beberapa kategori memang punya urutan, seperti tingkat pendidikan atau ukuran pakaian. Untuk itu, tulis urutan secara eksplisit dalam daftar dan pakai posisi pada daftar itu. Jangan biarkan pustaka mengurutkan secara alfabet, karena urutan alfabet jarang sama dengan urutan makna. Latihan kedua meminta kamu menulis pemetaan seperti itu."),
        tb("Interaksi antar kategori", "Dua kategori kadang bermakna hanya bila digabung, misalnya kota dan jenis produk. Gabungan membuat jumlah kategori melonjak, sehingga hashing atau penggabungan kategori jarang menjadi lebih penting. Periksa dulu apakah model berbasis pohon sudah menangkap interaksi itu sendiri sebelum membuat fitur gabungan."),
        tb("Frekuensi sebagai fitur", "Cara lain yang sederhana adalah mengganti kategori dengan seberapa sering ia muncul pada data latih. Fitur ini tidak memakai label sehingga tidak berisiko bocor, tetapi hanya berguna bila frekuensi memang berkaitan dengan hasil. Ia juga bergantung pada data latih, jadi simpan tabel frekuensinya untuk produksi."),
        tb("Menyimpan pemetaan", "Apa pun pengkodeannya, pemetaan kategori ke angka adalah bagian dari model. Simpan bersama model dan muat ulang di produksi. Pemetaan yang dibangun ulang dari data baru akan memberi nomor yang berbeda untuk kategori yang sama dan merusak seluruh prediksi tanpa pesan galat apa pun."),
        tb("Memantau kategori baru", "Hitung porsi baris produksi yang punya kategori tak dikenal dan pantau dari waktu ke waktu. Kenaikan porsi itu tanda bahwa data berubah, misalnya produk baru atau kota baru. Pelajaran ketiga menunjukkan bahwa angka akurasi keseluruhan dapat menyembunyikan masalah ini."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan efek kategori yang saya tetapkan dan label yang hanya bergantung pada kategori. Pengaruh penghalusan sangat kecil pada contoh ini, dan tidak boleh dibaca sebagai bukti bahwa penghalusan tidak berguna pada data lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai kode bilangan bulat untuk kategori tanpa urutan pada model linear; mengira penggabungan kategori jarang pasti menaikkan akurasi; memakai fungsi hash yang berubah antar proses; dan menghitung rata rata target pada seluruh data pelatihan tanpa lipatan."),
        tb("Ringkasan pelajaran", "Satu panas mencegah urutan semu. Penggabungan kategori jarang mengurangi ukuran dengan biaya informasi. Hashing menetapkan jumlah kolom dengan biaya tabrakan. Rata rata target halus menaikkan sedikit kestabilan bila dihitung di luar lipatan."),
        E("H4-02-2-ex1", "mudah", "Tulis fungsi `one_hot(nilai, kategori)` yang mengembalikan, untuk tiap nilai, daftar nol dan satu dengan satu pada posisi kategori yang sama dengan nilai itu. Nilai yang tidak ada di `kategori` menghasilkan nol semua.", ST("one_hot", "nilai, kategori"), PX("""
assert one_hot(['a', 'c', 'z'], ['a', 'b', 'c']) == [[1, 0, 0], [0, 0, 1], [0, 0, 0]]
assert one_hot([], ['a']) == []
assert one_hot(['b'], ['a', 'b']) == [[0, 1]]
"""), "Bandingkan tiap nilai dengan tiap kategori.", X(B1)),
        E("H4-02-2-ex2", "sedang", "Tulis fungsi `ordinal_urutan(nilai, urutan)` yang memetakan tiap nilai ke posisinya pada daftar `urutan`, dan `-1` bila tidak ada.", ST("ordinal_urutan", "nilai, urutan"), PX("""
assert ordinal_urutan(['sedang', 'kecil', 'besar'], ['kecil', 'sedang', 'besar']) == [1, 0, 2]
assert ordinal_urutan(['x'], ['a']) == [-1]
assert ordinal_urutan([], ['a']) == []
"""), "Buat kamus dari nilai ke posisi.", X(B2)),
        E("H4-02-2-ex3", "sedang", "Tulis fungsi `bucket_hash(teks, m)` yang mengembalikan `zlib.crc32(teks.encode()) % m`. Impor `zlib` di dalam fungsi.", ST("bucket_hash", "teks, m"), PX("""
assert bucket_hash('kat1', 16) == 1
assert bucket_hash('kat2', 16) == 11
assert bucket_hash('', 7) == 0
assert bucket_hash('kat1', 1) == 0
"""), "Ubah teks menjadi bytes sebelum crc.", X(B3)),
        E("H4-02-2-ex4", "menantang", "Tulis fungsi `target_halus(kategori, y, m, prior)` yang untuk tiap baris mengembalikan `(jumlah y kategori + m * prior) / (banyak butir kategori + m)`, dibulatkan tiga desimal. Hitung dari seluruh data yang diberikan.", ST("target_halus", "kategori, y, m, prior"), PX("""
assert target_halus(['a', 'a', 'b'], [1, 0, 1], 2, 0.5) == [0.5, 0.5, 0.667]
assert target_halus([], [], 2, 0.5) == []
assert target_halus(['a'], [1], 0, 0.5) == [1.0]
assert target_halus(['a', 'a'], [1, 1], 10, 0.2) == [0.333, 0.333]
"""), "Kumpulkan jumlah dan banyak butir per kategori dulu.", X(B4)),
    ],
    [
        M("Memakai kode bilangan bulat untuk kategori tanpa urutan pada model linear.", "Pakai satu panas, atau ordinal hanya bila urutannya nyata."),
        M("Menganggap penggabungan kategori jarang pasti menaikkan akurasi.", "Ukur dengan validasi, dan lihat manfaat pada ukuran dan kestabilan."),
        M("Memakai fungsi hash yang berubah antar proses.", "Pakai fungsi hash yang stabil seperti crc tiga puluh dua."),
    ],
    [
        Q("Mengapa regresi logistik dengan kode bilangan bulat buruk untuk kategori tanpa urutan?", ["Ia menyiratkan urutan dan jarak yang tidak ada", "Kode terlalu besar", "Label berubah", "Tidak ada kolom"], 0, "AUC hanya sekitar nol koma lima tiga sembilan lawan sekitar nol koma tujuh dua enam dengan satu panas.", hint="Nomor bukan ukuran."),
        Q("Apa efek menggabungkan kategori jarang pada simulasi ini?", ["AUC turun karena informasi kategori hilang", "AUC naik tajam", "Tidak berubah", "Kolom bertambah"], 0, "AUC turun dari sekitar nol koma enam lima tujuh ke sekitar nol koma lima delapan lima dengan batas enam puluh.", hint="Setiap kategori punya efek."),
        Q("Apa biaya hashing dengan sedikit ember?", ["Banyak kategori berbagi ember sehingga informasi bercampur", "Model menjadi tidak stabil", "Data hilang", "Label berubah"], 0, "Dengan enam belas ember AUC hanya sekitar nol koma lima satu satu.", hint="Tabrakan."),
        Q("Apa yang dilakukan penghalusan pada rata rata target?", ["Menarik kategori yang jarang mendekati rata rata umum", "Menghapus kategori", "Mengubah label", "Menambah kolom"], 0, "Rumusnya jumlah label ditambah m kali rata rata umum dibagi banyak butir ditambah m.", hint="Kategori kecil berisik."),
        Q("Mengapa fungsi hash bawaan sebaiknya dihindari untuk produksi?", ["Hasilnya dapat berubah antar proses", "Terlalu lambat", "Menghasilkan bilangan negatif saja", "Tidak mendukung teks"], 0, "Ember yang berubah antar proses membuat fitur pelatihan dan produksi berbeda.", hint="Stabilitas."),
    ],
    [
        "Satu panas mencegah urutan semu pada kategori.",
        "Penggabungan kategori jarang mengurangi ukuran dengan biaya informasi.",
        "Hashing menetapkan jumlah kolom dengan biaya tabrakan.",
        "Rata rata target halus dihitung di luar lipatan.",
    ],
    [],
)

l3 = lesson(
    "H4-02-3",
    "Penskalaan dan pengkodean di produksi: statistik tetap, kategori baru, konvergensi, dan fitur siklik",
    35,
    [
        "Memakai statistik penskalaan tetap dari data latih di produksi",
        "Memantau kategori baru yang tidak dikenal model",
        "Menjelaskan mengapa skala memengaruhi konvergensi pelatihan",
        "Mengkodekan fitur siklik seperti jam dengan sinus dan kosinus"
    ],
    [
        tb("Dari notebook ke produksi", "Dua pelajaran sebelumnya membahas pilihan penskalaan dan pengkodean saat bereksperimen. Di produksi, pertanyaannya berubah: statistik apa yang dipakai, apa yang terjadi saat kategori baru datang, dan bagaimana fitur yang berulang seperti jam dikodekan. Keputusan kecil ini sering menjadi sumber selisih antara pelatihan dan produksi."),
        tb("Statistik penskalaan tetap", "Di produksi, rata rata dan simpangan baku untuk standardisasi harus berasal dari data latih dan disimpan bersama model. Godaannya adalah menghitung ulang statistik pada tiap kelompok data baru. Cara itu tampak adaptif, tetapi menghilangkan informasi tentang pergeseran dan mengubah arti angka yang diterima model."),
        CC(Z1, "Kode melatih regresi logistik pada satu fitur dengan statistik penskalaan dari data latih. Dua kejadian produksi disimulasikan: sensor yang bergeser tiga satuan tanpa mengubah label, dan porsi positif yang memang naik. Penskalaan memakai statistik latih atau dihitung ulang pada kelompok baru, dan akurasi serta rata rata peluang prediksi dilaporkan, rata rata sepuluh ulangan.", "statistik_tetap.py"),
        tb("Membaca sensor yang bergeser", "Saat sensor bergeser dan label tidak berubah, statistik latih membuat model hampir selalu memprediksi positif: rata rata peluang sekitar nol koma sembilan enam lima padahal porsi positif sebenarnya sekitar nol koma lima nol tiga, dan akurasi hanya sekitar nol koma lima satu lima. Menghitung ulang statistik memulihkan akurasi ke sekitar nol koma delapan empat dua."),
        tb("Membaca kenaikan positif sungguhan", "Saat porsi positif memang naik ke sekitar nol koma delapan, statistik latih memberi akurasi sekitar nol koma delapan empat dengan rata rata peluang sekitar nol koma enam enam lima, yang mengikuti kenaikan walaupun belum penuh. Menghitung ulang statistik menghapus kenaikan itu: rata rata peluang tinggal sekitar nol koma lima dua dua dan akurasi turun ke sekitar nol koma tujuh satu delapan."),
        tb("Dua sisi satu koin", "Menghitung ulang statistik membantu bila pergeseran adalah gangguan, dan merugikan bila pergeseran adalah sinyal. Model tidak bisa membedakan keduanya dari data saja. Karena itu, pergeseran sebaiknya dipantau dan dijelaskan oleh orang, bukan ditutup otomatis oleh penskalaan ulang."),
        tb("Memantau statistik fitur", "Simpan statistik latih, lalu pantau rata rata, simpangan baku, dan kemencengan tiap fitur pada data produksi. Perubahan besar adalah peringatan dini. Pada latihan di akhir pelajaran kamu menulis penskalaan dengan statistik yang diberikan, dan penghitungan kemencengan untuk pemantauan."),
        tb("Kategori baru", "Satu panas dengan opsi mengabaikan kategori tak dikenal tidak menimbulkan galat saat kategori baru datang, sehingga masalahnya diam diam. Baris dengan kategori baru mendapat prediksi yang hanya berasal dari bagian konstan model."),
        CC(Z2, "Kode melatih regresi logistik satu panas pada seratus lima puluh kategori. Pada produksi, porsi baris yang berasal dari lima puluh kategori baru bervariasi: nol, sepuluh, dan tiga puluh persen. AUC seluruh baris dan AUC baris dengan kategori dikenal dilaporkan, rata rata sepuluh ulangan.", "kategori_baru.py"),
        tb("Membaca kategori baru", "Tanpa kategori baru, AUC sekitar nol koma tujuh dua tiga. Dengan sepuluh persen, AUC seluruh baris turun ke sekitar nol koma tujuh satu satu, dan dengan tiga puluh persen ke sekitar nol koma enam delapan. Baris dengan kategori dikenal tetap sekitar nol koma tujuh dua empat sampai nol koma tujuh dua lima, tidak berubah."),
        tb("Mengapa pemecahan itu penting", "Angka keseluruhan turun hanya karena campuran baris berubah, bukan karena model memburuk pada baris yang ia kenal. Baris dengan kategori baru mendapat prediksi yang sama untuk semuanya, sehingga tidak dapat dibedakan satu sama lain. Pantau porsi kategori baru dan lacak metrik terpisah untuk baris dikenal dan baris baru."),
        tb("Tindakan untuk kategori baru", "Beberapa pilihan: gunakan kategori cadangan yang dilatih dari kategori jarang, pakai fitur lain yang mendeskripsikan kategori, atau latih ulang model secara berkala. Apa pun pilihannya, tetapkan sebelumnya dan catat, supaya perilaku model pada kategori baru tidak menjadi kejutan."),
        tb("Skala dan konvergensi", "Skala juga memengaruhi seberapa cepat model linear dilatih. Penyelesai berbasis gradien bergerak pelan bila fitur berskala sangat berbeda, dan dapat berhenti sebelum konvergen bila batas iterasi tercapai. Pelatihan yang tidak konvergen menghasilkan model yang berbeda setiap kali kondisi sedikit berubah."),
        CC(Z3, "Kode membuat lima fitur dengan skala dari satu sampai sepuluh ribu. Regresi logistik dengan batas seratus iterasi dilatih tanpa penskalaan dan dengan standardisasi, lalu iterasi, porsi pelatihan yang tidak konvergen, dan akurasi uji dilaporkan, rata rata sepuluh ulangan.", "konvergensi.py"),
        tb("Membaca konvergensi", "Tanpa penskalaan, pelatihan memakai rata rata sekitar sembilan puluh satu iterasi dan sekitar separuh pelatihan tidak konvergen. Dengan standardisasi, rata rata sekitar tujuh iterasi dan semuanya konvergen. Akurasi uji sama, sekitar nol koma tujuh sembilan sembilan, pada keduanya."),
        tb("Arti hasil konvergensi", "Pada contoh ini akurasi tidak berubah, jadi penskalaan hanya menghemat waktu dan menghilangkan peringatan. Tetapi pada kondisi lain, model yang berhenti sebelum konvergen bisa lebih buruk. Peringatan konvergensi sebaiknya diperlakukan sebagai galat, bukan diabaikan."),
        tb("Fitur siklik", "Jam, hari dalam minggu, dan bulan berulang: jam dua puluh tiga dan jam nol sebenarnya bersebelahan. Bila jam dimasukkan sebagai angka biasa, model linear menganggap keduanya berjauhan. Pengkodean sinus dan kosinus menempatkan jam pada lingkaran sehingga jarak antar jam mengikuti kenyataan."),
        CC(Z4, "Kode membuat lima ribu butir dengan peluang label tertinggi sekitar tengah malam dan terendah siang. Regresi logistik dibandingkan pada jam mentah, sinus dan kosinus, dan satu panas, ditambah hutan acak pada jam mentah, rata rata sepuluh ulangan.", "jam_siklik.py"),
        tb("Membaca fitur siklik", "Jam mentah dengan regresi logistik hanya mencapai AUC sekitar nol koma lima tiga. Sinus dan kosinus mencapai sekitar nol koma delapan dua enam, satu panas sekitar nol koma delapan dua lima, dan hutan acak pada jam mentah sekitar nol koma delapan dua lima."),
        tb("Memilih untuk fitur siklik", "Sinus dan kosinus memakai dua kolom dan menjamin kelancaran antar jam. Satu panas memakai dua puluh empat kolom dan lebih fleksibel bila pola berubah mendadak, misalnya jam buka toko. Pohon menangani jam mentah tanpa perubahan apa pun. Pilih menurut model yang dipakai."),
        tb("Satu kode untuk pelatihan dan produksi", "Cara paling andal menjaga konsistensi adalah memakai objek pipeline yang sama untuk pelatihan dan produksi: penskalaan, pengkodean, dan model disimpan sebagai satu kesatuan. Menulis ulang penskalaan di layanan produksi dengan tangan hampir selalu menimbulkan selisih kecil seperti pembulatan, urutan kolom, atau nilai kosong yang diperlakukan berbeda."),
        tb("Urutan kolom dan tipe", "Selisih yang sering terlewat adalah urutan kolom dan tipe data. Model yang dilatih pada kolom dengan urutan tertentu akan memberi hasil keliru bila produksi mengirim kolom dalam urutan lain, kadang tanpa galat. Simpan daftar nama kolom bersama model dan periksa kecocokannya setiap kali model memprediksi."),
        tb("Nilai kosong di produksi", "Pelatihan dan produksi harus memperlakukan nilai kosong dengan cara yang sama. Bila saat pelatihan nilai kosong diisi dengan median, produksi harus memakai median yang sama dari data latih. Kolom yang tidak pernah kosong saat pelatihan tetapi sering kosong di produksi adalah tanda lain bahwa sumber data berubah."),
        tb("Menguji dengan contoh tetap", "Simpan beberapa baris contoh beserta keluaran yang diharapkan dari seluruh pipeline, lalu jalankan uji otomatis pada tiap versi model. Bila keluaran berbeda lebih dari toleransi kecil, ada perubahan pada penskalaan, pengkodean, atau model yang perlu dijelaskan sebelum dipasang."),
        tb("Pembaruan statistik yang disengaja", "Statistik penskalaan tetap bukan berarti tidak pernah berubah. Saat model dilatih ulang, statistik dihitung ulang dari data latih yang baru dan disimpan sebagai versi baru bersama model. Perubahan itu disengaja, terdokumentasi, dan dilakukan bersama pelatihan, bukan diam diam pada tiap kelompok data produksi."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk pergeseran dan pola jam yang saya tetapkan. Perbandingan penskalaan ulang berlaku untuk dua jenis pergeseran yang dibuat sederhana, dan pada data nyata pergeseran bisa campuran keduanya."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menghitung ulang statistik penskalaan pada data produksi; mengabaikan kategori baru yang diam diam mendapat prediksi konstan; mengabaikan peringatan konvergensi; dan memasukkan jam atau bulan sebagai angka biasa pada model linear."),
        tb("Ringkasan pelajaran", "Statistik penskalaan tetap berasal dari data latih dan disimpan. Kategori baru dipantau terpisah dari kategori dikenal. Penskalaan membantu konvergensi pelatihan. Fitur siklik dikodekan dengan sinus dan kosinus atau satu panas."),
        E("H4-02-3-ex1", "mudah", "Tulis fungsi `sin_cos_jam(jam, periode)` yang mengembalikan tuple `(sin, cos)` dari sudut `2 * pi * jam / periode`, tiap nilai dibulatkan tiga desimal. Impor `math` di dalam fungsi.", ST("sin_cos_jam", "jam, periode"), PX("""
assert sin_cos_jam(0, 24) == (0.0, 1.0)
assert sin_cos_jam(6, 24) == (1.0, 0.0)
assert sin_cos_jam(12, 24) == (0.0, -1.0)
assert sin_cos_jam(3, 12) == (1.0, 0.0)
"""), "Hitung sudut dulu lalu sinus dan kosinus.", X(C1)),
        E("H4-02-3-ex2", "sedang", "Tulis fungsi `porsi_tak_dikenal(baru, lihat)` yang mengembalikan porsi nilai pada `baru` yang tidak ada di `lihat`, dibulatkan tiga desimal. Daftar `baru` kosong menghasilkan `None`.", ST("porsi_tak_dikenal", "baru, lihat"), PX("""
assert porsi_tak_dikenal(['a', 'b', 'c', 'd'], ['a', 'b']) == 0.5
assert porsi_tak_dikenal([], ['a']) is None
assert porsi_tak_dikenal(['a'], ['a']) == 0.0
"""), "Ubah lihat menjadi himpunan agar pencarian cepat.", X(C2)),
        E("H4-02-3-ex3", "sedang", "Tulis fungsi `skala_dengan_statistik(x, rata, simpangan)` yang mengembalikan `(v - rata) / simpangan` untuk tiap nilai, dibulatkan tiga desimal. Simpangan nol menghasilkan nol semua.", ST("skala_dengan_statistik", "x, rata, simpangan"), PX("""
assert skala_dengan_statistik([1, 2, 3], 2, 1) == [-1.0, 0.0, 1.0]
assert skala_dengan_statistik([5], 5, 0) == [0.0]
assert skala_dengan_statistik([], 0, 1) == []
assert skala_dengan_statistik([10], 4, 3) == [2.0]
"""), "Statistik berasal dari argumen, bukan dari x.", X(C3)),
        E("H4-02-3-ex4", "menantang", "Tulis fungsi `kemencengan(x)` yang mengembalikan momen ketiga terpusat dibagi momen kedua terpusat pangkat satu setengah, dengan momen dibagi `n`, dibulatkan tiga desimal. Kembalikan `None` bila kurang dari dua nilai atau variansnya nol.", ST("kemencengan", "x"), PX("""
assert kemencengan([1, 2, 3]) == 0.0
assert kemencengan([1, 1, 10]) == 0.707
assert kemencengan([5]) is None
assert kemencengan([2, 2]) is None
"""), "Hitung rata rata, momen kedua, lalu momen ketiga.", X(C4)),
    ],
    [
        M("Menghitung ulang statistik penskalaan pada data produksi.", "Pakai statistik latih yang disimpan dan pantau pergeserannya."),
        M("Membiarkan kategori baru diam diam mendapat prediksi konstan.", "Pantau porsinya dan lacak metrik terpisah."),
        M("Memasukkan jam atau bulan sebagai angka biasa pada model linear.", "Kodekan dengan sinus dan kosinus atau satu panas."),
    ],
    [
        Q("Mengapa menghitung ulang statistik pada data produksi berbahaya?", ["Ia menghapus pergeseran yang mungkin sinyal nyata", "Terlalu cepat", "Menambah label", "Mengubah model"], 0, "Saat positif memang naik, penskalaan ulang menurunkan rata rata peluang ke sekitar nol koma lima dua dua dan akurasi ke sekitar nol koma tujuh satu delapan.", hint="Sinyal atau gangguan."),
        Q("Mengapa AUC seluruh baris turun saat kategori baru bertambah?", ["Campuran baris berubah dan baris baru mendapat prediksi yang sama", "Model rusak pada baris dikenal", "Label berubah", "Fitur hilang"], 0, "AUC baris dikenal tetap sekitar nol koma tujuh dua empat sampai nol koma tujuh dua lima.", hint="Pecah per kelompok."),
        Q("Apa dampak penskalaan pada contoh konvergensi?", ["Iterasi turun dari sekitar sembilan puluh satu ke sekitar tujuh dan semua pelatihan konvergen", "Akurasi naik tajam", "Model menjadi tidak linear", "Label seimbang"], 0, "Akurasi uji sama sekitar nol koma tujuh sembilan sembilan.", hint="Kecepatan, bukan akurasi."),
        Q("Mengapa jam mentah buruk untuk regresi logistik pada contoh ini?", ["Jam dua puluh tiga dan nol bersebelahan tetapi tampak berjauhan", "Jam terlalu kecil", "Label tidak biner", "Jam harus bulat"], 0, "AUC sekitar nol koma lima tiga lawan sekitar nol koma delapan dua enam dengan sinus dan kosinus.", hint="Sifat berulang."),
        Q("Apa yang harus dilakukan terhadap peringatan konvergensi?", ["Perlakukan sebagai galat dan perbaiki skala atau iterasi", "Abaikan", "Hapus fitur", "Ganti label"], 0, "Tanpa penskalaan sekitar separuh pelatihan tidak konvergen.", hint="Pelatihan belum selesai."),
    ],
    [
        "Statistik penskalaan tetap berasal dari data latih dan disimpan.",
        "Kategori baru dipantau terpisah dari kategori dikenal.",
        "Penskalaan membantu konvergensi pelatihan.",
        "Fitur siklik dikodekan dengan sinus dan kosinus atau satu panas.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 4"}]
write_module("H4", 2, "Scaling dan encoding", 105, [
    "Memilih penskalaan numerik yang sesuai dengan model dan pencilan",
    "Memilih pengkodean kategori dan menangani kategori jarang dan banyak",
    "Menerapkan penskalaan dan pengkodean secara konsisten di produksi"
], [l1, l2, l3], video, REF)
