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

X1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(1)\nXte, yte = buat_tiket(2)\nr1 = (Xte[:, 0] > 0.8).astype(int)\nr2 = ((Xte[:, 0] > 0.8) | ((Xte[:, 1] > 0.3) & (Xte[:, 2] > 0))).astype(int)\nprint("porsi tiket mendesak", round(float(yte.mean()), 3))\nprint("satu aturan akurasi", round(float((r1 == yte).mean()), 3), "dua aturan akurasi", round(float((r2 == yte).mean()), 3))\nfor nama, m in (("regresi logistik", LogisticRegression(max_iter=1000)), ("pohon kedalaman empat", DecisionTreeClassifier(max_depth=4, random_state=0)), ("gradient boosting", GradientBoostingClassifier(random_state=0))):\n    m.fit(Xtr, ytr)\n    p = m.predict_proba(Xte)[:, 1]\n    print(nama, "akurasi", round(float((m.predict(Xte) == yte).mean()), 3), "AUC", round(float(roc_auc_score(yte, p)), 3))\n'
X2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXte, yte = buat_tiket(999, 5000)\nprint("kurva belajar: akurasi uji rata rata lima ulangan menurut ukuran data latih")\nfor n in (100, 300, 1000, 3000, 10000):\n    h = []\n    for k in range(5):\n        X, y = buat_tiket(100 + k, n)\n        lr = LogisticRegression(max_iter=1000).fit(X, y)\n        gb = GradientBoostingClassifier(random_state=0).fit(X, y)\n        h.append(((lr.predict(Xte) == yte).mean(), (gb.predict(Xte) == yte).mean()))\n    h = np.array(h)\n    print("n", n, "logistik", round(float(h[:, 0].mean()), 3), "boosting", round(float(h[:, 1].mean()), 3), "simpangan boosting", round(float(h[:, 1].std()), 3))\n'
X3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nr = np.random.default_rng(7)\nn = 8000\nX = r.normal(0, 1, (n, 2))\ny_xor = ((X[:, 0] > 0) ^ (X[:, 1] > 0)).astype(int)\ny_add = (X[:, 0] + X[:, 1] + r.normal(0, 0.5, n) > 0).astype(int)\nidx = np.arange(n) < 5000\nprint("dua pola: interaksi silang dan jumlah linear, delapan ribu titik, lima ribu latih")\nfor nama, y in (("interaksi silang", y_xor), ("jumlah linear", y_add)):\n    lr = LogisticRegression(max_iter=1000).fit(X[idx], y[idx])\n    dt = DecisionTreeClassifier(max_depth=4, random_state=0).fit(X[idx], y[idx])\n    gb = GradientBoostingClassifier(random_state=0).fit(X[idx], y[idx])\n    print(nama, "logistik", round(float((lr.predict(X[~idx]) == y[~idx]).mean()), 3), "pohon kedalaman empat", round(float((dt.predict(X[~idx]) == y[~idx]).mean()), 3), "boosting", round(float((gb.predict(X[~idx]) == y[~idx]).mean()), 3))\n'
X4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(3, 20000, dasar=-4.0, kuat_a=1.0)\nXte, yte = buat_tiket(4, 20000, dasar=-4.0, kuat_a=1.0)\nprint("kasus langka: porsi positif uji", round(float(yte.mean()), 3))\nprint("selalu menjawab tidak: akurasi", round(float((yte == 0).mean()), 3), "recall nol")\nm = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\np = m.predict_proba(Xte)[:, 1]\nfor th in (0.5, 0.2, 0.1):\n    pred = (p >= th).astype(int)\n    tp = int(((pred == 1) & (yte == 1)).sum())\n    print("ambang", th, "akurasi", round(float((pred == yte).mean()), 3), "recall", round(tp / int(yte.sum()), 3), "presisi", round(tp / max(int(pred.sum()), 1), 3))\nprint("AUC", round(float(roc_auc_score(yte, p)), 3))\n'
Y1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(3, 20000, dasar=-3.0, kuat_a=1.2)\nXte, yte = buat_tiket(4, 20000, dasar=-3.0, kuat_a=1.2)\nm = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\np = m.predict_proba(Xte)[:, 1]\nc_fn, c_fp, vol = 50000, 2000, 100000\ndef biaya(pred):\n    fn = int(((pred == 0) & (yte == 1)).sum())\n    fp = int(((pred == 1) & (yte == 0)).sum())\n    return (fn * c_fn + fp * c_fp) * vol / len(yte), fn, fp\nprint("porsi positif", round(float(yte.mean()), 3), "biaya salah negatif", c_fn, "salah positif", c_fp, "volume", vol)\nfor nama, pred in (("tidak ada model", np.zeros(len(yte), int)), ("tandai semua", np.ones(len(yte), int)), ("aturan satu fitur", (Xte[:, 0] > 0.8).astype(int)), ("model ambang nol koma lima", (p >= 0.5).astype(int)), ("model ambang impas", (p >= c_fp / (c_fp + c_fn)).astype(int))):\n    b, fn, fp = biaya(pred)\n    print(nama, "biaya total", round(b), "salah negatif", fn, "salah positif", fp)\nprint("ambang impas", round(c_fp / (c_fp + c_fn), 4))\n'
Y2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nr = np.random.default_rng(12)\nbangun, bulanan = 120e6, 3e6\nprint("biaya bangun seratus dua puluh juta, biaya bulanan tiga juta rupiah, penghematan per tiket menurut sebaran")\nfor vol in (5000, 20000, 50000, 200000):\n    hemat = r.uniform(100, 300, 20000)\n    bersih_bulan = vol * hemat - bulanan\n    bulan_impas = np.where(bersih_bulan > 0, bangun / np.maximum(bersih_bulan, 1), np.inf)\n    print("volume per bulan", vol, "penghematan bersih per bulan median", round(float(np.median(bersih_bulan))), "bulan impas median", round(float(np.median(bulan_impas)), 1), "peluang impas dalam dua belas bulan", round(float((bulan_impas <= 12).mean()), 3))\n'
Y3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\ndef minggu(k, n=3000):\n    kuat = 1.5 if k < 20 else max(0.2, 1.5 - 0.08 * (k - 19))\n    return buat_tiket(500 + k, n, kuat_a=kuat)\nW = [minggu(k) for k in range(52)]\nm0 = LogisticRegression(max_iter=1000).fit(np.vstack([W[k][0] for k in range(10)]), np.concatenate([W[k][1] for k in range(10)]))\nacc0, acc1 = [], []\nm = m0\nfor k in range(52):\n    X, y = W[k]\n    acc0.append(float((m0.predict(X) == y).mean()))\n    if k >= 8 and k % 8 == 0:\n        m = LogisticRegression(max_iter=1000).fit(np.vstack([W[j][0] for j in range(k - 8, k)]), np.concatenate([W[j][1] for j in range(k - 8, k)]))\n    acc1.append(float((m.predict(X) == y).mean()))\nprint("kekuatan pola turun setelah minggu kedua puluh, model dilatih minggu satu sampai sepuluh")\nfor a, b in ((0, 10), (10, 20), (20, 30), (30, 40), (40, 52)):\n    print("minggu", a + 1, "sampai", b, "tanpa latih ulang", round(float(np.mean(acc0[a:b])), 3), "latih ulang tiap delapan minggu", round(float(np.mean(acc1[a:b])), 3))\n'
Y4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXte, yte = buat_tiket(999, 6000)\nXsh, ysh = buat_tiket(998, 6000, geser=1.0)\nprint("pohon tanpa batas kedalaman: akurasi latih lawan uji menurut ukuran data, dan pada data bergeser")\nfor n in (60, 200, 1000, 5000):\n    X, y = buat_tiket(50, n)\n    dt = DecisionTreeClassifier(random_state=0).fit(X, y)\n    lr = LogisticRegression(max_iter=1000).fit(X, y)\n    print("n", n, "pohon latih", round(float((dt.predict(X) == y).mean()), 3), "uji", round(float((dt.predict(Xte) == yte).mean()), 3), "bergeser", round(float((dt.predict(Xsh) == ysh).mean()), 3), "logistik uji", round(float((lr.predict(Xte) == yte).mean()), 3), "bergeser", round(float((lr.predict(Xsh) == ysh).mean()), 3))\nprint("porsi positif uji", round(float(yte.mean()), 3), "bergeser", round(float(ysh.mean()), 3))\n'
Z1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(3, 20000, dasar=-3.0, kuat_a=1.2)\nXte, yte = buat_tiket(4, 20000, dasar=-3.0, kuat_a=1.2)\nc_fn, c_fp, vol = 50000, 2000, 50000\ndef cost(pred):\n    fn = int(((pred == 0) & (yte == 1)).sum())\n    fp = int(((pred == 1) & (yte == 0)).sum())\n    return (fn * c_fn + fp * c_fp) * vol / len(yte)\nlr = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\ngb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nth = c_fp / (c_fp + c_fn)\nopsi = [\n    ("tanpa model", np.zeros(len(yte), int), 0, 0),\n    ("aturan satu fitur", (Xte[:, 0] > 0.8).astype(int), 5e6, 0.5e6),\n    ("regresi logistik", (lr.predict_proba(Xte)[:, 1] >= th).astype(int), 40e6, 2e6),\n    ("gradient boosting", (gb.predict_proba(Xte)[:, 1] >= th).astype(int), 90e6, 5e6),\n]\ndasar = cost(opsi[0][1])\nprint("volume lima puluh ribu tiket per bulan, biaya salah negatif lima puluh ribu, salah positif dua ribu")\nfor nama, pred, bangun, bulan in opsi:\n    kerugian = cost(pred)\n    bersih12 = (dasar - kerugian) * 12 - bangun - bulan * 12\n    print(nama, "kerugian per bulan", round(kerugian), "keuntungan bersih dua belas bulan", round(bersih12))\n'
Z2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(3, 20000, dasar=-1.0, kuat_a=1.5)\nXte, yte = buat_tiket(4, 20000, dasar=-1.0, kuat_a=1.5)\nmayor = max(yte.mean(), 1 - yte.mean())\nprint("akurasi dasar mayoritas", round(float(mayor), 3))\nterbaik = None\nfor j in range(3):\n    for th in np.quantile(Xtr[:, j], np.linspace(0.05, 0.95, 37)):\n        for arah in (1, -1):\n            acc = float(((arah * (Xtr[:, j] - th) > 0).astype(int) == ytr).mean())\n            if terbaik is None or acc > terbaik[0]:\n                terbaik = (acc, j, th, arah)\nacc, j, th, arah = terbaik\na_stump = float(((arah * (Xte[:, j] - th) > 0).astype(int) == yte).mean())\nlr = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\ngb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\na_lr = float((lr.predict(Xte) == yte).mean())\na_gb = float((gb.predict(Xte) == yte).mean())\nprint("aturan satu fitur terbaik: fitur", j, "ambang", round(float(th), 2), "akurasi uji", round(a_stump, 3))\nprint("logistik", round(a_lr, 3), "boosting", round(a_gb, 3))\nprint("porsi peningkatan di atas dasar yang dicapai satu aturan dibanding boosting", round((a_stump - mayor) / (a_gb - mayor), 3))\n'
Z3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat_tiket(benih=1, n=6000, dasar=-1.0, geser=0.0, kuat_a=1.5):\n    r = np.random.default_rng(benih)\n    a = r.normal(geser, 1, n)\n    b = r.normal(0, 1, n)\n    c = r.normal(0, 1, n)\n    logit = dasar + kuat_a * a + 2.0 * ((b > 0.3) & (c > 0))\n    y = (r.random(n) < sig(logit)).astype(int)\n    return np.column_stack([a, b, c]), y\n\nXtr, ytr = buat_tiket(3, 20000)\nXte, yte = buat_tiket(4, 20000)\ngb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nprint("uji luring akurasi", round(float((gb.predict(Xte) == yte).mean()), 3), "AUC", round(float(roc_auc_score(yte, gb.predict_proba(Xte)[:, 1])), 3))\nr = np.random.default_rng(5)\nfor hilang in (0.0, 0.1, 0.3):\n    X2 = Xte.copy()\n    m = r.random(X2.shape) < hilang\n    X2[m] = 0.0\n    print("porsi fitur hilang saat melayani", hilang, "akurasi", round(float((gb.predict(X2) == yte).mean()), 3))\nXs, ys = buat_tiket(6, 20000, geser=0.5)\nprint("populasi bergeser setengah simpangan: akurasi", round(float((gb.predict(Xs) == ys).mean()), 3), "AUC", round(float(roc_auc_score(ys, gb.predict_proba(Xs)[:, 1])), 3), "porsi positif", round(float(ys.mean()), 3))\n'
Z4 = '\nKRITERIA = ["pola dapat dipelajari dari data", "polanya rumit untuk ditulis sebagai aturan", "data historis tersedia", "keluarannya prediksi", "berlaku pada data baru", "keputusan berulang", "salah prediksi murah", "skala besar", "pola berubah dan perlu pembaruan"]\nproyek = {\n    "klasifikasi tiket mendesak": [1, 1, 1, 1, 1, 1, 1, 1, 1],\n    "validasi nomor identitas": [0, 0, 1, 0, 1, 1, 0, 1, 0],\n    "prakiraan permintaan harian": [1, 1, 1, 1, 1, 1, 1, 1, 1],\n    "laporan bulanan satu kali": [1, 0, 1, 0, 0, 0, 1, 0, 0],\n    "rekomendasi obat dosis": [1, 1, 1, 1, 1, 1, 0, 1, 1],\n}\ndef putusan(jawab):\n    skor = sum(jawab)\n    if skor < 5:\n        return skor, "tidak perlu ML"\n    if jawab[6] == 0:\n        return skor, "hati hati, biaya salah tinggi"\n    if skor >= 8:\n        return skor, "layak dicoba dengan ML"\n    if skor >= 5:\n        return skor, "mulai dengan aturan, ML bila perlu"\n    return skor, "tidak perlu ML"\nprint("sembilan kriteria:", "; ".join(KRITERIA))\nfor nama, j in proyek.items():\n    skor, ket = putusan(j)\n    print(nama, "skor", skor, "putusan", ket)\n'

