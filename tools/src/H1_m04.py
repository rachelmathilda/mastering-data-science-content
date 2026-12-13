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

X1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nXtr, ytr = buat(1)\nXte, yte = buat(2)\nm = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\np = m.predict_proba(Xte)[:, 1]\nnilai_tp, biaya_fp, biaya_fn = 50000, 8000, 20000\nprint("porsi positif", round(float(yte.mean()), 3), "nilai tangkap", nilai_tp, "biaya salah tindak", biaya_fp, "biaya terlewat", biaya_fn)\nakurasi = {}\nuntung = {}\nfor t in np.round(np.arange(0.05, 0.96, 0.05), 2):\n    akurasi[t] = float(((p >= t).astype(int) == yte).mean())\n    untung[t] = laba(p, yte, t, nilai_tp, biaya_fp, biaya_fn)\nta = max(akurasi, key=akurasi.get)\ntl = max(untung, key=untung.get)\nprint("ambang akurasi terbaik", ta, "akurasi", round(akurasi[ta], 4), "laba", round(untung[ta] / 1e6, 2), "juta")\nprint("ambang laba terbaik", tl, "akurasi", round(akurasi[tl], 4), "laba", round(untung[tl] / 1e6, 2), "juta")\nprint("laba tanpa model, tidak menindak apa pun", round(-float(yte.sum()) * biaya_fn / 1e6, 2), "juta")\n'
X2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nXtr, ytr = buat(1)\nXte, yte = buat(2)\nmodel = [("regresi logistik", LogisticRegression(max_iter=1000)), ("pohon kedalaman tiga", DecisionTreeClassifier(max_depth=3, random_state=0)), ("boosting", GradientBoostingClassifier(random_state=0))]\nk = len(yte) // 20\nnilai_tp, biaya_fp = 50000, 8000\nprint("porsi positif", round(float(yte.mean()), 3), "kapasitas lima persen")\nfor nama, mm in model:\n    mm.fit(Xtr, ytr)\n    p = mm.predict_proba(Xte)[:, 1]\n    top = np.argsort(-p)[:k]\n    pr = float(yte[top].mean())\n    lift = pr / float(yte.mean())\n    laba_k = (yte[top].sum() * nilai_tp - (k - yte[top].sum()) * biaya_fp) / 1e6\n    print(nama, "AUC", round(float(roc_auc_score(yte, p)), 4), "AP", round(float(average_precision_score(yte, p)), 4), "presisi di lima persen", round(pr, 3), "lift", round(lift, 2), "laba di kapasitas", round(float(laba_k), 2), "juta")\n'
X3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nXtr, ytr = buat(1)\nXte, yte = buat(2)\nm = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nlogit = np.log(m.predict_proba(Xte)[:, 1] / (1 - m.predict_proba(Xte)[:, 1]))\nnilai_tp, biaya_fp, biaya_fn = 50000, 8000, 20000\nprint("skor boosting dirusak dengan kebisingan, laba pada ambang impas")\nfor s in (0.0, 0.5, 1.0, 2.0, 4.0):\n    a, l = [], []\n    for j in range(5):\n        r = np.random.default_rng(50 + j)\n        p = sig(logit + r.normal(0, s, len(logit)))\n        a.append(roc_auc_score(yte, p))\n        t = biaya_fp / (nilai_tp + biaya_fp + biaya_fn)\n        l.append(laba(p, yte, t, nilai_tp, biaya_fp, biaya_fn))\n    print("kebisingan", s, "AUC", round(float(np.mean(a)), 4), "laba", round(float(np.mean(l)) / 1e6, 2), "juta")\n'
X4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nXtr, ytr = buat(1)\nXte, yte = buat(2, 4000)\npa = LogisticRegression(max_iter=1000).fit(Xtr, ytr).predict_proba(Xte)[:, 1]\npb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr).predict_proba(Xte)[:, 1]\nnilai_tp, biaya_fp, biaya_fn = 50000, 8000, 20000\nt = biaya_fp / (nilai_tp + biaya_fp + biaya_fn)\ndef lb(p, y):\n    return laba(p, y, t, nilai_tp, biaya_fp, biaya_fn) / len(y)\nn = len(yte)\nsel = lb(pb, yte) - lb(pa, yte)\nr = np.random.default_rng(9)\nbs = []\nfor _ in range(400):\n    i = r.integers(0, n, n)\n    bs.append(lb(pb[i], yte[i]) - lb(pa[i], yte[i]))\nlo, hi = np.quantile(bs, [0.025, 0.975])\nprint("empat ribu contoh uji, laba per tiket pada ambang impas", round(float(t), 3))\nprint("laba per tiket logistik", round(lb(pa, yte)), "boosting", round(lb(pb, yte)))\nprint("selisih boosting dikurangi logistik", round(float(sel)), "interval bootstrap", round(float(lo)), "sampai", round(float(hi)))\nprint("selisih AUC", round(float(roc_auc_score(yte, pb) - roc_auc_score(yte, pa)), 4))\n'
Y1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nfrom scipy.stats import norm\ndef n_per_grup(p0, p1, alpha=0.05, daya=0.8):\n    za, zb = norm.ppf(1 - alpha / 2), norm.ppf(daya)\n    return math.ceil((za + zb) ** 2 * (p0 * (1 - p0) + p1 * (1 - p1)) / (p1 - p0) ** 2)\nprint("ukuran sampel per kelompok untuk daya delapan puluh persen dan alfa lima persen")\nfor p0, p1 in ((0.05, 0.055), (0.05, 0.06), (0.05, 0.075), (0.2, 0.21)):\n    print("dasar", p0, "efek ke", p1, "n per kelompok", n_per_grup(p0, p1))\nr = np.random.default_rng(3)\nn = 8000\ndasar, baru = 0.05, 0.055\nmenang = 0\nfor _ in range(1000):\n    x1 = r.binomial(n, dasar)\n    x2 = r.binomial(n, baru)\n    p = (x1 + x2) / (2 * n)\n    z = (x2 / n - x1 / n) / math.sqrt(p * (1 - p) * 2 / n)\n    menang += z > 1.96\nprint("delapan ribu per kelompok, efek nyata nol koma lima poin, porsi uji yang terdeteksi", menang / 1000)\n'
Y2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nr = np.random.default_rng(5)\nn = 20000\nsering = 0\nakhir = 0\nfor _ in range(500):\n    a = r.random(n) < 0.05\n    b = r.random(n) < 0.05\n    sig_ = False\n    for j in range(1, 21):\n        m = n * j // 20\n        x1, x2 = a[:m].sum(), b[:m].sum()\n        p = (x1 + x2) / (2 * m)\n        se = math.sqrt(p * (1 - p) * 2 / m)\n        z = (x2 / m - x1 / m) / se\n        if abs(z) > 1.96:\n            sig_ = True\n        if j == 20:\n            akhir += abs(z) > 1.96\n    sering += sig_\nprint("lima ratus uji A lawan A tanpa efek nyata, dua puluh kali mengintip")\nprint("porsi yang pernah tampak signifikan", sering / 500, "porsi signifikan hanya di akhir", akhir / 500)\n'
Y3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nr = np.random.default_rng(7)\nn = 5000\nhasil = []\nfor ulang in range(200):\n    pos = 0\n    for k in range(20):\n        a = r.normal(0, 1, n)\n        b = r.normal(0, 1, n)\n        t = (b.mean() - a.mean()) / math.sqrt(2 / n)\n        pos += abs(t) > 1.96\n    hasil.append(pos)\nhasil = np.array(hasil)\nprint("dua ratus percobaan tanpa efek, dua puluh metrik tiap percobaan")\nprint("rata rata metrik signifikan per percobaan", round(float(hasil.mean()), 2), "porsi percobaan dengan minimal satu signifikan", round(float((hasil >= 1).mean()), 3))\nprint("teori satu dikurang 0.95 pangkat dua puluh", round(1 - 0.95 ** 20, 3))\nbon = 0\nfor ulang in range(200):\n    pos = 0\n    for k in range(20):\n        a = r.normal(0, 1, n)\n        b = r.normal(0, 1, n)\n        t = (b.mean() - a.mean()) / math.sqrt(2 / n)\n        pos += abs(t) > 3.023\n    bon += pos >= 1\nprint("dengan koreksi Bonferroni porsi percobaan dengan minimal satu signifikan", bon / 200)\n'
Y4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nr = np.random.default_rng(11)\nn = 6000\nprint("efek fitur baru menurun menurut minggu karena keterbaruan, dasar konversi lima persen")\nefek = [0.020, 0.012, 0.006, 0.003, 0.002, 0.002, 0.001, 0.001]\nrows = []\nfor w, e in enumerate(efek, 1):\n    a = r.random(n) < 0.05\n    b = r.random(n) < 0.05 + e\n    rows.append((w, a.mean(), b.mean()))\n    print("minggu", w, "selisih terukur", round(float(b.mean() - a.mean()), 4), "efek sebenarnya", e)\nprint("rata rata selisih dua minggu pertama", round(float(np.mean([x[2] - x[1] for x in rows[:2]])), 4))\nprint("rata rata selisih empat minggu terakhir", round(float(np.mean([x[2] - x[1] for x in rows[4:]])), 4))\n'
Z1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nXtr, ytr = buat(1)\nXte, yte = buat(2)\nm = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\nz = m.decision_function(Xte)\ndef ece(p, y, b=10):\n    e = 0.0\n    idx = np.minimum((p * b).astype(int), b - 1)\n    for k in range(b):\n        mk = idx == k\n        if mk.any():\n            e += mk.mean() * abs(p[mk].mean() - y[mk].mean())\n    return e\nnilai_tp, biaya_fp, biaya_fn = 50000, 8000, 20000\nt = biaya_fp / (nilai_tp + biaya_fp + biaya_fn)\nprint("regresi logistik dengan logit dikalikan faktor, ambang impas", round(float(t), 3))\nfor s in (1.0, 1.5, 2.5):\n    p = sig(s * z)\n    print("faktor", s, "Brier", round(float(brier_score_loss(yte, p)), 4), "ECE", round(float(ece(p, yte)), 4), "AUC", round(float(roc_auc_score(yte, p)), 4), "laba", round(laba(p, yte, t, nilai_tp, biaya_fp, biaya_fn) / 1e6, 2), "juta")\n'
Z2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nr = np.random.default_rng(13)\nn = 12000\nseg = r.random(n) < 0.8\nX = r.normal(0, 1, (n, 3))\nkoef = np.where(seg[:, None], np.array([1.5, 0.3, 0.0]), np.array([0.2, 0.3, 1.2]))\ny = (r.random(n) < sig(-1.0 + (X * koef).sum(1))).astype(int)\nidx = np.arange(n) < 8000\nm = LogisticRegression(max_iter=1000).fit(X[idx], y[idx])\np = m.predict_proba(X[~idx])[:, 1]\nyt, st = y[~idx], seg[~idx]\nprint("segmen besar delapan puluh persen dan segmen kecil dua puluh persen dengan hubungan berbeda")\nprint("AUC keseluruhan", round(float(roc_auc_score(yt, p)), 4))\nprint("AUC segmen besar", round(float(roc_auc_score(yt[st], p[st])), 4), "AUC segmen kecil", round(float(roc_auc_score(yt[~st], p[~st])), 4))\nprint("porsi positif segmen besar", round(float(yt[st].mean()), 3), "segmen kecil", round(float(yt[~st].mean()), 3))\n'
Z3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\n\ndef laba(p, y, t, nilai_tp, biaya_fp, biaya_fn):\n    tp = ((p >= t) & (y == 1)).sum()\n    fp = ((p >= t) & (y == 0)).sum()\n    fn = ((p < t) & (y == 1)).sum()\n    return float(tp * nilai_tp - fp * biaya_fp - fn * biaya_fn)\n\nawal = {"pengguna": 100000, "konversi": 0.040, "nilai_pesanan": 150000}\nakhir = {"pengguna": 112000, "konversi": 0.038, "nilai_pesanan": 158000}\npendapatan = lambda d: d["pengguna"] * d["konversi"] * d["nilai_pesanan"]\nr0, r1 = pendapatan(awal), pendapatan(akhir)\nprint("pendapatan awal", round(r0 / 1e6), "juta akhir", round(r1 / 1e6), "juta perubahan", round((r1 - r0) / 1e6), "juta", round((r1 / r0 - 1) * 100, 2), "persen")\ntotal = math.log(r1 / r0)\nfor k in awal:\n    c = math.log(akhir[k] / awal[k])\n    print(k, "perubahan relatif", round((akhir[k] / awal[k] - 1) * 100, 2), "persen", "porsi kontribusi log", round(c / total, 3))\n'
Z4 = '\ndef keputusan(ci, pagar_ok):\n    if not all(pagar_ok):\n        return "tahan"\n    if ci[0] > 0:\n        return "rilis"\n    if ci[1] < 0:\n        return "tolak"\n    return "uji lagi"\nKASUS = [\n    ("interval positif dan pagar aman", (120.0, 480.0), [True, True]),\n    ("interval positif tetapi latensi melanggar", (120.0, 480.0), [True, False]),\n    ("interval melintasi nol", (-50.0, 300.0), [True, True]),\n    ("interval negatif", (-400.0, -30.0), [True, True]),\n]\nfor nama, ci, pagar in KASUS:\n    print(nama, "keputusan", keputusan(ci, pagar))\n'

