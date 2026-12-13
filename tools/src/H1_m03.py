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

X1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nXtr, Ttr = buat_pelanggan(1)\nXte, Tte = buat_pelanggan(2)\ny30tr = (Ttr <= 30).astype(int)\ny30te = (Tte <= 30).astype(int)\nclf = LogisticRegression(max_iter=1000).fit(Xtr, y30tr)\ns_cls = clf.predict_proba(Xte)[:, 1]\nreg = LinearRegression().fit(Xtr, np.log(np.minimum(Ttr, 90)))\ns_reg = -reg.predict(Xte)\nprint("porsi memesan dalam tiga puluh hari", round(float(y30te.mean()), 3), "porsi tak memesan dalam sembilan puluh hari", round(float((Tte > 90).mean()), 3))\nfor nama, s in (("klasifikasi tiga puluh hari", s_cls), ("regresi log waktu terpotong sembilan puluh hari", s_reg)):\n    top = np.argsort(-s)[: len(s) // 10]\n    print(nama, "AUC untuk tiga puluh hari", round(float(roc_auc_score(y30te, s)), 4), "porsi pemesan di sepuluh persen teratas", round(float(y30te[top].mean()), 3), "korelasi peringkat dengan waktu sebenarnya", round(-spear(s, np.minimum(Tte, 90)), 3))\n'
X2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nr = np.random.default_rng(3)\nn = 8000\nX = r.normal(0, 1, (n, 3))\nltv = np.exp(0.6 * X[:, 0] + 0.4 * X[:, 1] + r.normal(0, 0.8, n)) * 100000\nidx = np.arange(n) < 5000\nreg = LinearRegression().fit(X[idx], np.log(ltv[idx]))\ns_reg = reg.predict(X[~idx])\nq = np.quantile(ltv[idx], [1 / 3, 2 / 3])\nkelas = np.searchsorted(q, ltv)\nclf = LogisticRegression(max_iter=1000).fit(X[idx], kelas[idx])\npr = clf.predict_proba(X[~idx])\ns_cls = pr[:, 2] - pr[:, 0]\nyt = ltv[~idx]\ntop = lambda s: np.argsort(-s)[: len(s) // 10]\nbenar = set(np.argsort(-yt)[: len(yt) // 10].tolist())\nprint("nilai seumur hidup kontinu: regresi lawan klasifikasi tiga kelas")\nfor nama, s in (("regresi log", s_reg), ("klasifikasi tiga kelas", s_cls)):\n    t = top(s)\n    print(nama, "korelasi peringkat dengan nilai sebenarnya", round(spear(s, yt), 3), "irisan dengan sepuluh persen teratas sebenarnya", round(len(benar & set(t.tolist())) / len(t), 3), "nilai rata rata terpilih", round(float(yt[t].mean())))\nprint("nilai rata rata sepuluh persen teratas sebenarnya", round(float(yt[np.argsort(-yt)[: len(yt) // 10]].mean())), "nilai rata rata seluruhnya", round(float(yt.mean())))\n'
X3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nfrom sklearn.multiclass import OneVsRestClassifier\nr = np.random.default_rng(5)\nn = 12000\nX = r.normal(0, 1, (n, 3))\nW = np.array([[1.2, 0.0, 0.3], [0.0, 1.1, 0.2], [0.4, 0.4, 0.0], [-0.3, 0.2, 1.0]])\nb = np.array([-1.0, -1.2, -1.5, -1.3])\nlogit = X @ W.T + b\nY = (r.random((n, 4)) < sig(logit)).astype(int)\nadaLabel = Y.sum(1) > 0\nidx = np.arange(n) < 8000\nprint("empat kategori tiket, porsi tiket dengan lebih dari satu kategori", round(float((Y.sum(1) > 1).mean()), 3), "dengan nol kategori", round(float((Y.sum(1) == 0).mean()), 3), "rata rata kategori per tiket", round(float(Y.sum(1).mean()), 3))\novr = OneVsRestClassifier(LogisticRegression(max_iter=1000)).fit(X[idx], Y[idx])\nP = ovr.predict(X[~idx])\nYt = Y[~idx]\nprint("multilabel OvR: akurasi per elemen label", round(float((P == Yt).mean()), 3), "kecocokan tepat", round(float((P == Yt).all(1).mean()), 3), "recall label", round(float((P[Yt == 1] == 1).mean()), 3))\ndom = np.where(Y.sum(1) > 0, np.argmax(np.where(Y == 1, logit, -9), axis=1), 4)\nmc = LogisticRegression(max_iter=1000).fit(X[idx], dom[idx])\npm = mc.predict(X[~idx])\nPm = np.zeros_like(Yt)\nfor i, c in enumerate(pm):\n    if c < 4:\n        Pm[i, c] = 1\nprint("multikelas satu label dominan: akurasi per elemen label", round(float((Pm == Yt).mean()), 3), "kecocokan tepat", round(float((Pm == Yt).all(1).mean()), 3), "recall label", round(float((Pm[Yt == 1] == 1).mean()), 3))\n'
X4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.5 + 1.4 * X[:, 0] + 1.8 * ((X[:, 1] > 0.5) & (X[:, 2] > 0.5)))).astype(int)\n    return X, y\nXtr, ytr = buat(1)\nXte, yte = buat(2)\nmodel = [("regresi logistik", LogisticRegression(max_iter=1000)), ("pohon kedalaman tiga", DecisionTreeClassifier(max_depth=3, random_state=0)), ("boosting", GradientBoostingClassifier(random_state=0))]\nprint("porsi positif", round(float(yte.mean()), 3), "kapasitas tindak lima persen dari tiket")\nfor nama, m in model:\n    m.fit(Xtr, ytr)\n    p = m.predict_proba(Xte)[:, 1]\n    k = len(yte) // 20\n    top = np.argsort(-p)[:k]\n    print(nama, "akurasi", round(float((m.predict(Xte) == yte).mean()), 4), "AUC", round(float(roc_auc_score(yte, p)), 4), "presisi di lima persen teratas", round(float(yte[top].mean()), 3), "nilai tertangkap dari positif", round(float(yte[top].sum() / yte.sum()), 3))\n'
Y1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nr = np.random.default_rng(7)\nn = 40000\nX = r.normal(0, 1, (n, 4))\nmenarik = X[:, 0]\nmutu = X[:, 1]\nharga = X[:, 2]\nklik = (r.random(n) < sig(-1.0 + 1.3 * menarik - 0.3 * harga + 0.1 * mutu)).astype(int)\nbeli = (klik == 1) & (r.random(n) < sig(-1.8 + 1.2 * mutu - 0.8 * harga))\nidx = np.arange(n) < 25000\nprint("porsi klik", round(float(klik.mean()), 3), "porsi beli", round(float(beli.mean()), 3), "korelasi klik dan beli", round(float(np.corrcoef(klik, beli)[0, 1]), 3))\nfor nama, y in (("dilatih pada klik", klik), ("dilatih pada pembelian", beli.astype(int))):\n    m = LogisticRegression(max_iter=1000).fit(X[idx], y[idx])\n    p = m.predict_proba(X[~idx])[:, 1]\n    top = np.argsort(-p)[: (~idx).sum() // 20]\n    print(nama, "AUC untuk klik", round(float(roc_auc_score(klik[~idx], p)), 3), "AUC untuk pembelian", round(float(roc_auc_score(beli[~idx], p)), 3), "porsi beli di lima persen teratas", round(float(beli[~idx][top].mean()), 3))\n'
Y2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nXtr, Ttr = buat_pelanggan(1)\nXte, Tte = buat_pelanggan(2)\nprint("target dengan jendela berbeda pada waktu pesan ulang yang sama")\nmod = {}\nfor w in (7, 14, 30, 60, 90):\n    ytr = (Ttr <= w).astype(int)\n    yte = (Tte <= w).astype(int)\n    m = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\n    mod[w] = m\n    print("jendela", w, "porsi positif", round(float(yte.mean()), 3), "AUC", round(float(roc_auc_score(yte, m.predict_proba(Xte)[:, 1])), 4))\ny7 = (Tte <= 7).astype(int)\nprint("model tiga puluh hari diuji pada label tujuh hari AUC", round(float(roc_auc_score(y7, mod[30].predict_proba(Xte)[:, 1])), 4), "model tujuh hari pada label tujuh hari", round(float(roc_auc_score(y7, mod[7].predict_proba(Xte)[:, 1])), 4))\n'
Y3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nXtr, Ttr = buat_pelanggan(1)\nXte, Tte = buat_pelanggan(2)\nytr = (Ttr <= 30).astype(int)\nyte = (Tte <= 30).astype(int)\nprint("label latih dibalik secara acak, uji pada label bersih, rata rata tiga ulangan")\nfor f in (0.0, 0.1, 0.2, 0.3, 0.4):\n    a, g = [], []\n    for k in range(3):\n        r = np.random.default_rng(100 + k)\n        flip = r.random(len(ytr)) < f\n        yn = np.where(flip, 1 - ytr, ytr)\n        a.append(roc_auc_score(yte, LogisticRegression(max_iter=1000).fit(Xtr, yn).predict_proba(Xte)[:, 1]))\n        g.append(roc_auc_score(yte, GradientBoostingClassifier(random_state=0).fit(Xtr, yn).predict_proba(Xte)[:, 1]))\n    print("porsi dibalik", f, "AUC logistik", round(float(np.mean(a)), 4), "AUC boosting", round(float(np.mean(g)), 4))\n'
Y4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\ndef data(benih, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    y = (T <= 30).astype(int)\n    total = r.poisson(0.3 + 2.0 * y + 0.2 * np.exp(X[:, 0] * 0.3))\n    sebelum = r.poisson(0.3 + 0.2 * np.exp(X[:, 0] * 0.3))\n    return X, y, total, sebelum\nXtr, ytr, ttr, str_ = data(1)\nXte, yte, tte, ste = data(2)\nm1 = LogisticRegression(max_iter=1000).fit(np.column_stack([Xtr, ttr]), ytr)\nprint("fitur total pesanan sampai akhir periode memuat pesanan di masa depan")\nprint("uji luring dengan fitur bocor: AUC", round(float(roc_auc_score(yte, m1.predict_proba(np.column_stack([Xte, tte]))[:, 1])), 4))\nprint("saat melayani fitur hanya pesanan sebelum prediksi: AUC", round(float(roc_auc_score(yte, m1.predict_proba(np.column_stack([Xte, ste]))[:, 1])), 4))\nm2 = LogisticRegression(max_iter=1000).fit(np.column_stack([Xtr, str_]), ytr)\nprint("dilatih benar dengan pesanan sebelumnya: AUC", round(float(roc_auc_score(yte, m2.predict_proba(np.column_stack([Xte, ste]))[:, 1])), 4))\nprint("koefisien fitur bocor", round(float(m1.coef_[0][3]), 3), "koefisien fitur sah", round(float(m2.coef_[0][3]), 3))\n'
Z1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nr = np.random.default_rng(11)\nn = 4000\npk = sig(r.normal(-1.0, 1.0, n))\npb = sig(r.normal(-1.5, 1.0, n))\npb = np.clip(pb * (1 - 0.6 * (pk - pk.mean())), 0.01, 0.99)\nmargin = np.exp(r.normal(10.5, 0.5, n))\nest = lambda p: np.clip(p * np.exp(r.normal(0, 0.15, n)), 0.001, 0.999)\nek, eb = est(pk), est(pb)\nK = 200\nnilai = pk * pb * margin\nprint("empat ribu kandidat, pilih dua ratus, nilai harapan nyata dalam juta rupiah")\nfor nama, s in (("urut peluang klik", ek), ("urut peluang beli", eb), ("urut klik kali beli kali margin", ek * eb * margin), ("urut klik kali beli", ek * eb)):\n    top = np.argsort(-s)[:K]\n    print(nama, round(float(nilai[top].sum() / 1e6), 1), "rata rata klik", round(float(pk[top].mean()), 3), "rata rata beli", round(float(pb[top].mean()), 3))\nprint("pilihan sempurna", round(float(np.sort(nilai)[::-1][:K].sum() / 1e6), 1))\nprint("korelasi klik dan beli di antara kandidat", round(float(np.corrcoef(pk, pb)[0, 1]), 3))\n'
Z2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\nr = np.random.default_rng(13)\nn = 5000\nX = r.normal(0, 1, (n, 3))\npesan = sig(-1.2 + 1.2 * X[:, 0])\nnilai = pesan * 60000\nskor = pesan * np.exp(r.normal(0, 0.25, n))\nbiaya = 12000\nurut = np.argsort(-skor)\nkum = np.cumsum(nilai[urut] - biaya)\nk_opt = int(np.argmax(kum)) + 1\nprint("lima ribu pelanggan, biaya satu kontak", biaya, "nilai harapan satu kontak rata rata", round(float(nilai.mean())))\nfor k in (250, 500, 1000, 2000, 5000):\n    print("hubungi", k, "nilai harapan bersih dalam juta rupiah", round(float(kum[k - 1] / 1e6), 2))\nprint("jumlah optimal", k_opt, "nilai", round(float(kum[k_opt - 1] / 1e6), 2), "hubungi semua", round(float(kum[-1] / 1e6), 2))\n'
Z3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression, LinearRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef rank(v):\n    return np.argsort(np.argsort(v)).astype(float)\n\ndef spear(a, b):\n    return float(np.corrcoef(rank(a), rank(b))[0, 1])\n\ndef buat_pelanggan(benih=1, n=8000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    laju = np.exp(-3.2 + 0.7 * X[:, 0] + 0.4 * X[:, 1] - 0.2 * X[:, 2])\n    T = r.exponential(1 / laju)\n    return X, T\n\ndef buat(benih, n=10000):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-0.3 + 1.6 * X[:, 0] + 1.0 * ((X[:, 1] > 0.3) & (X[:, 2] > 0)))).astype(int)\n    return X, y\nXtr, ytr = buat(1)\nXte, yte = buat(2)\nm = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\np = m.predict_proba(Xte)[:, 1]\nkonf = np.maximum(p, 1 - p)\npred = (p >= 0.5).astype(int)\nc_salah, c_review = 20000, 3000\nprint("biaya salah dua puluh ribu, biaya tinjau manual tiga ribu")\nfor b in (0.5, 0.6, 0.7, 0.8, 0.9):\n    ok = konf >= b\n    akurasi = float((pred[ok] == yte[ok]).mean()) if ok.any() else float("nan")\n    biaya = ((~ok).sum() * c_review + (pred[ok] != yte[ok]).sum() * c_salah) / len(yte)\n    print("batas keyakinan", b, "cakupan", round(float(ok.mean()), 3), "akurasi di dalam cakupan", round(akurasi, 3), "biaya per tiket", round(float(biaya)))\n'
Z4 = '\nKASUS = {\n    "urutkan pelanggan untuk dihubungi dengan kuota": {"kapasitas_terbatas": True, "target_kontinu": False, "satu_dari_banyak": False},\n    "prakiraan nilai pesanan": {"kapasitas_terbatas": False, "target_kontinu": True, "satu_dari_banyak": False},\n    "tiket mendesak atau tidak": {"kapasitas_terbatas": False, "target_kontinu": False, "satu_dari_banyak": False},\n    "kategori tunggal tiket": {"kapasitas_terbatas": False, "target_kontinu": False, "satu_dari_banyak": True},\n}\ndef pilih(k):\n    if k["kapasitas_terbatas"]:\n        return "peringkat"\n    if k["target_kontinu"]:\n        return "regresi"\n    if k["satu_dari_banyak"]:\n        return "klasifikasi multikelas"\n    return "klasifikasi biner"\nfor nama, k in KASUS.items():\n    print(nama, "framing", pilih(k))\n'

A1 = """
def bagi_kelas(nilai, batas):
    from bisect import bisect_right
    return [bisect_right(batas, v) for v in nilai]
"""
A2 = """
def precision_di_k(skor, y, k):
    k = min(k, len(skor))
    if k <= 0:
        return 0.0
    urut = sorted(range(len(skor)), key=lambda i: (-skor[i], i))[:k]
    return round(sum(y[i] for i in urut) / k, 3)
"""
A3 = """
def hamming_akurasi(y_benar, y_pred):
    total = sum(len(r) for r in y_benar)
    if total == 0:
        return None
    cocok = sum(1 for a, b in zip(y_benar, y_pred) for u, v in zip(a, b) if u == v)
    return round(cocok / total, 3)
"""
A4 = """
def kardinalitas_label(y):
    if not y:
        return None
    return round(sum(sum(r) for r in y) / len(y), 3)
"""
B1 = """
def label_jendela(hari_pesan, jendela):
    return [0 if h is None else (1 if h <= jendela else 0) for h in hari_pesan]
"""
B2 = """
def fitur_sah(waktu_fitur, t_prediksi):
    return [w <= t_prediksi for w in waktu_fitur]
"""
B3 = """
def balik_label(y, idx_flip):
    s = set(idx_flip)
    return [1 - v if i in s else v for i, v in enumerate(y)]
"""
B4 = """
def korelasi(x, y):
    n = len(x)
    if n < 2:
        return None
    mx = sum(x) / n
    my = sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    if sxx == 0 or syy == 0:
        return None
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return round(sxy / (sxx * syy) ** 0.5, 3)
"""
C1 = """
def skor_gabungan(p1, p2, m):
    return [round(a * b * c, 3) for a, b, c in zip(p1, p2, m)]
"""
C2 = """
def k_terbaik(nilai, biaya):
    urut = sorted(nilai, reverse=True)
    terbaik = 0
    nilai_terbaik = 0.0
    total = 0.0
    for k, v in enumerate(urut, 1):
        total += v - biaya
        if total > nilai_terbaik:
            nilai_terbaik = total
            terbaik = k
    return terbaik
"""
C3 = """
def akurasi_dengan_abstain(y, p, konf, batas):
    idx = [i for i, c in enumerate(konf) if c >= batas]
    if not idx:
        return (0.0, None)
    cakupan = round(len(idx) / len(y), 3)
    akurasi = round(sum(1 for i in idx if y[i] == p[i]) / len(idx), 3)
    return (cakupan, akurasi)
"""
C4 = """
def pilih_framing(kapasitas_terbatas, target_kontinu, satu_dari_banyak):
    if kapasitas_terbatas:
        return "peringkat"
    if target_kontinu:
        return "regresi"
    if satu_dari_banyak:
        return "klasifikasi multikelas"
    return "klasifikasi biner"
"""

l1 = lesson(
    "H1-03-1",
    "Memilih jenis tugas: klasifikasi, regresi, multilabel, dan peringkat",
    35,
    [
        "Menerjemahkan satu keputusan bisnis menjadi beberapa framing tugas yang mungkin",
        "Membandingkan klasifikasi dan regresi untuk waktu pesan ulang dan nilai pelanggan dengan angka",
        "Membedakan multilabel dari multikelas pada tiket dengan beberapa kategori",
        "Menunjukkan bahwa kapasitas tindakan mengubah ukuran yang relevan menjadi kualitas di puncak daftar"
    ],
    [
        tb("Masalah yang sama, banyak framing", "Framing masalah berarti memutuskan apa yang diprediksi model dan dalam bentuk apa. Satu keputusan bisnis hampir selalu bisa dirumuskan dengan lebih dari satu cara. Pertanyaan seperti pelanggan mana yang perlu dihubungi bulan ini dapat menjadi klasifikasi pemesan atau bukan, regresi waktu sampai pesan ulang, atau peringkat pelanggan menurut nilai harapan. Pelajaran ini membandingkan framing tersebut dengan angka pada data simulasi, agar pilihannya didasarkan pada bukti dan bukan kebiasaan."),
        tb("Mulai dari keputusan", "Titik awal yang sehat adalah keputusan yang akan diambil orang atau sistem, bukan algoritma. Tanyakan siapa yang bertindak, tindakan apa yang tersedia, seberapa sering, dan berapa banyak yang sanggup ditangani. Jawaban atas pertanyaan itu menentukan bentuk keluaran model: satu angka peluang, satu angka nilai, sebuah daftar berurutan, atau sekumpulan label. Algoritma dipilih belakangan."),
        CC(X1, "Kode mensimulasikan waktu pesan ulang pelanggan dengan laju yang bergantung pada tiga sinyal, lalu membandingkan dua framing: klasifikasi apakah pelanggan memesan dalam tiga puluh hari, dan regresi pada logaritma waktu yang dipotong di sembilan puluh hari. Keduanya dinilai pada pertanyaan yang sama: siapa yang memesan dalam tiga puluh hari.", "klasifikasi_atau_regresi.py"),
        tb("Membaca dua framing waktu", "Porsi pelanggan yang memesan dalam tiga puluh hari adalah nol koma enam delapan tiga, dan porsi yang tidak memesan sama sekali dalam sembilan puluh hari adalah nol koma nol sembilan satu. Klasifikasi mencapai AUC nol koma delapan nol delapan dua dan regresi nol koma delapan nol delapan enam, selisih yang sangat kecil. Porsi pemesan di sepuluh persen teratas sama persis, yaitu nol koma sembilan delapan delapan, dan korelasi peringkat dengan waktu sebenarnya sama, sekitar nol koma lima enam satu."),
        tb("Apa artinya", "Pada data ini, dua framing menghasilkan urutan pelanggan yang hampir identik, karena kedua model membaca sinyal yang sama dari tiga fitur yang sama. Pilihan antara keduanya lebih ditentukan oleh hal lain: regresi memberi tahu kapan, klasifikasi memberi tahu apakah dalam jendela tertentu. Bila keputusan bisnis butuh perkiraan waktu, regresi lebih cocok. Bila cukup tahu apakah dalam jendela, klasifikasi lebih sederhana untuk dijelaskan dan dipantau."),
        tb("Nilai kontinu dan binning", "Godaan lain adalah mengubah target kontinu menjadi kelas, misalnya nilai pelanggan rendah, sedang, tinggi, agar terasa lebih mudah. Pembagian kelas membuang informasi di dalam tiap kelas. Apakah kerugiannya besar bergantung pada keputusan. Bila keputusan hanya menanyakan siapa yang masuk sepuluh persen teratas, kehilangan itu bisa kecil. Bila keputusan menghitung uang dari nilai, kehilangan itu terasa."),
        CC(X2, "Kode mensimulasikan nilai seumur hidup pelanggan yang kontinu dan bersebaran lebar. Satu model adalah regresi pada logaritma nilai, model lain adalah klasifikasi tiga kelas dengan batas pada sepertiga dan dua pertiga. Keduanya dipakai memilih sepuluh persen pelanggan teratas, lalu dibandingkan dengan sepuluh persen teratas yang sebenarnya.", "binning_target.py"),
        tb("Membaca binning", "Korelasi peringkat kedua model dengan nilai sebenarnya sama, sekitar nol koma enam tiga delapan. Irisan dengan sepuluh persen teratas sebenarnya adalah nol koma empat sembilan untuk regresi dan nol koma lima untuk klasifikasi. Nilai rata rata pelanggan terpilih sekitar lima ratus enam puluh ribu untuk regresi dan lima ratus enam puluh tiga ribu untuk klasifikasi, sedangkan sepuluh persen teratas sebenarnya bernilai rata rata sekitar tujuh ratus enam puluh empat ribu dan seluruh pelanggan sekitar seratus delapan puluh ribu."),
        tb("Dua pelajaran dari angka itu", "Pertama, untuk memilih puncak daftar, membagi menjadi tiga kelas hampir tidak merugikan pada data ini. Kedua, kedua cara hanya menangkap sekitar separuh pelanggan terbaik karena nilai pelanggan sangat dipengaruhi kebisingan yang tidak terlihat dari fitur. Framing yang lebih pintar tidak dapat menciptakan sinyal yang tidak ada dalam data. Batas ini perlu dikatakan terang terangan kepada pemangku kepentingan."),
        tb("Banyak label sekaligus", "Kasus lain: sebuah tiket dapat termasuk beberapa kategori sekaligus, misalnya tagihan dan akses akun. Bila tiap tiket dipaksa satu kategori, kita membuang kenyataan bahwa sebagian tiket punya lebih dari satu. Framing multilabel memperlakukan tiap kategori sebagai pertanyaan ya atau tidak tersendiri. Framing multikelas memilih satu kategori dominan. Perbedaan ini mengubah apa arti benar."),
        CC(X3, "Kode mensimulasikan empat kategori tiket yang saling tidak eksklusif. Satu pendekatan memakai satu regresi logistik per kategori, yaitu multilabel, dan pendekatan lain memakai satu model multikelas untuk kategori dominan atau tanpa kategori. Keduanya dinilai pada label lengkap dengan tiga ukuran.", "multilabel_multikelas.py"),
        tb("Membaca multilabel", "Sekitar nol koma dua delapan tiga tiket punya lebih dari satu kategori dan sekitar nol koma tiga satu tujuh tidak punya kategori sama sekali, dengan rata rata sekitar satu koma nol empat kategori per tiket. Multilabel mendapat akurasi per elemen nol koma tujuh tujuh tiga, kecocokan tepat nol koma tiga enam tujuh, dan recall label nol koma dua tujuh delapan. Multikelas mendapat nol koma tujuh enam lima, nol koma tiga lima dua, dan recall nol koma tiga tiga satu."),
        tb("Hati hati menafsirkan", "Multilabel unggul tipis pada akurasi per elemen dan kecocokan tepat, tetapi recall label justru lebih rendah dari multikelas. Penyebabnya ambang: tiap model biner memprediksi positif hanya bila peluangnya di atas nol koma lima, dan kategori yang jarang jarang melewatinya. Ini mengingatkan bahwa perbandingan framing juga bergantung pada ambang. Selisih sekecil ini pada satu simulasi tidak cukup untuk menyatakan satu framing menang."),
        tb("Peringkat dan kapasitas", "Framing keempat muncul ketika tindakan terbatas, misalnya tim hanya dapat menghubungi lima persen tiket. Yang penting bukan akurasi di seluruh data, melainkan seberapa bersih puncak daftar. Ukuran yang cocok adalah presisi di k teratas dan jumlah kasus positif yang tertangkap dalam k itu. Akurasi keseluruhan hampir tidak berhubungan dengan keduanya."),
        CC(X4, "Kode melatih tiga model pada data dengan interaksi antara dua fitur: regresi logistik, pohon kedalaman tiga, dan boosting. Selain akurasi dan AUC, kode menghitung presisi di lima persen teratas dan porsi kasus positif yang tertangkap bila hanya lima persen tiket yang boleh ditindak.", "kapasitas_terbatas.py"),
        tb("Membaca kapasitas", "Porsi positif adalah nol koma dua delapan tiga. Akurasi ketiga model berkisar nol koma tujuh enam sembilan satu sampai nol koma tujuh delapan tiga lima dan AUC dari nol koma tujuh delapan empat delapan sampai nol koma delapan satu dua tiga. Presisi di lima persen teratas nol koma delapan nol empat, nol koma delapan, dan nol koma delapan empat dua. Kasus positif tertangkap sekitar nol koma satu empat dua, nol koma satu empat satu, dan nol koma satu empat sembilan dari seluruh positif."),
        tb("Batas atas yang sering terlupa", "Bila hanya lima persen tiket boleh ditindak dan porsi positif nol koma dua delapan tiga, maka paling banyak sekitar delapan belas persen dari seluruh kasus positif dapat tertangkap, sebesar lima per dua puluh delapan koma tiga. Model terbaik menangkap sekitar lima belas persen, jadi jaraknya ke batas atas tidak jauh. Kapasitaslah yang membatasi, bukan model. Menambah akurasi model tidak banyak membantu, sedangkan menambah kapasitas akan membantu."),
        tb("Peta pilihan", "Ringkasnya: bila keputusan biner dan kapasitas longgar, klasifikasi dengan ambang. Bila kapasitas terbatas, peringkat dan ukuran di k teratas. Bila nilai kontinu menentukan keputusan, regresi. Bila banyak kategori tidak eksklusif, multilabel. Peta ini bukan hukum; pada data pertama tadi dua framing memberi urutan sama, jadi uji beberapa framing dengan murah sebelum menginvestasikan banyak."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan tiga sinyal dan bentuk hubungan yang saya pilih, sehingga selisih kecil antar framing tidak menjamin hal yang sama pada data nyata. Yang dimaksud untuk dipetik adalah cara membandingkan, bukan peringkat framing."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih algoritma sebelum menyepakati keputusan; membagi target kontinu menjadi kelas tanpa mengukur kerugiannya; memaksa satu label pada data yang jelas punya beberapa; dan menilai dengan akurasi keseluruhan padahal kapasitas tindakan terbatas."),
        tb("Ringkasan pelajaran", "Framing ditentukan oleh keputusan. Klasifikasi dan regresi bisa menghasilkan urutan hampir sama. Binning target mungkin hampir tidak merugikan untuk memilih puncak daftar. Multilabel dan multikelas mengukur hal berbeda. Kapasitas terbatas membuat kualitas di puncak daftar menjadi ukuran utama."),
        E("H1-03-1-ex1", "mudah", "Tulis fungsi `bagi_kelas(nilai, batas)` yang mengembalikan indeks kelas tiap nilai. Batas diurutkan menaik, nilai di bawah batas pertama berkelas nol, dan nilai yang sama dengan sebuah batas masuk kelas di atasnya. Pakai `bisect_right` dari modul `bisect`.", ST("bagi_kelas", "nilai, batas"), PX("""
assert bagi_kelas([1, 5, 10, 3], [2, 6]) == [0, 1, 2, 1]
assert bagi_kelas([], [1]) == []
assert bagi_kelas([2, 6], [2, 6]) == [1, 2]
assert bagi_kelas([0], []) == [0]
"""), "bisect_right memberi jumlah batas yang kurang dari atau sama dengan nilai.", X(A1)),
        E("H1-03-1-ex2", "mudah", "Tulis fungsi `precision_di_k(skor, y, k)` yang memilih k indeks dengan skor terbesar dan mengembalikan porsi positif di antaranya dibulatkan tiga desimal. Bila skor sama, indeks lebih kecil didahulukan. Bila k nol atau kurang kembalikan `0.0`, dan bila k lebih besar dari panjang daftar pakai panjang daftar.", ST("precision_di_k", "skor, y, k"), PX("""
assert precision_di_k([0.9, 0.8, 0.3], [1, 0, 1], 2) == 0.5
assert precision_di_k([0.5, 0.5], [0, 1], 1) == 0.0
assert precision_di_k([0.5], [1], 0) == 0.0
assert precision_di_k([0.9], [1], 5) == 1.0
"""), "Urutkan indeks menurut skor menurun lalu indeks menaik, ambil k pertama.", X(A2)),
        E("H1-03-1-ex3", "sedang", "Tulis fungsi `hamming_akurasi(y_benar, y_pred)` untuk daftar baris label biner. Kembalikan porsi elemen yang sama di seluruh baris dibulatkan tiga desimal, atau `None` bila tidak ada elemen.", ST("hamming_akurasi", "y_benar, y_pred"), PX("""
assert hamming_akurasi([[1, 0], [0, 1]], [[1, 1], [0, 1]]) == 0.75
assert hamming_akurasi([], []) is None
assert hamming_akurasi([[1, 1]], [[0, 0]]) == 0.0
assert hamming_akurasi([[1, 0, 1]], [[1, 0, 1]]) == 1.0
"""), "Hitung elemen yang cocok lalu bagi dengan jumlah semua elemen.", X(A3)),
        E("H1-03-1-ex4", "menantang", "Tulis fungsi `kardinalitas_label(y)` yang mengembalikan rata rata jumlah label bernilai satu per baris dibulatkan tiga desimal, atau `None` bila `y` kosong.", ST("kardinalitas_label", "y"), PX("""
assert kardinalitas_label([[1, 1, 0], [0, 0, 0]]) == 1.0
assert kardinalitas_label([]) is None
assert kardinalitas_label([[1, 1]]) == 2.0
assert kardinalitas_label([[1, 0], [1, 0], [0, 0]]) == 0.667
"""), "Jumlahkan tiap baris, lalu rata ratakan.", X(A4)),
    ],
    [
        M("Memilih algoritma sebelum menyepakati keputusan dan tindakan yang tersedia.", "Tuliskan keputusan, pelaku, tindakan, dan kapasitas terlebih dahulu."),
        M("Membagi target kontinu menjadi kelas tanpa mengukur kerugiannya.", "Bandingkan regresi dan klasifikasi pada ukuran yang sama dengan keputusan."),
        M("Menilai dengan akurasi keseluruhan saat kapasitas tindakan terbatas.", "Pakai presisi di k teratas dan jumlah kasus yang tertangkap dalam kapasitas."),
    ],
    [
        Q("Apa yang ditunjukkan AUC klasifikasi dan regresi waktu pada contoh pertama?", ["Keduanya menghasilkan urutan hampir identik pada data itu", "Regresi selalu jauh lebih baik", "Klasifikasi selalu jauh lebih baik", "Keduanya tidak berguna"], 0, "AUC sekitar nol koma delapan nol delapan dua lawan nol koma delapan nol delapan enam.", hint="Selisih kecil."),
        Q("Apa yang hilang bila target kontinu dibagi menjadi tiga kelas?", ["Informasi di dalam tiap kelas", "Semua informasi", "Tidak ada apa apa", "Hanya nama kolom"], 0, "Pada contoh, kerugiannya kecil untuk memilih puncak daftar, tetapi tidak nol untuk keputusan yang menghitung uang.", hint="Di dalam kelas."),
        Q("Mengapa recall label multilabel bisa lebih rendah daripada multikelas pada contoh?", ["Ambang nol koma lima jarang dilewati kategori yang jarang", "Multilabel selalu lebih buruk", "Data berbeda", "Recall tidak bisa dihitung"], 0, "Multilabel punya recall sekitar nol koma dua tujuh delapan lawan nol koma tiga tiga satu.", hint="Ambang."),
        Q("Apa batas atas kasus positif yang tertangkap bila kapasitas lima persen dan porsi positif nol koma dua delapan tiga?", ["Sekitar delapan belas persen", "Seratus persen", "Lima puluh persen", "Nol persen"], 0, "Lima persen dibagi nol koma dua delapan tiga memberi sekitar nol koma satu tujuh tujuh.", hint="Bagi kapasitas dengan porsi positif."),
        Q("Ukuran apa yang paling relevan saat hanya sebagian kecil kasus dapat ditindak?", ["Presisi di k teratas", "Akurasi keseluruhan", "Jumlah fitur", "Waktu pelatihan"], 0, "Yang menentukan nilai adalah kebersihan puncak daftar.", hint="Puncak daftar."),
    ],
    [
        "Mulai dari keputusan dan kapasitas, bukan dari algoritma.",
        "Klasifikasi dan regresi dapat menghasilkan urutan yang hampir sama, jadi bandingkan pada ukuran keputusan.",
        "Multilabel dan multikelas mengukur hal berbeda dan bergantung pada ambang.",
        "Kapasitas tindakan membatasi nilai, jadi ukur kualitas di puncak daftar.",
    ],
    [],
)

l2 = lesson(
    "H1-03-2",
    "Target, label, dan jendela waktu: apa yang sebenarnya diprediksi",
    35,
    [
        "Menunjukkan bahwa target pengganti yang mudah diukur dapat mengoptimalkan hal yang salah",
        "Mengukur bagaimana jendela waktu mengubah porsi positif dan nilai AUC tanpa mengubah pelanggannya",
        "Mengukur ketahanan model terhadap label yang salah dan menyebut batas simulasinya",
        "Mendeteksi kebocoran fitur dari selisih kinerja luring dan kinerja saat melayani"
    ],
    [
        tb("Target adalah janji", "Target adalah janji tentang apa yang diprediksi model. Setelah target ditetapkan, seluruh pelatihan mengoptimalkannya, termasuk bila target itu hanya pengganti dari hal yang sebenarnya penting. Pelajaran ini memeriksa tiga hal yang sering diputuskan terburu buru: apakah target mencerminkan tujuan, berapa panjang jendela waktunya, dan apakah label serta fiturnya jujur terhadap waktu."),
        tb("Pengganti yang mudah diukur", "Klik mudah dicatat, pembelian lebih jarang dan lebih lambat datang. Karena itu tim sering melatih model untuk memprediksi klik dan berharap pembelian ikut naik. Harapan itu benar sejauh klik dan pembelian berhubungan, dan tidak lebih. Untuk melihat seberapa jauh, kita latih dua model pada data yang sama, satu dengan klik sebagai target dan satu dengan pembelian."),
        CC(Y1, "Kode mensimulasikan empat puluh ribu tampilan produk. Peluang klik dipengaruhi daya tarik dan harga, sedangkan pembelian hanya terjadi pada klik dan dipengaruhi mutu serta harga. Dua model regresi logistik dilatih, satu pada klik dan satu pada pembelian, lalu keduanya diuji untuk dua target.", "target_pengganti.py"),
        tb("Membaca dua target", "Porsi klik adalah nol koma tiga satu sembilan, porsi pembelian nol koma nol tujuh lima, dan korelasi keduanya hanya nol koma empat satu enam. Model yang dilatih pada klik mencapai AUC klik nol koma delapan tetapi AUC pembelian nol koma tujuh empat delapan, dan pada lima persen teratas porsi pembeli nol koma dua lima dua. Model yang dilatih pada pembelian mencapai AUC pembelian nol koma delapan tiga lima, AUC klik hanya nol koma tujuh nol delapan, dan porsi pembeli di lima persen teratas nol koma empat satu satu."),
        tb("Akibatnya", "Melatih pada klik membuat lima persen teratas berisi pembeli sebanyak sekitar seperempat, sedangkan melatih pada pembelian menaikkannya menjadi sekitar empat persepuluh. Kenaikan itu bukan karena algoritma lebih baik, melainkan karena targetnya sesuai tujuan. Sebaliknya, model pembelian lebih buruk untuk memprediksi klik, dan itu wajar karena ia tidak dilatih untuk itu."),
        tb("Kapan pengganti boleh dipakai", "Target pengganti sah dipakai bila pembelian terlalu jarang untuk dilatih atau terlalu lambat untuk diukur. Syaratnya: ukur hubungan pengganti dengan tujuan, jangan mengandalkan asumsi, dan tetap laporkan ukuran pada tujuan sebenarnya. Pada contoh ini, hubungan itu lemah, dan hasilnya terlihat di angka pembeli teratas."),
        tb("Jendela waktu", "Banyak target mengandung jendela waktu: memesan dalam tujuh hari, tiga puluh hari, atau sembilan puluh hari. Panjang jendela mengubah porsi positif dan juga seberapa sulit tugasnya. Jendela pendek memberi sedikit positif, sedangkan jendela panjang memberi banyak positif tetapi menunda umpan balik."),
        CC(Y2, "Kode memakai waktu pesan ulang simulasi yang sama untuk membuat lima target dengan jendela tujuh, empat belas, tiga puluh, enam puluh, dan sembilan puluh hari, melatih satu model untuk tiap jendela, lalu menghitung porsi positif dan AUC. Terakhir, model tiga puluh hari dan model tujuh hari diuji pada label tujuh hari.", "jendela_waktu.py"),
        tb("Membaca jendela", "Porsi positif naik dari nol koma dua sembilan pada tujuh hari ke nol koma empat enam delapan, nol koma enam delapan tiga, nol koma delapan tiga sembilan, dan nol koma sembilan nol sembilan pada sembilan puluh hari. AUC ikut naik dari nol koma tujuh empat sembilan ke nol koma tujuh enam lima dua, nol koma delapan nol delapan dua, nol koma delapan lima empat tujuh, dan nol koma delapan delapan tujuh satu. Model tiga puluh hari yang diuji pada label tujuh hari mendapat AUC nol koma tujuh empat delapan delapan, hampir sama dengan model tujuh hari sendiri, nol koma tujuh empat sembilan."),
        tb("Jangan membandingkan AUC lintas jendela", "AUC yang naik tidak berarti model makin pintar. Pelanggan dan modelnya sama, yang berubah hanya definisi positif. Pada jendela panjang, hampir semua pelanggan menjadi positif sehingga tugasnya sendiri berbeda. Membandingkan model dengan jendela berbeda melalui AUC adalah salah baca. Bandingkan hanya pada jendela yang sama, yaitu yang dipakai keputusan."),
        tb("Memilih jendela", "Jendela dipilih dari keputusan: kapan tindakan dilakukan dan kapan hasilnya dapat dinilai. Bila tim menghubungi pelanggan sekali sebulan, jendela tiga puluh hari wajar. Bila umpan balik baru datang setelah sembilan puluh hari, model hanya dapat dievaluasi dengan jeda itu, sehingga jendela panjang berarti perbaikan berjalan lambat."),
        tb("Label yang salah", "Label dalam praktik tidak sempurna: pelanggan salah dicatat, tiket salah diberi kategori, atau pesanan dibatalkan setelah dihitung. Untuk melihat akibatnya, kita membalik sebagian label latih secara acak lalu menguji pada label bersih. Ini simulasi sederhana: pembalikan acak dan tidak bergantung fitur, jenis kesalahan yang paling jinak."),
        CC(Y3, "Kode membalik label latih pada porsi nol, sepuluh, dua puluh, tiga puluh, dan empat puluh persen. Untuk tiap porsi, regresi logistik dan boosting dilatih tiga kali dengan pembalikan berbeda, lalu diuji pada label bersih. Angkanya adalah rata rata tiga ulangan.", "label_salah.py"),
        tb("Membaca label salah", "Regresi logistik hampir tidak terpengaruh: AUC dari nol koma delapan nol delapan dua turun hanya ke nol koma delapan nol enam sembilan pada tiga puluh persen dan nol koma tujuh sembilan sembilan tiga pada empat puluh persen. Boosting lebih rentan: dari nol koma delapan nol satu sembilan ke nol koma tujuh sembilan nol empat pada dua puluh persen, nol koma tujuh tujuh empat empat pada tiga puluh persen, dan nol koma tujuh dua empat pada empat puluh persen."),
        tb("Batas contoh label", "Ketahanan regresi logistik di sini datang dari modelnya yang sederhana dan pembalikannya yang acak. Pada data nyata, label salah sering sistematis, misalnya kategori tertentu lebih sering salah dicatat, dan itu lebih merusak. Angka di atas menunjukkan bahwa kerentanan ada dan berbeda antar model, bukan bahwa sepuluh persen label salah selalu aman."),
        tb("Fitur yang berasal dari masa depan", "Kesalahan target yang paling licik adalah kebocoran: fitur yang berisi informasi dari setelah saat prediksi. Contohnya total pesanan sampai akhir periode, yang sudah memuat pesanan di jendela yang mau diprediksi. Di data latih fitur itu tersedia lengkap, sedangkan saat melayani ia belum ada."),
        CC(Y4, "Kode membuat dua versi fitur pesanan: total sampai akhir periode, yang ikut menghitung pesanan di jendela, dan pesanan sebelum saat prediksi. Model pertama dilatih dengan fitur bocor lalu diuji dengan fitur bocor, dan juga dengan fitur sah seperti saat melayani. Model kedua dilatih dengan fitur sah.", "kebocoran_fitur.py"),
        tb("Membaca kebocoran", "Uji luring dengan fitur bocor memberi AUC nol koma sembilan tiga empat dua, tampak luar biasa. Begitu fitur diganti dengan versi yang tersedia saat melayani, AUC jatuh ke nol koma tujuh empat dua sembilan. Model yang dilatih dengan fitur sah mendapat nol koma delapan nol delapan dua. Koefisien fitur bocor sekitar satu koma enam lima, sedangkan koefisien fitur sah sekitar nol, yang berarti pesanan sebelumnya hampir tidak informatif di data ini."),
        tb("Tanda tanda kebocoran", "Dua tanda: kinerja luring terlalu bagus untuk masalah semacam itu, dan satu fitur mendominasi model. Pemeriksaan yang murah adalah menuliskan untuk tiap fitur kapan nilainya tersedia, lalu menolak fitur yang waktunya setelah saat prediksi. Pemeriksaan paling kuat adalah membandingkan kinerja luring dengan kinerja saat melayani pada beberapa hari pertama."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, kekuatan kebocoran dan hubungan klik dengan pembelian adalah angka yang saya pilih, dan dalam data nyata kebocoran bisa jauh lebih halus, misalnya lewat stempel waktu atau ID yang berkorelasi dengan hasil."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melatih pada pengganti tanpa mengukur hubungannya dengan tujuan; membandingkan AUC antar jendela berbeda; mengabaikan jenis kesalahan label; dan memakai fitur yang waktunya tidak tersedia saat prediksi."),
        tb("Ringkasan pelajaran", "Target menentukan apa yang dioptimalkan, jendela mengubah porsi positif dan nilai AUC, model berbeda berbeda ketahanannya terhadap label salah, dan kebocoran tampak sebagai kinerja luring yang terlalu bagus dibanding saat melayani."),
        E("H1-03-2-ex1", "mudah", "Tulis fungsi `label_jendela(hari_pesan, jendela)` yang mengembalikan daftar nol dan satu. Elemen `None` berarti pelanggan tidak memesan dan berlabel nol. Selain itu label satu bila hari pesan kurang dari atau sama dengan `jendela`.", ST("label_jendela", "hari_pesan, jendela"), PX("""
assert label_jendela([3, None, 40, 30], 30) == [1, 0, 0, 1]
assert label_jendela([], 5) == []
assert label_jendela([5], 4) == [0]
assert label_jendela([None, None], 90) == [0, 0]
"""), "Periksa None lebih dulu, lalu bandingkan dengan jendela.", X(B1)),
        E("H1-03-2-ex2", "mudah", "Tulis fungsi `fitur_sah(waktu_fitur, t_prediksi)` yang mengembalikan daftar boolean: benar bila waktu fitur kurang dari atau sama dengan `t_prediksi`.", ST("fitur_sah", "waktu_fitur, t_prediksi"), PX("""
assert fitur_sah([1, 5, 10], 5) == [True, True, False]
assert fitur_sah([], 3) == []
assert fitur_sah([4], 3) == [False]
assert fitur_sah([0, 0], 0) == [True, True]
"""), "Bandingkan tiap waktu dengan saat prediksi.", X(B2)),
        E("H1-03-2-ex3", "sedang", "Tulis fungsi `balik_label(y, idx_flip)` yang mengembalikan salinan `y` dengan nilai pada indeks di `idx_flip` dibalik, yaitu nol menjadi satu dan satu menjadi nol. Jangan ubah daftar asli.", ST("balik_label", "y, idx_flip"), PX("""
assert balik_label([0, 1, 1], [0, 2]) == [1, 1, 0]
assert balik_label([1], []) == [1]
y = [0, 0]
balik_label(y, [0])
assert y == [0, 0]
assert balik_label([1, 1], [0, 1]) == [0, 0]
"""), "Bangun daftar baru dengan indeks dan nilai.", X(B3)),
        E("H1-03-2-ex4", "menantang", "Tulis fungsi `korelasi(x, y)` yang mengembalikan korelasi Pearson dibulatkan tiga desimal. Kembalikan `None` bila panjang kurang dari dua atau salah satu variansnya nol.", ST("korelasi", "x, y"), PX("""
assert korelasi([1, 2, 3], [2, 4, 7]) == 0.993
assert korelasi([1, 1], [1, 2]) is None
assert korelasi([1], [1]) is None
assert korelasi([1, 2, 3], [3, 2, 1]) == -1.0
"""), "Hitung jumlah hasil kali simpangan dan bagi dengan akar hasil kali jumlah kuadrat simpangan.", X(B4)),
    ],
    [
        M("Melatih pada target pengganti tanpa mengukur hubungannya dengan tujuan.", "Ukur korelasi pengganti dengan tujuan dan laporkan ukuran pada tujuan sebenarnya."),
        M("Membandingkan AUC antar model dengan jendela berbeda.", "Bandingkan hanya pada jendela yang dipakai keputusan."),
        M("Memakai fitur yang nilainya baru tersedia setelah saat prediksi.", "Tuliskan waktu tersedianya tiap fitur dan bandingkan kinerja luring dengan saat melayani."),
    ],
    [
        Q("Apa yang ditunjukkan porsi pembeli di lima persen teratas pada dua model?", ["Melatih pada pembelian menangkap lebih banyak pembeli daripada melatih pada klik", "Klik selalu lebih baik", "Tidak ada bedanya", "Model tidak bisa diuji"], 0, "Porsinya sekitar nol koma empat satu satu lawan nol koma dua lima dua.", hint="Bandingkan dua angka."),
        Q("Mengapa AUC naik ketika jendela dipanjangkan padahal modelnya sama?", ["Definisi positif berubah, bukan modelnya", "Model belajar sendiri", "Data bertambah", "Itu kesalahan hitung"], 0, "AUC naik dari sekitar nol koma tujuh empat sembilan ke nol koma delapan delapan tujuh satu.", hint="Definisi."),
        Q("Model mana yang lebih rentan pada label yang dibalik acak dalam simulasi?", ["Boosting", "Regresi logistik", "Keduanya sama", "Tidak ada"], 0, "Boosting turun ke sekitar nol koma tujuh dua empat pada empat puluh persen, regresi logistik hanya ke nol koma tujuh sembilan sembilan tiga.", hint="Model sederhana."),
        Q("Apa tanda kebocoran yang paling jelas pada contoh?", ["AUC luring jauh lebih tinggi daripada saat melayani", "AUC rendah", "Model lambat", "Fitur sedikit"], 0, "Sekitar nol koma sembilan tiga empat dua lawan nol koma tujuh empat dua sembilan.", hint="Dua angka."),
        Q("Apa pemeriksaan murah untuk mencegah kebocoran?", ["Menuliskan waktu tersedianya tiap fitur", "Menambah fitur", "Memperbesar model", "Mengganti metrik"], 0, "Fitur yang waktunya setelah saat prediksi ditolak.", hint="Waktu."),
    ],
    [
        "Target pengganti mudah dipakai, tetapi ukur hubungannya dengan tujuan.",
        "Jendela mengubah porsi positif dan AUC, jadi bandingkan hanya pada jendela yang sama.",
        "Model berbeda berbeda ketahanannya terhadap label salah.",
        "Kebocoran tampak sebagai kinerja luring yang terlalu bagus dibanding saat melayani.",
    ],
    [],
)

l3 = lesson(
    "H1-03-3",
    "Banyak tujuan, biaya, dan keputusan: dari skor ke tindakan",
    35,
    [
        "Menggabungkan beberapa prediksi dan nilai uang menjadi satu skor keputusan dan membandingkannya dengan memakai satu tujuan saja",
        "Menentukan jumlah kasus yang ditindak dari biaya tindakan dan nilai harapan",
        "Menghitung kompromi antara cakupan otomatis dan akurasi saat model boleh abstain",
        "Menyusun aturan pemilihan framing yang tertulis dan dapat diuji"
    ],
    [
        tb("Dari prediksi ke keputusan", "Prediksi bukan keputusan. Keputusan menggabungkan prediksi dengan nilai, biaya, dan kapasitas. Pelajaran ini mengerjakan tiga bentuk penggabungan: beberapa prediksi dalam satu skor, biaya tindakan yang menentukan berapa banyak kasus ditindak, dan pilihan untuk menyerahkan kasus yang meragukan kepada manusia. Terakhir, aturan pemilihan framing ditulis sebagai fungsi agar dapat diuji."),
        tb("Dua tujuan dalam satu daftar", "Bayangkan daftar produk yang akan ditampilkan kepada pengguna. Ada peluang klik, peluang beli bila diklik, dan margin bila terbeli. Model terpisah untuk tiap kuantitas dapat dibuat, tetapi daftar hanya satu, jadi harus ada cara menggabungkannya. Pilihan paling sederhana adalah mengurutkan menurut satu kuantitas, yang berarti mengabaikan yang lain."),
        CC(Z1, "Kode membuat empat ribu kandidat dengan peluang klik, peluang beli, dan margin, lalu memilih dua ratus teratas dengan empat aturan urutan: menurut klik saja, menurut beli saja, menurut hasil kali klik beli dan margin, dan menurut hasil kali klik dan beli. Nilai harapan nyata dihitung dari peluang sebenarnya, sedangkan pengurutan memakai taksiran yang diberi kebisingan.", "banyak_tujuan.py"),
        tb("Membaca empat aturan", "Urut klik saja menghasilkan nilai harapan sekitar nol koma sembilan juta rupiah, urut beli saja sekitar satu koma tiga juta, hasil kali klik dan beli sekitar satu koma delapan juta, dan hasil kali klik, beli, dan margin sekitar dua koma empat juta. Pilihan sempurna, yang tahu peluang sebenarnya, mencapai sekitar dua koma lima juta."),
        tb("Apa yang diwakili angka itu", "Kandidat yang dipilih menurut klik punya rata rata klik nol koma tujuh nol dua tetapi rata rata beli hanya nol koma satu enam sembilan. Yang dipilih menurut beli punya rata rata beli nol koma enam tiga empat dan klik nol koma dua empat empat. Hasil kali ketiganya menyeimbangkan, dengan rata rata klik nol koma empat enam delapan dan beli nol koma empat empat satu. Korelasi antara klik dan beli di antara kandidat negatif, sekitar nol koma satu lima, jadi satu tujuan saja mengorbankan yang lain."),
        tb("Mengapa hasil kali", "Hasil kali adalah nilai harapan bila pembelian hanya terjadi setelah klik: peluang klik kali peluang beli bila diklik kali margin. Aturan ini bukan trik, melainkan ringkasan dari rantai kejadian. Syaratnya, peluang peluang itu cukup terkalibrasi; bila tidak, hasil kali memperbesar kesalahan kedua taksiran sekaligus."),
        tb("Biaya tindakan dan jumlah kasus", "Pertanyaan berikutnya adalah berapa banyak kasus yang ditindak. Bila setiap tindakan punya biaya, kasus layak ditindak selama nilai harapannya lebih besar dari biaya. Dengan kasus diurutkan dari nilai terbesar, nilai bersih kumulatif naik lalu turun, dan titik tertingginya adalah jumlah optimal."),
        CC(Z2, "Kode mensimulasikan lima ribu pelanggan dengan peluang memesan dan nilai harapan enam puluh ribu rupiah kali peluang itu. Biaya satu kontak dua belas ribu rupiah. Pelanggan diurutkan menurut skor yang berkebisingan, lalu nilai bersih kumulatif dihitung untuk beberapa jumlah kontak.", "jumlah_kontak.py"),
        tb("Membaca kurva nilai", "Nilai harapan rata rata satu kontak sekitar enam belas ribu delapan ratus rupiah, lebih besar dari biaya, tetapi tidak semua pelanggan layak dihubungi. Nilai bersih naik dari sekitar tujuh koma lima juta untuk dua ratus lima puluh kontak ke sekitar tiga puluh tiga juta untuk dua ribu kontak, lalu turun ke sekitar dua puluh empat juta bila semua lima ribu dihubungi. Titik optimal ada di sekitar dua ribu delapan ratus tujuh puluh empat kontak dengan nilai sekitar tiga puluh lima koma tujuh juta."),
        tb("Apa artinya", "Menghubungi semua pelanggan menghasilkan sekitar sepertiga lebih rendah daripada menghubungi hanya yang layak. Kurvanya datar di dekat puncak, jadi tidak perlu tepat di dua ribu delapan ratus tujuh puluh empat, dan selisih kecil di sekitarnya tidak berarti. Angka ini bergantung pada nilai dan biaya yang saya asumsikan, sehingga pada praktiknya keduanya harus diperkirakan dan diuji kepekaannya."),
        tb("Boleh abstain", "Pada sebagian keputusan, model boleh menolak memutuskan dan menyerahkan kasus kepada manusia. Kompromi ini punya dua sisi: makin tinggi batas keyakinan, makin sedikit kasus yang diputuskan otomatis dan makin akurat yang diputuskan, tetapi makin banyak kasus yang memerlukan peninjau berbiaya."),
        CC(Z3, "Kode melatih regresi logistik, menghitung keyakinan sebagai peluang yang lebih besar dari peluang kelas, lalu untuk beberapa batas keyakinan menghitung cakupan otomatis, akurasi di dalam cakupan, dan biaya per tiket bila salah keputusan bernilai dua puluh ribu rupiah dan tinjau manual tiga ribu rupiah.", "abstain_dan_biaya.py"),
        tb("Membaca kompromi", "Pada batas nol koma lima, cakupan seratus persen, akurasi nol koma tujuh empat delapan, dan biaya per tiket lima ribu tiga puluh enam rupiah. Pada batas nol koma tujuh, cakupan nol koma enam nol empat, akurasi nol koma delapan tiga delapan, dan biaya tiga ribu seratus empat puluh delapan. Pada batas nol koma delapan, cakupan nol koma tiga sembilan satu, akurasi nol koma delapan sembilan satu, dan biaya dua ribu enam ratus tujuh puluh enam. Pada batas nol koma sembilan, cakupan nol koma satu tujuh satu, akurasi nol koma sembilan empat empat, dan biaya dua ribu enam ratus tujuh puluh delapan."),
        tb("Apa yang dipilih", "Biaya terendah ada di batas nol koma delapan dan nol koma sembilan dengan selisih dua rupiah, jadi keduanya praktis sama, dan biaya turun sekitar empat puluh tujuh persen dari tanpa abstain. Akurasi yang tampak mengesankan di batas tinggi hanya berlaku untuk cakupan kecil. Karena itu, laporkan cakupan dan akurasi bersamaan, dan pilih batas dari biaya, bukan dari akurasi tertinggi."),
        tb("Aturan framing yang tertulis", "Semua pilihan di modul ini dapat dirangkum dalam aturan yang tertulis: jika kapasitas terbatas, framing peringkat; jika target kontinu dan keputusan memakai nilai, regresi; jika satu kategori dari banyak, klasifikasi multikelas; selain itu klasifikasi biner. Aturan seperti ini bukan hukum, tetapi titik awal yang dapat diperdebatkan dan diuji ulang."),
        CC(Z4, "Kode menuliskan aturan pemilihan framing sebagai fungsi, lalu menerapkannya pada empat kasus layanan: urutan pelanggan dengan kuota, prakiraan nilai pesanan, tiket mendesak atau bukan, dan kategori tunggal tiket.", "aturan_framing.py"),
        tb("Membaca aturan", "Aturan memberi peringkat untuk kuota pelanggan, regresi untuk nilai pesanan, klasifikasi biner untuk tiket mendesak, dan klasifikasi multikelas untuk kategori tunggal. Urutan pemeriksaan penting: kapasitas diperiksa lebih dulu, jadi kasus yang punya kapasitas terbatas dan target kontinu mendapat peringkat, bukan regresi."),
        tb("Mencatat asumsi", "Setiap framing membawa asumsi: kalibrasi yang cukup, biaya dan nilai yang stabil, kapasitas yang tidak berubah, dan jendela yang sesuai umpan balik. Tuliskan asumsi itu bersama framing, dan tentukan tanda tanda bahwa asumsi sudah tidak berlaku, misalnya biaya kontak naik atau kapasitas tim berubah."),
        tb("Menguji framing dengan murah", "Sebelum membangun, bandingkan dua atau tiga framing pada data sederhana dengan ukuran yang sama dengan keputusan, seperti yang dilakukan pada modul ini. Bila hasilnya hampir sama, pilih yang paling mudah dijelaskan dan dipantau. Bila berbeda jelas, pilih menurut ukuran keputusan dan catat alasannya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, peluang dan margin dibuat dengan sebaran yang saya pilih, nilai dan biaya adalah angka rekaan, dan kebisingan taksiran saya tambahkan agar urutan tidak sempurna. Hasil pada data nyata dapat berbeda, terutama bila peluang tidak terkalibrasi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: mengurutkan menurut satu tujuan saja padahal keputusan memuat beberapa; menindak semua kasus yang nilainya positif tanpa menghitung biaya; melaporkan akurasi tanpa cakupan; dan memilih framing tanpa menuliskan asumsinya."),
        tb("Ringkasan pelajaran", "Keputusan menggabungkan prediksi, nilai, dan biaya. Hasil kali peluang dan margin mengurutkan lebih baik daripada satu tujuan. Jumlah tindakan optimal ditentukan oleh biaya. Abstain menukar cakupan dengan akurasi. Aturan framing yang tertulis dapat diuji dan diperdebatkan."),
        E("H1-03-3-ex1", "mudah", "Tulis fungsi `skor_gabungan(p1, p2, m)` yang mengembalikan daftar hasil kali `p1 * p2 * m` per posisi, tiap nilai dibulatkan tiga desimal.", ST("skor_gabungan", "p1, p2, m"), PX("""
assert skor_gabungan([0.5, 0.2], [0.4, 0.5], [100, 10]) == [20.0, 1.0]
assert skor_gabungan([], [], []) == []
assert skor_gabungan([0.333], [0.333], [1]) == [0.111]
assert skor_gabungan([1], [1], [0]) == [0.0]
"""), "Kalikan tiga elemen dengan zip dan bulatkan.", X(C1)),
        E("H1-03-3-ex2", "sedang", "Tulis fungsi `k_terbaik(nilai, biaya)` yang mengurutkan `nilai` menurun, menjumlahkan `nilai - biaya` secara kumulatif, dan mengembalikan jumlah k yang membuat total kumulatif terbesar. Kembalikan nol bila tidak ada total yang positif, dan pilih k lebih kecil bila ada total sama.", ST("k_terbaik", "nilai, biaya"), PX("""
assert k_terbaik([100, 50, 10, 5], 20) == 2
assert k_terbaik([5, 3], 20) == 0
assert k_terbaik([30, 30], 20) == 2
assert k_terbaik([], 1) == 0
"""), "Perbarui jawaban hanya bila total kumulatif lebih besar dari yang terbaik sejauh ini.", X(C2)),
        E("H1-03-3-ex3", "sedang", "Tulis fungsi `akurasi_dengan_abstain(y, p, konf, batas)` yang menghitung cakupan, yaitu porsi indeks dengan `konf >= batas`, dan akurasi di dalam cakupan, masing masing dibulatkan tiga desimal. Kembalikan pasangan `(cakupan, akurasi)`. Bila tidak ada kasus dalam cakupan kembalikan `(0.0, None)`.", ST("akurasi_dengan_abstain", "y, p, konf, batas"), PX("""
assert akurasi_dengan_abstain([1, 0, 1, 0], [1, 0, 0, 0], [0.9, 0.8, 0.6, 0.55], 0.7) == (0.5, 1.0)
assert akurasi_dengan_abstain([1], [1], [0.5], 0.9) == (0.0, None)
assert akurasi_dengan_abstain([1, 0], [1, 1], [0.9, 0.9], 0.5) == (1.0, 0.5)
assert akurasi_dengan_abstain([1, 1, 1], [1, 1, 0], [0.9, 0.9, 0.9], 0.9) == (1.0, 0.667)
"""), "Pilih indeks dengan keyakinan cukup, lalu hitung akurasi hanya pada indeks itu.", X(C3)),
        E("H1-03-3-ex4", "menantang", "Tulis fungsi `pilih_framing(kapasitas_terbatas, target_kontinu, satu_dari_banyak)` yang mengembalikan salah satu dari `\"peringkat\"`, `\"regresi\"`, `\"klasifikasi multikelas\"`, dan `\"klasifikasi biner\"`. Periksa dalam urutan itu dan kembalikan yang pertama yang berlaku. Bila tidak ada yang berlaku kembalikan `\"klasifikasi biner\"`.", ST("pilih_framing", "kapasitas_terbatas, target_kontinu, satu_dari_banyak"), PX("""
assert pilih_framing(True, True, True) == "peringkat"
assert pilih_framing(False, True, False) == "regresi"
assert pilih_framing(False, False, True) == "klasifikasi multikelas"
assert pilih_framing(False, False, False) == "klasifikasi biner"
"""), "Tulis rangkaian if berurutan sesuai urutan pemeriksaan.", X(C4)),
    ],
    [
        M("Mengurutkan menurut satu tujuan padahal keputusan memuat beberapa.", "Gabungkan peluang dan nilai menjadi nilai harapan per kasus."),
        M("Menindak semua kasus yang nilai harapannya positif tanpa melihat kurva kumulatif.", "Urutkan kasus, hitung nilai bersih kumulatif, dan pilih titik tertinggi."),
        M("Melaporkan akurasi tanpa cakupan saat model boleh abstain.", "Laporkan cakupan, akurasi, dan biaya per kasus bersamaan."),
    ],
    [
        Q("Mengapa satu tujuan saja mengorbankan yang lain pada contoh banyak tujuan?", ["Klik dan beli berkorelasi negatif di antara kandidat", "Margin selalu nol", "Model rusak", "Datanya kecil"], 0, "Korelasinya sekitar minus nol koma satu lima, dan urut klik saja menghasilkan beli rata rata rendah.", hint="Korelasi."),
        Q("Aturan urutan apa yang mendekati pilihan sempurna pada contoh?", ["Hasil kali klik, beli, dan margin", "Klik saja", "Beli saja", "Acak"], 0, "Nilainya sekitar dua koma empat juta lawan dua koma lima juta untuk pilihan sempurna.", hint="Nilai harapan."),
        Q("Mengapa menghubungi semua pelanggan lebih rendah nilainya?", ["Sebagian pelanggan bernilai harapan di bawah biaya kontak", "Biaya kontak nol", "Semua pelanggan sama", "Pelanggan tidak bisa dihubungi"], 0, "Nilai bersih turun dari sekitar tiga puluh lima koma tujuh juta ke sekitar dua puluh empat juta.", hint="Kurva."),
        Q("Mengapa akurasi di batas keyakinan tinggi tidak boleh dilaporkan sendirian?", ["Ia hanya berlaku untuk cakupan kecil", "Ia selalu salah", "Ia tidak bisa dihitung", "Batas tidak berpengaruh"], 0, "Pada batas nol koma sembilan akurasi sekitar nol koma sembilan empat empat dengan cakupan sekitar nol koma satu tujuh satu.", hint="Cakupan."),
        Q("Mengapa urutan pemeriksaan pada aturan framing penting?", ["Kasus dengan beberapa sifat harus mendapat satu jawaban yang konsisten", "Urutan tidak penting", "Agar kode lebih panjang", "Agar akurasi naik"], 0, "Kapasitas diperiksa lebih dulu sehingga kasus berkapasitas terbatas dan target kontinu mendapat peringkat.", hint="Satu jawaban."),
    ],
    [
        "Gabungkan prediksi dan nilai menjadi nilai harapan sebelum mengurutkan.",
        "Jumlah tindakan optimal ditentukan oleh biaya dan kurva nilai kumulatif.",
        "Abstain menukar cakupan dengan akurasi, jadi laporkan keduanya.",
        "Aturan framing yang tertulis dapat diuji, diperdebatkan, dan diperbarui.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 1"}, {"book": "Machine Learning Yearning (Andrew Ng)", "chapters": "bab 1 sampai 4"}]
write_module("H1", 3, "Framing masalah ML", 105, [
    "Memilih jenis tugas dari keputusan dan kapasitas dengan membandingkan framing memakai angka",
    "Menentukan target, jendela waktu, dan fitur yang jujur terhadap waktu prediksi",
    "Menggabungkan beberapa tujuan, biaya, dan opsi abstain menjadi aturan keputusan yang tertulis"
], [l1, l2, l3], video, REF)
