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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nWA = np.array([1.0, 0.8, 0.6, 0.4])\nWB = np.array([0.2, -0.8, 0.6, -0.4])\ndef buat(r, n, pb=0.1):\n    g = (r.random(n) < pb).astype(int)\n    X = r.normal(0, 1, (n, 4))\n    z = np.where(g == 1, X @ WB, X @ WA)\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int), g\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("satu model gabungan dinilai secara agregat dan per kelompok, kelompok A sembilan puluh persen data dan kelompok B sepuluh persen dengan hubungan fitur dan label yang berbeda, tiga ribu butir latih dan dua puluh ribu butir uji, rata rata sepuluh ulangan")\nprint("ukuran | AUC")\nres = []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y, g = buat(r, 3000); Xt, yt, gt = buat(r, 20000)\n    p = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    res.append((roc_auc_score(yt, p), roc_auc_score(yt[gt == 0], p[gt == 0]), roc_auc_score(yt[gt == 1], p[gt == 1])))\na = np.mean(res, axis=0)\nprint("seluruh data", round(float(a[0]), 3))\nprint("kelompok A", round(float(a[1]), 3))\nprint("kelompok B", round(float(a[2]), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("data seragam tanpa slice bermasalah dibagi acak menjadi dua puluh slice berisi lima puluh butir, AUC terburuk di antara slice lawan AUC keseluruhan, dua puluh ulangan, hanya karena kebetulan")\nres = []\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 4))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.4])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(2000); Xt, yt = buat(1000)\n    p = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    au = [roc_auc_score(yt[i * 50:(i + 1) * 50], p[i * 50:(i + 1) * 50]) for i in range(20)]\n    res.append((roc_auc_score(yt, p), min(au), max(au)))\na = np.mean(res, axis=0)\nprint("AUC keseluruhan", round(float(a[0]), 3), "AUC slice terburuk", round(float(a[1]), 3), "AUC slice terbaik", round(float(a[2]), 3))\nprint("ulangan dengan slice terburuk lebih dari sepuluh poin di bawah keseluruhan", int(sum(1 for t in res if t[1] < t[0] - 0.10)), "dari dua puluh")\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nWA = np.array([1.0, 0.8, 0.6, 0.4])\nWB = np.array([0.2, -0.8, 0.6, -0.4])\ndef buat(r, n, pb=0.1):\n    g = (r.random(n) < pb).astype(int)\n    X = r.normal(0, 1, (n, 4))\n    z = np.where(g == 1, X @ WB, X @ WA)\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int), g\n\nfrom sklearn.linear_model import LogisticRegression\nprint("akurasi per kelompok tetap, tetapi akurasi agregat berubah mengikuti campuran kelompok pada data uji, model gabungan, rata rata sepuluh ulangan")\nprint("campuran uji | akurasi kelompok A | akurasi kelompok B | akurasi agregat")\nacc = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y, g = buat(r, 3000)\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    for pb in (0.1, 0.5, 0.9):\n        Xt, yt, gt = buat(r, 20000, pb)\n        ok = m.predict(Xt) == yt\n        acc.setdefault(pb, []).append((ok[gt == 0].mean(), ok[gt == 1].mean(), ok.mean()))\nfor pb, v in acc.items():\n    print("porsi B", pb, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nprint("penemuan slice otomatis: tiap fitur dibagi menjadi empat kotak kuantil, laju galat tiap kotak dihitung, hubungan label dibalik pada butir dengan fitur dua di atas satu, dua puluh ribu butir uji")\nr = np.random.default_rng(0)\ndef buat(n):\n    X = r.normal(0, 1, (n, 5))\n    z = X[:, :3] @ np.array([1.0, 0.8, 0.6])\n    z = np.where(X[:, 2] > 1.0, -z, z)\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\nX, y = buat(5000); Xt, yt = buat(20000)\nm = LogisticRegression(max_iter=500).fit(X, y)\nerr = (m.predict(Xt) != yt).astype(float)\nprint("laju galat keseluruhan", round(float(err.mean()), 3))\nbaris = []\nfor j in range(5):\n    batas = np.quantile(Xt[:, j], [0.25, 0.5, 0.75])\n    kotak = np.digitize(Xt[:, j], batas)\n    for k in range(4):\n        mk = kotak == k\n        baris.append((float(err[mk].mean()), j, k, int(mk.sum())))\nbaris.sort(reverse=True)\nprint("tiga kotak terburuk: laju galat | fitur | kotak | ukuran")\nfor b in baris[:3]:\n    print(round(b[0], 3), b[1], b[2], b[3])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nprint("pohon dangkal dilatih untuk memprediksi indikator galat, aturan daun menjadi kandidat slice, hubungan label dibalik pada butir dengan fitur dua di atas satu dan fitur tiga di bawah nol")\nr = np.random.default_rng(1)\ndef buat(n):\n    X = r.normal(0, 1, (n, 5))\n    z = X[:, :3] @ np.array([1.0, 0.8, 0.6])\n    z = np.where((X[:, 2] > 1.0) & (X[:, 3] < 0.0), -z, z)\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\nX, y = buat(5000); Xt, yt = buat(20000)\nm = LogisticRegression(max_iter=500).fit(X, y)\nerr = (m.predict(Xt) != yt).astype(int)\nt = DecisionTreeClassifier(max_depth=2, min_samples_leaf=200, random_state=0).fit(Xt, err)\nT = t.tree_\nprint("laju galat keseluruhan", round(float(err.mean()), 3))\ndef jalur(n, aturan):\n    if T.children_left[n] == -1:\n        ln = int(T.n_node_samples[n])\n        idx = t.apply(Xt) == n\n        print(" dan ".join(aturan) if aturan else "semua", "| ukuran", ln, "| laju galat", round(float(err[idx].mean()), 3))\n        return\n    f, b = T.feature[n], round(float(T.threshold[n]), 2)\n    jalur(T.children_left[n], aturan + ["fitur " + str(f) + " <= " + str(b)])\n    jalur(T.children_right[n], aturan + ["fitur " + str(f) + " > " + str(b)])\njalur(0, [])\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy import stats\nprint("dua ratus pengulangan: dua puluh slice kandidat berukuran seratus dari data tanpa slice bermasalah, uji dua proporsi tiap slice terhadap sisanya, berapa slice yang ditandai pada tingkat lima persen tanpa koreksi dan dengan koreksi Bonferroni, lalu daya mendeteksi satu slice yang benar benar buruk")\nr = np.random.default_rng(0)\ndef zuji(k1, n1, k2, n2):\n    p = (k1 + k2) / (n1 + n2)\n    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))\n    return (k1 / n1 - k2 / n2) / se\nbebas, bonf, jumlah = 0, 0, []\nfor _ in range(200):\n    e = r.random(2000) < 0.25\n    ps = []\n    for i in range(20):\n        a = e[i * 100:(i + 1) * 100]; b = np.concatenate([e[:i * 100], e[(i + 1) * 100:]])\n        z = zuji(a.sum(), 100, b.sum(), len(b))\n        ps.append(1 - stats.norm.cdf(z))\n    ps = np.array(ps)\n    jumlah.append((ps < 0.05).sum())\n    bebas += int((ps < 0.05).any()); bonf += int((ps < 0.05 / 20).any())\nprint("rata rata slice ditandai per pengulangan tanpa koreksi", round(float(np.mean(jumlah)), 3))\nprint("pengulangan dengan paling sedikit satu slice ditandai, tanpa koreksi", round(bebas / 200, 3), "dengan Bonferroni", round(bonf / 200, 3))\nfor ukuran in (100, 400):\n    hit = 0\n    for _ in range(200):\n        a = r.random(ukuran) < 0.45; b = r.random(2000) < 0.25\n        hit += int((1 - stats.norm.cdf(zuji(a.sum(), ukuran, b.sum(), 2000))) < 0.05 / 20)\n    print("daya mendeteksi slice dengan laju galat nol koma empat lima, ukuran", ukuran, "dengan Bonferroni", round(hit / 200, 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nWA = np.array([1.0, 0.8, 0.6, 0.4])\nWB = np.array([0.2, -0.8, 0.6, -0.4])\ndef buat(r, n, pb=0.1):\n    g = (r.random(n) < pb).astype(int)\n    X = r.normal(0, 1, (n, 4))\n    z = np.where(g == 1, X @ WB, X @ WA)\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int), g\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("tiga cara menangani kelompok kecil B: model gabungan, model gabungan dengan indikator kelompok dan interaksi, dan model terpisah hanya untuk B, AUC pada kelompok A dan B dari dua puluh ribu butir uji, tiga ribu butir latih, rata rata sepuluh ulangan")\nprint("cara | AUC kelompok A | AUC kelompok B")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y, g = buat(r, 3000); Xt, yt, gt = buat(r, 20000)\n    gabung = LogisticRegression(max_iter=500).fit(X, y)\n    pg = gabung.predict_proba(Xt)[:, 1]\n    F = lambda X, g: np.hstack([X, g[:, None], X * g[:, None]])\n    inter = LogisticRegression(max_iter=500).fit(F(X, g), y)\n    pi = inter.predict_proba(F(Xt, gt))[:, 1]\n    sep = LogisticRegression(max_iter=500).fit(X[g == 1], y[g == 1])\n    ps = sep.predict_proba(Xt)[:, 1]\n    for nama, p in (("model gabungan", pg), ("gabungan dengan interaksi", pi), ("model terpisah untuk B", ps)):\n        res.setdefault(nama, []).append((roc_auc_score(yt[gt == 0], p[gt == 0]), roc_auc_score(yt[gt == 1], p[gt == 1])))\nfor nama, v in res.items():\n    print(nama, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nWA = np.array([1.0, 0.8, 0.6, 0.4])\nWB = np.array([0.2, -0.8, 0.6, -0.4])\ndef buat(r, n, pb=0.1):\n    g = (r.random(n) < pb).astype(int)\n    X = r.normal(0, 1, (n, 4))\n    z = np.where(g == 1, X @ WB, X @ WA)\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int), g\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("pembobotan ulang: butir kelompok B diberi bobot lebih besar pada model gabungan linear, bobot nol koma lima sampai dua puluh lima kali lipat, AUC kelompok A dan B, rata rata sepuluh ulangan")\nprint("bobot B | AUC kelompok A | AUC kelompok B")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y, g = buat(r, 3000); Xt, yt, gt = buat(r, 20000)\n    for w in (1, 5, 25):\n        bobot = np.where(g == 1, w, 1.0)\n        p = LogisticRegression(max_iter=500).fit(X, y, sample_weight=bobot).predict_proba(Xt)[:, 1]\n        res.setdefault(w, []).append((roc_auc_score(yt[gt == 0], p[gt == 0]), roc_auc_score(yt[gt == 1], p[gt == 1])))\nfor w, v in res.items():\n    print(w, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nprint("dua kelompok dengan laju positif dasar berbeda dan hubungan fitur yang sama, TPR dan FPR per kelompok pada ambang bersama lawan ambang per kelompok yang menyamakan TPR pada nol koma delapan di data validasi, rata rata sepuluh ulangan")\nprint("cara | TPR kelompok satu | FPR kelompok satu | TPR kelompok dua | FPR kelompok dua")\nres = {"ambang bersama nol koma lima": [], "ambang per kelompok": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        g = (r.random(n) < 0.3).astype(int)\n        X = r.normal(0, 1, (n, 4))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.4]) + np.where(g == 1, -1.2, 0.0)\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int), g\n    X, y, g = buat(4000); Xv, yv, gv = buat(10000); Xt, yt, gt = buat(20000)\n    m = LogisticRegression(max_iter=500).fit(np.hstack([X, g[:, None]]), y)\n    pv = m.predict_proba(np.hstack([Xv, gv[:, None]]))[:, 1]; pt = m.predict_proba(np.hstack([Xt, gt[:, None]]))[:, 1]\n    th = {}\n    for k in (0, 1):\n        pos = np.sort(pv[(gv == k) & (yv == 1)])\n        th[k] = pos[int(0.2 * len(pos))]\n    row1, row2 = [], []\n    for k in (0, 1):\n        mk = gt == k\n        for nama, t in (("ambang bersama nol koma lima", 0.5), ("ambang per kelompok", th[k])):\n            pr = pt[mk] > t; yy = yt[mk]\n            res[nama].append((k, pr[yy == 1].mean(), pr[yy == 0].mean()))\nfor nama, v in res.items():\n    v = np.array(v)\n    a = [v[v[:, 0] == k][:, 1:].mean(axis=0) for k in (0, 1)]\n    print(nama, round(float(a[0][0]), 3), round(float(a[0][1]), 3), round(float(a[1][0]), 3), round(float(a[1][1]), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("slice menurut banyaknya fitur yang kosong: tiga fitur masing masing kosong secara acak dengan peluang nol koma dua, diisi rata rata latih, AUC per slice dan ukurannya, rata rata sepuluh ulangan")\nprint("banyak fitur kosong | porsi data | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 3))\n        z = X @ np.array([1.0, 0.8, 0.6])\n        y = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        kosong = r.random((n, 3)) < 0.2\n        return X, y, kosong\n    X, y, k = buat(4000); Xt, yt, kt = buat(20000)\n    Xk = np.where(k, np.nan, X); Xtk = np.where(kt, np.nan, Xt)\n    rata = np.nanmean(Xk, axis=0)\n    A = np.where(np.isnan(Xk), rata, Xk); B = np.where(np.isnan(Xtk), rata, Xtk)\n    p = LogisticRegression(max_iter=500).fit(A, y).predict_proba(B)[:, 1]\n    n = kt.sum(1)\n    for c in (0, 1, 2):\n        mk = (n == c) if c < 2 else (n >= 2)\n        res.setdefault(c, []).append((mk.mean(), roc_auc_score(yt[mk], p[mk])))\nfor c, v in res.items():\n    print(c if c < 2 else "dua atau lebih", *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("model lama regresi logistik dan model baru boosting dibandingkan secara agregat dan pada delapan slice, dua kelompok kali empat kuantil fitur tiga, empat ribu butir latih dan dua puluh ribu butir uji, satu pembangkitan tunggal, slice yang memburuk lebih dari satu poin")\nr = np.random.default_rng(3)\ndef buat(n):\n    g = (r.random(n) < 0.3).astype(int)\n    X = r.normal(0, 1, (n, 5))\n    z = np.where(g == 1, X[:, :3] @ np.array([0.4, 0.8, 0.6]), X[:, :3] @ np.array([1.0, 0.8, 0.6]) + 0.8 * np.sin(2 * X[:, 3]))\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int), g\nX, y, g = buat(4000); Xt, yt, gt = buat(20000)\nF = lambda X, g: np.hstack([X, g[:, None]])\npl = LogisticRegression(max_iter=500).fit(F(X, g), y).predict_proba(F(Xt, gt))[:, 1]\npb = GradientBoostingClassifier(n_estimators=80, max_depth=3, random_state=0).fit(F(X, g), y).predict_proba(F(Xt, gt))[:, 1]\nprint("AUC agregat lama", round(roc_auc_score(yt, pl), 3), "baru", round(roc_auc_score(yt, pb), 3))\nbatas = np.quantile(Xt[:, 3], [0.25, 0.5, 0.75]); kb = np.digitize(Xt[:, 3], batas)\nburuk = 0\nprint("kelompok | kuantil | ukuran | AUC lama | AUC baru | perubahan")\nfor k in (0, 1):\n    for q in range(4):\n        mk = (gt == k) & (kb == q)\n        a, b = roc_auc_score(yt[mk], pl[mk]), roc_auc_score(yt[mk], pb[mk])\n        buruk += int(b < a - 0.01)\n        print(k, q, int(mk.sum()), round(a, 3), round(b, 3), round(b - a, 3))\nprint("slice yang memburuk lebih dari satu poin", buruk, "dari delapan")\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("kelompok B memiliki label yang lebih berderau, hubungan dasar sama, AUC model dibandingkan dengan AUC pemodel sempurna yang mengetahui peluang sebenarnya, rata rata sepuluh ulangan")\nprint("kelompok | AUC model | AUC pemodel sempurna | selisih")\nres = {0: [], 1: []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        g = (r.random(n) < 0.3).astype(int)\n        X = r.normal(0, 1, (n, 4))\n        z = X @ np.array([1.0, 0.8, 0.6, 0.4])\n        ps = 1 / (1 + np.exp(-z))\n        pn = np.where(g == 1, 0.5 + (ps - 0.5) * 0.4, ps)\n        return X, (r.random(n) < pn).astype(int), g, pn\n    X, y, g, _ = buat(4000); Xt, yt, gt, pn = buat(20000)\n    p = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    for k in (0, 1):\n        mk = gt == k\n        res[k].append((roc_auc_score(yt[mk], p[mk]), roc_auc_score(yt[mk], pn[mk])))\nfor k, v in res.items():\n    a = np.mean(v, axis=0)\n    print(k, round(float(a[0]), 3), round(float(a[1]), 3), round(float(a[1] - a[0]), 3))\n'

A1 = """
def campuran_akurasi(akur, porsi):
    t = sum(porsi)
    if not akur or t == 0:
        return None
    return round(sum(a * p for a, p in zip(akur, porsi)) / t, 3)
"""
A2 = """
def akurasi_slice(y, pred, slice_id):
    benar = {}
    total = {}
    for a, b, s in zip(y, pred, slice_id):
        total[s] = total.get(s, 0) + 1
        benar[s] = benar.get(s, 0) + int(a == b)
    return {s: round(benar[s] / total[s], 3) for s in total}
"""
A3 = """
def slice_terburuk(akur, ukuran, min_ukuran):
    terbaik = None
    for nama in sorted(akur):
        if ukuran.get(nama, 0) >= min_ukuran:
            if terbaik is None or akur[nama] < akur[terbaik]:
                terbaik = nama
    return terbaik
"""
A4 = """
def bin_kuantil(nilai, k):
    n = len(nilai)
    urut = sorted(range(n), key=lambda i: (nilai[i], i))
    out = [0] * n
    for rank, i in enumerate(urut):
        out[i] = rank * k // n
    return out
"""
B1 = """
def peluang_slice_buruk(k, alpha):
    return round(1 - (1 - alpha) ** k, 3)
"""
B2 = """
def bonferroni(pvals, alpha):
    m = len(pvals)
    if m == 0:
        return []
    return [i for i, p in enumerate(pvals) if p < alpha / m]
"""
B3 = """
def bobot_balik(slice_ids):
    n = len(slice_ids)
    if n == 0:
        return []
    hitung = {}
    for s in slice_ids:
        hitung[s] = hitung.get(s, 0) + 1
    k = len(hitung)
    return [round(n / (k * hitung[s]), 3) for s in slice_ids]
"""
B4 = """
def uji_dua_proporsi(k1, n1, k2, n2):
    if n1 == 0 or n2 == 0:
        return None
    p = (k1 + k2) / (n1 + n2)
    se = (p * (1 - p) * (1 / n1 + 1 / n2)) ** 0.5
    if se == 0:
        return None
    return round((k1 / n1 - k2 / n2) / se, 3)
"""
C1 = """
def selisih_slice(lama, baru):
    return {s: round(baru[s] - lama[s], 3) for s in lama if s in baru}
"""
C2 = """
def slice_memburuk(lama, baru, toleransi):
    return sorted(s for s in lama if s in baru and baru[s] < lama[s] - toleransi)
"""
C3 = """
def tpr_fpr(y, pred):
    tp = sum(1 for a, b in zip(y, pred) if a == 1 and b == 1)
    fn = sum(1 for a, b in zip(y, pred) if a == 1 and b == 0)
    fp = sum(1 for a, b in zip(y, pred) if a == 0 and b == 1)
    tn = sum(1 for a, b in zip(y, pred) if a == 0 and b == 0)
    tpr = tp / (tp + fn) if tp + fn else 0.0
    fpr = fp / (fp + tn) if fp + tn else 0.0
    return (round(tpr, 3), round(fpr, 3))
"""
C4 = """
def pola_kosong(baris):
    out = {}
    for b in baris:
        kunci = "".join("1" if v is None else "0" for v in b)
        out[kunci] = out.get(kunci, 0) + 1
    return out
"""

l1 = lesson(
    "H5-07-1",
    "Mengapa metrik agregat menipu: kelompok kecil, slice kebetulan, campuran uji, dan penemuan slice",
    35,
    [
        "Menjelaskan mengapa model yang baik secara agregat dapat gagal pada slice tertentu",
        "Membedakan slice yang benar benar buruk dari slice yang tampak buruk karena kebetulan",
        "Menjelaskan mengapa metrik agregat bergantung pada campuran data uji",
        "Mencari slice bermasalah dengan membagi fitur menjadi kotak kuantil"
    ],
    [
        tb("Apa itu slice", "Slice adalah bagian dari data yang didefinisikan oleh aturan sederhana: kelompok pengguna, rentang nilai fitur, sumber data, atau kombinasinya. Evaluasi berbasis slice menghitung metrik pada tiap slice, bukan hanya pada seluruh data. Alasannya sederhana: rata rata dapat menyembunyikan bagian yang gagal total bila bagian itu kecil atau bila keberhasilan di bagian lain menutupinya."),
        tb("Mengapa agregat tidak cukup", "Metrik agregat adalah rata rata tertimbang dari metrik slice, dengan bobot sesuai proporsi data. Slice yang kecil hampir tidak memengaruhi rata rata, sehingga kegagalan penuh pada sepuluh persen data hanya menggeser angka sedikit. Padahal pengguna di slice itu mengalami model yang tidak berguna, dan bila slice itu penting, dampaknya tidak sebanding dengan ukurannya."),
        CC(X1, "Kode membuat dua kelompok. Kelompok A berisi sembilan puluh persen data dan kelompok B sepuluh persen, dengan hubungan fitur dan label yang berbeda pada tiap kelompok. Satu regresi logistik dilatih pada tiga ribu butir gabungan lalu dinilai pada dua puluh ribu butir uji secara agregat dan per kelompok. Rata rata sepuluh ulangan.", "model_gabungan_kelompok.py"),
        tb("Membaca model gabungan", "AUC seluruh data sekitar nol koma tujuh tujuh empat. Pada kelompok A sekitar nol koma delapan nol lima. Pada kelompok B sekitar nol koma empat sembilan empat, sama dengan menebak acak. Angka agregat terlihat cukup baik, dan tidak ada tanda kegagalan penuh pada kelompok B bila hanya angka itu yang dilaporkan."),
        tb("Arti model gabungan", "Model belajar hubungan yang dominan di data, yaitu hubungan kelompok A, dan mengabaikan kelompok B karena kontribusinya pada loss kecil. Ini terjadi bila hubungan antar kelompok memang berbeda. Bila hubungannya sama, kelompok kecil ikut terlayani oleh model yang sama dan masalah ini tidak muncul. Contoh ini ekstrem, dengan hubungan yang saya buat berbeda, untuk memperlihatkan mekanismenya."),
        tb("Campuran data uji", "Metrik agregat bergantung pada campuran slice di data uji. Bila model dinilai pada data yang proporsi slice-nya berbeda dari proporsi di produksi, angka agregat tidak mewakili. Pengukuran per slice tidak terpengaruh campuran, sehingga lebih mudah dipindahkan antar data uji."),
        CC(X3, "Kode memakai model gabungan yang sama dan menilainya pada tiga data uji dengan porsi kelompok B sepuluh, lima puluh, dan sembilan puluh persen. Dilaporkan akurasi tiap kelompok dan akurasi agregat, rata rata sepuluh ulangan.", "campuran_uji.py"),
        tb("Membaca campuran uji", "Akurasi kelompok A tetap sekitar nol koma tujuh dua empat sampai nol koma tujuh dua sembilan dan akurasi kelompok B tetap sekitar nol koma empat sembilan tiga sampai nol koma empat sembilan enam pada ketiga campuran. Akurasi agregat turun dari sekitar nol koma tujuh nol lima ke nol koma enam satu dua dan nol koma lima satu delapan seiring bertambahnya kelompok B."),
        tb("Arti campuran uji", "Model identik, tetapi angka agregat bergerak sekitar sembilan belas poin hanya karena komposisi data uji. Membandingkan dua model pada data uji berbeda campuran menjadi tidak adil. Laporkan metrik per slice bersama proporsi slice, dan bila perlu hitung metrik agregat di bawah campuran yang diharapkan di produksi."),
        tb("Slice yang tampak buruk karena kebetulan", "Masalah sebaliknya juga ada. Bila data dibagi menjadi banyak slice kecil, beberapa slice akan tampak buruk hanya karena sampelnya kecil. Memeriksa banyak slice tanpa memperhitungkan ini menghasilkan banyak alarm palsu."),
        CC(X2, "Kode melatih regresi logistik pada data yang sama sekali tidak punya slice bermasalah, lalu membagi seribu butir uji menjadi dua puluh slice acak berisi lima puluh butir. Dibandingkan AUC keseluruhan dengan AUC slice terburuk dan terbaik, dua puluh ulangan.", "slice_kebetulan.py"),
        tb("Membaca slice kebetulan", "AUC keseluruhan sekitar nol koma delapan satu tiga. Slice terburuk di antara dua puluh slice acak rata rata sekitar nol koma enam tujuh empat, dan slice terbaik sekitar nol koma sembilan satu satu. Pada enam belas dari dua puluh ulangan slice terburuk berada lebih dari sepuluh poin di bawah AUC keseluruhan."),
        tb("Arti slice kebetulan", "Tidak ada yang salah dengan model ini, tetapi slice terburuk tampak sekitar empat belas poin lebih buruk dari keseluruhan hanya karena kebetulan. Slice kecil memberi metrik yang sangat goyah, dan mengambil yang paling buruk dari banyak slice selalu menghasilkan angka yang tampak buruk. Dua syarat menjadi penting: batasi ukuran minimum slice, dan uji apakah selisihnya lebih dari yang diharapkan dari kebetulan."),
        tb("Menemukan slice", "Slice yang penting tidak selalu sudah diketahui. Cara awal yang murah adalah membagi tiap fitur menjadi beberapa kotak kuantil, menghitung laju galat tiap kotak, dan melihat kotak yang menonjol. Cara ini hanya menemukan slice satu dimensi, tetapi cepat dan mudah dijelaskan."),
        CC(X4, "Kode membuat data tempat hubungan label dibalik pada butir dengan nilai fitur nomor dua di atas satu, dihitung dari nol. Model logistik dilatih lalu dinilai pada dua puluh ribu butir. Tiap lima fitur dibagi empat kotak kuantil dan tiga kotak dengan laju galat terbesar ditampilkan.", "penemuan_slice_kuantil.py"),
        tb("Membaca penemuan slice kuantil", "Laju galat keseluruhan sekitar nol koma tiga empat sembilan. Kotak teratas fitur nomor dua memiliki laju galat sekitar nol koma lima tiga empat dengan lima ribu butir. Dua kotak berikutnya, dari fitur nomor nol dan nomor satu, hanya sekitar nol koma empat nol satu dan nol koma tiga delapan tiga."),
        tb("Arti penemuan slice kuantil", "Kotak yang menonjol menunjuk pada fitur nomor dua, tempat pembalikan sebenarnya. Dua kotak berikutnya juga lebih tinggi dari rata rata, tetapi tidak jauh, dan tanpa pengetahuan bahwa fitur nomor dua adalah sumbernya, orang bisa ragu. Pelajaran: pemindaian kotak memberi petunjuk, bukan bukti, dan hasilnya perlu dicek dengan ukuran slice dan uji statistik seperti di pelajaran berikutnya."),
        tb("Slice yang layak diperiksa", "Slice dapat berasal dari tiga sumber. Pertama pengetahuan domain: kelompok pengguna, wilayah, perangkat, atau jenis konten yang diketahui berbeda. Kedua kegagalan masa lalu: tiap kegagalan yang pernah dilaporkan menjadi kandidat slice permanen. Ketiga penemuan otomatis, seperti pemindaian kotak kuantil. Daftar slice sebaiknya disimpan bersama kode evaluasi dan diperbarui seiring waktu, bukan dibuat ulang tiap kali dari ingatan."),
        tb("Slice dan kegagalan yang berat", "Tidak semua slice sama pentingnya. Slice yang gagal total pada kelompok yang rentan atau pada kasus yang mahal berbobot lebih besar daripada slice yang sedikit lebih buruk pada kasus biasa. Tentukan sejak awal slice mana yang punya ambang minimum yang wajib dipenuhi sebelum rilis, dan slice mana yang hanya dipantau. Ambang minimum membuat keputusan rilis tidak bergantung pada siapa yang kebetulan membaca laporan."),
        tb("Hubungan dengan modul sebelumnya", "Evaluasi slice melengkapi evaluasi offline yang dibahas pada modul sebelumnya. Selang bootstrap, pembagian menurut waktu, dan pemeriksaan duplikat berlaku pada tiap slice sama seperti pada seluruh data. Perbedaannya, slice lebih kecil, sehingga ketidakpastiannya lebih besar dan ukuran data uji per slice perlu diperhatikan sejak merancang set uji."),
        tb("Menyimpan slice sebagai bagian dari catatan", "Catat definisi tiap slice dan metriknya pada catatan run, seperti pada modul pencatatan eksperimen. Dengan demikian dua versi model dapat dibandingkan slice demi slice bertahun tahun kemudian, dan perubahan definisi slice tidak diam diam mengubah angka yang tampak membaik."),
        tb("Ukuran minimum slice", "Tidak ada angka ukuran minimum yang cocok untuk semua kasus. Sebagai patokan awal, slice dengan kurang dari beberapa puluh butir positif sulit diukur dengan AUC atau recall, karena satu butir saja menggeser metrik beberapa poin. Bila slice penting tetapi kecil, kumpulkan lebih banyak data untuk slice itu secara khusus, atau laporkan selang bootstrap yang lebar dan jangan menyimpulkan lebih dari yang didukung angkanya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan slice bermasalah yang saya tanam sendiri. Kelompok B pada contoh pertama memakai hubungan yang berbeda secara ekstrem supaya AUC jatuh ke tebakan acak, dan kasus nyata biasanya lebih halus. Contoh slice kebetulan memakai dua puluh slice dengan lima puluh butir, dan hasilnya berubah bila ukuran atau jumlah slice diubah."),
        E("H5-07-1-ex1", "mudah", "Tulis fungsi `campuran_akurasi(akur, porsi)` yang menghitung rata rata tertimbang akurasi slice dengan bobot `porsi`, dibulatkan tiga desimal. Kembalikan `None` bila daftar kosong atau jumlah bobot nol.", ST("campuran_akurasi", "akur, porsi"), PX("""
assert campuran_akurasi([0.9, 0.5], [0.9, 0.1]) == 0.86
assert campuran_akurasi([0.8], [1]) == 0.8
assert campuran_akurasi([], []) is None
assert campuran_akurasi([0.9, 0.5], [0.5, 0.5]) == 0.7
"""), "Jumlahkan hasil kali lalu bagi dengan jumlah bobot.", X(A1)),
        E("H5-07-1-ex2", "sedang", "Tulis fungsi `akurasi_slice(y, pred, slice_id)` yang mengembalikan kamus dari nama slice ke akurasi pada slice itu, dibulatkan tiga desimal.", ST("akurasi_slice", "y, pred, slice_id"), PX("""
assert akurasi_slice([1, 0, 1, 1], [1, 0, 1, 0], ["a", "a", "b", "b"]) == {"a": 1.0, "b": 0.5}
assert akurasi_slice([], [], []) == {}
assert akurasi_slice([1], [0], ["x"]) == {"x": 0.0}
"""), "Hitung benar dan total per slice dengan kamus.", X(A2)),
        E("H5-07-1-ex3", "sedang", "Tulis fungsi `slice_terburuk(akur, ukuran, min_ukuran)` yang mengembalikan nama slice dengan akurasi terkecil di antara slice yang berukuran `min_ukuran` atau lebih. Bila ada akurasi sama, pilih nama yang lebih awal secara abjad. Kembalikan `None` bila tidak ada slice yang memenuhi.", ST("slice_terburuk", "akur, ukuran, min_ukuran"), PX("""
assert slice_terburuk({"a": 0.9, "b": 0.5, "c": 0.6}, {"a": 100, "b": 10, "c": 100}, 50) == "c"
assert slice_terburuk({"a": 0.9}, {"a": 5}, 50) is None
assert slice_terburuk({"a": 0.5, "b": 0.5}, {"a": 9, "b": 9}, 1) == "a"
assert slice_terburuk({}, {}, 1) is None
"""), "Telusuri nama secara terurut dan ganti hanya bila akurasi lebih kecil.", X(A3)),
        E("H5-07-1-ex4", "menantang", "Tulis fungsi `bin_kuantil(nilai, k)` yang membagi `nilai` menjadi `k` kotak sama banyak menurut peringkat dan mengembalikan nomor kotak (dari nol) tiap butir pada urutan semula. Peringkat ditentukan dengan mengurutkan menurut nilai, dan bila nilai sama menurut indeks. Kotak butir berperingkat `r` dari `n` butir adalah `r * k // n`.", ST("bin_kuantil", "nilai, k"), PX("""
assert bin_kuantil([5, 1, 3, 2], 2) == [1, 0, 1, 0]
assert bin_kuantil([], 3) == []
assert bin_kuantil([4, 4, 4], 1) == [0, 0, 0]
assert bin_kuantil([1, 2, 3, 4, 5, 6], 3) == [0, 0, 1, 1, 2, 2]
"""), "Urutkan indeks menurut `(nilai, indeks)` lalu isi nomor kotak menurut peringkat.", X(A4)),
    ],
    [
        M("Hanya melaporkan metrik agregat.", "Hitung metrik per slice bersama ukuran tiap slice."),
        M("Membandingkan dua model pada data uji berbeda campuran slice.", "Gunakan data uji yang sama atau laporkan metrik per slice."),
        M("Menganggap slice terburuk pasti masalah nyata.", "Batasi ukuran minimum slice dan uji apakah selisihnya melebihi kebetulan."),
    ],
    [
        Q("Mengapa kegagalan pada kelompok kecil tidak terlihat pada metrik agregat?", ["Bobotnya pada rata rata sebanding ukurannya", "Metrik agregat memilih kelompok terbaik", "Kelompok kecil tidak dihitung", "Data kelompok kecil dibuang"], 0, "AUC agregat sekitar nol koma tujuh tujuh empat sedangkan kelompok B sekitar nol koma empat sembilan empat.", hint="Rata rata tertimbang."),
        Q("Apa yang terjadi pada akurasi agregat saat porsi kelompok B naik dari sepuluh ke sembilan puluh persen?", ["Turun sekitar sembilan belas poin padahal model sama", "Naik", "Tidak berubah", "Menjadi nol"], 0, "Dari sekitar nol koma tujuh nol lima ke sekitar nol koma lima satu delapan.", hint="Campuran data uji."),
        Q("Mengapa slice terburuk dari dua puluh slice acak tampak buruk?", ["Slice kecil memberi metrik goyah, dan memilih yang terburuk dari banyak slice selalu tampak buruk", "Model rusak", "Data bocor", "Label salah"], 0, "Pada enam belas dari dua puluh ulangan slice terburuk lebih dari sepuluh poin di bawah keseluruhan.", hint="Dua puluh pilihan."),
        Q("Apa kelebihan pemindaian kotak kuantil per fitur?", ["Murah dan menunjuk fitur yang mungkin menjadi sumber masalah", "Membuktikan penyebab", "Menemukan semua interaksi", "Memperbaiki model"], 0, "Kotak teratas fitur nomor dua sekitar nol koma lima tiga empat lawan keseluruhan sekitar nol koma tiga empat sembilan.", hint="Petunjuk bukan bukti."),
        Q("Apa yang sebaiknya dilaporkan bersama metrik per slice?", ["Ukuran tiap slice", "Hanya nama slice", "Seluruh data mentah", "Benih acak"], 0, "Ukuran menentukan seberapa stabil metrik slice itu.", hint="Slice kecil goyah."),
    ],
    [
        "Metrik agregat dapat menyembunyikan kegagalan pada slice kecil.",
        "Angka agregat bergantung pada campuran slice di data uji.",
        "Slice kecil memberi metrik goyah dan alarm palsu bila diperiksa banyak.",
        "Pemindaian kotak kuantil memberi petunjuk tentang slice bermasalah.",
    ],
    [],
)

l2 = lesson(
    "H5-07-2",
    "Menguji dan memperbaiki slice: pohon galat, koreksi uji ganda, interaksi kelompok, dan pembobotan",
    35,
    [
        "Menemukan slice kombinasi fitur dengan pohon yang memprediksi galat",
        "Menguji slice dengan uji dua proporsi dan koreksi untuk banyak slice",
        "Memperbaiki slice dengan interaksi, model terpisah, dan pembobotan",
        "Membaca kompromi antara slice saat memperbaiki satu slice"
    ],
    [
        tb("Dari petunjuk ke bukti", "Pelajaran sebelumnya menemukan kandidat slice. Pelajaran ini membahas tiga langkah berikutnya: mencari slice yang lebih tepat dengan aturan kombinasi, menguji apakah slice itu nyata, dan memperbaikinya tanpa merusak bagian lain."),
        tb("Pohon galat", "Pemindaian satu fitur tidak menemukan slice yang didefinisikan oleh dua fitur. Cara yang lebih kuat adalah melatih pohon keputusan dangkal untuk memprediksi apakah model salah pada tiap butir. Daun dengan laju galat tinggi dan ukuran cukup besar adalah kandidat slice, dengan aturan yang mudah dibaca karena berupa rangkaian perbandingan fitur."),
        CC(Y1, "Kode membuat data tempat hubungan label dibalik pada butir dengan fitur nomor dua di atas satu dan fitur nomor tiga di bawah nol, dihitung dari nol. Regresi logistik dilatih, lalu pohon kedalaman dua dengan daun minimum dua ratus dilatih untuk memprediksi indikator galat pada dua puluh ribu butir uji, dan tiap daun dicetak dengan ukuran dan laju galatnya.", "pohon_galat.py"),
        tb("Membaca pohon galat", "Laju galat keseluruhan sekitar nol koma tiga dua satu. Pohon menemukan daun dengan aturan fitur nomor dua lebih dari satu dan fitur nomor tiga sekitar nol atau kurang, berukuran sekitar seribu enam ratus empat puluh butir dengan laju galat sekitar nol koma tujuh empat lima. Tiga daun lain memiliki laju galat sekitar nol koma satu delapan empat, nol koma tiga nol empat, dan nol koma dua empat tiga."),
        tb("Arti pohon galat", "Aturan yang ditemukan hampir persis sama dengan slice yang saya tanam, dengan ambang kedua sekitar minus nol koma nol satu, sangat dekat dengan nol. Laju galat sekitar nol koma tujuh empat lebih buruk dari tebakan acak, tanda hubungan yang berbalik, bukan sekadar derau. Pohon galat tidak menjamin menemukan slice nyata, dan dapat mengusulkan aturan kebetulan, jadi hasilnya perlu diuji pada data lain."),
        tb("Menguji satu slice", "Untuk memutuskan apakah laju galat slice benar benar lebih tinggi dari sisanya, gunakan uji dua proporsi. Statistik z dihitung dari selisih dua proporsi dibagi galat baku gabungan. Hasilnya dibandingkan dengan sebaran normal baku untuk menghasilkan nilai p."),
        tb("Banyak slice, banyak uji", "Bila dua puluh slice diuji pada tingkat lima persen, kira kira satu slice akan ditandai walau tidak ada masalah sama sekali. Koreksi Bonferroni membagi tingkat dengan banyak uji, sehingga tiap slice diuji pada tingkat yang jauh lebih ketat dan kemungkinan paling sedikit satu alarm palsu tetap kira kira lima persen."),
        CC(Y2, "Kode mengulang dua ratus kali: dua puluh slice kandidat berukuran seratus diambil dari data dengan laju galat dua puluh lima persen merata, tiap slice diuji terhadap sisanya dengan uji dua proporsi. Dihitung berapa slice ditandai dengan dan tanpa koreksi Bonferroni, lalu daya mendeteksi slice yang laju galatnya benar benar empat puluh lima persen pada ukuran seratus dan empat ratus.", "uji_ganda.py"),
        tb("Membaca uji ganda", "Tanpa koreksi rata rata sekitar nol koma sembilan tujuh lima slice ditandai per pengulangan, dan sekitar enam puluh delapan persen pengulangan memiliki paling sedikit satu alarm palsu. Dengan Bonferroni hanya sekitar enam persen pengulangan memiliki alarm palsu. Slice yang benar benar buruk dengan laju galat nol koma empat lima terdeteksi pada sekitar sembilan puluh satu persen pengulangan bila berukuran seratus dan pada semua pengulangan bila berukuran empat ratus."),
        tb("Arti uji ganda", "Koreksi menekan alarm palsu menjadi kira kira lima persen, dan daya mendeteksi selisih sebesar dua puluh poin tetap tinggi. Pada selisih yang lebih kecil, misalnya lima poin, daya akan turun jauh dan slice kecil yang benar benar buruk tidak terdeteksi. Itu harga koreksi: lebih sedikit alarm palsu, tetapi lebih banyak masalah kecil yang terlewat. Pilihan antara keduanya bergantung pada biaya memeriksa alarm lawan biaya melewatkan masalah."),
        tb("Memperbaiki slice", "Setelah slice terkonfirmasi, ada beberapa jalan. Tambahkan fitur indikator slice dan interaksinya dengan fitur lain pada model yang sama. Latih model terpisah untuk slice itu. Beri bobot lebih pada butir slice. Atau kumpulkan data baru untuk slice itu. Tiap jalan punya kompromi yang perlu diukur pada seluruh slice, bukan hanya pada slice yang diperbaiki."),
        CC(Y3, "Kode membandingkan tiga cara menangani kelompok B yang kecil: model gabungan, model gabungan dengan indikator kelompok dan interaksi indikator dengan tiap fitur, dan model terpisah yang dilatih hanya pada butir B. AUC dihitung pada kelompok A dan B dari dua puluh ribu butir uji, tiga ribu butir latih, rata rata sepuluh ulangan.", "perbaikan_slice.py"),
        tb("Membaca perbaikan slice", "Model gabungan memberi AUC sekitar nol koma delapan nol lima pada kelompok A dan nol koma empat sembilan empat pada kelompok B. Model dengan interaksi memberi sekitar nol koma delapan nol delapan dan nol koma tujuh empat sembilan. Model terpisah memberi sekitar nol koma tujuh empat sembilan pada kelompok B, tetapi hanya sekitar nol koma empat lima sembilan pada kelompok A."),
        tb("Arti perbaikan slice", "Interaksi memperbaiki kelompok B sekitar dua puluh lima poin tanpa mengorbankan kelompok A. Model terpisah memberi hasil sama untuk kelompok B tetapi hanya boleh dipakai pada kelompok B, karena pada kelompok A ia lebih buruk dari acak. Ini berarti aturan perutean harus benar dan dijaga: model terpisah yang salah rute sangat merusak. Hasil ini bergantung pada tiga ratus butir B yang cukup untuk satu model sederhana, dan pada slice yang lebih kecil model terpisah kemungkinan besar jauh lebih goyah, meski itu tidak diuji di sini."),
        tb("Pembobotan ulang", "Cara lain adalah memberi bobot lebih besar pada butir slice yang kecil saat melatih satu model. Cara ini tidak menambah kapasitas model. Bila satu model linear tidak dapat melayani dua hubungan yang berbeda sekaligus, pembobotan hanya memindahkan kesalahan dari satu kelompok ke kelompok lain."),
        CC(Y4, "Kode melatih regresi logistik gabungan dengan butir kelompok B diberi bobot satu, lima, dan dua puluh lima kali lipat dibanding kelompok A. AUC kelompok A dan B dari dua puluh ribu butir uji, rata rata sepuluh ulangan.", "pembobotan_slice.py"),
        tb("Membaca pembobotan", "Dengan bobot satu AUC kelompok A sekitar nol koma delapan nol lima dan kelompok B nol koma empat sembilan empat. Dengan bobot lima A turun ke sekitar nol koma tujuh enam dua dan B naik ke nol koma lima sembilan nol. Dengan bobot dua puluh lima A turun ke sekitar nol koma lima tujuh tiga dan B naik ke nol koma tujuh dua enam."),
        tb("Arti pembobotan", "Satu model linear hanya dapat memilih antara melayani A atau B, dan bobot hanya menggeser pilihannya. Model yang cukup ekspresif, atau interaksi seperti pada contoh sebelumnya, adalah jalan keluar dari kompromi ini. Karena itu setiap perbaikan slice dinilai pada semua slice dan bukan hanya pada slice yang diperbaiki."),
        tb("Mengonfirmasi pada data lain", "Aturan slice yang ditemukan dari satu data uji sebaiknya dikonfirmasi pada data lain, misalnya bulan berikutnya atau sampel terpisah. Aturan yang hanya muncul pada satu data besar kemungkinan adalah kebetulan, apalagi bila dicari dari banyak kemungkinan. Konfirmasi sederhana adalah menghitung laju galat slice pada data baru dan membandingkannya dengan angka awal. Bila angkanya bertahan, slice itu layak masuk daftar permanen."),
        tb("Biaya perbaikan", "Setiap perbaikan slice punya biaya: fitur tambahan perlu dipelihara, model terpisah perlu pemantauan sendiri, dan pembobotan membuat keputusan lebih sulit dijelaskan. Bandingkan biaya itu dengan keuntungan pada slice. Perbaikan paling murah sering berupa pengumpulan data yang lebih baik untuk slice, bukan perubahan model, tetapi itu perlu waktu dan koordinasi dengan pihak yang mengumpulkan data."),
        tb("Menutup lingkaran", "Setelah perbaikan, jalankan kembali seluruh evaluasi slice dan catat hasilnya bersama versi model. Slice yang diperbaiki tetap dipantau karena perbaikan dapat luntur saat data berubah. Slice baru yang muncul dari pemantauan ditambahkan ke daftar, sehingga daftar slice tumbuh dari pengalaman dan tidak tetap seperti saat pertama dibuat."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan slice yang saya tanam. Hubungan pada kelompok B dibuat berbeda sekali sehingga interaksi menyelesaikan hampir semua masalah, dan pada data nyata perbedaan antar kelompok lebih halus serta perbaikannya lebih kecil. Daya uji pada contoh uji ganda berlaku untuk selisih dua puluh poin yang saya pilih."),
        E("H5-07-2-ex1", "mudah", "Tulis fungsi `peluang_slice_buruk(k, alpha)` yang mengembalikan peluang paling sedikit satu dari `k` slice bebas ditandai secara keliru pada tingkat `alpha`, yaitu `1 - (1 - alpha) ** k`, dibulatkan tiga desimal.", ST("peluang_slice_buruk", "k, alpha"), PX("""
assert peluang_slice_buruk(20, 0.05) == 0.642
assert peluang_slice_buruk(1, 0.05) == 0.05
assert peluang_slice_buruk(0, 0.05) == 0.0
assert peluang_slice_buruk(10, 0.01) == 0.096
"""), "Hitung peluang tidak ada alarm palsu lalu kurangkan dari satu.", X(B1)),
        E("H5-07-2-ex2", "sedang", "Tulis fungsi `bonferroni(pvals, alpha)` yang mengembalikan daftar indeks nilai p yang kurang dari `alpha` dibagi banyak uji. Kembalikan daftar kosong bila `pvals` kosong.", ST("bonferroni", "pvals, alpha"), PX("""
assert bonferroni([0.001, 0.2, 0.01], 0.05) == [0, 2]
assert bonferroni([], 0.05) == []
assert bonferroni([0.04], 0.05) == [0]
assert bonferroni([0.04, 0.5], 0.05) == []
"""), "Hitung ambang `alpha / m` satu kali.", X(B2)),
        E("H5-07-2-ex3", "sedang", "Tulis fungsi `bobot_balik(slice_ids)` yang memberi tiap butir bobot `n / (k * jumlah_slice)` dengan `n` banyak butir, `k` banyak slice berbeda, dan `jumlah_slice` banyak butir pada slice butir itu. Bulatkan tiga desimal dan kembalikan daftar kosong bila kosong.", ST("bobot_balik", "slice_ids"), PX("""
assert bobot_balik(["a", "a", "a", "b"]) == [0.667, 0.667, 0.667, 2.0]
assert bobot_balik([]) == []
assert bobot_balik(["x", "x"]) == [1.0, 1.0]
"""), "Hitung banyak butir per slice dulu.", X(B3)),
        E("H5-07-2-ex4", "menantang", "Tulis fungsi `uji_dua_proporsi(k1, n1, k2, n2)` yang menghitung statistik z, yaitu `(k1/n1 - k2/n2)` dibagi `sqrt(p * (1 - p) * (1/n1 + 1/n2))` dengan `p = (k1 + k2) / (n1 + n2)`, dibulatkan tiga desimal. Kembalikan `None` bila salah satu ukuran nol atau penyebutnya nol.", ST("uji_dua_proporsi", "k1, n1, k2, n2"), PX("""
assert uji_dua_proporsi(30, 100, 20, 100) == 1.633
assert uji_dua_proporsi(0, 10, 0, 10) is None
assert uji_dua_proporsi(5, 0, 5, 10) is None
assert uji_dua_proporsi(10, 100, 30, 100) == -3.536
"""), "Proporsi gabungan dipakai pada galat baku.", X(B4)),
    ],
    [
        M("Menerima aturan slice dari pohon galat tanpa uji.", "Uji pada data lain dan hitung ukuran serta selisih terhadap sisanya."),
        M("Menguji banyak slice pada tingkat lima persen tanpa koreksi.", "Pakai koreksi seperti Bonferroni atau konfirmasi pada data baru."),
        M("Memperbaiki satu slice tanpa memeriksa slice lain.", "Nilai semua slice sebelum dan sesudah tiap perubahan."),
    ],
    [
        Q("Apa yang dilatih pohon galat untuk diprediksi?", ["Apakah model salah pada tiap butir", "Label asli", "Probabilitas kelas", "Ukuran slice"], 0, "Daun dengan laju galat tinggi dan ukuran cukup menjadi kandidat slice.", hint="Indikator galat."),
        Q("Berapa kira kira peluang paling sedikit satu alarm palsu di antara dua puluh uji pada tingkat lima persen tanpa koreksi?", ["Sekitar enam puluh empat persen", "Lima persen", "Nol", "Seratus persen"], 0, "Simulasi memberi sekitar enam puluh delapan persen dan rumus memberi sekitar nol koma enam empat dua.", hint="Satu dikurangi sembilan puluh lima persen pangkat dua puluh."),
        Q("Apa harga koreksi Bonferroni?", ["Daya turun sehingga slice kecil yang benar benar buruk lebih mudah terlewat", "Lebih banyak alarm palsu", "Slice menghilang", "Data bertambah"], 0, "Alarm palsu turun ke sekitar enam persen, dan daya pada selisih dua puluh poin masih tinggi tetapi turun pada selisih kecil.", hint="Ambang lebih ketat."),
        Q("Mengapa model terpisah untuk kelompok B berbahaya bila salah rute?", ["Pada kelompok A ia lebih buruk dari acak", "Ia selalu lambat", "Ia tidak dapat dilatih", "Ia mengubah label"], 0, "AUC model terpisah pada kelompok A sekitar nol koma empat lima sembilan.", hint="Lihat kolom A."),
        Q("Apa yang dilakukan pembobotan pada satu model linear yang tidak dapat melayani dua kelompok sekaligus?", ["Memindahkan kesalahan dari satu kelompok ke kelompok lain", "Menyelesaikan semua masalah", "Menghapus kelompok kecil", "Menaikkan AUC kedua kelompok"], 0, "Bobot dua puluh lima menaikkan B ke sekitar nol koma tujuh dua enam dan menurunkan A ke sekitar nol koma lima tujuh tiga.", hint="Bandingkan tiga bobot."),
    ],
    [
        "Pohon galat dapat menemukan slice kombinasi fitur yang perlu diuji.",
        "Uji ganda memerlukan koreksi, dengan harga berupa daya yang lebih rendah.",
        "Interaksi atau model terpisah memperbaiki kelompok kecil, bila rute benar.",
        "Pembobotan hanya memindahkan kesalahan pada model yang tidak cukup ekspresif.",
    ],
    [],
)

l3 = lesson(
    "H5-07-3",
    "Slice dalam praktik: ambang per kelompok, nilai kosong, perbandingan versi, dan batas yang dapat dicapai",
    35,
    [
        "Membandingkan TPR dan FPR antar kelompok pada ambang bersama dan ambang per kelompok",
        "Menjadikan pola nilai kosong sebagai slice",
        "Membandingkan dua versi model slice demi slice",
        "Memisahkan slice yang sulit karena derau label dari slice yang dilayani buruk"
    ],
    [
        tb("Slice yang sering diperiksa", "Beberapa slice muncul di hampir semua proyek: kelompok pengguna, pola nilai kosong, periode waktu, dan sumber data. Pelajaran ini membahas empat contoh dengan keputusan yang berbeda: menetapkan ambang, memahami pola nilai kosong, memutuskan rilis versi baru, dan menilai apakah angka rendah pada satu slice adalah kesalahan model."),
        tb("Ambang bersama dan kelompok", "Satu ambang untuk semua kelompok memberi laju positif benar dan positif palsu yang berbeda antar kelompok bila laju dasar atau sebaran skornya berbeda. Itu bukan selalu kesalahan model, tetapi pembuat keputusan perlu melihatnya. Alternatif adalah ambang per kelompok yang dipilih pada data validasi untuk menyamakan satu ukuran, misalnya laju positif benar."),
        CC(Z1, "Kode membuat dua kelompok dengan hubungan fitur yang sama tetapi laju positif dasar berbeda, kelompok dua sebesar tiga puluh persen data dengan laju lebih rendah. Dibandingkan TPR dan FPR tiap kelompok pada ambang bersama nol koma lima dengan ambang per kelompok yang menyamakan TPR sekitar nol koma delapan pada data validasi, rata rata sepuluh ulangan.", "ambang_per_kelompok.py"),
        tb("Membaca ambang per kelompok", "Pada ambang bersama TPR kelompok satu sekitar nol koma tujuh dua enam dan FPR sekitar nol koma dua enam dua. TPR kelompok dua hanya sekitar nol koma empat tujuh satu dengan FPR sekitar nol koma nol sembilan sembilan. Dengan ambang per kelompok TPR menjadi sekitar nol koma delapan nol tiga dan nol koma delapan satu nol, sedangkan FPR keduanya sekitar nol koma tiga lima nol."),
        tb("Arti ambang per kelompok", "Ambang bersama membuat kelompok dua hanya tertangkap sekitar separuh kasus positifnya, dengan FPR yang rendah. Menyamakan TPR menaikkan FPR kelompok dua dari sekitar sepuluh persen ke tiga puluh lima persen, dan FPR kelompok satu dari dua puluh enam ke tiga puluh lima persen. Setiap pilihan memindahkan biaya antar kelompok. Penyamaan FPR yang hampir persis pada contoh ini kemungkinan besar akibat hubungan yang saya buat sama untuk kedua kelompok, meski tidak saya uji secara terpisah, dan tidak dapat diharapkan pada data nyata. Keputusan antara ukuran keadilan yang mana bukan keputusan teknis semata dan perlu melibatkan pihak yang terdampak."),
        tb("Pola nilai kosong sebagai slice", "Nilai kosong sering tidak seragam: sebagian butir lengkap dan sebagian kehilangan beberapa fitur. Butir dengan lebih banyak nilai kosong biasanya memberi informasi lebih sedikit, sehingga model yang diisi dengan rata rata akan lebih buruk di sana. Mengiris data menurut banyak nilai kosong menunjukkan seberapa besar kerugiannya."),
        CC(Z2, "Kode membuat data dengan tiga fitur yang masing masing kosong secara acak dengan peluang nol koma dua, mengisi nilai kosong dengan rata rata latih, dan menghitung AUC menurut banyak fitur kosong pada tiap butir uji, bersama porsi data tiap slice. Rata rata sepuluh ulangan.", "slice_nilai_kosong.py"),
        tb("Membaca slice nilai kosong", "Butir tanpa nilai kosong berporsi sekitar nol koma lima satu lima dan memberi AUC sekitar nol koma delapan nol satu. Butir dengan satu fitur kosong berporsi sekitar nol koma tiga delapan dua dengan AUC sekitar nol koma tujuh empat empat. Butir dengan dua atau lebih fitur kosong berporsi sekitar nol koma satu nol tiga dengan AUC sekitar nol koma enam lima lima."),
        tb("Arti slice nilai kosong", "AUC turun sekitar enam poin untuk satu fitur yang hilang dan sekitar sembilan poin lagi untuk dua atau lebih, sehingga butir dengan lebih banyak nilai kosong dilayani lebih buruk. Slice dengan dua atau lebih fitur kosong hanya sepersepuluh data tetapi memiliki AUC lebih dari empat belas poin di bawah slice lengkap. Itu tidak mengejutkan karena informasi memang hilang. Pemantauan di produksi perlu menghitung porsi tiap slice, karena bila nilai kosong naik, metrik agregat turun walau modelnya tidak berubah."),
        tb("Membandingkan dua versi", "Keputusan merilis versi baru biasanya didasarkan pada metrik agregat. Padahal dua model dengan metrik agregat yang sama dapat berbeda jauh pada slice. Perbandingan slice demi slice menunjukkan di mana versi baru lebih baik dan di mana lebih buruk, sehingga keputusan dapat mempertimbangkan slice mana yang penting."),
        CC(Z3, "Kode membandingkan regresi logistik sebagai versi lama dan boosting sebagai versi baru pada data dengan dua kelompok. Dihitung AUC agregat dan AUC pada delapan slice, dua kelompok dikali empat kuantil fitur nomor tiga, pada dua puluh ribu butir uji, satu pembangkitan tunggal. Dihitung berapa slice yang memburuk lebih dari satu poin.", "banding_versi_slice.py"),
        tb("Membaca banding versi", "AUC agregat versi lama dan baru sama, sekitar nol koma tujuh delapan dua. Pada tingkat slice dua slice naik, sekitar nol koma nol nol enam dan nol koma nol nol delapan, dan enam slice turun, dengan penurunan sekitar nol koma nol nol tujuh sampai nol koma nol satu dua. Tiga slice turun lebih dari satu poin."),
        tb("Arti banding versi", "Metrik agregat yang identik menyembunyikan bahwa enam dari delapan slice memburuk sedikit. Saya tidak menguji mengapa AUC agregat tidak ikut turun, dan salah satu kemungkinannya adalah bahwa urutan antar slice pada model baru lebih baik, tetapi itu tidak diperiksa. Karena hanya satu pembangkitan data, selisih sekecil satu poin per slice masih dalam derau. Aturan yang baik adalah menetapkan lebih dulu slice yang tidak boleh turun lebih dari batas tertentu, lalu memeriksa dengan selang ketidakpastian."),
        tb("Batas yang dapat dicapai", "Slice dengan metrik rendah tidak selalu berarti model gagal melayaninya. Bila labelnya sendiri berderau, tidak ada model yang dapat mencapai angka tinggi. Untuk membedakan, bandingkan metrik model dengan batas yang dapat dicapai pada slice itu, misalnya metrik pemodel sempurna yang mengetahui peluang sebenarnya, bila dapat diperkirakan."),
        CC(Z4, "Kode membuat dua kelompok dengan hubungan dasar sama tetapi label kelompok B lebih berderau. AUC model dibandingkan dengan AUC pemodel sempurna yang memakai peluang sebenarnya pada tiap kelompok, dua puluh ribu butir uji, rata rata sepuluh ulangan.", "batas_dicapai.py"),
        tb("Membaca batas dicapai", "Pada kelompok A AUC model sekitar nol koma delapan nol sembilan dan AUC pemodel sempurna sekitar nol koma delapan satu nol. Pada kelompok B AUC model dan pemodel sempurna sama, sekitar nol koma enam dua delapan. Selisih keduanya sekitar nol pada kedua kelompok."),
        tb("Arti batas dicapai", "AUC kelompok B jauh lebih rendah, tetapi bukan karena model melayaninya dengan buruk: pemodel sempurna pun hanya mencapai angka yang sama. Memperbaiki model tidak menolong. Yang menolong adalah memperbaiki label atau mengumpulkan fitur yang lebih informatif. Pada data nyata pemodel sempurna tidak tersedia, dan batas dicapai hanya dapat diperkirakan, misalnya dari kesepakatan antar pemberi label."),
        tb("Memilih slice untuk dipantau", "Daftar slice yang dipantau sebaiknya pendek dan bermakna, bukan semua kombinasi yang mungkin. Pilih slice yang punya alasan bisnis atau risiko, slice yang pernah gagal, dan beberapa slice teknis seperti pola nilai kosong dan sumber data. Tiap slice memerlukan ukuran minimum, metrik, dan ambang peringatan yang ditulis jelas. Daftar yang terlalu panjang menghasilkan alarm yang diabaikan orang."),
        tb("Slice dan keputusan rilis", "Keputusan rilis dapat dituliskan sebagai aturan sederhana: metrik utama agregat tidak boleh turun, dan tidak ada slice wajib yang turun melebihi batasnya. Aturan ini membuat keputusan dapat diperiksa dan tidak bergantung pada ingatan. Bila ada slice yang memburuk karena alasan yang disengaja, catat alasannya dan siapa yang menyetujui."),
        tb("Menghubungkan ke pemantauan", "Slice yang dievaluasi offline juga perlu dipantau di produksi. Porsi tiap slice dapat berubah, dan metrik agregat akan bergerak tanpa ada perubahan pada model. Catat proporsi slice pada tiap periode bersama metriknya, dan bandingkan dengan proporsi pada data uji. Modul tentang deployment akan melanjutkan pembahasan ini pada sisi pemantauan sistem yang berjalan."),
        tb("Kejujuran tentang slice yang tidak diukur", "Tidak semua slice dapat diukur, karena label atau atribut kelompok tidak selalu tersedia. Katakan dengan jelas slice mana yang tidak diukur dan mengapa, supaya pembaca laporan tidak menganggap ketiadaan angka sebagai ketiadaan masalah. Kadang pengumpulan atribut yang tepat dan sah adalah langkah pertama sebelum evaluasi slice dapat dilakukan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi. Contoh ambang per kelompok sengaja memakai hubungan yang sama pada kedua kelompok, sehingga hasil FPR sama hanyalah akibat rancangan data dan tidak dapat diharapkan pada data nyata. Contoh banding versi memakai satu pembangkitan data sehingga selisih kecil tidak dapat dianggap pasti. Pemodel sempurna pada contoh batas dicapai tidak tersedia di dunia nyata."),
        E("H5-07-3-ex1", "mudah", "Tulis fungsi `selisih_slice(lama, baru)` yang menerima dua kamus slice ke metrik dan mengembalikan kamus selisih `baru - lama` dibulatkan tiga desimal untuk slice yang ada di kedua kamus.", ST("selisih_slice", "lama, baru"), PX("""
assert selisih_slice({"a": 0.8, "b": 0.7}, {"a": 0.85, "c": 0.9}) == {"a": 0.05}
assert selisih_slice({}, {}) == {}
assert selisih_slice({"a": 0.8}, {"a": 0.7}) == {"a": -0.1}
"""), "Telusuri kunci `lama` dan lewati yang tidak ada di `baru`.", X(C1)),
        E("H5-07-3-ex2", "sedang", "Tulis fungsi `slice_memburuk(lama, baru, toleransi)` yang mengembalikan daftar terurut nama slice yang ada di kedua kamus dan nilai barunya lebih kecil dari nilai lama dikurangi `toleransi`.", ST("slice_memburuk", "lama, baru, toleransi"), PX("""
assert slice_memburuk({"a": 0.8, "b": 0.7, "c": 0.6}, {"a": 0.79, "b": 0.65, "c": 0.7}, 0.02) == ["b"]
assert slice_memburuk({"a": 0.5}, {"a": 0.5}, 0) == []
assert slice_memburuk({"a": 0.5}, {}, 0) == []
"""), "Gunakan perbandingan tegas dan urutkan hasilnya.", X(C2)),
        E("H5-07-3-ex3", "sedang", "Tulis fungsi `tpr_fpr(y, pred)` yang mengembalikan pasangan laju positif benar dan laju positif palsu dibulatkan tiga desimal. Bila penyebut nol, nilainya `0.0`.", ST("tpr_fpr", "y, pred"), PX("""
assert tpr_fpr([1, 1, 0, 0], [1, 0, 1, 0]) == (0.5, 0.5)
assert tpr_fpr([1, 1], [1, 1]) == (1.0, 0.0)
assert tpr_fpr([0, 0], [0, 0]) == (0.0, 0.0)
assert tpr_fpr([], []) == (0.0, 0.0)
"""), "Hitung empat sel tabel kebingungan lebih dulu.", X(C3)),
        E("H5-07-3-ex4", "menantang", "Tulis fungsi `pola_kosong(baris)` yang menerima daftar baris dengan nilai `None` sebagai nilai kosong, dan mengembalikan kamus dari pola ke jumlah baris. Pola adalah teks dengan satu karakter per kolom: `\"1\"` bila kosong dan `\"0\"` bila ada.", ST("pola_kosong", "baris"), PX("""
assert pola_kosong([[1, None, 3], [None, 2, 3], [1, None, 3]]) == {"010": 2, "100": 1}
assert pola_kosong([]) == {}
assert pola_kosong([[1, 2]]) == {"00": 1}
"""), "Bangun teks pola dengan `join` lalu hitung dengan kamus.", X(C4)),
    ],
    [
        M("Memilih satu ambang untuk semua kelompok tanpa melihat TPR dan FPR per kelompok.", "Hitung TPR dan FPR tiap kelompok dan diskusikan ukuran yang dipakai."),
        M("Merilis versi baru karena metrik agregat sama atau naik.", "Bandingkan slice demi slice dan tetapkan slice yang tidak boleh turun."),
        M("Mengira slice berangka rendah pasti dilayani buruk.", "Bandingkan dengan batas yang dapat dicapai sebelum memperbaiki model."),
    ],
    [
        Q("Apa yang terjadi pada TPR kelompok dua pada ambang bersama dalam contoh?", ["Hanya sekitar nol koma empat tujuh satu, jauh di bawah kelompok satu", "Sama dengan kelompok satu", "Nol", "Satu"], 0, "TPR kelompok satu sekitar nol koma tujuh dua enam pada ambang yang sama.", hint="Bandingkan dua kelompok."),
        Q("Apa kompromi menyamakan TPR antar kelompok pada contoh?", ["FPR kedua kelompok naik menjadi sekitar nol koma tiga lima", "Akurasi naik pada semua kelompok", "FPR turun", "Tidak ada kompromi"], 0, "FPR kelompok dua naik dari sekitar nol koma nol sembilan sembilan dan kelompok satu dari sekitar nol koma dua enam dua.", hint="Lihat FPR sebelum dan sesudah."),
        Q("Bagaimana AUC berubah menurut banyak fitur yang hilang pada contoh nilai kosong?", ["Turun sekitar enam poin untuk satu fitur hilang dan lebih dalam untuk dua atau lebih", "Tidak berubah", "Turun sekitar tiga puluh poin untuk satu fitur", "Naik"], 0, "Dari sekitar nol koma delapan nol satu ke nol koma tujuh empat empat ke nol koma enam lima lima.", hint="Tiga baris."),
        Q("Apa yang ditunjukkan perbandingan versi pada contoh?", ["Metrik agregat sama menyembunyikan enam slice yang sedikit memburuk", "Versi baru lebih baik di semua slice", "Versi baru gagal total", "Slice tidak berguna"], 0, "AUC agregat sama pada sekitar nol koma tujuh delapan dua sedangkan enam dari delapan slice turun.", hint="Bandingkan agregat dengan slice."),
        Q("Mengapa AUC rendah pada kelompok B tidak menandakan model buruk pada contoh batas dicapai?", ["Pemodel sempurna pun hanya mencapai sekitar nol koma enam dua delapan", "Model B terlalu kecil", "Data B terlalu banyak", "Fitur B hilang"], 0, "Selisih model dan pemodel sempurna sekitar nol pada kedua kelompok.", hint="Lihat kolom pemodel sempurna."),
    ],
    [
        "Ambang bersama dapat memberi TPR dan FPR berbeda antar kelompok, dan menyamakannya memindahkan biaya.",
        "Pola nilai kosong adalah slice yang perlu dipantau porsinya.",
        "Bandingkan versi model slice demi slice, bukan hanya secara agregat.",
        "Bandingkan slice rendah dengan batas yang dapat dicapai sebelum memperbaiki model.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 7, "Evaluasi berbasis slice", 105, [
    "Menjelaskan mengapa metrik agregat menyembunyikan kegagalan slice dan menemukan slice dengan kotak kuantil dan pohon galat",
    "Menguji slice dengan koreksi uji ganda dan memperbaikinya dengan interaksi, model terpisah, atau pembobotan",
    "Memakai slice untuk memutuskan ambang, memantau nilai kosong, membandingkan versi, dan menilai batas yang dapat dicapai"
], [l1, l2, l3], video, REF)