A1 = """
def laba_ambang(p, y, t, nilai_tp, biaya_fp, biaya_fn):
    total = 0.0
    for a, b in zip(p, y):
        if a >= t:
            total += nilai_tp if b == 1 else -biaya_fp
        elif b == 1:
            total -= biaya_fn
    return round(total, 2)
"""
A2 = """
def ambang_terbaik(p, y, nilai_tp, biaya_fp, biaya_fn):
    def laba(t):
        total = 0.0
        for a, b in zip(p, y):
            if a >= t:
                total += nilai_tp if b == 1 else -biaya_fp
            elif b == 1:
                total -= biaya_fn
        return total
    if not p:
        return None
    terbaik = None
    nilai = None
    for t in sorted(set(p)):
        v = laba(t)
        if nilai is None or v >= nilai:
            nilai = v
            terbaik = t
    return terbaik
"""
A3 = """
def lift_di_k(skor, y, k):
    dasar = sum(y) / len(y) if y else 0
    k = min(k, len(skor))
    if dasar == 0 or k <= 0:
        return None
    urut = sorted(range(len(skor)), key=lambda i: (-skor[i], i))[:k]
    return round((sum(y[i] for i in urut) / k) / dasar, 3)
"""
A4 = """
def brier(p, y):
    if not p:
        return None
    return round(sum((a - b) ** 2 for a, b in zip(p, y)) / len(p), 3)
"""
B1 = """
def ukuran_sampel(p0, delta, z_alpha=1.96, z_daya=0.84):
    import math
    p1 = p0 + delta
    n = (z_alpha + z_daya) ** 2 * (p0 * (1 - p0) + p1 * (1 - p1)) / delta ** 2
    return math.ceil(n)
"""
B2 = """
def z_dua_proporsi(x1, n1, x2, n2):
    import math
    if n1 == 0 or n2 == 0:
        return None
    p = (x1 + x2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    if se == 0:
        return None
    return round((x2 / n2 - x1 / n1) / se, 3)
"""
B3 = """
def ci_selisih(x1, n1, x2, n2):
    import math
    p1, p2 = x1 / n1, x2 / n2
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    d = p2 - p1
    return (round(d - 1.96 * se, 4), round(d + 1.96 * se, 4))
"""
B4 = """
def peluang_salah_positif(k_metrik, alpha):
    return round(1 - (1 - alpha) ** k_metrik, 3)
"""
C1 = """
def ece(p, y, bins):
    n = len(p)
    if n == 0:
        return None
    total = 0.0
    for k in range(bins):
        idx = [i for i, a in enumerate(p) if min(int(a * bins), bins - 1) == k]
        if idx:
            rp = sum(p[i] for i in idx) / len(idx)
            ry = sum(y[i] for i in idx) / len(idx)
            total += len(idx) / n * abs(rp - ry)
    return round(total, 3)
"""
C2 = """
def kontribusi_log(awal, akhir):
    import math
    total = 1.0
    for k in awal:
        total *= akhir[k] / awal[k]
    t = math.log(total)
    if abs(t) < 1e-12:
        return None
    return {k: round(math.log(akhir[k] / awal[k]) / t, 3) for k in awal}
"""
C3 = """
def akurasi_per_segmen(y, p, seg):
    hasil = {}
    for s in sorted(set(seg)):
        idx = [i for i, g in enumerate(seg) if g == s]
        hasil[s] = round(sum(1 for i in idx if y[i] == p[i]) / len(idx), 3)
    return hasil
"""
C4 = """
def keputusan_rilis(ci, pagar_ok):
    if not all(pagar_ok):
        return "tahan"
    if ci[0] > 0:
        return "rilis"
    if ci[1] < 0:
        return "tolak"
    return "uji lagi"
"""

