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

X1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1, 8000)\nXte, yte = buat_tiket(2, 8000)\nmodel = [\n    ("regresi logistik", LogisticRegression(max_iter=1000), 3),\n    ("pohon kedalaman tiga", DecisionTreeClassifier(max_depth=3, random_state=0), 3),\n    ("boosting dua puluh pohon", GradientBoostingClassifier(n_estimators=20, random_state=0), 20 * 3),\n    ("boosting seratus pohon", GradientBoostingClassifier(n_estimators=100, random_state=0), 100 * 3),\n    ("boosting lima ratus pohon kedalaman lima", GradientBoostingClassifier(n_estimators=500, max_depth=5, random_state=0), 500 * 5),\n]\nnilai_poin, biaya_op = 40000.0, 25.0\nprint("anggaran operasi per prediksi sebagai pengganti latensi, nilai per poin akurasi", nilai_poin, "biaya per operasi", biaya_op)\nfor nama, m, ops in model:\n    m.fit(Xtr, ytr)\n    acc = float((m.predict(Xte) == yte).mean())\n    print(nama, "akurasi", round(acc, 4), "operasi", ops, "utilitas", round(acc * 100 * nilai_poin - ops * biaya_op))\n'
X2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1, 8000, dasar=-2.0)\nXte, yte = buat_tiket(2, 8000, dasar=-2.0)\nm = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\np = m.predict_proba(Xte)[:, 1]\nth = np.unique(np.round(p, 2))\nbest = {}\nfor t in th:\n    pred = p >= t\n    tp = int((pred & (yte == 1)).sum())\n    fp = int((pred & (yte == 0)).sum())\n    fn = int(((~pred) & (yte == 1)).sum())\n    prec = tp / max(tp + fp, 1)\n    rec = tp / max(tp + fn, 1)\n    f1 = 2 * prec * rec / max(prec + rec, 1e-9)\n    biaya = fn * 50000 + fp * 2000\n    for nama, val in (("F satu", f1), ("recall dengan presisi minimal nol koma empat", rec if prec >= 0.4 else -1), ("biaya", -biaya)):\n        if nama not in best or val > best[nama][0]:\n            best[nama] = (val, t, prec, rec)\nprint("satu model, tiga pemangku kepentingan dengan metrik berbeda memilih ambang berbeda")\nfor nama, (val, t, prec, rec) in best.items():\n    print(nama, "ambang", round(float(t), 2), "presisi", round(prec, 3), "recall", round(rec, 3))\n'
X3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nr = np.random.default_rng(3)\nn_uji = 1000\ntrue_acc = 0.70\nprint("seratus model sama baiknya, akurasi sebenarnya", true_acc, "dievaluasi pada uji berukuran", n_uji)\nfor K in (1, 10, 100):\n    sel = []\n    for k in range(300):\n        acc = r.binomial(n_uji, true_acc, K) / n_uji\n        i = int(np.argmax(acc))\n        baru = r.binomial(n_uji, true_acc) / n_uji\n        sel.append((acc[i], baru))\n    sel = np.array(sel)\n    print("jumlah model dicoba", K, "akurasi terbaik di uji rata rata", round(float(sel[:, 0].mean()), 4), "akurasi pada uji baru rata rata", round(float(sel[:, 1].mean()), 4))\n'
X4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1, 8000, dasar=-3.0, kuat_a=1.2)\nXte, yte = buat_tiket(2, 8000, dasar=-3.0, kuat_a=1.2)\nmodel = [("logistik", LogisticRegression(max_iter=1000)), ("pohon tiga", DecisionTreeClassifier(max_depth=3, random_state=0)), ("pohon delapan", DecisionTreeClassifier(max_depth=8, random_state=0)), ("boosting", GradientBoostingClassifier(random_state=0)), ("boosting dalam", GradientBoostingClassifier(n_estimators=300, max_depth=5, random_state=0))]\nhasil = []\nfor nama, m in model:\n    m.fit(Xtr, ytr)\n    p = m.predict_proba(Xte)[:, 1]\n    auc = roc_auc_score(yte, p)\n    th = 2000 / 52000\n    pred = p >= th\n    biaya = (int(((~pred) & (yte == 1)).sum()) * 50000 + int((pred & (yte == 0)).sum()) * 2000) / len(yte)\n    hasil.append((nama, auc, biaya))\nra = np.argsort(np.argsort([-h[1] for h in hasil])) + 1\nrb = np.argsort(np.argsort([h[2] for h in hasil])) + 1\nprint("peringkat menurut AUC dan menurut biaya per tiket pada ambang impas")\nfor (nama, auc, biaya), a, b in zip(hasil, ra, rb):\n    print(nama, "AUC", round(float(auc), 4), "peringkat", int(a), "biaya per tiket", round(float(biaya)), "peringkat", int(b))\n'
Y1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1, 8000)\nXb, yb = buat_tiket(2, 8000)\nm = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nprint("benchmark statis akurasi", round(float((m.predict(Xb) == yb).mean()), 4))\nfor minggu in (0, 4, 8, 12, 16, 20):\n    geser = 0.12 * minggu\n    kuat = max(0.5, 1.5 - 0.04 * minggu)\n    Xp, yp = buat_tiket(100 + minggu, 8000, geser=geser, kuat_a=kuat, dasar=-1.0 - 0.05 * minggu)\n    print("minggu", minggu, "geser sinyal", round(geser, 2), "kekuatan", round(kuat, 2), "akurasi produksi", round(float((m.predict(Xp) == yp).mean()), 4), "porsi positif", round(float(yp.mean()), 3))\n'
Y2 = '\nlatih = {"regresi logistik": 2e6, "boosting kecil": 15e6, "model besar": 400e6}\nper_req = {"regresi logistik": 0.05, "boosting kecil": 0.4, "model besar": 6.0}\nprint("biaya total dua belas bulan dalam juta rupiah menurut volume permintaan per bulan")\nfor vol in (1e5, 1e6, 1e7, 1e8):\n    baris = []\n    for nama in latih:\n        total = latih[nama] + per_req[nama] * vol * 12\n        baris.append(nama + " " + str(round(total / 1e6, 1)))\n    inf_share = [round(per_req[n] * vol * 12 / (latih[n] + per_req[n] * vol * 12), 3) for n in latih]\n    print("volume", int(vol), "; ".join(baris), "porsi biaya layanan", inf_share)\n'
Y3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nr = np.random.default_rng(5)\nT = 4000\ns = np.zeros(T)\nfor t in range(1, T):\n    s[t] = 0.9 * s[t - 1] + r.normal(0, 0.5)\ny = (r.random(T) < sig(1.5 * s - 0.3)).astype(int)\nprint("sinyal berautokorelasi tinggi, hasil bergantung pada nilai sinyal terkini; fitur telat k langkah")\nfor k in (0, 1, 3, 7, 14, 30):\n    x = s[: T - k] if k else s\n    yy = y[k:] if k else y\n    m = LogisticRegression(max_iter=1000).fit(x[:2000].reshape(-1, 1), yy[:2000])\n    p = m.predict_proba(x[2000:].reshape(-1, 1))[:, 1]\n    print("keterlambatan", k, "AUC", round(float(roc_auc_score(yy[2000:], p)), 4))\n'
Y4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\ndef minggu(k, n=3000):\n    return buat_tiket(700 + k, n, kuat_a=max(0.3, 1.5 - 0.06 * k), dasar=-1.0 - 0.03 * k)\nW = [minggu(k) for k in range(40)]\nprint("model dilatih pada data berlabel; label baru tersedia sesudah tunda minggu; diuji pada minggu tiga puluh sampai tiga puluh sembilan")\nfor tunda in (0, 2, 4, 8, 12):\n    akhir = 30 - tunda\n    X = np.vstack([W[j][0] for j in range(max(akhir - 8, 0), akhir)])\n    y = np.concatenate([W[j][1] for j in range(max(akhir - 8, 0), akhir)])\n    m = LogisticRegression(max_iter=1000).fit(X, y)\n    acc = np.mean([(m.predict(W[j][0]) == W[j][1]).mean() for j in range(30, 40)])\n    print("tunda label", tunda, "minggu, data latih sampai minggu", akhir, "akurasi", round(float(acc), 4))\n'
Z1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nr = np.random.default_rng(9)\nn = 40000\ng = (r.random(n) < 0.5).astype(int)\na = r.normal(0, 1, n) + 0.4 * g\nnoise = np.where(g == 1, 1.0, 0.6)\nb = r.normal(0, 1, n)\ny = (r.random(n) < sig(-1.0 + 1.2 * a + 0.5 * b)).astype(int)\nx1 = a + r.normal(0, noise)\nX = np.column_stack([x1, b])\nidx = np.arange(n) < 20000\nm = LogisticRegression(max_iter=1000).fit(X[idx], y[idx])\np = m.predict_proba(X[~idx])[:, 1]\nyt, gt = y[~idx], g[~idx]\nprint("dua wilayah, wilayah satu memiliki porsi positif lebih tinggi dan fitur lebih berisik")\nfor nama, gg in (("wilayah nol", 0), ("wilayah satu", 1)):\n    mk = gt == gg\n    pred = p[mk] >= 0.5\n    tpr = (pred & (yt[mk] == 1)).sum() / (yt[mk] == 1).sum()\n    fpr = (pred & (yt[mk] == 0)).sum() / (yt[mk] == 0).sum()\n    print(nama, "porsi positif", round(float(yt[mk].mean()), 3), "porsi ditandai", round(float(pred.mean()), 3), "TPR", round(float(tpr), 3), "FPR", round(float(fpr), 3), "AUC", round(float(roc_auc_score(yt[mk], p[mk])), 3))\n'
Z2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1, 8000)\nXte, yte = buat_tiket(2, 8000)\nlr = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\ngb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nprint("koefisien regresi logistik untuk tiga sinyal", [round(float(c), 3) for c in lr.coef_[0]])\nr = np.random.default_rng(1)\ndef perm(m, baseline):\n    out = []\n    for j in range(3):\n        d = []\n        for k in range(10):\n            X2 = Xte.copy()\n            X2[:, j] = r.permutation(X2[:, j])\n            d.append(baseline - roc_auc_score(yte, m.predict_proba(X2)[:, 1]))\n        out.append(round(float(np.mean(d)), 4))\n    return out\nprint("kepentingan permutasi, penurunan AUC: logistik", perm(lr, roc_auc_score(yte, lr.predict_proba(Xte)[:, 1])), "boosting", perm(gb, roc_auc_score(yte, gb.predict_proba(Xte)[:, 1])))\nx = np.array([[1.8, 0.9, 0.7]])\nkontrib = lr.coef_[0] * x[0]\nprint("satu tiket", x[0].tolist(), "kontribusi logit per sinyal", [round(float(c), 3) for c in kontrib], "peluang logistik", round(float(lr.predict_proba(x)[0, 1]), 3), "peluang boosting", round(float(gb.predict_proba(x)[0, 1]), 3))\n'
Z3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1, 8000)\nlr = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\ngb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nr = np.random.default_rng(2)\nXu, _ = buat_tiket(5, 3000)\nprint("uji perilaku pada tiga ribu tiket baru")\nfor nama, m in (("logistik", lr), ("boosting", gb)):\n    base = m.predict_proba(Xu)[:, 1]\n    inv = Xu.copy()\n    inv[:, 2] = inv[:, 2] + r.normal(0, 0.05, len(inv))\n    d_inv = np.abs(m.predict_proba(inv)[:, 1] - base)\n    naik = Xu.copy()\n    naik[:, 0] = naik[:, 0] + 0.5\n    turun = (m.predict_proba(naik)[:, 1] < base - 1e-9).mean()\n    mon = 0\n    grid = np.linspace(-3, 3, 61)\n    for i in range(100):\n        X1 = np.tile(Xu[i], (61, 1))\n        X1[:, 0] = grid\n        pr = m.predict_proba(X1)[:, 1]\n        mon += int((np.diff(pr) < -1e-9).any())\n    print(nama, "perubahan peluang maksimum saat sinyal ketiga diganggu kecil", round(float(d_inv.max()), 4), "rata rata", round(float(d_inv.mean()), 4), "porsi turun saat sinyal pertama naik", round(float(turun), 4), "kurva tidak monoton dari seratus tiket", mon)\n'
Z4 = '\nBOBOT = {"pemantauan sebaran masukan": 3, "jalur kembali ke versi lama": 3, "anggaran latensi tertulis": 2, "kontrak data dengan penyedia": 2, "pemeriksaan keadilan antar kelompok": 2, "penjelasan untuk keputusan penting": 1, "pemilik yang bertanggung jawab": 3, "rencana latih ulang": 2}\ncalon = {\n    "model tiket mendesak": {"pemantauan sebaran masukan": 1, "jalur kembali ke versi lama": 1, "anggaran latensi tertulis": 1, "kontrak data dengan penyedia": 0, "pemeriksaan keadilan antar kelompok": 0, "penjelasan untuk keputusan penting": 1, "pemilik yang bertanggung jawab": 1, "rencana latih ulang": 0},\n    "model prakiraan permintaan": {"pemantauan sebaran masukan": 1, "jalur kembali ke versi lama": 1, "anggaran latensi tertulis": 0, "kontrak data dengan penyedia": 1, "pemeriksaan keadilan antar kelompok": 0, "penjelasan untuk keputusan penting": 0, "pemilik yang bertanggung jawab": 1, "rencana latih ulang": 1},\n    "prototipe notebook riset": {k: 0 for k in BOBOT},\n}\ntotal = sum(BOBOT.values())\nprint("delapan butir berbobot, total bobot", total)\nfor nama, c in calon.items():\n    skor = sum(BOBOT[k] * v for k, v in c.items())\n    kosong = [k for k, v in c.items() if v == 0 and BOBOT[k] >= 3]\n    print(nama, "skor", skor, "persen", round(100 * skor / total, 1), "butir bobot tiga yang belum ada", kosong)\n'