A1 = """
def akurasi(y, p):
    if not y:
        return None
    return round(sum(1 for a, b in zip(y, p) if a == b) / len(y), 3)
"""
A2 = """
def biaya_total(y, p, c_fn, c_fp):
    fn = sum(1 for a, b in zip(y, p) if a == 1 and b == 0)
    fp = sum(1 for a, b in zip(y, p) if a == 0 and b == 1)
    return fn * c_fn + fp * c_fp
"""
A3 = """
def ambang_impas(c_fn, c_fp):
    if c_fn + c_fp == 0:
        return None
    return round(c_fp / (c_fn + c_fp), 4)
"""
A4 = """
def aturan_ambang(x, y):
    if not x:
        return None
    terbaik = None
    for t in sorted(set(x)):
        acc = sum(1 for a, b in zip(x, y) if (1 if a > t else 0) == b) / len(x)
        if terbaik is None or acc > terbaik[1]:
            terbaik = (t, acc)
    return (terbaik[0], round(terbaik[1], 3))
"""
B1 = """
def bulan_impas(bangun, hemat_bulan, biaya_bulan):
    import math
    bersih = hemat_bulan - biaya_bulan
    if bersih <= 0:
        return None
    return math.ceil(bangun / bersih)
"""
B2 = """
def model_layak(acc_model, acc_dasar, selisih_min):
    return round(acc_model - acc_dasar, 6) >= selisih_min
"""
B3 = """
def rata_bergerak(v, w):
    if w <= 0 or w > len(v):
        return []
    return [round(sum(v[i:i + w]) / w, 3) for i in range(len(v) - w + 1)]
"""
B4 = """
def latih_ulang(akurasi, batas):
    for i, a in enumerate(akurasi):
        if a < batas:
            return i
    return None
"""
C1 = """
def putusan(jawab):
    skor = sum(jawab)
    if skor < 5:
        return (skor, "tidak perlu ML")
    if jawab[6] == 0:
        return (skor, "hati hati, biaya salah tinggi")
    if skor >= 8:
        return (skor, "layak dicoba dengan ML")
    return (skor, "mulai dengan aturan, ML bila perlu")
"""
C2 = """
def selisih_relatif(luring, daring):
    if luring == 0:
        return None
    return round((luring - daring) / luring, 3)
"""
C3 = """
def biaya_kepemilikan(bulan, bangun, per_bulan):
    return bangun + bulan * per_bulan
"""
C4 = """
def bagi_waktu(waktu, rasio):
    urut = sorted(range(len(waktu)), key=lambda i: waktu[i])
    k = int(len(waktu) * rasio)
    return (urut[:k], urut[k:])
"""

