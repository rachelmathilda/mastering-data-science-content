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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef ece(p, y, k=10):\n    idx = np.minimum((p * k).astype(int), k - 1)\n    t = 0.0\n    for b in range(k):\n        m = idx == b\n        if m.any():\n            t += m.mean() * abs(p[m].mean() - y[m].mean())\n    return float(t)\ndef buat_red(r, n):\n    B = r.normal(0, 1, (n, 4))\n    X = np.hstack([B, B + r.normal(0, 0.3, (n, 4))])\n    z = B @ np.array([0.9, 0.7, 0.5, 0.3])\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.naive_bayes import GaussianNB\nfrom sklearn.metrics import brier_score_loss, roc_auc_score\nprint("kalibrasi tiga model pada data dengan fitur berlebih yang saling berkorelasi, seribu butir latih dan lima ribu butir uji, galat kalibrasi diharapkan dengan sepuluh kotak, skor Brier, dan AUC, rata rata sepuluh ulangan")\nprint("model | galat kalibrasi | skor Brier | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y = buat_red(r, 1000); Xt, yt = buat_red(r, 5000)\n    ms = {"regresi logistik": LogisticRegression(max_iter=500), "hutan acak": RandomForestClassifier(100, min_samples_leaf=3, random_state=0, n_jobs=1), "Bayes naif": GaussianNB()}\n    for nama, m in ms.items():\n        p = m.fit(X, y).predict_proba(Xt)[:, 1]\n        res.setdefault(nama, []).append((ece(p, yt), brier_score_loss(yt, p), roc_auc_score(yt, p)))\nfor nama, v in res.items():\n    print(nama, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef ece(p, y, k=10):\n    idx = np.minimum((p * k).astype(int), k - 1)\n    t = 0.0\n    for b in range(k):\n        m = idx == b\n        if m.any():\n            t += m.mean() * abs(p[m].mean() - y[m].mean())\n    return float(t)\ndef buat_red(r, n):\n    B = r.normal(0, 1, (n, 4))\n    X = np.hstack([B, B + r.normal(0, 0.3, (n, 4))])\n    z = B @ np.array([0.9, 0.7, 0.5, 0.3])\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.naive_bayes import GaussianNB\nfrom sklearn.isotonic import IsotonicRegression\nfrom sklearn.metrics import roc_auc_score\nprint("rekalibrasi pada data kalibrasi terpisah seribu butir, metode sigmoid dan isotonik, galat kalibrasi dan AUC sebelum dan sesudah, rata rata sepuluh ulangan")\nprint("model dan metode | galat sebelum | galat sesudah | AUC sebelum | AUC sesudah")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y = buat_red(r, 1000); Xc, yc = buat_red(r, 1000); Xt, yt = buat_red(r, 5000)\n    for nama, m in (("Bayes naif", GaussianNB()), ("hutan acak", RandomForestClassifier(100, min_samples_leaf=3, random_state=0, n_jobs=1))):\n        m.fit(X, y)\n        pc = np.clip(m.predict_proba(Xc)[:, 1], 1e-4, 1 - 1e-4); pt = np.clip(m.predict_proba(Xt)[:, 1], 1e-4, 1 - 1e-4)\n        lg = lambda p: np.log(p / (1 - p))\n        pl = LogisticRegression(C=1e6, max_iter=500).fit(lg(pc)[:, None], yc)\n        ps = pl.predict_proba(lg(pt)[:, None])[:, 1]\n        iso = IsotonicRegression(out_of_bounds="clip", y_min=0, y_max=1).fit(pc, yc)\n        pi = iso.predict(pt)\n        for met, q in (("sigmoid", ps), ("isotonik", pi)):\n            res.setdefault(nama + " " + met, []).append((ece(pt, yt), ece(q, yt), roc_auc_score(yt, pt), roc_auc_score(yt, q)))\nfor nama, v in res.items():\n    print(nama, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef ece(p, y, k=10):\n    idx = np.minimum((p * k).astype(int), k - 1)\n    t = 0.0\n    for b in range(k):\n        m = idx == b\n        if m.any():\n            t += m.mean() * abs(p[m].mean() - y[m].mean())\n    return float(t)\ndef buat_red(r, n):\n    B = r.normal(0, 1, (n, 4))\n    X = np.hstack([B, B + r.normal(0, 0.3, (n, 4))])\n    z = B @ np.array([0.9, 0.7, 0.5, 0.3])\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import brier_score_loss, log_loss, roc_auc_score\nprint("transformasi monoton pada probabilitas regresi logistik, urutan tetap sehingga AUC tetap, tetapi kalibrasi berubah, rata rata sepuluh ulangan")\nprint("versi | AUC | galat kalibrasi | skor Brier | log loss")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y = buat_red(r, 1000); Xt, yt = buat_red(r, 5000)\n    p = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    lg = np.log(p / (1 - p))\n    for nama, q in (("asli", p), ("pangkat tiga", p ** 3), ("logit dikali tiga", 1 / (1 + np.exp(-3 * lg))), ("logit dikali sepertiga", 1 / (1 + np.exp(-lg / 3)))):\n        q = np.clip(q, 1e-6, 1 - 1e-6)\n        res.setdefault(nama, []).append((roc_auc_score(yt, q), ece(q, yt), brier_score_loss(yt, q), log_loss(yt, q)))\nfor nama, v in res.items():\n    print(nama, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import brier_score_loss\nprint("pergeseran proporsi kelas: model dilatih dengan proporsi positif sekitar setengah lalu diuji dengan proporsi positif sepuluh persen, rata rata prediksi lawan laju sebenarnya, dan koreksi intersep, rata rata sepuluh ulangan")\nres = []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 4))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.4])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(3000); Xb, yb = buat(60000)\n    pos = np.where(yb == 1)[0]; neg = np.where(yb == 0)[0]\n    nn = 6000\n    ip = r.choice(pos, nn // 9, replace=False)\n    idx = np.concatenate([ip, r.choice(neg, nn, replace=False)])\n    Xt, yt = Xb[idx], yb[idx]\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    p = m.predict_proba(Xt)[:, 1]\n    lg = np.log(p / (1 - p))\n    sh = math.log(yt.mean() / (1 - yt.mean())) - math.log(y.mean() / (1 - y.mean()))\n    q = 1 / (1 + np.exp(-(lg + sh)))\n    res.append((y.mean(), yt.mean(), p.mean(), q.mean(), brier_score_loss(yt, p), brier_score_loss(yt, q)))\na = np.mean(res, axis=0)\nprint("proporsi positif latih", round(float(a[0]), 3), "proporsi positif uji", round(float(a[1]), 3))\nprint("rata rata prediksi sebelum koreksi", round(float(a[2]), 3), "sesudah koreksi", round(float(a[3]), 3))\nprint("skor Brier sebelum koreksi", round(float(a[4]), 4), "sesudah koreksi", round(float(a[5]), 4))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, average_precision_score, roc_auc_score\nprint("sinyal yang sama pada tiga proporsi positif, sekitar satu persen, tujuh persen, dan dua puluh empat persen, ROC AUC, rata rata presisi, dan akurasi, rata rata sepuluh ulangan")\nprint("proporsi positif | akurasi | ROC AUC | rata rata presisi | akurasi model yang selalu menebak negatif")\nfor b, nama in ((-5.5, "sekitar satu persen"), (-3.4, "sekitar tujuh persen"), (-1.6, "sekitar dua puluh empat persen")):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            X = r.normal(0, 1, (n, 4))\n            z = X @ np.array([1.0, 0.8, 0.6, 0.4]) + b\n            return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(30000); Xt, yt = buat(30000)\n        m = LogisticRegression(max_iter=500).fit(X, y)\n        p = m.predict_proba(Xt)[:, 1]\n        res.append((yt.mean(), accuracy_score(yt, p > 0.5), roc_auc_score(yt, p), average_precision_score(yt, p), 1 - yt.mean()))\n    print(nama, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nprint("ambang berbasis biaya: salah negatif berharga sepuluh dan salah positif berharga satu, ambang dipilih pada data validasi lawan ambang setengah, biaya rata rata per seribu butir uji, rata rata dua puluh ulangan, proporsi positif sekitar sepuluh persen")\nprint("cara memilih ambang | ambang rata rata | biaya per seribu butir uji")\nres = {"ambang setengah": ([], []), "ambang terbaik pada validasi": ([], [])}\ngrid = np.arange(0.02, 0.98, 0.02)\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 4))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.4]) - 3.0\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(5000); Xv, yv = buat(5000); Xt, yt = buat(20000)\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    pv = m.predict_proba(Xv)[:, 1]; pt = m.predict_proba(Xt)[:, 1]\n    def biaya(p, yy, t):\n        pr = p > t\n        return (10 * np.sum((~pr) & (yy == 1)) + np.sum(pr & (yy == 0))) / len(yy) * 1000\n    tb = grid[int(np.argmin([biaya(pv, yv, t) for t in grid]))]\n    for nama, t in (("ambang setengah", 0.5), ("ambang terbaik pada validasi", tb)):\n        res[nama][0].append(t); res[nama][1].append(biaya(pt, yt, t))\nfor nama, (a, b) in res.items():\n    print(nama, round(float(np.mean(a)), 3), round(float(np.mean(b)), 1))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("selang kepercayaan bootstrap untuk AUC uji pada tiga ukuran data uji, lebar rata rata selang sembilan puluh lima persen dan seberapa sering selang memuat AUC sebenarnya, dua puluh ulangan, enam puluh bootstrap")\nprint("ukuran data uji | lebar rata rata selang | cakupan selang | simpangan baku AUC uji antar ulangan")\nr0 = np.random.default_rng(99)\ndef buat(r, n):\n    X = r.normal(0, 1, (n, 4))\n    z = X @ np.array([1.0, 0.8, 0.6, 0.4])\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\nres = {100: [], 500: [], 2000: []}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    X, y = buat(r, 1000)\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    Xb, yb = buat(r, 40000)\n    benar = roc_auc_score(yb, m.predict_proba(Xb)[:, 1])\n    for n in res:\n        Xt, yt = buat(r, n)\n        p = m.predict_proba(Xt)[:, 1]\n        a = roc_auc_score(yt, p)\n        bs = []\n        for _ in range(60):\n            i = r.integers(0, n, n)\n            if yt[i].min() == yt[i].max():\n                continue\n            bs.append(roc_auc_score(yt[i], p[i]))\n        lo, hi = np.percentile(bs, [2.5, 97.5])\n        res[n].append((hi - lo, lo <= benar <= hi, a))\nfor n, v in res.items():\n    v = np.array(v, dtype=float)\n    print(n, round(float(v[:, 0].mean()), 3), round(float(v[:, 1].mean()), 3), round(float(v[:, 2].std()), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nprint("prediksi selektif: model menolak butir dengan keyakinan terendah, akurasi pada butir yang dijawab untuk cakupan seratus, delapan puluh, enam puluh, empat puluh, dan dua puluh persen, rata rata sepuluh ulangan")\nprint("cakupan | akurasi pada butir yang dijawab")\nakur = {c: [] for c in (1.0, 0.8, 0.6, 0.4, 0.2)}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 4))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.4])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(1000); Xt, yt = buat(5000)\n    p = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    yakin = np.maximum(p, 1 - p)\n    urut = np.argsort(-yakin)\n    for c in akur:\n        k = int(c * len(p)); pick = urut[:k]\n        akur[c].append(np.mean((p[pick] > 0.5) == yt[pick]))\nfor c, v in akur.items():\n    print(c, round(float(np.mean(v)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import StratifiedKFold\nprint("data berurutan waktu dengan hubungan yang bergeser perlahan selama dua belas bulan, validasi silang acak lawan melatih bulan satu sampai delapan dan menguji bulan sembilan sampai dua belas, rata rata enam ulangan")\nprint("model | AUC validasi silang acak | AUC uji masa depan")\nres = {"regresi logistik": ([], []), "boosting": ([], [])}\nfor s in range(6):\n    r = np.random.default_rng(s)\n    Xs, ys, ts = [], [], []\n    for t in range(12):\n        X = r.normal(0, 1, (300, 4))\n        w = np.array([1.0, 0.8, 0.0, 0.0]) + t * np.array([-0.08, -0.05, 0.1, 0.09])\n        Xs.append(X); ys.append((r.random(300) < 1 / (1 + np.exp(-(X @ w)))).astype(int)); ts.append(np.full(300, t))\n    X, y, t = np.vstack(Xs), np.concatenate(ys), np.concatenate(ts)\n    for nama, mk in (("regresi logistik", lambda: LogisticRegression(max_iter=500)), ("boosting", lambda: GradientBoostingClassifier(n_estimators=40, random_state=0))):\n        a = []\n        for tr, te in StratifiedKFold(5, shuffle=True, random_state=s).split(X, y):\n            a.append(roc_auc_score(y[te], mk().fit(X[tr], y[tr]).predict_proba(X[te])[:, 1]))\n        res[nama][0].append(np.mean(a))\n        m = mk().fit(X[t < 8], y[t < 8])\n        res[nama][1].append(roc_auc_score(y[t >= 8], m.predict_proba(X[t >= 8])[:, 1]))\nfor nama, (a, b) in res.items():\n    print(nama, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("uji perturbasi: derau Gaussian ditambahkan pada semua fitur uji dengan simpangan baku nol, nol koma lima, satu, dan dua, regresi logistik, hutan acak, dan hutan acak yang dilatih dengan derau tambahan, rata rata sepuluh ulangan")\nprint("model | AUC pada derau nol | nol koma lima | satu | dua")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X[:, :3] @ np.array([1.0, 0.8, 0.6]) + 0.6 * np.sin(2 * X[:, 3])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(500); Xt, yt = buat(3000)\n    Xa = np.vstack([X, X + r.normal(0, 1, X.shape)]); ya = np.concatenate([y, y])\n    ms = {"regresi logistik": LogisticRegression(max_iter=500).fit(X, y), "hutan acak": RandomForestClassifier(40, min_samples_leaf=3, random_state=0, n_jobs=1).fit(X, y), "hutan acak dengan derau latih": RandomForestClassifier(40, min_samples_leaf=3, random_state=0, n_jobs=1).fit(Xa, ya)}\n    for sd in (0.0, 0.5, 1.0, 2.0):\n        Xn = Xt + r.normal(0, 1, Xt.shape) * sd\n        for nama, m in ms.items():\n            res.setdefault(nama, {}).setdefault(sd, []).append(roc_auc_score(yt, m.predict_proba(Xn)[:, 1]))\nfor nama, d in res.items():\n    print(nama, *[round(float(np.mean(v)), 3) for v in d.values()])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("metrik offline yang berbeda dapat memilih model berbeda pada satu dataset: AUC lawan presisi pada seratus skor teratas, regresi logistik lawan boosting, dua puluh dataset simulasi dengan relung kecil berisiko tinggi, enam ratus butir latih dan empat ribu butir uji")\na1, a2, p1, p2, beda = [], [], [], [], 0\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 5))\n        z = X[:, :2] @ np.array([1.0, 0.8]) + 7.0 * ((X[:, 2] > 1.3) & (X[:, 3] > 0.8)) - 2.0\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(600); Xt, yt = buat(4000)\n    pa = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    pb = GradientBoostingClassifier(n_estimators=60, max_depth=3, random_state=0).fit(X, y).predict_proba(Xt)[:, 1]\n    pk = lambda p: yt[np.argsort(-p)[:100]].mean()\n    a1.append(roc_auc_score(yt, pa)); a2.append(roc_auc_score(yt, pb)); p1.append(pk(pa)); p2.append(pk(pb))\n    beda += int((a1[-1] > a2[-1]) != (p1[-1] > p2[-1]))\nprint("AUC regresi logistik", round(float(np.mean(a1)), 3), "AUC boosting", round(float(np.mean(a2)), 3))\nprint("presisi seratus teratas regresi logistik", round(float(np.mean(p1)), 3), "boosting", round(float(np.mean(p2)), 3))\nprint("dataset dengan pemenang berbeda menurut dua metrik", beda, "dari dua puluh")\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("kebocoran lewat duplikat: sebagian butir uji adalah salinan persis butir latih, hutan acak yang menghafal, AUC pada uji dengan duplikat lawan uji tanpa duplikat, rata rata sepuluh ulangan")\nprint("porsi duplikat pada uji | AUC dengan duplikat | AUC tanpa duplikat")\nfor f in (0.0, 0.2, 0.4):\n    a, b = [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            X = r.normal(0, 1, (n, 5))\n            z = X[:, :2] @ np.array([0.8, 0.6])\n            return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        X, y = buat(500); Xn, yn = buat(1000)\n        k = int(f * 1000)\n        ix = r.choice(500, k, replace=False)\n        Xt = np.vstack([X[ix], Xn[: 1000 - k]]); yt = np.concatenate([y[ix], yn[: 1000 - k]])\n        m = RandomForestClassifier(60, random_state=0, n_jobs=1).fit(X, y)\n        p = m.predict_proba(Xt)[:, 1]\n        a.append(roc_auc_score(yt, p))\n        b.append(roc_auc_score(yt[k:], p[k:]))\n    print(f, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'

A1 = """
def brier(prob, y):
    if not prob:
        return None
    return round(sum((p - t) ** 2 for p, t in zip(prob, y)) / len(prob), 4)
"""
A2 = """
def bin_prob(p, n_bin):
    return min(int(p * n_bin), n_bin - 1)
"""
A3 = """
def geser_intersep(p, delta):
    import math
    logit = math.log(p / (1 - p)) + delta
    return round(1 / (1 + math.exp(-logit)), 4)
"""
A4 = """
def ece(prob, y, n_bin=5):
    n = len(prob)
    if n == 0:
        return None
    kotak = {}
    for p, t in zip(prob, y):
        kotak.setdefault(min(int(p * n_bin), n_bin - 1), []).append((p, t))
    total = 0.0
    for isi in kotak.values():
        rp = sum(p for p, _ in isi) / len(isi)
        rt = sum(t for _, t in isi) / len(isi)
        total += len(isi) / n * abs(rp - rt)
    return round(total, 4)
"""
B1 = """
def presisi_recall(tp, fp, fn):
    pr = tp / (tp + fp) if tp + fp else 0.0
    rc = tp / (tp + fn) if tp + fn else 0.0
    return (round(pr, 3), round(rc, 3))
"""
B2 = """
def biaya_total(y, pred, c_fn, c_fp):
    fn = sum(1 for a, b in zip(y, pred) if a == 1 and b == 0)
    fp = sum(1 for a, b in zip(y, pred) if a == 0 and b == 1)
    return c_fn * fn + c_fp * fp
"""
B3 = """
def ambang_biaya(prob, y, c_fn, c_fp, kandidat):
    terbaik = None
    nilai = None
    for t in sorted(kandidat):
        fn = sum(1 for p, a in zip(prob, y) if a == 1 and p <= t)
        fp = sum(1 for p, a in zip(prob, y) if a == 0 and p > t)
        b = c_fn * fn + c_fp * fp
        if nilai is None or b < nilai:
            nilai = b
            terbaik = t
    return terbaik
"""
B4 = """
def cakupan_akurasi(conf, benar, ambang):
    pilih = [b for c, b in zip(conf, benar) if c >= ambang]
    if not conf:
        return (0.0, None)
    cak = round(len(pilih) / len(conf), 3)
    if not pilih:
        return (cak, None)
    return (cak, round(sum(1 for b in pilih if b) / len(pilih), 3))
"""
C1 = """
def potong_waktu(waktu, batas):
    latih = [i for i, t in enumerate(waktu) if t < batas]
    uji = [i for i, t in enumerate(waktu) if t >= batas]
    return (latih, uji)
"""
C2 = """
def degradasi(auc_bersih, auc_derau):
    return round((auc_bersih - auc_derau) / auc_bersih, 3)
"""
C3 = """
def duplikat_uji(latih, uji):
    ada = set(tuple(b) for b in latih)
    return sum(1 for b in uji if tuple(b) in ada)
"""
C4 = """
def persentil(data, q):
    if not data:
        return None
    d = sorted(data)
    pos = (len(d) - 1) * q / 100
    lo = int(pos)
    hi = min(lo + 1, len(d) - 1)
    return round(d[lo] + (d[hi] - d[lo]) * (pos - lo), 4)
"""

l1 = lesson(
    "H5-06-1",
    "Kalibrasi probabilitas: galat kalibrasi, skor Brier, rekalibrasi, dan pergeseran proporsi kelas",
    35,
    [
        "Menjelaskan arti probabilitas yang terkalibrasi dan mengukurnya",
        "Membedakan metrik peringkat seperti AUC dari metrik kalibrasi",
        "Merekalibrasi model dengan data terpisah",
        "Mengoreksi probabilitas saat proporsi kelas berubah"
    ],
    [
        tb("Evaluasi offline", "Evaluasi offline adalah menilai model pada data yang sudah dikumpulkan sebelum model dipakai langsung. Hasilnya menentukan model mana yang layak dirilis, jadi kualitas evaluasi sama pentingnya dengan kualitas model. Pelajaran pertama membahas satu aspek yang sering terlewat: apakah angka probabilitas yang dikeluarkan model dapat dipercaya sebagai probabilitas."),
        tb("Arti terkalibrasi", "Model terkalibrasi bila dari semua butir yang diberi probabilitas tujuh puluh persen, kira kira tujuh puluh persen memang positif. Banyak keputusan memakai angka itu langsung: menghitung harapan biaya, memilih ambang, atau menampilkan keyakinan kepada pengguna. Model dengan peringkat bagus tetapi kalibrasi buruk dapat salah dalam semua keputusan itu."),
        tb("Mengukur kalibrasi", "Cara umum adalah membagi probabilitas menjadi kotak, misalnya sepuluh kotak sama lebar, lalu membandingkan rata rata prediksi dengan laju positif sebenarnya pada tiap kotak. Rata rata tertimbang dari selisih mutlak itu disebut galat kalibrasi diharapkan. Ukuran lain adalah skor Brier, yaitu rata rata kuadrat selisih antara probabilitas dan label, yang menghukum peringkat dan kalibrasi sekaligus."),
        CC(X1, "Kode melatih regresi logistik, hutan acak, dan Bayes naif pada seribu butir dengan fitur berlebih yang saling berkorelasi, empat fitur dasar dan empat salinan berderau. Diukur galat kalibrasi dengan sepuluh kotak, skor Brier, dan AUC pada lima ribu butir uji, rata rata sepuluh ulangan.", "kalibrasi_tiga_model.py"),
        tb("Membaca kalibrasi tiga model", "Regresi logistik memberi galat kalibrasi sekitar nol koma nol dua satu, skor Brier sekitar nol koma satu sembilan satu, dan AUC sekitar nol koma tujuh delapan nol. Hutan acak memberi galat sekitar nol koma nol dua tujuh, Brier sekitar nol koma dua nol dua, dan AUC sekitar nol koma tujuh lima lima. Bayes naif memberi galat sekitar nol koma nol tujuh delapan, Brier sekitar nol koma dua nol nol, dan AUC sekitar nol koma tujuh tujuh enam."),
        tb("Arti kalibrasi tiga model", "Bayes naif punya galat kalibrasi sekitar tiga sampai empat kali lipat model lain walau AUC-nya hanya sedikit di bawah regresi logistik. Penjelasan yang masuk akal, tetapi tidak diuji, adalah bahwa Bayes naif menganggap fitur bebas padahal salinannya berkorelasi, sehingga bukti dihitung berulang dan probabilitas menjadi terlalu ekstrem. Hutan acak dengan daun minimum tiga ternyata tidak terlalu buruk di sini, jadi anggapan umum bahwa hutan acak selalu tidak terkalibrasi perlu diperiksa pada data sendiri."),
        tb("Rekalibrasi", "Model yang tidak terkalibrasi dapat diperbaiki dengan fungsi tambahan yang memetakan probabilitas lama ke probabilitas baru. Dua cara umum adalah sigmoid, yaitu regresi logistik satu fitur pada logit probabilitas, dan isotonik, yaitu fungsi tangga yang tidak menurun. Pemetaan dilatih pada data kalibrasi yang terpisah dari data latih, bila tidak, pemetaan itu mempelajari kebiasaan model menghafal."),
        CC(X2, "Kode merekalibrasi Bayes naif dan hutan acak dengan sigmoid dan isotonik memakai seribu butir kalibrasi terpisah. Dibandingkan galat kalibrasi dan AUC sebelum dan sesudah pada lima ribu butir uji, rata rata sepuluh ulangan.", "rekalibrasi.py"),
        tb("Membaca rekalibrasi", "Pada Bayes naif galat turun dari sekitar nol koma nol delapan nol ke sekitar nol koma nol dua satu dengan sigmoid dan ke sekitar nol koma nol dua delapan dengan isotonik. AUC tetap sekitar nol koma tujuh tujuh lima dengan sigmoid dan turun sedikit ke nol koma tujuh tujuh dua dengan isotonik. Pada hutan acak galat hampir tidak berubah, dari sekitar nol koma nol dua lima ke nol koma nol dua empat dengan sigmoid dan nol koma nol dua delapan dengan isotonik."),
        tb("Arti rekalibrasi", "Sigmoid mempertahankan urutan sehingga AUC tidak berubah, sedangkan isotonik dapat menggabungkan skor yang berbeda menjadi satu nilai dan sedikit menurunkan AUC. Rekalibrasi sangat menolong model yang buruk kalibrasinya, dan pada model yang sudah cukup baik, seperti hutan acak di sini, malah dapat sedikit memperburuk karena data kalibrasi hanya seribu butir. Bandingkan selalu sebelum dan sesudah pada data uji."),
        tb("Peringkat dan kalibrasi berbeda", "AUC hanya bergantung pada urutan skor. Mengubah probabilitas dengan fungsi yang menaik tidak mengubah urutan, sehingga AUC tetap sama persis, tetapi kalibrasi dapat rusak berat. Karena itu AUC tinggi tidak membuktikan bahwa angka probabilitas dapat dipakai untuk menghitung biaya atau menentukan ambang."),
        CC(X3, "Kode mengambil probabilitas regresi logistik dan mengubahnya dengan tiga fungsi menaik: pangkat tiga, logit dikali tiga, dan logit dibagi tiga. Dihitung AUC, galat kalibrasi, skor Brier, dan log loss pada lima ribu butir uji, rata rata sepuluh ulangan.", "transformasi_monoton.py"),
        tb("Membaca transformasi monoton", "AUC tetap sekitar nol koma tujuh delapan nol pada keempat versi. Versi asli memberi galat sekitar nol koma nol dua satu dan log loss sekitar nol koma lima enam empat. Pangkat tiga memberi galat sekitar nol koma dua delapan dua, Brier sekitar nol koma dua delapan, dan log loss sekitar nol koma sembilan satu empat. Logit dikali tiga memberi galat sekitar nol koma satu enam satu dan log loss sekitar nol koma tujuh tujuh sembilan, dan logit dibagi tiga memberi galat sekitar nol koma satu dua empat dan log loss sekitar nol koma enam satu tiga."),
        tb("Arti transformasi monoton", "Empat model dengan urutan yang identik memiliki log loss dari sekitar nol koma lima enam sampai sekitar nol koma sembilan satu. AUC tidak dapat membedakannya, tetapi galat kalibrasi dan log loss dapat. Laporkan keduanya: AUC untuk kualitas urutan, dan galat kalibrasi atau log loss untuk kualitas angka probabilitas."),
        tb("Pergeseran proporsi kelas", "Kalibrasi juga rusak bila proporsi kelas pada data baru berbeda dari data latih. Model memperkirakan peluang dengan proporsi kelas latih terbawa di dalamnya. Bila proporsi positif turun dari setengah menjadi sepuluh persen, probabilitas keluaran menjadi terlalu tinggi secara sistematis."),
        CC(X4, "Kode melatih regresi logistik pada data berproporsi positif sekitar setengah, lalu mengujinya pada data berproporsi positif sepuluh persen. Dibandingkan rata rata prediksi dan skor Brier sebelum dan sesudah menggeser intersep sebesar selisih logit proporsi, rata rata sepuluh ulangan.", "pergeseran_proporsi.py"),
        tb("Membaca pergeseran proporsi", "Proporsi positif latih sekitar nol koma lima nol satu dan proporsi positif uji nol koma satu. Rata rata prediksi sebelum koreksi sekitar nol koma tiga delapan tujuh, jauh di atas laju sebenarnya. Setelah menggeser logit sebesar selisih logit proporsi, rata rata prediksi menjadi sekitar nol koma satu. Skor Brier turun dari sekitar nol koma satu tujuh sembilan delapan ke nol koma nol tujuh lima delapan."),
        tb("Arti pergeseran proporsi", "Koreksi intersep sederhana memperbaiki kalibrasi jika yang berubah hanya proporsi kelas dan hubungan fitur dengan label tetap. Itu asumsi yang kuat dan tidak selalu benar di dunia nyata. Pada simulasi ini asumsi itu benar karena saya membuat data dengan cara itu, sehingga perbaikan sebesar ini adalah batas atas yang optimistis."),
        tb("Diagram keandalan", "Selain angka tunggal, galat kalibrasi sebaiknya dilihat sebagai diagram keandalan: sumbu datar rata rata prediksi per kotak, sumbu tegak laju positif sebenarnya, dan garis diagonal sebagai kalibrasi sempurna. Diagram menunjukkan arah kesalahan, apakah model terlalu yakin di ujung atau terlalu ragu di tengah, yang tidak terlihat dari satu angka. Kotak yang hampir kosong perlu ditandai karena rata ratanya tidak stabil."),
        tb("Kapan kalibrasi penting", "Kalibrasi sangat penting bila probabilitas dipakai langsung: menghitung harapan biaya, menampilkan keyakinan kepada pengguna, atau menggabungkan keluaran beberapa model. Bila model hanya dipakai untuk mengurutkan, misalnya memilih seratus kandidat teratas, kalibrasi kurang penting dan AUC atau presisi pada peringkat atas lebih relevan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan hubungan logistik yang saya pilih, sehingga regresi logistik sudah cocok dan tidak perlu rekalibrasi. Hasil Bayes naif bergantung pada fitur berlebih yang saya sengaja buat. Galat kalibrasi dengan sepuluh kotak peka pada ukuran data dan jumlah kotak, dan angka kecil seperti nol koma nol dua perlu dibaca dengan hati hati."),
        E("H5-06-1-ex1", "mudah", "Tulis fungsi `brier(prob, y)` yang mengembalikan rata rata kuadrat selisih antara probabilitas dan label dibulatkan empat desimal. Kembalikan `None` bila daftar kosong.", ST("brier", "prob, y"), PX("""
assert brier([0.5, 0.5], [1, 0]) == 0.25
assert brier([], []) is None
assert brier([1.0, 0.0], [1, 0]) == 0.0
assert brier([0.8, 0.2], [1, 1]) == 0.34
"""), "Jumlahkan kuadrat selisih lalu bagi banyak butir.", X(A1)),
        E("H5-06-1-ex2", "sedang", "Tulis fungsi `bin_prob(p, n_bin)` yang mengembalikan nomor kotak dari nol untuk probabilitas `p` dengan `n_bin` kotak sama lebar, dan menempatkan `p` sama dengan satu pada kotak terakhir.", ST("bin_prob", "p, n_bin"), PX("""
assert bin_prob(0.05, 10) == 0
assert bin_prob(1.0, 10) == 9
assert bin_prob(0.5, 5) == 2
assert bin_prob(0.999, 4) == 3
"""), "Kalikan dengan `n_bin`, ambil bagian bulat, dan batasi dengan `min`.", X(A2)),
        E("H5-06-1-ex3", "sedang", "Tulis fungsi `geser_intersep(p, delta)` yang mengubah probabilitas `p` menjadi logit, menambah `delta`, lalu mengubahnya kembali menjadi probabilitas dibulatkan empat desimal.", ST("geser_intersep", "p, delta"), PX("""
assert geser_intersep(0.5, 0) == 0.5
assert geser_intersep(0.5, 1) == 0.7311
assert geser_intersep(0.9, -1) == 0.768
assert geser_intersep(0.1, 0) == 0.1
"""), "Logit adalah `log(p / (1 - p))` dan balikannya adalah sigmoid.", X(A3)),
        E("H5-06-1-ex4", "menantang", "Tulis fungsi `ece(prob, y, n_bin=5)` yang menempatkan tiap probabilitas pada kotak sama lebar (probabilitas satu pada kotak terakhir), lalu menjumlahkan porsi butir kotak dikali selisih mutlak antara rata rata probabilitas dan rata rata label di kotak itu. Bulatkan empat desimal dan kembalikan `None` bila kosong.", ST("ece", "prob, y, n_bin=5"), PX("""
assert ece([0.9, 0.9, 0.1, 0.1], [1, 1, 0, 0]) == 0.1
assert ece([0.9, 0.9, 0.1, 0.1], [1, 0, 1, 0]) == 0.4
assert ece([], []) is None
assert ece([0.5, 0.5], [1, 0], 2) == 0.0
"""), "Kelompokkan butir dalam kamus menurut nomor kotak.", X(A4)),
    ],
    [
        M("Menganggap AUC tinggi berarti probabilitas dapat dipercaya.", "Ukur juga galat kalibrasi atau log loss pada data uji."),
        M("Merekalibrasi memakai data latih yang sama.", "Pakai data kalibrasi terpisah lalu bandingkan sebelum dan sesudah pada data uji."),
        M("Memakai probabilitas lama saat proporsi kelas berubah.", "Periksa rata rata prediksi terhadap laju sebenarnya dan koreksi bila asumsinya berlaku."),
    ],
    [
        Q("Apa arti probabilitas yang terkalibrasi?", ["Dari butir berprobabilitas tujuh puluh persen sekitar tujuh puluh persen benar positif", "Urutan skor benar", "Akurasi tinggi", "Loss nol"], 0, "Galat kalibrasi membandingkan rata rata prediksi dengan laju positif sebenarnya per kotak.", hint="Peluang dan frekuensi."),
        Q("Mengapa AUC sama pada empat versi transformasi monoton padahal log loss berbeda?", ["AUC hanya bergantung pada urutan skor", "AUC memakai label", "Data berbeda", "Model berbeda"], 0, "AUC sekitar nol koma tujuh delapan nol pada keempatnya, log loss dari sekitar nol koma lima enam sampai nol koma sembilan satu.", hint="Urutan tidak berubah."),
        Q("Apa pengaruh rekalibrasi sigmoid terhadap AUC?", ["Tidak berubah karena urutan dipertahankan", "Naik banyak", "Turun banyak", "Menjadi nol"], 0, "AUC Bayes naif tetap sekitar nol koma tujuh tujuh lima setelah sigmoid.", hint="Sigmoid menaik."),
        Q("Mengapa data kalibrasi harus terpisah dari data latih?", ["Model yang menghafal data latih memberi probabilitas yang terlalu yakin pada data itu", "Agar data lebih banyak", "Agar pelatihan lebih cepat", "Agar label berubah"], 0, "Pemetaan harus dipelajari dari perilaku model pada data yang belum dilihat.", hint="Menghafal."),
        Q("Apa gejala pergeseran proporsi kelas pada contoh?", ["Rata rata prediksi sekitar nol koma tiga delapan tujuh sedangkan laju sebenarnya nol koma satu", "AUC nol", "Skor Brier negatif", "Data kosong"], 0, "Koreksi intersep menurunkan Brier dari sekitar nol koma satu tujuh sembilan delapan ke nol koma nol tujuh lima delapan pada simulasi ini.", hint="Bandingkan rata rata prediksi."),
    ],
    [
        "Kalibrasi mengukur apakah angka probabilitas sesuai laju nyata.",
        "AUC tidak melihat kalibrasi, laporkan galat kalibrasi atau log loss juga.",
        "Rekalibrasi dilatih pada data terpisah dan dicek sebelum dan sesudah.",
        "Pergeseran proporsi kelas merusak kalibrasi dan dapat dikoreksi bila asumsinya berlaku.",
    ],
    [],
)

l2 = lesson(
    "H5-06-2",
    "Memilih metrik dan ambang: ketidakseimbangan kelas, biaya, selang kepercayaan, dan prediksi selektif",
    35,
    [
        "Memilih metrik yang peka pada kelas langka dan membandingkannya dengan akurasi",
        "Memilih ambang berdasarkan biaya kesalahan pada data validasi",
        "Mengukur ketidakpastian metrik dengan bootstrap",
        "Menilai prediksi selektif lewat kurva cakupan dan akurasi"
    ],
    [
        tb("Metrik harus sesuai keputusan", "Satu model dapat tampak bagus atau buruk tergantung metrik yang dipilih. Metrik yang baik mencerminkan keputusan yang akan diambil dengan model itu: apa yang berharga, apa yang mahal, dan seberapa langka kejadian yang dicari. Pelajaran ini menunjukkan empat kasus tempat pilihan metrik mengubah kesimpulan."),
        tb("Akurasi pada kelas langka", "Bila hanya sebagian kecil butir positif, model yang selalu menebak negatif sudah punya akurasi tinggi. Akurasi menjadi tidak informatif karena didominasi kelas besar. Metrik yang fokus pada kelas positif, seperti rata rata presisi, lebih peka. Rata rata presisi adalah luas di bawah kurva presisi terhadap recall."),
        CC(Y1, "Kode memakai sinyal yang sama pada tiga tingkat kelangkaan kelas positif, sekitar satu persen, tujuh persen, dan dua puluh empat persen, dengan menggeser intersep. Regresi logistik dilatih pada tiga puluh ribu butir, lalu dihitung akurasi, ROC AUC, rata rata presisi, dan akurasi model yang selalu menebak negatif pada tiga puluh ribu butir uji, rata rata sepuluh ulangan.", "kelas_langka.py"),
        tb("Membaca kelas langka", "Pada proporsi positif sekitar nol koma nol satu satu, akurasi sekitar nol koma sembilan delapan sembilan, tepat sama dengan model yang selalu menebak negatif. ROC AUC sekitar nol koma delapan empat tiga, sedangkan rata rata presisi hanya sekitar nol koma satu nol satu. Pada proporsi sekitar nol koma nol tujuh, akurasi sekitar nol koma sembilan tiga dua dan AUC sekitar nol koma delapan tiga satu, dengan rata rata presisi sekitar nol koma tiga tiga satu. Pada proporsi sekitar nol koma dua tiga sembilan, akurasi sekitar nol koma delapan nol lima, AUC sekitar nol koma delapan satu tiga, dan rata rata presisi sekitar nol koma lima sembilan delapan."),
        tb("Arti kelas langka", "Sinyalnya hampir sama, tetapi rata rata presisi turun dari sekitar nol koma enam ke sekitar nol koma satu seiring kelas makin langka, sedangkan ROC AUC bergerak hanya sekitar tiga poin. ROC AUC tidak peka pada kelangkaan, sehingga model yang tampak baik dengan AUC sekitar nol koma delapan empat tetap dapat menghasilkan hampir semua peringatan palsu bila positifnya sangat langka. Untuk keputusan yang mengutamakan butir positif, laporkan rata rata presisi atau presisi pada ambang yang dipakai."),
        tb("Ambang berbasis biaya", "Ambang setengah hanya masuk akal bila dua jenis kesalahan sama mahalnya. Bila salah negatif jauh lebih mahal dari salah positif, ambang yang baik lebih rendah. Pilihlah ambang dengan mencoba daftar kandidat pada data validasi dan memilih yang menghasilkan biaya total terkecil, lalu laporkan biaya pada data uji."),
        CC(Y2, "Kode memberi harga sepuluh untuk salah negatif dan satu untuk salah positif pada data dengan proporsi positif sekitar sepuluh persen. Ambang setengah dibandingkan dengan ambang terbaik yang dipilih pada lima ribu butir validasi. Dilaporkan biaya per seribu butir uji, rata rata dua puluh ulangan.", "ambang_biaya.py"),
        tb("Membaca ambang biaya", "Ambang setengah memberi biaya sekitar delapan ratus dua puluh satu per seribu butir uji. Ambang terbaik pada validasi, rata rata sekitar nol koma nol sembilan delapan, memberi biaya sekitar empat ratus enam puluh sembilan. Penghematannya sekitar tiga ratus lima puluh dua, kira kira empat puluh tiga persen."),
        tb("Arti ambang biaya", "Memilih ambang pada data validasi, bukan pada data uji, menjaga angka uji tetap jujur. Hasil ini bergantung pada rasio harga sepuluh banding satu yang saya pilih, dan pada data nyata harga kesalahan perlu ditetapkan bersama pihak yang menanggung biayanya. Ambang yang dipilih sebaiknya dicatat bersama versi model karena ia ikut menentukan perilaku sistem."),
        tb("Ketidakpastian metrik", "Metrik pada data uji adalah perkiraan, dan data uji kecil memberi perkiraan yang goyah. Bootstrap menghitung selang kepercayaan dengan cara mengambil ulang butir uji dengan pengembalian berkali kali, menghitung metrik tiap kali, lalu mengambil persentil dua koma lima dan sembilan tujuh koma lima dari hasilnya."),
        CC(Y3, "Kode melatih regresi logistik pada seribu butir lalu menghitung selang bootstrap sembilan puluh lima persen untuk AUC pada data uji berukuran seratus, lima ratus, dan dua ribu, dengan enam puluh pengambilan ulang. AUC sebenarnya diperkirakan dari empat puluh ribu butir. Dua puluh ulangan.", "selang_bootstrap.py"),
        tb("Membaca selang bootstrap", "Lebar selang rata rata sekitar nol koma satu lima enam pada seratus butir uji, nol koma nol tujuh nol pada lima ratus, dan nol koma nol tiga enam pada dua ribu. Simpangan baku AUC antar ulangan sekitar nol koma nol empat dua, nol koma nol satu sembilan, dan nol koma nol nol sembilan. Selang memuat AUC sebenarnya pada sembilan dari sepuluh ulangan untuk dua ukuran pertama dan pada semua ulangan untuk dua ribu butir."),
        tb("Arti selang bootstrap", "Lebar selang mengecil kira kira dengan akar ukuran data: dari seratus ke dua ribu butir, ukuran naik dua puluh kali lipat dan lebar turun sekitar empat kali lipat. Pada seratus butir uji, selisih AUC sekitar dua poin antar dua model jelas berada di dalam derau. Angka cakupan berasal dari dua puluh ulangan, sehingga satu ulangan berubah memindahkan angkanya lima poin dan cakupan ini hanya gambaran kasar."),
        tb("Prediksi selektif", "Pada sebagian sistem model boleh menolak menjawab bila ia tidak yakin, dan butir itu diserahkan ke manusia. Mutu sistem lalu dinilai dari dua ukuran sekaligus: cakupan, yaitu porsi butir yang dijawab, dan akurasi pada butir yang dijawab. Kurva keduanya menunjukkan berapa banyak akurasi yang dapat dibeli dengan mengurangi cakupan."),
        CC(Y4, "Kode memakai keyakinan sebagai nilai terbesar antara probabilitas dan komplemennya, mengurutkan butir uji menurut keyakinan, dan menghitung akurasi pada butir paling yakin untuk cakupan seratus, delapan puluh, enam puluh, empat puluh, dan dua puluh persen, rata rata sepuluh ulangan.", "prediksi_selektif.py"),
        tb("Membaca prediksi selektif", "Pada cakupan penuh akurasi sekitar nol koma tujuh dua sembilan. Pada cakupan delapan puluh persen sekitar nol koma tujuh tujuh tiga, pada enam puluh persen sekitar nol koma delapan dua nol, pada empat puluh persen sekitar nol koma delapan enam enam, dan pada dua puluh persen sekitar nol koma sembilan satu delapan."),
        tb("Arti prediksi selektif", "Akurasi naik hampir lurus saat cakupan turun, sekitar sembilan belas poin dari cakupan penuh ke dua puluh persen. Hubungan ini hanya benar bila keyakinan model berkorelasi dengan kebenaran, yang di sini dijamin oleh model logistik pada data logistik. Pada model yang kalibrasinya buruk atau data yang bergeser, kurva akan lebih datar, dan karena itu kurva ini perlu dicek pada data uji yang mewakili pemakaian."),
        tb("Memilih metrik utama dan metrik pendamping", "Tetapkan satu metrik utama untuk memilih model, dan beberapa metrik pendamping untuk menjaga agar perbaikan satu hal tidak merusak hal lain. Metrik utama mengikuti keputusan, misalnya biaya total atau presisi pada jumlah butir yang dapat ditinjau. Metrik pendamping dapat berupa kalibrasi, waktu respons, atau hasil per kelompok. Tulis pilihan ini sebelum membandingkan model supaya pilihan metrik tidak disesuaikan dengan hasil."),
        tb("Menetapkan metrik sebelum melihat hasil", "Memilih metrik setelah melihat hasil membuka pintu bagi pemilihan yang menguntungkan, seperti pelaporan benih terbaik yang dibahas pada modul pencatatan eksperimen. Catat metrik utama, ambang, dan cara pembagian data pada catatan run sebelum model dibandingkan. Bila alasan kuat muncul untuk mengubahnya, catat perubahan dan alasannya."),
        tb("Menghubungkan ke keputusan nyata", "Pertanyaan yang baik sebelum memilih metrik adalah apa yang dilakukan seseorang dengan keluaran model. Bila keluaran dibaca oleh peninjau yang hanya sanggup memeriksa seratus butir sehari, presisi pada seratus teratas lebih relevan dari AUC seluruh data. Bila keluaran memicu tindakan otomatis, biaya kesalahan menentukan ambang dan kalibrasi menentukan kepercayaan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata sepuluh sampai dua puluh ulangan. Contoh selang bootstrap memakai enam puluh pengambilan ulang agar cepat, sedangkan praktik umum memakai ribuan. Proporsi positif nyata pada contoh kelas langka adalah satu koma satu, tujuh, dan dua puluh empat persen, bukan angka bulat yang dinamai. Harga kesalahan pada contoh biaya adalah pilihan saya sendiri."),
        E("H5-06-2-ex1", "mudah", "Tulis fungsi `presisi_recall(tp, fp, fn)` yang mengembalikan pasangan presisi dan recall dibulatkan tiga desimal. Bila penyebut nol, nilainya `0.0`.", ST("presisi_recall", "tp, fp, fn"), PX("""
assert presisi_recall(8, 2, 2) == (0.8, 0.8)
assert presisi_recall(0, 0, 0) == (0.0, 0.0)
assert presisi_recall(5, 0, 5) == (1.0, 0.5)
assert presisi_recall(1, 3, 0) == (0.25, 1.0)
"""), "Presisi adalah `tp / (tp + fp)` dan recall adalah `tp / (tp + fn)`.", X(B1)),
        E("H5-06-2-ex2", "sedang", "Tulis fungsi `biaya_total(y, pred, c_fn, c_fp)` yang menghitung biaya total, yaitu `c_fn` dikali banyak salah negatif (label satu diprediksi nol) ditambah `c_fp` dikali banyak salah positif (label nol diprediksi satu).", ST("biaya_total", "y, pred, c_fn, c_fp"), PX("""
assert biaya_total([1, 0, 1, 0], [0, 1, 1, 0], 10, 1) == 11
assert biaya_total([], [], 10, 1) == 0
assert biaya_total([1, 1], [1, 1], 10, 1) == 0
"""), "Hitung dua jenis kesalahan secara terpisah.", X(B2)),
        E("H5-06-2-ex3", "sedang", "Tulis fungsi `cakupan_akurasi(conf, benar, ambang)` yang memilih butir dengan `conf` sama dengan atau di atas `ambang`, lalu mengembalikan pasangan cakupan (porsi butir terpilih dari seluruhnya) dan akurasi (porsi `benar` yang benar di antara butir terpilih), masing masing dibulatkan tiga desimal. Bila tidak ada butir sama sekali, kembalikan `(0.0, None)`. Bila tidak ada yang terpilih, akurasinya `None`.", ST("cakupan_akurasi", "conf, benar, ambang"), PX("""
assert cakupan_akurasi([0.9, 0.6, 0.7], [True, False, True], 0.65) == (0.667, 1.0)
assert cakupan_akurasi([], [], 0.5) == (0.0, None)
assert cakupan_akurasi([0.5], [True], 0.9) == (0.0, None)
assert cakupan_akurasi([0.9, 0.8], [True, True], 0) == (1.0, 1.0)
"""), "Saring pasangan keyakinan dan kebenaran lebih dulu.", X(B4)),
        E("H5-06-2-ex4", "menantang", "Tulis fungsi `ambang_biaya(prob, y, c_fn, c_fp, kandidat)` yang mencoba tiap ambang pada daftar `kandidat` (urut naik), memprediksi positif bila `p > ambang`, dan mengembalikan ambang dengan biaya total terkecil. Bila biaya sama, pilih ambang yang lebih kecil. Kembalikan `None` bila `kandidat` kosong.", ST("ambang_biaya", "prob, y, c_fn, c_fp, kandidat"), PX("""
assert ambang_biaya([0.9, 0.6, 0.4, 0.1], [1, 1, 0, 0], 10, 1, [0.2, 0.5, 0.8]) == 0.5
assert ambang_biaya([0.3, 0.2], [1, 0], 10, 1, [0.1, 0.5]) == 0.1
assert ambang_biaya([0.9], [0], 1, 10, [0.5, 0.95]) == 0.95
assert ambang_biaya([], [], 1, 1, []) is None
"""), "Hitung salah negatif dan salah positif untuk tiap kandidat.", X(B3)),
    ],
    [
        M("Melaporkan akurasi pada kelas langka.", "Bandingkan dengan model yang selalu menebak negatif dan laporkan rata rata presisi."),
        M("Memakai ambang setengah tanpa melihat biaya kesalahan.", "Pilih ambang pada data validasi dari harga kesalahan yang ditetapkan."),
        M("Melaporkan satu angka metrik tanpa ketidakpastian.", "Tambahkan selang bootstrap dan ukuran data uji."),
    ],
    [
        Q("Berapa akurasi model yang selalu menebak negatif pada kelas positif sekitar satu persen?", ["Sekitar nol koma sembilan delapan sembilan, sama dengan model contoh", "Sekitar setengah", "Nol", "Satu"], 0, "Rata rata presisi model contoh hanya sekitar nol koma satu nol satu.", hint="Hampir semua butir negatif."),
        Q("Metrik mana yang lebih peka pada kelangkaan kelas?", ["Rata rata presisi", "ROC AUC", "Akurasi", "Tidak ada"], 0, "Rata rata presisi turun dari sekitar nol koma enam ke sekitar nol koma satu sedangkan ROC AUC bergerak sekitar tiga poin.", hint="Lihat dua kolom."),
        Q("Mengapa ambang dipilih pada data validasi dan bukan data uji?", ["Agar biaya pada data uji tidak bias terlalu rendah", "Agar ambang lebih besar", "Agar model berubah", "Agar data uji hilang"], 0, "Biaya turun dari sekitar delapan ratus dua puluh satu ke sekitar empat ratus enam puluh sembilan per seribu butir uji.", hint="Jaga data uji."),
        Q("Bagaimana lebar selang bootstrap berubah saat data uji bertambah dua puluh kali lipat?", ["Mengecil kira kira dengan akar ukuran data", "Tidak berubah", "Membesar", "Menjadi nol"], 0, "Dari sekitar nol koma satu lima enam pada seratus butir ke sekitar nol koma nol tiga enam pada dua ribu butir.", hint="Bandingkan tiga ukuran."),
        Q("Apa yang dibeli dengan menolak butir berkeyakinan rendah?", ["Akurasi lebih tinggi pada butir yang dijawab dengan cakupan lebih kecil", "Cakupan lebih besar", "AUC lebih tinggi", "Data lebih banyak"], 0, "Akurasi naik dari sekitar nol koma tujuh dua sembilan ke sekitar nol koma sembilan satu delapan pada cakupan dua puluh persen.", hint="Cakupan dan akurasi."),
    ],
    [
        "Pilih metrik yang mencerminkan keputusan, dan waspadai akurasi pada kelas langka.",
        "Ambang berbasis biaya dipilih pada data validasi.",
        "Bootstrap memberi selang untuk metrik pada data uji berukuran terbatas.",
        "Prediksi selektif dinilai dari cakupan dan akurasi bersama.",
    ],
    [],
)

l3 = lesson(
    "H5-06-3",
    "Evaluasi yang jujur: pembagian menurut waktu, perturbasi, perbedaan antar metrik, dan duplikat",
    35,
    [
        "Membandingkan validasi silang acak dengan pembagian menurut waktu",
        "Mengukur ketahanan model dengan uji perturbasi",
        "Mengenali bahwa dua metrik offline dapat memilih model berbeda",
        "Mendeteksi dan membuang duplikat antara data latih dan uji"
    ],
    [
        tb("Evaluasi yang terlalu optimistis", "Evaluasi offline paling sering gagal bukan karena metrik salah, tetapi karena data ujinya tidak mewakili keadaan saat model dipakai. Data uji yang bocor dari masa depan, yang terlalu bersih, atau yang berisi salinan data latih memberi angka bagus yang tidak bertahan di produksi. Pelajaran ini membahas empat cara untuk memeriksanya."),
        tb("Pembagian menurut waktu", "Bila data dikumpulkan berurutan waktu dan hubungan fitur dengan label bergeser perlahan, validasi silang acak mencampur masa depan ke dalam data latih. Model dilatih dengan informasi dari bulan yang sama dengan butir ujinya, sesuatu yang tidak pernah terjadi di produksi. Pembagian menurut waktu melatih pada masa lalu dan menguji pada masa depan, sehingga menirukan penggunaan nyata."),
        CC(Z1, "Kode membuat data dua belas bulan dengan koefisien yang bergeser perlahan. Dibandingkan AUC validasi silang acak lima lipatan dengan AUC melatih pada bulan satu sampai delapan dan menguji pada bulan sembilan sampai dua belas, untuk regresi logistik dan boosting. Rata rata enam ulangan.", "pembagian_waktu.py"),
        tb("Membaca pembagian waktu", "Regresi logistik memberi AUC sekitar nol koma tujuh tiga enam pada validasi silang acak dan sekitar nol koma enam sembilan satu pada pembagian waktu. Boosting memberi sekitar nol koma tujuh dua satu dan nol koma enam tujuh nol. Penurunannya sekitar empat sampai lima poin untuk kedua model."),
        tb("Arti pembagian waktu", "Validasi silang acak melebih lebihkan kualitas karena sebagian data latih berasal dari periode yang sama dengan data uji. Pada simulasi ini perbedaannya sekitar empat sampai lima poin AUC, dan besarnya bergantung pada kecepatan pergeseran yang saya pilih. Untuk data berurutan waktu, pembagian menurut waktu menjadi pilihan awal, dan ulangi dengan beberapa titik potong bila datanya cukup."),
        tb("Uji perturbasi", "Masukan di produksi selalu lebih berantakan daripada data uji: ada derau sensor, salah ketik, perbedaan kualitas gambar. Uji perturbasi menambahkan gangguan dengan kekuatan bertingkat pada data uji dan melihat seberapa cepat metrik turun. Model yang tahan turun pelan, dan perbandingannya dilakukan antar model pada gangguan yang sama."),
        CC(Z2, "Kode menambah derau Gaussian dengan simpangan baku nol, nol koma lima, satu, dan dua pada semua fitur data uji, lalu menghitung AUC regresi logistik, hutan acak, dan hutan acak yang dilatih ditambah salinan data berderau. Rata rata sepuluh ulangan.", "uji_perturbasi.py"),
        tb("Membaca uji perturbasi", "Regresi logistik memberi AUC sekitar nol koma tujuh sembilan, nol koma tujuh lima tujuh, nol koma tujuh nol satu, dan nol koma enam dua lima untuk empat tingkat derau. Hutan acak memberi sekitar nol koma tujuh lima delapan, nol koma tujuh dua delapan, nol koma enam tujuh dua, dan nol koma enam nol dua. Hutan acak yang dilatih dengan derau memberi sekitar nol koma tujuh empat enam, nol koma tujuh satu sembilan, nol koma enam enam empat, dan nol koma lima sembilan lima."),
        tb("Arti uji perturbasi", "Ketiga model turun dengan kecepatan hampir sama: pada derau satu kehilangannya sekitar delapan sampai sembilan poin. Menambah derau pada data latih tidak membuat hutan acak lebih tahan di sini, dan malah menurunkan AUC pada semua tingkat sekitar satu poin. Hasil ini tidak berlaku umum dan bergantung pada jenis derau serta jumlah data, tetapi menunjukkan bahwa kebiasaan seperti augmentasi perlu diuji dan bukan diasumsikan."),
        tb("Metrik offline dapat berbeda pendapat", "Dua metrik offline yang sama sama masuk akal dapat memilih model yang berbeda. AUC menilai urutan seluruh data, sedangkan presisi pada peringkat atas hanya menilai ujung atas. Bila keputusan hanya melihat ujung atas, metrik kedua lebih sesuai walau AUC lebih populer."),
        CC(Z3, "Kode membandingkan regresi logistik dan boosting pada dua puluh dataset simulasi yang berisi relung kecil berisiko tinggi, enam ratus butir latih dan empat ribu butir uji. Dihitung AUC dan presisi pada seratus skor teratas, dan dihitung berapa dataset yang pemenangnya berbeda menurut kedua metrik.", "metrik_berbeda.py"),
        tb("Membaca metrik berbeda", "AUC regresi logistik sekitar nol koma tujuh tujuh satu dan boosting sekitar nol koma tujuh enam satu. Presisi pada seratus teratas sekitar nol koma tujuh nol enam untuk regresi logistik dan nol koma enam enam sembilan untuk boosting. Pada enam dari dua puluh dataset pemenang menurut AUC berbeda dari pemenang menurut presisi."),
        tb("Arti metrik berbeda", "Rata rata keduanya memilih regresi logistik, tetapi pada tiga dari sepuluh dataset pemenangnya berbalik menurut metrik yang dipakai. Jadi keputusan memilih model dapat bergantung pada metrik pada sebagian dataset tunggal, bukan hanya pada kasus langka. Penyebabnya ada pada relung kecil yang tidak terlihat oleh AUC global, dan tidak diuji lebih jauh di sini. Karena itu metrik utama harus ditetapkan lebih dulu, seperti dibahas pada pelajaran sebelumnya."),
        tb("Duplikat", "Data nyata sering berisi duplikat: baris yang sama muncul dua kali, foto yang sama diunggah ulang, pengguna yang sama masuk dalam beberapa kelompok. Bila salinan butir latih masuk ke data uji, model yang menghafal tinggal mengingat jawabannya, dan metrik uji melonjak tanpa ada kemampuan baru."),
        CC(Z4, "Kode melatih hutan acak yang dapat menghafal pada lima ratus butir, lalu menguji pada seribu butir dengan porsi nol, dua puluh, dan empat puluh persen salinan persis dari data latih. AUC dihitung pada seluruh data uji dan pada butir uji tanpa salinan, rata rata sepuluh ulangan.", "duplikat_uji.py"),
        tb("Membaca duplikat", "Tanpa duplikat AUC sekitar nol koma enam tujuh enam. Dengan dua puluh persen salinan AUC naik ke sekitar nol koma tujuh tujuh sembilan, dan dengan empat puluh persen ke sekitar nol koma delapan enam satu. Pada butir tanpa salinan AUC tetap sekitar nol koma enam tujuh delapan dan nol koma enam tujuh tujuh."),
        tb("Arti duplikat", "Kenaikan sekitar sepuluh sampai delapan belas poin AUC itu palsu, karena kemampuan model pada butir baru tidak berubah. Data nyata jarang berisi salinan persis sebanyak ini, tetapi salinan hampir persis, misalnya foto yang sama dengan ukuran berbeda, memberi efek serupa dan lebih sulit dilihat. Periksa irisan antara data latih dan uji sebagai langkah rutin."),
        tb("Menyusun set uji yang mewakili", "Set uji yang baik mencerminkan masukan yang akan datang, bukan masukan yang paling mudah dikumpulkan. Ambil sampel dari periode terbaru, dari sumber yang sama dengan produksi, dan simpan kopi yang tidak berubah. Jangan memakai set uji untuk memilih fitur, ambang, atau model berulang kali, karena tiap pemakaian mengikis kejujurannya. Bila perlu banyak pilihan, sisihkan set validasi terpisah untuk itu."),
        tb("Membaca laporan evaluasi", "Laporan evaluasi yang layak percaya memuat cara pembagian data, ukuran data uji, metrik utama dan pendamping, selang ketidakpastian, hasil pada gangguan, dan hasil pembanding sederhana. Pembaca yang melihat laporan tanpa unsur ini perlu bertanya apa yang tidak ditunjukkan. Laporan yang jujur juga menyebut apa yang tidak diuji, supaya orang tidak menarik kesimpulan melebihi bukti."),
        tb("Menutup lingkaran dengan produksi", "Evaluasi offline hanya perkiraan. Setelah model dirilis, bandingkan metrik offline dengan hasil nyata dan catat selisihnya. Selisih yang besar dan berulang menunjukkan bahwa data uji tidak mewakili, dan perbaikannya ada pada penyusunan data uji, bukan pada model. Modul tentang rilis bertahap membahas cara membandingkan model baru dengan lama pada lalu lintas nyata."),
        tb("Daftar periksa singkat", "Sebelum memercayai angka evaluasi, tanyakan lima hal: apakah pembagian data meniru pemakaian, apakah ada irisan latih dan uji, apakah ukuran data uji cukup untuk selisih yang diklaim, apakah metrik sesuai keputusan, dan apakah ada pembanding sederhana. Satu jawaban tidak, sudah cukup untuk menunda kesimpulan dan memeriksa lebih lanjut sebelum model dipilih."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata enam sampai sepuluh ulangan, kecuali contoh metrik berbeda yang memakai dua puluh dataset. Pergeseran waktu dibuat dengan perubahan koefisien linear yang saya pilih. Uji perturbasi memakai derau Gaussian yang bebas antar fitur, sedangkan gangguan nyata sering berkorelasi. Dalam contoh duplikat salinannya persis, sedangkan yang nyata sering hampir persis."),
        E("H5-06-3-ex1", "mudah", "Tulis fungsi `potong_waktu(waktu, batas)` yang mengembalikan pasangan dua daftar indeks: indeks butir dengan `waktu` kurang dari `batas` untuk latih, dan indeks butir dengan `waktu` sama dengan atau lebih dari `batas` untuk uji.", ST("potong_waktu", "waktu, batas"), PX("""
assert potong_waktu([1, 2, 3, 4], 3) == ([0, 1], [2, 3])
assert potong_waktu([], 3) == ([], [])
assert potong_waktu([5, 6], 3) == ([], [0, 1])
assert potong_waktu([1, 2], 3) == ([0, 1], [])
"""), "Gunakan `enumerate` dan dua daftar.", X(C1)),
        E("H5-06-3-ex2", "sedang", "Tulis fungsi `degradasi(auc_bersih, auc_derau)` yang mengembalikan penurunan relatif, yaitu `(auc_bersih - auc_derau) / auc_bersih`, dibulatkan tiga desimal.", ST("degradasi", "auc_bersih, auc_derau"), PX("""
assert degradasi(0.8, 0.6) == 0.25
assert degradasi(0.8, 0.8) == 0.0
assert degradasi(0.5, 0.55) == -0.1
"""), "Bagi selisih dengan nilai bersih.", X(C2)),
        E("H5-06-3-ex3", "sedang", "Tulis fungsi `duplikat_uji(latih, uji)` yang menerima dua daftar baris (tiap baris berupa daftar nilai) dan mengembalikan banyak baris pada `uji` yang juga muncul pada `latih`.", ST("duplikat_uji", "latih, uji"), PX("""
assert duplikat_uji([[1, 2], [3, 4]], [[1, 2], [5, 6]]) == 1
assert duplikat_uji([], [[1]]) == 0
assert duplikat_uji([[1]], []) == 0
assert duplikat_uji([[1, 2]], [[1, 2], [1, 2]]) == 2
"""), "Ubah tiap baris menjadi tuple agar dapat masuk himpunan.", X(C3)),
        E("H5-06-3-ex4", "menantang", "Tulis fungsi `persentil(data, q)` yang mengurutkan `data` dan menghitung persentil ke `q` (dari nol sampai seratus) dengan interpolasi linear: posisi `(n - 1) * q / 100`, lalu campur nilai di kedua sisi. Bulatkan empat desimal dan kembalikan `None` bila kosong.", ST("persentil", "data, q"), PX("""
assert persentil([1, 2, 3, 4], 50) == 2.5
assert persentil([1, 2, 3, 4, 5], 25) == 2.0
assert persentil([], 50) is None
assert persentil([5], 90) == 5.0
assert persentil([3, 1, 2], 100) == 3.0
assert persentil([3, 1, 2], 0) == 1.0
"""), "Ambil bagian bulat posisi sebagai indeks bawah dan sisanya sebagai bobot.", X(C4)),
    ],
    [
        M("Memakai validasi silang acak pada data berurutan waktu.", "Bagi menurut waktu, latih pada masa lalu dan uji pada masa depan."),
        M("Menganggap model tahan tanpa menguji gangguan.", "Tambah gangguan bertingkat pada data uji dan bandingkan kecepatan turunnya."),
        M("Tidak memeriksa irisan antara data latih dan uji.", "Hitung duplikat dan salinan hampir persis sebelum evaluasi."),
    ],
    [
        Q("Mengapa validasi silang acak terlalu optimistis pada data yang bergeser menurut waktu?", ["Data latih memuat periode yang sama dengan butir uji", "Fold terlalu sedikit", "Metrik salah", "Model terlalu kecil"], 0, "AUC regresi logistik sekitar nol koma tujuh tiga enam pada validasi silang acak dan sekitar nol koma enam sembilan satu pada pembagian waktu.", hint="Masa depan masuk data latih."),
        Q("Apa yang ditunjukkan uji perturbasi pada contoh?", ["Ketiga model turun dengan kecepatan hampir sama dan derau latih tidak menolong", "Hutan acak kebal", "Regresi logistik tidak turun", "Derau menaikkan AUC"], 0, "Pada derau satu kehilangan sekitar delapan sampai sembilan poin pada ketiganya.", hint="Bandingkan tiga baris."),
        Q("Apa pelajaran dari enam dataset dengan pemenang berbeda?", ["Pilihan metrik dapat mengubah model yang dipilih pada dataset tunggal", "AUC selalu benar", "Presisi selalu benar", "Boosting selalu kalah"], 0, "Rata rata keduanya memilih regresi logistik tetapi pemenang berbalik pada tiga dari sepuluh dataset.", hint="Satu dataset, dua metrik."),
        Q("Mengapa kenaikan AUC akibat duplikat dianggap palsu?", ["AUC pada butir tanpa salinan tidak berubah", "AUC memang naik pada butir baru", "Duplikat menambah data latih", "Duplikat mengubah label"], 0, "AUC pada butir tanpa salinan tetap sekitar nol koma enam tujuh delapan.", hint="Pisahkan butir tanpa salinan."),
        Q("Apa langkah rutin untuk mencegah kebocoran duplikat?", ["Hitung irisan data latih dan uji sebelum evaluasi", "Tambah pohon", "Naikkan ambang", "Kurangi fitur"], 0, "Salinan hampir persis lebih sulit dilihat daripada salinan persis.", hint="Irisan."),
    ],
    [
        "Pada data berurutan waktu, bagi menurut waktu bukan secara acak.",
        "Uji perturbasi membandingkan kecepatan turunnya metrik antar model.",
        "Metrik offline berbeda dapat memilih model berbeda, tetapkan metrik utama dulu.",
        "Buang duplikat dan periksa irisan data latih dan uji.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 6, "Evaluasi offline", 105, [
    "Mengukur kalibrasi dan memilih metrik serta ambang yang sesuai keputusan",
    "Menyatakan ketidakpastian metrik dengan bootstrap dan menilai prediksi selektif",
    "Menyusun evaluasi yang jujur: pembagian waktu, uji perturbasi, dan pemeriksaan duplikat"
], [l1, l2, l3], video, REF)
