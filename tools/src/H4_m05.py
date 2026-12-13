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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef perm_imp(model, X, y, r, rep=3, fn=None):\n    from sklearn.metrics import roc_auc_score\n    base = roc_auc_score(y, model.predict_proba(X)[:, 1])\n    out = np.zeros(X.shape[1])\n    for j in range(X.shape[1]):\n        v = []\n        for _ in range(rep):\n            Z = X.copy()\n            Z[:, j] = r.permutation(Z[:, j])\n            v.append(base - roc_auc_score(y, model.predict_proba(Z)[:, 1]))\n        out[j] = np.mean(v)\n    return out\n\nfrom sklearn.ensemble import RandomForestClassifier\nprint("tiga ribu butir, satu fitur biner informatif, satu fitur kontinu derau, satu fitur biner derau, hutan acak dengan daun penuh, kepentingan bawaan lawan kepentingan permutasi pada data uji, rata rata sepuluh ulangan")\nprint("fitur | porsi kepentingan bawaan | penurunan AUC permutasi pada data uji")\na, b = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        x0 = r.integers(0, 2, n)\n        y = np.where(r.random(n) < 0.7, x0, 1 - x0)\n        X = np.column_stack([x0, r.normal(0, 1, n), r.integers(0, 2, n)]).astype(float)\n        return X, y\n    X, y = buat(3000)\n    Xt, yt = buat(3000)\n    rf = RandomForestClassifier(30, random_state=s, n_jobs=1).fit(X, y)\n    a.append(rf.feature_importances_)\n    b.append(perm_imp(rf, Xt, yt, r))\nnama = ["biner informatif", "kontinu derau", "biner derau"]\nfor i, n in enumerate(nama):\n    print(n, round(float(np.mean([v[i] for v in a])), 3), round(float(np.mean([v[i] for v in b])), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\nprint("tiga fitur dengan pengaruh sebenarnya sama dengan satu, setengah, dan seperempat simpangan baku, tetapi berskala satu, seribu, dan seperseribu, regresi logistik, rata rata sepuluh ulangan")\nprint("fitur | pengaruh sebenarnya | mutlak koefisien mentah | mutlak koefisien setelah standardisasi")\nraw, st = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    Z = r.normal(0, 1, (8000, 3))\n    y = (r.random(8000) < 1 / (1 + np.exp(-(Z @ np.array([1.0, 0.5, 0.25]))))).astype(int)\n    X = Z * np.array([1.0, 1000.0, 0.001])\n    raw.append(np.abs(LogisticRegression(C=1e6, max_iter=20000).fit(X, y).coef_[0]))\n    st.append(np.abs(LogisticRegression(C=1e6, max_iter=1000).fit(StandardScaler().fit_transform(X), y).coef_[0]))\nfor i, (n, w) in enumerate((("fitur nol berskala satu", 1.0), ("fitur satu berskala seribu", 0.5), ("fitur dua berskala seperseribu", 0.25))):\n    print(n, w, round(float(np.mean([v[i] for v in raw])), 4), round(float(np.mean([v[i] for v in st])), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef perm_imp(model, X, y, r, rep=3, fn=None):\n    from sklearn.metrics import roc_auc_score\n    base = roc_auc_score(y, model.predict_proba(X)[:, 1])\n    out = np.zeros(X.shape[1])\n    for j in range(X.shape[1]):\n        v = []\n        for _ in range(rep):\n            Z = X.copy()\n            Z[:, j] = r.permutation(Z[:, j])\n            v.append(base - roc_auc_score(y, model.predict_proba(Z)[:, 1]))\n        out[j] = np.mean(v)\n    return out\n\nfrom sklearn.ensemble import RandomForestClassifier\nprint("lima ratus butir latih, dua fitur informatif dan dua puluh fitur derau, hutan acak dengan daun penuh, jumlah penurunan AUC permutasi pada fitur derau dihitung pada data latih lawan data uji, rata rata sepuluh ulangan")\nprint("data yang dipakai menghitung kepentingan | jumlah kepentingan dua fitur informatif | jumlah kepentingan dua puluh fitur derau | AUC model")\nres = {"data latih": [], "data uji": []}\nfrom sklearn.metrics import roc_auc_score\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 22))\n        y = (r.random(n) < 1 / (1 + np.exp(-(X[:, 0] + X[:, 1])))).astype(int)\n        return X, y\n    X, y = buat(500)\n    Xt, yt = buat(2000)\n    rf = RandomForestClassifier(30, random_state=s, n_jobs=1).fit(X, y)\n    for nama, (A, B) in (("data latih", (X, y)), ("data uji", (Xt, yt))):\n        v = perm_imp(rf, A, B, r, rep=1)\n        res[nama].append((v[:2].sum(), v[2:].sum(), roc_auc_score(B, rf.predict_proba(A)[:, 1])))\nfor k, v in res.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef perm_imp(model, X, y, r, rep=3, fn=None):\n    from sklearn.metrics import roc_auc_score\n    base = roc_auc_score(y, model.predict_proba(X)[:, 1])\n    out = np.zeros(X.shape[1])\n    for j in range(X.shape[1]):\n        v = []\n        for _ in range(rep):\n            Z = X.copy()\n            Z[:, j] = r.permutation(Z[:, j])\n            v.append(base - roc_auc_score(y, model.predict_proba(Z)[:, 1]))\n        out[j] = np.mean(v)\n    return out\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("tiga ribu butir latih dan dua ribu uji, satu fitur informatif, satu salinan hampir identik dari fitur itu, satu fitur informatif lain, dua fitur derau, hutan acak, kepentingan permutasi pada data uji, rata rata sepuluh ulangan")\nprint("kondisi | kepentingan fitur nol | kepentingan salinannya | kepentingan fitur dua | kepentingan fitur nol dan salinannya diacak bersama")\nhasil = {"dengan salinan": [], "tanpa salinan": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        z = r.normal(0, 1, (n, 5))\n        y = (r.random(n) < 1 / (1 + np.exp(-(1.5 * z[:, 0] + 1.0 * z[:, 2])))).astype(int)\n        X = z.copy()\n        X[:, 1] = z[:, 0] + r.normal(0, 0.05, n)\n        return X, y\n    X, y = buat(3000)\n    Xt, yt = buat(2000)\n    rf = RandomForestClassifier(30, min_samples_leaf=10, random_state=s, n_jobs=1).fit(X, y)\n    v = perm_imp(rf, Xt, yt, r)\n    base = roc_auc_score(yt, rf.predict_proba(Xt)[:, 1])\n    Z = Xt.copy()\n    idx = r.permutation(len(Z))\n    Z[:, [0, 1]] = Z[idx][:, [0, 1]]\n    g = base - roc_auc_score(yt, rf.predict_proba(Z)[:, 1])\n    hasil["dengan salinan"].append((v[0], v[1], v[2], g))\n    X2, y2 = X[:, [0, 2, 3, 4]], y\n    Xt2 = Xt[:, [0, 2, 3, 4]]\n    rf2 = RandomForestClassifier(30, min_samples_leaf=10, random_state=s, n_jobs=1).fit(X2, y2)\n    v2 = perm_imp(rf2, Xt2, yt, r)\n    hasil["tanpa salinan"].append((v2[0], float("nan"), v2[1], v2[0]))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.nanmean(v, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("empat puluh fitur, lima informatif dengan bobot berbeda, tiga ratus butir latih dan lima ribu uji, fitur dipilih menurut kepentingan bawaan hutan acak pada data latih lalu regresi logistik dilatih, lawan fitur dipilih acak, rata rata sepuluh ulangan")\nprint("jumlah fitur dipilih | AUC uji fitur teratas | AUC uji fitur acak")\nks = (1, 2, 5, 10, 20, 40)\na = {k: [] for k in ks}\nb = {k: [] for k in ks}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    w = np.zeros(40)\n    w[:5] = [1.2, 1.0, 0.8, 0.6, 0.4]\n    def buat(n):\n        X = r.normal(0, 1, (n, 40))\n        y = (r.random(n) < 1 / (1 + np.exp(-(X @ w)))).astype(int)\n        return X, y\n    X, y = buat(300)\n    Xt, yt = buat(5000)\n    imp = RandomForestClassifier(100, min_samples_leaf=3, random_state=s, n_jobs=1).fit(X, y).feature_importances_\n    urut = np.argsort(-imp)\n    for k in ks:\n        c = urut[:k]\n        a[k].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X[:, c], y).predict_proba(Xt[:, c])[:, 1]))\n        c2 = r.choice(40, k, replace=False)\n        b[k].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(X[:, c2], y).predict_proba(Xt[:, c2])[:, 1]))\nfor k in ks:\n    print(k, round(float(np.mean(a[k])), 3), round(float(np.mean(b[k])), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef perm_imp(model, X, y, r, rep=3, fn=None):\n    from sklearn.metrics import roc_auc_score\n    base = roc_auc_score(y, model.predict_proba(X)[:, 1])\n    out = np.zeros(X.shape[1])\n    for j in range(X.shape[1]):\n        v = []\n        for _ in range(rep):\n            Z = X.copy()\n            Z[:, j] = r.permutation(Z[:, j])\n            v.append(base - roc_auc_score(y, model.predict_proba(Z)[:, 1]))\n        out[j] = np.mean(v)\n    return out\n\nfrom scipy.stats import spearmanr\nfrom sklearn.ensemble import RandomForestClassifier\nprint("lima belas fitur dengan sepuluh yang punya bobot berbeda, dua hutan acak dilatih pada dua sampel bootstrap berbeda, korelasi peringkat Spearman antara dua daftar kepentingan, rata rata enam ulangan")\nprint("jumlah butir | korelasi peringkat kepentingan bawaan | korelasi peringkat kepentingan permutasi")\nfor n in (200, 1000, 5000):\n    a, b = [], []\n    for s in range(6):\n        r = np.random.default_rng(s)\n        w = np.r_[np.linspace(1.0, 0.1, 10), np.zeros(5)]\n        def buat(m):\n            X = r.normal(0, 1, (m, 15))\n            y = (r.random(m) < 1 / (1 + np.exp(-(X @ w)))).astype(int)\n            return X, y\n        X, y = buat(n)\n        Xt, yt = buat(1000)\n        imp = []\n        for t in range(2):\n            idx = r.integers(0, n, n)\n            rf = RandomForestClassifier(30, min_samples_leaf=3, random_state=s * 2 + t, n_jobs=1).fit(X[idx], y[idx])\n            imp.append((rf.feature_importances_, perm_imp(rf, Xt, yt, r, rep=2)))\n        a.append(spearmanr(imp[0][0], imp[1][0])[0])\n        b.append(spearmanr(imp[0][1], imp[1][1])[0])\n    print(n, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom scipy.stats import spearmanr\nprint("regresi logistik pada enam fitur, kontribusi tiap fitur untuk satu butir dihitung sebagai koefisien dikali selisih nilai dari rata rata latih, dicek bahwa dasar ditambah jumlah kontribusi sama dengan logit prediksi")\nr = np.random.default_rng(5)\nX = r.normal(0, 1, (4000, 6)) * np.array([1, 2, 0.5, 1, 3, 1])\ny = (r.random(4000) < 1 / (1 + np.exp(-(X @ np.array([1.0, 0.3, 1.5, 0.0, 0.2, -0.5]))))).astype(int)\nm = LogisticRegression(max_iter=2000).fit(X, y)\nmu = X.mean(0)\nkontrib = m.coef_[0] * (X - mu)\ndasar = m.intercept_[0] + m.coef_[0] @ mu\nlogit = m.decision_function(X)\nprint("galat terbesar |dasar + jumlah kontribusi - logit| atas seluruh butir", float(np.abs(dasar + kontrib.sum(1) - logit).max()) < 1e-9)\nnama = ["f0", "f1", "f2", "f3", "f4", "f5"]\ni = 7\nprint("butir nomor tujuh: logit", round(float(logit[i]), 3), "dasar", round(float(dasar), 3))\nfor k in np.argsort(-np.abs(kontrib[i])):\n    print(nama[k], round(float(kontrib[i, k]), 3))\nrata = np.abs(kontrib).mean(0)\nprint("rata rata kontribusi mutlak", [round(float(v), 3) for v in rata])\nprint("rata rata mutlak koefisien mentah", [round(float(v), 3) for v in np.abs(m.coef_[0])])\nprint("korelasi peringkat kedua ukuran", round(float(spearmanr(rata, np.abs(m.coef_[0]))[0]), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef perm_imp(model, X, y, r, rep=3, fn=None):\n    from sklearn.metrics import roc_auc_score\n    base = roc_auc_score(y, model.predict_proba(X)[:, 1])\n    out = np.zeros(X.shape[1])\n    for j in range(X.shape[1]):\n        v = []\n        for _ in range(rep):\n            Z = X.copy()\n            Z[:, j] = r.permutation(Z[:, j])\n            v.append(base - roc_auc_score(y, model.predict_proba(Z)[:, 1]))\n        out[j] = np.mean(v)\n    return out\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("penyebab tersembunyi memengaruhi label dan satu fitur proksi, model memakai proksi, bila proksi diatur ulang secara bebas apakah label berubah, rata rata sepuluh ulangan")\nprint("ukuran | nilai")\nres = []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        u = r.normal(0, 1, n)\n        x = u + r.normal(0, 0.3, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2 * u))).astype(int)\n        return x[:, None], y, u\n    X, y, u = buat(5000)\n    Xt, yt, ut = buat(5000)\n    m = LogisticRegression().fit(X, y)\n    auc = roc_auc_score(yt, m.predict_proba(Xt)[:, 1])\n    imp = perm_imp(m, Xt, yt, r)[0]\n    ko = np.corrcoef(Xt[:, 0], yt)[0, 1]\n    xi = r.normal(0, 1, 5000)\n    yi = (r.random(5000) < 1 / (1 + np.exp(-2 * ut))).astype(int)\n    kint = np.corrcoef(xi, yi)[0, 1]\n    res.append((auc, imp, ko, kint))\nnm = ["AUC model yang memakai proksi", "kepentingan permutasi proksi", "korelasi proksi dengan label pada data pengamatan", "korelasi proksi dengan label bila proksi diatur bebas"]\nfor n, v in zip(nm, np.mean(res, axis=0)):\n    print(n, round(float(v), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef perm_imp(model, X, y, r, rep=3, fn=None):\n    from sklearn.metrics import roc_auc_score\n    base = roc_auc_score(y, model.predict_proba(X)[:, 1])\n    out = np.zeros(X.shape[1])\n    for j in range(X.shape[1]):\n        v = []\n        for _ in range(rep):\n            Z = X.copy()\n            Z[:, j] = r.permutation(Z[:, j])\n            v.append(base - roc_auc_score(y, model.predict_proba(Z)[:, 1]))\n        out[j] = np.mean(v)\n    return out\n\nfrom sklearn.ensemble import RandomForestClassifier\nprint("enam fitur dengan bobot berbeda, hutan acak, kepentingan permutasi pada data validasi lawan pada kelompok produksi normal dan kelompok produksi dengan fitur dua rusak menjadi konstan, rata rata sepuluh ulangan")\nprint("fitur | validasi | produksi normal | produksi dengan fitur dua rusak")\nw = np.array([1.5, 1.0, 1.0, 0.6, 0.3, 0.0])\nres = []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        y = (r.random(n) < 1 / (1 + np.exp(-(X @ w)))).astype(int)\n        return X, y\n    X, y = buat(4000)\n    rf = RandomForestClassifier(30, min_samples_leaf=10, random_state=s, n_jobs=1).fit(X, y)\n    Xv, yv = buat(1500)\n    Xp, yp = buat(1500)\n    Xr = Xp.copy()\n    Xr[:, 2] = 0.0\n    res.append((perm_imp(rf, Xv, yv, r), perm_imp(rf, Xp, yp, r), perm_imp(rf, Xr, yp, r)))\nres = np.mean(res, axis=0)\nfor j in range(6):\n    print("fitur " + str(j), *[round(float(res[k][j]), 3) for k in range(3)])\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("dua belas fitur dengan bobot dan biaya hitung berbeda, anggaran biaya dua puluh, fitur dipilih menurut kepentingan lawan kepentingan per biaya secara tamak, regresi logistik, rata rata dua puluh ulangan")\nprint("cara memilih | AUC uji | biaya terpakai | jumlah fitur")\nres = {"menurut kepentingan": [], "menurut kepentingan per biaya": []}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    w = r.uniform(0.1, 1.2, 12) * r.choice([-1, 1], 12)\n    biaya = r.integers(1, 11, 12).astype(float)\n    def buat(n):\n        X = r.normal(0, 1, (n, 12))\n        y = (r.random(n) < 1 / (1 + np.exp(-(X @ w)))).astype(int)\n        return X, y\n    X, y = buat(3000)\n    Xt, yt = buat(5000)\n    imp = np.abs(LogisticRegression(max_iter=1000).fit(X, y).coef_[0])\n    for nama, skor in (("menurut kepentingan", imp), ("menurut kepentingan per biaya", imp / biaya)):\n        pilih, sisa = [], 20.0\n        for j in np.argsort(-skor):\n            if biaya[j] <= sisa:\n                pilih.append(j)\n                sisa -= biaya[j]\n        m = LogisticRegression(max_iter=1000).fit(X[:, pilih], y)\n        res[nama].append((roc_auc_score(yt, m.predict_proba(Xt[:, pilih])[:, 1]), 20.0 - sisa, len(pilih)))\nfor k, v in res.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("fitur A, fitur B hampir identik dengan A, satu fitur informatif lain dan dua derau, regresi logistik dilatih ulang tanpa fitur tertentu, rata rata sepuluh ulangan")\nprint("fitur yang dibuang | AUC uji setelah dilatih ulang")\nres = {"tidak ada": [], "A saja": [], "B saja": [], "A dan B sekaligus": []}\nkol = {"tidak ada": [0, 1, 2, 3, 4], "A saja": [1, 2, 3, 4], "B saja": [0, 2, 3, 4], "A dan B sekaligus": [2, 3, 4]}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        z = r.normal(0, 1, (n, 5))\n        y = (r.random(n) < 1 / (1 + np.exp(-(1.5 * z[:, 0] + 1.0 * z[:, 2])))).astype(int)\n        X = z.copy()\n        X[:, 1] = z[:, 0] + r.normal(0, 0.1, n)\n        return X, y\n    X, y = buat(4000)\n    Xt, yt = buat(4000)\n    for k, c in kol.items():\n        m = LogisticRegression(max_iter=1000).fit(X[:, c], y)\n        res[k].append(roc_auc_score(yt, m.predict_proba(Xt[:, c])[:, 1]))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("satu model hutan acak, kepentingan permutasi fitur nol dihitung ulang dua puluh kali dengan acakan berbeda, simpangan baku antar hitungan untuk ukuran data uji dan jumlah pengulangan berbeda")\nprint("ukuran data uji | pengulangan per hitungan | rata rata kepentingan | simpangan baku antar hitungan")\nr0 = np.random.default_rng(0)\ndef buat(r, n):\n    X = r.normal(0, 1, (n, 6))\n    y = (r.random(n) < 1 / (1 + np.exp(-(1.0 * X[:, 0] + 0.5 * X[:, 1])))).astype(int)\n    return X, y\nX, y = buat(r0, 4000)\nrf = RandomForestClassifier(60, min_samples_leaf=10, random_state=0, n_jobs=1).fit(X, y)\nXt, yt = buat(r0, 10000)\nfor n in (500, 2000, 10000):\n    base = roc_auc_score(yt[:n], rf.predict_proba(Xt[:n])[:, 1])\n    for rep in (1, 5):\n        v = []\n        for t in range(20):\n            r = np.random.default_rng(100 + t)\n            d = []\n            for _ in range(rep):\n                Z = Xt[:n].copy()\n                Z[:, 0] = r.permutation(Z[:, 0])\n                d.append(base - roc_auc_score(yt[:n], rf.predict_proba(Z)[:, 1]))\n            v.append(np.mean(d))\n        print(n, rep, round(float(np.mean(v)), 3), round(float(np.std(v)), 4))\n'

A1 = """
def porsi_kepentingan(imp):
    t = sum(imp)
    if t == 0:
        return [0.0 for _ in imp]
    return [round(v / t, 3) for v in imp]
"""
A2 = """
def peringkat_fitur(imp):
    return [k for k, _ in sorted(imp.items(), key=lambda kv: (-kv[1], kv[0]))]
"""
A3 = """
def koef_standar(koef, simpangan):
    return [round(abs(k) * s, 3) for k, s in zip(koef, simpangan)]
"""
A4 = """
def penurunan_rata(dasar, skor_acak):
    if not skor_acak:
        return None
    return round(sum(dasar - s for s in skor_acak) / len(skor_acak), 3)
"""
B1 = """
def pilih_teratas(imp, k):
    urut = sorted(imp.items(), key=lambda kv: (-kv[1], kv[0]))
    return [n for n, _ in urut[:max(k, 0)]]
"""
B2 = """
def korelasi_peringkat(a, b):
    n = len(a)
    if n < 2:
        return None
    def rank(v):
        idx = sorted(range(n), key=lambda i: v[i])
        r = [0] * n
        for p, i in enumerate(idx):
            r[i] = p + 1
        return r
    ra, rb = rank(a), rank(b)
    d2 = sum((x - y) ** 2 for x, y in zip(ra, rb))
    return round(1 - 6 * d2 / (n * (n * n - 1)), 3)
"""
B3 = """
def kontribusi_linear(koef, x, mu):
    return [round(k * (v - m), 3) for k, v, m in zip(koef, x, mu)]
"""
B4 = """
def cek_aditif(dasar, kontribusi, logit, tol=1e-6):
    return abs(dasar + sum(kontribusi) - logit) <= tol
"""
C1 = """
def pilih_per_biaya(imp, biaya, anggaran):
    urut = sorted(imp, key=lambda k: (-imp[k] / biaya[k], k))
    pilih, sisa = [], anggaran
    for k in urut:
        if biaya[k] <= sisa:
            pilih.append(k)
            sisa -= biaya[k]
    return sorted(pilih)
"""
C2 = """
def jumlah_per_kelompok(imp, kelompok):
    out = {}
    for k, v in imp.items():
        g = kelompok[k]
        out[g] = round(out.get(g, 0.0) + v, 3)
    return out
"""
C3 = """
def simpangan_antar_hitungan(v):
    if not v:
        return None
    m = sum(v) / len(v)
    return round((sum((x - m) ** 2 for x in v) / len(v)) ** 0.5, 4)
"""
C4 = """
def jumlah_fitur_untuk_porsi(imp, porsi):
    t = sum(imp.values())
    if t <= 0:
        return 0
    urut = sorted(imp.values(), reverse=True)
    c = 0.0
    for i, v in enumerate(urut, 1):
        c += v
        if c / t >= porsi - 1e-12:
            return i
    return len(urut)
"""

l1 = lesson(
    "H4-05-1",
    "Mengukur pentingnya fitur: kepentingan bawaan, permutasi, koefisien, dan fitur berkorelasi",
    35,
    [
        "Menjelaskan apa yang diukur oleh kepentingan fitur dan apa yang tidak",
        "Membandingkan kepentingan bawaan pohon dengan kepentingan permutasi",
        "Membaca koefisien model linear dengan memperhatikan skala fitur",
        "Mengenali bagaimana fitur berkorelasi membagi kepentingan"
    ],
    [
        tb("Pertanyaan yang sering diajukan", "Setelah model jadi, pertanyaan pertama yang sering muncul adalah fitur mana yang paling berperan. Jawabannya dipakai untuk banyak keputusan: fitur mana yang dipertahankan, mana yang dibuang, mana yang perlu dijaga kualitasnya di produksi, dan apa yang dijelaskan kepada pemangku kepentingan. Karena dipakai untuk keputusan, cara mengukurnya perlu dipahami, bukan sekadar dipanggil dari pustaka."),
        tb("Satu istilah banyak ukuran", "Kata kepentingan fitur sebenarnya menutupi beberapa ukuran yang berbeda. Hutan acak menyediakan kepentingan bawaan yang dihitung dari penurunan ketidakmurnian pada pemisahan pohon. Permutasi mengukur seberapa turun metrik ketika satu kolom diacak. Model linear memberi koefisien. Metode atribusi seperti SHAP memberi kontribusi per baris. Keempatnya menjawab pertanyaan yang tidak sama, sehingga hasilnya boleh berbeda tanpa ada yang salah."),
        tb("Apa yang ingin dijawab", "Pertanyaan yang jelas lebih berguna daripada pertanyaan umum. Apakah kamu ingin tahu fitur apa yang dipakai model, fitur apa yang menurunkan kualitas bila hilang, fitur apa yang menyebabkan label, atau fitur apa yang boleh dibuang tanpa rugi. Keempat pertanyaan itu berbeda, dan satu ukuran jarang menjawab semuanya."),
        tb("Kepentingan bawaan pohon", "Pada pohon keputusan, setiap pemisahan menurunkan ketidakmurnian, dan penurunan itu dijumlahkan per fitur lalu dinormalkan. Hitungannya murah karena terjadi saat pelatihan dan memakai data latih saja. Karena memakai data latih, ukuran ini mengukur apa yang dipakai model untuk menyesuaikan diri dengan data latih, bukan apa yang berguna pada data baru."),
        CC(X1, "Kode membuat data dengan satu fitur biner yang benar benar informatif, satu fitur kontinu yang hanya derau, dan satu fitur biner derau. Hutan acak dengan daun penuh dilatih pada tiga ribu butir. Kepentingan bawaan dibandingkan dengan penurunan AUC permutasi pada data uji tiga ribu butir, rata rata sepuluh ulangan.", "bawaan_vs_permutasi.py"),
        tb("Membaca perbandingan pertama", "Kepentingan bawaan memberi fitur kontinu derau porsi sekitar nol koma delapan tiga dua, sedangkan fitur biner yang benar benar informatif hanya sekitar nol koma satu enam enam. Permutasi pada data uji berkata sebaliknya: fitur informatif menurunkan AUC sekitar nol koma satu tiga lima, fitur kontinu derau sekitar nol koma nol nol tiga, dan fitur biner derau sekitar minus nol koma nol nol satu."),
        tb("Mengapa bawaan bisa menyesatkan", "Penjelasan yang masuk akal, tetapi tidak diuji terpisah di sini, adalah bahwa fitur kontinu menawarkan banyak titik potong sehingga pohon yang tumbuh sampai daun murni dapat memakainya berulang kali untuk menghafal derau. Fitur biner hanya punya satu titik potong. Apa pun penyebabnya, hasilnya jelas: pada pengaturan ini kepentingan bawaan memberi peringkat yang terbalik."),
        tb("Permutasi pada data uji", "Kepentingan permutasi bekerja dengan cara sederhana. Hitung metrik pada data yang tidak dipakai melatih, acak satu kolom sehingga hubungannya dengan label putus, hitung metrik lagi, lalu catat selisihnya. Fitur yang tidak dipakai model atau tidak berguna pada data baru menghasilkan selisih sekitar nol. Karena memakai data uji, ukuran ini langsung terkait dengan kegunaan pada data baru."),
        tb("Skala fitur dan koefisien", "Pada model linear, koefisien tampak seperti ukuran kepentingan yang siap pakai. Masalahnya koefisien terikat pada satuan fitur. Mengubah satuan dari meter ke milimeter membuat koefisien seribu kali lebih kecil tanpa mengubah model sama sekali. Membandingkan koefisien mentah antar fitur berbeda skala hampir selalu keliru."),
        CC(X2, "Kode membuat tiga fitur yang pengaruh sebenarnya terhadap logit sama dengan satu, setengah, dan seperempat per simpangan baku, lalu mengubah skalanya menjadi satu, seribu, dan seperseribu. Regresi logistik hampir tanpa regularisasi dilatih pada skala mentah dan pada skala yang distandardisasi, rata rata sepuluh ulangan.", "koefisien_skala.py"),
        tb("Membaca koefisien", "Setelah standardisasi koefisien mutlak adalah sekitar satu koma nol nol tujuh, nol koma empat delapan empat, dan nol koma dua enam satu, dekat dengan pengaruh sebenarnya satu, setengah, dan seperempat. Pada skala mentah angkanya sekitar nol koma sembilan sembilan empat enam, nol koma nol nol nol lima, dan nol koma nol nol nol lima."),
        tb("Dua hal berbeda dalam angka mentah", "Dua koefisien mentah yang sama sama kecil itu bercerita berbeda. Untuk fitur berskala seribu, koefisien yang benar menurut cara data dibuat memang sekitar nol koma nol nol nol lima, jadi angka itu tepat tetapi tidak berarti fitur tidak penting. Untuk fitur berskala seperseribu, koefisien yang benar sekitar dua ratus lima puluh, sehingga angka nol koma nol nol nol lima menunjukkan pencarian solver yang belum sampai ke sana dalam batas iterasi. Penjelasan itu masuk akal tetapi tidak diuji lebih jauh."),
        tb("Data latih lawan data uji", "Pertanyaan berikutnya adalah data mana yang dipakai menghitung permutasi. Model yang dilatih sampai menghafal data latih memberi gambaran yang miring bila diuji pada data yang sama. Prinsip yang sama dengan evaluasi: ukuran yang menjawab pertanyaan tentang data baru harus dihitung pada data baru."),
        CC(X3, "Kode melatih hutan acak dengan daun penuh pada lima ratus butir dengan dua fitur informatif dan dua puluh fitur derau. Jumlah penurunan AUC permutasi dihitung pada data latih lalu pada data uji dua ribu butir, rata rata sepuluh ulangan.", "permutasi_latih_uji.py"),
        tb("Membaca perbedaan data", "Pada data latih AUC model adalah satu koma nol karena model menghafal. Jumlah kepentingan dua fitur informatif hanya sekitar nol koma nol sembilan sembilan, sedangkan pada data uji, tempat AUC model sekitar nol koma tujuh empat dua, jumlahnya sekitar nol koma dua empat tujuh. Jumlah dua puluh fitur derau sekitar nol koma nol nol dua pada data latih dan sekitar nol koma nol nol enam pada data uji, keduanya hampir nol."),
        tb("Arti hasil ini", "Pada pengaturan ini data latih tidak membuat fitur derau tampak penting, tetapi membuat fitur informatif tampak kurang dari separuh sepenting pada data uji. Kemungkinan penyebabnya adalah model yang menghafal dapat tetap benar setelah satu kolom diacak karena baris itu sudah dihafal lewat kolom lain. Itu penjelasan, bukan hasil uji. Ukuran yang dihitung pada data latih tidak dapat dipercaya untuk keputusan tentang data baru."),
        tb("Fitur yang berkorelasi", "Masalah ketiga muncul ketika dua fitur membawa informasi yang sama. Bila salah satunya diacak, model masih bisa memakai salinannya, sehingga penurunan metrik kecil. Kedua fitur tampak kurang penting, padahal informasi yang mereka bawa penting."),
        CC(X4, "Kode membuat satu fitur informatif, satu salinan hampir identiknya, satu fitur informatif lain, dan dua fitur derau pada tiga ribu butir latih dan dua ribu butir uji. Kepentingan permutasi dihitung dengan salinan, tanpa salinan, dan dengan mengacak fitur asli beserta salinannya bersama sama, rata rata sepuluh ulangan.", "fitur_berkorelasi.py"),
        tb("Membaca fitur berkorelasi", "Tanpa salinan, fitur asli menurunkan AUC sekitar nol koma dua tiga delapan. Dengan salinan, kepentingannya turun menjadi sekitar nol koma nol tujuh delapan dan salinannya mendapat sekitar nol koma nol tujuh dua. Jumlahnya sekitar nol koma satu lima nol, masih jauh di bawah nilai tanpa salinan. Bila keduanya diacak bersama, penurunannya kembali sekitar nol koma dua tiga tujuh."),
        tb("Fitur lain tidak terpengaruh", "Fitur informatif lain bernilai sekitar nol koma satu nol satu dengan salinan dan sekitar nol koma satu nol empat tanpa salinan, hampir sama. Pembagian kepentingan hanya terjadi di antara fitur yang berkorelasi. Karena itu peringkat bisa berubah hanya dengan menambahkan kolom turunan ke tabel."),
        tb("Cara menangani", "Beberapa cara praktis. Kelompokkan fitur yang berkorelasi lalu acak sebagai satu kelompok. Laporkan kepentingan per kelompok, bukan per kolom. Atau latih ulang tanpa fitur itu, yang dibahas di pelajaran ketiga. Pada tabel dengan banyak kolom turunan dari sumber yang sama, pengelompokan menurut sumber sering lebih bermakna daripada kolom tunggal."),
        tb("Memilih ukuran", "Untuk pertanyaan tentang kegunaan pada data baru, pakai permutasi pada data yang tidak dipakai melatih. Untuk membaca arah dan besar pengaruh pada model linear, pakai koefisien dari fitur yang distandardisasi. Untuk pemeriksaan cepat saat mengembangkan, kepentingan bawaan boleh dipakai, tetapi jangan dijadikan dasar keputusan terutama pada fitur dengan banyak nilai berbeda."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk hubungan yang saya tetapkan, dan setiap angka adalah rata rata sepuluh ulangan dengan benih tetap. Besarnya bias kepentingan bawaan bergantung pada kedalaman pohon, jumlah titik potong, dan ukuran data. Pada data nyata fitur punya hubungan yang lebih rumit daripada yang disimulasikan di sini."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai kepentingan bawaan sebagai kebenaran, membandingkan koefisien mentah antar fitur berbeda skala, menghitung permutasi pada data latih, dan menyimpulkan bahwa fitur berkorelasi tidak penting karena nilainya kecil."),
        tb("Ringkasan pelajaran", "Kepentingan fitur adalah keluarga ukuran, bukan satu angka. Kepentingan bawaan pohon dapat memberi peringkat terbalik. Permutasi pada data uji lebih dekat dengan kegunaan pada data baru. Koefisien hanya bermakna bila skala disamakan. Fitur berkorelasi membagi kepentingan sehingga perlu dikelompokkan."),
        E("H4-05-1-ex1", "mudah", "Tulis fungsi `porsi_kepentingan(imp)` yang mengubah daftar kepentingan menjadi porsi yang berjumlah satu dan dibulatkan tiga desimal. Bila jumlahnya nol kembalikan daftar nol dengan panjang sama.", ST("porsi_kepentingan", "imp"), PX("""
assert porsi_kepentingan([1, 1, 2]) == [0.25, 0.25, 0.5]
assert porsi_kepentingan([0, 0]) == [0.0, 0.0]
assert porsi_kepentingan([]) == []
assert porsi_kepentingan([3]) == [1.0]
"""), "Bagi tiap nilai dengan jumlah, tangani jumlah nol terpisah.", X(A1)),
        E("H4-05-1-ex2", "sedang", "Tulis fungsi `peringkat_fitur(imp)` yang menerima kamus nama fitur ke kepentingan dan mengembalikan daftar nama dari yang paling penting. Bila nilainya sama, urutkan menurut nama.", ST("peringkat_fitur", "imp"), PX("""
assert peringkat_fitur({'a': 0.1, 'b': 0.5, 'c': 0.5}) == ['b', 'c', 'a']
assert peringkat_fitur({}) == []
assert peringkat_fitur({'x': 0.0}) == ['x']
"""), "Urutkan dengan kunci pasangan nilai negatif dan nama.", X(A2)),
        E("H4-05-1-ex3", "sedang", "Tulis fungsi `koef_standar(koef, simpangan)` yang mengembalikan daftar mutlak koefisien dikali simpangan baku tiap fitur, dibulatkan tiga desimal.", ST("koef_standar", "koef, simpangan"), PX("""
assert koef_standar([1, -0.5], [2, 4]) == [2, 2.0]
assert koef_standar([], []) == []
assert koef_standar([0.001, 1000], [1000, 0.001]) == [1.0, 1.0]
"""), "Koefisien dikali simpangan baku adalah koefisien pada skala terstandardisasi.", X(A3)),
        E("H4-05-1-ex4", "menantang", "Tulis fungsi `penurunan_rata(dasar, skor_acak)` yang mengembalikan rata rata `dasar - s` untuk tiap skor acak `s`, dibulatkan tiga desimal, atau `None` bila daftar skor kosong.", ST("penurunan_rata", "dasar, skor_acak"), PX("""
assert penurunan_rata(0.8, [0.7, 0.6]) == 0.15
assert penurunan_rata(0.8, []) is None
assert penurunan_rata(0.8, [0.8]) == 0.0
assert penurunan_rata(0.5, [0.6]) == -0.1
"""), "Nilai negatif boleh muncul bila acakan kebetulan membantu.", X(A4)),
    ],
    [
        M("Memakai kepentingan bawaan pohon sebagai ukuran kegunaan pada data baru.", "Hitung permutasi pada data yang tidak dipakai melatih."),
        M("Membandingkan koefisien mentah antar fitur berbeda skala.", "Standardisasi fitur atau kalikan koefisien dengan simpangan baku."),
        M("Menganggap fitur berkorelasi tidak penting karena nilainya kecil.", "Acak fitur yang berkorelasi sebagai satu kelompok."),
    ],
    [
        Q("Mengapa kepentingan bawaan memberi fitur kontinu derau porsi besar pada contoh ini?", ["Penjelasan yang masuk akal adalah banyak titik potong memungkinkan menghafal derau", "Fitur derau sebenarnya informatif", "Permutasi salah hitung", "Label berubah"], 0, "Porsi bawaan sekitar nol koma delapan tiga dua padahal permutasi pada data uji hanya sekitar nol koma nol nol tiga. Penyebabnya tidak diuji terpisah.", hint="Banyak nilai berbeda."),
        Q("Mengapa koefisien mentah tidak boleh dibandingkan antar fitur berbeda skala?", ["Koefisien terikat pada satuan fitur", "Koefisien selalu sama", "Model linear tidak punya koefisien", "Skala mengubah label"], 0, "Fitur berskala seribu mendapat koefisien sekitar nol koma nol nol nol lima padahal pengaruh sebenarnya setengah per simpangan baku.", hint="Satuan."),
        Q("Apa yang terlihat bila permutasi dihitung pada data latih model yang menghafal?", ["Fitur informatif tampak kurang penting dibanding pada data uji", "Fitur derau tampak sangat penting", "Hasil identik", "AUC latih turun ke nol"], 0, "Jumlah dua fitur informatif sekitar nol koma nol sembilan sembilan pada data latih lawan sekitar nol koma dua empat tujuh pada data uji.", hint="Model sudah hafal."),
        Q("Apa yang terjadi pada kepentingan bila ada salinan hampir identik dari fitur informatif?", ["Kepentingan terbagi di antara keduanya", "Kepentingan menjadi dua kali lipat", "Fitur lain naik", "Kedua fitur hilang"], 0, "Jumlah sekitar nol koma satu lima nol dengan salinan lawan sekitar nol koma dua tiga delapan tanpa salinan.", hint="Model memakai salah satunya."),
        Q("Cara apa yang memulihkan nilai kepentingan pada fitur berkorelasi?", ["Mengacak fitur dan salinannya bersama sama", "Menaikkan jumlah pohon", "Mengacak label", "Menghapus fitur lain"], 0, "Pengacakan bersama menghasilkan penurunan sekitar nol koma dua tiga tujuh, dekat nilai tanpa salinan.", hint="Kelompok."),
    ],
    [
        "Kepentingan fitur adalah keluarga ukuran yang menjawab pertanyaan berbeda.",
        "Kepentingan bawaan pohon dapat memberi peringkat terbalik pada fitur kontinu derau.",
        "Hitung permutasi pada data yang tidak dipakai melatih.",
        "Fitur berkorelasi membagi kepentingan sehingga perlu dikelompokkan.",
    ],
    [],
)

l2 = lesson(
    "H4-05-2",
    "Memakai kepentingan: memangkas fitur, kestabilan, atribusi per baris, dan batas sebab akibat",
    35,
    [
        "Memangkas fitur berdasarkan kepentingan dan mengukur hasilnya",
        "Menilai kestabilan peringkat kepentingan terhadap ukuran data",
        "Menghitung kontribusi per baris pada model linear dan memeriksa sifat aditifnya",
        "Membedakan kepentingan model dari pengaruh sebab akibat"
    ],
    [
        tb("Dari angka ke keputusan", "Pelajaran sebelumnya membahas cara mengukur. Pelajaran ini membahas cara memakai angka itu. Tiga pemakaian paling umum adalah memangkas fitur yang tidak berguna, membandingkan peringkat antar pelatihan, dan menjelaskan satu prediksi kepada orang yang terdampak. Masing masing punya jebakan sendiri yang diuji di bawah dengan simulasi."),
        tb("Mengapa memangkas fitur", "Fitur yang tidak berguna tetap memakan biaya. Ia menambah waktu hitung, ruang simpan, jalur data yang harus dijaga, dan peluang terjadinya skew antara pelatihan dan produksi. Pada data kecil ia juga memberi model peluang menyesuaikan diri dengan derau. Membuang fitur yang tidak berguna adalah pekerjaan yang sering menghemat tanpa mengorbankan kualitas."),
        tb("Cara memangkas yang disiplin", "Hitung kepentingan hanya dari data latih, pilih sejumlah fitur teratas, latih model akhir, lalu ukur pada data uji yang tidak pernah dipakai memilih. Bila data uji ikut dipakai memilih fitur, ukuran akhir menjadi optimis, sama seperti kebocoran pada pelajaran terdahulu. Pembanding yang jujur adalah memilih fitur acak dengan jumlah yang sama."),
        CC(Y1, "Kode membuat empat puluh fitur dengan lima yang informatif dan bobot berbeda. Pada tiga ratus butir latih, fitur dipilih menurut kepentingan bawaan hutan acak lalu regresi logistik dilatih, dibandingkan dengan memilih fitur acak dengan jumlah yang sama. AUC dihitung pada lima ribu butir uji, rata rata sepuluh ulangan.", "pangkas_fitur.py"),
        tb("Membaca pemangkasan", "Dengan satu fitur teratas AUC sekitar nol koma enam sembilan dua, sedangkan satu fitur acak sekitar nol koma lima enam lima. Dengan lima fitur teratas AUC mencapai sekitar nol koma delapan tiga sembilan, puncak tabel. Dengan sepuluh fitur sekitar nol koma delapan tiga lima, dengan dua puluh sekitar nol koma delapan dua tiga, dan dengan seluruh empat puluh sekitar nol koma delapan nol enam."),
        tb("Pembanding acak", "Pemilihan acak naik pelan: sekitar nol koma enam satu lima pada lima fitur, nol koma enam tiga lima pada sepuluh, nol koma enam delapan tiga pada dua puluh, dan akhirnya sama dengan semua fitur pada empat puluh. Selisih terbesar ada pada dua fitur, sekitar nol koma dua enam, dan hilang ketika semua fitur dipakai."),
        tb("Arti hasil pemangkasan", "Pada pengaturan ini membuang tiga puluh lima fitur yang tidak berguna menaikkan AUC uji sekitar tiga poin dibanding memakai semua fitur, karena data latih hanya tiga ratus butir. Perhatikan bahwa pemilihan di sini memakai kepentingan bawaan yang bias menurut pelajaran sebelumnya, tetapi lima fitur sungguhan cukup kuat sehingga tetap terpilih. Pada fitur yang lebih lemah atau lebih banyak, hasilnya bisa lebih buruk."),
        tb("Kestabilan peringkat", "Peringkat kepentingan adalah perkiraan dari data, jadi ia punya galat. Dua pelatihan pada sampel berbeda dapat memberi urutan yang berbeda. Bila keputusan bergantung pada urutan, misalnya membuang fitur terbawah, ketidakstabilan membuat keputusan tidak dapat diulang."),
        CC(Y2, "Kode membuat lima belas fitur dengan sepuluh yang bobotnya turun dari satu ke nol koma satu dan lima yang nol. Dua hutan acak dilatih pada dua sampel bootstrap dari data yang sama, dan korelasi peringkat Spearman antara dua daftar kepentingan dihitung untuk ukuran data dua ratus, seribu, dan lima ribu. Kepentingan permutasi dihitung pada seribu butir uji, rata rata enam ulangan.", "kestabilan_peringkat.py"),
        tb("Membaca kestabilan", "Pada dua ratus butir korelasi peringkat kepentingan bawaan hanya sekitar nol koma tiga nol satu, sedangkan permutasi sekitar nol koma enam delapan lima. Pada seribu butir menjadi sekitar nol koma tujuh lima delapan dan nol koma delapan tujuh satu. Pada lima ribu butir keduanya sekitar nol koma sembilan empat sembilan dan nol koma delapan lima delapan."),
        tb("Arti kestabilan", "Data kecil membuat peringkat bawaan sangat goyah, dengan korelasi hanya sekitar sepertiga. Permutasi lebih stabil di sana, tetapi perlu diingat bahwa ia dihitung pada seribu butir uji sedangkan kepentingan bawaan tidak. Pada lima ribu butir urutannya terbalik: bawaan lebih stabil. Mungkin karena seribu butir uji itu menjadi pembatas bagi permutasi, tetapi hal itu tidak diuji. Bila kamu mengandalkan peringkat, ulangi pelatihan dengan beberapa sampel dan laporkan seberapa konsisten urutannya."),
        tb("Lima fitur nol", "Perlu dicatat bahwa lima fitur dengan bobot nol ikut dalam daftar, dan urutan di antara mereka murni kebetulan. Korelasi peringkat tidak pernah mencapai satu karena urutan acak di antara fitur yang sama sama tidak berguna. Itu wajar dan bukan tanda kerusakan."),
        tb("Atribusi per baris", "Kepentingan global menjawab fitur apa yang penting secara umum. Pertanyaan lain adalah mengapa prediksi ini keluar seperti itu. Untuk model linear pertanyaan itu punya jawaban yang tepat: kontribusi tiap fitur adalah koefisien dikali selisih nilai fitur itu dari rata rata latih. Jumlah semua kontribusi ditambah nilai dasar sama dengan logit prediksi."),
        CC(Y3, "Kode melatih regresi logistik pada enam fitur berskala berbeda. Kontribusi tiap fitur untuk setiap baris dihitung sebagai koefisien dikali selisih dari rata rata latih. Kode memeriksa bahwa dasar ditambah jumlah kontribusi sama dengan logit, menampilkan kontribusi satu baris, dan membandingkan peringkat rata rata kontribusi mutlak dengan peringkat koefisien mentah.", "atribusi_linear.py"),
        tb("Membaca atribusi", "Pemeriksaan sifat aditif bernilai benar untuk seluruh baris dengan toleransi sangat kecil. Untuk baris nomor tujuh logit sekitar minus satu koma empat nol enam dan dasar sekitar nol koma nol tujuh. Kontribusi terbesar datang dari fitur nol sekitar minus satu koma delapan delapan sembilan, diikuti fitur lima sekitar satu koma nol empat lima dan fitur dua sekitar minus nol koma delapan nol lima."),
        tb("Global lawan lokal", "Rata rata kontribusi mutlak per fitur adalah sekitar nol koma tujuh lima tiga, nol koma empat enam tujuh, nol koma lima tujuh dua, nol koma nol satu, nol koma lima dua delapan, dan nol koma empat dua dua. Koefisien mentah mutlak berbeda: fitur dua koefisiennya paling besar, sekitar satu koma empat lima satu, tetapi rata rata kontribusinya lebih kecil daripada fitur nol. Korelasi peringkat kedua ukuran hanya sekitar nol koma tujuh satu empat."),
        tb("Mengapa peringkat berbeda", "Koefisien tidak memuat sebaran fitur. Fitur empat koefisiennya hanya sekitar nol koma dua satu tujuh, tetapi karena sebarannya lebar kontribusi rata ratanya sekitar nol koma lima dua delapan, lebih besar dari kontribusi fitur satu. Ukuran kontribusi memperhitungkan seberapa jauh fitur itu biasanya menyimpang dari rata rata, sedangkan koefisien tidak."),
        tb("Atribusi untuk model non linear", "Pada model non linear tidak ada pemisahan seperti ini yang tepat dan unik. Metode seperti SHAP memperluas gagasan kontribusi aditif dengan cara yang dapat dipertanggungjawabkan, tetapi hasilnya bergantung pada pilihan data latar dan cara menangani fitur berkorelasi. Pahami asumsinya sebelum menyajikan angka kepada pengguna."),
        tb("Kepentingan bukan sebab", "Kepentingan menunjukkan seberapa besar model bergantung pada fitur, bukan apakah fitur itu menyebabkan label. Fitur yang hanya proksi dari penyebab tersembunyi dapat sangat penting bagi model sementara mengubahnya di dunia tidak mengubah apa pun."),
        CC(Y4, "Kode membuat penyebab tersembunyi yang memengaruhi label dan satu fitur proksi berderau kecil. Model hanya memakai proksi. Selain AUC dan kepentingan permutasi, kode membandingkan korelasi proksi dengan label pada data pengamatan dan pada data di mana proksi diatur bebas tanpa memengaruhi penyebab, rata rata sepuluh ulangan.", "proksi_bukan_sebab.py"),
        tb("Membaca proksi", "AUC model sekitar nol koma delapan empat tiga dan kepentingan permutasi proksi sekitar nol koma tiga empat satu, jadi proksi sangat penting bagi model. Korelasi proksi dengan label pada data pengamatan sekitar nol koma lima tujuh delapan, tetapi bila proksi diatur bebas korelasinya sekitar minus nol koma nol nol tiga, praktis nol."),
        tb("Akibat bagi keputusan", "Bila tim menaikkan nilai proksi untuk memperbaiki label, tidak ada yang berubah, karena label ditentukan oleh penyebab tersembunyi. Pada simulasi ini hal itu benar menurut cara data dibuat. Pada data nyata penyebab seringkali tidak diketahui, jadi hati hati menerjemahkan fitur penting menjadi tindakan."),
        tb("Menyajikan hasil dengan jujur", "Kalimat yang tepat adalah model sangat bergantung pada fitur ini untuk memprediksi, bukan fitur ini menentukan hasil. Untuk pertanyaan sebab akibat diperlukan percobaan terkendali atau desain kausal, bukan sekadar kepentingan model."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan model linear atau hutan acak sederhana, dan angka adalah rata rata dari enam sampai dua puluh ulangan dengan benih tetap. Besarnya keuntungan pemangkasan bergantung pada jumlah data dan kekuatan fitur sungguhan. Hasil pada data nyata dengan hubungan non linear bisa berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih fitur dengan data uji lalu mengukur pada data yang sama, mengandalkan peringkat dari satu pelatihan pada data kecil, membaca koefisien mentah sebagai kontribusi, dan menyimpulkan sebab dari kepentingan."),
        tb("Ringkasan pelajaran", "Pemangkasan fitur dapat menaikkan kualitas pada data kecil bila dilakukan hanya dengan data latih. Peringkat goyah pada data kecil sehingga perlu diulang. Pada model linear kontribusi per baris tepat dan aditif. Kepentingan model bukan bukti sebab akibat."),
        E("H4-05-2-ex1", "mudah", "Tulis fungsi `pilih_teratas(imp, k)` yang menerima kamus nama fitur ke kepentingan dan mengembalikan nama `k` fitur teratas. Bila nilainya sama, urutkan menurut nama. Bila `k` tidak positif kembalikan daftar kosong.", ST("pilih_teratas", "imp, k"), PX("""
assert pilih_teratas({'a': 0.1, 'b': 0.5, 'c': 0.3}, 2) == ['b', 'c']
assert pilih_teratas({'a': 1}, 0) == []
assert pilih_teratas({'a': 1, 'b': 1}, 5) == ['a', 'b']
assert pilih_teratas({}, 3) == []
"""), "Urutkan lalu ambil k pertama.", X(B1)),
        E("H4-05-2-ex2", "sedang", "Tulis fungsi `korelasi_peringkat(a, b)` yang menghitung korelasi peringkat Spearman tanpa nilai sama, yaitu `1 - 6 * jumlah_d2 / (n * (n * n - 1))` dengan `d` selisih peringkat, dibulatkan tiga desimal. Kembalikan `None` bila `n` kurang dari dua.", ST("korelasi_peringkat", "a, b"), PX("""
assert korelasi_peringkat([1, 2, 3], [1, 2, 3]) == 1.0
assert korelasi_peringkat([1, 2, 3], [3, 2, 1]) == -1.0
assert korelasi_peringkat([1], [1]) is None
assert korelasi_peringkat([1, 2, 3, 4], [1, 3, 2, 4]) == 0.8
"""), "Ubah tiap daftar menjadi peringkat satu sampai n lebih dulu.", X(B2)),
        E("H4-05-2-ex3", "sedang", "Tulis fungsi `kontribusi_linear(koef, x, mu)` yang mengembalikan daftar `koef * (x - mu)` untuk tiap fitur, dibulatkan tiga desimal.", ST("kontribusi_linear", "koef, x, mu"), PX("""
assert kontribusi_linear([2, -1], [3, 1], [1, 2]) == [4, 1]
assert kontribusi_linear([], [], []) == []
assert kontribusi_linear([0.5], [2], [2]) == [0.0]
"""), "Gunakan zip untuk tiga daftar.", X(B3)),
        E("H4-05-2-ex4", "menantang", "Tulis fungsi `cek_aditif(dasar, kontribusi, logit, tol=1e-6)` yang mengembalikan benar bila selisih mutlak antara `dasar` ditambah jumlah `kontribusi` dan `logit` tidak lebih dari `tol`.", ST("cek_aditif", "dasar, kontribusi, logit, tol=1e-6"), PX("""
assert cek_aditif(0.1, [0.2, 0.3], 0.6) is True
assert cek_aditif(0.1, [0.2, 0.3], 0.7) is False
assert cek_aditif(0, [], 0) is True
assert cek_aditif(0, [1], 1.0000001, 1e-3) is True
"""), "Bandingkan selisih mutlak dengan toleransi, bukan kesamaan persis.", X(B4)),
    ],
    [
        M("Memilih fitur dengan data uji lalu melaporkan metrik pada data yang sama.", "Pilih fitur hanya dari data latih dan simpan data uji untuk ukuran akhir."),
        M("Mengandalkan urutan kepentingan dari satu pelatihan pada data kecil.", "Ulangi dengan beberapa sampel dan laporkan konsistensi urutan."),
        M("Menyimpulkan bahwa fitur penting menyebabkan label.", "Katakan model bergantung pada fitur, dan uji sebab akibat dengan percobaan."),
    ],
    [
        Q("Apa pembanding yang jujur untuk pemangkasan fitur?", ["Memilih fitur acak dengan jumlah yang sama", "Memilih fitur terburuk", "Memakai data latih untuk mengukur", "Menambah pohon"], 0, "Pada lima fitur teratas AUC sekitar nol koma delapan tiga sembilan lawan sekitar nol koma enam satu lima untuk fitur acak.", hint="Kontrol."),
        Q("Mengapa pemangkasan menaikkan AUC pada contoh ini?", ["Data latih kecil sehingga fitur tidak berguna memberi derau", "Model menjadi non linear", "Label berubah", "Data uji bocor"], 0, "Dengan semua empat puluh fitur AUC sekitar nol koma delapan nol enam, di bawah lima fitur teratas. Ini terjadi pada tiga ratus butir latih.", hint="Tiga ratus butir."),
        Q("Pada data kecil, ukuran mana yang lebih stabil antar sampel pada contoh ini?", ["Permutasi pada data uji", "Kepentingan bawaan", "Keduanya sama", "Tidak ada yang bisa dihitung"], 0, "Pada dua ratus butir korelasi peringkat sekitar nol koma enam delapan lima lawan nol koma tiga nol satu.", hint="Dua ratus butir."),
        Q("Mengapa korelasi peringkat kontribusi dan koefisien hanya sekitar nol koma tujuh satu empat?", ["Koefisien tidak memuat sebaran fitur", "Kontribusi salah", "Model tidak linear", "Data terlalu sedikit"], 0, "Fitur dengan sebaran lebar memberi kontribusi rata rata besar walau koefisiennya kecil.", hint="Skala fitur."),
        Q("Apa kesimpulan yang tepat dari kepentingan permutasi proksi sekitar nol koma tiga empat satu?", ["Model bergantung pada proksi, bukan proksi menyebabkan label", "Proksi menyebabkan label", "Proksi harus dinaikkan", "Penyebab tidak ada"], 0, "Bila proksi diatur bebas korelasinya dengan label sekitar nol.", hint="Penyebab tersembunyi."),
    ],
    [
        "Pilih fitur hanya dari data latih dan bandingkan dengan pilihan acak.",
        "Peringkat kepentingan goyah pada data kecil sehingga perlu diulang.",
        "Kontribusi linear tepat dan aditif tetapi berbeda dari koefisien mentah.",
        "Kepentingan model bukan bukti sebab akibat.",
    ],
    [],
)

l3 = lesson(
    "H4-05-3",
    "Kepentingan di produksi: pemantauan, biaya fitur, latih ulang tanpa fitur, dan galat perkiraan",
    35,
    [
        "Memakai kepentingan untuk mendeteksi fitur yang rusak di produksi",
        "Memilih fitur dengan mempertimbangkan biaya hitung",
        "Membedakan kepentingan permutasi dari penurunan setelah dilatih ulang",
        "Menghitung galat acak pada perkiraan kepentingan permutasi"
    ],
    [
        tb("Kepentingan sebagai alat pemantauan", "Kepentingan fitur biasanya dipakai saat mengembangkan model, tetapi ia juga berguna setelah model berjalan. Perubahan besar pada kepentingan sebuah fitur menandakan sesuatu berubah: fitur itu rusak, distribusinya bergeser, atau hubungannya dengan label berubah. Karena itu kepentingan layak dicatat sebagai bagian dari laporan berkala."),
        tb("Bedanya dengan pemantauan distribusi", "Pemantauan distribusi seperti PSI melihat apakah nilai fitur berubah, tanpa memandang apakah model peduli. Kepentingan melihat apakah perubahan itu berdampak pada kegunaan model. Keduanya saling melengkapi: distribusi menjawab apa yang berubah, kepentingan menjawab seberapa jauh model terdampak."),
        tb("Syarat menghitung di produksi", "Kepentingan permutasi memerlukan label. Pada banyak sistem label datang terlambat, jadi hitungan dilakukan pada jendela data yang labelnya sudah matang. Hasilnya adalah gambaran beberapa hari atau minggu yang lalu, bukan kejadian saat ini, sehingga ia cocok untuk laporan berkala dan kurang cocok sebagai alarm cepat."),
        CC(Z1, "Kode melatih hutan acak pada enam fitur dengan bobot berbeda. Kepentingan permutasi dihitung pada tiga kondisi: data validasi, data produksi normal, dan data produksi tempat fitur nomor dua rusak sehingga selalu bernilai nol. Setiap kondisi memakai seribu lima ratus butir, rata rata sepuluh ulangan.", "kepentingan_produksi.py"),
        tb("Membaca kondisi normal", "Pada validasi dan produksi normal kepentingannya hampir sama: fitur nol sekitar nol koma satu tujuh enam dan nol koma satu delapan tujuh, fitur satu sekitar nol koma nol delapan dan nol koma nol tujuh tujuh, fitur dua sekitar nol koma nol delapan empat dan nol koma nol delapan dua. Fitur empat sekitar nol koma nol nol tujuh dan nol koma nol nol enam, dan fitur lima sekitar nol."),
        tb("Membaca fitur yang rusak", "Ketika fitur dua rusak, kepentingannya jatuh dari sekitar nol koma nol delapan dua menjadi nol, karena mengacak kolom konstan tidak mengubah apa pun. Itu sinyal yang jelas dan mudah dibaca. Fitur lain hampir tidak berubah: fitur nol naik sedikit dari sekitar nol koma satu delapan tujuh ke nol koma satu sembilan sembilan, sedangkan fitur satu praktis sama, sekitar nol koma nol tujuh tujuh dan nol koma nol tujuh delapan."),
        tb("Arti kenaikan fitur lain", "Kenaikan kecil pada fitur nol mungkin hanya derau perkiraan, seperti yang terlihat pada pelajaran galat di bawah, atau mungkin model menjadi lebih bergantung pada fitur lain. Keduanya tidak diuji. Pelajaran praktisnya: kepentingan satu fitur dapat bergeser karena kerusakan di fitur lain, jadi baca perubahan sebagai kumpulan, bukan satu per satu."),
        tb("Fitur nol dan fitur lima", "Fitur lima tidak punya bobot sama sekali dan tetap sekitar nol pada ketiga kondisi. Itu bagian dari pemeriksaan kewarasan: ukuran yang benar harus memberi nol pada fitur yang memang tidak dipakai."),
        tb("Biaya fitur", "Fitur tidak gratis. Ada yang murah karena sudah tersimpan, ada yang mahal karena memerlukan gabungan tabel besar atau panggilan ke layanan lain saat prediksi. Biaya itu berupa waktu respons, uang, dan risiko kegagalan. Memilih fitur berdasarkan kepentingan saja mengabaikan biaya."),
        tb("Pemilihan tamak dengan anggaran", "Pendekatan sederhana adalah mengurutkan fitur menurut kepentingan dibagi biaya, lalu mengambil dari atas selama anggaran cukup. Ini heuristik, bukan solusi optimal, tetapi mudah dijelaskan. Ia harus dibandingkan dengan pemilihan menurut kepentingan saja untuk memastikan ada manfaatnya."),
        CC(Z2, "Kode membuat dua belas fitur dengan bobot dan biaya hitung acak, dengan anggaran biaya dua puluh. Fitur dipilih secara tamak menurut kepentingan atau menurut kepentingan per biaya, memakai mutlak koefisien regresi logistik sebagai kepentingan. AUC dihitung pada lima ribu butir uji, rata rata dua puluh ulangan.", "pilih_dengan_biaya.py"),
        tb("Membaca pemilihan dengan biaya", "Hasilnya hampir sama. Pemilihan menurut kepentingan memberi AUC sekitar nol koma delapan nol nol dengan biaya terpakai sekitar sembilan belas koma tiga lima dan sekitar empat koma tiga fitur. Menurut kepentingan per biaya AUC sekitar nol koma tujuh sembilan sembilan dengan biaya sekitar delapan belas koma sembilan lima dan sekitar lima koma lima fitur."),
        tb("Hasil negatif yang jujur", "Pada simulasi ini pembobotan biaya tidak memberi keuntungan pada AUC maupun pada biaya terpakai, hanya memilih lebih banyak fitur murah. Itu bukan bukti bahwa pembobotan biaya tidak berguna, hanya bahwa pada anggaran dua puluh dan biaya satu sampai sepuluh yang saya tetapkan, selisihnya tidak terlihat. Pada biaya yang lebih beragam hasilnya bisa berbeda."),
        tb("Drop column", "Cara lain mengukur pentingnya fitur adalah membuangnya lalu melatih ulang dan melihat seberapa turun metrik. Ini disebut drop column. Berbeda dengan permutasi, model sempat menyesuaikan diri tanpa fitur itu, jadi ia menjawab pertanyaan lain: apakah kita masih bisa sama baik tanpanya."),
        CC(Z3, "Kode membuat fitur A, fitur B yang hampir identik dengan A, satu fitur informatif lain, dan dua fitur derau. Regresi logistik dilatih ulang tanpa fitur tertentu: tidak ada, A saja, B saja, dan A bersama B. AUC dihitung pada empat ribu butir uji, rata rata sepuluh ulangan.", "drop_column.py"),
        tb("Membaca drop column", "AUC dengan semua fitur sekitar nol koma delapan empat tujuh. Membuang A saja memberi sekitar nol koma delapan empat enam, membuang B saja sekitar nol koma delapan empat tujuh, dan membuang keduanya sekitar nol koma enam delapan tiga."),
        tb("Arti hasil", "Membuang satu fitur dari pasangan berkorelasi hampir tidak merugikan karena pasangannya menggantikan. Membuang keduanya merugikan sekitar enam belas poin. Jadi drop column per kolom akan mengatakan kedua fitur tidak penting, padahal informasinya sangat penting. Masalah yang sama dengan permutasi pada fitur berkorelasi, hanya lewat mekanisme yang berbeda."),
        tb("Memilih antara permutasi dan drop column", "Permutasi menjawab seberapa bergantung model yang ada pada fitur. Drop column menjawab apakah fitur itu perlu bila model dilatih ulang. Untuk keputusan membuang fitur dari pipeline, drop column lebih langsung menjawab, tetapi mahal karena memerlukan pelatihan ulang. Selalu uji kelompok fitur yang berkorelasi, bukan satu per satu."),
        tb("Galat perkiraan permutasi", "Kepentingan permutasi bukan angka pasti. Ada galat dari pengacakan itu sendiri, dan galat dari sampel data uji. Sebagai angka tunggal tanpa ukuran ketidakpastian, perbedaan kecil antar fitur mudah salah dibaca."),
        CC(Z4, "Kode melatih satu hutan acak, lalu menghitung kepentingan permutasi fitur nol sebanyak dua puluh kali dengan benih acakan berbeda. Hitungan dibuat untuk ukuran data uji lima ratus, dua ribu, dan sepuluh ribu, dengan satu atau lima pengulangan acak per hitungan. Simpangan baku antar hitungan dilaporkan.", "galat_permutasi.py"),
        tb("Membaca galat", "Pada lima ratus butir uji dengan satu pengulangan simpangan bakunya sekitar nol koma nol dua empat sembilan, dengan lima pengulangan sekitar nol koma nol satu nol satu. Pada dua ribu butir sekitar nol koma nol nol delapan tiga dan nol koma nol nol empat. Pada sepuluh ribu butir sekitar nol koma nol nol enam empat dan nol koma nol nol dua tujuh."),
        tb("Dua sumber penurunan galat", "Menaikkan jumlah pengulangan acak menurunkan simpangan baku sekitar setengah pada setiap ukuran data. Menaikkan ukuran data uji juga menurunkannya. Perlu dicatat bahwa simpangan baku ini hanya berasal dari pengacakan pada satu model dan satu data uji tetap. Galat karena memilih sampel data uji lain tidak diukur di sini, dan rata rata sedikit berbeda antar ukuran, dari sekitar nol koma satu enam enam sampai nol koma satu delapan delapan, yang menunjukkan bahwa galat itu ada."),
        tb("Praktik pelaporan", "Laporkan kepentingan permutasi dengan jumlah pengulangan dan ukuran data ujinya. Bila dua fitur berselisih lebih kecil dari simpangan baku antar hitungan, jangan berpura pura bahwa urutannya bermakna. Lima pengulangan murah dan cukup untuk menurunkan galat acak secara berarti pada contoh ini."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan model sederhana, dan angka adalah rata rata dari sepuluh sampai dua puluh ulangan dengan benih tetap. Kerusakan fitur di produksi dibuat sebagai nilai konstan, padahal kerusakan nyata bisa berupa pergeseran, nilai hilang, atau tertukar. Hasil pada data nyata dapat berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: membaca perubahan kepentingan satu fitur tanpa melihat fitur lain, mengira pembobotan biaya selalu menguntungkan, membuang fitur berkorelasi satu per satu, dan melaporkan kepentingan permutasi tanpa ukuran ketidakpastian."),
        tb("Ringkasan pelajaran", "Kepentingan dapat dipantau di produksi untuk mendeteksi fitur rusak. Pembobotan biaya perlu diuji, bukan diasumsikan. Drop column dan permutasi menjawab pertanyaan yang berbeda dan sama sama gagal pada fitur berkorelasi bila dibaca per kolom. Perkiraan kepentingan punya galat yang perlu dilaporkan."),
        E("H4-05-3-ex1", "mudah", "Tulis fungsi `pilih_per_biaya(imp, biaya, anggaran)` yang mengurutkan fitur menurut `imp / biaya` terbesar, ambil bila biaya masih muat dalam sisa anggaran, lalu kembalikan nama fitur terpilih yang diurutkan menurut abjad. Bila nilai sama, urutkan menurut nama.", ST("pilih_per_biaya", "imp, biaya, anggaran"), PX("""
assert pilih_per_biaya({'a': 0.5, 'b': 0.3, 'c': 0.2}, {'a': 10, 'b': 2, 'c': 2}, 6) == ['b', 'c']
assert pilih_per_biaya({'a': 1}, {'a': 5}, 4) == []
assert pilih_per_biaya({}, {}, 3) == []
assert pilih_per_biaya({'a': 1, 'b': 1}, {'a': 1, 'b': 1}, 1) == ['a']
"""), "Lewati fitur yang tidak muat lalu lanjut ke berikutnya.", X(C1)),
        E("H4-05-3-ex2", "sedang", "Tulis fungsi `jumlah_per_kelompok(imp, kelompok)` yang menjumlahkan kepentingan fitur per kelompok dan mengembalikan kamus kelompok ke jumlah dibulatkan tiga desimal.", ST("jumlah_per_kelompok", "imp, kelompok"), PX("""
assert jumlah_per_kelompok({'a': 0.2, 'b': 0.1, 'c': 0.3}, {'a': 'g1', 'b': 'g1', 'c': 'g2'}) == {'g1': 0.3, 'g2': 0.3}
assert jumlah_per_kelompok({}, {}) == {}
assert jumlah_per_kelompok({'a': 0.5}, {'a': 'x'}) == {'x': 0.5}
"""), "Pembulatan dilakukan setelah tiap penambahan.", X(C2)),
        E("H4-05-3-ex3", "sedang", "Tulis fungsi `simpangan_antar_hitungan(v)` yang mengembalikan simpangan baku populasi daftar `v` dibulatkan empat desimal, atau `None` bila kosong.", ST("simpangan_antar_hitungan", "v"), PX("""
assert simpangan_antar_hitungan([1, 1, 1]) == 0.0
assert simpangan_antar_hitungan([]) is None
assert simpangan_antar_hitungan([0, 2]) == 1.0
assert simpangan_antar_hitungan([0.1, 0.3, 0.2]) == 0.0816
"""), "Bagi jumlah kuadrat selisih dengan n, bukan n dikurangi satu.", X(C3)),
        E("H4-05-3-ex4", "menantang", "Tulis fungsi `jumlah_fitur_untuk_porsi(imp, porsi)` yang mengembalikan jumlah fitur teratas terkecil yang kepentingan kumulatifnya paling sedikit `porsi` dari total. Bila total tidak positif kembalikan nol.", ST("jumlah_fitur_untuk_porsi", "imp, porsi"), PX("""
assert jumlah_fitur_untuk_porsi({'a': 5, 'b': 3, 'c': 2}, 0.8) == 2
assert jumlah_fitur_untuk_porsi({'a': 1}, 1.0) == 1
assert jumlah_fitur_untuk_porsi({}, 0.5) == 0
assert jumlah_fitur_untuk_porsi({'a': 1, 'b': 1}, 0.5) == 1
assert jumlah_fitur_untuk_porsi({'a': 0, 'b': 0}, 0.5) == 0
"""), "Urutkan nilai dari besar ke kecil lalu jumlahkan sampai cukup.", X(C4)),
    ],
    [
        M("Membaca perubahan kepentingan satu fitur tanpa melihat fitur lain.", "Baca perubahan sebagai kumpulan karena kerusakan satu fitur menggeser yang lain."),
        M("Membuang fitur berkorelasi satu per satu berdasarkan nilai kecilnya.", "Uji drop column pada kelompok fitur yang berkorelasi."),
        M("Melaporkan kepentingan permutasi tanpa ukuran ketidakpastian.", "Laporkan jumlah pengulangan, ukuran data, dan simpangan baku antar hitungan."),
    ],
    [
        Q("Apa yang terjadi pada kepentingan fitur yang rusak menjadi konstan?", ["Turun ke nol karena mengacak kolom konstan tidak mengubah apa pun", "Naik tajam", "Tetap sama", "Menjadi negatif besar"], 0, "Kepentingan fitur dua turun dari sekitar nol koma nol delapan dua menjadi nol.", hint="Acak konstan."),
        Q("Apa hasil pembobotan biaya pada simulasi ini?", ["Tidak ada keuntungan pada AUC maupun biaya", "AUC naik tajam", "Biaya turun separuh", "Fitur tidak terpilih"], 0, "AUC sekitar nol koma delapan nol nol lawan nol koma tujuh sembilan sembilan dengan biaya terpakai hampir sama.", hint="Bandingkan dua baris."),
        Q("Mengapa membuang A saja atau B saja hampir tidak merugikan?", ["Pasangannya menggantikan", "Kedua fitur derau", "Model tidak dilatih ulang", "AUC tidak berubah selamanya"], 0, "AUC tetap sekitar nol koma delapan empat enam sampai nol koma delapan empat tujuh, tetapi turun ke sekitar nol koma enam delapan tiga bila keduanya dibuang.", hint="Fitur berkorelasi."),
        Q("Apa pengaruh menaikkan pengulangan permutasi dari satu ke lima pada simulasi ini?", ["Simpangan baku turun sekitar setengah", "Simpangan baku naik", "Rata rata berubah drastis", "Tidak ada pengaruh"], 0, "Pada dua ribu butir simpangan baku turun dari sekitar nol koma nol nol delapan tiga ke nol koma nol nol empat.", hint="Lihat kolom simpangan."),
        Q("Apa yang tidak diukur oleh simpangan baku pada contoh galat permutasi?", ["Galat karena memilih sampel data uji lain", "Galat pengacakan", "Jumlah pengulangan", "Ukuran data"], 0, "Model dan data uji tetap, hanya pengacakan yang berubah antar hitungan.", hint="Apa yang tetap."),
    ],
    [
        "Kepentingan di produksi mendeteksi fitur yang rusak, tetapi perlu dibaca sebagai kumpulan.",
        "Pembobotan biaya harus diuji karena tidak selalu menguntungkan.",
        "Drop column dan permutasi gagal pada fitur berkorelasi bila dibaca per kolom.",
        "Laporkan galat acak perkiraan kepentingan.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 4"}]
write_module("H4", 5, "Pentingnya fitur", 105, [
    "Mengukur pentingnya fitur dengan beberapa cara dan memahami batas masing masing",
    "Memakai kepentingan untuk memangkas fitur dan menjelaskan prediksi tanpa menyimpulkan sebab",
    "Memantau kepentingan di produksi dan melaporkan ketidakpastiannya"
], [l1, l2, l3], video, REF)