A1 = """
def utilitas(akurasi, ops, nilai_per_poin, biaya_per_op):
    return round(akurasi * 100 * nilai_per_poin - ops * biaya_per_op, 2)
"""
A2 = """
def recall_pada_presisi(p, y, min_presisi):
    total = sum(y)
    if total == 0:
        return 0.0
    terbaik = 0.0
    for t in sorted(set(p)):
        tp = sum(1 for a, b in zip(p, y) if a >= t and b == 1)
        n = sum(1 for a in p if a >= t)
        if n and tp / n >= min_presisi:
            terbaik = max(terbaik, tp / total)
    return round(terbaik, 3)
"""
A3 = """
def kelebihan_pilihan(akurasi_uji, benar):
    if not akurasi_uji:
        return None
    return round(max(akurasi_uji) - benar, 3)
"""
A4 = """
def peringkat(skor):
    urut = sorted(range(len(skor)), key=lambda i: (-skor[i], i))
    hasil = [0] * len(skor)
    for r, i in enumerate(urut):
        hasil[i] = r + 1
    return hasil
"""
B1 = """
def selisih_benchmark(acc_bench, acc_prod):
    if not acc_prod:
        return None
    return round(acc_bench - sum(acc_prod) / len(acc_prod), 3)
"""
B2 = """
def biaya_komputasi(latih, per_req, volume, bulan):
    return latih + per_req * volume * bulan
"""
B3 = """
def pasangkan_lag(x, y, k):
    return [(x[i], y[i + k]) for i in range(len(x)) if i + k < len(y)]
"""
B4 = """
def data_berlabel(waktu, sekarang, tunda):
    return [i for i, w in enumerate(waktu) if w <= sekarang - tunda]
"""
C1 = """
def selisih_tpr(y, p, grup):
    def tpr(g):
        pos = [b for a, b, k in zip(y, p, grup) if k == g and a == 1]
        if not pos:
            return None
        return sum(pos) / len(pos)
    a, b = tpr("a"), tpr("b")
    if a is None or b is None:
        return None
    return round(a - b, 3)
"""
C2 = """
def gap_paritas(p, grup):
    def laju(g):
        v = [a for a, k in zip(p, grup) if k == g]
        if not v:
            return None
        return sum(v) / len(v)
    a, b = laju("a"), laju("b")
    if a is None or b is None:
        return None
    return round(a - b, 3)
"""
C3 = """
def uji_invarian(fungsi, x, idx, nilai_baru):
    y = list(x)
    y[idx] = nilai_baru
    return abs(fungsi(x) - fungsi(y)) < 1e-9
"""
C4 = """
def skor_kesiapan(centang, bobot):
    total = sum(bobot.values())
    if total == 0:
        return None
    ok = sum(bobot[k] for k, v in centang.items() if v and k in bobot)
    return round(100 * ok / total, 1)
"""

