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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("k prediktor dengan galat sama besar tetapi berkorelasi rho satu sama lain, MSE rata rata prediktor lawan MSE satu prediktor, simulasi seratus ribu titik, nilai sebenarnya nol")\nprint("rho | MSE satu prediktor | k sama dengan dua | k sama dengan lima | k sama dengan dua puluh")\nr = np.random.default_rng(0)\nfor rho in (0.0, 0.3, 0.7, 1.0):\n    out = []\n    for k in (1, 2, 5, 20):\n        z = r.normal(0, 1, 100000)\n        e = np.sqrt(rho) * z[:, None] + np.sqrt(1 - rho) * r.normal(0, 1, (100000, k))\n        out.append(np.mean(e.mean(1) ** 2))\n    print(rho, round(float(out[0]), 3), *[round(float(v), 3) for v in out[1:]])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.tree import DecisionTreeClassifier\nprint("pohon keputusan tunggal dalam lawan kumpulan pohon bootstrap yang dirata ratakan, AUC uji, tiga ratus butir latih, rata rata sepuluh ulangan")\nprint("jumlah pohon | AUC uji")\nks = (1, 5, 25, 100)\nres = {k: [] for k in ks}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.0, 0.0, 0.0]) + 0.8 * np.sin(2 * X[:, 3])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(300)\n    Xt, yt = buat(3000)\n    P = []\n    for t in range(100):\n        i = r.integers(0, 300, 300)\n        P.append(DecisionTreeClassifier(random_state=t).fit(X[i], y[i]).predict_proba(Xt)[:, 1])\n    for k in ks:\n        res[k].append(roc_auc_score(yt, np.mean(P[:k], axis=0)))\nfor k in ks:\n    print(k, round(float(np.mean(res[k])), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.tree import DecisionTreeClassifier\nprint("bagging pada model stabil lawan model tidak stabil, selisih AUC bagging dikurangi tunggal, empat ratus butir latih, lima puluh bootstrap, rata rata sepuluh ulangan")\nprint("model | AUC tunggal | AUC bagging | selisih")\nres = {"regresi logistik": [], "pohon dalam": [], "pohon kedalaman tiga": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.3, 0, 0]) + 0.5 * np.sin(2 * X[:, 4])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(400)\n    Xt, yt = buat(3000)\n    fs = {"regresi logistik": lambda t: LogisticRegression(max_iter=500), "pohon dalam": lambda t: DecisionTreeClassifier(random_state=t), "pohon kedalaman tiga": lambda t: DecisionTreeClassifier(max_depth=3, random_state=t)}\n    for k, f in fs.items():\n        a = roc_auc_score(yt, f(0).fit(X, y).predict_proba(Xt)[:, 1])\n        P = []\n        for t in range(50):\n            i = r.integers(0, 400, 400)\n            P.append(f(t).fit(X[i], y[i]).predict_proba(Xt)[:, 1])\n        b = roc_auc_score(yt, np.mean(P, axis=0))\n        res[k].append((a, b, b - a))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("hutan acak, AUC dari prediksi di luar kantong dibandingkan dengan AUC pada data uji terpisah, rata rata sepuluh ulangan")\nprint("jumlah butir latih | AUC luar kantong | AUC uji | AUC pada data latih sendiri")\nfor n in (200, 800, 3000):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 6))\n            z = X @ np.array([1.0, 0.8, 0.6, 0.3, 0, 0]) + 0.5 * np.sin(2 * X[:, 4])\n            return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(n)\n        Xt, yt = buat(3000)\n        rf = RandomForestClassifier(60, oob_score=True, random_state=s, n_jobs=1).fit(X, y)\n        res.append((roc_auc_score(y, rf.oob_decision_function_[:, 1]), roc_auc_score(yt, rf.predict_proba(Xt)[:, 1]), roc_auc_score(y, rf.predict_proba(X)[:, 1])))\n    print(n, *[round(float(a), 3) for a in np.mean(res, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("boosting dengan pohon kedalaman tiga, AUC latih dan uji menurut jumlah putaran dan laju belajar, tiga ratus butir latih dengan label berderau, rata rata sepuluh ulangan")\nprint("laju belajar | jumlah putaran | AUC latih | AUC uji")\nfor lr in (0.3, 0.05):\n    res = {k: [] for k in (10, 50, 200)}\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 6))\n            z = X @ np.array([1.0, 0.8, 0.6, 0.0, 0.0, 0.0])\n            return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(300)\n        Xt, yt = buat(3000)\n        m = GradientBoostingClassifier(n_estimators=200, learning_rate=lr, max_depth=3, random_state=s).fit(X, y)\n        for k, (a, b) in zip(res, zip(m.staged_predict_proba(X), m.staged_predict_proba(Xt))):\n            pass\n        st = list(zip(m.staged_predict_proba(X), m.staged_predict_proba(Xt)))\n        for k in res:\n            res[k].append((roc_auc_score(y, st[k - 1][0][:, 1]), roc_auc_score(yt, st[k - 1][1][:, 1])))\n    for k, v in res.items():\n        print(lr, k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("label dibalik secara acak pada data latih dengan peluang tertentu, boosting lawan hutan acak, AUC pada data uji dengan label bersih, enam ratus butir latih, rata rata sepuluh ulangan")\nprint("peluang label dibalik | boosting | hutan acak")\nfor q in (0.0, 0.1, 0.25, 0.4):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(m):\n            X = r.normal(0, 1, (m, 6))\n            z = X[:, :3] @ np.array([1.5, 1.0, 0.7]) + 0.7 * X[:, 3] * X[:, 4]\n            return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(600)\n        yb = np.where(r.random(600) < q, 1 - y, y)\n        Xt, yt = buat(3000)\n        a = roc_auc_score(yt, GradientBoostingClassifier(n_estimators=60, max_depth=3, random_state=s).fit(X, yb).predict_proba(Xt)[:, 1])\n        b = roc_auc_score(yt, RandomForestClassifier(60, min_samples_leaf=3, random_state=s, n_jobs=1).fit(X, yb).predict_proba(Xt)[:, 1])\n        res.append((a, b))\n    print(q, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("rata rata probabilitas tiga model dari keluarga berbeda lawan tiga hutan acak berbeda benih, serta korelasi galat antar anggota, AUC uji, lima ratus butir latih, rata rata sepuluh ulangan")\nprint("kelompok | AUC anggota terbaik | AUC rata rata anggota | korelasi galat rata rata antar pasangan")\nres = {"tiga keluarga berbeda": [], "tiga hutan acak benih berbeda": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 1.0 * np.sin(2 * X[:, 3]) + 0.8 * X[:, 4] * X[:, 5]\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(500)\n    Xt, yt = buat(4000)\n    g1 = [LogisticRegression(max_iter=1000), KNeighborsClassifier(25), RandomForestClassifier(60, min_samples_leaf=3, random_state=s, n_jobs=1)]\n    g2 = [RandomForestClassifier(60, min_samples_leaf=3, random_state=s * 10 + i, n_jobs=1) for i in range(3)]\n    for nama, g in (("tiga keluarga berbeda", g1), ("tiga hutan acak benih berbeda", g2)):\n        P = np.array([m.fit(X, y).predict_proba(Xt)[:, 1] for m in g])\n        E = P - yt\n        c = np.mean([np.corrcoef(E[i], E[j])[0, 1] for i in range(3) for j in range(i + 1, 3)])\n        res[nama].append((max(roc_auc_score(yt, p) for p in P), roc_auc_score(yt, P.mean(0)), c))\n        res[nama][-1] = (res[nama][-1][0], res[nama][-1][1], c)\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("rata rata sederhana lawan rata rata tertimbang menurut skor validasi lawan model terbaik tunggal, tiga model berbeda, AUC uji, empat ratus butir latih, tiga ratus butir validasi, rata rata dua puluh ulangan")\nprint("cara menggabungkan | AUC uji")\nres = {"model terbaik menurut validasi": [], "rata rata sederhana": [], "rata rata tertimbang skor validasi": []}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 1.0 * np.sin(2 * X[:, 3]) + 0.8 * X[:, 4] * X[:, 5]\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(400)\n    Xv, yv = buat(300)\n    Xt, yt = buat(4000)\n    ms = [LogisticRegression(max_iter=1000), KNeighborsClassifier(25), RandomForestClassifier(60, min_samples_leaf=3, random_state=s, n_jobs=1)]\n    Pv, Pt = [], []\n    for m in ms:\n        m.fit(X, y)\n        Pv.append(m.predict_proba(Xv)[:, 1])\n        Pt.append(m.predict_proba(Xt)[:, 1])\n    sv = np.array([roc_auc_score(yv, p) for p in Pv])\n    w = np.maximum(sv - 0.5, 0)\n    w = w / w.sum()\n    res["model terbaik menurut validasi"].append(roc_auc_score(yt, Pt[int(np.argmax(sv))]))\n    res["rata rata sederhana"].append(roc_auc_score(yt, np.mean(Pt, axis=0)))\n    res["rata rata tertimbang skor validasi"].append(roc_auc_score(yt, np.tensordot(w, np.array(Pt), 1)))\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_predict\nfrom sklearn.metrics import roc_auc_score\nprint("stacking dengan pelatih tingkat dua regresi logistik, prediksi tingkat satu dari hutan acak dengan daun penuh dan regresi logistik, dilatih dengan prediksi dalam sampel lawan prediksi di luar lipatan, AUC uji, tiga ratus butir latih, rata rata sepuluh ulangan")\nprint("cara melatih pelatih tingkat dua | AUC uji | bobot rata rata pada hutan acak")\nres = {"prediksi dalam sampel": [], "prediksi di luar lipatan": [], "hanya hutan acak": [], "hanya regresi logistik": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 0.5 * np.sin(2 * X[:, 3])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(300)\n    Xt, yt = buat(4000)\n    rf = RandomForestClassifier(60, random_state=s, n_jobs=1)\n    lr = LogisticRegression(max_iter=1000)\n    A_in = np.column_stack([rf.fit(X, y).predict_proba(X)[:, 1], lr.fit(X, y).predict_proba(X)[:, 1]])\n    A_out = np.column_stack([cross_val_predict(RandomForestClassifier(60, random_state=s, n_jobs=1), X, y, cv=5, method="predict_proba")[:, 1], cross_val_predict(LogisticRegression(max_iter=1000), X, y, cv=5, method="predict_proba")[:, 1]])\n    Tt = np.column_stack([rf.fit(X, y).predict_proba(Xt)[:, 1], lr.fit(X, y).predict_proba(Xt)[:, 1]])\n    for nama, A in (("prediksi dalam sampel", A_in), ("prediksi di luar lipatan", A_out)):\n        m2 = LogisticRegression(max_iter=1000).fit(A, y)\n        res[nama].append((roc_auc_score(yt, m2.predict_proba(Tt)[:, 1]), m2.coef_[0][0]))\n    res["hanya hutan acak"].append((roc_auc_score(yt, Tt[:, 0]), float("nan")))\n    res["hanya regresi logistik"].append((roc_auc_score(yt, Tt[:, 1]), float("nan")))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.nanmean(v, axis=0)])\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("jaringan saraf kecil dengan benih awal berbeda, AUC uji dari satu jaringan lawan rata rata beberapa jaringan, tiga ratus butir latih, rata rata enam ulangan")\nprint("jumlah jaringan | AUC uji rata rata ensemble | simpangan baku AUC antar ulangan")\nks = (1, 3, 6)\nres = {k: [] for k in ks}\nfor s in range(6):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 1.0 * np.sin(2 * X[:, 3])\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(300)\n    Xt, yt = buat(3000)\n    P = [MLPClassifier((24,), max_iter=300, alpha=1e-3, random_state=10 * s + i).fit(X, y).predict_proba(Xt)[:, 1] for i in range(6)]\n    for k in ks:\n        res[k].append(roc_auc_score(yt, np.mean(P[:k], axis=0)))\nfor k in ks:\n    print(k, round(float(np.mean(res[k])), 3), round(float(np.std(res[k])), 4))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.metrics import accuracy_score, log_loss, roc_auc_score\nprint("tiga model digabung dengan suara mayoritas keras lawan rata rata probabilitas lunak, akurasi, AUC, dan log loss, empat ratus butir latih, rata rata dua puluh ulangan")\nprint("cara menggabungkan | akurasi | AUC | log loss")\nres = {"suara mayoritas keras": [], "rata rata probabilitas lunak": []}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(m):\n        X = r.normal(0, 1, (m, 6))\n        z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 1.0 * np.sin(2 * X[:, 3]) + 0.8 * X[:, 4] * X[:, 5]\n        return X, (r.random(m) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(400)\n    Xt, yt = buat(4000)\n    ms = [LogisticRegression(max_iter=1000), KNeighborsClassifier(25), RandomForestClassifier(60, min_samples_leaf=3, random_state=s, n_jobs=1)]\n    P = np.array([m.fit(X, y).predict_proba(Xt)[:, 1] for m in ms])\n    vote = (P > 0.5).sum(0)\n    hard = (vote >= 2).astype(int)\n    hs = vote / 3\n    soft = P.mean(0)\n    res["suara mayoritas keras"].append((accuracy_score(yt, hard), roc_auc_score(yt, hs), log_loss(yt, np.clip(hs, 0.05, 0.95))))\n    res["rata rata probabilitas lunak"].append((accuracy_score(yt, (soft > 0.5).astype(int)), roc_auc_score(yt, soft), log_loss(yt, np.clip(soft, 0.05, 0.95))))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingRegressor\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.tree import DecisionTreeRegressor\nprint("regresi satu dimensi dengan hubungan sinus, galat uji dibagi menjadi bias kuadrat dan varians dengan seratus data latih berbeda, titik uji tetap, lima konfigurasi")\nprint("konfigurasi | MSE uji | bias kuadrat | varians")\nxt = np.linspace(-3, 3, 200)\nft = np.sin(xt)\ndef pas(nama, X, y, s):\n    if nama == "regresi linear tunggal":\n        return LinearRegression().fit(X, y).predict(xt[:, None])\n    if nama == "pohon dalam tunggal":\n        return DecisionTreeRegressor(random_state=s).fit(X, y).predict(xt[:, None])\n    if nama == "pohon dalam bagging":\n        r = np.random.default_rng(s)\n        return np.mean([DecisionTreeRegressor(random_state=t).fit(X[i], y[i]).predict(xt[:, None]) for t in range(20) for i in [r.integers(0, len(y), len(y))]], axis=0)\n    if nama == "regresi linear bagging":\n        r = np.random.default_rng(s)\n        return np.mean([LinearRegression().fit(X[i], y[i]).predict(xt[:, None]) for t in range(20) for i in [r.integers(0, len(y), len(y))]], axis=0)\n    return GradientBoostingRegressor(n_estimators=100, max_depth=1, learning_rate=0.3, random_state=s).fit(X, y).predict(xt[:, None])\nfor nama in ("regresi linear tunggal", "regresi linear bagging", "pohon dalam tunggal", "pohon dalam bagging", "boosting tunggul"):\n    P = []\n    for s in range(60):\n        r = np.random.default_rng(1000 + s)\n        X = r.uniform(-3, 3, (100, 1))\n        y = np.sin(X[:, 0]) + r.normal(0, 0.4, 100)\n        P.append(pas(nama, X, y, s))\n    P = np.array(P)\n    bias2 = np.mean((P.mean(0) - ft) ** 2)\n    var = np.mean(P.var(0))\n    mse = np.mean((P - ft) ** 2)\n    print(nama, round(float(mse), 3), round(float(bias2), 3), round(float(var), 3))\n'

A1 = """
def rata_prediksi(daftar):
    if not daftar:
        return []
    n = len(daftar)
    return [round(sum(p[i] for p in daftar) / n, 3) for i in range(len(daftar[0]))]
"""
A2 = """
def voting_mayoritas(suara):
    if not suara:
        return []
    out = []
    for i in range(len(suara[0])):
        hit = {}
        for s in suara:
            hit[s[i]] = hit.get(s[i], 0) + 1
        out.append(sorted(hit, key=lambda k: (-hit[k], k))[0])
    return out
"""
A3 = """
def bootstrap_indeks(acak, n):
    return [min(int(a * n), n - 1) for a in acak]
"""
A4 = """
def oob_indeks(indeks, n):
    ada = set(indeks)
    return [i for i in range(n) if i not in ada]
"""
B1 = """
def varians_rata(var, rho, k):
    return round(var * (rho + (1 - rho) / k), 4)
"""
B2 = """
def bobot_dari_skor(skor):
    if not skor:
        return []
    w = [max(s - 0.5, 0.0) for s in skor]
    t = sum(w)
    if t == 0:
        return [round(1 / len(skor), 3) for _ in skor]
    return [round(v / t, 3) for v in w]
"""
B3 = """
def rata_tertimbang(pred, bobot):
    t = sum(bobot)
    if not pred or t == 0:
        return None
    n = len(pred[0])
    return [round(sum(w * p[i] for w, p in zip(bobot, pred)) / t, 3) for i in range(n)]
"""
B4 = """
def korelasi_galat(e1, e2):
    n = len(e1)
    if n < 2:
        return None
    m1, m2 = sum(e1) / n, sum(e2) / n
    a = sum((x - m1) * (y - m2) for x, y in zip(e1, e2))
    b = (sum((x - m1) ** 2 for x in e1) * sum((y - m2) ** 2 for y in e2)) ** 0.5
    if b == 0:
        return None
    return round(a / b, 3)
"""
C1 = """
def residu(y, pred):
    return [round(a - b, 3) for a, b in zip(y, pred)]
"""
C2 = """
def boost_tambah(pred, koreksi, lr):
    return [round(p + lr * c, 3) for p, c in zip(pred, koreksi)]
"""
C3 = """
def isi_oof(n, lipatan):
    out = [None] * n
    for indeks, pred in lipatan:
        for i, p in zip(indeks, pred):
            out[i] = p
    return out
"""
C4 = """
def biaya_ensemble(n_anggota, ms_anggota, overhead):
    return round(n_anggota * ms_anggota + overhead, 3)
"""

l1 = lesson(
    "H5-03-1",
    "Mengapa ensemble bekerja: rata rata, bagging, model stabil, dan perkiraan di luar kantong",
    35,
    [
        "Menjelaskan mengapa merata ratakan model menurunkan galat dan kapan tidak",
        "Menjalankan bagging pada pohon dan membaca hasilnya",
        "Membedakan model yang diuntungkan dan tidak diuntungkan oleh bagging",
        "Memakai perkiraan di luar kantong sebagai ukuran kualitas"
    ],
    [
        tb("Banyak model lebih baik dari satu", "Ensemble adalah gabungan beberapa model yang prediksinya dirata ratakan, diberi suara, atau dikombinasikan oleh model lain. Hampir semua juara kompetisi data tabular memakai ensemble, dan banyak sistem produksi juga. Alasannya sederhana tetapi punya syarat: ensemble membantu bila anggotanya membuat galat yang berbeda."),
        tb("Dasar matematika singkat", "Misalkan setiap anggota membuat galat dengan varians yang sama. Bila galat antar anggota tidak berkorelasi, varians rata rata dari k anggota adalah varians satu anggota dibagi k. Bila galatnya berkorelasi sebesar rho, varians rata rata adalah varians dikali rho ditambah satu dikurangi rho dibagi k. Korelasi menjadi batas bawah yang tidak dapat dilampaui dengan menambah anggota."),
        CC(X1, "Kode mensimulasikan k prediktor dengan galat berukuran sama tetapi berkorelasi rho satu sama lain. Galat kuadrat rata rata dari rata rata prediktor dihitung untuk k sama dengan satu, dua, lima, dan dua puluh, pada korelasi nol, nol koma tiga, nol koma tujuh, dan satu.", "variansi_rata_rata.py"),
        tb("Membaca simulasi variansi", "Tanpa korelasi galat turun mengikuti satu per k: sekitar nol koma lima nol satu pada dua anggota, nol koma dua pada lima, dan nol koma nol lima pada dua puluh. Dengan korelasi nol koma tiga turun hanya ke sekitar nol koma enam empat tujuh, nol koma empat empat satu, dan nol koma tiga tiga tujuh. Dengan korelasi nol koma tujuh ke sekitar nol koma delapan empat lima, nol koma tujuh enam lima, dan nol koma tujuh satu enam."),
        tb("Korelasi satu", "Bila semua anggota membuat galat yang sama persis, rata rata tidak membantu sama sekali: galat tetap sekitar satu pada semua jumlah anggota. Ini sebabnya sepuluh salinan dari model yang sama tidak berguna, dan sebabnya keragaman anggota menjadi syarat utama. Angka ini cocok dengan rumus karena galat dibuat dari komponen bersama dan komponen mandiri."),
        tb("Bagging", "Bagging membuat keragaman dengan melatih tiap anggota pada sampel bootstrap, yaitu sampel dengan pengembalian dari data latih. Tiap sampel berisi sekitar enam puluh tiga persen butir unik. Prediksi akhir adalah rata rata prediksi seluruh anggota. Model yang dipakai biasanya pohon dalam, karena pohon mudah berubah bila datanya sedikit berubah."),
        CC(X2, "Kode melatih pohon keputusan dalam pada tiga ratus butir dengan sampel bootstrap, lalu merata ratakan probabilitas satu, lima, dua puluh lima, dan seratus pohon. AUC dihitung pada tiga ribu butir uji, rata rata sepuluh ulangan.", "bagging_pohon.py"),
        tb("Membaca bagging pohon", "Satu pohon dalam memberi AUC sekitar nol koma enam dua enam. Lima pohon naik ke sekitar nol koma tujuh nol enam, dua puluh lima ke sekitar nol koma tujuh empat lima, dan seratus ke sekitar nol koma tujuh lima lima. Kenaikannya terbesar pada penambahan awal dan melambat setelah itu."),
        tb("Arti bagging pohon", "Seratus pohon menaikkan AUC sekitar tiga belas poin dari satu pohon, tanpa mengubah jenis model. Penambahan dari dua puluh lima ke seratus pohon hanya sekitar satu poin, sehingga biaya empat kali lipat memberi keuntungan kecil. Hutan acak menambah satu hal lagi, yaitu memilih subset fitur di tiap pemisahan, supaya pohon makin tidak berkorelasi."),
        tb("Tidak semua model diuntungkan", "Bagging mengurangi varians, bukan bias. Model yang sudah stabil, yang hasilnya hampir tidak berubah bila datanya sedikit berubah, tidak banyak diuntungkan. Regresi logistik adalah contoh model stabil, sedangkan pohon dalam adalah contoh model tidak stabil."),
        CC(X3, "Kode membandingkan AUC satu model dengan AUC rata rata lima puluh model bootstrap untuk regresi logistik, pohon dalam, dan pohon kedalaman tiga, pada empat ratus butir latih. AUC dihitung pada tiga ribu butir uji, rata rata sepuluh ulangan.", "bagging_stabil.py"),
        tb("Membaca model stabil", "Regresi logistik sekitar nol koma tujuh sembilan sembilan baik tunggal maupun bagging, selisih nol. Pohon dalam naik dari sekitar nol koma enam satu sembilan ke nol koma tujuh lima nol, selisih sekitar nol koma satu tiga satu. Pohon kedalaman tiga naik dari sekitar nol koma tujuh nol satu ke nol koma tujuh enam tujuh, selisih sekitar nol koma nol enam enam."),
        tb("Arti model stabil", "Semakin tidak stabil modelnya, semakin besar keuntungan bagging. Pohon dalam yang menghafal data mendapat keuntungan terbesar, pohon dangkal yang lebih stabil mendapat setengahnya, dan regresi logistik tidak mendapat apa apa. Pada contoh ini regresi logistik tunggal sekitar nol koma tujuh sembilan sembilan masih lebih baik dari bagging pohon dalam sekitar nol koma tujuh lima nol. Bagging memperbaiki model yang buruk karena varians, tetapi tidak selalu melampaui model yang lebih cocok."),
        tb("Perkiraan di luar kantong", "Karena tiap pohon hanya melihat sekitar enam puluh tiga persen butir, sekitar tiga puluh tujuh persen sisanya, disebut di luar kantong, tidak dilihat pohon itu. Prediksi tiap butir dari pohon yang tidak melihatnya dapat dirata ratakan menjadi perkiraan kualitas yang tidak memerlukan data uji terpisah."),
        CC(X4, "Kode melatih hutan acak seratus pohon dengan perkiraan di luar kantong pada dua ratus, delapan ratus, dan tiga ribu butir latih. AUC dari prediksi di luar kantong dibandingkan dengan AUC pada tiga ribu butir uji terpisah dan dengan AUC pada data latih sendiri, rata rata sepuluh ulangan.", "perkiraan_oob.py"),
        tb("Membaca perkiraan di luar kantong", "AUC di luar kantong sekitar nol koma tujuh tiga tiga, nol koma tujuh lima tujuh, dan nol koma tujuh enam tiga pada tiga ukuran data. AUC uji sekitar nol koma tujuh empat empat, nol koma tujuh enam delapan, dan nol koma tujuh tujuh lima. AUC pada data latih sendiri adalah satu koma nol pada semuanya karena model menghafal."),
        tb("Arti perkiraan di luar kantong", "Perkiraan di luar kantong sedikit lebih rendah daripada AUC uji, sekitar satu poin. Kemungkinan penyebabnya adalah tiap butir dinilai oleh hanya sekitar sepertiga pohon sehingga prediksinya lebih berderau, tetapi hal itu tidak diperiksa. Pelajaran praktisnya: perkiraan ini cukup dekat untuk pemeriksaan cepat, dan AUC pada data latih tidak boleh dipakai sama sekali."),
        tb("Biaya ensemble", "Ensemble tidak gratis. Waktu pelatihan dan prediksi naik kira kira sebanding dengan jumlah anggota, memori ikut naik, dan model menjadi lebih sulit dijelaskan. Keuntungan melambat seiring bertambahnya anggota, seperti terlihat pada kurva bagging di atas."),
        tb("Memilih jumlah anggota", "Pilih jumlah anggota dengan melihat kurva kualitas terhadap jumlah anggota pada data validasi. Berhenti ketika kenaikan kurang dari ketidakpastian pengukuran atau kurang dari nilai yang sepadan dengan biaya tambahan. Hutan dengan seratus sampai lima ratus pohon sering sudah cukup, tetapi angka itu harus dicek pada datamu."),
        tb("Mengukur keragaman", "Keragaman anggota dapat diukur langsung. Hitung korelasi antara galat dua model pada data validasi, atau seberapa sering keduanya memberi keputusan berbeda. Anggota yang korelasinya sangat tinggi menambah biaya tanpa menambah banyak informasi, dan lebih baik diganti dengan model dari keluarga lain atau dengan fitur yang berbeda. Pelajaran kedua memberi contoh pengukuran ini pada tiga keluarga model."),
        tb("Hutan acak sebagai bagging yang diperbaiki", "Hutan acak sering dianggap model tersendiri, padahal ia bagging pohon dengan satu tambahan: tiap pemisahan hanya mempertimbangkan sebagian fitur yang dipilih acak. Tambahan itu menurunkan korelasi antar pohon, sehingga rata rata lebih efektif. Karena itu hutan acak biasanya mengalahkan bagging pohon biasa dengan jumlah pohon yang sama, dan tetap menjadi pembanding yang kuat sebelum mencoba yang lebih rumit."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata sepuluh ulangan dengan benih tetap. Simulasi variansi memakai galat Gaussian yang saya bangun dari komponen bersama. Pada data nyata korelasi galat antar model tidak diketahui dan harus diukur dari prediksi pada data validasi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menggabungkan model yang hampir identik, mengira menambah anggota selalu membantu, memakai bagging pada model yang sudah stabil dan berharap banyak, dan melaporkan kualitas dari data latih."),
        tb("Ringkasan pelajaran", "Rata rata menurunkan varians sampai batas yang ditentukan korelasi galat. Bagging menciptakan keragaman lewat bootstrap dan paling membantu model tidak stabil. Perkiraan di luar kantong memberi ukuran kualitas tanpa data uji. Biaya ensemble naik sebanding dengan jumlah anggota."),
        E("H5-03-1-ex1", "mudah", "Tulis fungsi `rata_prediksi(daftar)` yang menerima daftar prediksi dari beberapa model, tiap prediksi berupa daftar bilangan dengan panjang sama, dan mengembalikan rata rata per posisi dibulatkan tiga desimal. Kembalikan daftar kosong bila `daftar` kosong.", ST("rata_prediksi", "daftar"), PX("""
assert rata_prediksi([[1, 2], [3, 4]]) == [2.0, 3.0]
assert rata_prediksi([]) == []
assert rata_prediksi([[0.5, 0.25]]) == [0.5, 0.25]
assert rata_prediksi([[1], [2], [2]]) == [1.667]
"""), "Jumlahkan per posisi lalu bagi dengan banyak model.", X(A1)),
        E("H5-03-1-ex2", "sedang", "Tulis fungsi `bootstrap_indeks(acak, n)` yang mengubah daftar bilangan acak `a` di antara nol dan satu menjadi indeks `min(int(a * n), n - 1)`.", ST("bootstrap_indeks", "acak, n"), PX("""
assert bootstrap_indeks([0.0, 0.5, 0.99], 4) == [0, 2, 3]
assert bootstrap_indeks([], 3) == []
assert bootstrap_indeks([1.0], 3) == [2]
"""), "Batasi indeks agar tidak melebihi n dikurangi satu.", X(A3)),
        E("H5-03-1-ex3", "sedang", "Tulis fungsi `oob_indeks(indeks, n)` yang mengembalikan indeks dari nol sampai `n - 1` yang tidak muncul pada daftar `indeks`, dalam urutan naik.", ST("oob_indeks", "indeks, n"), PX("""
assert oob_indeks([0, 0, 2], 4) == [1, 3]
assert oob_indeks([], 2) == [0, 1]
assert oob_indeks([0, 1], 2) == []
assert oob_indeks([5], 3) == [0, 1, 2]
"""), "Ubah daftar menjadi himpunan agar pencarian cepat.", X(A4)),
        E("H5-03-1-ex4", "menantang", "Tulis fungsi `varians_rata(var, rho, k)` yang mengembalikan varians rata rata `k` prediktor dengan varians masing masing `var` dan korelasi antar galat `rho`, yaitu `var * (rho + (1 - rho) / k)` dibulatkan empat desimal.", ST("varians_rata", "var, rho, k"), PX("""
assert varians_rata(1, 0, 4) == 0.25
assert varians_rata(1, 1, 10) == 1.0
assert varians_rata(2, 0.5, 2) == 1.5
assert varians_rata(1, 0.3, 5) == 0.44
"""), "Korelasi satu membuat jumlah anggota tidak berpengaruh.", X(B1)),
    ],
    [
        M("Menggabungkan model yang hampir identik.", "Pastikan anggota membuat galat berbeda, ukur korelasi galat pada data validasi."),
        M("Mengira menambah anggota selalu membantu banyak.", "Lihat kurva kualitas terhadap jumlah anggota dan berhenti saat kenaikan kecil."),
        M("Melaporkan kualitas hutan acak dari data latih.", "Pakai perkiraan di luar kantong atau data uji terpisah."),
    ],
    [
        Q("Mengapa sepuluh salinan model yang sama tidak berguna?", ["Galatnya berkorelasi sempurna sehingga rata rata tidak menurunkan galat", "Salinan lebih lambat", "Salinan memakai data berbeda", "Galatnya negatif"], 0, "Pada korelasi satu, galat tetap sekitar satu untuk semua jumlah anggota.", hint="Korelasi."),
        Q("Berapa kenaikan AUC dari satu pohon dalam ke seratus pohon bootstrap pada contoh ini?", ["Sekitar tiga belas poin", "Sekitar nol", "Sekitar satu poin", "Turun"], 0, "AUC naik dari sekitar nol koma enam dua enam ke nol koma tujuh lima lima.", hint="Bandingkan dua ujung kurva."),
        Q("Mengapa bagging tidak membantu regresi logistik pada contoh ini?", ["Model itu stabil sehingga variansnya sudah kecil", "Regresi logistik tidak punya data", "Bootstrap gagal", "AUC tidak berlaku"], 0, "Selisih AUC bagging dan tunggal sekitar nol.", hint="Stabil."),
        Q("Berapa persen butir yang kira kira ada di luar kantong tiap pohon?", ["Sekitar tiga puluh tujuh persen", "Sekitar sembilan puluh persen", "Sekitar sepuluh persen", "Nol"], 0, "Sampel bootstrap berisi sekitar enam puluh tiga persen butir unik.", hint="Satu dikurangi enam puluh tiga."),
        Q("Mengapa AUC pada data latih sendiri tidak boleh dipakai pada hutan acak?", ["Model menghafal sehingga nilainya satu", "Terlalu rendah", "Tidak dapat dihitung", "Bergantung pada benih"], 0, "AUC latih sekitar satu koma nol pada semua ukuran data.", hint="Hafal."),
    ],
    [
        "Rata rata menurunkan varians sampai batas yang ditentukan korelasi galat.",
        "Bagging paling membantu model yang tidak stabil.",
        "Perkiraan di luar kantong memberi ukuran kualitas tanpa data uji.",
        "Biaya ensemble naik sebanding dengan jumlah anggota.",
    ],
    [],
)

l2 = lesson(
    "H5-03-2",
    "Boosting dan keragaman: putaran, derau label, keluarga model berbeda, dan bobot anggota",
    35,
    [
        "Menjelaskan cara kerja boosting dan risiko overfitting pada putaran banyak",
        "Membandingkan boosting dan hutan acak pada label berderau",
        "Mengukur keragaman anggota lewat korelasi galat",
        "Menentukan bobot anggota ensemble dari skor validasi"
    ],
    [
        tb("Gagasan boosting", "Bagging melatih anggota secara paralel dan merata ratakan hasilnya untuk mengurangi varians. Boosting melatih anggota secara berurutan: tiap anggota baru berusaha memperbaiki kesalahan gabungan anggota sebelumnya. Pada boosting gradien, anggota baru dilatih untuk memprediksi residu, yaitu selisih antara label dan prediksi saat ini, dan prediksi diperbarui dengan menambahkan sebagian kecil keluarannya."),
        tb("Laju belajar", "Bagian kecil yang ditambahkan disebut laju belajar. Laju kecil membuat tiap anggota berperan sedikit sehingga perlu lebih banyak putaran, tetapi hasilnya biasanya lebih halus dan lebih tahan overfitting. Laju besar menyesuaikan data latih dengan cepat. Jumlah putaran dan laju belajar saling bergantung, jadi keduanya harus disetel bersama."),
        CC(Y1, "Kode melatih boosting gradien dengan pohon kedalaman tiga pada tiga ratus butir, dengan laju belajar nol koma tiga dan nol koma nol lima. AUC latih dan uji dihitung setelah sepuluh, lima puluh, dan dua ratus putaran, rata rata sepuluh ulangan.", "putaran_boosting.py"),
        tb("Membaca putaran boosting", "Dengan laju nol koma tiga AUC latih sudah sekitar nol koma sembilan lima satu pada sepuluh putaran dan satu koma nol pada lima puluh, sementara AUC uji turun dari sekitar nol koma tujuh lima nol ke nol koma tujuh tiga empat lalu nol koma tujuh dua lima. Dengan laju nol koma nol lima AUC uji naik dari sekitar nol koma tujuh tiga sembilan ke nol koma tujuh lima enam pada lima puluh putaran, lalu turun ke nol koma tujuh empat tiga pada dua ratus."),
        tb("Arti putaran boosting", "Boosting dapat overfitting bila terlalu banyak putaran, dan puncaknya lebih awal pada laju besar. Pada laju besar puncak sudah tercapai atau terlewati pada sepuluh putaran, sedangkan pada laju kecil puncaknya sekitar lima puluh. Skor uji tertinggi di antara titik yang diuji untuk kedua pengaturan sekitar nol koma tujuh lima nol dan nol koma tujuh lima enam, selisih yang kecil. Gunakan penghentian dini berdasarkan data validasi, bukan jumlah putaran tetap."),
        tb("Boosting dan derau label", "Karena boosting terus memusatkan perhatian pada contoh yang masih salah, ia berisiko mengejar contoh yang labelnya salah. Hutan acak merata ratakan banyak pohon yang masing masing melihat sampel berbeda, sehingga label salah tersebar dan dampaknya lebih kecil. Hal ini sering disebut sebagai alasan hutan acak lebih tahan derau, tetapi besarnya harus diukur."),
        CC(Y2, "Kode membalik label latih secara acak dengan peluang nol, sepuluh, dua puluh lima, dan empat puluh persen, lalu membandingkan boosting dan hutan acak enam puluh pohon. Keduanya dinilai pada data uji dengan label bersih, enam ratus butir latih, rata rata sepuluh ulangan.", "boosting_derau.py"),
        tb("Membaca derau label", "Tanpa derau boosting sekitar nol koma delapan satu tiga dan hutan sekitar nol koma delapan satu tujuh. Dengan sepuluh persen sekitar nol koma tujuh sembilan sembilan lawan nol koma delapan nol nol. Dengan dua puluh lima persen sekitar nol koma tujuh lima tiga lawan nol koma tujuh lima delapan, dan dengan empat puluh persen sekitar nol koma enam dua dua lawan nol koma enam tiga nol."),
        tb("Arti derau label", "Hutan acak sedikit lebih baik di semua tingkat derau, tetapi selisihnya hanya sekitar nol koma nol nol satu sampai nol koma nol nol delapan, yang kecil bila dibandingkan dengan derau antar ulangan. Pada pengaturan ini tidak ada bukti bahwa boosting jauh lebih rentan terhadap derau. Hasil ini bergantung pada boosting dengan enam puluh putaran dan kedalaman tiga, dan boosting dengan putaran lebih banyak mungkin berbeda."),
        tb("Keragaman antar keluarga", "Cara lain menciptakan keragaman adalah menggabungkan keluarga model berbeda. Model linear, tetangga terdekat, dan pohon membuat jenis kesalahan yang berbeda karena asumsinya berbeda. Gabungan keluarga sering lebih bermanfaat daripada gabungan banyak anggota dari keluarga yang sama dengan benih berbeda."),
        CC(Y3, "Kode membandingkan dua kelompok tiga anggota: regresi logistik, tetangga terdekat, dan hutan acak sebagai tiga keluarga, lawan tiga hutan acak dengan benih berbeda. Dilaporkan AUC anggota terbaik, AUC rata rata probabilitas, dan korelasi galat rata rata antar pasangan. Data lima ratus butir latih, rata rata sepuluh ulangan.", "keragaman_keluarga.py"),
        tb("Membaca keragaman", "Tiga keluarga berbeda memberi anggota terbaik sekitar nol koma tujuh sembilan enam dan rata rata sekitar nol koma delapan nol lima, dengan korelasi galat sekitar nol koma sembilan lima lima. Tiga hutan acak berbeda benih memberi anggota terbaik dan rata rata sama, sekitar nol koma tujuh sembilan dua, dengan korelasi galat sekitar nol koma sembilan delapan sembilan."),
        tb("Arti keragaman", "Gabungan tiga keluarga menambah sekitar nol koma nol nol sembilan AUC dari anggota terbaiknya, sedangkan gabungan tiga hutan tidak menambah apa apa. Korelasi galat memang lebih rendah pada keluarga berbeda, tetapi keduanya masih sangat tinggi. Pada data ini label dibuat berderau besar sehingga sebagian besar galat tidak dapat diprediksi model mana pun, dan ruang untuk perbaikan oleh ensemble kecil. Kecilnya korelasi tidak identik dengan besarnya keuntungan."),
        tb("Menentukan bobot", "Ketika anggota punya kualitas berbeda, rata rata tertimbang dapat lebih baik daripada rata rata sederhana. Bobot biasanya diturunkan dari skor validasi, misalnya sebanding dengan selisih skor dari tebakan acak. Risikonya adalah bobot yang dipelajari dari data validasi kecil ikut berderau."),
        CC(Y4, "Kode membandingkan tiga cara menggabungkan regresi logistik, tetangga terdekat, dan hutan acak: memilih model terbaik menurut validasi, rata rata sederhana, dan rata rata tertimbang menurut skor validasi dikurangi nol koma lima. Data latih empat ratus butir, validasi tiga ratus butir, rata rata dua puluh ulangan.", "bobot_anggota.py"),
        tb("Membaca bobot", "Memilih model terbaik menurut validasi memberi AUC uji sekitar nol koma tujuh delapan lima. Rata rata sederhana sekitar nol koma delapan nol nol dan rata rata tertimbang sekitar nol koma delapan nol nol juga. Kedua rata rata sama sampai tiga desimal."),
        tb("Arti bobot", "Menggabungkan menambah sekitar satu koma lima poin dibanding memilih satu model, tetapi bobot tidak menambah apa apa dibanding rata rata sederhana. Ketika anggota kira kira setara kualitasnya, rata rata sederhana sulit dikalahkan dan tidak punya parameter yang bisa ikut berderau. Bobot layak dicoba hanya bila kualitas anggota sangat berbeda."),
        tb("Memilih strategi", "Aturan praktis: mulai dari rata rata sederhana atas beberapa model yang sama baiknya dan berbeda keluarga. Tambahkan bobot atau tingkat kedua hanya bila ada bukti pada data validasi yang cukup besar. Setiap lapisan tambahan menambah risiko overfitting pada data validasi dan menambah beban perawatan."),
        tb("Penghentian dini", "Penghentian dini memakai data validasi untuk memilih jumlah putaran. Latih boosting sampai batas atas yang besar, catat skor validasi setelah tiap putaran, dan pilih putaran dengan skor terbaik, atau berhenti bila skor tidak membaik selama beberapa putaran berturut turut. Skor validasi yang dipakai memilih bersifat optimis, sehingga laporan akhir tetap harus memakai data uji terpisah, seperti pada pelajaran tentang seleksi sebelumnya."),
        tb("Regularisasi pada boosting", "Selain laju belajar dan jumlah putaran, ada pengaturan lain yang membatasi tiap anggota: kedalaman pohon, jumlah minimum butir per daun, dan sampel acak dari baris atau kolom pada tiap putaran. Pengambilan sampel acak menambah keragaman dan sering menurunkan overfitting, sehingga boosting mendekati hutan acak dalam semangat. Mulailah dari pohon dangkal dan laju kecil, lalu naikkan kerumitan bila validasi membenarkannya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan label yang berderau besar, sehingga ruang perbaikan oleh ensemble sempit. Perbandingan boosting dan hutan acak memakai satu pengaturan tiap keluarga dan tidak disetel. Pada data dengan sinyal lebih kuat atau struktur lebih rumit, selisih dapat lebih besar."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melatih boosting dengan putaran tetap tanpa penghentian dini, menganggap boosting selalu mengalahkan hutan acak, menggabungkan banyak anggota dari keluarga yang sama dengan harapan besar, dan menyetel bobot pada data validasi yang kecil."),
        tb("Ringkasan pelajaran", "Boosting melatih anggota berurutan pada residu dan perlu penghentian dini. Pada contoh ini hutan acak dan boosting setara terhadap derau label. Keluarga berbeda memberi keragaman lebih banyak daripada benih berbeda. Rata rata sederhana sulit dikalahkan oleh bobot."),
        E("H5-03-2-ex1", "mudah", "Tulis fungsi `residu(y, pred)` yang mengembalikan daftar `y - pred` per posisi, dibulatkan tiga desimal.", ST("residu", "y, pred"), PX("""
assert residu([1, 2], [0.5, 3]) == [0.5, -1]
assert residu([], []) == []
assert residu([1], [1]) == [0]
"""), "Gunakan zip untuk menjajarkan dua daftar.", X(C1)),
        E("H5-03-2-ex2", "sedang", "Tulis fungsi `boost_tambah(pred, koreksi, lr)` yang mengembalikan `pred + lr * koreksi` per posisi, dibulatkan tiga desimal.", ST("boost_tambah", "pred, koreksi, lr"), PX("""
assert boost_tambah([1, 2], [0.5, -1], 0.1) == [1.05, 1.9]
assert boost_tambah([], [], 0.5) == []
assert boost_tambah([1], [2], 0) == [1]
"""), "Laju belajar nol tidak mengubah prediksi.", X(C2)),
        E("H5-03-2-ex3", "sedang", "Tulis fungsi `bobot_dari_skor(skor)` yang mengubah tiap skor menjadi `max(skor - 0.5, 0)`, lalu menormalkan agar berjumlah satu, dibulatkan tiga desimal. Bila jumlahnya nol berikan bobot sama rata, dan kembalikan daftar kosong bila `skor` kosong.", ST("bobot_dari_skor", "skor"), PX("""
assert bobot_dari_skor([0.8, 0.6]) == [0.75, 0.25]
assert bobot_dari_skor([]) == []
assert bobot_dari_skor([0.5, 0.4]) == [0.5, 0.5]
assert bobot_dari_skor([0.9]) == [1.0]
"""), "Tangani jumlah nol sebelum membagi.", X(B2)),
        E("H5-03-2-ex4", "menantang", "Tulis fungsi `korelasi_galat(e1, e2)` yang mengembalikan korelasi Pearson dua daftar galat dibulatkan tiga desimal, atau `None` bila panjangnya kurang dari dua atau salah satu daftar tidak bervariasi.", ST("korelasi_galat", "e1, e2"), PX("""
assert korelasi_galat([1, 2, 3], [2, 4, 6]) == 1.0
assert korelasi_galat([1, 2, 3], [3, 2, 1]) == -1.0
assert korelasi_galat([1], [1]) is None
assert korelasi_galat([1, 1], [1, 2]) is None
"""), "Penyebut nol berarti salah satu daftar konstan.", X(B4)),
    ],
    [
        M("Melatih boosting dengan putaran tetap tanpa penghentian dini.", "Pantau skor validasi dan berhenti saat tidak membaik."),
        M("Menganggap boosting selalu mengalahkan hutan acak.", "Bandingkan keduanya dengan usaha penyetelan setara pada data sendiri."),
        M("Menyetel bobot ensemble pada data validasi kecil.", "Mulai dari rata rata sederhana dan beri bobot hanya bila bukti kuat."),
    ],
    [
        Q("Apa yang dipelajari anggota baru pada boosting gradien?", ["Residu dari prediksi gabungan saat ini", "Label asli lagi", "Fitur acak", "Bobot anggota lain"], 0, "Prediksi diperbarui dengan menambahkan sebagian kecil keluaran anggota baru.", hint="Selisih label dan prediksi."),
        Q("Apa yang terjadi pada AUC uji dengan laju nol koma tiga saat putaran bertambah?", ["Turun dari sekitar nol koma tujuh lima nol ke nol koma tujuh dua lima", "Naik terus", "Tidak berubah", "Menjadi satu"], 0, "AUC latih mencapai satu koma nol sementara AUC uji turun.", hint="Overfitting."),
        Q("Bagaimana hutan acak dibanding boosting pada derau label di contoh ini?", ["Sedikit lebih baik tetapi selisihnya kecil", "Jauh lebih baik", "Jauh lebih buruk", "Tidak bisa dilatih"], 0, "Selisih AUC hanya sekitar nol koma nol nol satu sampai nol koma nol nol delapan.", hint="Bandingkan dua kolom."),
        Q("Mengapa tiga keluarga berbeda hanya menambah sedikit AUC?", ["Sebagian besar galat bersumber dari derau yang tidak bisa diprediksi", "Keluarganya identik", "Data bocor", "Rata rata salah"], 0, "Korelasi galat masih sekitar nol koma sembilan lima lima walau lebih rendah dari tiga hutan acak.", hint="Derau label."),
        Q("Kapan bobot anggota layak dicoba?", ["Bila kualitas anggota sangat berbeda", "Selalu", "Bila data validasi kecil", "Bila anggota identik"], 0, "Pada contoh ini rata rata tertimbang sama dengan rata rata sederhana, sekitar nol koma delapan nol nol.", hint="Anggota setara."),
    ],
    [
        "Boosting melatih anggota berurutan pada residu dan perlu penghentian dini.",
        "Boosting tidak otomatis lebih rentan derau label daripada hutan acak.",
        "Keluarga model berbeda memberi keragaman lebih banyak daripada benih berbeda.",
        "Rata rata sederhana sulit dikalahkan oleh bobot.",
    ],
    [],
)

l3 = lesson(
    "H5-03-3",
    "Stacking dan batasnya: kebocoran tingkat dua, jaringan saraf, suara lunak, dan bias lawan varians",
    35,
    [
        "Membangun stacking dengan prediksi di luar lipatan dan menghindari kebocoran",
        "Menilai manfaat rata rata beberapa jaringan saraf dengan benih berbeda",
        "Membedakan suara keras dan rata rata probabilitas lunak",
        "Membedakan efek ensemble pada bias dan pada varians"
    ],
    [
        tb("Stacking", "Stacking melatih sebuah model tingkat dua yang menerima prediksi model tingkat satu sebagai fitur. Berbeda dengan rata rata, model tingkat dua dapat belajar mempercayai satu model lebih dari yang lain, atau mempercayainya hanya pada kondisi tertentu. Kekuatan itu juga risikonya: model tingkat dua punya parameter yang bisa overfitting."),
        tb("Kebocoran pada tingkat dua", "Jebakan terbesar stacking adalah melatih model tingkat dua dengan prediksi tingkat satu pada data yang sama dengan yang dipakai melatih model tingkat satu. Model tingkat satu yang menghafal akan tampak sempurna pada data itu, sehingga model tingkat dua belajar mempercayainya secara berlebihan. Solusinya adalah memakai prediksi di luar lipatan, yaitu prediksi tiap butir dari model yang tidak melihat butir itu."),
        CC(Z1, "Kode membangun stacking dengan hutan acak berdaun penuh dan regresi logistik sebagai tingkat satu, dan regresi logistik sebagai tingkat dua. Tingkat dua dilatih dengan prediksi dalam sampel pada satu kali, dan dengan prediksi di luar lipatan lima lipatan pada kali lain. Pembanding adalah masing masing model tingkat satu. Data latih tiga ratus butir, rata rata sepuluh ulangan.", "stacking_bocor.py"),
        tb("Membaca stacking", "Dengan prediksi dalam sampel AUC uji sekitar nol koma tujuh tujuh empat, dan koefisien yang diberikan pada hutan acak sekitar tujuh koma satu enam. Dengan prediksi di luar lipatan AUC uji sekitar nol koma delapan nol dua dan koefisien pada hutan sekitar satu koma empat enam tiga. Hutan acak sendiri sekitar nol koma tujuh enam delapan dan regresi logistik sendiri sekitar nol koma delapan nol lima."),
        tb("Arti stacking", "Prediksi dalam sampel membuat model tingkat dua memberi bobot sangat besar kepada hutan acak, karena di data itu hutan tampak sempurna, dan hasilnya lebih buruk daripada pendekatan yang benar. Prediksi di luar lipatan memperbaiki sekitar dua koma delapan poin. Namun stacking yang benar, sekitar nol koma delapan nol dua, tidak melampaui regresi logistik sendiri, sekitar nol koma delapan nol lima, karena pada data ini regresi logistik sudah cocok dengan strukturnya. Stacking tidak otomatis lebih baik daripada anggota terbaik."),
        tb("Ensemble jaringan saraf", "Jaringan saraf dilatih dari inisialisasi acak, sehingga dua pelatihan pada data yang sama menghasilkan model yang berbeda. Perbedaan itu adalah sumber keragaman gratis. Merata ratakan beberapa jaringan dengan benih berbeda adalah cara populer menurunkan varians, dan sering dipakai pada kompetisi."),
        CC(Z2, "Kode melatih jaringan saraf kecil dengan satu lapisan tersembunyi dua puluh empat unit pada tiga ratus butir, dengan benih awal berbeda. AUC uji dihitung untuk satu jaringan, rata rata tiga jaringan, dan rata rata enam jaringan, dengan simpangan baku antar ulangan, rata rata enam ulangan.", "ensemble_jaringan.py"),
        tb("Membaca ensemble jaringan", "AUC uji sekitar nol koma tujuh sembilan lima untuk satu jaringan, nol koma tujuh sembilan enam untuk tiga, dan nol koma tujuh sembilan enam untuk enam. Simpangan baku antar ulangan sekitar nol koma nol nol empat enam, nol koma nol nol enam enam, dan nol koma nol nol lima sembilan."),
        tb("Arti ensemble jaringan", "Pada contoh ini keuntungannya nol untuk tujuan praktis. Mungkin jaringan kecil dengan regularisasi dan data sebesar tiga ratus butir sudah cukup stabil terhadap benih sehingga rata rata tidak menambah apa apa, tetapi sebaran antar benih tidak diukur langsung di sini, hanya sebaran antar ulangan data. Pada jaringan besar dengan data kompleks, varians antar benih bisa jauh lebih besar dan ensemble lebih berguna, tetapi itu tidak diuji di sini. Ukur sebaran skor antar benih lebih dulu sebelum membayar biaya beberapa model."),
        tb("Suara keras dan suara lunak", "Ada dua cara menggabungkan model klasifikasi. Suara keras mengambil kelas yang dipilih paling banyak model. Suara lunak merata ratakan probabilitas lalu menerapkan ambang. Suara lunak mempertahankan informasi keyakinan, sedangkan suara keras membuangnya."),
        CC(Z3, "Kode menggabungkan regresi logistik, tetangga terdekat, dan hutan acak dengan suara mayoritas keras dan dengan rata rata probabilitas lunak. Akurasi, AUC, dan log loss dihitung pada empat ribu butir uji, empat ratus butir latih, rata rata dua puluh ulangan. AUC suara keras dihitung dari porsi suara.", "suara_keras_lunak.py"),
        tb("Membaca dua cara suara", "Akurasi hampir sama: sekitar nol koma tujuh dua nol untuk suara keras dan nol koma tujuh dua tiga untuk lunak. AUC berbeda: sekitar nol koma tujuh enam nol lawan nol koma tujuh sembilan sembilan. Log loss sekitar nol koma tujuh satu sembilan lawan nol koma lima lima empat."),
        tb("Arti dua cara suara", "Suara keras hanya punya empat nilai skor dengan tiga anggota, sehingga peringkatnya kasar dan AUC-nya lebih rendah. Probabilitasnya juga tidak bermakna sebagai probabilitas, terlihat dari log loss yang jauh lebih besar. Bila keputusan akhir hanya berupa kelas pada satu ambang, keduanya setara. Bila probabilitas atau peringkat dipakai, suara lunak jauh lebih baik. Catatan: log loss suara keras bergantung pada pemotongan nilai yang saya pilih."),
        tb("Bias dan varians", "Ensemble tidak memperbaiki semua jenis galat. Galat model dapat diuraikan menjadi bias, yaitu kesalahan sistematis karena model terlalu sederhana, dan varians, yaitu kepekaan terhadap data latih tertentu. Rata rata menurunkan varians, tetapi bias dibawa ke semua anggota. Boosting, yang membangun model secara bertahap dari residu, dapat menurunkan bias."),
        CC(Z4, "Kode menguraikan galat uji menjadi bias kuadrat dan varians untuk hubungan sinus dengan derau, memakai enam puluh data latih berbeda masing masing seratus butir. Dibandingkan regresi linear tunggal, regresi linear bagging, pohon dalam tunggal, pohon dalam bagging, dan boosting dengan tunggul.", "bias_varians_ensemble.py"),
        tb("Membaca penguraian", "Regresi linear tunggal punya MSE sekitar nol koma satu tujuh lima dengan bias kuadrat sekitar nol koma satu enam delapan dan varians sekitar nol koma nol nol tujuh, dan bagging tidak mengubah satu pun dari angka itu. Pohon dalam tunggal punya MSE sekitar nol koma satu enam enam dengan bias kuadrat sekitar nol koma nol nol tiga dan varians sekitar nol koma satu enam tiga. Bagging menurunkan variansnya ke sekitar nol koma nol delapan dan MSE ke sekitar nol koma nol delapan satu."),
        tb("Boosting dan bias", "Boosting dengan tunggul memberi MSE sekitar nol koma nol tiga satu, dengan bias kuadrat sekitar nol koma nol nol satu dan varians sekitar nol koma nol tiga. Tunggul sendiri adalah model yang sangat sederhana dan berbias tinggi, tetapi seratus putaran menyusun fungsi yang mengikuti sinus dengan baik. Pelajarannya: bagging mengobati varians dan boosting dapat mengobati bias, sehingga pilihan bergantung pada dari mana galat berasal."),
        tb("Mendiagnosis sumber galat", "Untuk memilih jenis ensemble, bandingkan galat latih dan galat validasi. Bila keduanya tinggi, bias adalah masalahnya dan bagging tidak akan banyak membantu. Bila galat latih rendah tetapi validasi tinggi, variansnya yang besar dan bagging atau regularisasi layak dicoba. Diagnosis ini membuat kerja lebih terarah daripada mencoba semua ensemble."),
        tb("Biaya dan perawatan", "Ensemble menggandakan banyak hal: waktu prediksi, memori, jumlah model yang harus dipantau, dan kemungkinan satu anggota rusak. Stacking menambah lapisan yang harus dilatih ulang bersama. Bandingkan keuntungan skor dengan biaya tersebut, dan catat daftar anggota serta versinya pada pencatatan eksperimen yang dibahas di modul berikutnya."),
        tb("Urutan percobaan yang disarankan", "Mulailah dengan satu model yang baik, lalu coba rata rata beberapa benih atau sampel bootstrap, lalu rata rata beberapa keluarga, dan hanya terakhir stacking. Setiap langkah menambah biaya dan risiko, jadi berhenti saat keuntungan pada data validasi tidak melebihi ketidakpastian. Pada banyak proyek langkah pertama atau kedua sudah memberi hampir seluruh keuntungan."),
        tb("Ensemble dan penjelasan", "Ensemble membuat penjelasan prediksi lebih sulit, karena keputusan datang dari banyak model. Kepentingan fitur dan atribusi masih dapat dihitung untuk ensemble sebagai satu kesatuan, tetapi tidak ada pohon tunggal yang bisa digambar. Bila pengguna atau regulator menuntut penjelasan sederhana, sebuah model tunggal dengan skor sedikit lebih rendah dapat menjadi pilihan yang lebih tepat."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata enam sampai enam puluh ulangan dengan benih tetap. Hasil stacking bergantung pada data tempat regresi logistik sudah cocok. Hasil jaringan saraf memakai jaringan kecil dan data kecil. Penguraian bias varians memakai satu fungsi sinus satu dimensi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melatih tingkat dua dengan prediksi dalam sampel, mengira stacking selalu mengalahkan anggota terbaik, memakai suara keras saat probabilitas dibutuhkan, dan memakai bagging untuk masalah yang sebenarnya adalah bias."),
        tb("Ringkasan pelajaran", "Stacking memerlukan prediksi di luar lipatan. Ensemble jaringan saraf berguna hanya bila varians antar benih besar. Suara lunak mempertahankan informasi yang dibuang suara keras. Bagging menurunkan varians dan boosting dapat menurunkan bias."),
        E("H5-03-3-ex1", "mudah", "Tulis fungsi `isi_oof(n, lipatan)` yang membuat daftar sepanjang `n` berisi `None`, lalu mengisi posisi sesuai daftar pasangan `(indeks, prediksi)` pada `lipatan`.", ST("isi_oof", "n, lipatan"), PX("""
assert isi_oof(4, [([0, 2], [0.1, 0.3]), ([1, 3], [0.2, 0.4])]) == [0.1, 0.2, 0.3, 0.4]
assert isi_oof(2, []) == [None, None]
assert isi_oof(0, []) == []
"""), "Tiap lipatan mengisi posisi indeksnya sendiri.", X(C3)),
        E("H5-03-3-ex2", "sedang", "Tulis fungsi `voting_mayoritas(suara)` yang menerima daftar daftar kelas dari beberapa model dengan panjang sama dan mengembalikan kelas terbanyak per posisi. Bila seri, pilih kelas terkecil. Kembalikan daftar kosong bila `suara` kosong.", ST("voting_mayoritas", "suara"), PX("""
assert voting_mayoritas([[1, 0], [1, 1], [0, 1]]) == [1, 1]
assert voting_mayoritas([]) == []
assert voting_mayoritas([[1], [0]]) == [0]
assert voting_mayoritas([[2, 2], [3, 2], [3, 1]]) == [3, 2]
"""), "Hitung kemunculan lalu urutkan dengan kunci pasangan jumlah negatif dan kelas.", X(A2)),
        E("H5-03-3-ex3", "sedang", "Tulis fungsi `rata_tertimbang(pred, bobot)` yang mengembalikan rata rata tertimbang per posisi, yaitu jumlah `bobot * prediksi` dibagi jumlah bobot, dibulatkan tiga desimal. Kembalikan `None` bila `pred` kosong atau jumlah bobot nol.", ST("rata_tertimbang", "pred, bobot"), PX("""
assert rata_tertimbang([[1, 2], [3, 4]], [1, 1]) == [2.0, 3.0]
assert rata_tertimbang([], [1]) is None
assert rata_tertimbang([[1], [3]], [3, 1]) == [1.5]
assert rata_tertimbang([[1]], [0]) is None
"""), "Periksa jumlah bobot sebelum membagi.", X(B3)),
        E("H5-03-3-ex4", "menantang", "Tulis fungsi `biaya_ensemble(n_anggota, ms_anggota, overhead)` yang mengembalikan `n_anggota * ms_anggota + overhead` dibulatkan tiga desimal.", ST("biaya_ensemble", "n_anggota, ms_anggota, overhead"), PX("""
assert biaya_ensemble(10, 2, 5) == 25
assert biaya_ensemble(0, 2, 5) == 5
assert biaya_ensemble(3, 0.5, 0) == 1.5
"""), "Overhead tetap ada walau tanpa anggota.", X(C4)),
    ],
    [
        M("Melatih tingkat dua dengan prediksi dalam sampel.", "Pakai prediksi di luar lipatan untuk melatih tingkat dua."),
        M("Mengira stacking selalu mengalahkan anggota terbaik.", "Bandingkan dengan anggota terbaik tunggal pada data uji terpisah."),
        M("Memakai bagging untuk masalah yang sebenarnya bias.", "Diagnosis galat latih dan validasi dulu, dan pertimbangkan boosting atau model lebih fleksibel."),
    ],
    [
        Q("Mengapa prediksi dalam sampel merusak tingkat dua?", ["Model tingkat satu tampak sempurna pada data itu sehingga dipercaya berlebihan", "Data terlalu sedikit", "Metrik berubah", "Label hilang"], 0, "Koefisien hutan acak sekitar tujuh koma satu enam lawan sekitar satu koma empat enam tiga dengan prediksi di luar lipatan.", hint="Hafal."),
        Q("Apa hasil stacking yang benar dibanding regresi logistik sendiri pada contoh ini?", ["Tidak lebih baik, sekitar nol koma delapan nol dua lawan nol koma delapan nol lima", "Jauh lebih baik", "Jauh lebih buruk", "Tidak dapat dihitung"], 0, "Regresi logistik sudah cocok dengan struktur data.", hint="Bandingkan dua angka."),
        Q("Berapa keuntungan merata ratakan enam jaringan saraf pada contoh ini?", ["Praktis nol", "Sekitar sepuluh poin", "Sekitar lima poin", "Negatif besar"], 0, "AUC sekitar nol koma tujuh sembilan lima untuk satu jaringan dan nol koma tujuh sembilan enam untuk enam.", hint="Lihat tiga baris."),
        Q("Mengapa suara lunak lebih baik dari suara keras untuk AUC?", ["Suara keras hanya punya sedikit nilai skor", "Suara lunak memakai lebih banyak data", "Suara keras salah hitung", "AUC tidak bergantung skor"], 0, "AUC sekitar nol koma tujuh sembilan sembilan untuk lunak lawan nol koma tujuh enam nol untuk keras.", hint="Empat nilai."),
        Q("Ensemble mana yang menurunkan bias pada contoh sinus?", ["Boosting dengan tunggul", "Bagging regresi linear", "Bagging pohon dalam", "Pohon dalam tunggal"], 0, "Bias kuadrat linear sekitar nol koma satu enam delapan sedangkan boosting sekitar nol koma nol nol satu.", hint="Bertahap."),
    ],
    [
        "Stacking memerlukan prediksi di luar lipatan untuk melatih tingkat dua.",
        "Ensemble jaringan saraf berguna bila varians antar benih besar.",
        "Suara lunak mempertahankan informasi yang dibuang suara keras.",
        "Bagging menurunkan varians sedangkan boosting dapat menurunkan bias.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 3, "Ensemble", 105, [
    "Menjelaskan mengapa ensemble menurunkan galat dan kapan tidak",
    "Membandingkan bagging, boosting, dan penggabungan keluarga model dengan bobot",
    "Membangun stacking dengan benar dan membedakan efek ensemble pada bias dan varians"
], [l1, l2, l3], video, REF)