l1 = lesson(
    "H1-01-1",
    "Ciri masalah yang cocok untuk machine learning: pola, data, dan patokan",
    35,
    [
        "Menjelaskan perbedaan antara aturan tulisan tangan dan model yang belajar dari data",
        "Membaca kurva belajar untuk menilai apakah data yang ada cukup",
        "Memilih keluarga model menurut bentuk pola, bukan menurut kepopuleran",
        "Menilai model terhadap patokan sederhana dan mengenali akurasi yang menipu pada kasus langka"
    ],
    [
        tb("Pertanyaan sebelum modelnya", "Banyak proyek machine learning gagal bukan karena modelnya buruk, tetapi karena masalahnya tidak membutuhkan machine learning, atau tidak siap untuknya. Modul ini mengajarkan cara menilai kesiapan itu dengan angka. Kita memakai satu contoh sepanjang modul: sebuah layanan pelanggan ingin menandai tiket yang mendesak agar ditangani lebih dahulu."),
        tb("Apa itu belajar dari data", "Pada pemrograman biasa kita menulis aturan, lalu aturan itu memproses data dan menghasilkan jawaban. Pada machine learning kita memberi data dan jawaban, lalu algoritma menemukan aturannya. Pendekatan ini unggul bila aturannya rumit untuk ditulis tetapi contohnya melimpah, dan tidak unggul bila aturannya sederhana atau contohnya hampir tidak ada."),
        CC(X1, "Kode membuat tiket simulasi dengan tiga sinyal, memisahkan data latih dan uji, lalu membandingkan satu aturan tulisan tangan, dua aturan, regresi logistik, pohon keputusan kedalaman empat, dan gradient boosting pada akurasi dan AUC.", "aturan_lawan_model.py"),
        tb("Membaca perbandingan", "Sekitar nol koma tiga sembilan tiga tiket pada data uji mendesak. Satu aturan sederhana memberi akurasi sekitar nol koma tujuh satu tiga, dua aturan sekitar nol koma tujuh empat satu. Regresi logistik memberi sekitar nol koma tujuh tiga sembilan dengan AUC nol koma delapan nol enam, sedangkan pohon dan boosting memberi sekitar nol koma tujuh lima tujuh dengan AUC nol koma delapan dua dan nol koma delapan dua delapan. Selisih antara aturan yang baik dan model terbaik hanya sekitar dua poin."),
        tb("Pelajaran dari selisih kecil", "Pada contoh ini machine learning menang, tetapi tipis. Bila dua aturan yang ditulis dalam beberapa menit sudah mendekati model, pertanyaan yang tepat adalah apakah dua poin itu cukup berharga untuk membiayai pembuatan, pemeliharaan, dan pemantauan model. Jawabannya bergantung pada nilai uang per kesalahan, yang kita bahas di pelajaran berikutnya."),
        tb("Berapa banyak data cukup", "Model belajar dari contoh, dan contoh yang sedikit memberi pelajaran yang berisik. Kurva belajar memplot akurasi uji terhadap ukuran data latih. Bentuknya memberi tahu apakah menambah data masih menolong atau sudah mendatar. Model yang lebih fleksibel biasanya membutuhkan lebih banyak data untuk mengalahkan model yang sederhana."),
        CC(X2, "Kode melatih regresi logistik dan gradient boosting pada lima ukuran data latih, masing masing lima ulangan, dan mencetak akurasi uji rata rata serta simpangan boosting.", "kurva_belajar.py"),
        tb("Membaca kurva belajar", "Pada seratus contoh, regresi logistik sekitar nol koma tujuh tiga dua sedangkan boosting sekitar nol koma tujuh satu dua, jadi model sederhana lebih baik. Keduanya hampir sama pada seribu contoh, sekitar nol koma tujuh empat tujuh dan nol koma tujuh empat delapan. Pada sepuluh ribu contoh boosting unggul, sekitar nol koma tujuh enam enam lawan nol koma tujuh empat delapan. Regresi logistik mendatar sejak seribu contoh, sedangkan boosting terus naik."),
        tb("Aturan praktis soal data", "Model fleksibel baru menguntungkan setelah data cukup, dan kapan titik itu terjadi bergantung pada masalahnya. Jangan memilih model kompleks karena populer. Gambarlah kurva belajar dengan potongan data yang ada, dan lihat apakah kurvanya masih naik. Bila sudah datar, tambahan data tidak akan menolong, dan perbaikan harus datang dari fitur atau dari definisi masalah."),
        tb("Bentuk pola menentukan model", "Tidak ada satu model yang selalu terbaik. Pola yang berupa jumlah linear ditangkap baik oleh regresi logistik. Pola interaksi, di mana dua sinyal baru bermakna bersama sama, bisa luput dari model linear dan bahkan dari pohon dangkal. Mengenali bentuk pola sebelum memilih model menghemat banyak percobaan."),
        CC(X3, "Kode membuat dua pola dua dimensi, satu berupa interaksi silang dan satu berupa jumlah linear. Kode melatih regresi logistik, pohon kedalaman empat, dan boosting pada keduanya, lalu mencetak akurasi uji.", "bentuk_pola.py"),
        tb("Membaca bentuk pola", "Pada pola interaksi silang, regresi logistik dan pohon kedalaman empat hanya sekitar nol koma empat sembilan tujuh dan nol koma empat sembilan sembilan, setara tebakan acak. Boosting menyelesaikannya hampir sempurna. Pada pola jumlah linear, ketiganya sekitar nol koma delapan delapan lima, nol koma delapan enam empat, dan nol koma delapan delapan lima. Pohon yang memisah secara serakah tidak melihat keuntungan pada pemisahan pertama, dan dugaan saya itulah yang membuatnya gagal di sini."),
        tb("Jangan menafsirkan berlebihan", "Hasil ini khusus untuk pohon dengan pemisahan serakah pada data simulasi. Pohon pada data nyata sering berhasil menemukan interaksi yang lebih lemah dan tidak simetris. Pelajarannya bukan bahwa pohon buruk, melainkan bahwa model yang tampak kuat bisa gagal total pada pola tertentu, dan hanya perbandingan pada data uji yang akan menunjukkannya."),
        tb("Akurasi yang menipu", "Pada kasus langka, akurasi menyesatkan. Bila hanya sekitar lima persen tiket yang benar benar kritis, model yang selalu menjawab tidak sudah mencapai akurasi sekitar sembilan puluh lima persen tanpa menangkap satu pun. Setiap model harus dibandingkan dengan patokan itu, dan dilaporkan dengan ukuran yang peka terhadap kelas langka."),
        CC(X4, "Kode membuat data dengan porsi positif sekitar lima persen, menghitung akurasi patokan selalu tidak, lalu melatih regresi logistik dan mencetak akurasi, recall, dan presisi pada tiga ambang.", "kasus_langka.py"),
        tb("Membaca kasus langka", "Porsi positif sekitar nol koma nol lima empat dan patokan selalu tidak memberi akurasi nol koma sembilan empat enam. Model dengan ambang nol koma lima memberi akurasi nol koma sembilan empat tujuh, hampir sama, tetapi recall hanya nol koma nol dua empat. Dengan ambang nol koma dua recall menjadi nol koma dua dua empat dan akurasi turun ke nol koma sembilan tiga dua, sedangkan ambang nol koma satu memberi recall nol koma empat delapan enam dengan akurasi nol koma delapan enam satu. AUC model sekitar nol koma tujuh sembilan tiga."),
        tb("Akurasi turun, nilai naik", "Menurunkan ambang membuat akurasi turun tetapi menangkap lebih banyak tiket kritis. Apakah itu membaik bergantung pada biaya masing masing kesalahan, bukan pada akurasi. Karena itu setiap proyek perlu menuliskan terlebih dahulu apa artinya baik dalam rupiah atau waktu, sebelum memilih model."),
        tb("Menulis patokan lebih dulu", "Patokan adalah jawaban termurah yang masih masuk akal: menjawab kelas mayoritas, memakai aturan satu baris, atau meniru cara orang bekerja hari ini. Tuliskan patokan dan kinerjanya sebelum melatih model pertama. Patokan membuat setiap angka model punya konteks, dan sering menunjukkan bahwa masalahnya lebih mudah atau lebih sulit daripada dugaan awal."),
        tb("Siapa yang akan memakai keluarannya", "Model yang tidak mengubah keputusan siapa pun tidak bernilai, seberapa pun akuratnya. Sebelum membangun, tanyakan siapa yang akan bertindak atas prediksi itu, tindakan apa yang tersedia, dan apakah tindakan itu sanggup dikerjakan pada volume yang diprediksi. Prediksi tiket mendesak tidak berguna bila tim layanan tidak punya kapasitas menangani tiket tambahan."),
        tb("Data yang ada dan data yang dibutuhkan", "Bedakan antara data yang kebetulan ada dan data yang dibutuhkan masalahnya. Label sering menjadi penghambat: siapa yang menentukan sebuah tiket mendesak, kapan, dan seberapa konsisten. Label yang bergantung pada penilaian satu orang yang kelelahan membatasi apa pun yang dapat dipelajari model, dan perbaikannya ada pada proses pelabelan, bukan pada algoritma."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan tiga sinyal yang saya rancang, pola interaksi sengaja saya tanam, dan hasil pohon pada pola silang tidak berlaku umum. Kurva belajar memakai satu generator, sehingga titik silangnya hanya menggambarkan arah, bukan angka yang berlaku untuk masalah lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih model kompleks tanpa membandingkan dengan aturan sederhana; mengabaikan kurva belajar; mengira satu keluarga model selalu terbaik; dan memakai akurasi untuk kasus langka tanpa membandingkannya dengan patokan selalu menjawab kelas mayoritas."),
        tb("Ringkasan pelajaran", "Machine learning cocok bila pola rumit dan data cukup, kurva belajar menunjukkan kapan data tambahan berguna, bentuk pola memengaruhi keluarga model yang tepat, dan patokan sederhana serta ukuran yang peka terhadap kelas langka menjaga kita dari angka yang tampak bagus tetapi kosong."),
        E("H1-01-1-ex1", "mudah", "Tulis fungsi `akurasi(y, p)` yang mengembalikan bagian posisi di mana `y` sama dengan `p`, dibulatkan tiga desimal, atau `None` bila `y` kosong.", ST("akurasi", "y, p"), PX("""
assert akurasi([1, 0, 1], [1, 1, 1]) == 0.667
assert akurasi([], []) is None
assert akurasi([1, 1], [1, 1]) == 1.0
assert akurasi([0, 1], [1, 0]) == 0.0
"""), "Hitung berapa pasangan yang sama lalu bagi dengan panjangnya.", X(A1)),
        E("H1-01-1-ex2", "mudah", "Tulis fungsi `biaya_total(y, p, c_fn, c_fp)` yang mengembalikan jumlah salah negatif kali `c_fn` ditambah salah positif kali `c_fp`. Salah negatif adalah `y == 1` dan `p == 0`, salah positif adalah `y == 0` dan `p == 1`.", ST("biaya_total", "y, p, c_fn, c_fp"), PX("""
assert biaya_total([1, 0, 1, 0], [0, 1, 1, 0], 50, 2) == 52
assert biaya_total([], [], 5, 1) == 0
assert biaya_total([1, 1], [0, 0], 10, 1) == 20
assert biaya_total([0, 0], [1, 1], 10, 3) == 6
"""), "Hitung dua jenis kesalahan secara terpisah.", X(A2)),
        E("H1-01-1-ex3", "sedang", "Tulis fungsi `ambang_impas(c_fn, c_fp)` yang mengembalikan `c_fp / (c_fn + c_fp)` dibulatkan empat desimal, atau `None` bila jumlah keduanya nol.", ST("ambang_impas", "c_fn, c_fp"), PX("""
assert ambang_impas(50000, 2000) == 0.0385
assert ambang_impas(1, 1) == 0.5
assert ambang_impas(0, 0) is None
assert ambang_impas(9, 1) == 0.1
"""), "Ambang impas membandingkan biaya salah positif dengan jumlah kedua biaya.", X(A3)),
        E("H1-01-1-ex4", "menantang", "Tulis fungsi `aturan_ambang(x, y)` yang mencoba tiap nilai unik `t` dari `x` sebagai aturan `x > t` memprediksi satu, dan mengembalikan pasangan `(t, akurasi)` dengan akurasi tertinggi dibulatkan tiga desimal. Bila seri, pilih `t` terkecil. Hasilnya `None` bila `x` kosong.", ST("aturan_ambang", "x, y"), PX("""
assert aturan_ambang([1, 2, 3, 4], [0, 0, 1, 1]) == (2, 1.0)
assert aturan_ambang([], []) is None
assert aturan_ambang([1, 2, 3], [1, 1, 1]) == (1, 0.667)
assert aturan_ambang([5, 1, 3], [1, 0, 1]) == (1, 1.0)
"""), "Telusuri nilai unik terurut dan simpan akurasi terbaik pertama.", X(A4)),
    ],
    [
        M("Memilih model kompleks tanpa membandingkannya dengan aturan sederhana.", "Bandingkan dengan aturan dan patokan mayoritas sebelum membangun apa pun."),
        M("Memakai akurasi pada kasus langka tanpa patokan.", "Laporkan recall dan presisi serta bandingkan dengan selalu menjawab kelas mayoritas."),
        M("Mengira satu keluarga model selalu terbaik.", "Pilih model menurut bentuk pola dan ukuran data lewat kurva belajar."),
    ],
    [
        Q("Mengapa selisih dua poin antara dua aturan dan model terbaik penting?", ["Ia harus sebanding dengan biaya membangun dan memelihara model", "Ia membuktikan model gagal", "Ia selalu cukup", "Ia tidak berarti apa apa"], 0, "Dua aturan sekitar nol koma tujuh empat satu dan model terbaik sekitar nol koma tujuh lima tujuh.", hint="Biaya."),
        Q("Apa yang ditunjukkan kurva belajar yang mendatar?", ["Menambah data tidak lagi menolong model itu", "Model sempurna", "Data salah", "Model terlalu kecil"], 0, "Regresi logistik mendatar sejak seribu contoh sedangkan boosting terus naik.", hint="Mendatar."),
        Q("Mengapa model linear gagal pada interaksi silang?", ["Pola itu tidak dapat dipisahkan oleh satu garis", "Datanya terlalu besar", "Regresi logistik tidak ada", "Ambangnya salah"], 0, "Akurasi regresi logistik sekitar nol koma empat sembilan tujuh.", hint="Bentuk."),
        Q("Mengapa akurasi sekitar sembilan puluh lima persen bisa menipu?", ["Menjawab tidak untuk semua sudah mencapainya pada kasus langka", "Selalu terlalu rendah", "Model tidak dilatih", "Data bocor"], 0, "Patokan selalu tidak memberi akurasi sekitar nol koma sembilan empat enam.", hint="Patokan."),
        Q("Apa akibat menurunkan ambang pada kasus langka?", ["Recall naik sementara akurasi turun", "Akurasi naik dan recall turun", "Tidak ada perubahan", "Model berubah jenis"], 0, "Recall naik dari sekitar nol koma nol dua empat ke nol koma empat delapan enam saat ambang turun ke nol koma satu.", hint="Ambang."),
    ],
    [
        "Machine learning cocok bila pola rumit dan data cukup, dan harus dibandingkan dengan aturan sederhana.",
        "Kurva belajar menunjukkan apakah data tambahan masih berguna.",
        "Bentuk pola memengaruhi keluarga model yang tepat.",
        "Akurasi pada kasus langka harus dibandingkan dengan patokan kelas mayoritas.",
    ],
    [],
)

l2 = lesson(
    "H1-01-2",
    "Biaya kesalahan, skala, dan perubahan pola: kapan machine learning membayar dirinya",
    35,
    [
        "Menghitung biaya total dari salah negatif dan salah positif serta memilih ambang dari rasio biaya",
        "Menaksir titik impas volume dan waktu bagi biaya membangun dan menjalankan model",
        "Mengukur penurunan model ketika pola berubah dan menentukan jadwal pelatihan ulang",
        "Mengenali selisih antara data latih, data uji, dan data yang bergeser"
    ],
    [
        tb("Uang di balik kesalahan", "Model tidak dinilai dari akurasi, melainkan dari akibat keputusannya. Tiket mendesak yang terlewat bisa membuat pelanggan pergi, sedangkan tiket biasa yang ditandai mendesak hanya mengganggu antrean. Kedua kesalahan itu berbeda biaya, dan perbedaan itu menentukan model mana, dan ambang berapa, yang layak dipakai."),
        tb("Matriks biaya", "Misalkan satu tiket mendesak yang terlewat merugikan lima puluh ribu rupiah dan satu tiket biasa yang ditandai mendesak merugikan dua ribu rupiah. Biaya total adalah jumlah salah negatif kali lima puluh ribu ditambah jumlah salah positif kali dua ribu. Ambang yang meminimalkan biaya adalah biaya salah positif dibagi jumlah kedua biaya."),
        CC(Y1, "Kode melatih gradient boosting pada data dengan porsi mendesak sekitar dua belas persen, lalu membandingkan biaya total untuk seratus ribu tiket pada lima strategi: tanpa model, menandai semua, satu aturan, model dengan ambang nol koma lima, dan model dengan ambang impas.", "biaya_kesalahan.py"),
        tb("Membaca biaya", "Tanpa model, biaya sekitar enam ratus dua puluh dua juta rupiah karena semua tiket mendesak terlewat. Menandai semua tiket sekitar seratus tujuh puluh lima juta. Aturan satu fitur sekitar tiga ratus tiga puluh juta. Model dengan ambang nol koma lima sekitar empat ratus delapan puluh juta, lebih buruk daripada menandai semua. Dengan ambang impas yang sekitar nol koma nol tiga delapan lima, biayanya sekitar seratus tiga puluh sembilan juta."),
        tb("Pelajaran biaya", "Model yang sama bisa merugikan atau menguntungkan, bergantung pada ambangnya. Ambang nol koma lima mengasumsikan kedua kesalahan sama mahal, padahal di sini salah negatif dua puluh lima kali lebih mahal. Dengan ambang impas, model menekan biaya sekitar dua puluh persen dibanding menandai semua, bukan penghematan besar, dan perlu dibandingkan dengan biaya membangunnya."),
        tb("Skala dan titik impas", "Membangun model punya biaya tetap, dan menjalankannya punya biaya bulanan. Penghematan per tiket kecil, sehingga volume menentukan apakah investasi kembali. Kita dapat menghitung bulan impas sebagai biaya membangun dibagi penghematan bersih per bulan, lalu memeriksa kepekaannya terhadap ketidakpastian penghematan per tiket."),
        CC(Y2, "Kode menaksir bulan impas untuk empat volume tiket per bulan, dengan biaya membangun seratus dua puluh juta rupiah, biaya bulanan tiga juta rupiah, dan penghematan per tiket yang diundi seragam antara seratus dan tiga ratus rupiah.", "titik_impas_volume.py"),
        tb("Membaca titik impas", "Pada lima ribu tiket per bulan, penghematan bersih median sekitar minus dua juta rupiah dan investasi tidak pernah kembali. Pada dua puluh ribu, bulan impas median sekitar seratus delapan belas. Pada lima puluh ribu, sekitar tujuh belas bulan dan peluang kembali dalam setahun sekitar nol koma satu sembilan tujuh. Pada dua ratus ribu, sekitar tiga bulan dan peluangnya satu."),
        tb("Skala bukan semuanya", "Volume yang besar membuat investasi cepat kembali, tetapi hanya bila penghematan per tiket benar. Penghematan itu bergantung pada kualitas model dan biaya kesalahan yang kita pakai. Karena itu hitung titik impas dengan rentang, bukan satu angka, dan tulis asumsi di laporan supaya orang lain dapat mengubahnya."),
        tb("Pola yang berubah", "Dunia berubah: produk baru, perilaku musiman, atau kampanye mengubah apa yang membuat tiket mendesak. Model yang dilatih pada pola lama menurun tanpa pemberitahuan. Pertanyaannya bukan apakah model akan menurun, melainkan seberapa cepat, dan kapan kita harus melatih ulang."),
        CC(Y3, "Kode mensimulasikan lima puluh dua minggu tiket dengan kekuatan sinyal yang menurun setelah minggu kedua puluh. Kode melatih satu model pada sepuluh minggu pertama dan membandingkannya dengan model yang dilatih ulang tiap delapan minggu, lalu mencetak akurasi rata rata per rentang minggu.", "pola_berubah.py"),
        tb("Membaca perubahan pola", "Sampai minggu ketiga puluh, akurasi sekitar nol koma tujuh empat empat sampai nol koma tujuh nol tiga untuk kedua cara. Pada minggu tiga puluh satu sampai empat puluh, model tetap turun ke sekitar nol koma enam satu tiga, sedangkan model yang dilatih ulang sekitar nol koma enam empat dua. Pada minggu empat puluh satu sampai lima puluh dua, tanpa latih ulang sekitar nol koma enam nol dua, dengan latih ulang sekitar nol koma enam tujuh empat."),
        tb("Jadwal latih ulang", "Latih ulang membantu tetapi tidak memulihkan semuanya karena pola itu sendiri melemah, bukan hanya bergeser. Yang bisa dilakukan hanya mengikuti pola yang ada. Jadwal latih ulang sebaiknya dipicu oleh metrik pemantauan, misalnya akurasi turun di bawah batas yang ditulis di muka, bukan oleh kalender saja."),
        tb("Latih, uji, dan bergeser", "Model yang tampak sempurna pada data latih bisa mengecewakan pada data baru. Pohon tanpa batas kedalaman menghafal data latih, dan selisih antara akurasi latih dan uji menunjukkan seberapa jauh ia menghafal. Data yang bergeser menambah masalah lain: porsi kelas atau distribusi sinyal berubah."),
        CC(Y4, "Kode melatih pohon tanpa batas kedalaman dan regresi logistik pada empat ukuran data, lalu mencetak akurasi latih, uji, dan pada populasi yang sinyal utamanya bergeser satu simpangan.", "latih_uji_bergeser.py"),
        tb("Membaca selisih latih dan uji", "Pohon mencapai akurasi latih satu pada semua ukuran, tetapi akurasi uji hanya sekitar nol koma enam delapan sembilan pada enam puluh contoh dan sekitar nol koma enam tujuh empat pada lima ribu. Regresi logistik stabil, sekitar nol koma tujuh empat. Pada data bergeser akurasi tidak turun, justru sekitar nol koma tujuh lima satu untuk logistik, karena porsi positif naik dari sekitar nol koma tiga sembilan dua menjadi nol koma enam tiga tiga."),
        tb("Akurasi bisa menyembunyikan pergeseran", "Contoh terakhir mengingatkan bahwa akurasi yang stabil tidak berarti populasinya sama. Porsi positif berubah banyak, dan metrik lain seperti presisi serta kalibrasi bisa memburuk. Pantau sebaran masukan dan porsi kelas, bukan hanya satu angka akurasi."),
        tb("Siapa menanggung kesalahan", "Biaya kesalahan tidak selalu jatuh pada perusahaan. Salah negatif pada layanan kesehatan jatuh pada pasien, dan salah positif pada penyaringan berkas jatuh pada pelamar. Memasukkan biaya itu ke perhitungan, bahkan secara kasar, mencegah keputusan yang tampak murah bagi tim tetapi mahal bagi orang yang terkena dampaknya."),
        tb("Biaya tersembunyi", "Biaya membangun hampir selalu lebih kecil dari biaya memiliki. Model membutuhkan pemantauan, perbaikan data, pelatihan ulang, dan orang yang mengerti cara kerjanya. Bila orang itu pindah, pengetahuan hilang bersamanya. Masukkan biaya orang dan waktu ke dalam biaya bulanan, bukan hanya biaya komputasi."),
        tb("Memilih ambang secara berkala", "Ambang impas bergantung pada biaya, dan biaya berubah. Ketika kapasitas tim layanan naik, salah positif menjadi lebih murah dan ambang yang tepat menurun. Tinjau ambang secara berkala dan catat alasan perubahannya, supaya perbedaan perilaku model antar bulan dapat dijelaskan."),
        tb("Pemantauan minimum", "Pemantauan minimum untuk model apa pun mencakup tiga hal: sebaran masukan, sebaran keluaran, dan hasil nyata begitu tersedia. Perubahan pada sebaran masukan adalah peringatan paling awal, dan hasil nyata adalah ukuran paling jujur tetapi datang terlambat. Tentukan di muka angka batas yang memicu penyelidikan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua biaya, volume, dan penghematan adalah angka yang saya pilih, bukan data nyata. Penurunan sinyal pada contoh pola berubah berbentuk garis lurus yang saya rancang, dan data bergeser hanya mengubah satu sinyal."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai ambang nol koma lima tanpa melihat biaya; menghitung titik impas dengan satu angka penghematan; melatih sekali lalu membiarkan model; dan mengira akurasi stabil berarti populasi tidak berubah."),
        tb("Ringkasan pelajaran", "Nilai model ditentukan oleh biaya kesalahan dan ambang yang cocok, titik impas bergantung pada volume dan asumsi penghematan, pola yang berubah menuntut pemantauan dan pelatihan ulang yang dipicu metrik, dan akurasi stabil bisa menyembunyikan pergeseran populasi."),
        E("H1-01-2-ex1", "mudah", "Tulis fungsi `bulan_impas(bangun, hemat_bulan, biaya_bulan)` yang mengembalikan pembulatan ke atas dari `bangun / (hemat_bulan - biaya_bulan)`, atau `None` bila selisih penghematan dan biaya tidak positif.", ST("bulan_impas", "bangun, hemat_bulan, biaya_bulan"), PX("""
assert bulan_impas(120, 10, 2) == 15
assert bulan_impas(100, 3, 3) is None
assert bulan_impas(100, 30, 0) == 4
assert bulan_impas(0, 5, 1) == 0
"""), "Hitung penghematan bersih lalu bagi dan bulatkan ke atas dengan `math.ceil`.", X(B1)),
        E("H1-01-2-ex2", "mudah", "Tulis fungsi `model_layak(acc_model, acc_dasar, selisih_min)` yang mengembalikan `True` bila selisih akurasi model dan dasar, dibulatkan enam desimal, sedikitnya `selisih_min`.", ST("model_layak", "acc_model, acc_dasar, selisih_min"), PX("""
assert model_layak(0.76, 0.71, 0.05) is True
assert model_layak(0.75, 0.71, 0.05) is False
assert model_layak(0.7, 0.7, 0.0) is True
assert model_layak(0.6, 0.7, 0.0) is False
"""), "Bulatkan selisih sebelum membandingkan.", X(B2)),
        E("H1-01-2-ex3", "sedang", "Tulis fungsi `rata_bergerak(v, w)` yang mengembalikan daftar rata rata tiap `w` nilai berurutan, dibulatkan tiga desimal. Hasilnya `[]` bila `w` tidak positif atau lebih besar dari panjang `v`.", ST("rata_bergerak", "v, w"), PX("""
assert rata_bergerak([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]
assert rata_bergerak([1], 3) == []
assert rata_bergerak([2, 4], 1) == [2.0, 4.0]
assert rata_bergerak([1, 2], 0) == []
"""), "Gunakan irisan `v[i:i + w]` untuk tiap awal jendela.", X(B3)),
        E("H1-01-2-ex4", "menantang", "Tulis fungsi `latih_ulang(akurasi, batas)` yang mengembalikan indeks pertama saat akurasi di bawah `batas`, atau `None` bila tidak pernah.", ST("latih_ulang", "akurasi, batas"), PX("""
assert latih_ulang([0.9, 0.8, 0.7], 0.75) == 2
assert latih_ulang([0.9], 0.5) is None
assert latih_ulang([], 0.5) is None
assert latih_ulang([0.4, 0.9], 0.5) == 0
"""), "Telusuri akurasi berurutan dan berhenti pada yang pertama di bawah batas.", X(B4)),
    ],
    [
        M("Memakai ambang nol koma lima tanpa memperhitungkan biaya kesalahan.", "Hitung ambang impas dari rasio biaya salah positif dan salah negatif."),
        M("Menghitung titik impas dengan satu angka penghematan.", "Hitung dengan rentang penghematan dan laporkan peluang kembali."),
        M("Melatih sekali lalu membiarkan model berjalan.", "Pantau metrik dan latih ulang saat turun di bawah batas yang ditulis di muka."),
    ],
    [
        Q("Mengapa model dengan ambang nol koma lima bisa lebih mahal daripada menandai semua tiket?", ["Salah negatif jauh lebih mahal daripada salah positif", "Modelnya rusak", "Datanya terlalu sedikit", "Ambang tidak berpengaruh"], 0, "Biaya sekitar empat ratus delapan puluh juta lawan seratus tujuh puluh lima juta untuk menandai semua.", hint="Rasio biaya."),
        Q("Apa yang menentukan apakah investasi model kembali?", ["Volume dikalikan penghematan per tiket dibanding biaya bulanan dan biaya bangun", "Hanya akurasi", "Hanya jumlah fitur", "Hanya jenis model"], 0, "Pada lima ribu tiket per bulan investasi tidak pernah kembali.", hint="Volume."),
        Q("Apa gunanya jadwal latih ulang yang dipicu metrik?", ["Melatih saat kinerja benar benar turun", "Menghindari pemantauan", "Menambah biaya", "Mengunci model"], 0, "Latih ulang menaikkan akurasi akhir dari sekitar nol koma enam nol dua ke nol koma enam tujuh empat.", hint="Pemicu."),
        Q("Apa tanda pohon tanpa batas kedalaman menghafal?", ["Akurasi latih sempurna tetapi akurasi uji jauh lebih rendah", "Akurasi uji sempurna", "Akurasi latih rendah", "Tidak ada selisih"], 0, "Akurasi latih satu dan akurasi uji sekitar nol koma enam tujuh empat pada lima ribu contoh.", hint="Selisih."),
        Q("Mengapa akurasi yang stabil bisa menyesatkan saat populasi bergeser?", ["Porsi kelas dan sebaran bisa berubah banyak di baliknya", "Akurasi selalu salah", "Data latih hilang", "Model berubah sendiri"], 0, "Porsi positif naik dari sekitar nol koma tiga sembilan dua ke nol koma enam tiga tiga.", hint="Porsi."),
    ],
    [
        "Ambang model ditentukan oleh rasio biaya kesalahan, bukan nol koma lima.",
        "Titik impas bergantung pada volume dan penghematan per tiket yang tidak pasti.",
        "Pola yang berubah membutuhkan pemantauan dan pelatihan ulang yang dipicu metrik.",
        "Akurasi stabil dapat menyembunyikan pergeseran populasi.",
    ],
    [],
)

l3 = lesson(
    "H1-01-3",
    "Memutuskan: tanpa ML, ML sederhana, atau ML kompleks",
    35,
    [
        "Membandingkan opsi dari aturan sampai model kompleks dengan keuntungan bersih setelah biaya bangun dan pemeliharaan",
        "Menilai seberapa banyak peningkatan yang sudah dicapai satu aturan sederhana",
        "Memperkirakan jarak antara hasil luring dan kinerja saat melayani",
        "Menyusun daftar periksa kelayakan yang menghasilkan putusan tertulis"
    ],
    [
        tb("Tiga keputusan, bukan dua", "Pertanyaan kapan memakai machine learning sering disempitkan menjadi ya atau tidak. Kenyataannya ada tiga pilihan: tetap tanpa model, memakai aturan atau model sederhana, atau membangun model kompleks. Pilihan terbaik adalah yang memberi keuntungan bersih terbesar setelah semua biaya, bukan yang akurasinya tertinggi."),
        tb("Membandingkan empat opsi", "Kita membandingkan empat opsi pada layanan tiket: tanpa model, aturan satu fitur, regresi logistik, dan gradient boosting. Tiap opsi punya biaya bangun dan biaya bulanan yang berbeda, dan menghasilkan kerugian kesalahan per bulan yang berbeda. Keuntungan bersih adalah penghematan kerugian dikurangi kedua biaya itu."),
        CC(Z1, "Kode melatih regresi logistik dan gradient boosting, menghitung kerugian bulanan untuk lima puluh ribu tiket pada ambang impas, dan membandingkan keempat opsi pada keuntungan bersih dua belas bulan dengan biaya bangun dan biaya bulanan yang diasumsikan.", "bandingkan_opsi.py"),
        tb("Membaca perbandingan", "Tanpa model, kerugian bulanan sekitar tiga ratus sebelas juta rupiah. Aturan satu fitur menurunkannya ke sekitar seratus enam puluh lima juta, regresi logistik ke sekitar tujuh puluh empat juta, dan boosting ke sekitar enam puluh sembilan juta. Keuntungan bersih dua belas bulan sekitar satu koma tujuh miliar untuk aturan, dua koma delapan miliar untuk logistik, dan dua koma tujuh miliar untuk boosting."),
        tb("Sederhana bisa menang", "Boosting memiliki kerugian terendah, tetapi biaya bangun dan biaya bulanannya lebih besar, sehingga keuntungan bersihnya sedikit di bawah regresi logistik. Angka itu bergantung pada biaya yang saya asumsikan. Pelajarannya adalah selisih kecil dalam kinerja mudah habis ditelan biaya, dan opsi yang sederhana sering menang secara ekonomi."),
        tb("Seberapa jauh satu aturan", "Cara lain menilai nilai model adalah bertanya berapa banyak peningkatan di atas patokan yang sudah dicapai satu aturan. Bila satu aturan sudah menangkap sebagian besar peningkatan, model kompleks hanya menambah sedikit. Kita mengukurnya sebagai peningkatan aturan di atas dasar dibagi peningkatan model terbaik di atas dasar."),
        CC(Z2, "Kode mencari aturan satu fitur terbaik dengan menelusuri tiga fitur dan ambang kuantil pada data latih, lalu membandingkan akurasi ujinya dengan patokan mayoritas, regresi logistik, dan gradient boosting.", "satu_aturan.py"),
        tb("Membaca peningkatan", "Akurasi dasar mayoritas sekitar nol koma enam nol enam. Aturan satu fitur terbaik, pada fitur pertama dengan ambang sekitar nol koma lima tiga, mencapai sekitar nol koma tujuh dua sembilan. Regresi logistik mencapai sekitar nol koma tujuh empat satu dan boosting sekitar nol koma tujuh enam satu. Satu aturan menangkap sekitar nol koma tujuh sembilan lima dari seluruh peningkatan yang dicapai boosting."),
        tb("Menafsirkan angka itu", "Dengan sekitar delapan puluh persen peningkatan dari satu aturan, tidak mengherankan bila model kompleks sulit membayar dirinya. Tetapi sisa dua puluh persen itu bisa bernilai besar bila biaya kesalahan besar atau volume besar. Angka ini tidak menjawab keputusan, ia hanya menunjukkan di mana pertanyaan itu harus diajukan."),
        tb("Dari luring ke layanan", "Hasil uji luring adalah perkiraan yang optimistis. Saat melayani, sebagian fitur terlambat atau hilang, populasi bergeser, dan pipeline berbeda dari yang dipakai saat melatih. Kita bisa memperkirakan jarak itu dengan simulasi, dan lebih baik lagi dengan menjalankan model dalam mode bayangan, yaitu memprediksi tanpa mengubah keputusan."),
        CC(Z3, "Kode melatih gradient boosting, mencetak akurasi dan AUC uji luring, lalu mensimulasikan kondisi layanan: tiga tingkat fitur yang hilang dan diganti nol, dan populasi dengan sinyal utama bergeser setengah simpangan.", "luring_dan_layanan.py"),
        tb("Membaca kondisi layanan", "Akurasi luring sekitar nol koma tujuh enam satu dengan AUC nol koma delapan tiga dua. Bila sepuluh persen fitur hilang saat melayani, akurasi turun ke sekitar nol koma tujuh empat lima, dan bila tiga puluh persen hilang, sekitar nol koma tujuh satu lima. Pada populasi bergeser, akurasi sekitar nol koma tujuh empat tujuh, AUC sekitar nol koma delapan dua sembilan, dan porsi positif naik menjadi nol koma lima satu lima."),
        tb("Mode bayangan", "Simulasi ini hanya menunjukkan sebagian kemungkinan. Mode bayangan membandingkan prediksi model dengan hasil nyata selama beberapa minggu tanpa memengaruhi pelanggan, dan menangkap masalah yang tidak kita bayangkan, seperti fitur yang terlambat datang atau format yang berbeda. Rencanakan beberapa minggu mode bayangan sebelum meluncurkan model apa pun."),
        tb("Daftar periksa kelayakan", "Daftar periksa mengubah diskusi yang kabur menjadi putusan yang tertulis. Sembilan pertanyaan cukup: apakah pola dapat dipelajari, rumit untuk aturan, datanya tersedia, keluarannya prediksi, berlaku pada data baru, keputusannya berulang, salah prediksi murah, skalanya besar, dan polanya berubah sehingga perlu pembaruan."),
        CC(Z4, "Kode menyimpan sembilan jawaban ya atau tidak untuk lima proyek, menghitung skor, dan menerapkan aturan putusan: skor di bawah lima berarti tidak perlu ML, biaya salah yang tinggi berarti hati hati, dan skor delapan atau lebih berarti layak dicoba.", "daftar_periksa.py"),
        tb("Membaca putusan", "Klasifikasi tiket dan prakiraan permintaan mendapat skor sembilan dan layak dicoba. Validasi nomor identitas dan laporan bulanan sekali jalan mendapat skor empat dan tiga, sehingga tidak perlu ML. Rekomendasi dosis obat mendapat skor delapan tetapi putusannya hati hati karena kesalahan prediksi mahal."),
        tb("Aturan sederhana, putusan nyata", "Aturan ini sederhana dan sengaja kasar. Nilainya bukan pada angka batasnya, melainkan pada kebiasaan menuliskan jawaban setiap kriteria dan alasannya sebelum membangun apa pun. Orang lain dapat membantah satu jawaban, dan perdebatannya berfokus pada fakta, bukan pada selera terhadap teknologi."),
        tb("Menulis alasan, bukan hanya putusan", "Putusan yang baik menyertakan alasannya: kriteria mana yang terpenuhi, asumsi biaya apa yang dipakai, dan apa yang akan mengubah putusan itu. Enam bulan kemudian, ketika asumsi berubah, orang dapat meninjau putusan tanpa mengulang seluruh diskusi. Catatan ini juga melindungi tim dari penyesalan karena tidak ingat mengapa sesuatu dipilih."),
        tb("Mulai dari yang kecil", "Bila putusannya layak dicoba, mulailah dengan versi terkecil yang dapat memberi pelajaran: aturan yang meniru model, atau model sederhana pada satu segmen. Versi kecil menjawab pertanyaan terpenting lebih cepat, yaitu apakah keluaran itu benar benar mengubah keputusan dan hasil. Hanya sesudah itu masuk akal untuk menambah kompleksitas."),
        tb("Kapan berhenti", "Putusan juga mencakup kapan berhenti. Tulis di muka kondisi yang membuat proyek dihentikan: peningkatan di atas patokan di bawah batas, biaya melampaui rencana, atau data yang tidak kunjung memadai. Proyek tanpa kondisi berhenti cenderung berlanjut karena sudah dimulai, bukan karena masih bermanfaat."),
        tb("Menjelaskan kepada pemangku kepentingan", "Pemangku kepentingan jarang peduli pada AUC. Mereka peduli pada berapa tiket mendesak yang tertangkap, berapa yang salah ditandai, dan berapa rupiah selisihnya. Terjemahkan kinerja model ke bahasa itu, dengan rentang dan asumsi yang disebut terang, sehingga diskusi berpindah dari kepercayaan pada teknologi ke pemeriksaan angka."),
        tb("Batas contoh", "Contoh ini terbatas. Biaya bangun dan biaya bulanan adalah angka asumsi saya, sehingga peringkat opsi bisa berubah dengan angka lain. Simulasi layanan hanya mencakup fitur hilang dan satu pergeseran, dan daftar periksa adalah heuristik, bukan hukum."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih opsi hanya dari akurasi tanpa biaya; menganggap model kompleks pasti lebih baik daripada aturan; percaya pada angka uji luring sebagai kinerja layanan; dan memutuskan tanpa menulis kriteria dan jawabannya."),
        tb("Ringkasan pelajaran", "Pilihan terbaik diukur dari keuntungan bersih setelah biaya, satu aturan sering menangkap sebagian besar peningkatan, hasil luring perlu dikoreksi dengan simulasi layanan dan mode bayangan, dan daftar periksa tertulis membuat putusan dapat diperdebatkan dengan fakta."),
        E("H1-01-3-ex1", "mudah", "Tulis fungsi `putusan(jawab)` untuk daftar sembilan nilai nol atau satu. Hitung `skor = sum(jawab)`. Kembalikan `(skor, \"tidak perlu ML\")` bila `skor < 5`, `(skor, \"hati hati, biaya salah tinggi\")` bila `jawab[6] == 0`, `(skor, \"layak dicoba dengan ML\")` bila `skor >= 8`, dan selain itu `(skor, \"mulai dengan aturan, ML bila perlu\")`. Periksa dalam urutan itu.", ST("putusan", "jawab"), PX("""
assert putusan([1] * 9) == (9, "layak dicoba dengan ML")
assert putusan([0, 0, 1, 0, 1, 1, 0, 1, 0]) == (4, "tidak perlu ML")
assert putusan([1, 1, 1, 1, 1, 1, 0, 1, 1]) == (8, "hati hati, biaya salah tinggi")
assert putusan([1, 1, 1, 1, 1, 0, 1, 0, 0]) == (6, "mulai dengan aturan, ML bila perlu")
"""), "Periksa kondisi dalam urutan yang disebutkan.", X(C1)),
        E("H1-01-3-ex2", "mudah", "Tulis fungsi `selisih_relatif(luring, daring)` yang mengembalikan `(luring - daring) / luring` dibulatkan tiga desimal, atau `None` bila `luring` nol.", ST("selisih_relatif", "luring, daring"), PX("""
assert selisih_relatif(0.8, 0.7) == 0.125
assert selisih_relatif(0, 1) is None
assert selisih_relatif(0.5, 0.5) == 0.0
assert selisih_relatif(0.5, 0.6) == -0.2
"""), "Bagi selisih luring dan daring dengan luring.", X(C2)),
        E("H1-01-3-ex3", "sedang", "Tulis fungsi `biaya_kepemilikan(bulan, bangun, per_bulan)` yang mengembalikan `bangun + bulan * per_bulan`.", ST("biaya_kepemilikan", "bulan, bangun, per_bulan"), PX("""
assert biaya_kepemilikan(12, 100, 5) == 160
assert biaya_kepemilikan(0, 100, 5) == 100
assert biaya_kepemilikan(3, 0, 10) == 30
assert biaya_kepemilikan(24, 90, 5) == 210
"""), "Biaya total adalah biaya bangun ditambah biaya bulanan sepanjang waktu.", X(C3)),
        E("H1-01-3-ex4", "menantang", "Tulis fungsi `bagi_waktu(waktu, rasio)` yang mengurutkan indeks menurut `waktu` menaik, lalu mengembalikan pasangan `(latih, uji)` dengan `latih` berisi `int(len(waktu) * rasio)` indeks pertama dan `uji` sisanya. Indeks yang dikembalikan adalah indeks pada daftar asli.", ST("bagi_waktu", "waktu, rasio"), PX("""
assert bagi_waktu([3, 1, 2, 4], 0.5) == ([1, 2], [0, 3])
assert bagi_waktu([], 0.5) == ([], [])
assert bagi_waktu([2, 1], 1.0) == ([1, 0], [])
assert bagi_waktu([5, 6, 7], 0.0) == ([], [0, 1, 2])
"""), "Urutkan indeks dengan kunci waktu lalu potong pada batas.", X(C4)),
    ],
    [
        M("Memilih opsi hanya dari akurasi tanpa memperhitungkan biaya.", "Bandingkan keuntungan bersih setelah biaya bangun dan pemeliharaan."),
        M("Menganggap model kompleks pasti lebih baik daripada aturan.", "Ukur berapa peningkatan yang sudah dicapai aturan sederhana."),
        M("Mempercayai angka uji luring sebagai kinerja layanan.", "Simulasikan kondisi layanan dan jalankan mode bayangan sebelum peluncuran."),
    ],
    [
        Q("Mengapa regresi logistik bisa lebih menguntungkan daripada boosting pada contoh?", ["Selisih kerugian kecil ditelan oleh biaya bangun dan bulanan yang lebih besar", "Boosting tidak bisa dilatih", "Regresi logistik lebih akurat", "Biaya tidak penting"], 0, "Keuntungan bersih sekitar dua koma delapan miliar lawan dua koma tujuh miliar.", hint="Biaya."),
        Q("Apa arti satu aturan menangkap sekitar delapan puluh persen peningkatan?", ["Model kompleks hanya menambah sisa peningkatan", "Aturan itu sempurna", "Model tidak berguna", "Data bocor"], 0, "Sisa dua puluh persen mungkin tetap berharga bila volume atau biaya kesalahan besar.", hint="Sisa."),
        Q("Mengapa kinerja luring cenderung optimistis?", ["Kondisi layanan punya fitur terlambat atau hilang dan populasi bergeser", "Data uji terlalu kecil", "Model selalu salah", "Akurasi tidak bisa diukur"], 0, "Dengan tiga puluh persen fitur hilang akurasi turun dari sekitar nol koma tujuh enam satu ke nol koma tujuh satu lima.", hint="Layanan."),
        Q("Apa fungsi mode bayangan?", ["Menangkap masalah layanan tanpa memengaruhi pelanggan", "Menggantikan pengujian", "Melatih model baru", "Menghapus biaya"], 0, "Model memprediksi tanpa mengubah keputusan selama beberapa minggu.", hint="Bayangan."),
        Q("Mengapa rekomendasi dosis obat mendapat putusan hati hati meski skornya tinggi?", ["Kesalahan prediksi mahal", "Datanya tidak ada", "Polanya sederhana", "Volumenya kecil"], 0, "Kriteria salah prediksi murah tidak terpenuhi, sehingga putusannya hati hati.", hint="Biaya salah."),
    ],
    [
        "Pilihan terbaik diukur dari keuntungan bersih setelah biaya, bukan dari akurasi.",
        "Satu aturan sering menangkap sebagian besar peningkatan yang dicapai model kompleks.",
        "Hasil luring perlu dikoreksi dengan simulasi layanan dan mode bayangan.",
        "Daftar periksa tertulis mengubah diskusi menjadi putusan yang dapat diperdebatkan.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 1"}, {"book": "Machine Learning Yearning (Andrew Ng)", "chapters": "bab 1 sampai 4"}]
write_module("H1", 1, "Kapan memakai machine learning", 105, [
    "Menilai kecocokan masalah untuk machine learning dari pola, data, dan patokan",
    "Menghitung biaya kesalahan, titik impas, dan dampak perubahan pola",
    "Memutuskan antara tanpa ML, ML sederhana, dan ML kompleks dengan keuntungan bersih dan daftar periksa"
], [l1, l2, l3], video, REF)