l1 = lesson(
    "H1-02-1",
    "Tujuan yang berbeda: kinerja riset, kebutuhan produksi, dan pemangku kepentingan",
    35,
    [
        "Menjelaskan bagaimana tujuan riset dan tujuan produksi memberi jawaban berbeda untuk model yang sama",
        "Menghitung utilitas model dengan memasukkan biaya komputasi pada saat melayani",
        "Menunjukkan bahwa pemangku kepentingan berbeda memilih ambang berbeda dari model yang sama",
        "Mengenali bias pemilihan pada benchmark dan perbedaan peringkat menurut metrik luring dan metrik biaya"
    ],
    [
        tb("Dua dunia dengan tujuan berbeda", "Machine learning riset dan machine learning produksi memakai alat yang sama tetapi dinilai dengan cara berbeda. Riset menanyakan apakah sebuah metode mencapai angka terbaik pada benchmark yang disepakati. Produksi menanyakan apakah sistem memberi nilai bagi pengguna dan perusahaan dalam batas biaya, waktu, dan risiko. Pelajaran ini membandingkan keduanya dengan angka pada layanan tiket yang sama dengan modul sebelumnya."),
        tb("Siapa yang dilayani", "Pada riset, pemangku kepentingan utama adalah komunitas yang membaca makalah, dan tujuan bersama biasanya satu metrik. Pada produksi ada banyak pihak dengan tujuan yang bisa bertabrakan: tim produk ingin lebih banyak tiket mendesak tertangkap, tim operasi ingin antrean tidak penuh, tim keuangan ingin biaya terkendali, dan pelanggan ingin dijawab cepat. Model yang baik bagi satu pihak bisa buruk bagi pihak lain."),
        CC(X1, "Kode melatih lima model pada data tiket yang sama, menghitung akurasi uji dan jumlah operasi per prediksi sebagai pengganti latensi, lalu menghitung utilitas sebagai nilai akurasi dikurangi biaya operasi dengan angka yang saya asumsikan.", "utilitas_model.py"),
        tb("Membaca utilitas", "Model terbaik menurut akurasi saja adalah boosting seratus pohon dengan akurasi sekitar nol koma tujuh lima tujuh empat. Boosting dua puluh pohon mencapai sekitar nol koma tujuh lima enam sembilan dengan operasi hanya seperlima, dan menang tipis pada utilitas, sekitar tiga juta dua puluh enam ribu lawan tiga juta dua puluh dua ribu. Boosting lima ratus pohon yang lebih dalam justru turun ke sekitar nol koma tujuh tiga sembilan enam dan paling mahal."),
        tb("Pelajaran utilitas", "Selisih utilitas antara model terbaik dan model terbaik kedua hanya sekitar empat ribu rupiah dalam angka yang saya pilih, sehingga peringkatnya mudah berbalik bila biaya per operasi atau nilai per poin diubah. Yang jelas adalah model terbesar tidak otomatis terbaik: lebih banyak operasi tidak menambah akurasi, hanya menambah biaya."),
        tb("Satu model, banyak ambang", "Model memberi peluang, dan keputusan memerlukan ambang. Pemangku kepentingan yang berbeda memakai metrik berbeda sehingga memilih ambang berbeda dari model yang sama. Peneliti sering memilih ukuran gabungan seperti F satu. Tim produk mungkin menuntut recall tertentu pada presisi minimum. Tim keuangan memilih ambang yang menekan biaya."),
        CC(X2, "Kode melatih satu model boosting, lalu mencari ambang terbaik untuk tiga metrik berbeda: F satu, recall dengan presisi minimal nol koma empat, dan biaya total dengan salah negatif lima puluh ribu serta salah positif dua ribu rupiah.", "tiga_pemangku.py"),
        tb("Membaca tiga ambang", "Dengan F satu, ambang terbaik sekitar nol koma tiga satu dengan presisi nol koma lima enam satu dan recall nol koma enam delapan enam. Dengan syarat presisi minimal nol koma empat, ambangnya sekitar nol koma satu tiga dengan recall nol koma delapan tujuh tujuh. Dengan metrik biaya, ambangnya sekitar nol koma nol lima dengan presisi nol koma tiga nol tiga dan recall nol koma sembilan delapan tiga. Satu model, tiga keputusan berbeda, dan semuanya benar menurut metrik masing masing."),
        tb("Menyatukan tujuan", "Karena itu tugas pertama di produksi adalah menyepakati satu metrik utama yang diterjemahkan ke bahasa bisnis, ditambah metrik pagar yang tidak boleh memburuk, misalnya antrean atau latensi. Kesepakatan ini harus tertulis sebelum model dilatih, bukan dicari sesudah hasil keluar."),
        tb("Benchmark dan pemilihan", "Pada riset, perlombaan benchmark mendorong banyak model dicoba pada set uji yang sama. Setiap kali kita memilih yang terbaik pada set uji, angkanya menjadi lebih optimistis dari kemampuan sebenarnya. Efeknya sama dengan kutukan pemenang pada percobaan A/B, hanya di sini pemenangnya adalah model."),
        CC(X3, "Kode mensimulasikan banyak model yang sama baiknya, dengan akurasi sebenarnya nol koma tujuh, dievaluasi pada uji seribu contoh. Untuk tiga jumlah model yang dicoba, kode memilih yang terbaik di uji dan membandingkannya dengan akurasinya pada uji baru.", "bias_pemilihan.py"),
        tb("Membaca bias pemilihan", "Dengan satu model, akurasi uji sekitar nol koma tujuh nol satu lima dan pada uji baru nol koma tujuh nol nol lima, hampir sama. Dengan sepuluh model, yang terbaik tampak sekitar nol koma tujuh dua dua satu di uji tetapi tetap sekitar nol koma tujuh nol nol tiga pada uji baru. Dengan seratus model, yang terbaik tampak sekitar nol koma tujuh tiga enam tiga, padahal akurasi sebenarnya tetap nol koma tujuh. Kenaikannya hanya hasil memilih."),
        tb("Akibat bagi produksi", "Angka benchmark yang tampak mengesankan perlu dibaca sebagai batas atas. Di produksi, gunakan data uji yang belum pernah dipakai memilih, dan pisahkan data untuk memilih model dari data untuk melaporkan hasil akhirnya. Makin banyak model dicoba, makin ketat pemisahan itu harus dijaga."),
        CC(X4, "Kode melatih lima model, lalu memeringkatkannya menurut AUC dan menurut biaya per tiket pada ambang impas untuk salah negatif lima puluh ribu dan salah positif dua ribu rupiah.", "peringkat_berbeda.py"),
        tb("Membaca dua peringkat", "Boosting berperingkat satu pada kedua ukuran, dengan AUC sekitar nol koma delapan dua satu. Tetapi regresi logistik berperingkat empat menurut AUC dan dua menurut biaya, sedangkan pohon kedalaman tiga berperingkat dua menurut AUC dan tiga menurut biaya. Pohon kedalaman delapan terburuk pada keduanya. Ukuran luring yang umum tidak selalu mengurutkan model sama seperti biaya sebenarnya."),
        tb("Contoh dari layanan tiket", "Pada layanan tiket, peneliti mungkin senang dengan kenaikan AUC satu poin. Kepala operasi bertanya apakah antrean tiket mendesak menjadi lebih pendek. Kepala keuangan bertanya apakah biaya komputasi per tiket masih di bawah penghematan. Setiap pertanyaan sah, dan tidak ada yang dijawab oleh AUC. Laporan produksi yang baik menjawab ketiganya dengan angka yang sama dasarnya."),
        tb("Dari model ke sistem", "Di produksi, model hanyalah satu komponen dari sistem yang juga mencakup pengumpulan data, fitur, penyajian, pemantauan, dan antarmuka bagi orang yang bertindak atas prediksi. Kinerja sistem dibatasi oleh komponen terlemah. Model yang sangat baik di dalam sistem yang datanya terlambat atau yang keluarannya diabaikan tidak memberi nilai apa pun."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan tiga sinyal, jumlah operasi hanya pengganti kasar bagi latensi, dan biaya per operasi, nilai per poin akurasi, serta biaya kesalahan adalah angka yang saya pilih. Peringkat model pada data nyata bisa sangat berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih model hanya dari satu metrik riset; mengabaikan biaya komputasi saat melayani; menyepakati metrik sesudah melihat hasil; dan melaporkan akurasi terbaik pada set uji yang dipakai untuk memilih."),
        tb("Ringkasan pelajaran", "Riset dan produksi memiliki tujuan berbeda, model dinilai dengan utilitas yang memasukkan biaya, pemangku kepentingan berbeda memilih ambang berbeda dari model yang sama, dan memilih terbaik pada set uji yang sama menggelembungkan angka yang dilaporkan."),
        tb("Menuliskan kesepakatan metrik", "Kesepakatan metrik sebaiknya berupa satu halaman: metrik utama dan satuannya, metrik pagar beserta batasnya, ambang atau cara memilih ambang, dan siapa yang berwenang mengubahnya. Dokumen pendek ini mencegah perdebatan berulang setiap kali hasil terlihat kurang menyenangkan, dan memberi dasar bagi pemantauan sesudah peluncuran."),
        tb("Riset yang berguna bagi produksi", "Perbedaan ini tidak berarti riset tidak berguna. Metode baru dari riset sering membuka peningkatan besar bagi produksi. Yang perlu dijaga adalah penerjemahannya: setiap metode yang dibawa dari makalah diuji ulang pada data sendiri, dengan metrik sendiri, dan dengan biaya layanan yang sebenarnya."),
        E("H1-02-1-ex1", "mudah", "Tulis fungsi `utilitas(akurasi, ops, nilai_per_poin, biaya_per_op)` yang mengembalikan `akurasi * 100 * nilai_per_poin - ops * biaya_per_op` dibulatkan dua desimal.", ST("utilitas", "akurasi, ops, nilai_per_poin, biaya_per_op"), PX("""
assert utilitas(0.75, 10, 1000, 5) == 74950.0
assert utilitas(0.5, 0, 100, 10) == 5000.0
assert utilitas(0.0, 4, 100, 2) == -8.0
assert utilitas(1.0, 100, 10, 0.5) == 950.0
"""), "Hitung nilai akurasi lalu kurangi biaya operasi.", X(A1)),
        E("H1-02-1-ex2", "mudah", "Tulis fungsi `recall_pada_presisi(p, y, min_presisi)` yang menelusuri tiap nilai unik `t` dari `p` sebagai ambang `p >= t`. Untuk ambang dengan presisi sedikitnya `min_presisi`, hitung recall. Kembalikan recall terbesar dibulatkan tiga desimal, atau `0.0` bila tidak ada.", ST("recall_pada_presisi", "p, y, min_presisi"), PX("""
assert recall_pada_presisi([0.9, 0.8, 0.3, 0.2], [1, 1, 0, 1], 0.9) == 0.667
assert recall_pada_presisi([0.9, 0.8, 0.3, 0.2], [1, 1, 0, 1], 0.7) == 1.0
assert recall_pada_presisi([0.1], [0], 0.5) == 0.0
assert recall_pada_presisi([], [], 0.5) == 0.0
"""), "Hitung presisi dan recall untuk tiap ambang kandidat.", X(A2)),
        E("H1-02-1-ex3", "sedang", "Tulis fungsi `kelebihan_pilihan(akurasi_uji, benar)` yang mengembalikan `max(akurasi_uji) - benar` dibulatkan tiga desimal, atau `None` bila daftar kosong.", ST("kelebihan_pilihan", "akurasi_uji, benar"), PX("""
assert kelebihan_pilihan([0.71, 0.74], 0.7) == 0.04
assert kelebihan_pilihan([], 0.7) is None
assert kelebihan_pilihan([0.7], 0.7) == 0.0
assert kelebihan_pilihan([0.65, 0.6], 0.7) == -0.05
"""), "Ambil nilai terbesar dan kurangi akurasi sebenarnya.", X(A3)),
        E("H1-02-1-ex4", "menantang", "Tulis fungsi `peringkat(skor)` yang mengembalikan daftar peringkat tiap posisi, dengan satu untuk skor terbesar. Bila skor sama, indeks lebih kecil mendapat peringkat lebih baik.", ST("peringkat", "skor"), PX("""
assert peringkat([0.5, 0.9, 0.5]) == [2, 1, 3]
assert peringkat([]) == []
assert peringkat([1, 2, 3]) == [3, 2, 1]
assert peringkat([4, 4]) == [1, 2]
"""), "Urutkan indeks menurut skor menurun lalu indeks menaik, dan isi peringkatnya.", X(A4)),
    ],
    [
        M("Memilih model hanya dari satu metrik riset.", "Hitung utilitas dengan biaya komputasi dan biaya kesalahan."),
        M("Menyepakati metrik sesudah melihat hasil.", "Tulis metrik utama, metrik pagar, dan cara memilih ambang sebelum melatih."),
        M("Melaporkan akurasi terbaik dari set uji yang dipakai untuk memilih.", "Pisahkan data untuk memilih model dari data untuk melaporkan hasil."),
    ],
    [
        Q("Mengapa model terbesar tidak otomatis terbaik di produksi?", ["Operasi tambahan menambah biaya tanpa menambah akurasi", "Model besar tidak bisa dilatih", "Akurasinya selalu lebih rendah", "Biaya tidak penting"], 0, "Boosting lima ratus pohon dalam memiliki akurasi sekitar nol koma tujuh tiga sembilan enam, lebih rendah dari yang kecil.", hint="Biaya."),
        Q("Mengapa tiga pemangku kepentingan memilih ambang berbeda dari satu model?", ["Metrik mereka berbeda", "Modelnya berubah", "Datanya berbeda", "Ambang tidak berpengaruh"], 0, "Ambang terbaik sekitar nol koma tiga satu, nol koma satu tiga, dan nol koma nol lima.", hint="Metrik."),
        Q("Apa penyebab kenaikan akurasi terbaik pada set uji saat seratus model dicoba?", ["Memilih yang terbaik dari banyak model yang sama baiknya", "Model menjadi lebih pintar", "Set uji berubah", "Data bocor"], 0, "Akurasi sebenarnya tetap nol koma tujuh sedangkan terbaik tampak sekitar nol koma tujuh tiga enam.", hint="Seleksi."),
        Q("Apa yang ditunjukkan perbedaan peringkat AUC dan biaya?", ["Metrik luring umum tidak selalu mengurutkan model seperti biaya sebenarnya", "AUC selalu salah", "Biaya tidak bisa dihitung", "Peringkat selalu sama"], 0, "Regresi logistik berperingkat empat menurut AUC dan dua menurut biaya.", hint="Urutan."),
        Q("Apa yang sebaiknya disepakati sebelum melatih model produksi?", ["Metrik utama, metrik pagar, dan cara memilih ambang", "Hanya jenis model", "Hanya ukuran data", "Hanya nama proyek"], 0, "Kesepakatan setelah melihat hasil cenderung memilih yang paling menyenangkan.", hint="Tertulis."),
    ],
    [
        "Riset dan produksi punya tujuan berbeda, sehingga model dinilai dengan utilitas yang memasukkan biaya.",
        "Pemangku kepentingan berbeda memilih ambang berbeda dari model yang sama.",
        "Memilih yang terbaik pada set uji yang sama menggelembungkan angka yang dilaporkan.",
        "Metrik luring umum tidak selalu mengurutkan model seperti biaya sebenarnya.",
    ],
    [],
)

l2 = lesson(
    "H1-02-2",
    "Data dan komputasi: benchmark statis lawan produksi yang bergeser",
    35,
    [
        "Mengukur jarak antara akurasi benchmark statis dan akurasi produksi ketika data bergeser",
        "Menghitung biaya total model dari biaya pelatihan sekali dan biaya melayani yang berulang",
        "Menunjukkan bagaimana keterlambatan fitur menurunkan kinerja",
        "Membaca akibat keterlambatan label pada kesegaran data latih"
    ],
    [
        tb("Data yang diam dan data yang hidup", "Pada riset, data biasanya statis: kumpulan contoh tetap yang dipakai semua orang, sehingga hasilnya dapat dibandingkan. Pada produksi, data mengalir dan berubah. Pelanggan baru datang, produk berganti, musim berubah, dan sebagian fitur terlambat. Model yang tampak baik pada benchmark statis dapat memburuk perlahan tanpa ada kode yang berubah."),
        CC(Y1, "Kode melatih satu model boosting, mencetak akurasinya pada benchmark statis, lalu mengevaluasinya pada data produksi mingguan yang sinyal utamanya bergeser dan melemah seiring waktu.", "benchmark_lawan_produksi.py"),
        tb("Membaca penurunan", "Akurasi benchmark sekitar nol koma tujuh lima tujuh empat. Pada minggu pertama produksi, akurasinya sekitar nol koma tujuh enam dua sembilan, hampir sama. Pada minggu keempat sekitar nol koma tujuh dua tujuh sembilan, minggu kedelapan nol koma enam sembilan lima empat, minggu kedua belas nol koma enam empat lima dua, dan minggu kedua puluh sekitar nol koma lima dua satu sembilan, hampir setara tebakan. Porsi positif juga naik dari sekitar nol koma tiga sembilan empat menjadi sekitar nol koma lima empat empat sebelum turun lagi."),
        tb("Seberapa realistis", "Pergeseran dalam simulasi ini sengaja dibuat besar supaya terlihat dalam dua puluh minggu. Pergeseran nyata biasanya lebih lambat dan tidak seragam, tetapi arahnya sama: model beku menurun, dan penurunannya tidak diketahui kecuali kita mengukurnya terus menerus. Angka di sini bukan prakiraan untuk sistem mana pun."),
        tb("Dua jenis biaya komputasi", "Model punya biaya pelatihan, yang dibayar sekali atau berkala, dan biaya melayani, yang dibayar setiap permintaan. Riset berfokus pada throughput pelatihan: seberapa cepat model besar dilatih. Produksi berfokus pada latensi dan biaya melayani, karena biaya itu berulang sebanyak permintaan."),
        CC(Y2, "Kode menghitung biaya total dua belas bulan untuk tiga model dengan biaya pelatihan dan biaya per permintaan yang berbeda, menurut empat volume permintaan per bulan, dan mencetak porsi biaya yang berasal dari melayani.", "biaya_komputasi.py"),
        tb("Membaca biaya", "Pada seratus ribu permintaan per bulan, biaya dua belas bulan sekitar dua juta rupiah untuk regresi logistik, sekitar lima belas juta untuk boosting kecil, dan sekitar empat ratus tujuh juta untuk model besar. Biaya pelatihan mendominasi dengan porsi layanan hanya sekitar tiga persen. Pada seratus juta permintaan per bulan, melayani mendominasi, dengan porsi sekitar sembilan puluh tujuh persen untuk dua model kecil."),
        tb("Titik silang", "Pada satu juta permintaan, porsi layanan sudah sekitar nol koma dua tiga satu untuk logistik dan nol koma satu lima tiga untuk model besar, dan pada sepuluh juta sekitar nol koma tujuh lima dan nol koma enam empat tiga. Titik silangnya bergantung pada volume. Model besar yang murah dilayani pada volume rendah bisa menjadi beban besar pada volume tinggi, sehingga pilihan model perlu dihitung pada volume yang diharapkan, bukan volume percobaan."),
        tb("Kesegaran fitur", "Tidak semua sinyal tersedia secara instan. Fitur yang dihitung dari batch malam hari terlambat satu hari saat melayani, dan fitur dari sistem lain mungkin terlambat lebih lama. Bila hasil bergantung pada nilai sinyal terbaru, keterlambatan menurunkan kinerja dengan kecepatan yang bergantung pada seberapa cepat sinyal berubah."),
        CC(Y3, "Kode membuat sinyal berautokorelasi tinggi dan hasil yang bergantung pada nilai sinyal terkini. Kode melatih regresi logistik dengan fitur yang terlambat nol sampai tiga puluh langkah, dan mencetak AUC pada data uji.", "keterlambatan_fitur.py"),
        tb("Membaca keterlambatan", "Tanpa keterlambatan, AUC sekitar nol koma delapan empat nol tiga. Dengan keterlambatan satu langkah sekitar nol koma delapan nol sembilan enam, tiga langkah sekitar nol koma tujuh lima lima satu, tujuh langkah sekitar nol koma enam tujuh lima tujuh, dan empat belas langkah sekitar nol koma lima enam sembilan tiga. Pada tiga puluh langkah, AUC sekitar nol koma lima satu sembilan empat, hampir tidak ada sinyal. Makin lama fitur terlambat, makin kosong informasinya."),
        tb("Akibat bagi rancangan", "Karena itu rancangan sistem harus menyebutkan keterlambatan yang diperbolehkan untuk setiap fitur, dan model dievaluasi dengan keterlambatan yang sama seperti saat melayani. Model yang dilatih dengan nilai segar tetapi dilayani dengan nilai lama akan mengecewakan, dan masalahnya tidak tampak pada uji luring biasa."),
        tb("Keterlambatan label", "Masalah serupa terjadi pada label. Hasil sebenarnya sering baru diketahui sesudah beberapa minggu, misalnya apakah pelanggan benar benar berhenti. Model baru hanya dapat dilatih pada data yang labelnya sudah lengkap, jadi data terbaru tidak dapat dipakai. Bila pola berubah cepat, model belajar dari dunia yang sudah lewat."),
        CC(Y4, "Kode membuat empat puluh minggu tiket dengan pola yang melemah perlahan. Untuk lima nilai keterlambatan label, kode melatih regresi logistik pada delapan minggu data berlabel terbaru yang tersedia, dan mencetak akurasi rata rata pada minggu tiga puluh sampai tiga puluh sembilan.", "keterlambatan_label.py"),
        tb("Membaca keterlambatan label", "Dengan keterlambatan nol sampai empat minggu, akurasi sekitar nol koma delapan satu dua delapan, hampir tidak berubah. Dengan delapan minggu sekitar nol koma delapan nol delapan tiga, dan dengan dua belas minggu sekitar nol koma tujuh delapan enam. Pada contoh ini keterlambatan label pendek hampir tidak berpengaruh karena pola melemah lambat, tetapi keterlambatan panjang mulai terasa."),
        tb("Jangan menyamaratakan", "Dampak keterlambatan label bergantung pada kecepatan perubahan pola, dan di sini perubahannya sengaja lambat. Pada masalah lain di mana pola berubah cepat, keterlambatan empat minggu sudah bisa merusak. Ukur kecepatan perubahan pada data sendiri sebelum memutuskan seberapa segar data latih harus dijaga."),
        tb("Apa yang diukur terus menerus", "Pemantauan minimum untuk pergeseran mencakup tiga hal. Pertama sebaran masukan, misalnya rata rata dan simpangan tiap fitur per minggu. Kedua sebaran keluaran, misalnya porsi tiket ditandai mendesak. Ketiga kinerja nyata begitu label tersedia. Perubahan pada dua yang pertama muncul lebih awal dan menjadi peringatan sebelum kinerja nyata terlihat turun."),
        tb("Pelatihan ulang sebagai kebijakan", "Pelatihan ulang bukan acara sekali jalan melainkan kebijakan: pemicunya, data apa yang dipakai, bagaimana versi baru dibandingkan dengan versi lama, dan kapan versi baru dilepas. Kebijakan tertulis mencegah dua kegagalan umum: model yang dibiarkan membusuk karena tidak ada yang bertugas, dan model yang diganti tanpa bukti bahwa versi baru lebih baik."),
        tb("Mengorbankan kesegaran demi biaya", "Kesegaran data dan fitur punya harga. Fitur yang dihitung per permintaan lebih segar tetapi mahal, fitur batch lebih murah tetapi terlambat. Keputusan yang masuk akal adalah menaksir berapa AUC yang hilang untuk setiap tingkat keterlambatan, lalu membandingkannya dengan biaya agar fitur lebih segar, bukan memilih yang paling segar tanpa menghitung."),
        tb("Batas contoh", "Contoh ini terbatas. Pergeseran, volume, biaya, dan keterlambatan seluruhnya angka rancangan saya pada data simulasi. Pada data nyata pergeserannya lebih beragam, dan beberapa fitur hilang sama sekali, bukan sekadar terlambat."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menganggap angka benchmark berlaku selamanya; memilih model dari volume percobaan; mengevaluasi dengan fitur segar padahal layanan memakai fitur terlambat; dan mengabaikan keterlambatan label saat menentukan data latih."),
        tb("Ringkasan pelajaran", "Data produksi bergeser sedangkan benchmark diam, biaya melayani berulang dan bisa mendominasi pada volume besar, keterlambatan fitur dan label menurunkan kinerja dengan kecepatan yang bergantung pada seberapa cepat pola berubah, dan semuanya harus diukur pada kondisi layanan."),
        tb("Mengukur di kondisi layanan", "Cara paling sederhana mengukur semua ini adalah merekam fitur persis seperti yang dilihat model saat melayani, lengkap dengan keterlambatannya, lalu memakai rekaman itu untuk evaluasi dan pelatihan berikutnya. Rekaman ini menutup jarak antara dunia uji dan dunia nyata, dan lebih murah daripada mencoba menebak seberapa besar jaraknya."),
        E("H1-02-2-ex1", "mudah", "Tulis fungsi `selisih_benchmark(acc_bench, acc_prod)` yang mengembalikan `acc_bench` dikurangi rata rata `acc_prod`, dibulatkan tiga desimal, atau `None` bila `acc_prod` kosong.", ST("selisih_benchmark", "acc_bench, acc_prod"), PX("""
assert selisih_benchmark(0.8, [0.7, 0.6]) == 0.15
assert selisih_benchmark(0.8, []) is None
assert selisih_benchmark(0.7, [0.7]) == 0.0
assert selisih_benchmark(0.5, [0.6]) == -0.1
"""), "Kurangi rata rata akurasi produksi dari akurasi benchmark.", X(B1)),
        E("H1-02-2-ex2", "mudah", "Tulis fungsi `biaya_komputasi(latih, per_req, volume, bulan)` yang mengembalikan `latih + per_req * volume * bulan`.", ST("biaya_komputasi", "latih, per_req, volume, bulan"), PX("""
assert biaya_komputasi(100, 2, 10, 3) == 160
assert biaya_komputasi(0, 1, 0, 5) == 0
assert biaya_komputasi(50, 0, 100, 12) == 50
assert biaya_komputasi(10, 0.5, 100, 2) == 110.0
"""), "Biaya total adalah biaya pelatihan ditambah biaya melayani selama semua bulan.", X(B2)),
        E("H1-02-2-ex3", "sedang", "Tulis fungsi `pasangkan_lag(x, y, k)` yang mengembalikan daftar pasangan `(x[i], y[i + k])` untuk semua `i` yang `i + k` masih berada di dalam `y`.", ST("pasangkan_lag", "x, y, k"), PX("""
assert pasangkan_lag([1, 2, 3], [4, 5, 6], 1) == [(1, 5), (2, 6)]
assert pasangkan_lag([1], [2], 5) == []
assert pasangkan_lag([1, 2], [3, 4], 0) == [(1, 3), (2, 4)]
assert pasangkan_lag([], [1], 0) == []
"""), "Telusuri indeks dan lewati yang melewati panjang `y`.", X(B3)),
        E("H1-02-2-ex4", "menantang", "Tulis fungsi `data_berlabel(waktu, sekarang, tunda)` yang mengembalikan daftar indeks `i` dengan `waktu[i] <= sekarang - tunda`, berurutan menaik.", ST("data_berlabel", "waktu, sekarang, tunda"), PX("""
assert data_berlabel([1, 5, 9], 10, 3) == [0, 1]
assert data_berlabel([], 10, 3) == []
assert data_berlabel([10], 10, 0) == [0]
assert data_berlabel([8, 9], 10, 5) == []
"""), "Hanya data yang cukup tua yang labelnya sudah tersedia.", X(B4)),
    ],
    [
        M("Menganggap angka benchmark berlaku selamanya di produksi.", "Ukur akurasi pada data produksi secara berkala dan pantau pergeseran."),
        M("Memilih model dari volume percobaan.", "Hitung biaya total pada volume yang diharapkan."),
        M("Mengevaluasi dengan fitur segar padahal layanan memakai fitur terlambat.", "Rekam fitur persis seperti yang dilihat model saat melayani."),
    ],
    [
        Q("Apa yang ditunjukkan penurunan akurasi mingguan pada contoh?", ["Model beku menurun ketika data bergeser", "Model membaik seiring waktu", "Benchmark salah", "Data produksi tidak berarti"], 0, "Akurasi turun dari sekitar nol koma tujuh enam menjadi sekitar nol koma lima dua dalam dua puluh minggu.", hint="Bergeser."),
        Q("Kapan biaya melayani mendominasi biaya total?", ["Pada volume permintaan besar", "Pada volume kecil", "Saat model sangat sederhana", "Tidak pernah"], 0, "Pada seratus juta permintaan porsi layanan sekitar sembilan puluh tujuh persen untuk model kecil.", hint="Volume."),
        Q("Mengapa model yang dilatih dengan fitur segar bisa mengecewakan saat layanan?", ["Fitur saat layanan terlambat sehingga informasinya berkurang", "Model lupa cara belajar", "Data uji salah", "Biaya terlalu murah"], 0, "AUC turun dari sekitar nol koma delapan empat nol tiga ke nol koma lima enam sembilan tiga pada keterlambatan empat belas langkah.", hint="Terlambat."),
        Q("Apa akibat keterlambatan label yang panjang?", ["Model belajar dari dunia yang sudah lewat", "Model menjadi lebih cepat", "Data latih bertambah", "Label menjadi benar"], 0, "Dengan keterlambatan dua belas minggu akurasi turun ke sekitar nol koma tujuh delapan enam.", hint="Segar."),
        Q("Apa cara sederhana menutup jarak antara uji dan layanan?", ["Merekam fitur persis seperti yang dilihat model saat melayani", "Menambah jumlah fitur", "Mengganti model", "Menghapus keterlambatan"], 0, "Rekaman itu bisa dipakai untuk evaluasi dan pelatihan berikutnya.", hint="Rekam."),
    ],
    [
        "Data produksi bergeser sedangkan benchmark statis, sehingga model beku menurun.",
        "Biaya melayani berulang dan mendominasi pada volume besar.",
        "Keterlambatan fitur dan label menurunkan kinerja menurut kecepatan perubahan pola.",
        "Evaluasi harus memakai kondisi layanan, termasuk keterlambatan fitur.",
    ],
    [],
)

l3 = lesson(
    "H1-02-3",
    "Keadilan, interpretabilitas, dan kesiapan produksi",
    35,
    [
        "Mengukur perbedaan kinerja dan perbedaan keputusan antar kelompok pada model yang sama",
        "Membandingkan penjelasan global dan lokal dari model sederhana dan model kompleks",
        "Menjalankan uji perilaku sederhana untuk invarians dan arah dampak",
        "Menyusun skor kesiapan produksi berbobot dan membaca butir yang belum ada"
    ],
    [
        tb("Hal yang jarang ada di benchmark", "Benchmark riset jarang menanyakan apakah model memperlakukan kelompok pengguna secara berbeda, apakah keputusannya dapat dijelaskan, atau apakah perilakunya masuk akal pada masukan yang tidak terduga. Produksi menanyakan semuanya, karena kesalahan berdampak pada orang nyata dan harus dapat dipertanggungjawabkan. Pelajaran ini memberi alat ukur sederhana untuk ketiganya."),
        tb("Kinerja per kelompok", "Satu angka rata rata dapat menyembunyikan perbedaan antar kelompok. Model yang dilatih pada data campuran sering paling baik pada kelompok yang paling banyak dan paling bersih datanya. Perbedaan itu terlihat bila kita menghitung metrik terpisah per kelompok, termasuk TPR, yaitu bagian kasus positif yang tertangkap, dan FPR, yaitu bagian kasus negatif yang salah ditandai."),
        CC(Z1, "Kode membuat dua wilayah dengan porsi positif berbeda dan fitur utama yang lebih berisik di wilayah kedua, melatih satu regresi logistik, lalu menghitung porsi ditandai, TPR, FPR, dan AUC per wilayah pada data uji.", "kinerja_per_kelompok.py"),
        tb("Membaca perbedaan wilayah", "Wilayah nol memiliki porsi positif sekitar nol koma tiga satu sembilan dan wilayah satu sekitar nol koma empat nol tujuh. Model menandai sekitar nol koma satu tujuh tujuh kasus di wilayah nol dan sekitar nol koma dua sembilan tiga di wilayah satu. TPR sekitar nol koma tiga enam tiga lawan nol koma empat enam, FPR sekitar nol koma nol sembilan lawan nol koma satu tujuh sembilan, dan AUC sekitar nol koma tujuh lima enam lawan nol koma tujuh dua dua."),
        tb("Apa artinya", "Wilayah satu lebih banyak ditandai, dan lebih banyak salah ditandai. Selisih FPR sekitar sembilan poin berarti pelanggan yang tidak bermasalah di wilayah satu dua kali lebih sering terkena tindakan. Sebagian selisih ini wajar karena porsi positifnya memang lebih tinggi, dan sebagian berasal dari fitur yang lebih berisik. Model memisahkan keduanya tidak otomatis, manusia yang harus menilai."),
        tb("Memilih ukuran keadilan", "Ukuran keadilan yang berbeda dapat tidak sejalan. Paritas demografis menuntut porsi ditandai sama antar kelompok, sedangkan kesetaraan peluang menuntut TPR sama. Kedua ukuran tidak bisa dipenuhi bersamaan bila porsi positif berbeda. Memilih ukuran adalah keputusan nilai yang harus ditulis dan disetujui pemangku kepentingan, bukan keputusan teknis."),
        tb("Interpretabilitas", "Pemangku kepentingan sering menuntut penjelasan: mengapa tiket ini ditandai mendesak. Penjelasan global menunjukkan sinyal mana yang paling berpengaruh secara umum. Penjelasan lokal menunjukkan sinyal mana yang menggerakkan satu keputusan. Model sederhana memberi keduanya hampir gratis, sedangkan model kompleks membutuhkan teknik tambahan."),
        CC(Z2, "Kode melatih regresi logistik dan boosting pada data tiket, mencetak koefisien logistik, kepentingan permutasi sebagai penurunan AUC untuk kedua model, dan kontribusi tiap sinyal pada logit untuk satu tiket.", "penjelasan_model.py"),
        tb("Membaca penjelasan", "Koefisien logistik untuk sinyal pertama sekitar satu koma tiga lima sembilan, untuk sinyal kedua sekitar nol koma tiga sembilan empat, dan untuk sinyal ketiga sekitar nol koma tiga dua empat. Kepentingan permutasi menunjukkan sinyal pertama jauh paling berpengaruh pada kedua model, dengan penurunan AUC sekitar nol koma dua tujuh delapan tiga dan nol koma dua enam delapan tiga. Sinyal lain berpengaruh kecil, dan boosting memberi bobot sedikit lebih besar pada keduanya."),
        tb("Penjelasan satu tiket", "Untuk satu tiket dengan nilai sinyal tinggi, kontribusi pada logit adalah sekitar dua koma empat empat enam dari sinyal pertama, nol koma tiga lima lima dari kedua, dan nol koma dua dua tujuh dari ketiga. Peluangnya sekitar nol koma sembilan satu tujuh menurut logistik dan nol koma sembilan tiga sembilan menurut boosting. Kalimat penjelasannya mudah: tiket ditandai terutama karena sinyal pertamanya tinggi."),
        tb("Hati hati dengan penjelasan", "Penjelasan dari model sederhana adalah penjelasan model itu sendiri, bukan penjelasan dunia. Koefisien menunjukkan apa yang dipakai model, bukan penyebab hasil. Mengatakan sinyal pertama menyebabkan tiket mendesak adalah klaim kausal yang tidak dijamin oleh angka ini, dan perlu data percobaan atau desain lain untuk mendukungnya."),
        tb("Uji perilaku", "Kesiapan produksi juga mencakup apakah model berperilaku masuk akal. Dua uji sederhana: uji invarians, yaitu gangguan kecil pada sinyal yang tidak relevan tidak boleh mengubah keputusan banyak, dan uji arah, yaitu menaikkan sinyal yang diketahui meningkatkan risiko tidak boleh menurunkan peluang."),
        CC(Z3, "Kode melatih regresi logistik dan boosting, lalu pada tiga ribu tiket baru mengganggu sinyal ketiga dengan derau kecil, menaikkan sinyal pertama, dan memeriksa monotonisitas kurva peluang terhadap sinyal pertama pada seratus tiket.", "uji_perilaku.py"),
        tb("Membaca uji perilaku", "Pada regresi logistik, gangguan kecil mengubah peluang paling banyak sekitar nol koma nol satu empat enam, tidak ada peluang yang turun saat sinyal pertama naik, dan tidak ada kurva yang tidak monoton. Pada boosting, gangguan kecil bisa mengubah peluang sampai sekitar nol koma dua delapan dua satu pada satu tiket, sekitar dua persen tiket turun saat sinyal naik, dan kurva seratus tiket semuanya tidak monoton."),
        tb("Menafsirkan uji", "Hasil ini tidak berarti boosting buruk. Kurva tidak monoton pada skala halus sering hanya anak tangga pohon, dan perubahan besar pada satu tiket muncul karena tiket itu berada dekat batas pemisahan. Tetapi bila aturan bisnis menuntut monotonisitas, misalnya peluang tidak boleh turun saat risiko naik, model sederhana atau kendala monotonik lebih aman."),
        tb("Skor kesiapan", "Daftar periksa kesiapan produksi merangkum hal hal di atas: pemantauan masukan, jalur kembali ke versi lama, anggaran latensi, kontrak data, pemeriksaan keadilan, penjelasan, pemilik yang bertanggung jawab, dan rencana latih ulang. Butir berbeda bobot, dan butir berbobot tertinggi tidak boleh kosong sebelum rilis."),
        CC(Z4, "Kode memberi bobot pada delapan butir kesiapan, menghitung skor tiga calon sistem, dan mencetak butir berbobot tiga yang belum ada.", "skor_kesiapan.py"),
        tb("Membaca skor", "Total bobot delapan belas. Model tiket mendesak mendapat sekitar enam puluh enam koma tujuh persen, dengan semua butir berbobot tiga sudah ada. Model prakiraan permintaan mendapat sekitar tujuh puluh dua koma dua persen. Prototipe notebook riset mendapat nol, dan tiga butir berbobot tiga belum ada: pemantauan masukan, jalur kembali, dan pemilik."),
        tb("Bobot adalah keputusan", "Bobot dan batas skor di sini hanya contoh. Setiap organisasi memiliki risiko berbeda, dan bobot sebaiknya mencerminkan akibat kegagalan, bukan selera tim. Yang penting adalah daftar itu tertulis, dinilai oleh orang selain pembuat model, dan hasilnya menentukan apakah rilis berlanjut."),
        tb("Siapa yang menilai", "Penilaian kesiapan sebaiknya tidak hanya dilakukan oleh pembuat model. Orang yang membuat model cenderung menilai dirinya terlalu ringan, bukan karena tidak jujur, tetapi karena mereka tahu cara kerjanya dan lupa bahwa orang lain tidak. Pemeriksa dari luar tim, entah dari operasi, keamanan, atau hukum, menangkap hal yang luput dari pembuat model."),
        tb("Batas contoh", "Contoh ini terbatas. Dua wilayah dan perbedaan derau saya rancang, uji perilaku hanya mencakup dua pemeriksaan sederhana, dan skor kesiapan memakai bobot yang saya pilih sendiri. Penilaian keadilan pada sistem nyata memerlukan konteks hukum dan sosial yang tidak dapat diwakili tiga angka."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melaporkan hanya rata rata tanpa melihat per kelompok; menafsirkan koefisien sebagai sebab; tidak menguji perilaku pada masukan yang tidak terduga; dan merilis tanpa pemilik, pemantauan, dan jalur kembali."),
        tb("Ringkasan pelajaran", "Kinerja dan keputusan perlu dihitung per kelompok, penjelasan model sederhana lebih mudah tetapi tidak kausal, uji perilaku menangkap tingkah laku aneh, dan skor kesiapan tertulis dengan butir wajib mencegah rilis sembrono."),
        E("H1-02-3-ex1", "mudah", "Tulis fungsi `selisih_tpr(y, p, grup)` untuk `grup` bernilai `\"a\"` atau `\"b\"`. TPR kelompok adalah rata rata `p` di antara posisi dengan `y == 1` pada kelompok itu. Kembalikan TPR kelompok a dikurangi TPR kelompok b, dibulatkan tiga desimal, atau `None` bila salah satu kelompok tidak punya kasus positif.", ST("selisih_tpr", "y, p, grup"), PX("""
assert selisih_tpr([1, 1, 1, 0], [1, 0, 1, 1], ["a", "a", "b", "b"]) == -0.5
assert selisih_tpr([1], [1], ["a"]) is None
assert selisih_tpr([1, 1], [1, 1], ["a", "b"]) == 0.0
assert selisih_tpr([1, 1], [1, 0], ["a", "b"]) == 1.0
"""), "Hitung TPR tiap kelompok dari kasus positifnya saja.", X(C1)),
        E("H1-02-3-ex2", "mudah", "Tulis fungsi `gap_paritas(p, grup)` yang mengembalikan rata rata `p` pada kelompok `\"a\"` dikurangi rata rata `p` pada kelompok `\"b\"`, dibulatkan tiga desimal, atau `None` bila salah satu kelompok kosong.", ST("gap_paritas", "p, grup"), PX("""
assert gap_paritas([1, 0, 1, 1], ["a", "a", "b", "b"]) == -0.5
assert gap_paritas([1], ["a"]) is None
assert gap_paritas([1, 1], ["a", "b"]) == 0.0
assert gap_paritas([1, 0, 0], ["a", "b", "b"]) == 1.0
"""), "Hitung porsi ditandai tiap kelompok lalu kurangkan.", X(C2)),
        E("H1-02-3-ex3", "sedang", "Tulis fungsi `uji_invarian(fungsi, x, idx, nilai_baru)` yang membuat salinan `x` dengan `x[idx] = nilai_baru` dan mengembalikan `True` bila selisih mutlak `fungsi(x)` dan `fungsi(salinan)` kurang dari `1e-9`.", ST("uji_invarian", "fungsi, x, idx, nilai_baru"), PX("""
assert uji_invarian(lambda v: v[0] * 2, [1, 2], 1, 9) is True
assert uji_invarian(lambda v: sum(v), [1, 2], 1, 9) is False
assert uji_invarian(lambda v: 5, [1], 0, 3) is True
assert uji_invarian(lambda v: v[0], [1, 2], 0, 1) is True
"""), "Salin daftar sebelum mengubah indeks yang diuji.", X(C3)),
        E("H1-02-3-ex4", "menantang", "Tulis fungsi `skor_kesiapan(centang, bobot)` yang menerima kamus `centang` butir ke boolean dan kamus `bobot` butir ke bobot. Kembalikan `100 * jumlah bobot butir yang dicentang / total bobot` dibulatkan satu desimal, atau `None` bila total bobot nol.", ST("skor_kesiapan", "centang, bobot"), PX("""
assert skor_kesiapan({"a": True, "b": False}, {"a": 3, "b": 1}) == 75.0
assert skor_kesiapan({}, {}) is None
assert skor_kesiapan({"a": False}, {"a": 2}) == 0.0
assert skor_kesiapan({"a": True, "b": True}, {"a": 1, "b": 2}) == 100.0
"""), "Jumlahkan bobot butir yang dicentang dan bagi dengan total bobot.", X(C4)),
    ],
    [
        M("Melaporkan hanya rata rata tanpa melihat kinerja per kelompok.", "Hitung TPR, FPR, dan porsi ditandai terpisah per kelompok."),
        M("Menafsirkan koefisien model sebagai penyebab.", "Perlakukan koefisien sebagai penjelasan model, dan gunakan desain kausal untuk klaim sebab."),
        M("Merilis tanpa pemilik, pemantauan, dan jalur kembali.", "Pakai daftar kesiapan tertulis dengan butir wajib."),
    ],
    [
        Q("Apa yang ditunjukkan selisih FPR antar wilayah pada contoh?", ["Pelanggan tak bermasalah di satu wilayah lebih sering terkena tindakan", "Model sempurna", "Data hilang", "Tidak ada selisih"], 0, "FPR sekitar nol koma satu tujuh sembilan lawan nol koma nol sembilan.", hint="FPR."),
        Q("Mengapa dua ukuran keadilan tidak bisa dipenuhi bersamaan?", ["Porsi positif antar kelompok berbeda", "Ukuran itu sama", "Model terlalu kecil", "Data tidak ada"], 0, "Paritas demografis dan kesetaraan peluang menuntut hal yang berbeda ketika porsi positif berbeda.", hint="Porsi."),
        Q("Apa batas penjelasan dari koefisien regresi logistik?", ["Ia menjelaskan model, bukan penyebab di dunia", "Ia selalu salah", "Ia hanya untuk boosting", "Ia tidak bisa dihitung"], 0, "Klaim sebab memerlukan percobaan atau desain kausal lain.", hint="Kausal."),
        Q("Apa yang ditunjukkan uji perilaku pada boosting?", ["Kurva tidak monoton dan perubahan besar pada beberapa tiket", "Model selalu benar", "Tidak ada perubahan", "Kurva halus"], 0, "Seratus dari seratus kurva tidak monoton dan perubahan maksimum sekitar nol koma dua delapan.", hint="Anak tangga."),
        Q("Mengapa butir berbobot tertinggi tidak boleh kosong sebelum rilis?", ["Kegagalannya paling berbahaya", "Itu hanya aturan administrasi", "Bobot tidak penting", "Nilai tidak berpengaruh"], 0, "Prototipe riset tidak punya pemantauan, jalur kembali, dan pemilik.", hint="Wajib."),
    ],
    [
        "Kinerja dan keputusan perlu dihitung per kelompok, bukan hanya rata rata.",
        "Penjelasan model sederhana lebih mudah tetapi bukan klaim sebab.",
        "Uji perilaku menangkap tingkah laku aneh pada masukan yang tidak terduga.",
        "Skor kesiapan tertulis dengan butir wajib mencegah rilis sembrono.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 1"}, {"book": "Machine Learning Yearning (Andrew Ng)", "chapters": "bab 1 sampai 4"}]
write_module("H1", 2, "ML riset vs produksi", 105, [
    "Menjelaskan perbedaan tujuan, data, dan komputasi antara riset dan produksi dengan angka",
    "Mengukur dampak pergeseran data, keterlambatan fitur, dan keterlambatan label",
    "Menilai keadilan, penjelasan, dan kesiapan produksi dengan ukuran sederhana"
], [l1, l2, l3], video, REF)
