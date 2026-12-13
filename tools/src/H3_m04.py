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

X1 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, average_precision_score, f1_score, precision_score, recall_score, roc_auc_score\nr = np.random.default_rng(41)\nprint("model yang sama, keterpisahan kelas yang sama, prevalensi berbeda, dua ratus ribu butir")\nprint("prevalensi | akurasi | akurasi dasar | presisi | recall | F1 | ROC-AUC | PR-AUC")\nfor prev in [0.5, 0.1, 0.01, 0.001]:\n    X, y = buat(r, 200000, prev)\n    Xt, yt = buat(r, 200000, prev)\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    p = m.predict_proba(Xt)[:, 1]\n    pr = (p >= 0.5).astype(int)\n    print(prev, round(accuracy_score(yt, pr), 4), round(1 - yt.mean(), 4), round(precision_score(yt, pr, zero_division=0), 3), round(recall_score(yt, pr), 3), round(f1_score(yt, pr), 3), round(roc_auc_score(yt, p), 3), round(average_precision_score(yt, p), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(42)\nm = LogisticRegression(max_iter=500).fit(*buat(r, 100000, 0.02))\nprint("prevalensi dua persen, set uji ukuran berbeda, tiga ratus ulangan")\nprint("ukuran uji | rata rata positif | sebaran recall (simpangan baku)")\nfor n in [500, 2000, 10000, 50000]:\n    rec = []\n    pos = []\n    for _ in range(300):\n        X, y = buat(r, n, 0.02)\n        pr = m.predict(X)\n        pos.append(int(y.sum()))\n        if y.sum():\n            rec.append(float(pr[y == 1].mean()))\n    print(n, round(float(np.mean(pos)), 1), round(float(np.std(rec)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(43)\ntpr, fpr = 0.9, 0.05\nprint("klasifier tetap: TPR nol koma sembilan, FPR nol koma nol lima")\nprint("prevalensi | presisi teori | presisi simulasi satu juta butir")\nfor p in [0.5, 0.1, 0.02, 0.005, 0.001]:\n    teori = tpr * p / (tpr * p + fpr * (1 - p))\n    n = 1000000\n    y = r.random(n) < p\n    pred = np.where(y, r.random(n) < tpr, r.random(n) < fpr)\n    print(p, round(teori, 3), round(float(y[pred].mean()), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import f1_score\nr = np.random.default_rng(44)\nprint("prevalensi dua persen, hutan acak, ambang dipilih pada set validasi lalu diuji, rata rata enam ulangan")\nprint("ukuran validasi | F1 ambang nol koma lima | F1 ambang dari validasi | ambang terpilih rata rata | F1 uji dengan ambang terbaik uji (batas atas)")\ndef f1t(y, p, t):\n    return f1_score(y, (p >= t).astype(int), zero_division=0)\nres = {}\nfor nv in [2000, 10000, 50000]:\n    a = []\n    for s in range(6):\n        Xa, ya = buat(r, 20000, 0.02, sep=1.5)\n        Xv, yv = buat(r, nv, 0.02, sep=1.5)\n        Xt, yt = buat(r, 30000, 0.02, sep=1.5)\n        m = RandomForestClassifier(40, min_samples_leaf=5, random_state=s, n_jobs=1).fit(Xa, ya)\n        pv = m.predict_proba(Xv)[:, 1]\n        pt = m.predict_proba(Xt)[:, 1]\n        ts = np.linspace(0.02, 0.8, 20)\n        tv = ts[int(np.argmax([f1t(yv, pv, t) for t in ts]))]\n        best = max(f1t(yt, pt, t) for t in ts)\n        a.append((f1t(yt, pt, 0.5), f1t(yt, pt, tv), tv, best))\n    print(nv, *[round(float(x), 3) for x in np.mean(a, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score\ndef smote(r, X, k=5, n_new=0):\n    d = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)\n    np.fill_diagonal(d, np.inf)\n    nb = np.argsort(d, axis=1)[:, :k]\n    i = r.integers(0, len(X), n_new)\n    j = nb[i, r.integers(0, k, n_new)]\n    lam = r.random((n_new, 1))\n    return X[i] + lam * (X[j] - X[i])\ndef ukur(m, Xt, yt):\n    p = m.predict_proba(Xt)[:, 1]\n    pr = (p >= 0.5).astype(int)\n    return precision_score(yt, pr, zero_division=0), recall_score(yt, pr), f1_score(yt, pr), average_precision_score(yt, p)\nprint("prevalensi dua persen, dua puluh ribu butir latih, regresi logistik, rata rata lima ulangan")\nprint("strategi | presisi | recall | F1 | PR-AUC (ambang nol koma lima)")\nnama = ["tanpa penyeimbangan", "bobot kelas", "undersampling mayoritas", "oversampling acak", "SMOTE sederhana"]\nhasil = {k: [] for k in nama}\nfor s in range(5):\n    r = np.random.default_rng(100 + s)\n    X, y = buat(r, 20000, 0.02, sep=1.5)\n    Xt, yt = buat(r, 100000, 0.02, sep=1.5)\n    pos, neg = np.flatnonzero(y == 1), np.flatnonzero(y == 0)\n    hasil[nama[0]].append(ukur(LogisticRegression(max_iter=500).fit(X, y), Xt, yt))\n    hasil[nama[1]].append(ukur(LogisticRegression(max_iter=500, class_weight="balanced").fit(X, y), Xt, yt))\n    i = np.concatenate([pos, r.choice(neg, len(pos), replace=False)])\n    hasil[nama[2]].append(ukur(LogisticRegression(max_iter=500).fit(X[i], y[i]), Xt, yt))\n    i = np.concatenate([neg, r.choice(pos, len(neg), replace=True)])\n    hasil[nama[3]].append(ukur(LogisticRegression(max_iter=500).fit(X[i], y[i]), Xt, yt))\n    Xn = smote(r, X[pos], 5, len(neg) - len(pos))\n    Xs = np.vstack([X, Xn])\n    ys = np.concatenate([y, np.ones(len(Xn), dtype=int)])\n    hasil[nama[4]].append(ukur(LogisticRegression(max_iter=500).fit(Xs, ys), Xt, yt))\nfor k in nama:\n    print(k, *[round(float(x), 3) for x in np.mean(hasil[k], axis=0)])\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import f1_score\nfrom sklearn.model_selection import train_test_split\nprint("hutan acak dengan batas daun satu, oversampling duplikat, F1 kelas positif, rata rata lima ulangan")\nprint("urutan | F1 validasi | F1 uji sungguhan")\na, b = [], []\nfor s in range(5):\n    r = np.random.default_rng(200 + s)\n    X, y = buat(r, 20000, 0.02, sep=1.0)\n    Xt, yt = buat(r, 50000, 0.02, sep=1.0)\n    def over(X, y):\n        pos = np.flatnonzero(y == 1)\n        neg = np.flatnonzero(y == 0)\n        i = np.concatenate([neg, r.choice(pos, len(neg), replace=True)])\n        return X[i], y[i]\n    Xo, yo = over(X, y)\n    Xa, Xv, ya, yv = train_test_split(Xo, yo, test_size=0.3, random_state=s)\n    m = RandomForestClassifier(40, min_samples_leaf=1, random_state=s).fit(Xa, ya)\n    a.append((f1_score(yv, m.predict(Xv)), f1_score(yt, m.predict(Xt))))\n    Xa, Xv, ya, yv = train_test_split(X, y, test_size=0.3, random_state=s, stratify=y)\n    Xo, yo = over(Xa, ya)\n    m = RandomForestClassifier(40, min_samples_leaf=1, random_state=s).fit(Xo, yo)\n    b.append((f1_score(yv, m.predict(Xv)), f1_score(yt, m.predict(Xt))))\nprint("oversampling sebelum membagi", *[round(float(x), 3) for x in np.mean(a, axis=0)])\nprint("membagi dulu lalu oversampling", *[round(float(x), 3) for x in np.mean(b, axis=0)])\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import brier_score_loss, log_loss\nr = np.random.default_rng(46)\nX, y = buat(r, 40000, 0.02, sep=1.5)\nXt, yt = buat(r, 200000, 0.02, sep=1.5)\npos, neg = np.flatnonzero(y == 1), np.flatnonzero(y == 0)\ni = np.concatenate([pos, r.choice(neg, len(pos), replace=False)])\nm = LogisticRegression(max_iter=500).fit(X[i], y[i])\np = m.predict_proba(Xt)[:, 1]\npi_l, pi_a = float(y[i].mean()), float(y.mean())\no = p / (1 - p) * (pi_a / (1 - pi_a)) / (pi_l / (1 - pi_l))\npk = o / (1 + o)\nbase = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\nprint("undersampling sampai seimbang lalu koreksi prior, prevalensi asli dua persen")\nprint("peluang rata rata: undersampling", round(float(p.mean()), 4), "terkoreksi", round(float(pk.mean()), 4), "model tanpa resampling", round(float(base.mean()), 4), "prevalensi uji", round(float(yt.mean()), 4))\nprint("log loss: undersampling", round(log_loss(yt, p), 4), "terkoreksi", round(log_loss(yt, pk), 4), "tanpa resampling", round(log_loss(yt, base), 4))\nprint("Brier: undersampling", round(brier_score_loss(yt, p), 4), "terkoreksi", round(brier_score_loss(yt, pk), 4), "tanpa resampling", round(brier_score_loss(yt, base), 4))\nfrom scipy.stats import spearmanr\nprint("urutan peluang sama setelah koreksi", bool(np.all(np.argsort(p, kind="stable") == np.argsort(pk, kind="stable"))))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score\nprint("prevalensi dua persen, dua puluh ribu butir latih, undersampling mayoritas dengan rasio berbeda, rata rata lima ulangan")\nprint("rasio mayoritas lawan minoritas | butir latih | presisi | recall | F1 | PR-AUC")\nfor rasio in [None, 20, 10, 5, 2, 1]:\n    a = []\n    n = 0\n    for s in range(5):\n        r = np.random.default_rng(300 + s)\n        X, y = buat(r, 20000, 0.02, sep=1.5)\n        Xt, yt = buat(r, 100000, 0.02, sep=1.5)\n        pos, neg = np.flatnonzero(y == 1), np.flatnonzero(y == 0)\n        if rasio:\n            i = np.concatenate([pos, r.choice(neg, min(len(neg), rasio * len(pos)), replace=False)])\n        else:\n            i = np.arange(len(y))\n        n = len(i)\n        m = LogisticRegression(max_iter=500).fit(X[i], y[i])\n        p = m.predict_proba(Xt)[:, 1]\n        pr = (p >= 0.5).astype(int)\n        a.append((precision_score(yt, pr, zero_division=0), recall_score(yt, pr), f1_score(yt, pr), average_precision_score(yt, p)))\n    print(rasio, n, *[round(float(x), 3) for x in np.mean(a, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(51)\nX, y = buat(r, 50000, 0.02, sep=1.5)\nXv, yv = buat(r, 50000, 0.02, sep=1.5)\nXt, yt = buat(r, 200000, 0.02, sep=1.5)\nm = LogisticRegression(max_iter=500).fit(X, y)\npv, pt = m.predict_proba(Xv)[:, 1], m.predict_proba(Xt)[:, 1]\ndef biaya(yy, pp, t, cfp, cfn):\n    pr = pp >= t\n    return float(((pr & (yy == 0)).sum() * cfp + ((~pr) & (yy == 1)).sum() * cfn) / len(yy))\nprint("biaya salah positif satu, salah negatif lima puluh, biaya rata rata per butir pada data uji")\ncfp, cfn = 1, 50\nts = np.linspace(0.005, 0.9, 180)\nfrom sklearn.metrics import f1_score\nt_f1 = ts[int(np.argmax([f1_score(yv, pv >= t) for t in ts]))]\nt_bi = ts[int(np.argmin([biaya(yv, pv, t, cfp, cfn) for t in ts]))]\nprint("ambang teori satu per lima puluh satu", round(cfp / (cfp + cfn), 4))\nfor nama, t in [("nol koma lima", 0.5), ("terbaik untuk F1 di validasi", t_f1), ("terbaik untuk biaya di validasi", t_bi), ("teori", cfp / (cfp + cfn))]:\n    print(nama, round(float(t), 3), "biaya", round(biaya(yt, pt, t, cfp, cfn), 4))\nprint("biaya bila tidak pernah menandai", round(biaya(yt, pt, 2.0, cfp, cfn), 4))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.model_selection import KFold, StratifiedKFold\nr = np.random.default_rng(52)\nprint("lima lipatan, seribu butir, jumlah positif per lipatan, dua ratus ulangan")\nprint("prevalensi | positif rata rata per lipatan | simpangan baku acak biasa | simpangan baku stratifikasi | lipatan tanpa positif (acak biasa)")\nfor prev in [0.1, 0.02, 0.005]:\n    sd1, sd2, nol = [], [], 0\n    tot = 0\n    for s in range(200):\n        y = (r.random(1000) < prev).astype(int)\n        if y.sum() < 5:\n            continue\n        a = [int(y[v].sum()) for _, v in KFold(5, shuffle=True, random_state=s).split(y)]\n        b = [int(y[v].sum()) for _, v in StratifiedKFold(5, shuffle=True, random_state=s).split(y, y)]\n        sd1.append(np.std(a))\n        sd2.append(np.std(b))\n        nol += sum(1 for x in a if x == 0)\n        tot += 1\n    print(prev, round(1000 * prev / 5, 1), round(float(np.mean(sd1)), 3), round(float(np.mean(sd2)), 3), nol)\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat(r, n, prev, sep=2.0, d=5):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, d))\n    X[:, 0] += y * sep\n    X[:, 1] += y * sep * 0.5\n    return X, y\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import f1_score, precision_score, recall_score\nr = np.random.default_rng(53)\nX, y = buat(r, 40000, 0.02, sep=1.5)\nXt, yt = buat(r, 200000, 0.02, sep=1.5)\nprint("bobot kelas positif berbeda, regresi logistik, prevalensi dua persen")\nprint("bobot positif | presisi pada nol koma lima | recall pada nol koma lima | F1 pada nol koma lima | F1 terbaik atas semua ambang")\nts = np.linspace(0.01, 0.99, 99)\nfor w in [1, 5, 20, 50, 100]:\n    m = LogisticRegression(max_iter=500, class_weight={0: 1, 1: w}).fit(X, y)\n    p = m.predict_proba(Xt)[:, 1]\n    pr = (p >= 0.5).astype(int)\n    best = max(f1_score(yt, (p >= t).astype(int), zero_division=0) for t in ts)\n    print(w, round(precision_score(yt, pr, zero_division=0), 3), round(recall_score(yt, pr), 3), round(f1_score(yt, pr), 3), round(best, 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(54)\ntpr, fpr = 0.8, 0.02\nprint("satu model, satu ambang (TPR nol koma delapan, FPR nol koma nol dua), dua segmen dengan prevalensi berbeda")\nprint("segmen | prevalensi | porsi lalu lintas | presisi teori | presisi simulasi | porsi peringatan")\nsegs = {"A": (0.05, 0.3), "B": (0.005, 0.7)}\nn = 2000000\nrows = []\nfor k, (p, w) in segs.items():\n    m = int(n * w)\n    y = r.random(m) < p\n    pred = np.where(y, r.random(m) < tpr, r.random(m) < fpr)\n    rows.append((k, p, w, tpr * p / (tpr * p + fpr * (1 - p)), float(y[pred].mean()), int(pred.sum())))\ntot = sum(x[5] for x in rows)\nfor k, p, w, t, s_, c in rows:\n    print(k, p, w, round(t, 3), round(s_, 3), round(c / tot, 3))\n'

A1 = """
def akurasi_dasar(y):
    if not y:
        return None
    return round(max(y.count(v) for v in set(y)) / len(y), 3)
"""
A2 = """
def presisi_recall(y, pred):
    tp = sum(1 for a, b in zip(y, pred) if a == 1 and b == 1)
    np_ = sum(1 for b in pred if b == 1)
    ap = sum(1 for a in y if a == 1)
    p = round(tp / np_, 3) if np_ else None
    r = round(tp / ap, 3) if ap else None
    return (p, r)
"""
A3 = """
def f_beta(p, r, beta):
    b2 = beta * beta
    d = b2 * p + r
    if d == 0:
        return 0.0
    return round((1 + b2) * p * r / d, 3)
"""
A4 = """
def presisi_dari_prevalensi(tpr, fpr, p):
    d = tpr * p + fpr * (1 - p)
    if d == 0:
        return 0.0
    return round(tpr * p / d, 3)
"""
B1 = """
def bobot_kelas(y):
    if not y:
        return {}
    n = len(y)
    label = sorted(set(y))
    return {v: round(n / (len(label) * y.count(v)), 3) for v in label}
"""
B2 = """
def undersample(y, rasio, benih):
    import random
    n1 = sum(1 for v in y if v == 1)
    n0 = len(y) - n1
    minor = 1 if n1 <= n0 else 0
    idx_min = [i for i, v in enumerate(y) if v == minor]
    idx_maj = [i for i, v in enumerate(y) if v != minor]
    k = min(len(idx_maj), round(rasio * len(idx_min)))
    rng = random.Random(benih)
    pilih = rng.sample(idx_maj, k)
    return sorted(idx_min + pilih)
"""
B3 = """
def koreksi_prior(p, pi_latih, pi_asli):
    if p <= 0:
        return 0.0
    if p >= 1:
        return 1.0
    odds = p / (1 - p) * (pi_asli / (1 - pi_asli)) / (pi_latih / (1 - pi_latih))
    return round(odds / (1 + odds), 4)
"""
B4 = """
def oversample_acak(y, benih):
    import random
    n1 = sum(1 for v in y if v == 1)
    n0 = len(y) - n1
    minor = 1 if n1 <= n0 else 0
    idx_min = [i for i, v in enumerate(y) if v == minor]
    selisih = abs(n1 - n0)
    rng = random.Random(benih)
    tambah = [rng.choice(idx_min) for _ in range(selisih)] if idx_min else []
    return list(range(len(y))) + tambah
"""
C1 = """
def ambang_biaya(c_fp, c_fn):
    if c_fp + c_fn == 0:
        return None
    return round(c_fp / (c_fp + c_fn), 4)
"""
C2 = """
def biaya_total(y, pred, c_fp, c_fn):
    fp = sum(1 for a, b in zip(y, pred) if a == 0 and b == 1)
    fn = sum(1 for a, b in zip(y, pred) if a == 1 and b == 0)
    return fp * c_fp + fn * c_fn
"""
C3 = """
def lipatan_stratifikasi(y, k):
    hitung = {}
    out = []
    for v in y:
        c = hitung.get(v, 0)
        out.append(c % k)
        hitung[v] = c + 1
    return out
"""
C4 = """
def ambang_f1(prob, y):
    if not prob:
        return None
    terbaik = None
    for t in sorted(set(prob)):
        pred = [1 if p >= t else 0 for p in prob]
        tp = sum(1 for a, b in zip(y, pred) if a == 1 and b == 1)
        fp = sum(1 for a, b in zip(y, pred) if a == 0 and b == 1)
        fn = sum(1 for a, b in zip(y, pred) if a == 1 and b == 0)
        f1 = 2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) else 0.0
        if terbaik is None or f1 > terbaik[1]:
            terbaik = (t, f1)
    return (terbaik[0], round(terbaik[1], 3))
"""

l1 = lesson(
    "H3-04-1",
    "Mengapa kelas timpang sulit: metrik, prevalensi, dan ambang",
    35,
    [
        "Menunjukkan bahwa akurasi menyesatkan pada kelas timpang",
        "Menghitung presisi dari TPR, FPR, dan prevalensi",
        "Menilai berapa positif yang dibutuhkan agar evaluasi stabil",
        "Memilih ambang pada set validasi dan memeriksa hasilnya"
    ],
    [
        tb("Ketimpangan itu biasa", "Deteksi penipuan, penyakit langka, kerusakan mesin, dan klik iklan semuanya memiliki kelas penting yang sangat jarang. Kelas langka itulah yang bernilai, tetapi ia sulit dipelajari karena contohnya sedikit dan metrik yang umum dipakai tidak menunjukkan masalahnya."),
        tb("Akurasi yang menipu", "Bila sembilan puluh sembilan persen butir negatif, model yang selalu menjawab negatif memiliki akurasi sembilan puluh sembilan persen dan tidak berguna sama sekali. Karena itu bandingkan akurasi dengan akurasi dasar, yaitu akurasi menebak kelas terbanyak, dan pakai presisi dan recall untuk kelas yang penting."),
        CC(X1, "Kode membuat data dengan keterpisahan kelas yang sama pada empat prevalensi: setengah, sepuluh persen, satu persen, dan satu per seribu. Regresi logistik yang sama dilatih pada tiap prevalensi, lalu akurasi, akurasi dasar, presisi, recall, F1, ROC-AUC, dan PR-AUC pada ambang nol koma lima dihitung pada dua ratus ribu butir uji.", "metrik_prevalensi.py"),
        tb("Membaca tabel prevalensi", "Pada prevalensi setengah, akurasi sekitar nol koma delapan enam delapan dan akurasi dasar sekitar nol koma lima. Pada prevalensi sepuluh persen, akurasi sekitar nol koma sembilan tiga sembilan lawan dasar sekitar nol koma delapan sembilan sembilan. Pada satu persen, sekitar nol koma sembilan sembilan nol sembilan lawan dasar sekitar nol koma sembilan sembilan nol satu, hampir sama. Pada satu per seribu keduanya sekitar nol koma sembilan sembilan sembilan."),
        tb("Recall runtuh, ROC-AUC tidak", "Model yang sama menjaga ROC-AUC sekitar nol koma sembilan empat pada semua prevalensi, tetapi recall pada ambang nol koma lima turun dari sekitar nol koma delapan enam delapan ke nol koma lima lima tiga, nol koma satu delapan, dan nol koma nol satu lima. PR-AUC turun dari sekitar nol koma sembilan empat empat ke nol koma tujuh empat tiga, nol koma tiga lima, dan nol koma nol sembilan lima. ROC-AUC tidak peka terhadap prevalensi, sehingga ia tidak menunjukkan kesulitan sebenarnya."),
        tb("Presisi bergantung pada prevalensi", "Presisi adalah peluang butir benar positif ketika model menandainya. Dengan Bayes, presisi sama dengan TPR kali prevalensi, dibagi jumlah TPR kali prevalensi dan FPR kali satu dikurangi prevalensi. Jadi dengan TPR dan FPR yang sama, presisi turun bila kelasnya makin langka."),
        CC(X3, "Kode memakai klasifier tetap dengan TPR nol koma sembilan dan FPR nol koma nol lima. Presisi dihitung dari rumus dan dari simulasi satu juta butir untuk lima prevalensi.", "presisi_prevalensi.py"),
        tb("Membaca presisi", "Pada prevalensi setengah presisi sekitar nol koma sembilan empat tujuh. Pada sepuluh persen sekitar nol koma enam enam tujuh, pada dua persen sekitar nol koma dua enam sembilan, pada setengah persen sekitar nol koma nol delapan tiga, dan pada satu per seribu hanya sekitar nol koma nol satu delapan. Simulasi cocok dengan rumus. Klasifier yang tampak hebat, TPR sembilan puluh persen dan FPR lima persen, menghasilkan peringatan yang sembilan puluh dua persen salah pada prevalensi setengah persen."),
        tb("Berapa positif yang dibutuhkan", "Recall adalah proporsi pada kelas positif saja, sehingga ketelitian taksirannya ditentukan oleh jumlah positif di set uji, bukan ukuran set uji total."),
        CC(X2, "Kode mengambil set uji berbagai ukuran pada prevalensi dua persen, tiga ratus kali, dan mengukur sebaran recall.", "ukuran_uji.py"),
        tb("Membaca sebaran recall", "Set uji lima ratus butir berisi rata rata sepuluh positif dan recall-nya bergoyang dengan simpangan baku sekitar nol koma satu empat lima. Dua ribu butir, sekitar empat puluh positif, memberi sekitar nol koma nol tujuh tiga. Sepuluh ribu butir, sekitar dua ratus positif, memberi sekitar nol koma nol dua sembilan. Lima puluh ribu butir, sekitar seribu positif, memberi sekitar nol koma nol satu lima."),
        tb("Aturan praktis", "Laporkan jumlah positif di set evaluasi bersama setiap metrik kelas langka. Selisih recall dua poin persen tidak berarti bila simpangan bakunya empat belas poin. Bila positifnya hanya belasan, gunakan interval kepercayaan atau validasi silang bertingkat."),
        tb("Memilih ambang", "Ambang nol koma lima jarang cocok untuk kelas langka. Ambang sebaiknya dipilih pada set validasi sesuai tujuan: F1 tertinggi, recall minimal, atau biaya terendah. Ambang yang dipilih lalu diuji pada set uji terpisah, karena ambang yang dipilih pada data yang sama dengan evaluasi memberi hasil yang terlalu bagus."),
        CC(X4, "Kode melatih hutan acak pada data prevalensi dua persen, memilih ambang pada validasi berukuran dua ribu, sepuluh ribu, dan lima puluh ribu, lalu membandingkan F1 uji pada ambang nol koma lima, pada ambang dari validasi, dan pada ambang terbaik uji sebagai batas atas.", "pilih_ambang.py"),
        tb("Membaca ambang", "F1 pada ambang nol koma lima hanya sekitar nol koma satu, antara nol koma nol sembilan sembilan dan nol koma satu empat empat. Ambang dari validasi menaikkannya ke sekitar nol koma dua enam tujuh sampai nol koma dua delapan, dekat batas atas sekitar nol koma dua tujuh lima sampai nol koma dua delapan dua. Ambang terpilih rata rata sekitar nol koma satu enam sampai nol koma dua, jauh di bawah nol koma lima."),
        tb("Catatan hasil", "Ukuran validasi dua ribu sudah hampir cukup pada contoh ini, tetapi itu karena kurva F1 terhadap ambang landai di sekitar puncaknya. Pada kurva yang runcing, validasi kecil akan menghasilkan ambang yang sangat bervariasi. Hasil di sini rata rata enam ulangan, jadi angka per ulangan bisa berbeda."),
        tb("Dasar pembanding PR-AUC", "Klasifier acak memiliki ROC-AUC sekitar nol koma lima pada prevalensi berapa pun, tetapi PR-AUC-nya sama dengan prevalensi. Karena itu PR-AUC sekitar nol koma sembilan lima pada prevalensi setengah dan sekitar nol koma nol sembilan lima pada satu per seribu tidak boleh dibandingkan langsung, kecuali dengan dasarnya. Pada satu per seribu, nol koma nol sembilan lima berarti sekitar sembilan puluh lima kali lebih baik daripada acak."),
        tb("Memilih metrik menurut tujuan", "Pilih metrik dari pertanyaan bisnis. Bila melewatkan kasus sangat mahal, tetapkan recall minimal lalu maksimalkan presisi. Bila setiap peringatan menyita tenaga manusia, tetapkan anggaran peringatan per hari lalu maksimalkan jumlah kasus yang tertangkap. Satu angka seperti F1 jarang mencerminkan kedua batasan itu sekaligus."),
        tb("Kurva presisi recall", "Kurva presisi terhadap recall menunjukkan semua ambang sekaligus. Titik di kiri atas berarti peringatan sedikit tetapi hampir semuanya benar, sedangkan titik di kanan bawah berarti hampir semua kasus tertangkap dengan banyak peringatan palsu. Menunjukkan kurva ini kepada pemangku kepentingan lebih jujur daripada satu angka, karena mereka dapat memilih titik kerja sendiri."),
        tb("Tiga set data", "Data dibagi menjadi tiga bagian: latih untuk melatih model, validasi untuk memilih ambang dan pengaturan, dan uji untuk laporan akhir. Pada kelas langka, tiap bagian harus memuat cukup positif, dan itu menjadi alasan membagi dengan stratifikasi, topik yang dibahas pada pelajaran ketiga."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan dua fitur informatif, model regresi logistik dan hutan acak berukuran kecil, dan pengulangan terbatas. Pada data nyata pola prevalensi dan ambang sama, tetapi angkanya berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melaporkan akurasi tanpa akurasi dasar; mengandalkan ROC-AUC pada kelas sangat langka; mengevaluasi dengan belasan positif; dan memakai ambang nol koma lima tanpa memeriksa."),
        tb("Ringkasan pelajaran", "Bandingkan akurasi dengan dasarnya. Presisi turun bila prevalensi turun walau TPR dan FPR tetap. Jumlah positif di set evaluasi menentukan ketelitian recall. Pilih ambang di validasi dan uji pada set terpisah."),
        E("H3-04-1-ex1", "mudah", "Tulis fungsi `akurasi_dasar(y)` yang mengembalikan akurasi menebak label terbanyak, dibulatkan tiga desimal, dan `None` bila `y` kosong.", ST("akurasi_dasar", "y"), PX("""
assert akurasi_dasar([0, 0, 0, 1]) == 0.75
assert akurasi_dasar([]) is None
assert akurasi_dasar([1, 1]) == 1.0
"""), "Hitung frekuensi tiap label.", X(A1)),
        E("H3-04-1-ex2", "sedang", "Tulis fungsi `presisi_recall(y, pred)` yang mengembalikan pasangan `(presisi, recall)` untuk kelas satu, dibulatkan tiga desimal. Bila tidak ada prediksi positif, presisi adalah `None`. Bila tidak ada positif sebenarnya, recall adalah `None`.", ST("presisi_recall", "y, pred"), PX("""
assert presisi_recall([1, 1, 0, 0], [1, 0, 0, 1]) == (0.5, 0.5)
assert presisi_recall([0, 0], [0, 0]) == (None, None)
assert presisi_recall([1, 0], [0, 0]) == (None, 0.0)
assert presisi_recall([1, 1], [1, 1]) == (1.0, 1.0)
"""), "Hitung benar positif, prediksi positif, dan positif sebenarnya.", X(A2)),
        E("H3-04-1-ex3", "sedang", "Tulis fungsi `f_beta(p, r, beta)` yang mengembalikan `(1 + beta ** 2) * p * r / (beta ** 2 * p + r)` dibulatkan tiga desimal, dan `0.0` bila penyebutnya nol.", ST("f_beta", "p, r, beta"), PX("""
assert f_beta(0.5, 0.5, 1) == 0.5
assert f_beta(1.0, 0.5, 2) == 0.556
assert f_beta(0, 0, 1) == 0.0
"""), "Periksa penyebut sebelum membagi.", X(A3)),
        E("H3-04-1-ex4", "menantang", "Tulis fungsi `presisi_dari_prevalensi(tpr, fpr, p)` yang mengembalikan `tpr * p / (tpr * p + fpr * (1 - p))` dibulatkan tiga desimal, dan `0.0` bila penyebutnya nol.", ST("presisi_dari_prevalensi", "tpr, fpr, p"), PX("""
assert presisi_dari_prevalensi(0.9, 0.05, 0.02) == 0.269
assert presisi_dari_prevalensi(0.9, 0.05, 0.5) == 0.947
assert presisi_dari_prevalensi(1, 0, 0.01) == 1.0
assert presisi_dari_prevalensi(0.9, 0.05, 0) == 0.0
"""), "Ini rumus Bayes.", X(A4)),
    ],
    [
        M("Melaporkan akurasi tanpa akurasi dasar.", "Bandingkan dengan menebak kelas terbanyak dan laporkan presisi dan recall."),
        M("Mengevaluasi kelas langka dengan belasan positif.", "Kumpulkan lebih banyak positif atau laporkan interval kepercayaan."),
        M("Memakai ambang nol koma lima tanpa memeriksa.", "Pilih ambang di validasi dan uji di set terpisah."),
    ],
    [
        Q("Mengapa akurasi menyesatkan pada kelas sangat timpang?", ["Menebak kelas terbanyak sudah memberi akurasi tinggi", "Akurasi selalu rendah", "Akurasi tidak bisa dihitung", "Akurasi tidak bergantung pada label"], 0, "Pada satu per seribu, akurasi dan akurasi dasar sama sama sekitar nol koma sembilan sembilan sembilan.", hint="Akurasi dasar."),
        Q("Apa yang terjadi pada presisi bila prevalensi turun dan TPR serta FPR tetap?", ["Presisi turun", "Presisi naik", "Presisi tetap", "Presisi menjadi satu"], 0, "Presisi turun dari sekitar nol koma sembilan empat tujuh menjadi sekitar nol koma nol satu delapan.", hint="Bayes."),
        Q("Berapa kira kira simpangan baku recall dengan sepuluh positif di set uji?", ["Sekitar nol koma satu empat lima", "Sekitar nol koma nol nol satu", "Nol", "Sekitar satu"], 0, "Lima ratus butir pada dua persen memberi sepuluh positif.", hint="Lihat baris pertama."),
        Q("Mengapa ROC-AUC kurang cocok untuk kelas sangat langka?", ["Hampir tidak berubah walau PR-AUC dan recall runtuh", "Selalu satu", "Tidak bisa dihitung", "Terlalu sensitif"], 0, "ROC-AUC tetap sekitar nol koma sembilan empat pada semua prevalensi.", hint="Bandingkan dengan PR-AUC."),
        Q("Di mana ambang sebaiknya dipilih?", ["Di set validasi lalu diuji di set terpisah", "Di set uji", "Di set latih saja", "Selalu nol koma lima"], 0, "Memilih ambang di set evaluasi membuat hasil terlalu optimistis.", hint="Tiga set."),
    ],
    [
        "Bandingkan akurasi dengan akurasi dasar dan laporkan presisi serta recall.",
        "Presisi turun bila prevalensi turun walau TPR dan FPR tetap.",
        "Jumlah positif di set evaluasi menentukan ketelitian recall.",
        "Pilih ambang di validasi dan uji di set terpisah.",
    ],
    [],
)

l2 = lesson(
    "H3-04-2",
    "Resampling dan bobot kelas: apa yang berubah dan apa yang tidak",
    35,
    [
        "Membandingkan bobot kelas, undersampling, oversampling, dan SMOTE sederhana",
        "Menunjukkan kebocoran bila oversampling dilakukan sebelum membagi data",
        "Mengoreksi peluang setelah resampling dengan koreksi prior",
        "Memilih rasio undersampling dari kurva presisi dan recall"
    ],
    [
        tb("Empat cara menyeimbangkan", "Ada beberapa cara membuat model memperhatikan kelas langka. Bobot kelas memperbesar kontribusi positif pada fungsi loss. Undersampling membuang sebagian butir mayoritas. Oversampling menduplikasi butir minoritas. SMOTE membuat butir minoritas sintetis dengan menginterpolasi antara butir minoritas dan salah satu tetangga terdekatnya."),
        CC(Y1, "Kode membuat data prevalensi dua persen dengan dua puluh ribu butir latih dan seratus ribu butir uji, lalu melatih regresi logistik tanpa penyeimbangan, dengan bobot kelas, dengan undersampling sampai seimbang, dengan oversampling acak, dan dengan SMOTE sederhana buatan sendiri. Presisi, recall, F1, dan PR-AUC dirata ratakan pada lima ulangan.", "perbandingan_resampling.py"),
        tb("Membaca perbandingan", "Tanpa penyeimbangan, presisi sekitar nol koma enam enam sembilan tetapi recall hanya sekitar nol koma nol enam tiga dan F1 sekitar nol koma satu satu lima. Keempat cara penyeimbangan memberi hasil hampir sama: presisi sekitar nol koma nol tujuh lima sampai nol koma nol tujuh tujuh, recall sekitar nol koma tujuh sembilan satu sampai nol koma tujuh sembilan tujuh, dan F1 sekitar nol koma satu tiga delapan sampai nol koma satu empat."),
        tb("PR-AUC tidak berubah", "PR-AUC kelima model sekitar nol koma dua empat tujuh sampai nol koma dua empat delapan. Artinya urutan butir menurut skor hampir tidak berubah, dan penyeimbangan pada model ini hanya menggeser ambang efektifnya. Model yang sama dengan ambang yang dipilih baik akan mendapat hasil serupa tanpa resampling."),
        tb("Kapan resampling lebih dari menggeser ambang", "Pada model yang lebih ekspresif atau kelas yang sulit dipisahkan, penyeimbangan dapat mengubah bentuk batas keputusan, bukan hanya menggesernya. Karena itu kita tidak boleh menyimpulkan bahwa resampling tidak pernah membantu. Yang kita lihat adalah bahwa pada model linear ini ia setara dengan menggeser ambang."),
        tb("Bahaya oversampling", "Oversampling duplikat menciptakan salinan butir. Bila salinan itu jatuh ke latih dan validasi sekaligus, model diuji pada butir yang pernah dilihatnya."),
        CC(Y2, "Kode membandingkan dua urutan pada hutan acak dengan batas daun satu: oversampling lalu membagi data, dan membagi data lalu oversampling hanya pada bagian latih. F1 pada validasi dan pada set uji sungguhan dirata ratakan pada lima ulangan.", "oversampling_bocor.py"),
        tb("Membaca kebocoran", "Oversampling sebelum membagi memberi F1 validasi sekitar nol koma sembilan sembilan delapan, tetapi F1 pada uji sungguhan hanya sekitar nol koma nol tiga delapan. Membagi dulu memberi F1 validasi sekitar nol koma nol satu sembilan dan uji sekitar nol koma nol dua satu. Angka kedua jauh lebih rendah tetapi jujur, dan sepadan dengan hasil uji."),
        tb("Aturan urutan", "Resampling hanya boleh dilakukan pada data latih setelah pembagian, dan validasi serta uji harus tetap memiliki prevalensi asli. Dalam validasi silang, resampling dilakukan di dalam tiap lipatan, hanya pada bagian latih lipatan itu."),
        tb("Peluang yang bergeser", "Setelah resampling, peluang keluaran model tidak lagi menggambarkan peluang di dunia nyata, karena model belajar pada prevalensi buatan. Bila peluang dipakai untuk keputusan biaya atau untuk ditampilkan, ia harus dikoreksi."),
        CC(Y3, "Kode melatih regresi logistik pada data yang di-undersampling sampai seimbang dari prevalensi dua persen, lalu mengoreksi peluang dengan menukar odds prior latih ke odds prior asli. Peluang rata rata, log loss, dan Brier dibandingkan dengan model tanpa resampling.", "koreksi_prior.py"),
        tb("Membaca koreksi", "Peluang rata rata model undersampling sekitar nol koma dua sembilan satu lima, jauh dari prevalensi sekitar nol koma nol satu sembilan lima. Setelah koreksi, peluang rata rata sekitar nol koma nol satu sembilan enam, hampir sama dengan model tanpa resampling sekitar nol koma nol dua nol satu. Log loss turun dari sekitar nol koma empat tiga dua dua menjadi sekitar nol koma nol tujuh nol lima, dan Brier dari sekitar nol koma satu tiga sembilan delapan menjadi sekitar nol koma nol satu enam enam."),
        tb("Arti koreksi", "Koreksi itu monoton, sehingga urutan butir tidak berubah, yang di kode terkonfirmasi. Dengan demikian koreksi tidak mengubah PR-AUC dan tidak mengubah butir mana yang tertinggi. Ia hanya mengembalikan skala peluang sehingga ambang berdasarkan biaya dapat dipakai."),
        tb("Seberapa seimbang", "Pertanyaan berikutnya adalah seberapa jauh mayoritas dikurangi. Seimbang penuh membuang hampir seluruh data mayoritas dan membuat peringatan palsu melonjak."),
        CC(Y4, "Kode menjalankan undersampling dengan rasio mayoritas lawan minoritas dua puluh, sepuluh, lima, dua, dan satu, serta tanpa undersampling, pada prevalensi dua persen, lalu mencatat presisi, recall, F1, dan PR-AUC pada ambang nol koma lima.", "rasio_undersampling.py"),
        tb("Membaca rasio", "Tanpa undersampling F1 sekitar nol koma satu dua dengan recall sekitar nol koma nol enam enam. Rasio dua puluh memberi F1 sekitar nol koma dua empat lima, rasio sepuluh memberi puncak sekitar nol koma tiga nol lima dengan presisi sekitar nol koma tiga nol sembilan dan recall sekitar nol koma tiga nol satu. Rasio lima memberi sekitar nol koma dua delapan lima, rasio dua sekitar nol koma satu sembilan, dan seimbang penuh sekitar nol koma satu tiga delapan dengan recall sekitar nol koma tujuh sembilan tetapi presisi hanya sekitar nol koma nol tujuh enam."),
        tb("Arti hasilnya", "Rasio memindahkan titik kerja sepanjang kurva presisi dan recall, sedangkan kurvanya sendiri hampir tetap, terlihat dari PR-AUC yang berkisar sekitar nol koma dua empat enam sampai nol koma dua lima. Karena F1 hanya salah satu ringkasan, pilih rasio menurut presisi dan recall yang dibutuhkan, dan bukan menurut F1 saja."),
        tb("Bobot atau resampling", "Bobot kelas lebih sederhana daripada resampling: tidak ada data yang dibuang atau digandakan, dan tidak ada risiko salinan bocor. Pada contoh keduanya memberi hasil hampir sama. Undersampling menghemat waktu latih karena datanya mengecil, sedangkan oversampling dan SMOTE membuat data membengkak. Mulailah dengan bobot kelas, lalu gunakan resampling bila waktu latih menjadi kendala."),
        tb("Hati hati dengan SMOTE", "SMOTE membuat butir sintetis di antara dua butir minoritas, dan itu masuk akal bila ruang di antaranya memang berisi kelas minoritas. Pada fitur kategorikal, fitur dengan hubungan rumit, atau kelas minoritas yang terdiri dari beberapa gugus terpisah, butir sintetis bisa jatuh di daerah yang bukan minoritas dan menambah noise. Periksa hasilnya pada validasi sebelum memakainya."),
        tb("Urutan kerja yang disarankan", "Mulai dari baseline tanpa penyeimbangan dan pilih ambang di validasi. Lalu coba bobot kelas. Hanya bila hasilnya kurang, coba undersampling atau SMOTE di dalam validasi silang. Ukur selalu pada validasi dengan prevalensi asli memakai PR-AUC dan titik kerja yang dibutuhkan, bukan hanya akurasi."),
        tb("Pelaporan hasil", "Saat melaporkan hasil model yang dilatih dengan resampling, tuliskan rasio yang dipakai, apakah peluang sudah dikoreksi, dan prevalensi set evaluasi. Pembaca yang tidak tahu bahwa model dilatih pada data seimbang mungkin menafsirkan peluang keluarannya sebagai peluang nyata dan membuat keputusan biaya yang salah."),
        tb("Batas contoh", "Contoh ini terbatas. Modelnya regresi logistik pada data linear, SMOTE yang dipakai versi sederhana buatan sendiri, dan pengulangan hanya lima kali. Model lain seperti pohon dapat bereaksi lain terhadap resampling."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melakukan oversampling sebelum membagi data; memakai peluang hasil resampling sebagai peluang sebenarnya; menganggap seimbang penuh selalu terbaik; dan menyimpulkan bahwa resampling menambah informasi."),
        tb("Ringkasan pelajaran", "Bobot kelas dan resampling pada model sederhana terutama menggeser ambang. Resampling hanya pada data latih setelah membagi. Koreksi prior mengembalikan skala peluang. Rasio mayoritas lawan minoritas dipilih menurut presisi dan recall yang dibutuhkan."),
        E("H3-04-2-ex1", "mudah", "Tulis fungsi `bobot_kelas(y)` yang mengembalikan kamus label ke bobot `n / (k * jumlah_label)` dibulatkan tiga desimal, dengan `n` jumlah butir dan `k` jumlah label berbeda. Daftar kosong menghasilkan kamus kosong.", ST("bobot_kelas", "y"), PX("""
assert bobot_kelas([0, 0, 0, 1]) == {0: 0.667, 1: 2.0}
assert bobot_kelas([]) == {}
assert bobot_kelas([1, 1]) == {1: 1.0}
"""), "Hitung jumlah tiap label dengan count.", X(B1)),
        E("H3-04-2-ex2", "sedang", "Tulis fungsi `undersample(y, rasio, benih)` yang mempertahankan semua butir kelas minoritas, yaitu kelas yang lebih jarang dengan kelas `1` bila seri, dan memilih acak `round(rasio * jumlah_minoritas)` indeks mayoritas dengan `random.Random(benih).sample`, paling banyak seluruh mayoritas. Kembalikan indeks terurut. Impor `random` di dalam fungsi.", ST("undersample", "y, rasio, benih"), PX("""
r = undersample([0] * 8 + [1] * 2, 1, 5)
assert len(r) == 4 and 8 in r and 9 in r and r == sorted(r)
assert undersample([0] * 8 + [1] * 2, 1, 5) == r
assert undersample([0] * 8 + [1] * 2, 10, 1) == list(range(10))
assert len(undersample([0] * 8 + [1] * 2, 3, 2)) == 8
"""), "Pisahkan indeks minoritas dan mayoritas lebih dulu.", X(B2)),
        E("H3-04-2-ex3", "sedang", "Tulis fungsi `koreksi_prior(p, pi_latih, pi_asli)` yang mengalikan odds `p / (1 - p)` dengan `(pi_asli / (1 - pi_asli)) / (pi_latih / (1 - pi_latih))` lalu mengembalikan peluang hasilnya dibulatkan empat desimal. Untuk `p` sekurangnya satu kembalikan `1.0` dan untuk `p` paling banyak nol kembalikan `0.0`.", ST("koreksi_prior", "p, pi_latih, pi_asli"), PX("""
assert koreksi_prior(0.5, 0.5, 0.02) == 0.02
assert koreksi_prior(0.9, 0.5, 0.1) == 0.5
assert koreksi_prior(0.5, 0.2, 0.2) == 0.5
assert koreksi_prior(1, 0.5, 0.1) == 1.0
"""), "Ubah ke odds lalu kembali ke peluang.", X(B3)),
        E("H3-04-2-ex4", "menantang", "Tulis fungsi `oversample_acak(y, benih)` yang mengembalikan `list(range(len(y)))` ditambah indeks minoritas acak sebanyak selisih jumlah kedua kelas, diambil satu per satu dengan `random.Random(benih).choice`. Kelas minoritas adalah yang lebih jarang, dengan kelas `1` bila seri. Impor `random` di dalam fungsi.", ST("oversample_acak", "y, benih"), PX("""
b = oversample_acak([0] * 6 + [1] * 2, 3)
assert len(b) == 12
assert b[:8] == list(range(8))
assert all(i >= 6 for i in b[8:])
assert oversample_acak([0] * 6 + [1] * 2, 3) == b
assert oversample_acak([0, 1], 1) == [0, 1]
"""), "Selisih bisa nol.", X(B4)),
    ],
    [
        M("Melakukan oversampling sebelum membagi data.", "Bagi dulu, lalu resampling hanya pada data latih."),
        M("Memakai peluang hasil resampling sebagai peluang sebenarnya.", "Koreksi dengan odds prior asli dan latih."),
        M("Menganggap seimbang penuh selalu terbaik.", "Pilih rasio dari kurva presisi dan recall."),
    ],
    [
        Q("Apa yang berubah pada PR-AUC antar strategi penyeimbangan pada contoh?", ["Hampir tidak berubah", "Naik tajam", "Turun tajam", "Menjadi nol"], 0, "PR-AUC sekitar nol koma dua empat tujuh sampai nol koma dua empat delapan pada kelimanya.", hint="Urutan skor."),
        Q("Mengapa oversampling sebelum membagi data menipu?", ["Salinan butir yang sama muncul di latih dan validasi", "Data berkurang", "Kelas berubah", "Fitur hilang"], 0, "F1 validasi sekitar nol koma sembilan sembilan delapan, tetapi uji sungguhan hanya sekitar nol koma nol tiga delapan.", hint="Salinan."),
        Q("Apa fungsi koreksi prior?", ["Mengembalikan skala peluang ke prevalensi asli", "Menambah fitur", "Menaikkan PR-AUC", "Mengubah urutan butir"], 0, "Peluang rata rata kembali dari sekitar nol koma dua sembilan ke sekitar nol koma nol dua.", hint="Skala."),
        Q("Pada contoh, rasio mana yang memberi F1 tertinggi?", ["Sepuluh mayoritas per satu minoritas", "Seimbang penuh", "Tanpa undersampling", "Dua puluh"], 0, "F1 sekitar nol koma tiga nol lima pada rasio sepuluh.", hint="Puncak."),
        Q("Di mana resampling dilakukan dalam validasi silang?", ["Di dalam tiap lipatan, hanya pada bagian latih", "Sebelum membagi lipatan", "Pada data uji", "Pada seluruh data"], 0, "Resampling sebelum pembagian membocorkan salinan ke bagian validasi.", hint="Urutan."),
    ],
    [
        "Pada model sederhana penyeimbangan terutama menggeser ambang.",
        "Resampling hanya pada data latih setelah pembagian.",
        "Koreksi prior mengembalikan skala peluang tanpa mengubah urutan.",
        "Rasio resampling dipilih menurut presisi dan recall yang dibutuhkan.",
    ],
    [],
)

l3 = lesson(
    "H3-04-3",
    "Biaya salah, stratifikasi, dan evaluasi per segmen",
    35,
    [
        "Memilih ambang dari biaya salah positif dan salah negatif",
        "Menunjukkan bahwa bobot kelas menggeser ambang tanpa menaikkan F1 terbaik",
        "Menunjukkan manfaat pembagian bertingkat pada kelas langka",
        "Mengevaluasi satu model pada segmen dengan prevalensi berbeda"
    ],
    [
        tb("Dari metrik ke biaya", "Metrik seperti F1 memperlakukan salah positif dan salah negatif sama berat. Di dunia nyata keduanya jarang sama. Melewatkan transaksi penipuan bisa jauh lebih mahal daripada menandai transaksi sah. Bila biaya diketahui, ambang dapat dipilih langsung dari biaya."),
        tb("Ambang optimal", "Bila peluang model terkalibrasi, tandai butir sebagai positif ketika peluangnya melebihi biaya salah positif dibagi jumlah biaya salah positif dan biaya salah negatif. Bila salah negatif lima puluh kali lebih mahal, ambangnya hanya sekitar dua persen. Syarat pentingnya adalah peluang yang terkalibrasi, itu sebabnya pelajaran sebelumnya membahas koreksi prior."),
        CC(Z1, "Kode melatih regresi logistik pada data prevalensi dua persen dengan biaya salah positif satu dan salah negatif lima puluh. Ambang nol koma lima, ambang terbaik untuk F1 di validasi, ambang terbaik untuk biaya di validasi, dan ambang teori dibandingkan menurut biaya rata rata per butir pada data uji dua ratus ribu butir.", "ambang_biaya.py"),
        tb("Membaca biaya", "Ambang teori sekitar nol koma nol satu sembilan enam. Pada ambang nol koma lima biaya rata rata sekitar nol koma sembilan lima tiga. Ambang terbaik untuk F1 di validasi, sekitar nol koma satu enam, memberi sekitar nol koma tujuh satu tiga dua. Ambang terbaik untuk biaya di validasi, sekitar nol koma nol dua lima, memberi sekitar nol koma empat nol delapan lima, dan ambang teori sekitar nol koma empat nol satu sembilan."),
        tb("Pembanding tanpa model", "Bila model tidak pernah menandai apa pun, biaya rata rata sekitar satu koma nol satu sembilan dua. Ambang nol koma lima, dengan biaya sekitar nol koma sembilan lima tiga, hanya sedikit lebih baik daripada tidak memakai model, sedangkan ambang berbasis biaya menurunkannya hingga kurang dari separuh biaya pada ambang nol koma lima. Model yang sama dapat tampak tidak berguna atau sangat berguna tergantung ambangnya."),
        tb("Bobot kelas dan ambang", "Bobot kelas juga bisa dipakai untuk mencerminkan biaya, tetapi efeknya pada model sederhana mirip dengan menggeser ambang."),
        CC(Z3, "Kode melatih regresi logistik dengan bobot positif satu, lima, dua puluh, lima puluh, dan seratus pada prevalensi dua persen, lalu mencatat presisi, recall, dan F1 pada ambang nol koma lima serta F1 terbaik atas semua ambang.", "bobot_dan_ambang.py"),
        tb("Membaca bobot", "Pada ambang nol koma lima, bobot satu memberi presisi sekitar nol koma enam empat delapan dan recall sekitar nol koma nol enam empat. Bobot lima memberi sekitar nol koma tiga satu dua dan nol koma tiga nol satu dengan F1 sekitar nol koma tiga nol enam. Bobot lima puluh memberi presisi sekitar nol koma nol tujuh empat dan recall sekitar nol koma tujuh sembilan enam. Bobot seratus memberi recall sekitar nol koma delapan delapan tiga dan presisi sekitar nol koma nol lima satu."),
        tb("Yang tidak berubah", "F1 terbaik atas semua ambang sekitar nol koma tiga nol enam sampai nol koma tiga nol tujuh pada semua bobot. Bobot hanya memilih titik di kurva yang sama. Karena itu, bila ambang dapat dipilih bebas, bobot kelas tidak perlu disetel rumit. Bobot tetap berguna bila keputusan harus dibuat pada ambang tetap."),
        tb("Membagi data bertingkat", "Pada kelas langka, pembagian acak biasa dapat menghasilkan lipatan dengan positif terlalu sedikit atau tidak ada sama sekali. Pembagian bertingkat membagi tiap kelas secara terpisah sehingga tiap lipatan memiliki proporsi kelas yang hampir sama."),
        CC(Z2, "Kode membagi seribu butir menjadi lima lipatan dengan pembagian acak biasa dan bertingkat pada tiga prevalensi, dua ratus kali, dan mencatat simpangan baku jumlah positif per lipatan serta lipatan tanpa positif.", "pembagian_bertingkat.py"),
        tb("Membaca lipatan", "Pada prevalensi sepuluh persen, tiap lipatan rata rata berisi dua puluh positif dan simpangan baku acak biasa sekitar tiga koma empat enam dibanding sekitar nol koma tiga lima pada pembagian bertingkat. Pada dua persen, rata rata empat positif dengan simpangan baku sekitar satu koma enam lima lawan nol koma tiga lima, dan tujuh belas lipatan acak biasa tidak berisi positif. Pada setengah persen, rata rata satu positif dengan simpangan baku sekitar nol koma sembilan enam lawan nol koma tiga nol, dan seratus empat lipatan acak biasa tidak berisi positif pada ulangan yang dipakai."),
        tb("Catatan simulasi", "Pada prevalensi setengah persen, ulangan yang menghasilkan kurang dari lima positif dilewati, sehingga angka lipatan kosong di atas adalah batas bawah dari yang akan terjadi. Lipatan tanpa positif membuat recall tak terdefinisi dan merusak rata rata antar lipatan."),
        tb("Satu model, banyak segmen", "Model biasanya melayani kelompok pengguna dengan prevalensi berbeda, misalnya kategori produk atau wilayah. Satu ambang global dapat bekerja baik pada satu segmen dan buruk pada segmen lain."),
        CC(Z4, "Kode memakai satu model dengan TPR nol koma delapan dan FPR nol koma nol dua pada dua segmen. Segmen A memiliki prevalensi lima persen dan tiga puluh persen lalu lintas, segmen B memiliki setengah persen dan tujuh puluh persen. Presisi dihitung dari rumus dan simulasi dua juta butir.", "segmen_prevalensi.py"),
        tb("Membaca segmen", "Presisi segmen A sekitar nol koma enam tujuh delapan menurut rumus dan sekitar nol koma enam delapan menurut simulasi. Presisi segmen B hanya sekitar nol koma satu enam tujuh pada keduanya. Walau segmen B memiliki tujuh puluh persen lalu lintas, ia menghasilkan sekitar empat puluh sembilan persen peringatan, dan dari peringatan itu sekitar lima dari enam salah."),
        tb("Tindakan per segmen", "Laporkan presisi dan recall per segmen utama, bukan hanya rata rata global. Pertimbangkan ambang per segmen atau model terpisah bila segmen berbeda jauh. Pada contoh, menurunkan peringatan segmen B dengan ambang yang lebih ketat akan menaikkan presisinya, dengan konsekuensi menurunnya recall di segmen itu."),
        tb("Menaksir biaya", "Biaya salah jarang diketahui tepat. Taksir dari data keuangan atau operasional, misalnya rata rata kerugian satu kasus yang lolos dan biaya peninjauan satu peringatan. Karena taksirannya kasar, hitung ambang untuk beberapa rasio biaya yang masuk akal dan lihat seberapa sensitif keputusan. Bila ambang berubah sedikit saat rasio berubah banyak, taksiran kasar sudah cukup."),
        tb("Kapasitas peninjauan", "Sering kali kendala sebenarnya adalah kapasitas, misalnya tim hanya mampu meninjau seratus kasus per hari. Dalam kasus itu ambang dipilih agar jumlah peringatan sesuai kapasitas, dan kualitas model dinilai dari berapa kasus nyata yang berada di antara seratus teratas. Metrik ini sering lebih bermakna bagi pemangku kepentingan daripada F1."),
        tb("Memantau setelah dipasang", "Setelah model berjalan, prevalensi dapat berubah. Bila prevalensi turun, presisi ikut turun walau model tidak berubah, seperti terlihat pada rumus Bayes. Pantau prevalensi dan jumlah peringatan secara berkala, dan hitung ulang ambang bila kondisinya bergeser jauh."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, biaya dan segmen dipilih untuk tujuan ilustrasi, dan ambang dari validasi bergantung pada peluang yang cukup terkalibrasi. Pada praktik, biaya sering hanya dapat ditaksir kasar."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai ambang nol koma lima tanpa memperhatikan biaya; memakai F1 padahal biaya kedua jenis salah berbeda jauh; membagi acak biasa pada kelas langka; dan melaporkan hanya rata rata global."),
        tb("Ringkasan pelajaran", "Ambang optimal berasal dari biaya salah dan peluang terkalibrasi. Bobot kelas menggeser titik kerja pada kurva yang sama. Pembagian bertingkat menjaga positif tiap lipatan. Evaluasi per segmen menunjukkan perbedaan presisi yang tertutup rata rata."),
        E("H3-04-3-ex1", "mudah", "Tulis fungsi `ambang_biaya(c_fp, c_fn)` yang mengembalikan `c_fp / (c_fp + c_fn)` dibulatkan empat desimal, dan `None` bila jumlahnya nol.", ST("ambang_biaya", "c_fp, c_fn"), PX("""
assert ambang_biaya(1, 50) == 0.0196
assert ambang_biaya(1, 1) == 0.5
assert ambang_biaya(0, 5) == 0.0
assert ambang_biaya(0, 0) is None
"""), "Periksa jumlah biaya sebelum membagi.", X(C1)),
        E("H3-04-3-ex2", "sedang", "Tulis fungsi `biaya_total(y, pred, c_fp, c_fn)` yang mengembalikan jumlah salah positif kali `c_fp` ditambah salah negatif kali `c_fn`.", ST("biaya_total", "y, pred, c_fp, c_fn"), PX("""
assert biaya_total([1, 0, 1, 0], [0, 1, 1, 0], 1, 50) == 51
assert biaya_total([], [], 1, 5) == 0
assert biaya_total([1, 1], [0, 0], 2, 3) == 6
"""), "Hitung dua jenis salah secara terpisah.", X(C2)),
        E("H3-04-3-ex3", "sedang", "Tulis fungsi `lipatan_stratifikasi(y, k)` yang memberi nomor lipatan tiap butir. Untuk tiap label, butir ke nol diberi lipatan nol, butir ke satu lipatan satu, dan seterusnya bergilir sampai `k - 1` lalu kembali ke nol, dihitung terpisah per label menurut urutan kemunculan.", ST("lipatan_stratifikasi", "y, k"), PX("""
assert lipatan_stratifikasi([0, 0, 1, 1, 0, 1], 2) == [0, 1, 0, 1, 0, 0]
assert lipatan_stratifikasi([], 3) == []
assert lipatan_stratifikasi([1, 1, 1], 2) == [0, 1, 0]
"""), "Simpan penghitung per label dalam kamus.", X(C3)),
        E("H3-04-3-ex4", "menantang", "Tulis fungsi `ambang_f1(prob, y)` yang mencoba tiap nilai berbeda di `prob` sebagai ambang dengan aturan prediksi `p >= t`, menghitung F1 kelas satu sebagai `2 * tp / (2 * tp + fp + fn)`, dan mengembalikan pasangan `(ambang, f1)` dengan F1 dibulatkan tiga desimal. Bila F1 sama, pilih ambang terkecil. Daftar kosong menghasilkan `None`.", ST("ambang_f1", "prob, y"), PX("""
assert ambang_f1([0.9, 0.8, 0.3, 0.2], [1, 1, 0, 0]) == (0.8, 1.0)
assert ambang_f1([], []) is None
assert ambang_f1([0.5, 0.5], [0, 1]) == (0.5, 0.667)
assert ambang_f1([0.9, 0.4, 0.6], [1, 0, 1]) == (0.6, 1.0)
"""), "Urutkan nilai unik dan hanya perbarui bila F1 lebih besar.", X(C4)),
    ],
    [
        M("Memakai ambang nol koma lima tanpa memperhatikan biaya.", "Hitung ambang dari biaya salah dan peluang terkalibrasi."),
        M("Membagi acak biasa pada kelas langka.", "Pakai pembagian bertingkat agar tiap lipatan berisi positif."),
        M("Melaporkan hanya rata rata global.", "Laporkan presisi dan recall per segmen utama."),
    ],
    [
        Q("Berapa ambang teori bila salah negatif lima puluh kali lebih mahal dari salah positif?", ["Sekitar dua persen", "Sekitar lima puluh persen", "Sekitar sembilan puluh persen", "Sekitar sepuluh persen"], 0, "Satu dibagi lima puluh satu sekitar nol koma nol satu sembilan enam.", hint="Rumus biaya."),
        Q("Apa efek bobot kelas pada F1 terbaik atas semua ambang di contoh?", ["Hampir tidak ada", "Naik tajam", "Turun tajam", "Menjadi nol"], 0, "F1 terbaik sekitar nol koma tiga nol enam sampai nol koma tiga nol tujuh untuk semua bobot.", hint="Kurva yang sama."),
        Q("Mengapa pembagian bertingkat penting pada prevalensi dua persen?", ["Pembagian acak biasa dapat menghasilkan lipatan tanpa positif", "Data bertambah", "Fitur berubah", "Model lebih cepat"], 0, "Tujuh belas lipatan acak biasa tidak berisi positif pada contoh.", hint="Lipatan kosong."),
        Q("Mengapa segmen B menghasilkan banyak peringatan palsu?", ["Prevalensinya sangat rendah walau lalu lintasnya besar", "Modelnya berbeda", "TPR nol", "FPR nol"], 0, "Presisi segmen B hanya sekitar nol koma satu enam tujuh.", hint="Bayes."),
        Q("Syarat apa agar ambang dari biaya bekerja dengan baik?", ["Peluang model terkalibrasi", "Data seimbang", "Model linear", "Fitur sedikit"], 0, "Ambang biaya membandingkan peluang dengan rasio biaya, sehingga peluang harus mencerminkan keadaan nyata.", hint="Kalibrasi."),
    ],
    [
        "Ambang optimal berasal dari rasio biaya salah dan peluang terkalibrasi.",
        "Bobot kelas menggeser titik kerja pada kurva yang sama.",
        "Pembagian bertingkat menjaga positif di tiap lipatan.",
        "Evaluasi per segmen menunjukkan presisi yang tertutup rata rata.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 4, "Class imbalance", 105, [
    "Mengevaluasi model pada kelas timpang dengan metrik dan ambang yang tepat",
    "Menggunakan bobot kelas dan resampling tanpa kebocoran dan mengoreksi peluang",
    "Memilih ambang dari biaya dan membagi serta mengevaluasi data per segmen"
], [l1, l2, l3], video, REF)