l1 = lesson(
    "H1-04-1",
    "Dari metrik bisnis ke metrik ML: rantai pengganti dan harganya",
    35,
    [
        "Menerjemahkan nilai tangkap, biaya salah tindak, dan biaya terlewat menjadi laba per ambang",
        "Menunjukkan bahwa ambang akurasi terbaik dan ambang laba terbaik bisa berjauhan",
        "Membandingkan AUC, average precision, dan lift di kapasitas dengan laba nyata",
        "Memberi interval ketidakpastian pada selisih laba antar model"
    ],
    [
        tb("Dua bahasa", "Bisnis berbicara dalam rupiah, pelanggan, dan waktu. Model berbicara dalam akurasi, AUC, dan loss. Tugas penerjemahan antara keduanya jarang mulus, dan kesalahannya mahal karena model dioptimalkan untuk metrik yang dipakai. Pelajaran ini menyusun rantai dari metrik bisnis ke metrik ML dan mengukur seberapa banyak yang hilang di tiap sambungan."),
        tb("Dari kesalahan ke rupiah", "Langkah pertama adalah memberi harga pada empat hasil keputusan. Menangkap kasus positif yang benar bernilai sekian rupiah. Menindak kasus negatif adalah salah tindak yang berbiaya. Melewatkan kasus positif juga berbiaya. Kasus negatif yang dibiarkan tidak berbiaya. Dengan harga itu, setiap ambang menghasilkan laba yang dapat dihitung, dan model dinilai dari laba itu."),
        CC(X1, "Kode melatih regresi logistik pada tiket simulasi, lalu menyapu ambang dari nol koma nol lima sampai nol koma sembilan lima. Untuk tiap ambang, kode menghitung akurasi dan laba dengan nilai tangkap lima puluh ribu rupiah, biaya salah tindak delapan ribu, dan biaya terlewat dua puluh ribu.", "akurasi_atau_laba.py"),
        tb("Membaca dua ambang", "Ambang yang memaksimalkan akurasi adalah nol koma lima dengan akurasi nol koma tujuh tujuh tiga enam, tetapi labanya hanya sekitar sembilan belas juta rupiah. Ambang yang memaksimalkan laba adalah nol koma satu dengan akurasi hanya nol koma lima dua tiga empat, dan labanya sekitar sembilan puluh empat juta rupiah. Tanpa model, yaitu tidak menindak apa pun, hasilnya sekitar minus lima puluh tujuh juta karena semua kasus terlewat dihitung berbiaya."),
        tb("Mengapa berjauhan", "Akurasi menganggap semua kesalahan sama berat. Pada contoh ini, melewatkan kasus positif lebih mahal daripada salah menindak kasus negatif, sehingga laba terbaik terjadi pada ambang rendah yang menindak banyak kasus. Rumus ambang impas, biaya salah tindak dibagi jumlah nilai tangkap, biaya salah tindak, dan biaya terlewat, memberi sekitar nol koma satu, dekat dengan hasil sapuan."),
        tb("Catatan akuntansi", "Angka angka itu bergantung pada cara menghitung. Bila biaya terlewat tidak dihitung, ambang terbaik bergeser dan laba tanpa model menjadi nol. Karena itu, kesepakatan tentang apa yang dihitung sebagai biaya harus tertulis bersama angkanya, dan dibahas dengan pihak keuangan, bukan diputuskan sendiri oleh tim model."),
        tb("Metrik peringkat tidak sama dengan laba", "Pada banyak sistem, kapasitas tindakan terbatas sehingga yang dihitung adalah laba pada k teratas. AUC mengukur kualitas urutan di seluruh daftar, sedangkan yang berdampak pada laba hanya bagian atasnya. Average precision lebih berat ke atas daftar, dan lift di k mengukur langsung seberapa lebih bersih puncak daftar dibanding acak."),
        CC(X2, "Kode melatih tiga model pada data yang sama lalu menghitung AUC, average precision, presisi di lima persen teratas, lift terhadap porsi positif, dan laba bila hanya lima persen tiket yang ditindak dengan nilai tangkap lima puluh ribu dan biaya salah tindak delapan ribu rupiah.", "metrik_peringkat.py"),
        tb("Membaca tiga ukuran", "AUC tiga model adalah nol koma delapan nol nol dua, nol koma tujuh delapan empat delapan, dan nol koma delapan satu dua tiga untuk regresi logistik, pohon kedalaman tiga, dan boosting. Average precision nol koma enam dua dua sembilan, nol koma lima enam tujuh dua, dan nol koma enam empat lima. Lift di lima persen teratas sekitar dua koma delapan empat, dua koma delapan tiga, dan dua koma sembilan delapan, dengan laba di kapasitas sekitar sembilan belas koma tiga, sembilan belas koma dua, dan dua puluh koma empat juta rupiah."),
        tb("Apa yang ditangkap tiap ukuran", "Urutan boosting, regresi logistik, lalu pohon konsisten pada semua ukuran, tetapi jaraknya berbeda. Pohon tertinggal jelas pada average precision, padahal pada laba di kapasitas hampir sama dengan regresi logistik. Artinya, ukuran yang menghitung seluruh daftar tidak selalu menjelaskan selisih di puncak. Untuk kapasitas lima persen, laba di kapasitas lebih dekat ke keputusan."),
        tb("Dari kualitas ke laba", "Pertanyaan praktis: berapa laba yang hilang bila model sedikit lebih buruk. Untuk melihatnya, kita rusak skor boosting dengan kebisingan acak berbagai tingkat, lalu hitung AUC dan laba pada ambang impas."),
        CC(X3, "Kode mengambil logit boosting, menambah kebisingan normal dengan simpangan nol, nol koma lima, satu, dua, dan empat, lalu menghitung AUC dan laba pada ambang impas. Angkanya adalah rata rata lima ulangan kebisingan.", "kualitas_ke_laba.py"),
        tb("Membaca penurunan", "AUC turun dari nol koma delapan satu dua tiga ke nol koma tujuh sembilan empat empat, nol koma tujuh lima lima dua, nol koma enam delapan, dan nol koma enam nol tiga dua. Laba turun dari sekitar sembilan puluh empat juta ke sembilan puluh satu koma delapan, delapan puluh lima koma dua, enam puluh delapan koma tujuh, dan empat puluh enam koma delapan juta. Penurunan AUC sekitar dua poin pertama hanya menghilangkan sekitar dua setengah juta rupiah."),
        tb("Apa artinya bagi prioritas", "Hubungan AUC dengan laba menurun dan tidak linear: selisih kecil di AUC tinggi memberi selisih laba kecil, sedangkan penurunan besar mulai terasa. Dengan hubungan seperti ini, tim bisa menghitung berapa nilai satu poin AUC sebelum mengerjakan perbaikan model, dan membandingkannya dengan perbaikan lain seperti data yang lebih segar. Kurva ini hanya berlaku untuk biaya dan data contoh ini."),
        tb("Ketidakpastian selisih", "Perbandingan dua model pada satu set uji menghasilkan satu angka selisih, padahal set uji hanya sampel. Bootstrap, yaitu mengambil ulang contoh uji dengan pengembalian, memberi gambaran seberapa selisih itu berubah bila sampelnya berbeda."),
        CC(X4, "Kode mengevaluasi regresi logistik dan boosting pada empat ribu contoh uji dengan laba per tiket pada ambang impas, lalu memakai empat ratus ulangan bootstrap untuk membuat interval selisih laba per tiket.", "bootstrap_laba.py"),
        tb("Membaca interval", "Laba per tiket sekitar sembilan ribu seratus tiga puluh empat rupiah untuk regresi logistik dan sembilan ribu empat puluh dua untuk boosting. Selisih boosting dikurangi regresi logistik sekitar minus sembilan puluh dua rupiah dengan interval bootstrap dari sekitar minus dua ratus sembilan puluh satu sampai seratus dua puluh delapan. Selisih AUC nol koma nol nol tujuh delapan berpihak pada boosting."),
        tb("Dua tanda yang berlawanan", "AUC menyebut boosting sedikit lebih baik, sedangkan laba per tiket menyebut sebaliknya, dan interval melintasi nol. Kesimpulan yang jujur: pada empat ribu contoh uji, dua model tidak dapat dibedakan menurut laba. Memilih berdasarkan kesederhanaan, kecepatan, atau kemudahan pemantauan lebih masuk akal daripada memilih berdasarkan selisih yang tidak terbukti."),
        tb("Batas contoh", "Contoh ini terbatas. Data adalah simulasi, nilai dan biaya adalah angka yang saya pilih, bootstrap hanya menangkap ketidakpastian akibat sampel uji dan bukan perubahan data di masa depan, dan hubungan kualitas dengan laba hanya berlaku pada biaya contoh."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai ambang lima puluh persen tanpa menghitung biaya; mengabaikan biaya terlewat; membandingkan model dengan satu angka tanpa interval; dan mengira peringkat AUC sama dengan peringkat laba."),
        tb("Ringkasan pelajaran", "Metrik bisnis diterjemahkan menjadi laba per ambang, ambang terbaik menurut laba bisa jauh dari ambang terbaik menurut akurasi, ukuran peringkat harus dipilih sesuai kapasitas, dan selisih antar model perlu diberi interval sebelum dipercaya."),
        E("H1-04-1-ex1", "mudah", "Tulis fungsi `laba_ambang(p, y, t, nilai_tp, biaya_fp, biaya_fn)`. Kasus dengan `p >= t` ditindak: tambah `nilai_tp` bila `y` satu, kurangi `biaya_fp` bila nol. Kasus dengan `p < t` dan `y` satu dikurangi `biaya_fn`. Kembalikan total dibulatkan dua desimal.", ST("laba_ambang", "p, y, t, nilai_tp, biaya_fp, biaya_fn"), PX("""
assert laba_ambang([0.9, 0.4, 0.2, 0.8], [1, 0, 1, 0], 0.5, 100, 10, 30) == 60.0
assert laba_ambang([], [], 0.5, 1, 1, 1) == 0.0
assert laba_ambang([0.1], [1], 0.5, 100, 10, 30) == -30.0
assert laba_ambang([0.9], [0], 0.5, 100, 10, 30) == -10.0
"""), "Periksa tiap kasus: ditindak atau tidak, lalu positif atau negatif.", X(A1)),
        E("H1-04-1-ex2", "sedang", "Tulis fungsi `ambang_terbaik(p, y, nilai_tp, biaya_fp, biaya_fn)` yang mencoba tiap nilai unik `p` sebagai ambang `p >= t` dan mengembalikan ambang dengan laba terbesar. Bila ada laba sama, pilih ambang lebih besar. Kembalikan `None` bila `p` kosong. Laba dihitung seperti pada latihan sebelumnya.", ST("ambang_terbaik", "p, y, nilai_tp, biaya_fp, biaya_fn"), PX("""
assert ambang_terbaik([0.9, 0.4, 0.2, 0.8], [1, 0, 1, 0], 100, 10, 30) == 0.2
assert ambang_terbaik([], [], 1, 1, 1) is None
assert ambang_terbaik([0.2, 0.8], [0, 1], 100, 10, 30) == 0.8
assert ambang_terbaik([0.5], [0], 1, 1, 1) == 0.5
"""), "Telusuri ambang dari kecil ke besar dan perbarui bila laba lebih besar atau sama.", X(A2)),
        E("H1-04-1-ex3", "sedang", "Tulis fungsi `lift_di_k(skor, y, k)` yang mengembalikan presisi di k teratas dibagi porsi positif keseluruhan, dibulatkan tiga desimal. Skor sama diurutkan menurut indeks kecil. Pakai panjang daftar bila k lebih besar. Kembalikan `None` bila porsi positif nol atau k nol atau kurang.", ST("lift_di_k", "skor, y, k"), PX("""
assert lift_di_k([0.9, 0.8, 0.1, 0.2], [1, 0, 0, 1], 2) == 1.0
assert lift_di_k([0.9], [0], 1) is None
assert lift_di_k([0.9, 0.1], [1, 0], 0) is None
assert lift_di_k([0.9, 0.8], [1, 1], 5) == 1.0
"""), "Hitung porsi positif dasar lebih dulu, lalu presisi di k teratas.", X(A3)),
        E("H1-04-1-ex4", "menantang", "Tulis fungsi `brier(p, y)` yang mengembalikan rata rata kuadrat selisih `p` dan `y` dibulatkan tiga desimal, atau `None` bila kosong.", ST("brier", "p, y"), PX("""
assert brier([0.9, 0.1], [1, 0]) == 0.01
assert brier([], []) is None
assert brier([0.5, 0.5], [1, 0]) == 0.25
assert brier([1.0], [0]) == 1.0
"""), "Jumlahkan kuadrat selisih lalu bagi dengan jumlah kasus.", X(A4)),
    ],
    [
        M("Memakai ambang lima puluh persen tanpa menghitung biaya tiap jenis kesalahan.", "Beri harga pada empat hasil keputusan dan cari ambang dari laba."),
        M("Membandingkan dua model dengan satu angka selisih tanpa interval.", "Gunakan bootstrap atau uji berpasangan untuk melihat ketidakpastian selisih."),
        M("Mengira urutan AUC sama dengan urutan laba di kapasitas.", "Hitung laba di kapasitas yang sebenarnya dan bandingkan dengan AUC."),
    ],
    [
        Q("Mengapa ambang laba terbaik jauh lebih rendah dari ambang akurasi terbaik pada contoh?", ["Melewatkan kasus positif lebih mahal daripada salah menindak", "Model rusak", "Data bocor", "Akurasi salah hitung"], 0, "Ambang laba terbaik sekitar nol koma satu dengan akurasi nol koma lima dua tiga empat.", hint="Biaya."),
        Q("Apa yang ditunjukkan pohon kedalaman tiga pada average precision dan laba di kapasitas?", ["Ukuran seluruh daftar tidak selalu menjelaskan selisih di puncak", "Pohon selalu terburuk", "Laba tidak bisa dihitung", "Kapasitas tidak berpengaruh"], 0, "Average precision pohon jauh lebih rendah, tetapi labanya hampir sama dengan regresi logistik.", hint="Puncak daftar."),
        Q("Apa yang terjadi pada laba saat AUC turun dari nol koma delapan satu dua tiga ke nol koma tujuh lima lima dua?", ["Laba turun cukup banyak dan hubungannya tidak linear", "Laba tidak berubah", "Laba naik", "Laba menjadi nol"], 0, "Laba turun dari sekitar sembilan puluh empat ke sekitar delapan puluh lima juta rupiah.", hint="Tabel."),
        Q("Apa yang disimpulkan dari interval bootstrap yang melintasi nol?", ["Dua model tidak dapat dibedakan menurut laba pada sampel itu", "Model pertama pasti menang", "Model kedua pasti menang", "Data salah"], 0, "Interval selisih laba per tiket dari sekitar minus dua ratus sembilan puluh satu sampai seratus dua puluh delapan.", hint="Nol."),
        Q("Apa yang harus tertulis bersama angka biaya?", ["Apa saja yang dihitung sebagai biaya", "Nama model", "Ukuran data", "Versi pustaka"], 0, "Bila biaya terlewat tidak dihitung, ambang terbaik bergeser.", hint="Akuntansi."),
    ],
    [
        "Beri harga pada empat hasil keputusan sebelum memilih ambang.",
        "Ambang laba terbaik bisa sangat berbeda dari ambang akurasi terbaik.",
        "Pilih ukuran peringkat sesuai kapasitas, dan hitung laba di kapasitas.",
        "Beri interval pada selisih antar model sebelum memilih yang menang.",
    ],
    [],
)

l2 = lesson(
    "H1-04-2",
    "Menguji metrik: uji A/B, mengintip, banyak metrik, dan efek keterbaruan",
    35,
    [
        "Menghitung ukuran sampel uji A/B dan menunjukkan daya uji yang rendah pada sampel kecil",
        "Mengukur inflasi positif palsu akibat mengintip hasil berulang kali",
        "Mengukur peluang temuan palsu saat banyak metrik dipantau dan manfaat koreksi",
        "Menunjukkan bahwa efek keterbaruan membuat uji pendek melebih lebihkan efek"
    ],
    [
        tb("Metrik luring belum bukti", "Laba luring dihitung dari data lama dengan asumsi bahwa tindakan tidak mengubah perilaku. Bukti bahwa sebuah model memperbaiki metrik bisnis datang dari percobaan terkontrol di dunia nyata, biasanya uji A/B. Pelajaran ini menyiapkan lima hal yang sering salah: ukuran sampel, mengintip, banyak metrik, efek yang menurun, dan keputusan akhir."),
        tb("Ukuran sampel", "Uji A/B membandingkan dua kelompok. Semakin kecil efek yang ingin dideteksi, semakin banyak pengguna yang dibutuhkan, karena selisih kecil tenggelam dalam kebisingan. Ukuran sampel per kelompok bergantung pada konversi dasar, besar efek, tingkat kesalahan jenis satu, dan daya yang diinginkan."),
        CC(Y1, "Kode menghitung ukuran sampel per kelompok untuk empat kombinasi konversi dasar dan efek dengan alfa lima persen dan daya delapan puluh persen. Lalu kode mensimulasikan seribu uji dengan delapan ribu pengguna per kelompok dan efek nyata nol koma lima poin persentase, dan menghitung berapa uji yang mendeteksinya.", "ukuran_sampel_ab.py"),
        tb("Membaca ukuran sampel", "Untuk konversi dasar lima persen yang naik ke lima koma lima persen dibutuhkan sekitar tiga puluh satu ribu dua ratus tiga puluh satu pengguna per kelompok. Untuk naik ke enam persen dibutuhkan sekitar delapan ribu seratus lima puluh lima, dan untuk naik ke tujuh koma lima persen hanya sekitar seribu empat ratus enam puluh delapan. Untuk dasar dua puluh persen naik satu poin dibutuhkan sekitar dua puluh lima ribu lima ratus delapan puluh."),
        tb("Daya yang rendah", "Dalam simulasi dengan delapan ribu pengguna per kelompok dan efek nyata nol koma lima poin, hanya sekitar nol koma tiga uji yang menyatakan efek signifikan. Artinya tujuh dari sepuluh uji gagal melihat efek yang nyata. Hasil tidak signifikan dari uji kecil tidak menunjukkan bahwa efek tidak ada, hanya bahwa uji itu tidak cukup peka."),
        tb("Efek minimum yang berarti", "Karena sampel mahal, tentukan efek minimum yang cukup berarti bagi bisnis sebelum uji berjalan, lalu hitung ukuran sampelnya. Bila ukuran itu tidak terjangkau, pilih metrik yang kurang berbunyi, uji pada segmen yang lebih besar, atau terima bahwa percobaan tidak akan menjawab pertanyaan itu."),
        tb("Mengintip", "Godaan lain adalah melihat hasil tiap hari dan berhenti ketika sudah signifikan. Setiap pengintipan memberi satu kesempatan lagi untuk kebetulan tampak signifikan. Total peluang salah positif membesar jauh di atas lima persen yang dinyatakan."),
        CC(Y2, "Kode menjalankan lima ratus uji A lawan A, yaitu kedua kelompok sama sama punya konversi lima persen, dengan dua puluh ribu pengguna per kelompok. Tiap uji diperiksa dua puluh kali pada interval yang sama, dan kode menghitung berapa uji yang pernah tampak signifikan dibanding yang signifikan hanya di akhir.", "mengintip.py"),
        tb("Membaca pengintipan", "Bila hanya diperiksa di akhir, sekitar nol koma nol tiga enam uji tampak signifikan, mendekati lima persen yang dijanjikan. Bila diperiksa dua puluh kali dan dihentikan begitu signifikan, sekitar nol koma dua tiga uji pernah tampak signifikan, padahal tidak ada efek sama sekali. Hampir satu dari empat uji kosong akan dirayakan sebagai kemenangan."),
        tb("Aturan yang melindungi", "Tetapkan ukuran sampel atau tanggal berhenti sebelum mulai dan jangan berhenti lebih awal karena hasilnya bagus. Bila perlu memeriksa lebih awal karena alasan keamanan, pakai prosedur yang memang dirancang untuk pengintipan berulang, bukan uji biasa yang diulang."),
        tb("Banyak metrik", "Dashboard percobaan biasanya menampilkan puluhan metrik. Bila tiap metrik diuji dengan alfa lima persen, semakin banyak metrik semakin besar peluang ada yang tampak signifikan hanya karena kebetulan."),
        CC(Y3, "Kode menjalankan dua ratus percobaan tanpa efek sama sekali dengan dua puluh metrik tiap percobaan. Kode menghitung berapa metrik signifikan per percobaan dan berapa percobaan punya minimal satu, lalu mengulangnya dengan koreksi Bonferroni yang membagi alfa dengan jumlah metrik.", "banyak_metrik.py"),
        tb("Membaca banyak metrik", "Rata rata ada sekitar nol koma sembilan dua metrik signifikan per percobaan, dan sekitar nol koma enam percobaan punya minimal satu, dekat dengan hitungan teori satu dikurangi nol koma sembilan lima pangkat dua puluh, yaitu nol koma enam empat dua. Dengan koreksi Bonferroni, porsi itu turun menjadi sekitar nol koma nol enam."),
        tb("Memilih metrik utama", "Cara paling sederhana adalah menetapkan satu metrik utama sebelum percobaan dan memperlakukan yang lain sebagai penjelasan atau pagar. Metrik pagar, seperti latensi atau keluhan, tidak dipakai untuk menyatakan kemenangan, melainkan untuk menolak rilis bila memburuk di luar batas."),
        tb("Efek keterbaruan", "Fitur baru sering memberi lonjakan awal karena pengguna penasaran, lalu efeknya menurun. Uji pendek menangkap lonjakan itu dan melebih lebihkan efek jangka panjang."),
        CC(Y4, "Kode mensimulasikan delapan minggu dengan efek yang sebenarnya menurun dari dua poin persentase ke sepersepuluh poin, dengan enam ribu pengguna per kelompok per minggu. Kode mencetak selisih terukur tiap minggu dan membandingkan rata rata dua minggu pertama dengan rata rata empat minggu terakhir.", "efek_keterbaruan.py"),
        tb("Membaca penurunan efek", "Selisih terukur minggu pertama sekitar nol koma nol dua satu tujuh, lalu turun ke sekitar nol koma nol satu lima delapan, nol koma nol nol sembilan tiga, dan nol koma nol nol lima delapan. Rata rata dua minggu pertama sekitar nol koma nol satu delapan tujuh, sedangkan rata rata empat minggu terakhir hanya sekitar nol koma nol nol tiga. Uji dua minggu akan melaporkan efek sekitar enam kali lebih besar dari yang tersisa."),
        tb("Kebisingan mingguan", "Selisih mingguan pada simulasi ini juga berfluktuasi: minggu kelima bahkan negatif walaupun efek sebenarnya positif, karena kebisingan sampel enam ribu per kelompok sekitar nol koma nol nol empat. Melihat satu minggu saja bisa menyesatkan, dan itulah alasan untuk menjalankan uji cukup lama dan melihat tren, bukan titik."),
        tb("Dari hasil ke keputusan", "Hasil uji berupa interval untuk selisih metrik utama dan beberapa metrik pagar. Aturan keputusannya harus tertulis sebelumnya: rilis bila interval utama di atas nol dan semua pagar aman, tolak bila interval di bawah nol, tahan bila ada pagar yang melanggar, dan uji lagi bila interval melintasi nol. Pelajaran berikutnya menerapkan aturan ini sebagai fungsi."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan konversi dan efek yang saya pilih, ukuran sampel memakai pendekatan normal sederhana, dan percobaan nyata menghadapi hal lain seperti pengguna yang muncul di kedua kelompok dan efek jaringan antar pengguna."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menafsirkan hasil tidak signifikan dari uji kecil sebagai tidak ada efek; berhenti ketika hasil pertama kali signifikan; melaporkan metrik yang signifikan dari puluhan metrik tanpa koreksi; dan mengambil kesimpulan jangka panjang dari uji beberapa hari."),
        tb("Ringkasan pelajaran", "Hitung ukuran sampel sebelum uji, jangan mengintip untuk berhenti, tetapkan satu metrik utama dan metrik pagar, perhatikan efek keterbaruan, dan tuliskan aturan keputusan sebelum melihat hasil."),
        E("H1-04-2-ex1", "mudah", "Tulis fungsi `ukuran_sampel(p0, delta, z_alpha=1.96, z_daya=0.84)` yang menghitung `p1 = p0 + delta` lalu `n = (z_alpha + z_daya) ** 2 * (p0 * (1 - p0) + p1 * (1 - p1)) / delta ** 2` dan mengembalikan n dibulatkan ke atas dengan `math.ceil`.", ST("ukuran_sampel", "p0, delta, z_alpha=1.96, z_daya=0.84"), PX("""
assert ukuran_sampel(0.05, 0.01) == 8146
assert ukuran_sampel(0.2, 0.05) == 1090
assert ukuran_sampel(0.5, 0.1) == 385
assert ukuran_sampel(0.05, 0.025) == 1467
"""), "Impor math di dalam fungsi dan bulatkan ke atas.", X(B1)),
        E("H1-04-2-ex2", "sedang", "Tulis fungsi `z_dua_proporsi(x1, n1, x2, n2)` yang mengembalikan statistik z dengan proporsi gabungan: `p = (x1 + x2) / (n1 + n2)`, galat baku `sqrt(p * (1 - p) * (1 / n1 + 1 / n2))`, dan z sama dengan selisih `x2 / n2 - x1 / n1` dibagi galat baku, dibulatkan tiga desimal. Kembalikan `None` bila ada n nol atau galat baku nol.", ST("z_dua_proporsi", "x1, n1, x2, n2"), PX("""
assert z_dua_proporsi(50, 1000, 70, 1000) == 1.883
assert z_dua_proporsi(0, 0, 1, 1) is None
assert z_dua_proporsi(0, 10, 0, 10) is None
assert z_dua_proporsi(60, 100, 40, 100) == -2.828
"""), "Hitung proporsi gabungan lebih dulu lalu galat bakunya.", X(B2)),
        E("H1-04-2-ex3", "sedang", "Tulis fungsi `ci_selisih(x1, n1, x2, n2)` yang mengembalikan pasangan batas bawah dan atas interval kepercayaan sembilan puluh lima persen untuk `x2 / n2 - x1 / n1`, dengan galat baku `sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)` dan pengali satu koma sembilan enam. Bulatkan keduanya empat desimal.", ST("ci_selisih", "x1, n1, x2, n2"), PX("""
assert ci_selisih(50, 1000, 70, 1000) == (-0.0008, 0.0408)
assert ci_selisih(100, 1000, 100, 1000) == (-0.0263, 0.0263)
assert ci_selisih(0, 100, 10, 100) == (0.0412, 0.1588)
assert ci_selisih(10, 100, 10, 100)[0] < 0 < ci_selisih(10, 100, 10, 100)[1]
"""), "Hitung dua proporsi, selisih, lalu galat baku tak gabungan.", X(B3)),
        E("H1-04-2-ex4", "menantang", "Tulis fungsi `peluang_salah_positif(k_metrik, alpha)` yang mengembalikan `1 - (1 - alpha) ** k_metrik` dibulatkan tiga desimal.", ST("peluang_salah_positif", "k_metrik, alpha"), PX("""
assert peluang_salah_positif(1, 0.05) == 0.05
assert peluang_salah_positif(20, 0.05) == 0.642
assert peluang_salah_positif(0, 0.05) == 0.0
assert peluang_salah_positif(5, 0.01) == 0.049
"""), "Peluang tidak ada yang salah dipangkatkan jumlah metrik, lalu kurangkan dari satu.", X(B4)),
    ],
    [
        M("Menyimpulkan tidak ada efek dari uji kecil yang tidak signifikan.", "Hitung ukuran sampel dan daya sebelum uji, dan laporkan interval."),
        M("Berhenti ketika hasil pertama kali tampak signifikan.", "Tetapkan ukuran sampel atau tanggal berhenti sebelum mulai."),
        M("Melaporkan metrik yang signifikan dari puluhan metrik tanpa koreksi.", "Tetapkan satu metrik utama dan koreksi bila banyak metrik diuji."),
    ],
    [
        Q("Apa arti hasil tidak signifikan dari uji dengan daya tiga puluh persen?", ["Uji itu tidak cukup peka, bukan bukti tidak ada efek", "Efek pasti nol", "Efek pasti besar", "Uji salah dihitung"], 0, "Dalam simulasi hanya sekitar nol koma tiga uji yang mendeteksi efek yang nyata.", hint="Daya."),
        Q("Berapa porsi uji kosong yang pernah tampak signifikan bila diintip dua puluh kali?", ["Sekitar nol koma dua tiga", "Sekitar nol koma nol lima", "Nol", "Satu"], 0, "Bila hanya diperiksa di akhir, porsinya sekitar nol koma nol tiga enam.", hint="Intip."),
        Q("Apa fungsi koreksi Bonferroni pada contoh dua puluh metrik?", ["Menurunkan porsi percobaan kosong dengan temuan signifikan ke sekitar nol koma nol enam", "Menaikkan daya", "Menghapus metrik", "Mengubah data"], 0, "Tanpa koreksi porsinya sekitar nol koma enam.", hint="Alfa dibagi."),
        Q("Mengapa uji dua minggu melebih lebihkan efek jangka panjang pada contoh?", ["Efek keterbaruan menurun seiring waktu", "Data lebih banyak", "Model berubah", "Pengguna berkurang"], 0, "Rata rata dua minggu pertama sekitar nol koma nol satu delapan tujuh lawan sekitar nol koma nol nol tiga di empat minggu terakhir.", hint="Penurunan."),
        Q("Apa fungsi metrik pagar?", ["Menolak rilis bila memburuk di luar batas", "Menyatakan kemenangan", "Menambah sampel", "Menghitung daya"], 0, "Pagar seperti latensi dan keluhan tidak dipakai untuk menyatakan menang.", hint="Batas."),
    ],
    [
        "Hitung ukuran sampel dan efek minimum yang berarti sebelum uji.",
        "Mengintip untuk berhenti menggelembungkan positif palsu.",
        "Banyak metrik membutuhkan satu metrik utama atau koreksi.",
        "Efek keterbaruan membuat uji pendek melebih lebihkan efek.",
    ],
    [],
)

l3 = lesson(
    "H1-04-3",
    "Kalibrasi, segmen, dekomposisi, dan kartu keputusan",
    35,
    [
        "Menunjukkan bahwa peluang yang tidak terkalibrasi merusak keputusan berbasis laba walau AUC sama",
        "Membaca kinerja per segmen yang disembunyikan oleh metrik keseluruhan",
        "Menguraikan perubahan metrik bisnis menjadi kontribusi faktor faktornya",
        "Menyusun kartu keputusan dengan interval dan pagar sebagai aturan yang dapat diuji"
    ],
    [
        tb("Dari angka ke laporan", "Dua pelajaran sebelumnya menerjemahkan metrik bisnis ke metrik ML dan menguji metrik itu. Pelajaran ini menutup dengan empat alat pelaporan: kalibrasi peluang, metrik per segmen, penguraian metrik bisnis, dan kartu keputusan yang menggabungkan interval dan pagar menjadi satu aturan."),
        tb("Kalibrasi", "Keputusan berbasis laba memakai peluang sebagai angka sungguhan: bila model berkata sepuluh persen, harapannya sepuluh dari seratus kasus memang positif. Model yang urutannya baik tetapi peluangnya terlalu ekstrem tetap akan merusak keputusan, karena ambang laba dihitung dari peluang itu."),
        CC(Z1, "Kode melatih regresi logistik lalu mengalikan logitnya dengan tiga faktor: satu, satu koma lima, dan dua koma lima. Perkalian tidak mengubah urutan sehingga AUC sama, tetapi peluang menjadi terlalu ekstrem. Untuk tiap faktor, kode menghitung skor Brier, galat kalibrasi harapan dengan sepuluh keranjang, dan laba pada ambang impas.", "kalibrasi_dan_laba.py"),
        tb("Membaca kalibrasi", "AUC tetap nol koma delapan nol nol dua untuk ketiga faktor. Skor Brier naik dari nol koma satu lima empat lima ke nol koma satu enam nol dua dan nol koma satu tujuh lima, galat kalibrasi dari nol koma nol satu satu tiga ke nol koma nol enam sembilan dan nol koma satu dua tujuh empat, dan laba turun dari sekitar sembilan puluh tiga koma tujuh ke delapan puluh lima koma tiga dan enam puluh enam koma dua juta rupiah."),
        tb("Pelajaran kalibrasi", "AUC tidak melihat skala peluang, jadi dua model dengan AUC sama bisa memberi laba sangat berbeda. Bila keputusan memakai ambang dari biaya, ukur kalibrasi, dan perbaiki dengan kalibrasi ulang seperti regresi logistik kedua pada skor atau regresi isotonik, yang dilatih pada data terpisah dari data latih utama."),
        tb("Segmen", "Satu angka untuk seluruh pengguna dapat menutupi kelompok yang dilayani buruk. Segmen kecil dengan hubungan berbeda dari mayoritas hampir tidak menggeser metrik keseluruhan, namun bagi segmen itu model hampir tidak berguna."),
        CC(Z2, "Kode membuat segmen besar yang berisi delapan puluh persen kasus dan segmen kecil dua puluh persen dengan hubungan fitur berbeda, melatih satu model untuk semuanya, lalu mencetak AUC keseluruhan, AUC tiap segmen, dan porsi positif tiap segmen.", "metrik_per_segmen.py"),
        tb("Membaca segmen", "AUC keseluruhan adalah nol koma tujuh sembilan nol empat. Untuk segmen besar AUC nol koma delapan dua tiga tujuh, sedangkan untuk segmen kecil hanya nol koma enam empat enam dua. Porsi positif kedua segmen mirip, nol koma tiga empat enam dan nol koma tiga dua, jadi perbedaan kinerja bukan karena tingkat dasar yang berbeda."),
        tb("Apa yang dilakukan", "Laporan seharusnya memuat metrik per segmen yang relevan, terutama untuk segmen yang punya dampak besar atau yang rentan dirugikan. Bila segmen kecil memang berbeda, pertimbangkan fitur tambahan atau model terpisah, dan sebutkan segmen mana yang kinerjanya lebih lemah saat meluncurkan."),
        tb("Menguraikan metrik bisnis", "Metrik bisnis sering merupakan hasil kali beberapa faktor: pendapatan sama dengan pengguna kali konversi kali nilai pesanan. Ketika pendapatan berubah, pertanyaannya faktor mana yang menyebabkannya. Karena hasil kali, perubahan paling mudah dibagi lewat logaritma, yang mengubah perkalian menjadi penjumlahan."),
        CC(Z3, "Kode membandingkan dua periode: pengguna naik dari seratus ribu ke seratus dua belas ribu, konversi turun dari nol koma nol empat ke nol koma nol tiga delapan, dan nilai pesanan naik dari seratus lima puluh ribu ke seratus lima puluh delapan ribu rupiah. Kode menghitung perubahan pendapatan dan porsi kontribusi logaritma tiap faktor.", "dekomposisi_metrik.py"),
        tb("Membaca dekomposisi", "Pendapatan naik dari sekitar enam ratus juta ke enam ratus tujuh puluh dua juta, kenaikan sekitar dua belas persen. Pertumbuhan pengguna menyumbang hampir seluruh kenaikan, sekitar nol koma sembilan sembilan empat dari perubahan logaritmik. Konversi yang turun lima persen menyumbang sekitar minus nol koma empat lima, dan kenaikan nilai pesanan menyumbang sekitar nol koma empat lima enam."),
        tb("Kegunaan dekomposisi", "Tanpa dekomposisi, laporan hanya menyebut pendapatan naik. Dengan dekomposisi terlihat bahwa kenaikan itu berasal dari pengguna baru dan nilai pesanan, sedangkan konversi memburuk dan hampir menghapus separuh pertumbuhan. Kalau model yang baru diluncurkan bertujuan menaikkan konversi, laporan itu sendiri sudah menunjukkan masalah yang perlu diselidiki."),
        tb("Batas dekomposisi", "Pembagian logaritma menyatakan secara matematis siapa yang berkontribusi, bukan siapa yang menyebabkannya. Pengguna baru mungkin memang berkonversi lebih rendah karena kualitasnya, sehingga faktor faktor itu saling berkaitan. Dekomposisi menunjuk tempat untuk menyelidiki, bukan memberi sebab."),
        tb("Memilih segmen", "Segmen yang dilaporkan sebaiknya dipilih sebelum melihat hasil, bukan setelahnya, agar tidak ikut menjadi pemburuan temuan. Pilihan yang wajar adalah segmen yang besar bagi bisnis, segmen yang rentan dirugikan, dan segmen yang baru bergabung. Untuk segmen kecil, sertakan jumlah kasusnya, sebab angka dari sedikit kasus berfluktuasi besar dan perlu dibaca dengan interval."),
        tb("Menjaga kalibrasi tetap sehat", "Kalibrasi dapat bergeser setelah peluncuran ketika data berubah. Karena itu, pantau skor Brier atau galat kalibrasi bersama metrik bisnis pada data produksi yang labelnya sudah datang, dan tetapkan batas yang memicu kalibrasi ulang. Pemantauan ini murah dibanding laba yang hilang ketika peluang diam diam menjadi terlalu ekstrem."),
        tb("Kartu keputusan", "Hasil akhir sebuah evaluasi berupa keputusan: rilis, tolak, tahan, atau uji lagi. Aturannya harus tertulis sebelum melihat hasil. Kartu keputusan menggabungkan interval metrik utama dan status pagar menjadi satu keluaran yang dapat diuji."),
        CC(Z4, "Kode menuliskan aturan keputusan sebagai fungsi yang menerima interval metrik utama dan daftar status pagar, lalu menerapkannya pada empat kasus: interval positif dengan pagar aman, interval positif dengan latensi melanggar, interval melintasi nol, dan interval negatif.", "kartu_keputusan.py"),
        tb("Membaca aturan", "Pagar diperiksa lebih dulu: bila ada yang melanggar, keputusannya tahan, bahkan bila interval utama positif. Bila pagar aman, interval positif berarti rilis, interval negatif berarti tolak, dan interval yang melintasi nol berarti uji lagi. Empat kasus menghasilkan empat keputusan berbeda."),
        tb("Mengapa tahan, bukan tolak", "Kasus pagar yang melanggar memberi keputusan tahan karena manfaat utama tampak nyata tetapi ada harga yang tidak diterima. Tim dapat memperbaiki latensi lalu menguji lagi. Menolak langsung membuang manfaat yang mungkin dapat dipertahankan."),
        tb("Laporan satu halaman", "Laporan akhir yang baik memuat satu halaman: metrik utama dengan interval, metrik pagar dengan batas, segmen yang lemah, dekomposisi perubahan bisnis, asumsi biaya, dan keputusan sesuai aturan. Dengan format yang sama setiap kali, pembaca belajar di mana mencari dan perubahan antar laporan mudah dibandingkan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, faktor perusakan kalibrasi dan perbedaan segmen adalah pilihan saya, dekomposisi memakai angka rekaan, dan aturan keputusan sengaja disederhanakan. Organisasi nyata menambahkan pertimbangan seperti risiko hukum dan dampak pada tim lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menilai model berbasis ambang hanya dengan AUC; melaporkan satu angka keseluruhan tanpa segmen; menganggap hasil dekomposisi sebagai sebab; dan memutuskan rilis setelah melihat hasil tanpa aturan tertulis."),
        tb("Ringkasan pelajaran", "Kalibrasi menentukan apakah keputusan berbasis peluang menguntungkan, metrik per segmen membuka kelompok yang dilayani buruk, dekomposisi menunjuk faktor perubahan bisnis, dan kartu keputusan mengubah interval dan pagar menjadi keputusan yang konsisten."),
        E("H1-04-3-ex1", "mudah", "Tulis fungsi `ece(p, y, bins)` yang membagi peluang ke `bins` keranjang sama lebar dengan indeks keranjang `min(int(a * bins), bins - 1)`. Hitung jumlah berbobot dari selisih mutlak rata rata peluang dan rata rata label di tiap keranjang tak kosong, dengan bobot porsi keranjang. Bulatkan tiga desimal dan kembalikan `None` bila kosong.", ST("ece", "p, y, bins"), PX("""
assert ece([0.9, 0.1], [1, 0], 10) == 0.1
assert ece([], [], 5) is None
assert ece([0.8, 0.8, 0.8, 0.8], [1, 1, 0, 0], 5) == 0.3
assert ece([1.0], [1], 4) == 0.0
"""), "Kelompokkan indeks per keranjang lalu bandingkan rata rata peluang dengan rata rata label.", X(C1)),
        E("H1-04-3-ex2", "sedang", "Tulis fungsi `kontribusi_log(awal, akhir)` untuk dua kamus faktor ke nilai positif. Perubahan total adalah logaritma hasil kali `akhir[k] / awal[k]`. Kembalikan kamus faktor ke porsi `log(akhir[k] / awal[k]) / total` dibulatkan tiga desimal, atau `None` bila total mutlak kurang dari `1e-12`.", ST("kontribusi_log", "awal, akhir"), PX("""
assert kontribusi_log({"a": 1, "b": 1}, {"a": 2, "b": 2}) == {"a": 0.5, "b": 0.5}
assert kontribusi_log({"a": 1}, {"a": 1}) is None
assert kontribusi_log({"a": 2, "b": 4}, {"a": 4, "b": 2}) is None
assert kontribusi_log({"a": 100, "b": 2}, {"a": 110, "b": 2}) == {"a": 1.0, "b": 0.0}
"""), "Jumlahkan logaritma rasio tiap faktor untuk total, lalu bagi.", X(C2)),
        E("H1-04-3-ex3", "sedang", "Tulis fungsi `akurasi_per_segmen(y, p, seg)` yang mengembalikan kamus segmen ke akurasi, yaitu porsi indeks dengan `y[i] == p[i]` di segmen itu, dibulatkan tiga desimal. Kunci kamus diurutkan menaik. Daftar kosong menghasilkan kamus kosong.", ST("akurasi_per_segmen", "y, p, seg"), PX("""
assert akurasi_per_segmen([1, 0, 1, 0], [1, 1, 0, 0], ["a", "a", "b", "b"]) == {"a": 0.5, "b": 0.5}
assert akurasi_per_segmen([], [], []) == {}
assert akurasi_per_segmen([1], [1], ["x"]) == {"x": 1.0}
assert akurasi_per_segmen([1, 1, 0], [1, 0, 0], ["a", "a", "b"]) == {"a": 0.5, "b": 1.0}
"""), "Telusuri segmen unik dan kumpulkan indeksnya.", X(C3)),
        E("H1-04-3-ex4", "menantang", "Tulis fungsi `keputusan_rilis(ci, pagar_ok)` dengan `ci` pasangan batas bawah dan atas serta `pagar_ok` daftar boolean. Bila ada pagar yang `False` kembalikan `\"tahan\"`. Selain itu bila batas bawah positif kembalikan `\"rilis\"`, bila batas atas negatif `\"tolak\"`, selain itu `\"uji lagi\"`. Daftar pagar kosong dianggap aman.", ST("keputusan_rilis", "ci, pagar_ok"), PX("""
assert keputusan_rilis((1, 2), [True]) == "rilis"
assert keputusan_rilis((1, 2), [True, False]) == "tahan"
assert keputusan_rilis((-1, 2), []) == "uji lagi"
assert keputusan_rilis((-3, -1), [True]) == "tolak"
assert keputusan_rilis((0, 2), [True]) == "uji lagi"
"""), "Periksa pagar lebih dulu, lalu interval.", X(C4)),
    ],
    [
        M("Menilai model berbasis ambang hanya dengan AUC.", "Ukur kalibrasi dan laba pada ambang yang dipakai keputusan."),
        M("Melaporkan satu angka keseluruhan tanpa melihat segmen.", "Laporkan metrik per segmen yang relevan, terutama yang rentan."),
        M("Menentukan aturan rilis sesudah melihat hasil.", "Tuliskan aturan keputusan dengan interval dan pagar sebelum percobaan."),
    ],
    [
        Q("Mengapa laba turun padahal AUC tetap sama saat logit dikalikan faktor?", ["Peluang menjadi terlalu ekstrem sehingga keputusan berbasis ambang meleset", "AUC salah hitung", "Data berubah", "Model dilatih ulang"], 0, "Laba turun dari sekitar sembilan puluh tiga koma tujuh ke sekitar enam puluh enam koma dua juta rupiah.", hint="Skala."),
        Q("Apa yang ditunjukkan AUC segmen kecil pada contoh?", ["Segmen kecil dilayani jauh lebih buruk dan tertutup oleh angka keseluruhan", "Segmen kecil sempurna", "Segmen tidak berpengaruh", "AUC tidak bisa dihitung per segmen"], 0, "AUC keseluruhan sekitar nol koma tujuh sembilan nol empat, segmen kecil hanya sekitar nol koma enam empat enam dua.", hint="Segmen."),
        Q("Mengapa dekomposisi logaritma dipakai untuk metrik hasil kali?", ["Mengubah perkalian menjadi penjumlahan yang porsinya dapat dibagi", "Membuat angka lebih besar", "Menghapus kebisingan", "Menghitung interval"], 0, "Porsi kontribusi tiga faktor berjumlah satu.", hint="Log."),
        Q("Apa batas dekomposisi?", ["Ia menunjuk faktor yang berkontribusi, bukan sebabnya", "Ia selalu salah", "Ia hanya berlaku untuk uang", "Ia tidak bisa dihitung"], 0, "Faktor faktor itu saling berkaitan sehingga penyebabnya perlu diselidiki.", hint="Sebab."),
        Q("Mengapa pagar yang melanggar menghasilkan keputusan tahan walau interval utama positif?", ["Manfaat tampak nyata tetapi ada harga yang tidak diterima dan masih bisa diperbaiki", "Interval salah", "Pagar tidak penting", "Itu keputusan tolak"], 0, "Tahan memungkinkan perbaikan lalu uji ulang.", hint="Perbaiki."),
    ],
    [
        "Kalibrasi menentukan apakah keputusan berbasis peluang menguntungkan.",
        "Metrik per segmen membuka kelompok yang dilayani buruk.",
        "Dekomposisi menunjuk faktor perubahan bisnis, bukan sebabnya.",
        "Kartu keputusan dengan interval dan pagar membuat keputusan konsisten.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 1"}, {"book": "Machine Learning Yearning (Andrew Ng)", "chapters": "bab 1 sampai 4"}]
write_module("H1", 4, "Metrik bisnis dan metrik ML", 105, [
    "Menerjemahkan metrik bisnis menjadi laba per ambang dan memilih ukuran ML yang sesuai kapasitas",
    "Merancang pengujian metrik dengan ukuran sampel, satu metrik utama, pagar, dan kewaspadaan terhadap efek keterbaruan",
    "Memeriksa kalibrasi dan segmen serta menyusun kartu keputusan yang tertulis"
], [l1, l2, l3], video, REF)
