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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("dua model, regresi logistik dan hutan acak, pada data dengan hubungan campuran linear dan non linear, tiga skema perbandingan, AUC uji, rata rata sepuluh ulangan")\nprint("skema | regresi logistik | hutan acak | pemenang menurut rata rata")\nres = {"keduanya bawaan": [], "hutan disetel, logistik bawaan": [], "keduanya disetel dengan usaha sama": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X @ np.array([1.0, 0.7, 0.5, 0, 0, 0]) + 1.2 * np.sin(2 * X[:, 3]) + 0.8 * (X[:, 4] > 0.5)\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(300)\n    Xv, yv = buat(1000)\n    Xt, yt = buat(3000)\n    def auc(m):\n        return roc_auc_score(yt, m.predict_proba(Xt)[:, 1])\n    lr0 = LogisticRegression(max_iter=1000).fit(X, y)\n    rf0 = RandomForestClassifier(40, random_state=s, n_jobs=1).fit(X, y)\n    def best_rf():\n        c = [RandomForestClassifier(40, min_samples_leaf=l, max_features=f, random_state=s, n_jobs=1).fit(X, y) for l in (1, 3, 10) for f in (0.3, 0.6)]\n        return max(c, key=lambda m: roc_auc_score(yv, m.predict_proba(Xv)[:, 1]))\n    def best_lr():\n        c = [LogisticRegression(C=cc, max_iter=1000).fit(X, y) for cc in (0.01, 0.1, 1, 10, 100, 1000)]\n        return max(c, key=lambda m: roc_auc_score(yv, m.predict_proba(Xv)[:, 1]))\n    b_rf, b_lr = best_rf(), best_lr()\n    res["keduanya bawaan"].append((auc(lr0), auc(rf0)))\n    res["hutan disetel, logistik bawaan"].append((auc(lr0), auc(b_rf)))\n    res["keduanya disetel dengan usaha sama"].append((auc(b_lr), auc(b_rf)))\nfor k, v in res.items():\n    a, b = np.mean(v, axis=0)\n    print(k, round(float(a), 3), round(float(b), 3), "hutan acak" if b > a else "regresi logistik")\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("tiga data dengan struktur berbeda, empat keluarga model dengan pengaturan bawaan, AUC uji, rata rata sepuluh ulangan")\nprint("data | regresi logistik | tetangga terdekat | hutan acak | boosting")\ndef d_linear(r, n):\n    X = r.normal(0, 1, (n, 5))\n    return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.5, 1, 0.5, 0, 0]))))).astype(int)\ndef d_xor(r, n):\n    X = r.normal(0, 1, (n, 5))\n    return X, (r.random(n) < 1 / (1 + np.exp(-3 * X[:, 0] * X[:, 1]))).astype(int)\ndef d_jarak(r, n):\n    X = r.normal(0, 1, (n, 2))\n    return X, (r.random(n) < 1 / (1 + np.exp(-3 * (1.2 - np.sqrt((X ** 2).sum(1)))))).astype(int)\nfor nama, f in (("linear", d_linear), ("interaksi silang", d_xor), ("lingkaran", d_jarak)):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        X, y = f(r, 600)\n        Xt, yt = f(r, 4000)\n        ms = [LogisticRegression(max_iter=1000), KNeighborsClassifier(25), RandomForestClassifier(60, min_samples_leaf=3, random_state=s, n_jobs=1), GradientBoostingClassifier(n_estimators=60, max_depth=2, random_state=s)]\n        res.append([roc_auc_score(yt, m.fit(X, y).predict_proba(Xt)[:, 1]) for m in ms])\n    print(nama, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("hubungan sangat non linear tetapi sederhana bagi pohon, regresi logistik lawan hutan acak menurut ukuran data latih, AUC uji, rata rata sepuluh ulangan")\nprint("jumlah butir latih | regresi logistik | hutan acak | selisih hutan dikurangi logistik")\nfor n in (50, 150, 500, 1500, 5000):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 6))\n            z = 2.5 * np.sin(2 * X[:, 0]) + 2.0 * (X[:, 1] > 0) * (X[:, 2] > 0) - 0.5\n            return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(n)\n        Xt, yt = buat(4000)\n        a = roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X, y).predict_proba(Xt)[:, 1])\n        b = roc_auc_score(yt, RandomForestClassifier(40, min_samples_leaf=3, random_state=s, n_jobs=1).fit(X, y).predict_proba(Xt)[:, 1])\n        res.append((a, b, b - a))\n    print(n, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import HuberRegressor, LinearRegression\nprint("regresi linear kuadrat terkecil lawan regresi Huber pada data dengan sebagian label berupa pencilan besar, galat absolut median dan rata rata pada data uji bersih, rata rata dua puluh ulangan")\nprint("porsi pencilan pada data latih | MAE kuadrat terkecil | MAE Huber | kemiringan kuadrat terkecil | kemiringan Huber (sebenarnya dua)")\nfor q in (0.0, 0.05, 0.15, 0.3):\n    res = []\n    for s in range(20):\n        r = np.random.default_rng(s)\n        X = r.normal(0, 1, (500, 1))\n        y = 2 * X[:, 0] + r.normal(0, 0.5, 500)\n        k = r.random(500) < q\n        y = np.where(k, y + r.choice([-1, 1], 500) * r.uniform(10, 30, 500), y)\n        Xt = r.normal(0, 1, (2000, 1))\n        yt = 2 * Xt[:, 0] + r.normal(0, 0.5, 2000)\n        a = LinearRegression().fit(X, y)\n        b = HuberRegressor(max_iter=500).fit(X, y)\n        res.append((np.mean(np.abs(yt - a.predict(Xt))), np.mean(np.abs(yt - b.predict(Xt))), a.coef_[0], b.coef_[0]))\n    print(q, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("dua tim memilih model dari konfigurasi yang diambil dari kumpulan yang sama, yaitu regresi logistik pada enam fitur acak dari dua puluh, tim favorit mencoba dua puluh konfigurasi dan tim lain hanya satu, lalu skema usaha sama dengan keduanya dua puluh, selisih skor validasi lawan selisih skor uji, rata rata seratus ulangan")\nprint("skema | selisih validasi favorit dikurangi lain | selisih uji favorit dikurangi lain | porsi ulangan favorit tampak menang pada validasi")\nres = {"usaha tidak sama": [], "usaha sama": []}\nfor s in range(100):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 20))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(X[:, :4] @ np.array([1.0, 0.8, 0.6, 0.4]))))).astype(int)\n    X, y = buat(300)\n    Xv, yv = buat(300)\n    Xt, yt = buat(4000)\n    def coba(k):\n        out = []\n        for _ in range(k):\n            c = r.choice(20, 6, replace=False)\n            m = LogisticRegression(max_iter=500).fit(X[:, c], y)\n            out.append((roc_auc_score(yv, m.predict_proba(Xv[:, c])[:, 1]), roc_auc_score(yt, m.predict_proba(Xt[:, c])[:, 1])))\n        return max(out)\n    f = coba(20)\n    for nama, k in (("usaha tidak sama", 1), ("usaha sama", 20)):\n        o = coba(k)\n        res[nama].append((f[0] - o[0], f[1] - o[1]))\nfor k, v in res.items():\n    v = np.array(v)\n    print(k, round(float(v[:, 0].mean()), 3), round(float(v[:, 1].mean()), 3), round(float((v[:, 0] > 0).mean()), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import StratifiedKFold, train_test_split\nfrom sklearn.metrics import roc_auc_score\nprint("dua model dengan selisih nyata kecil, seberapa sering satu pemisahan latih uji membalik urutan, lawan validasi silang lima lipatan, tiga ratus butir, empat puluh ulangan data")\nr0 = np.random.default_rng(0)\ncnt = {"satu pemisahan": 0, "validasi silang lima lipatan": 0}\nsel = []\nfor s in range(40):\n    r = np.random.default_rng(s)\n    X = r.normal(0, 1, (300, 6))\n    z = X @ np.array([1.0, 0.8, 0.5, 0.3, 0, 0]) + 0.6 * np.sin(2 * X[:, 4])\n    y = (r.random(300) < 1 / (1 + np.exp(-z))).astype(int)\n    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=s, stratify=y)\n    a = roc_auc_score(yb, LogisticRegression(max_iter=1000).fit(Xa, ya).predict_proba(Xb)[:, 1])\n    b = roc_auc_score(yb, RandomForestClassifier(20, min_samples_leaf=3, random_state=s, n_jobs=1).fit(Xa, ya).predict_proba(Xb)[:, 1])\n    cnt["satu pemisahan"] += int(a > b)\n    da, db = [], []\n    for tr, te in StratifiedKFold(5, shuffle=True, random_state=s).split(X, y):\n        da.append(roc_auc_score(y[te], LogisticRegression(max_iter=1000).fit(X[tr], y[tr]).predict_proba(X[te])[:, 1]))\n        db.append(roc_auc_score(y[te], RandomForestClassifier(20, min_samples_leaf=3, random_state=s, n_jobs=1).fit(X[tr], y[tr]).predict_proba(X[te])[:, 1]))\n    cnt["validasi silang lima lipatan"] += int(np.mean(da) > np.mean(db))\n    sel.append(np.mean(da) - np.mean(db))\nprint("porsi ulangan tempat regresi logistik tampak lebih baik dari hutan acak")\nfor k, v in cnt.items():\n    print(k, round(v / 40, 3))\nprint("selisih rata rata dari validasi silang", round(float(np.mean(sel)), 3), "simpangan baku antar ulangan", round(float(np.std(sel)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("biaya prediksi dihitung sebagai jumlah operasi deterministik, bukan waktu, untuk hutan acak dengan jumlah pohon berbeda lawan regresi logistik, AUC uji, rata rata sepuluh ulangan")\nprint("model | jumlah operasi per prediksi | AUC uji")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 8))\n        z = X[:, :4] @ np.array([1.0, 0.8, 0.5, 0.3]) + 1.0 * np.sin(2 * X[:, 4])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(1500)\n    Xt, yt = buat(3000)\n    lr = LogisticRegression(max_iter=1000).fit(X, y)\n    res.setdefault("regresi logistik", []).append((9, roc_auc_score(yt, lr.predict_proba(Xt)[:, 1])))\n    for t in (1, 5, 25, 100):\n        rf = RandomForestClassifier(t, min_samples_leaf=5, random_state=s, n_jobs=1).fit(X, y)\n        ind, ptr = rf.decision_path(Xt[:300])\n        ops = ind.sum() / 300\n        res.setdefault("hutan acak " + str(t) + " pohon", []).append((ops, roc_auc_score(yt, rf.predict_proba(Xt)[:, 1])))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import log_loss, roc_auc_score\nprint("tiga model dengan kemampuan pembeda dan kalibrasi berbeda, galat kalibrasi diharapkan dengan sepuluh keranjang sama lebar, log loss, dan AUC, rata rata sepuluh ulangan")\nprint("model | AUC | log loss | galat kalibrasi diharapkan")\ndef ece(p, y, b=10):\n    k = np.minimum((p * b).astype(int), b - 1)\n    t = 0.0\n    for i in range(b):\n        m = k == i\n        if m.any():\n            t += m.mean() * abs(p[m].mean() - y[m].mean())\n    return t\nres = {"regresi logistik": [], "hutan acak": [], "hutan acak daun besar": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.5])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(1500)\n    Xt, yt = buat(5000)\n    for k, m in (("regresi logistik", LogisticRegression(max_iter=1000)), ("hutan acak", RandomForestClassifier(60, min_samples_leaf=1, random_state=s, n_jobs=1)), ("hutan acak daun besar", RandomForestClassifier(60, min_samples_leaf=40, random_state=s, n_jobs=1))):\n        p = m.fit(X, y).predict_proba(Xt)[:, 1]\n        res[k].append((roc_auc_score(yt, p), log_loss(yt, np.clip(p, 1e-3, 1 - 1e-3)), ece(p, yt)))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import HistGradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("nilai hilang yang informatif, label lebih sering positif bila fitur hilang, regresi logistik dengan imputasi rata rata lawan dengan penanda hilang lawan boosting yang menangani nilai hilang secara bawaan, AUC uji, rata rata sepuluh ulangan")\nprint("model | AUC uji")\nres = {"logistik imputasi rata rata": [], "logistik imputasi dan penanda": [], "boosting bawaan hilang": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 4))\n        hil = r.random(n) < 0.3\n        z = X @ np.array([1.0, 0.7, 0.4, 0.0]) + 1.5 * hil\n        y = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        Xh = X.copy()\n        Xh[hil, 0] = np.nan\n        return Xh, y, hil\n    X, y, h = buat(3000)\n    Xt, yt, ht = buat(5000)\n    mu = np.nanmean(X[:, 0])\n    def imp(A):\n        B = A.copy()\n        B[np.isnan(B[:, 0]), 0] = mu\n        return B\n    def pen(A):\n        return np.column_stack([imp(A), np.isnan(A[:, 0]).astype(float)])\n    res["logistik imputasi rata rata"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(imp(X), y).predict_proba(imp(Xt))[:, 1]))\n    res["logistik imputasi dan penanda"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(pen(X), y).predict_proba(pen(Xt))[:, 1]))\n    res["boosting bawaan hilang"].append(roc_auc_score(yt, HistGradientBoostingClassifier(max_iter=60, random_state=s).fit(X, y).predict_proba(Xt)[:, 1]))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("tiga fitur informatif ditambah fitur derau sebanyak nol, dua puluh, dan seratus, tiga model dengan pengaturan bawaan, AUC uji, rata rata sepuluh ulangan")\nprint("jumlah fitur derau | regresi logistik | tetangga terdekat | hutan acak")\nfor k in (0, 20, 100):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            X = r.normal(0, 1, (n, 3 + k))\n            return X, (r.random(n) < 1 / (1 + np.exp(-(X[:, :3] @ np.array([1.5, 1.0, 0.7]))))).astype(int)\n        X, y = buat(400)\n        Xt, yt = buat(3000)\n        ms = [LogisticRegression(max_iter=1000), KNeighborsClassifier(25), RandomForestClassifier(60, random_state=s, n_jobs=1)]\n        res.append([roc_auc_score(yt, m.fit(X, y).predict_proba(Xt)[:, 1]) for m in ms])\n    print(k, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestRegressor\nfrom sklearn.linear_model import LinearRegression\nprint("data latih untuk x antara nol dan satu, data uji bergeser ke x antara satu dan dua, tren linear lawan hutan acak, RMSE pada tiga jangkauan uji, rata rata sepuluh ulangan")\nprint("jangkauan uji | RMSE regresi linear | RMSE hutan acak")\nres = {"dalam jangkauan latih": [], "tepat di luar": [], "jauh di luar": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X = r.uniform(0, 1, (1000, 1))\n    y = 5 * X[:, 0] + r.normal(0, 0.3, 1000)\n    a = LinearRegression().fit(X, y)\n    b = RandomForestRegressor(60, min_samples_leaf=5, random_state=s, n_jobs=1).fit(X, y)\n    for k, (lo, hi) in (("dalam jangkauan latih", (0, 1)), ("tepat di luar", (1, 2)), ("jauh di luar", (3, 4))):\n        Xt = r.uniform(lo, hi, (1000, 1))\n        yt = 5 * Xt[:, 0] + r.normal(0, 0.3, 1000)\n        res[k].append((np.sqrt(np.mean((yt - a.predict(Xt)) ** 2)), np.sqrt(np.mean((yt - b.predict(Xt)) ** 2))))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import cross_val_score\nprint("k konfigurasi regresi logistik pada subset fitur acak dari seratus fitur derau murni, dipilih menurut AUC validasi silang lima lipatan, lalu dinilai pada data uji besar, seratus butir latih, rata rata lima belas ulangan")\nprint("jumlah konfigurasi | AUC validasi silang konfigurasi terpilih | AUC uji konfigurasi terpilih")\nfor k in (1, 5, 20):\n    a, b = [], []\n    for s in range(15):\n        r = np.random.default_rng(s)\n        X = r.normal(0, 1, (100, 100))\n        y = r.integers(0, 2, 100)\n        Xt = r.normal(0, 1, (3000, 100))\n        yt = r.integers(0, 2, 3000)\n        subs = [r.choice(100, 5, replace=False) for _ in range(k)]\n        sc = [cross_val_score(LogisticRegression(max_iter=300), X[:, c], y, cv=5, scoring="roc_auc").mean() for c in subs]\n        i = int(np.argmax(sc))\n        m = LogisticRegression(max_iter=300).fit(X[:, subs[i]], y)\n        a.append(sc[i])\n        b.append(roc_auc_score(yt, m.predict_proba(Xt[:, subs[i]])[:, 1]))\n    print(k, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'

A1 = """
def ringkas_cv(skor):
    if not skor:
        return None
    n = len(skor)
    m = sum(skor) / n
    sd = (sum((v - m) ** 2 for v in skor) / (n - 1)) ** 0.5 if n > 1 else 0.0
    return (round(m, 3), round(sd, 3))
"""
A2 = """
def model_sederhana_cukup(s_sederhana, s_kompleks, toleransi):
    return s_kompleks - s_sederhana <= toleransi
"""
A3 = """
def jumlah_parameter(n_fitur, n_kelas):
    if n_kelas <= 2:
        return n_fitur + 1
    return (n_fitur + 1) * n_kelas
"""
A4 = """
def langkah_inferensi(rata_kedalaman, n_pohon):
    return int(round(rata_kedalaman * n_pohon))
"""
B1 = """
def aturan_satu_kesalahan(skor):
    if not skor:
        return None
    nama_terbaik = max(skor, key=lambda k: (skor[k][0], k))
    m, se, _ = skor[nama_terbaik]
    ok = [k for k, v in skor.items() if v[0] >= m - se]
    return sorted(ok, key=lambda k: (skor[k][2], k))[0]
"""
B2 = """
def persen_menang(a, b):
    if not a:
        return None
    t = 0.0
    for x, y in zip(a, b):
        if x > y:
            t += 1
        elif x == y:
            t += 0.5
    return round(t / len(a), 3)
"""
B3 = """
def ece(prob, y, bins=10):
    n = len(prob)
    if n == 0:
        return None
    grup = {}
    for p, t in zip(prob, y):
        k = min(int(p * bins), bins - 1)
        grup.setdefault(k, []).append((p, t))
    tot = 0.0
    for v in grup.values():
        mp = sum(p for p, _ in v) / len(v)
        mt = sum(t for _, t in v) / len(v)
        tot += len(v) / n * abs(mp - mt)
    return round(tot, 3)
"""
B4 = """
def di_luar_rentang(x_latih, x_uji):
    if not x_latih or not x_uji:
        return None
    lo, hi = min(x_latih), max(x_latih)
    return round(sum(1 for v in x_uji if v < lo or v > hi) / len(x_uji), 3)
"""
C1 = """
def kfold_indeks(n, k):
    dasar, sisa = divmod(n, k)
    out, mulai = [], 0
    for i in range(k):
        ukuran = dasar + (1 if i < sisa else 0)
        out.append(list(range(mulai, mulai + ukuran)))
        mulai += ukuran
    return out
"""
C2 = """
def imputasi_penanda(x):
    ada = [v for v in x if v is not None]
    m = sum(ada) / len(ada) if ada else 0.0
    return [m if v is None else v for v in x], [1 if v is None else 0 for v in x]
"""
C3 = """
def rasio_ke_terbaik(skor):
    if not skor:
        return {}
    b = max(skor.values())
    if b == 0:
        return {k: 0.0 for k in skor}
    return {k: round(v / b, 3) for k, v in skor.items()}
"""
C4 = """
def anggaran_latensi(ms, batas):
    return sorted(k for k, v in ms.items() if v <= batas)
"""

l1 = lesson(
    "H5-02-1",
    "Memilih keluarga model: perbandingan adil, tidak ada pemenang universal, ukuran data, dan asumsi",
    35,
    [
        "Membandingkan keluarga model dengan usaha penyetelan yang setara",
        "Menjelaskan mengapa tidak ada keluarga model yang selalu terbaik",
        "Menilai pengaruh ukuran data dan bentuk hubungan terhadap pilihan model",
        "Mengenali asumsi model dan akibat bila asumsi dilanggar"
    ],
    [
        tb("Memilih di antara banyak pilihan", "Pustaka modern menyediakan puluhan keluarga model: linear, pohon, hutan, boosting, tetangga terdekat, jaringan saraf. Memilih salah satunya terasa seperti keputusan besar, padahal pada banyak masalah tabular selisihnya kecil dan sering lebih kecil daripada dampak fitur atau data. Pelajaran ini membahas cara memilih tanpa tertipu oleh perbandingan yang tidak adil."),
        tb("Jebakan model terbaru", "Godaan pertama adalah memilih model yang paling baru atau paling ramai dibicarakan. Makalah melaporkan hasil pada data tertentu dengan penyetelan yang ekstensif, dan belum tentu berlaku pada data kamu. Model baru juga biasanya lebih sulit dilatih ulang, dipantau, dan dijelaskan. Anggap model baru sebagai hipotesis yang harus diuji terhadap baseline, bukan sebagai jawaban."),
        tb("Perbandingan yang adil", "Perbandingan yang adil memberi tiap keluarga usaha penyetelan yang sama, data yang sama, dan metrik yang sama. Bila satu model disetel dan lainnya memakai nilai bawaan, selisihnya mencerminkan usaha, bukan keluarga. Ini sering terjadi tanpa disengaja karena model favorit biasanya lebih dikenal pengaturannya."),
        CC(X1, "Kode membandingkan regresi logistik dan hutan acak pada data campuran linear dan non linear dengan tiga skema: keduanya bawaan, hutan disetel dengan enam konfigurasi dan logistik bawaan, dan keduanya disetel dengan usaha setara memakai data validasi. AUC uji dihitung, rata rata sepuluh ulangan.", "perbandingan_adil.py"),
        tb("Membaca skema perbandingan", "Dengan keduanya bawaan, regresi logistik memberi AUC sekitar nol koma tujuh enam lima dan hutan acak sekitar nol koma tujuh lima delapan, jadi regresi logistik tampak menang. Bila hutan disetel dan logistik bawaan, hutan sekitar nol koma tujuh tujuh nol menang. Bila keduanya disetel, regresi logistik tetap sekitar nol koma tujuh enam lima dan hutan sekitar nol koma tujuh tujuh nol."),
        tb("Arti skema perbandingan", "Pemenang berubah antara skema pertama dan kedua hanya karena penyetelan. Selisihnya tipis, sekitar nol koma nol nol tujuh sampai nol koma nol nol lima, dan dengan sepuluh ulangan selisih sekecil itu bisa masuk dalam derau. Pelajaran praktisnya: sebelum mengumumkan pemenang, pastikan usaha penyetelannya setara dan lihat apakah selisihnya lebih besar dari ketidakpastian."),
        tb("Tidak ada pemenang universal", "Teori no free lunch menyatakan tidak ada algoritma yang unggul pada semua masalah. Dalam praktik artinya sederhana: keluarga model punya asumsi tentang bentuk hubungan, dan unggul hanya bila asumsi itu cocok dengan data. Model linear cocok pada hubungan linear, pohon cocok pada interaksi dan ambang, tetangga terdekat cocok pada struktur lokal."),
        CC(X2, "Kode membuat tiga data dengan struktur berbeda: hubungan linear, interaksi silang antara dua fitur, dan batas lingkaran. Empat keluarga model dengan pengaturan bawaan, yaitu regresi logistik, tetangga terdekat, hutan acak, dan boosting, dibandingkan dengan AUC uji, rata rata sepuluh ulangan.", "tidak_ada_pemenang.py"),
        tb("Membaca tiga struktur", "Pada data linear regresi logistik terbaik dengan AUC sekitar nol koma delapan empat delapan, diikuti boosting sekitar nol koma delapan tiga satu, tetangga terdekat sekitar nol koma delapan dua lima, dan hutan acak sekitar nol koma delapan satu delapan. Pada interaksi silang regresi logistik hanya sekitar nol koma lima nol tiga, sedangkan hutan acak sekitar nol koma delapan nol tiga terbaik."),
        tb("Struktur lingkaran", "Pada batas lingkaran regresi logistik sekitar nol koma empat sembilan tujuh, tidak lebih baik dari tebakan, sedangkan tetangga terdekat sekitar nol koma delapan empat tiga, boosting sekitar nol koma delapan empat dua, dan hutan acak sekitar nol koma delapan dua tujuh. Urutan terbaik berbeda pada tiap data, dan model yang terbaik pada satu data bisa gagal total pada data lain."),
        tb("Ukuran data", "Faktor kedua adalah ukuran data. Model fleksibel memerlukan lebih banyak contoh untuk belajar bentuk hubungan, sehingga pada data sedikit model sederhana sering lebih baik. Namun bila hubungan sebenarnya sangat tidak linear, model fleksibel unggul bahkan pada data sedikit."),
        CC(X3, "Kode membuat data dengan hubungan sinus dan interaksi ambang, yang sangat tidak linear tetapi mudah bagi pohon. Regresi logistik dan hutan acak dibandingkan menurut ukuran data latih dari lima puluh sampai lima ribu. AUC uji dihitung pada empat ribu butir, rata rata sepuluh ulangan.", "ukuran_data_nonlinear.py"),
        tb("Membaca kurva ukuran data", "Hutan acak lebih baik pada semua ukuran. Pada lima puluh butir hutan sekitar nol koma tujuh empat lima lawan nol koma enam satu tujuh untuk regresi logistik, selisih sekitar nol koma satu dua delapan. Pada lima ribu butir hutan sekitar nol koma delapan lima delapan dan regresi logistik sekitar nol koma enam delapan enam, selisih sekitar nol koma satu tujuh dua."),
        tb("Dua pelajaran dari kurva", "Pertama, selisih melebar dengan data, karena regresi logistik mendatar di sekitar nol koma enam delapan sedangkan hutan terus naik. Kedua, pelajaran modul sebelumnya tidak berlaku mutlak: di sana model linear menang pada data sedikit karena hubungannya hampir linear. Di sini hubungannya sangat tidak linear, dan hutan menang pada semua ukuran. Pilihan bergantung pada data."),
        tb("Asumsi model", "Setiap model punya asumsi. Regresi linear mengasumsikan galat berukuran sama dan tidak terlalu berekor panjang. Regresi logistik mengasumsikan batas keputusan linear. Tetangga terdekat mengasumsikan jarak bermakna. Memahami asumsi menolong memprediksi di mana model akan gagal."),
        CC(X4, "Kode membandingkan regresi linear kuadrat terkecil dengan regresi Huber pada data dengan kemiringan sebenarnya dua. Sebagian label latih, nol sampai tiga puluh persen, diganti pencilan besar. MAE dihitung pada data uji bersih, bersama kemiringan hasil kedua model, rata rata dua puluh ulangan.", "asumsi_pencilan.py"),
        tb("Membaca pengaruh pencilan", "Tanpa pencilan keduanya sama: MAE sekitar nol koma tiga sembilan sembilan dan nol koma empat nol nol. Dengan lima persen pencilan MAE kuadrat terkecil naik ke sekitar nol koma empat enam empat sedangkan Huber tetap sekitar nol koma tiga sembilan sembilan. Dengan lima belas persen sekitar nol koma enam satu tujuh lawan nol koma empat nol nol, dan dengan tiga puluh persen sekitar nol koma tujuh tiga tujuh lawan nol koma empat nol satu."),
        tb("Arti pengaruh pencilan", "Kemiringan kuadrat terkecil melenceng dari dua menjadi sekitar satu koma tujuh delapan dua pada tiga puluh persen pencilan, sedangkan Huber tetap sekitar satu koma sembilan delapan lima. Pada simulasi ini pencilannya simetris, sehingga kemiringan rata rata hanya sedikit bergeser, tetapi MAE sudah sangat terpengaruh. Memilih model yang sesuai dengan asumsi derau sering lebih berharga daripada memilih model yang lebih rumit."),
        tb("Mengecek asumsi", "Cara mengecek asumsi: lihat residual, bandingkan model dengan asumsi berbeda seperti pada contoh, dan uji pada data yang dibuat sengaja melanggar asumsi. Bila kinerja turun banyak saat asumsi dilanggar, pastikan pelanggaran itu mungkin terjadi di produksi sebelum memakai model tersebut."),
        tb("Daftar pendek", "Praktik yang masuk akal adalah memilih daftar pendek dua sampai empat keluarga yang asumsinya cocok dengan masalah, menyetel semuanya dengan usaha setara, lalu membandingkan pada metrik yang sama dengan ketidakpastian. Pilihan akhir mempertimbangkan juga biaya, kemudahan dirawat, dan kecepatan yang dibahas di pelajaran berikutnya."),
        tb("Mencatat alasan pilihan", "Tuliskan mengapa sebuah keluarga dipilih dan mengapa yang lain tidak, lengkap dengan skor dan ketidakpastiannya. Catatan ini menghemat waktu ketika data berubah dan pilihan perlu ditinjau ulang, karena kamu dapat melihat asumsi apa yang dulu dianggap benar. Ia juga mencegah perdebatan yang mengulang keputusan lama tanpa bukti baru."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk yang saya tetapkan, dan angka adalah rata rata sepuluh sampai dua puluh ulangan dengan benih tetap. Hasil perbandingan pertama berselisih sangat tipis dan tidak boleh dibaca sebagai peringkat yang pasti. Hasil pada data nyata dengan struktur campuran dapat berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih model karena populer, membandingkan model yang disetel dengan yang tidak, menganggap satu keluarga selalu terbaik, dan memakai model dengan asumsi yang dilanggar data tanpa memeriksanya."),
        tb("Ringkasan pelajaran", "Bandingkan keluarga model dengan usaha penyetelan setara. Tidak ada pemenang universal karena tiap model punya asumsi. Ukuran data dan bentuk hubungan menentukan pilihan. Periksa asumsi, terutama bila produksi bisa melanggarnya."),
        E("H5-02-1-ex1", "mudah", "Tulis fungsi `ringkas_cv(skor)` yang mengembalikan pasangan rata rata dan simpangan baku sampel (pembagi `n - 1`) dari daftar skor, masing masing dibulatkan tiga desimal. Kembalikan `None` bila kosong dan simpangan `0.0` bila hanya satu skor.", ST("ringkas_cv", "skor"), PX("""
assert ringkas_cv([0.8, 0.9, 0.7]) == (0.8, 0.1)
assert ringkas_cv([]) is None
assert ringkas_cv([0.5]) == (0.5, 0.0)
assert ringkas_cv([1, 3]) == (2.0, 1.414)
"""), "Tangani satu skor secara terpisah.", X(A1)),
        E("H5-02-1-ex2", "sedang", "Tulis fungsi `model_sederhana_cukup(s_sederhana, s_kompleks, toleransi)` yang mengembalikan benar bila `s_kompleks - s_sederhana` tidak lebih dari `toleransi`.", ST("model_sederhana_cukup", "s_sederhana, s_kompleks, toleransi"), PX("""
assert model_sederhana_cukup(0.80, 0.82, 0.03) is True
assert model_sederhana_cukup(0.80, 0.90, 0.03) is False
assert model_sederhana_cukup(0.9, 0.8, 0.0) is True
"""), "Selisih negatif berarti model sederhana lebih baik.", X(A2)),
        E("H5-02-1-ex3", "sedang", "Tulis fungsi `jumlah_parameter(n_fitur, n_kelas)` untuk regresi logistik: `n_fitur + 1` bila `n_kelas` paling banyak dua, selain itu `(n_fitur + 1) * n_kelas`.", ST("jumlah_parameter", "n_fitur, n_kelas"), PX("""
assert jumlah_parameter(10, 2) == 11
assert jumlah_parameter(10, 3) == 33
assert jumlah_parameter(0, 2) == 1
assert jumlah_parameter(4, 5) == 25
"""), "Satu bias per keluaran ditambahkan pada koefisien tiap fitur.", X(A3)),
        E("H5-02-1-ex4", "menantang", "Tulis fungsi `rasio_ke_terbaik(skor)` yang menerima kamus nama ke skor dan mengembalikan kamus nama ke skor dibagi skor tertinggi, dibulatkan tiga desimal. Kembalikan kamus kosong bila kosong dan nol untuk semua bila skor tertinggi nol.", ST("rasio_ke_terbaik", "skor"), PX("""
assert rasio_ke_terbaik({'a': 0.8, 'b': 0.4}) == {'a': 1.0, 'b': 0.5}
assert rasio_ke_terbaik({}) == {}
assert rasio_ke_terbaik({'a': 0}) == {'a': 0.0}
assert rasio_ke_terbaik({'a': 0.5}) == {'a': 1.0}
"""), "Bagi tiap skor dengan max dari nilai kamus.", X(C3)),
    ],
    [
        M("Memilih model karena populer.", "Uji sebagai hipotesis terhadap baseline pada data sendiri."),
        M("Membandingkan model yang disetel dengan yang memakai nilai bawaan.", "Beri tiap keluarga usaha penyetelan yang setara."),
        M("Memakai model tanpa memeriksa asumsinya terhadap data produksi.", "Uji pada data yang melanggar asumsi dan bandingkan dengan model yang lebih tahan."),
    ],
    [
        Q("Mengapa pemenang berubah antara skema bawaan dan skema hutan disetel?", ["Usaha penyetelan tidak setara", "Data berubah", "Metrik berubah", "Label berubah"], 0, "Regresi logistik sekitar nol koma tujuh enam lima menang atas hutan sekitar nol koma tujuh lima delapan pada skema bawaan, dan hutan sekitar nol koma tujuh tujuh nol menang setelah disetel. Selisihnya tipis.", hint="Siapa yang disetel."),
        Q("Apa yang terjadi pada regresi logistik pada data interaksi silang?", ["AUC sekitar setengah, tidak lebih baik dari tebakan", "AUC sekitar satu", "Terbaik di antara empat", "Gagal dilatih"], 0, "AUC sekitar nol koma lima nol tiga, sedangkan hutan acak sekitar nol koma delapan nol tiga.", hint="Batas keputusan linear."),
        Q("Apa yang terjadi pada selisih hutan dan regresi logistik saat data bertambah pada data sinus dan ambang?", ["Selisih melebar", "Selisih hilang", "Regresi menyalip", "Hutan gagal"], 0, "Selisih naik dari sekitar nol koma satu dua delapan pada lima puluh butir ke nol koma satu tujuh dua pada lima ribu butir.", hint="Regresi mendatar."),
        Q("Mengapa pencilan merusak MAE kuadrat terkecil tetapi tidak Huber?", ["Kuadrat terkecil memberi bobot besar pada galat besar", "Huber tidak memakai data", "Pencilan bukan data", "Huber lebih rumit"], 0, "Pada tiga puluh persen pencilan MAE sekitar nol koma tujuh tiga tujuh lawan nol koma empat nol satu.", hint="Kuadrat."),
        Q("Apa yang perlu diperiksa sebelum memakai model dengan asumsi tertentu?", ["Apakah produksi bisa melanggar asumsi itu", "Berapa umur model", "Nama pustaka", "Jumlah baris kode"], 0, "Bila kinerja turun banyak saat asumsi dilanggar, model perlu diganti atau dijaga.", hint="Data produksi."),
    ],
    [
        "Bandingkan keluarga model dengan usaha penyetelan setara.",
        "Tidak ada keluarga model yang selalu terbaik.",
        "Ukuran data dan bentuk hubungan menentukan pilihan.",
        "Periksa asumsi model terhadap data produksi.",
    ],
    [],
)

l2 = lesson(
    "H5-02-2",
    "Memilih dengan jujur: usaha setara, kestabilan urutan, biaya prediksi, dan kalibrasi",
    35,
    [
        "Mengenali bias manusia dalam memilih model dan menguranginya",
        "Menilai kestabilan urutan dua model dari satu pemisahan lawan validasi silang",
        "Menghitung biaya prediksi sebagai bagian dari pilihan",
        "Menilai kalibrasi probabilitas sebagai kriteria selain pemisahan"
    ],
    [
        tb("Manusia dalam proses memilih", "Memilih model bukan proses mekanis. Kita punya model favorit, kebiasaan, dan kecenderungan menghabiskan waktu pada hal yang kita percayai akan berhasil. Bias ini halus dan hampir selalu tidak disengaja, tetapi dapat mengubah kesimpulan. Pelajaran ini membahas empat hal yang menjaga pilihan tetap jujur: usaha setara, stabilitas urutan, biaya, dan kalibrasi."),
        tb("Bias usaha", "Bentuk bias paling umum adalah usaha tidak setara. Model yang kita sukai mendapat lebih banyak percobaan konfigurasi, fitur khusus, dan perhatian. Skor terbaik dari banyak percobaan hampir pasti lebih tinggi daripada skor satu percobaan walau keluarganya tidak lebih baik."),
        CC(Y1, "Kode memodelkan dua tim yang memilih konfigurasi regresi logistik dari kumpulan yang sama, yaitu enam fitur acak dari dua puluh dengan empat fitur informatif. Pada skema pertama tim favorit mencoba dua puluh konfigurasi dan tim lain satu. Pada skema kedua keduanya mencoba dua puluh. Selisih skor validasi dan skor uji dilaporkan, rata rata seratus ulangan.", "bias_usaha.py"),
        tb("Membaca bias usaha", "Pada usaha tidak sama favorit unggul sekitar nol koma satu dua sembilan AUC pada validasi dan sekitar nol koma satu dua enam pada data uji, serta tampak menang pada sekitar sembilan puluh persen ulangan. Pada usaha sama selisihnya sekitar minus nol koma nol nol tiga pada validasi dan minus nol koma nol nol empat pada uji, dengan favorit tampak menang pada sekitar empat puluh empat persen ulangan."),
        tb("Arti bias usaha", "Keunggulan favorit pada skema pertama nyata pada data uji, tetapi bukan karena keluarga modelnya lebih baik, karena kedua tim memakai keluarga yang sama. Keunggulan itu berasal dari usaha mencari konfigurasi yang lebih baik, dan lenyap ketika usaha disamakan. Bila kamu melihat satu model jauh lebih baik, tanyakan berapa konfigurasi yang dicoba untuk masing masing."),
        tb("Kestabilan urutan", "Hal kedua adalah apakah urutan dua model stabil. Satu pemisahan latih dan uji memberi satu pengukuran, dan pengukuran itu berderau. Dua model dengan selisih nyata sedang dapat bertukar tempat bila pemisahannya kebetulan lain."),
        CC(Y2, "Kode membuat empat puluh data dengan tiga ratus butir tempat hubungan hampir linear ditambah sedikit lengkung sinus. Pada tiap data regresi logistik dan hutan acak dibandingkan dengan satu pemisahan latih uji dan dengan validasi silang lima lipatan. Dilaporkan porsi data tempat regresi logistik tampak lebih baik, serta selisih rata rata dan simpangan bakunya.", "kestabilan_urutan.py"),
        tb("Membaca kestabilan urutan", "Pada satu pemisahan regresi logistik tampak lebih baik pada sekitar sembilan puluh persen data, dan pada validasi silang sekitar sembilan puluh lima persen. Selisih rata rata dari validasi silang sekitar nol koma nol empat satu dengan simpangan baku antar data sekitar nol koma nol dua empat."),
        tb("Arti kestabilan urutan", "Satu pemisahan membalik urutan pada sekitar sepuluh persen data, validasi silang pada sekitar lima persen. Pada kedua cara kesimpulan benar sebagian besar waktu, tetapi tidak selalu, dan validasi silang lebih andal. Pada selisih sebesar ini satu pemisahan cukup untuk keputusan kasar, namun pada selisih lebih kecil kesalahan akan jauh lebih sering. Selisih rata rata dibandingkan simpangan baku antar data memberi gambaran seberapa sering urutan terbalik."),
        tb("Aturan satu kesalahan standar", "Bila beberapa model berselisih kurang dari ketidakpastian pengukurannya, pilih yang paling sederhana. Aturan satu kesalahan standar menerapkan ini: cari model dengan skor terbaik, lalu pilih model termurah atau paling sederhana yang skornya masih dalam satu kesalahan standar dari yang terbaik. Aturan ini sengaja berpihak pada kesederhanaan."),
        tb("Biaya prediksi", "Hal ketiga adalah biaya. Model yang sedikit lebih baik tetapi seratus kali lebih mahal untuk dijalankan mungkin tidak layak. Biaya mencakup waktu respons, memori, tenaga, dan kesulitan perawatan. Mengukur waktu langsung bergantung pada mesin dan beban, jadi contoh di bawah menghitung jumlah operasi yang deterministik."),
        CC(Y3, "Kode melatih hutan acak dengan satu, lima, dua puluh lima, dan seratus pohon serta regresi logistik pada delapan fitur. Biaya prediksi dihitung sebagai rata rata jumlah simpul yang dilewati per prediksi untuk hutan dan jumlah koefisien untuk regresi logistik. AUC uji dilaporkan, rata rata sepuluh ulangan.", "biaya_prediksi.py"),
        tb("Membaca biaya", "Regresi logistik memakai sembilan operasi dengan AUC sekitar nol koma tujuh delapan delapan. Hutan satu pohon memakai sekitar sembilan koma tiga operasi dengan AUC sekitar nol koma enam tujuh. Lima pohon sekitar empat puluh tujuh operasi dengan AUC nol koma tujuh lima satu, dua puluh lima pohon sekitar dua ratus tiga puluh sembilan dengan nol koma tujuh delapan delapan, dan seratus pohon sekitar sembilan ratus lima puluh delapan dengan nol koma tujuh sembilan enam."),
        tb("Arti biaya", "Seratus pohon hanya sekitar nol koma nol nol delapan AUC lebih tinggi daripada regresi logistik dengan sekitar seratus kali lebih banyak operasi. Dua puluh lima pohon menyamai regresi logistik dengan sekitar dua puluh tujuh kali lebih banyak operasi. Satuannya tidak sama persis: penjumlahan koefisien dan kunjungan simpul tidak setara dalam waktu nyata. Angka ini menunjukkan orde besar biaya, bukan kecepatan sebenarnya."),
        tb("Kalibrasi", "Hal keempat adalah kalibrasi. Banyak aplikasi memakai probabilitas, bukan hanya peringkat: menentukan harga, menghitung risiko, atau memilih ambang. Model dengan peringkat bagus dapat memberi probabilitas yang tidak jujur. Galat kalibrasi diharapkan mengukur selisih rata rata antara probabilitas yang diprediksi dan frekuensi sebenarnya di tiap keranjang."),
        CC(Y4, "Kode membandingkan regresi logistik, hutan acak dengan daun penuh, dan hutan acak dengan daun minimal empat puluh butir pada data dengan label yang mengikuti model logistik. AUC, log loss, dan galat kalibrasi diharapkan dengan sepuluh keranjang sama lebar dihitung, rata rata sepuluh ulangan.", "kalibrasi_model.py"),
        tb("Membaca kalibrasi", "Regresi logistik memberi AUC sekitar nol koma delapan satu lima, log loss sekitar nol koma lima dua enam, dan galat kalibrasi sekitar nol koma nol satu tujuh. Hutan acak sekitar nol koma tujuh delapan tiga, nol koma lima enam tujuh, dan nol koma nol dua lima. Hutan dengan daun besar sekitar nol koma tujuh sembilan sembilan, nol koma lima lima lima, dan nol koma nol lima lima."),
        tb("Arti kalibrasi", "Memperbesar daun menaikkan AUC dan menurunkan log loss dibanding hutan bawaan, tetapi galat kalibrasi justru naik dari sekitar nol koma nol dua lima ke nol koma nol lima lima. Penjelasan yang masuk akal adalah rata rata di daun besar menarik probabilitas ke tengah, tetapi hal itu tidak diperiksa di sini. Pelajarannya: satu metrik tidak cukup, dan kalibrasi perlu diukur sendiri bila probabilitas dipakai."),
        tb("Memperbaiki kalibrasi", "Bila model punya peringkat bagus tetapi kalibrasi buruk, probabilitas dapat dikalibrasi ulang dengan regresi logistik atau regresi isotonik pada data validasi terpisah. Perbaikan itu tidak mengubah peringkat sehingga AUC tetap sama, dan sebaiknya dinilai pada data yang tidak dipakai mengkalibrasi."),
        tb("Protokol pemilihan tertulis", "Cara paling efektif mengurangi bias manusia adalah menuliskan protokol sebelum melihat hasil. Protokol memuat keluarga yang akan dicoba, ruang penyetelan tiap keluarga, jumlah percobaan, metrik utama, cara pemisahan data, dan aturan memutus seri. Setelah protokol dijalankan, hasilnya dilaporkan apa adanya, termasuk keluarga yang kalah. Bila kamu ingin menyimpang dari protokol, catat penyimpangan itu dan alasannya."),
        tb("Siapa yang menilai", "Bias juga berkurang bila orang yang menyetel model berbeda dari orang yang menilainya, atau bila penilaian memakai data yang tidak pernah dilihat penyetel. Pada tim kecil hal ini sulit, tetapi menyimpan data uji akhir yang dipakai sekali sudah banyak membantu. Pelajaran berikutnya tentang pencatatan eksperimen membahas bagaimana semua percobaan dapat ditelusuri kembali."),
        tb("Kestabilan terhadap benih", "Satu sumber derau yang sering terlupa adalah benih acak model. Dua pelatihan dengan benih berbeda dapat menghasilkan skor yang berbeda, terutama pada model dengan unsur acak seperti hutan dan jaringan saraf. Jalankan beberapa benih dan laporkan sebaran skornya, sehingga perbedaan antar model dibandingkan dengan perbedaan antar benih."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan label yang mengikuti model logistik pada kalibrasi, sehingga regresi logistik secara alami diuntungkan. Biaya dihitung sebagai operasi, bukan waktu nyata. Besarnya bias usaha bergantung pada banyak konfigurasi yang dicoba dan seberapa berbeda kualitas antar konfigurasi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memberi usaha tidak sama pada model yang berbeda, menyimpulkan urutan dari satu pemisahan kecil, mengabaikan biaya prediksi, dan menilai model berbasis probabilitas hanya dengan AUC."),
        tb("Ringkasan pelajaran", "Samakan usaha penyetelan. Periksa kestabilan urutan dengan validasi silang dan pilih yang sederhana bila selisih di bawah ketidakpastian. Hitung biaya prediksi. Ukur kalibrasi bila probabilitas dipakai."),
        E("H5-02-2-ex1", "mudah", "Tulis fungsi `langkah_inferensi(rata_kedalaman, n_pohon)` yang mengembalikan bilangan bulat terdekat dari `rata_kedalaman * n_pohon`.", ST("langkah_inferensi", "rata_kedalaman, n_pohon"), PX("""
assert langkah_inferensi(9.5, 100) == 950
assert langkah_inferensi(0, 10) == 0
assert langkah_inferensi(4, 0) == 0
assert langkah_inferensi(3.3, 10) == 33
"""), "Kalikan lalu bulatkan dengan round dan int.", X(A4)),
        E("H5-02-2-ex2", "sedang", "Tulis fungsi `persen_menang(a, b)` yang mengembalikan porsi posisi saat `a` lebih besar dari `b`, dengan seri dihitung setengah, dibulatkan tiga desimal. Kembalikan `None` bila `a` kosong.", ST("persen_menang", "a, b"), PX("""
assert persen_menang([0.8, 0.7], [0.7, 0.8]) == 0.5
assert persen_menang([], []) is None
assert persen_menang([0.5, 0.5], [0.5, 0.5]) == 0.5
assert persen_menang([1, 2, 3], [0, 0, 5]) == 0.667
"""), "Tambah satu untuk menang dan setengah untuk seri.", X(B2)),
        E("H5-02-2-ex3", "sedang", "Tulis fungsi `ece(prob, y, bins=10)` yang mengelompokkan prediksi ke `bins` keranjang sama lebar (keranjang `min(int(p * bins), bins - 1)`) lalu mengembalikan jumlah `porsi_keranjang * |rata rata prob - rata rata y|`, dibulatkan tiga desimal. Kembalikan `None` bila kosong.", ST("ece", "prob, y, bins=10"), PX("""
assert ece([0.9, 0.9], [1, 1]) == 0.1
assert ece([], []) is None
assert ece([0.5, 0.5], [1, 0]) == 0.0
assert ece([1.0], [0]) == 1.0
"""), "Kelompokkan dengan kamus lalu jumlahkan galat tiap keranjang.", X(B3)),
        E("H5-02-2-ex4", "menantang", "Tulis fungsi `aturan_satu_kesalahan(skor)` yang menerima kamus nama ke tuple `(rata rata, kesalahan standar, kompleksitas)`. Cari nama dengan rata rata tertinggi (bila seri ambil nama terbesar secara abjad), lalu kembalikan nama dengan kompleksitas terkecil di antara yang rata ratanya paling sedikit `rata rata terbaik - kesalahan standar terbaik`. Bila kompleksitas sama pilih nama terkecil secara abjad. Kembalikan `None` bila kosong.", ST("aturan_satu_kesalahan", "skor"), PX("""
assert aturan_satu_kesalahan({'a': (0.8, 0.02, 5), 'b': (0.79, 0.02, 1), 'c': (0.7, 0.02, 0)}) == 'b'
assert aturan_satu_kesalahan({}) is None
assert aturan_satu_kesalahan({'a': (0.8, 0.0, 2), 'b': (0.79, 0.0, 1)}) == 'a'
assert aturan_satu_kesalahan({'x': (0.5, 0.1, 3), 'y': (0.5, 0.1, 3)}) == 'x'
"""), "Urutkan kandidat dengan kunci pasangan kompleksitas dan nama.", X(B1)),
    ],
    [
        M("Memberi usaha penyetelan lebih banyak pada model favorit.", "Samakan jumlah konfigurasi yang dicoba untuk tiap keluarga."),
        M("Menyimpulkan urutan dua model dari satu pemisahan kecil.", "Pakai validasi silang dan bandingkan selisih dengan simpangan baku."),
        M("Menilai model berbasis probabilitas hanya dengan AUC.", "Ukur log loss dan kalibrasi juga."),
    ],
    [
        Q("Mengapa favorit menang besar pada skema usaha tidak sama?", ["Ia mencoba lebih banyak konfigurasi dari kumpulan yang sama", "Keluarganya lebih baik", "Datanya berbeda", "Metriknya berbeda"], 0, "Selisih sekitar nol koma satu dua enam pada uji, dan hilang menjadi sekitar minus nol koma nol nol empat saat usahanya sama.", hint="Keduanya keluarga yang sama."),
        Q("Berapa porsi data tempat satu pemisahan memberi urutan yang sama dengan validasi silang pada contoh ini?", ["Sedikit lebih rendah, sekitar sembilan puluh dibanding sembilan puluh lima persen", "Seratus persen", "Lima puluh persen", "Nol"], 0, "Satu pemisahan membalik urutan lebih sering daripada validasi silang.", hint="Bandingkan dua angka."),
        Q("Berapa lipat operasi dua puluh lima pohon dibanding regresi logistik pada contoh biaya?", ["Sekitar dua puluh tujuh kali", "Sama", "Sekitar dua kali", "Sekitar seribu kali"], 0, "Sekitar dua ratus tiga puluh sembilan operasi lawan sembilan, dengan AUC yang sama sekitar nol koma tujuh delapan delapan.", hint="Bagi dua angka."),
        Q("Apa yang terjadi pada kalibrasi saat daun hutan diperbesar pada contoh ini?", ["Galat kalibrasi naik walau log loss turun", "Kalibrasi membaik", "Tidak berubah", "AUC turun"], 0, "Galat sekitar nol koma nol dua lima naik ke nol koma nol lima lima.", hint="Lihat kolom ketiga."),
        Q("Apa maksud aturan satu kesalahan standar?", ["Pilih model paling sederhana yang skornya dalam satu kesalahan standar dari terbaik", "Pilih skor tertinggi saja", "Buang model dengan skor rendah", "Ulangi sampai seri"], 0, "Aturan sengaja berpihak pada kesederhanaan bila selisih di bawah ketidakpastian.", hint="Sederhana."),
    ],
    [
        "Usaha penyetelan tidak setara membuat satu model tampak lebih baik.",
        "Validasi silang lebih andal daripada satu pemisahan untuk urutan model.",
        "Biaya prediksi adalah bagian dari pilihan.",
        "Ukur kalibrasi bila probabilitas dipakai.",
    ],
    [],
)

l3 = lesson(
    "H5-02-3",
    "Sifat model dalam praktik: nilai hilang, fitur derau, ekstrapolasi, dan seleksi yang optimis",
    35,
    [
        "Membandingkan cara model menangani nilai hilang yang informatif",
        "Menilai ketahanan keluarga model terhadap fitur derau",
        "Mengenali kegagalan ekstrapolasi pada model berbasis pohon",
        "Menjelaskan optimisme dari memilih konfigurasi lewat validasi silang"
    ],
    [
        tb("Sifat yang tidak tampak di papan peringkat", "Dua model dengan skor sama pada data validasi dapat berperilaku sangat berbeda di produksi. Perbedaannya ada pada sifat model: cara menangani nilai hilang, kepekaan terhadap fitur tidak berguna, perilaku di luar jangkauan data latih, dan seberapa mudah ia tertipu oleh proses seleksinya sendiri. Pelajaran ini menguji empat sifat itu dengan simulasi."),
        tb("Nilai hilang yang membawa informasi", "Nilai hilang sering bukan kebetulan. Pengguna yang tidak mengisi pendapatan mungkin berbeda dari yang mengisi, dan sensor yang mati mungkin menandakan kondisi tertentu. Bila hilangnya sebuah nilai berkaitan dengan label, cara model memperlakukannya mengubah kualitas."),
        CC(Z1, "Kode membuat data tempat tiga puluh persen nilai fitur pertama hilang dan label lebih sering positif saat nilai hilang. Tiga cara dibandingkan: regresi logistik dengan imputasi rata rata, regresi logistik dengan imputasi rata rata ditambah kolom penanda hilang, dan boosting yang menangani nilai hilang secara bawaan. AUC uji dihitung, rata rata sepuluh ulangan.", "nilai_hilang_informatif.py"),
        tb("Membaca nilai hilang", "Imputasi rata rata saja memberi AUC sekitar nol koma tujuh lima. Imputasi dengan kolom penanda memberi sekitar nol koma tujuh delapan tujuh. Boosting dengan penanganan bawaan memberi sekitar nol koma tujuh enam."),
        tb("Arti nilai hilang", "Kolom penanda menambah sekitar tiga koma tujuh poin pada regresi logistik karena informasi hilangnya nilai dipertahankan. Boosting dengan penanganan bawaan hanya menangkap sekitar seperempat dari tambahan itu. Salah satu penjelasan yang masuk akal adalah efek hilang pada data ini aditif pada logit sehingga model logistik dengan penanda cocok dengan cara data dibuat, tetapi itu tidak diuji. Pelajaran umumnya: periksa apakah nilai hilang berkaitan dengan label, dan jangan membuang informasi itu saat imputasi."),
        tb("Fitur derau", "Data nyata punya banyak fitur yang tidak berguna. Keluarga model berbeda dalam seberapa mudah ia terganggu. Model berbasis jarak menghitung kemiripan dari seluruh fitur, sehingga fitur derau ikut menentukan siapa yang dianggap tetangga."),
        CC(Z2, "Kode membuat tiga fitur informatif ditambah fitur derau sebanyak nol, dua puluh, dan seratus. Regresi logistik, tetangga terdekat, dan hutan acak dengan pengaturan bawaan dilatih pada empat ratus butir. AUC uji dihitung pada tiga ribu butir, rata rata sepuluh ulangan.", "fitur_derau_model.py"),
        tb("Membaca ketahanan terhadap derau", "Tanpa derau regresi logistik sekitar nol koma delapan lima lima, tetangga terdekat sekitar nol koma delapan tiga sembilan, dan hutan acak sekitar nol koma delapan satu dua. Dengan dua puluh fitur derau menjadi sekitar nol koma delapan tiga sembilan, nol koma tujuh enam tiga, dan nol koma delapan nol empat. Dengan seratus menjadi sekitar nol koma tujuh enam sembilan, nol koma enam enam enam, dan nol koma tujuh enam sembilan."),
        tb("Arti ketahanan", "Tetangga terdekat turun paling banyak, sekitar tujuh koma enam poin pada dua puluh fitur derau dan sekitar tujuh belas koma tiga poin pada seratus. Hutan acak turun kurang dari satu poin pada dua puluh derau dan sekitar empat koma tiga poin pada seratus. Regresi logistik turun sekitar satu koma enam poin lalu sekitar delapan koma enam poin. Pada data linear ini regresi logistik tetap terbaik atau setara, dan jumlah data empat ratus relatif kecil terhadap seratus tiga fitur."),
        tb("Ekstrapolasi", "Produksi sering membawa nilai di luar jangkauan data latih: harga yang naik, tren yang berlanjut, pengguna dengan nilai ekstrem. Model berbasis pohon tidak mengekstrapolasi, karena prediksinya adalah rata rata nilai di daun, dan daun hanya berisi nilai yang pernah dilihat."),
        CC(Z3, "Kode melatih regresi linear dan hutan acak pada x antara nol dan satu dengan hubungan linear berkemiringan lima. Pada data uji x diambil dari tiga jangkauan: dalam jangkauan latih, tepat di luar yaitu satu sampai dua, dan jauh di luar yaitu tiga sampai empat. RMSE dilaporkan, rata rata sepuluh ulangan.", "ekstrapolasi_pohon.py"),
        tb("Membaca ekstrapolasi", "Dalam jangkauan latih keduanya mirip: RMSE sekitar nol koma tiga nol tiga untuk regresi linear dan nol koma tiga dua tiga untuk hutan acak. Tepat di luar jangkauan regresi linear tetap sekitar nol koma tiga nol tiga, sedangkan hutan acak melonjak menjadi sekitar dua koma sembilan tujuh. Jauh di luar regresi linear sekitar nol koma tiga nol sembilan dan hutan acak sekitar dua belas koma enam lima enam."),
        tb("Arti ekstrapolasi", "Hutan acak tidak gagal di jangkauan latih, tetapi galatnya tumbuh seiring jarak di luar jangkauan. Pada contoh ini hubungan sebenarnya linear, sehingga regresi linear diuntungkan, tetapi pola yang sama berlaku untuk hubungan lain yang berlanjut. Bila produksi dapat keluar dari jangkauan data latih, pantau fraksi nilai di luar jangkauan, seperti pada latihan di akhir pelajaran."),
        tb("Seleksi yang optimis", "Sifat terakhir adalah akibat dari proses pemilihan itu sendiri. Bila kita memilih konfigurasi terbaik dari banyak pilihan menurut skor validasi silang, skor itu optimis, seperti di modul sebelumnya tentang baseline. Validasi silang mengurangi derau tetapi tidak menghilangkan optimisme dari memilih yang tertinggi."),
        CC(Z4, "Kode membuat seratus fitur derau murni dan seratus butir latih. Sejumlah k konfigurasi regresi logistik pada lima fitur acak dinilai dengan validasi silang lima lipatan, yang tertinggi dipilih, lalu dinilai pada tiga ribu butir uji. Dilakukan untuk k sama dengan satu, lima, dan dua puluh, rata rata lima belas ulangan.", "seleksi_optimis.py"),
        tb("Membaca seleksi optimis", "Dengan satu konfigurasi AUC validasi silang sekitar nol koma empat delapan satu dan AUC uji sekitar nol koma empat sembilan delapan. Dengan lima konfigurasi validasi silang sekitar nol koma lima sembilan delapan dan uji sekitar nol koma empat sembilan enam. Dengan dua puluh konfigurasi validasi silang sekitar nol koma enam lima dan uji sekitar nol koma lima nol nol."),
        tb("Arti seleksi optimis", "Tidak ada kemampuan sama sekali, namun skor validasi silang konfigurasi terpilih naik sampai sekitar nol koma enam lima. Data uji besar menunjukkan kebenarannya, yaitu sekitar nol koma lima. Pada data kecil dengan banyak konfigurasi, skor validasi silang yang dipakai memilih tidak boleh dilaporkan sebagai kualitas akhir. Pakai data uji terpisah atau validasi silang bersarang."),
        tb("Membagi lipatan dengan benar", "Validasi silang bergantung pada pembagian lipatan yang rapi. Tiap butir masuk uji tepat sekali, ukuran lipatan hampir sama, dan pembagian harus menghormati struktur data seperti waktu atau kelompok pengguna. Latihan di akhir pelajaran menulis pembagian lipatan berurutan sederhana."),
        tb("Menggabungkan sifat sifat ini", "Daftar periksa sebelum menetapkan model: bagaimana model menangani nilai hilang dan apakah hilangnya informatif, seberapa banyak fitur derau yang mengganggunya, apa yang terjadi di luar jangkauan data latih, dan apakah skor yang dilaporkan sudah bebas dari optimisme seleksi. Tiap pertanyaan dapat dijawab dengan simulasi kecil seperti di atas."),
        tb("Anggaran latensi", "Sifat terakhir yang sering menentukan adalah batas waktu respons. Layanan yang harus menjawab dalam beberapa puluh milidetik tidak dapat memakai model yang butuh ratusan milidetik, seakurat apa pun. Tetapkan anggaran latensi lebih dulu, saring model yang melampauinya, lalu pilih yang terbaik di antara yang tersisa. Mengukur latensi harus pada perangkat dan beban yang menyerupai produksi, termasuk waktu menyiapkan fitur."),
        tb("Memeriksa jangkauan di produksi", "Untuk model yang tidak mengekstrapolasi, hitung porsi nilai masuk yang berada di luar rentang latih untuk tiap fitur penting, dan catat sebagai metrik harian. Lonjakan porsi itu adalah peringatan dini bahwa prediksi sedang berada di wilayah yang tidak dipahami model, sebelum metrik kualitas yang butuh label sempat berubah."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk yang saya tetapkan, dan angka adalah rata rata sepuluh sampai lima belas ulangan dengan benih tetap. Hasil nilai hilang bergantung pada efek hilang yang saya buat aditif. Hasil derau bergantung pada ukuran data empat ratus. Hasil seleksi memakai derau murni sebagai kasus terburuk yang bersih."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: mengisi nilai hilang tanpa mempertahankan informasi bahwa nilai itu hilang, membiarkan model berbasis jarak bekerja dengan banyak fitur tidak berguna, memakai model pohon untuk memprediksi di luar jangkauan data, dan melaporkan skor validasi silang yang dipakai memilih sebagai kualitas akhir."),
        tb("Ringkasan pelajaran", "Nilai hilang bisa informatif dan perlu dipertahankan. Keluarga model berbeda dalam ketahanan terhadap fitur derau. Model pohon tidak mengekstrapolasi. Memilih konfigurasi dari banyak pilihan menimbulkan optimisme yang harus dikendalikan dengan data uji terpisah."),
        E("H5-02-3-ex1", "mudah", "Tulis fungsi `kfold_indeks(n, k)` yang membagi indeks dari nol sampai `n - 1` menjadi `k` lipatan berurutan. Ukuran lipatan berbeda paling banyak satu, dan lipatan awal mendapat tambahan butir bila `n` tidak habis dibagi `k`.", ST("kfold_indeks", "n, k"), PX("""
assert kfold_indeks(5, 2) == [[0, 1, 2], [3, 4]]
assert kfold_indeks(4, 4) == [[0], [1], [2], [3]]
assert kfold_indeks(0, 3) == [[], [], []]
assert kfold_indeks(7, 3) == [[0, 1, 2], [3, 4], [5, 6]]
"""), "Fungsi divmod memberi ukuran dasar dan sisa.", X(C1)),
        E("H5-02-3-ex2", "sedang", "Tulis fungsi `imputasi_penanda(x)` yang mengembalikan pasangan dua daftar: `x` dengan tiap `None` diganti rata rata nilai yang ada (nol bila semua kosong), dan daftar penanda satu untuk posisi yang hilang dan nol untuk lainnya.", ST("imputasi_penanda", "x"), PX("""
assert imputasi_penanda([1, None, 3]) == ([1, 2.0, 3], [0, 1, 0])
assert imputasi_penanda([None]) == ([0.0], [1])
assert imputasi_penanda([]) == ([], [])
assert imputasi_penanda([2, 2]) == ([2, 2], [0, 0])
"""), "Hitung rata rata hanya dari nilai yang bukan None.", X(C2)),
        E("H5-02-3-ex3", "sedang", "Tulis fungsi `di_luar_rentang(x_latih, x_uji)` yang mengembalikan porsi nilai uji yang lebih kecil dari minimum latih atau lebih besar dari maksimum latih, dibulatkan tiga desimal. Kembalikan `None` bila salah satu daftar kosong.", ST("di_luar_rentang", "x_latih, x_uji"), PX("""
assert di_luar_rentang([0, 1], [0.5, 2, -1]) == 0.667
assert di_luar_rentang([], [1]) is None
assert di_luar_rentang([0, 1], [0, 1]) == 0.0
assert di_luar_rentang([2, 4], [5]) == 1.0
"""), "Nilai tepat di batas dianggap masih di dalam.", X(B4)),
        E("H5-02-3-ex4", "menantang", "Tulis fungsi `anggaran_latensi(ms, batas)` yang menerima kamus nama model ke latensi dalam milidetik dan mengembalikan daftar nama dengan latensi paling banyak `batas`, diurutkan menurut abjad.", ST("anggaran_latensi", "ms, batas"), PX("""
assert anggaran_latensi({'a': 10, 'b': 50, 'c': 30}, 30) == ['a', 'c']
assert anggaran_latensi({}, 5) == []
assert anggaran_latensi({'a': 10}, 5) == []
assert anggaran_latensi({'b': 1, 'a': 1}, 1) == ['a', 'b']
"""), "Saring lalu urutkan nama.", X(C4)),
    ],
    [
        M("Mengisi nilai hilang tanpa mempertahankan informasi bahwa nilai itu hilang.", "Tambahkan kolom penanda atau pakai model yang menangani nilai hilang."),
        M("Memakai model pohon untuk memprediksi di luar jangkauan data latih.", "Pantau porsi nilai di luar jangkauan atau pakai model yang mengekstrapolasi."),
        M("Melaporkan skor validasi silang yang dipakai memilih sebagai kualitas akhir.", "Nilai konfigurasi terpilih pada data uji terpisah."),
    ],
    [
        Q("Berapa tambahan AUC dari kolom penanda pada regresi logistik?", ["Sekitar tiga koma tujuh poin", "Nol", "Sekitar sepuluh poin", "Negatif"], 0, "AUC dari sekitar nol koma tujuh lima menjadi sekitar nol koma tujuh delapan tujuh.", hint="Bandingkan dua baris pertama."),
        Q("Model mana yang turun paling banyak oleh seratus fitur derau pada contoh ini?", ["Tetangga terdekat", "Regresi logistik", "Hutan acak", "Tidak ada"], 0, "AUC tetangga terdekat turun dari sekitar nol koma delapan tiga sembilan ke nol koma enam enam enam.", hint="Jarak."),
        Q("Mengapa hutan acak melonjak galatnya di luar jangkauan latih?", ["Prediksinya rata rata nilai di daun yang pernah dilihat", "Hutan terlalu kecil", "Datanya berderau", "Metrik rusak"], 0, "RMSE sekitar dua koma sembilan tujuh tepat di luar jangkauan dan sekitar dua belas koma enam lima enam jauh di luar.", hint="Daun."),
        Q("Berapa AUC uji dari konfigurasi terbaik pada dua puluh konfigurasi derau murni?", ["Sekitar nol koma lima", "Sekitar nol koma enam lima", "Sekitar satu", "Sekitar nol"], 0, "AUC validasi silang konfigurasi itu sekitar nol koma enam lima, yang optimis.", hint="Data uji besar."),
        Q("Apa peran kolom penanda hilang?", ["Mempertahankan informasi bahwa nilai itu hilang", "Mengganti label", "Menghapus fitur", "Menaikkan jumlah pohon"], 0, "Tanpa penanda, imputasi rata rata menghapus informasi itu.", hint="Informasi."),
    ],
    [
        "Nilai hilang dapat informatif dan penandanya perlu dipertahankan.",
        "Model berbasis jarak paling terganggu oleh fitur derau pada contoh ini.",
        "Model pohon tidak mengekstrapolasi.",
        "Skor validasi silang yang dipakai memilih bersifat optimis.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 2, "Memilih model", 105, [
    "Membandingkan keluarga model dengan usaha setara dan memahami asumsinya",
    "Memilih secara jujur dengan mempertimbangkan kestabilan, biaya, dan kalibrasi",
    "Menguji sifat model dalam praktik dan mengendalikan optimisme seleksi"
], [l1, l2, l3], video, REF)
