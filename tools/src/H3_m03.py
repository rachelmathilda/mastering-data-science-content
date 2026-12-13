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

X1 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat_lf(r, y, cov, acc):\n    n = len(y)\n    ada = r.random(n) < cov\n    benar = r.random(n) < acc\n    out = np.where(benar, y, 1 - y).astype(float)\n    out[~ada] = np.nan\n    return out\n\nr = np.random.default_rng(31)\nn = 30000\ny = (r.random(n) < 0.5).astype(int)\nspec = [(0.6, 0.85), (0.4, 0.75), (0.5, 0.65), (0.3, 0.9), (0.7, 0.6), (0.45, 0.8)]\nL = np.array([buat_lf(r, y, c, a) for c, a in spec]).T\nprint("tiga puluh ribu butir, enam fungsi pelabelan independen, kelas seimbang")\nprint("fungsi | cakupan | akurasi sebenarnya pada butir tercakup | akurasi ditaksir tanpa label emas")\ns = np.where(np.isnan(L), 0.0, 2 * L - 1)\ndef e(i, j):\n    m = ~np.isnan(L[:, i]) & ~np.isnan(L[:, j])\n    return float((s[m, i] * s[m, j]).mean())\nest = []\nfor i in range(6):\n    vals = []\n    for j in range(6):\n        for k in range(j + 1, 6):\n            if i in (j, k):\n                continue\n            vals.append(math.sqrt(e(i, j) * e(i, k) / e(j, k)))\n    est.append((1 + float(np.mean(vals))) / 2)\nfor i, (c, a) in enumerate(spec):\n    m = ~np.isnan(L[:, i])\n    print(i + 1, round(float(m.mean()), 3), round(float((L[m, i] == y[m]).mean()), 3), round(est[i], 3))\ntercakup = (~np.isnan(L)).any(axis=1)\nprint("cakupan gabungan", round(float(tercakup.mean()), 3))\nkonf = np.array([len(set(row[~np.isnan(row)])) > 1 for row in L])\nprint("butir dengan suara bertentangan", round(float(konf.mean()), 3))\nmv = np.where(s.sum(axis=1) > 0, 1, np.where(s.sum(axis=1) < 0, 0, -1))\nok = tercakup & (mv >= 0)\nprint("suara mayoritas: butir berlabel", round(float(ok.mean()), 3), "akurasi", round(float((mv[ok] == y[ok]).mean()), 3))\nw = np.array([math.log(a / (1 - a)) for a in est])\nsc = np.where(np.isnan(L), 0.0, (2 * L - 1) * w).sum(axis=1)\nokw = tercakup & (sc != 0)\npw = (sc > 0).astype(int)\nprint("suara berbobot taksiran: butir berlabel", round(float(okw.mean()), 3), "akurasi", round(float((pw[okw] == y[okw]).mean()), 3))\nsama = ok & okw\nprint("pada butir yang sama dengan suara mayoritas: mayoritas", round(float((mv[sama] == y[sama]).mean()), 3), "berbobot", round(float((pw[sama] == y[sama]).mean()), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat_lf(r, y, cov, acc):\n    n = len(y)\n    ada = r.random(n) < cov\n    benar = r.random(n) < acc\n    out = np.where(benar, y, 1 - y).astype(float)\n    out[~ada] = np.nan\n    return out\n\nr = np.random.default_rng(32)\nn = 30000\ny = (r.random(n) < 0.5).astype(int)\ndasar = [buat_lf(r, y, 0.8, 0.75) for _ in range(3)]\nlemah = buat_lf(r, y, 0.8, 0.6)\nprint("tiga fungsi independen berakurasi nol koma tujuh lima, ditambah salinan satu fungsi lemah (akurasi nol koma enam)")\nprint("jumlah salinan fungsi lemah | akurasi suara mayoritas | akurasi bila salinan dihitung satu suara")\ndef mayor(cols):\n    s = np.where(np.isnan(cols), 0.0, 2 * cols - 1).sum(axis=0)\n    ok = s != 0\n    return float(((s[ok] > 0).astype(int) == y[ok]).mean())\nfor k in [0, 1, 2, 3, 4, 6]:\n    semua = np.array(dasar + [lemah] * k)\n    dedup = np.array(dasar + ([lemah] if k else []))\n    print(k, round(mayor(semua), 3), round(mayor(dedup), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat_lf(r, y, cov, acc):\n    n = len(y)\n    ada = r.random(n) < cov\n    benar = r.random(n) < acc\n    out = np.where(benar, y, 1 - y).astype(float)\n    out[~ada] = np.nan\n    return out\n\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(33)\nd = 40\nw0 = r.normal(0, 1, d)\ndef data(n):\n    X = r.normal(0, 1, (n, d))\n    p = 1 / (1 + np.exp(-(X @ w0) * 1.2))\n    y = (r.random(n) < p).astype(int)\n    return X, y\nXp, yp = data(20000)\nXt, yt = data(20000)\nspec = [(0.6, 0.85), (0.4, 0.75), (0.5, 0.65), (0.3, 0.9), (0.7, 0.6), (0.45, 0.8)]\nL = np.array([buat_lf(r, yp, c, a) for c, a in spec]).T\nw = np.array([math.log(a / (1 - a)) for c, a in spec])\nsc = np.where(np.isnan(L), 0.0, (2 * L - 1) * w).sum(axis=1)\nok = sc != 0\nyw = (sc > 0).astype(int)\nprint("dua puluh ribu butir tak berlabel, label lemah dari enam fungsi, model akhir regresi logistik pada empat puluh fitur")\nprint("label lemah: butir berlabel", round(float(ok.mean()), 3), "akurasi label lemah terhadap label sebenarnya", round(float((yw[ok] == yp[ok]).mean()), 3))\nprint("sumber pelatihan | akurasi pada data uji")\nfor g in [100, 300, 1000, 5000]:\n    m = LogisticRegression(max_iter=500).fit(Xp[:g], yp[:g])\n    print("label emas", g, round(float(m.score(Xt, yt)), 3))\nm = LogisticRegression(max_iter=500).fit(Xp[ok], yw[ok])\nprint("label lemah saja", round(float(m.score(Xt, yt)), 3))\nm = LogisticRegression(max_iter=500).fit(Xp, yp)\nprint("semua label emas dua puluh ribu", round(float(m.score(Xt, yt)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat_lf(r, y, cov, acc):\n    n = len(y)\n    ada = r.random(n) < cov\n    benar = r.random(n) < acc\n    out = np.where(benar, y, 1 - y).astype(float)\n    out[~ada] = np.nan\n    return out\n\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(34)\nd = 10\nw0 = r.normal(0, 1, d)\ndef data(n):\n    X = r.normal(0, 1, (n, d))\n    p = 1 / (1 + np.exp(-(X @ w0) * 1.2))\n    return X, (r.random(n) < p).astype(int)\nXp, yp = data(20000)\nXt, yt = data(20000)\nspec = [(0.6, 0.85), (0.4, 0.75), (0.5, 0.65), (0.3, 0.9), (0.7, 0.6), (0.45, 0.8)]\ndef lemah(y):\n    L = np.array([buat_lf(r, y, c, a) for c, a in spec]).T\n    w = np.array([math.log(a / (1 - a)) for c, a in spec])\n    sc = np.where(np.isnan(L), 0.0, (2 * L - 1) * w).sum(axis=1)\n    return sc != 0, (sc > 0).astype(int)\nokp, ywp = lemah(yp)\nm = LogisticRegression(max_iter=500).fit(Xp[okp], ywp[okp])\npred = m.predict(Xt)\nokt, ywt = lemah(yt)\nprint("model dilatih pada label lemah, dievaluasi dengan tiga cara")\nprint("akurasi terhadap label sebenarnya", round(float((pred == yt).mean()), 3))\nprint("akurasi terhadap label lemah data uji", round(float((pred[okt] == ywt[okt]).mean()), 3))\nprint("galat taksiran akurasi dari set emas kecil, rata rata mutlak dari dua ratus ulangan")\nfor g in [50, 100, 300, 1000]:\n    gal = []\n    for _ in range(200):\n        i = r.choice(len(yt), g, replace=False)\n        gal.append(abs(float((pred[i] == yt[i]).mean()) - float((pred == yt).mean())))\n    print(g, round(float(np.mean(gal)), 4))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\ndef jalan(seed, ambang, putaran):\n    r = np.random.default_rng(seed)\n    d = 10\n    w0 = np.random.default_rng(99).normal(0, 1, d)\n    mu = w0 / np.linalg.norm(w0) * 1.6\n    def mk(n):\n        y = (r.random(n) < 0.5).astype(int)\n        X = r.normal(0, 1, (n, d)) + (2 * y[:, None] - 1) * mu / 2\n        return X, y\n    Xl, yl = mk(24)\n    Xu, yu = mk(5000)\n    Xt, yt = mk(20000)\n    X, y = Xl.copy(), yl.copy()\n    pool = np.arange(len(Xu))\n    hist = []\n    for _ in range(putaran):\n        m = LogisticRegression(max_iter=500).fit(X, y)\n        if len(pool) == 0:\n            break\n        p = m.predict_proba(Xu[pool])[:, 1]\n        yakin = np.maximum(p, 1 - p) >= ambang\n        pilih = pool[yakin]\n        pl = (p[yakin] >= 0.5).astype(int)\n        hist.append((len(pilih), float((pl == yu[pilih]).mean()) if len(pilih) else float("nan")))\n        X = np.vstack([X, Xu[pilih]])\n        y = np.concatenate([y, pl])\n        pool = pool[~yakin]\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    return float(m.score(Xt, yt)), hist\nprint("dua puluh empat label emas, lima ribu butir tanpa label, dua gumpalan dalam sepuluh dimensi, regresi logistik, rata rata delapan ulangan")\nres = {}\nfor amb in [0.6, 0.8, 0.9, 0.99]:\n    a1 = [jalan(s, amb, 1) for s in range(8)]\n    a5 = [jalan(s, amb, 5) for s in range(8)]\n    res[amb] = (a1, a5)\nb = [jalan(s, 2.0, 1)[0] for s in range(8)]\nprint("hanya label emas", round(float(np.mean(b)), 3))\nprint("ambang | akurasi satu putaran | akurasi lima putaran | butir ditambahkan putaran pertama | akurasi pseudo label putaran pertama")\nfor amb, (a1, a5) in res.items():\n    h = [x[1][0] for x in a1]\n    print(amb, round(float(np.mean([x[0] for x in a1])), 3), round(float(np.mean([x[0] for x in a5])), 3), round(float(np.mean([x[0] for x in h])), 1), round(float(np.nanmean([x[1] for x in h])), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_moons\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.semi_supervised import LabelSpreading\nprint("dua bulan sabit, tiga ribu titik, rata rata dua puluh ulangan, akurasi pada seluruh titik")\nprint("label | regresi logistik | tetangga terdekat | penyebaran label")\nfor nl in [4, 10, 20, 50]:\n    a = []\n    for s in range(20):\n        r = np.random.default_rng(s)\n        X, y = make_moons(3000, noise=0.1, random_state=s)\n        idx = np.concatenate([r.choice(np.flatnonzero(y == c), nl // 2, replace=False) for c in (0, 1)])\n        yl = np.full(len(y), -1)\n        yl[idx] = y[idx]\n        lr = LogisticRegression().fit(X[idx], y[idx]).score(X, y)\n        kn = KNeighborsClassifier(1).fit(X[idx], y[idx]).score(X, y)\n        ls = LabelSpreading(kernel="knn", n_neighbors=10).fit(X, yl)\n        a.append((lr, kn, float((ls.transduction_ == y).mean())))\n    print(nl, *[round(float(v), 3) for v in np.mean(a, axis=0)])\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_blobs\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.semi_supervised import LabelSpreading\nprint("dua gumpalan tiga ribu titik, jarak pusat diubah, dua puluh label, rata rata dua puluh ulangan")\nprint("jarak pusat | regresi logistik | penyebaran label")\nfor sep in [1.0, 2.0, 4.0]:\n    a = []\n    for s in range(20):\n        r = np.random.default_rng(s)\n        X, y = make_blobs(3000, centers=[[0, 0], [sep, 0]], cluster_std=1.0, random_state=s)\n        idx = np.concatenate([r.choice(np.flatnonzero(y == c), 10, replace=False) for c in (0, 1)])\n        yl = np.full(len(y), -1)\n        yl[idx] = y[idx]\n        lr = LogisticRegression().fit(X[idx], y[idx]).score(X, y)\n        ls = LabelSpreading(kernel="knn", n_neighbors=10).fit(X, yl)\n        a.append((lr, float((ls.transduction_ == y).mean())))\n    print(sep, *[round(float(v), 3) for v in np.mean(a, axis=0)])\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(44)\nd = 20\nw0 = r.normal(0, 1, d)\ndef mk(n, t=1.5):\n    X = r.normal(0, 1, (n, d))\n    p = 1 / (1 + np.exp(-(X @ w0) * t / 2))\n    return X, (r.random(n) < p).astype(int)\nXl, yl = mk(60)\nXt, yt = mk(30000)\nm = LogisticRegression(max_iter=1000, C=100).fit(Xl, yl)\np = m.predict_proba(Xt)[:, 1]\nconf = np.maximum(p, 1 - p)\nbenar = ((p >= 0.5).astype(int) == yt)\nprint("enam puluh label, dua puluh fitur, regresi logistik hampir tanpa regularisasi, tiga puluh ribu butir uji")\nprint("rentang keyakinan | porsi butir | akurasi sebenarnya")\nfor lo, hi in [(0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 0.99), (0.99, 1.01)]:\n    mk_ = (conf >= lo) & (conf < hi)\n    print(lo, hi, round(float(mk_.mean()), 3), round(float(benar[mk_].mean()), 3) if mk_.any() else None)\nprint("akurasi keseluruhan", round(float(benar.mean()), 3), "keyakinan rata rata", round(float(conf.mean()), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.decomposition import PCA\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(51)\nk, d = 5, 60\nA = r.normal(0, 1, (k, d))\nv = r.normal(0, 1, k)\ndef mk(n):\n    z = r.normal(0, 1, (n, k))\n    X = z @ A + r.normal(0, 1.5, (n, d))\n    y = (z @ v + r.normal(0, 0.5, n) > 0).astype(int)\n    return X, y\nXu, _ = mk(20000)\nXt, yt = mk(20000)\npca = PCA(n_components=k).fit(Xu)\nprint("pra latih tanpa label: PCA lima komponen dari dua puluh ribu butir tanpa label, lalu regresi logistik pada label target, rata rata dua puluh ulangan")\nprint("label target | fitur mentah enam puluh | fitur hasil pra latih")\nfor n in [20, 50, 100, 500, 2000]:\n    a = []\n    for s in range(20):\n        X, y = mk(n)\n        if len(set(y)) < 2:\n            continue\n        m1 = LogisticRegression(max_iter=1000).fit(X, y).score(Xt, yt)\n        m2 = LogisticRegression(max_iter=1000).fit(pca.transform(X), y).score(pca.transform(Xt), yt)\n        a.append((m1, m2))\n    print(n, *[round(float(x), 3) for x in np.mean(a, axis=0)])\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.decomposition import PCA\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(52)\nk, d = 5, 60\nA = r.normal(0, 1, (k, d))\nB = r.normal(0, 1, (k, d))\nv = r.normal(0, 1, k)\ndef mk(n, M):\n    z = r.normal(0, 1, (n, k))\n    X = z @ M + r.normal(0, 1.5, (n, d))\n    y = (z @ v + r.normal(0, 0.5, n) > 0).astype(int)\n    return X, y\nXs, _ = mk(20000, B)\nXa, _ = mk(20000, A)\nXt, yt = mk(20000, A)\npb = PCA(n_components=k).fit(Xs)\npa = PCA(n_components=k).fit(Xa)\nprint("label target seratus, rata rata dua puluh ulangan, sumber pra latih berbeda")\nprint("sumber pra latih | akurasi")\na = []\nfor s in range(20):\n    X, y = mk(100, A)\n    a.append((LogisticRegression(max_iter=1000).fit(X, y).score(Xt, yt),\n              LogisticRegression(max_iter=1000).fit(pa.transform(X), y).score(pa.transform(Xt), yt),\n              LogisticRegression(max_iter=1000).fit(pb.transform(X), y).score(pb.transform(Xt), yt)))\nm = np.mean(a, axis=0)\nprint("tanpa pra latih", round(float(m[0]), 3))\nprint("pra latih dari domain yang sama", round(float(m[1]), 3))\nprint("pra latih dari domain yang berbeda", round(float(m[2]), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.decomposition import PCA\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(53)\nk, d = 5, 60\nA = r.normal(0, 1, (k, d))\nv = r.normal(0, 1, k)\ndef mk(n):\n    z = r.normal(0, 1, (n, k))\n    X = z @ A + r.normal(0, 1.5, (n, d))\n    y = (z @ v + r.normal(0, 0.5, n) > 0).astype(int)\n    return X, y\nXu, _ = mk(20000)\nXt, yt = mk(20000)\npca = PCA(n_components=k).fit(Xu)\nbud = [20, 50, 100, 200, 500, 1000, 2000, 5000]\nra, rb = [], []\nfor n in bud:\n    a = []\n    for s in range(15):\n        X, y = mk(n)\n        a.append((LogisticRegression(max_iter=1000).fit(X, y).score(Xt, yt), LogisticRegression(max_iter=1000).fit(pca.transform(X), y).score(pca.transform(Xt), yt)))\n    m = np.mean(a, axis=0)\n    ra.append(float(m[0]))\n    rb.append(float(m[1]))\nprint("label | fitur mentah | fitur pra latih")\nfor n, x, y_ in zip(bud, ra, rb):\n    print(n, round(x, 3), round(y_, 3))\nfor tgt in [0.85, 0.9]:\n    f = lambda c: next((n for n, a in zip(bud, c) if a >= tgt), None)\n    print("label minimal untuk akurasi", tgt, "mentah", f(ra), "pra latih", f(rb))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\ndef buat_lf(r, y, cov, acc):\n    n = len(y)\n    ada = r.random(n) < cov\n    benar = r.random(n) < acc\n    out = np.where(benar, y, 1 - y).astype(float)\n    out[~ada] = np.nan\n    return out\n\nr = np.random.default_rng(54)\nn = 3000\nspec = [(0.6, 0.85), (0.4, 0.75), (0.5, 0.7), (0.5, 0.8)]\nprint("dua belas bulan, tiga ribu butir per bulan, empat fungsi pelabelan, fungsi ketiga rusak mulai bulan ketujuh (akurasi turun ke setengah dan cakupan naik)")\nprint("bulan | cakupan tiap fungsi | kesepakatan fungsi ketiga dengan yang lain | kesepakatan dasar | ditandai")\ndasar = []\nfor b in range(12):\n    y = (r.random(n) < 0.5).astype(int)\n    L = []\n    for i, (c, a) in enumerate(spec):\n        if i == 2 and b >= 6:\n            c, a = 0.8, 0.5\n        L.append(buat_lf(r, y, c, a))\n    L = np.array(L).T\n    cov = np.round((~np.isnan(L)).mean(axis=0), 2).tolist()\n    ag = []\n    for j in (0, 1, 3):\n        m = ~np.isnan(L[:, 2]) & ~np.isnan(L[:, j])\n        ag.append(float((L[m, 2] == L[m, j]).mean()))\n    a3 = float(np.mean(ag))\n    if b < 3:\n        dasar.append(a3)\n    ref = float(np.mean(dasar))\n    print(b + 1, cov, round(a3, 3), round(ref, 3), ref - a3 > 0.05)\n'

A1 = """
def cakupan(suara):
    if not suara:
        return None
    return round(sum(1 for s in suara if any(v is not None for v in s)) / len(suara), 3)
"""
A2 = """
def konflik(suara):
    if not suara:
        return None
    n = sum(1 for s in suara if len({v for v in s if v is not None}) > 1)
    return round(n / len(suara), 3)
"""
A3 = """
def suara_lf(suara):
    hasil = []
    for s in suara:
        hit = {}
        for v in s:
            if v is not None:
                hit[v] = hit.get(v, 0) + 1
        if not hit:
            hasil.append(None)
            continue
        puncak = max(hit.values())
        pemenang = [k for k, c in hit.items() if c == puncak]
        hasil.append(pemenang[0] if len(pemenang) == 1 else None)
    return hasil
"""
A4 = """
def akurasi_lf(pred, emas):
    pasang = [(p, g) for p, g in zip(pred, emas) if p is not None]
    if not pasang:
        return None
    return round(sum(1 for p, g in pasang if p == g) / len(pasang), 3)
"""
B1 = """
def pseudo_label(prob, ambang):
    out = []
    for i, p in enumerate(prob):
        if max(p, 1 - p) >= ambang:
            out.append((i, int(p >= 0.5)))
    return out
"""
B2 = """
def akurasi_pseudo(prob, benar, ambang):
    pilih = [(int(p >= 0.5), b) for p, b in zip(prob, benar) if max(p, 1 - p) >= ambang]
    if not pilih:
        return None
    return round(sum(1 for a, b in pilih if a == b) / len(pilih), 3)
"""
B3 = """
def bobot_lf(akurasi):
    import math
    a = min(max(akurasi, 0.01), 0.99)
    return round(math.log(a / (1 - a)), 3)
"""
B4 = """
def taksir_akurasi_lf(eij, eik, ejk):
    import math
    if ejk <= 0 or eij * eik < 0:
        return None
    return round((1 + math.sqrt(eij * eik / ejk)) / 2, 3)
"""
C1 = """
def anggaran_minimal(anggaran, akurasi, target):
    for b, a in zip(anggaran, akurasi):
        if a >= target:
            return b
    return None
"""
C2 = """
def bulan_turun(cakupan, dasar, toleransi):
    return [i for i, c in enumerate(cakupan) if dasar - c > toleransi]
"""
C3 = """
def tingkat_setuju(a, b):
    pasang = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    if not pasang:
        return None
    return round(sum(1 for x, y in pasang if x == y) / len(pasang), 3)
"""
C4 = """
def pilih_ambang(prob, benar, kandidat, target):
    for t in sorted(kandidat):
        pilih = [(int(p >= 0.5), b) for p, b in zip(prob, benar) if max(p, 1 - p) >= t]
        if pilih and sum(1 for a, b in pilih if a == b) / len(pilih) >= target:
            return t
    return None
"""

l1 = lesson(
    "H3-03-1",
    "Pengawasan lemah: fungsi pelabelan, cakupan, konflik, dan bobot",
    35,
    [
        "Menghitung cakupan dan konflik dari beberapa fungsi pelabelan",
        "Menaksir akurasi fungsi pelabelan tanpa label emas",
        "Menunjukkan bahaya fungsi yang saling menyalin",
        "Membandingkan model yang dilatih pada label lemah dengan label emas"
    ],
    [
        tb("Label murah dari aturan", "Pengawasan lemah memberi label lewat aturan yang ditulis manusia, bukan lewat penilai per butir. Aturan itu disebut fungsi pelabelan: kata kunci, pola teks, hasil model lain, atau basis data eksternal. Tiap fungsi memberi label pada sebagian butir dan menolak menjawab pada butir lain. Hasilnya banyak label dengan cepat, tetapi tiap fungsi bisa salah dan bisa saling bertentangan."),
        tb("Tiga ukuran dasar", "Tiap fungsi dinilai dengan tiga hal. Cakupan adalah proporsi butir yang dijawab. Akurasi adalah proporsi jawaban benar pada butir yang dijawab. Konflik adalah proporsi butir yang mendapat jawaban berbeda dari dua fungsi atau lebih. Fungsi dengan cakupan tinggi tetapi akurasi rendah bisa merusak, sedangkan fungsi dengan akurasi tinggi tetapi cakupan kecil hanya membantu sedikit butir."),
        CC(X1, "Kode membuat tiga puluh ribu butir dengan kelas seimbang dan enam fungsi pelabelan independen dengan cakupan dan akurasi berbeda. Akurasi tiap fungsi ditaksir tanpa label emas dari kecocokan antar tiga fungsi, lalu suara mayoritas dibandingkan dengan suara berbobot log odds.", "fungsi_pelabelan.py"),
        tb("Membaca cakupan dan konflik", "Cakupan tiap fungsi sekitar nol koma enam, nol koma empat, nol koma lima, nol koma tiga, nol koma tujuh, dan nol koma empat lima. Gabungan keenamnya menjangkau sekitar nol koma sembilan delapan enam butir, tetapi sekitar nol koma lima satu sembilan butir menerima jawaban yang bertentangan. Konflik sebesar itu normal, dan karena itu kita memerlukan cara menggabungkan suara."),
        tb("Menaksir akurasi tanpa label emas", "Bila fungsi independen dan kelasnya seimbang, kecocokan dua fungsi bergantung pada akurasi keduanya. Dari tiga fungsi, kita dapat memecahkan akurasi masing masing. Pada contoh, akurasi sebenarnya sekitar nol koma delapan lima satu, nol koma tujuh lima dua, nol koma enam lima empat, nol koma delapan sembilan enam, nol koma lima sembilan delapan, dan nol koma delapan, sedangkan taksirannya sekitar nol koma delapan lima empat, nol koma tujuh empat sembilan, nol koma enam lima satu, nol koma delapan tujuh enam, nol koma enam nol empat, dan nol koma delapan nol lima."),
        tb("Syarat taksiran", "Taksiran ini hanya dapat dipercaya bila fungsi benar benar independen. Dua fungsi yang membaca kata kunci yang sama akan tampak saling setuju, dan taksiran akan melambungkan akurasinya. Pada contoh syarat itu terpenuhi karena datanya simulasi."),
        tb("Mayoritas atau berbobot", "Suara mayoritas biasa mengabaikan butir yang seri, sehingga hanya sekitar nol koma delapan tiga delapan butir berlabel dengan akurasi sekitar nol koma delapan enam dua. Suara berbobot menggunakan bobot log odds dari akurasi taksiran dan memberi label pada sekitar nol koma sembilan delapan enam butir dengan akurasi sekitar nol koma delapan empat sembilan. Angka itu tidak sebanding karena butirnya berbeda, jadi bandingkan pada butir yang sama: mayoritas sekitar nol koma delapan enam dua dan berbobot sekitar nol koma delapan tujuh dua."),
        tb("Fungsi yang saling menyalin", "Bahaya terbesar adalah fungsi yang berkorelasi. Bila satu aturan lemah ditulis dalam beberapa variasi yang membaca sinyal sama, suara mayoritas menghitungnya berkali kali."),
        CC(X2, "Kode memakai tiga fungsi independen berakurasi nol koma tujuh lima, lalu menambahkan nol sampai enam salinan satu fungsi lemah berakurasi nol koma enam. Akurasi suara mayoritas dibandingkan dengan hasil bila salinan itu dihitung sebagai satu suara.", "salinan_fungsi.py"),
        tb("Membaca salinan", "Tanpa salinan akurasi sekitar nol koma delapan empat lima. Dengan satu fungsi lemah tambahan, sekitar nol koma delapan empat satu. Dengan dua salinan turun ke sekitar nol koma tujuh enam, dengan tiga ke sekitar nol koma enam delapan tujuh, dan dengan empat atau enam ke sekitar nol koma enam tiga sembilan. Bila salinan dihitung satu suara, akurasi tetap sekitar nol koma delapan empat satu."),
        tb("Pelajaran dari salinan", "Menambah fungsi tidak selalu memperbaiki label. Tiap fungsi baru perlu dicek kecocokannya dengan fungsi lain. Dua fungsi yang hampir selalu cocok mungkin satu sinyal yang sama, dan sebaiknya digabung atau dibobot ulang."),
        CC(X3, "Kode membuat dua puluh ribu butir tak berlabel dengan empat puluh fitur, memberi label lemah dengan enam fungsi berbobot, lalu melatih regresi logistik pada label lemah. Hasilnya dibandingkan dengan model yang dilatih pada sejumlah label emas.", "label_lemah_model.py"),
        tb("Membaca model akhir", "Label lemah mencakup sekitar nol koma sembilan delapan lima butir dengan akurasi sekitar nol koma delapan lima empat terhadap label sebenarnya. Model yang dilatih padanya mencapai sekitar nol koma sembilan dua empat pada data uji. Model dari seratus label emas hanya sekitar nol koma delapan nol empat, tiga ratus sekitar nol koma delapan tujuh lima, seribu sekitar nol koma sembilan satu delapan, dan lima ribu sekitar nol koma sembilan dua dua. Semua label emas dua puluh ribu menghasilkan sekitar nol koma sembilan dua enam."),
        tb("Mengapa model bisa melampaui labelnya", "Model akhir melihat fitur yang tidak dipakai fungsi pelabelan, dan noise label yang acak cenderung saling meniadakan bila datanya banyak. Karena itu model sering lebih baik daripada label lemah yang melatihnya. Syaratnya noise tidak sistematis, dan pada contoh ini noise itu acak."),
        CC(X4, "Kode mengevaluasi model berlabel lemah dengan tiga cara: terhadap label sebenarnya, terhadap label lemah data uji, dan lewat set emas kecil yang diambil acak dua ratus kali.", "evaluasi_lemah.py"),
        tb("Membaca evaluasi", "Akurasi sebenarnya sekitar nol koma delapan enam empat, tetapi terhadap label lemah data uji hanya sekitar nol koma tujuh lima lima. Mengevaluasi dengan label lemah menghasilkan angka yang menyesatkan karena noise labelnya ikut dihitung sebagai kesalahan model. Set emas kecil memberi taksiran yang jujur: galat rata rata sekitar nol koma nol tiga enam pada lima puluh label, nol koma nol dua tujuh pada seratus, nol koma nol satu lima pada tiga ratus, dan nol koma nol nol delapan pada seribu."),
        tb("Aturan praktis", "Latih pada label lemah yang banyak, tetapi evaluasi pada set emas kecil yang dilabeli ahli dan tidak pernah dipakai untuk menulis fungsi. Memakai set evaluasi untuk menulis atau menyetel fungsi membuat evaluasi bocor."),
        tb("Menulis fungsi yang baik", "Fungsi yang baik sempit tetapi tepat. Aturan yang menjawab sedikit butir dengan akurasi tinggi lebih berguna daripada aturan yang menjawab semua butir sekadarnya. Tulis fungsi dari contoh nyata, ukur cakupan dan akurasinya pada sampel kecil beremas, lalu catat butir yang salah agar fungsi berikutnya menutup celahnya."),
        tb("Peran abstain", "Hak untuk tidak menjawab adalah inti pengawasan lemah. Fungsi yang dipaksa menjawab semua butir akan menebak pada butir sulit, dan tebakan itu menjadi noise. Dengan abstain, fungsi hanya bicara bila yakin, dan butir yang tidak dijawab siapa pun tetap tak berlabel dan dapat dikirim ke penilai manusia."),
        tb("Butir yang tak tercakup", "Pada contoh, sekitar satu setengah persen butir tidak dijawab fungsi mana pun. Pada data nyata angka itu sering jauh lebih besar. Butir yang tak tercakup bukan sampel acak: biasanya butir yang aneh atau sulit. Karena itu model yang hanya dilatih pada butir tercakup perlu diuji khusus pada butir yang tak tercakup."),
        tb("Batas contoh", "Contoh ini terbatas. Semua fungsi independen dan acak, noise bukan sistematis, kelas seimbang, dan hubungan fitur dengan kelas linear. Pada data nyata fungsi sering berkorelasi dan salah dengan pola yang sama."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menambah fungsi yang membaca sinyal sama; mengevaluasi dengan label lemah; menyetel fungsi menggunakan set evaluasi; dan menganggap cakupan tinggi berarti label bagus."),
        tb("Ringkasan pelajaran", "Nilai tiap fungsi dengan cakupan, akurasi, dan konflik. Taksir akurasi tanpa label emas hanya bila fungsi independen. Hindari fungsi salinan. Latih pada label lemah, evaluasi pada set emas kecil."),
        E("H3-03-1-ex1", "mudah", "Tulis fungsi `cakupan(suara)` yang menerima daftar butir, tiap butir berupa daftar jawaban fungsi dengan `None` bila abstain. Kembalikan proporsi butir yang dijawab oleh setidaknya satu fungsi, dibulatkan tiga desimal, dan `None` bila daftar kosong.", ST("cakupan", "suara"), PX("""
assert cakupan([[None, 1], [None], [0]]) == 0.667
assert cakupan([]) is None
assert cakupan([[None]]) == 0.0
assert cakupan([[1]]) == 1.0
"""), "Hitung butir yang memiliki setidaknya satu jawaban bukan None.", X(A1)),
        E("H3-03-1-ex2", "sedang", "Tulis fungsi `konflik(suara)` yang mengembalikan proporsi butir yang mendapat dua label berbeda atau lebih dari fungsi yang menjawab, dibulatkan tiga desimal, dan `None` bila daftar kosong.", ST("konflik", "suara"), PX("""
assert konflik([[1, 0], [1, 1], [None, 1]]) == 0.333
assert konflik([]) is None
assert konflik([[1, 0, None], [0, 1]]) == 1.0
"""), "Pakai himpunan label yang bukan None.", X(A2)),
        E("H3-03-1-ex3", "sedang", "Tulis fungsi `suara_lf(suara)` yang mengembalikan satu label per butir menurut suara terbanyak dari jawaban bukan `None`. Bila tidak ada jawaban atau ada seri, kembalikan `None` untuk butir itu.", ST("suara_lf", "suara"), PX("""
assert suara_lf([[1, 1, 0], [None], [1, 0], [None, 0]]) == [1, None, None, 0]
assert suara_lf([]) == []
assert suara_lf([[2, 2, 1, 1, 3]]) == [None]
"""), "Hitung tiap label lalu periksa apakah puncaknya tunggal.", X(A3)),
        E("H3-03-1-ex4", "menantang", "Tulis fungsi `akurasi_lf(pred, emas)` yang mengembalikan akurasi hanya pada posisi tempat `pred` bukan `None`, dibulatkan tiga desimal, dan `None` bila tidak ada jawaban.", ST("akurasi_lf", "pred, emas"), PX("""
assert akurasi_lf([1, None, 0], [1, 1, 1]) == 0.5
assert akurasi_lf([None], [1]) is None
assert akurasi_lf([1, 1], [1, 1]) == 1.0
"""), "Saring pasangan yang jawabannya bukan None.", X(A4)),
    ],
    [
        M("Menambah banyak fungsi yang membaca sinyal sama.", "Periksa kecocokan antar fungsi dan gabungkan fungsi yang berlebihan."),
        M("Mengevaluasi model dengan label lemah.", "Sisihkan set emas kecil yang dilabeli ahli."),
        M("Menyetel fungsi dengan set evaluasi.", "Pisahkan set pengembangan fungsi dari set evaluasi."),
    ],
    [
        Q("Apa yang dimaksud cakupan sebuah fungsi pelabelan?", ["Proporsi butir yang dijawab", "Proporsi jawaban benar", "Jumlah kelas", "Jumlah fitur"], 0, "Fungsi dapat abstain, dan cakupan menghitung butir yang tidak diabstain.", hint="Abstain."),
        Q("Mengapa menambah salinan fungsi lemah menurunkan akurasi mayoritas?", ["Suara yang sama dihitung berkali kali", "Fungsi menjadi independen", "Cakupan turun", "Label berubah"], 0, "Akurasi turun dari sekitar nol koma delapan empat ke sekitar nol koma enam empat.", hint="Hitung ganda."),
        Q("Apa risiko mengevaluasi model dengan label lemah?", ["Noise label dihitung sebagai kesalahan model", "Model menjadi lebih cepat", "Fitur hilang", "Tidak ada risiko"], 0, "Akurasi terhadap label lemah sekitar nol koma tujuh lima lima sedangkan yang sebenarnya sekitar nol koma delapan enam empat.", hint="Dua angka."),
        Q("Pada contoh, label lemah setara dengan berapa label emas?", ["Sekitar lima ribu atau lebih", "Sekitar seratus", "Sekitar tiga ratus", "Nol"], 0, "Model label lemah sekitar nol koma sembilan dua empat setara dengan lima ribu label emas, sekitar nol koma sembilan dua dua.", hint="Bandingkan akurasi."),
        Q("Kapan taksiran akurasi fungsi tanpa label emas dapat dipercaya?", ["Bila fungsi independen", "Bila cakupan tinggi", "Bila fungsi sedikit", "Selalu"], 0, "Taksiran memakai kecocokan antar fungsi, sehingga korelasi merusaknya.", hint="Independen."),
    ],
    [
        "Fungsi pelabelan dinilai dari cakupan, akurasi, dan konflik.",
        "Akurasi fungsi dapat ditaksir tanpa label emas bila fungsinya independen.",
        "Salinan fungsi menghitung suara yang sama berkali kali.",
        "Latih pada label lemah tetapi evaluasi pada set emas kecil.",
    ],
    [],
)

l2 = lesson(
    "H3-03-2",
    "Semi-supervised: pseudo label, penyebaran label, dan keyakinan model",
    35,
    [
        "Menjalankan self-training dan mengukur akurasi pseudo label per ambang",
        "Membandingkan penyebaran label dengan model terawasi pada data melengkung",
        "Menunjukkan bahwa asumsi gugus bisa gagal",
        "Memeriksa bahwa keyakinan model tidak sama dengan akurasi"
    ],
    [
        tb("Memanfaatkan butir tak berlabel", "Pada banyak masalah butir tak berlabel jauh lebih banyak daripada yang berlabel. Pendekatan semi-supervised mencoba memakai butir itu. Dua ide umum: self-training, yaitu model memberi label pada butir yang diyakininya lalu belajar dari label itu, dan penyebaran label, yaitu label merambat dari butir berlabel ke tetangganya lewat graf kemiripan."),
        tb("Self-training", "Langkahnya sederhana. Latih model pada label emas, prediksi butir tak berlabel, ambil prediksi yang keyakinannya melewati ambang sebagai pseudo label, tambahkan ke data latih, lalu latih ulang. Ambang tinggi menghasilkan pseudo label yang akurat tetapi sedikit, ambang rendah menghasilkan banyak tetapi lebih salah."),
        CC(Y1, "Kode membuat dua gumpalan dalam sepuluh dimensi dengan dua puluh empat label emas dan lima ribu butir tak berlabel. Untuk empat ambang, kode menjalankan self-training satu putaran dan lima putaran dengan regresi logistik, lalu mencatat akurasi uji, jumlah butir yang ditambahkan, dan akurasi pseudo label putaran pertama.", "self_training.py"),
        tb("Membaca self-training", "Model dari label emas saja mencapai sekitar nol koma tujuh nol empat. Dengan ambang nol koma enam, sekitar empat ribu dua ratus butir ditambahkan dengan akurasi pseudo label sekitar nol koma tujuh tiga enam. Dengan ambang nol koma sembilan, sekitar seribu lima ratus delapan puluh butir dengan akurasi sekitar nol koma delapan lima lima. Dengan ambang nol koma sembilan sembilan, hanya sekitar dua ratus sebelas butir dengan akurasi sekitar nol koma sembilan tiga empat."),
        tb("Hasil yang tidak menggembirakan", "Meski pseudo label cukup akurat, akurasi uji hampir tidak bergerak: sekitar nol koma tujuh nol dua sampai nol koma tujuh nol sembilan pada semua ambang, dan lima putaran tidak mengubahnya. Alasannya, model hanya diberi label yang sudah sesuai dengan batas keputusannya sendiri, sehingga ia tidak belajar hal baru. Self-training paling berguna bila model dan data memiliki sudut pandang berbeda, dan pada contoh ini tidak."),
        tb("Keyakinan bukan akurasi", "Self-training bergantung pada keyakinan model, padahal keyakinan model kecil sering terlalu percaya diri."),
        CC(Y4, "Kode melatih regresi logistik hampir tanpa regularisasi dari enam puluh label pada dua puluh fitur, lalu mengelompokkan tiga puluh ribu butir uji menurut keyakinan prediksi dan mengukur akurasi sebenarnya tiap kelompok.", "keyakinan_model.py"),
        tb("Membaca keyakinan", "Sekitar lima puluh sembilan persen butir memiliki keyakinan di atas nol koma sembilan sembilan, tetapi akurasi sebenarnya pada kelompok itu hanya sekitar nol koma tujuh sembilan satu. Pada kelompok nol koma sembilan sampai nol koma sembilan sembilan, sekitar dua puluh satu persen butir, akurasinya sekitar nol koma enam dua tiga. Akurasi keseluruhan sekitar nol koma tujuh nol tiga, sedangkan keyakinan rata rata sekitar nol koma sembilan tiga tujuh."),
        tb("Akibat bagi pseudo label", "Bila ambang nol koma sembilan sembilan dianggap menjamin pseudo label akurat, kita keliru: pada contoh ini sekitar dua puluh satu persen prediksi dari kelompok paling yakin salah. Pseudo label salah ikut dilatih dan model makin yakin pada kesalahannya. Karena itu, ambang harus dipilih dengan mengukur akurasi pseudo label pada set emas kecil, bukan dari keyakinan model."),
        tb("Penyebaran label", "Pendekatan lain membangun graf kemiripan antar butir dan menyebarkan label dari butir berlabel ke tetangganya. Ia bergantung pada asumsi gugus: butir yang berdekatan cenderung berlabel sama dan batas kelas melewati daerah yang jarang."),
        CC(Y2, "Kode memakai dua bulan sabit dengan tiga ribu titik dan empat sampai lima puluh label. Regresi logistik, tetangga terdekat, dan penyebaran label dibandingkan pada seluruh titik, rata rata dua puluh ulangan.", "bulan_sabit.py"),
        tb("Membaca bulan sabit", "Dengan empat label, regresi logistik sekitar nol koma tujuh lima dua, tetangga terdekat sekitar nol koma tujuh lima delapan, dan penyebaran label hanya sekitar nol koma lima tujuh empat. Dengan sepuluh label, nol koma delapan dua sembilan, nol koma sembilan empat satu, dan nol koma enam enam satu. Dengan dua puluh label, nol koma delapan empat satu, nol koma sembilan delapan satu, dan nol koma delapan tiga empat. Dengan lima puluh label, nol koma delapan lima delapan, nol koma sembilan sembilan lima, dan nol koma sembilan lima enam."),
        tb("Kesimpulan jujur", "Pada contoh ini penyebaran label hanya mengalahkan regresi logistik pada lima puluh label, dan tetangga terdekat terawasi menang di semua anggaran. Regresi logistik gagal karena batasnya garis lurus, bukan karena kurang label. Pelajarannya: coba baseline terawasi yang fleksibel sebelum menyimpulkan bahwa butir tak berlabel diperlukan."),
        CC(Y3, "Kode membuat dua gumpalan Gauss dengan jarak pusat satu, dua, dan empat, dengan dua puluh label, lalu membandingkan regresi logistik dengan penyebaran label.", "gumpalan_tumpang.py"),
        tb("Membaca gumpalan", "Pada jarak pusat satu, regresi logistik sekitar nol koma enam lima tujuh dan penyebaran label sekitar nol koma lima tujuh tiga. Pada jarak dua, sekitar nol koma delapan dua tujuh dan nol koma enam sembilan tujuh. Pada jarak empat, sekitar nol koma sembilan tujuh dua dan nol koma delapan tiga. Penyebaran label kalah di semua jarak karena gumpalan Gauss tumpang tindih di tepinya, sehingga asumsi gugus tidak berlaku."),
        tb("Bobot untuk pseudo label", "Satu ide untuk mengurangi dampak pseudo label yang salah adalah memberinya bobot menurut keandalan kelompok keyakinannya. Bila akurasi suatu kelompok keyakinan ditaksir dari set emas kecil, bobot log odds dari akurasi itu memberi bobot lebih besar pada kelompok yang lebih andal. Ini hanya gagasan, dan manfaatnya tidak diuji di sini."),
        tb("Kapan self-training berguna", "Self-training lebih menjanjikan bila ada dua pandangan yang berbeda atas data yang sama, misalnya teks dan metadata, sehingga label dari satu pandangan mengajari pandangan lain. Ia juga berguna bila model akhir jauh lebih besar atau lebih ekspresif daripada model yang memberi pseudo label. Pada contoh, regresi logistik mengajari dirinya sendiri, dan itu sebabnya hasilnya datar."),
        tb("Memeriksa asumsi gugus", "Sebelum memakai penyebaran label, periksa asumsi gugus secara langsung. Gambar data dalam dua dimensi hasil reduksi, lihat apakah kelas membentuk kelompok terpisah, dan hitung berapa persen tetangga terdekat suatu butir berlabel sama. Bila persentase itu rendah pada butir berlabel, graf kemiripan akan membawa label yang salah ke butir tak berlabel."),
        tb("Membaca ulang hasil", "Hasil pelajaran ini sengaja jujur: pada contoh ini butir tak berlabel hampir tidak membantu. Itu bukan berarti semi-supervised selalu gagal, melainkan bahwa manfaatnya bergantung pada struktur data. Laporkan hasil seperti ini, karena memilih hanya skenario yang menguntungkan metode memberi gambaran yang keliru."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan dua kelas, modelnya regresi logistik atau tetangga terdekat, dan kita hanya mencoba satu kombinasi pengaturan penyebaran label. Hasil bisa berbeda pada data nyata atau model lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menganggap keyakinan tinggi berarti benar; memakai ambang tanpa mengukur akurasi pseudo label; membandingkan metode semi-supervised hanya dengan model yang lemah; dan memakai penyebaran label ketika kelas saling tumpang tindih."),
        tb("Ringkasan pelajaran", "Pseudo label perlu diukur akurasinya pada set emas. Keyakinan model kecil bisa terlalu percaya diri. Penyebaran label menuntut asumsi gugus. Selalu bandingkan dengan baseline terawasi yang kuat."),
        E("H3-03-2-ex1", "mudah", "Tulis fungsi `pseudo_label(prob, ambang)` yang menerima peluang kelas positif dan mengembalikan daftar pasangan `(indeks, label)` untuk butir dengan `max(p, 1 - p) >= ambang`. Label adalah `1` bila `p >= 0.5`, selain itu `0`.", ST("pseudo_label", "prob, ambang"), PX("""
assert pseudo_label([0.95, 0.5, 0.1, 0.7], 0.9) == [(0, 1), (2, 0)]
assert pseudo_label([], 0.9) == []
assert pseudo_label([0.6, 0.4], 0.6) == [(0, 1), (1, 0)]
"""), "Pakai enumerate dan `int(p >= 0.5)`.", X(B1)),
        E("H3-03-2-ex2", "sedang", "Tulis fungsi `akurasi_pseudo(prob, benar, ambang)` yang mengembalikan akurasi pseudo label pada butir yang melewati ambang yang sama, dibulatkan tiga desimal, dan `None` bila tidak ada butir terpilih. `benar` adalah label sebenarnya.", ST("akurasi_pseudo", "prob, benar, ambang"), PX("""
assert akurasi_pseudo([0.95, 0.1, 0.9], [1, 1, 1], 0.9) == 0.667
assert akurasi_pseudo([0.6], [1], 0.9) is None
assert akurasi_pseudo([0.9, 0.2], [1, 0], 0.7) == 1.0
"""), "Bandingkan `int(p >= 0.5)` dengan label sebenarnya.", X(B2)),
        E("H3-03-2-ex3", "sedang", "Tulis fungsi `bobot_lf(akurasi)` yang mengembalikan `log(a / (1 - a))` dibulatkan tiga desimal, dengan `a` dijepit ke rentang nol koma nol satu sampai nol koma sembilan sembilan. Impor `math` di dalam fungsi.", ST("bobot_lf", "akurasi"), PX("""
assert bobot_lf(0.8) == 1.386
assert bobot_lf(0.5) == 0.0
assert bobot_lf(1.0) == 4.595
assert bobot_lf(0.2) == -1.386
"""), "Jepit dengan min dan max.", X(B3)),
        E("H3-03-2-ex4", "menantang", "Tulis fungsi `pilih_ambang(prob, benar, kandidat, target)` yang mengembalikan ambang terkecil dalam `kandidat` yang memilih setidaknya satu butir dengan akurasi pseudo label sekurangnya `target`, atau `None` bila tidak ada.", ST("pilih_ambang", "prob, benar, kandidat, target"), PX("""
assert pilih_ambang([0.6, 0.95, 0.1], [0, 1, 1], [0.9, 0.5], 0.9) is None
assert pilih_ambang([0.6, 0.7], [0, 1], [0.5, 0.65], 0.9) == 0.65
assert pilih_ambang([0.9], [0], [0.5], 0.5) is None
assert pilih_ambang([0.95], [1], [0.9], 0.9) == 0.9
"""), "Urutkan kandidat dan periksa dari yang terkecil.", X(C4)),
    ],
    [
        M("Menganggap keyakinan model sama dengan akurasi.", "Ukur akurasi pseudo label pada set emas kecil."),
        M("Memakai penyebaran label ketika kelas tumpang tindih.", "Periksa asumsi gugus dan bandingkan dengan baseline terawasi."),
        M("Hanya membandingkan dengan baseline lemah.", "Coba model terawasi yang fleksibel seperti tetangga terdekat."),
    ],
    [
        Q("Apa yang terjadi pada akurasi uji saat self-training pada contoh gumpalan?", ["Hampir tidak berubah", "Naik tajam", "Turun tajam", "Menjadi satu"], 0, "Akurasi tetap sekitar nol koma tujuh nol dua sampai nol koma tujuh nol sembilan.", hint="Lihat semua ambang."),
        Q("Berapa akurasi sebenarnya pada kelompok keyakinan di atas nol koma sembilan sembilan?", ["Sekitar nol koma tujuh sembilan satu", "Hampir satu", "Sekitar nol koma lima", "Sekitar nol koma sembilan sembilan"], 0, "Model terlalu percaya diri pada contoh ini.", hint="Keyakinan lawan akurasi."),
        Q("Mana metode terbaik pada bulan sabit dengan sepuluh label?", ["Tetangga terdekat terawasi", "Penyebaran label", "Regresi logistik", "Semuanya sama"], 0, "Sekitar nol koma sembilan empat satu lawan nol koma enam enam satu dan nol koma delapan dua sembilan.", hint="Bandingkan tiga angka."),
        Q("Mengapa penyebaran label kalah pada gumpalan yang tumpang tindih?", ["Asumsi gugus tidak berlaku", "Terlalu banyak label", "Fitur terlalu sedikit", "Data tak seimbang"], 0, "Gumpalan tumpang tindih di tepi sehingga tetangga membawa label yang salah.", hint="Asumsi."),
        Q("Bagaimana memilih ambang pseudo label dengan baik?", ["Ukur akurasi pseudo label pada set emas kecil", "Pilih yang paling tinggi", "Pilih nol koma lima", "Pilih acak"], 0, "Keyakinan model tidak menjamin akurasi.", hint="Ukur."),
    ],
    [
        "Self-training hanya membantu bila model dan data memberi sudut pandang berbeda.",
        "Keyakinan model kecil sering lebih tinggi daripada akurasi sebenarnya.",
        "Penyebaran label menuntut asumsi gugus.",
        "Bandingkan selalu dengan baseline terawasi yang kuat.",
    ],
    [],
)

l3 = lesson(
    "H3-03-3",
    "Transfer learning, anggaran label, dan pemantauan fungsi pelabelan",
    35,
    [
        "Menunjukkan bahwa representasi pra latih mengurangi kebutuhan label",
        "Menunjukkan bahwa pra latih dari domain yang salah merugikan",
        "Menghitung anggaran label minimal untuk akurasi target",
        "Memantau fungsi pelabelan yang rusak lewat kecocokan antar fungsi"
    ],
    [
        tb("Meminjam pengetahuan", "Transfer learning memakai representasi yang dipelajari dari data lain, biasanya data besar tanpa label atau dengan label tugas lain, lalu menyesuaikannya pada tugas target yang labelnya sedikit. Pada praktik nyata ini berupa model bahasa atau citra yang sudah dilatih. Pelajaran ini memakai simulasi kecil dengan reduksi dimensi sebagai pengganti pra latih, sehingga mekanismenya terlihat tanpa model besar."),
        tb("Rancangan simulasi", "Data dibangkitkan dari lima faktor laten yang tercampur menjadi enam puluh fitur dan ditambah noise. Label target ditentukan faktor laten itu. Pra latih berupa PCA lima komponen yang dipelajari dari dua puluh ribu butir tanpa label, jadi tanpa satu pun label target."),
        CC(Z1, "Kode melatih PCA lima komponen dari dua puluh ribu butir tanpa label, lalu melatih regresi logistik pada label target dalam jumlah kecil sampai besar, dengan fitur mentah atau dengan fitur hasil PCA, rata rata dua puluh ulangan.", "pra_latih.py"),
        tb("Membaca pra latih", "Dengan dua puluh label, fitur mentah mencapai sekitar nol koma delapan satu empat dan fitur pra latih sekitar nol koma delapan empat. Dengan lima puluh label, sekitar nol koma delapan delapan lima dan nol koma delapan sembilan enam. Dengan seratus label, nol koma delapan delapan satu dan nol koma sembilan satu. Dengan lima ratus label, nol koma delapan sembilan satu dan nol koma sembilan dua tiga. Dengan dua ribu label, nol koma sembilan satu tujuh dan nol koma sembilan dua lima."),
        tb("Pola keuntungan", "Keuntungan terbesar ada pada label sedikit, sekitar tiga poin persen pada seratus label, dan menyempit menjadi kurang dari satu poin pada dua ribu label. Dengan label yang banyak, model dapat belajar representasi sendiri dari label, sehingga pra latih kurang bernilai."),
        tb("Pra latih dari domain yang salah", "Pra latih membantu bila sumbernya mirip tugas target. Bila berbeda, representasinya menekankan hal yang tidak relevan."),
        CC(Z2, "Kode membandingkan tiga kondisi dengan seratus label target: tanpa pra latih, PCA dari domain yang sama, dan PCA dari domain dengan campuran faktor yang berbeda.", "transfer_negatif.py"),
        tb("Membaca transfer negatif", "Tanpa pra latih akurasi sekitar nol koma delapan dua tujuh. Pra latih dari domain yang sama menaikkannya ke sekitar nol koma delapan enam empat. Pra latih dari domain yang berbeda menurunkannya ke sekitar nol koma tujuh satu empat, jauh lebih buruk daripada tanpa pra latih. Pra latih yang tidak cocok bukan sekadar tidak berguna, tetapi merugikan."),
        tb("Memeriksa kecocokan sumber", "Sebelum memakai representasi pra latih, uji pada sampel kecil label target dan bandingkan dengan fitur mentah. Bila representasi pra latih tidak lebih baik dengan label sedikit, kemungkinan sumbernya kurang cocok. Uji ini murah dan sebaiknya menjadi langkah pertama."),
        tb("Berapa label yang cukup", "Pertanyaan praktis yang sering muncul adalah berapa label yang perlu dibeli. Kurva belajar menjawabnya: ukur akurasi pada beberapa anggaran label, lalu cari anggaran terkecil yang mencapai akurasi target."),
        CC(Z3, "Kode menghitung akurasi pada anggaran dua puluh sampai lima ribu label, dengan fitur mentah dan fitur pra latih, rata rata lima belas ulangan, lalu mencari anggaran minimal untuk akurasi target nol koma delapan lima dan nol koma sembilan.", "kurva_anggaran.py"),
        tb("Membaca kurva", "Untuk akurasi nol koma delapan lima, kedua cara memerlukan sekitar lima puluh label. Untuk akurasi nol koma sembilan, fitur mentah memerlukan sekitar dua ribu label dan fitur pra latih sekitar dua ratus. Pada anggaran besar kedua kurva mendekat, sekitar nol koma sembilan nol lima untuk mentah dan nol koma sembilan nol delapan untuk pra latih pada lima ribu label."),
        tb("Arti hasilnya", "Pra latih menghemat label paling banyak pada target yang menuntut. Ukuran itu lebih berguna daripada pernyataan umum bahwa pra latih selalu membantu, karena menentukan berapa banyak uang pelabelan yang dihemat untuk target tertentu. Pada contoh ini penghematannya sekitar sepuluh kali lipat untuk target nol koma sembilan."),
        tb("Fungsi yang rusak diam diam", "Fungsi pelabelan dapat rusak tanpa pemberitahuan. Format data hulu berubah, kata kunci bergeser maknanya, atau sumber luar mati. Karena tidak ada label emas baru tiap bulan, kita perlu sinyal yang tersedia tanpa label: cakupan tiap fungsi dan kecocokannya dengan fungsi lain."),
        CC(Z4, "Kode mensimulasikan dua belas bulan dengan empat fungsi pelabelan. Mulai bulan ketujuh fungsi ketiga rusak: akurasinya turun ke setengah dan cakupannya naik. Kode mencatat cakupan, kecocokan fungsi ketiga dengan tiga fungsi lain, dan menandai bulan bila kecocokan turun lebih dari lima poin persen dari dasar tiga bulan pertama.", "pantau_lf.py"),
        tb("Membaca pemantauan", "Sebelum bulan ketujuh, cakupan fungsi ketiga sekitar nol koma lima dan kecocokannya sekitar nol koma enam. Mulai bulan ketujuh cakupannya melonjak ke sekitar nol koma tujuh sembilan sampai nol koma delapan, dan kecocokan jatuh ke sekitar nol koma lima satu sampai nol koma empat sembilan, dibanding dasar sekitar nol koma enam dua satu. Bulan ketujuh sampai kedua belas ditandai dan tidak ada tanda palsu pada enam bulan pertama."),
        tb("Dari sinyal ke tindakan", "Lonjakan cakupan bersama turunnya kecocokan adalah ciri khas fungsi yang mulai menjawab hal yang tidak seharusnya. Tindakannya: nonaktifkan atau perbaiki fungsi, periksa sampel butir yang dijawabnya, dan latih ulang model akhir. Ambang lima poin persen hanya contoh, dan harus dikalibrasi pada variasi bulanan normal."),
        tb("Fine-tuning dan fitur beku", "Ada dua cara memakai model pra latih. Fitur beku memakai keluarannya apa adanya lalu melatih model kecil di atasnya, seperti regresi logistik di atas PCA pada contoh. Fine-tuning ikut memperbarui bobot model pra latih pada data target. Fitur beku murah dan stabil dengan label sedikit, sedangkan fine-tuning memerlukan lebih banyak label dan lebih mudah overfit."),
        tb("Biaya tersembunyi pra latih", "Representasi pra latih membawa asumsi dari sumbernya, termasuk bias data sumber. Model yang memakainya mewarisi bias itu walau label target bersih. Catat sumber pra latih, tanggal data, dan batasannya, supaya orang lain tahu dari mana perilaku model berasal."),
        tb("Menggabungkan semua sumber", "Dalam praktik kita sering menggabungkan beberapa sumber: sedikit label emas, banyak label lemah, dan representasi pra latih. Urutan yang masuk akal adalah menyiapkan set emas kecil untuk evaluasi, menulis fungsi pelabelan untuk melabeli data banyak, memakai pra latih bila uji kecocokannya lolos, lalu memakai sisa anggaran untuk melabeli butir yang paling meragukan."),
        tb("Mengukur manfaat tiap sumber", "Tiap sumber perlu dinilai dengan evaluasi yang sama pada set emas. Tambahkan sumber satu per satu dan catat perubahan akurasinya. Sumber yang tidak menaikkan akurasi atau menurunkannya sebaiknya dibuang, karena menambah kompleksitas tanpa manfaat."),
        tb("Batas contoh", "Contoh ini terbatas. PCA hanya pengganti sederhana untuk pra latih nyata, data adalah simulasi dengan faktor laten linear, dan kerusakan fungsi pada pemantauan tegas dan satu kali saja."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai representasi pra latih tanpa mengujinya pada label target; menyimpulkan bahwa pra latih selalu membantu; membeli label tanpa kurva belajar; dan tidak memantau fungsi pelabelan setelah dipasang."),
        tb("Ringkasan pelajaran", "Pra latih menghemat label terutama pada target yang menuntut. Pra latih dari domain salah merugikan. Kurva belajar menentukan anggaran label. Cakupan dan kecocokan antar fungsi memantau fungsi yang rusak."),
        E("H3-03-3-ex1", "mudah", "Tulis fungsi `anggaran_minimal(anggaran, akurasi, target)` yang mengembalikan anggaran pertama yang akurasinya sekurangnya `target`, atau `None` bila tidak ada.", ST("anggaran_minimal", "anggaran, akurasi, target"), PX("""
assert anggaran_minimal([20, 50, 100], [0.8, 0.86, 0.9], 0.85) == 50
assert anggaran_minimal([20], [0.5], 0.9) is None
assert anggaran_minimal([], [], 0.5) is None
assert anggaran_minimal([20, 50], [0.9, 0.9], 0.9) == 20
"""), "Iterasi pasangan dengan zip.", X(C1)),
        E("H3-03-3-ex2", "sedang", "Tulis fungsi `bulan_turun(cakupan, dasar, toleransi)` yang mengembalikan daftar indeks bulan tempat `dasar - cakupan` lebih besar dari `toleransi`.", ST("bulan_turun", "cakupan, dasar, toleransi"), PX("""
assert bulan_turun([0.6, 0.59, 0.4, 0.5], 0.6, 0.05) == [2, 3]
assert bulan_turun([], 0.6, 0.05) == []
assert bulan_turun([0.6], 0.6, 0.0) == []
"""), "Pakai enumerate.", X(C2)),
        E("H3-03-3-ex3", "sedang", "Tulis fungsi `tingkat_setuju(a, b)` yang mengembalikan proporsi posisi sama pada pasangan yang kedua jawabannya bukan `None`, dibulatkan tiga desimal, dan `None` bila tidak ada pasangan.", ST("tingkat_setuju", "a, b"), PX("""
assert tingkat_setuju([1, None, 0, 1], [1, 1, 1, None]) == 0.5
assert tingkat_setuju([None], [1]) is None
assert tingkat_setuju([], []) is None
assert tingkat_setuju([1, 0], [1, 0]) == 1.0
"""), "Saring pasangan dengan dua jawaban terlebih dulu.", X(C3)),
        E("H3-03-3-ex4", "menantang", "Tulis fungsi `taksir_akurasi_lf(eij, eik, ejk)` yang menaksir akurasi fungsi `i` sebagai `(1 + sqrt(eij * eik / ejk)) / 2` dibulatkan tiga desimal. Kembalikan `None` bila `ejk <= 0` atau `eij * eik < 0`. Impor `math` di dalam fungsi.", ST("taksir_akurasi_lf", "eij, eik, ejk"), PX("""
assert taksir_akurasi_lf(0.48, 0.4, 0.3) == 0.9
assert taksir_akurasi_lf(0.36, 0.36, 0.36) == 0.8
assert taksir_akurasi_lf(0.5, 0.5, 0) is None
assert taksir_akurasi_lf(0.0, 0.4, 0.3) == 0.5
"""), "Periksa penyebut dan tanda sebelum akar.", X(B4)),
    ],
    [
        M("Memakai representasi pra latih tanpa mengujinya.", "Bandingkan dengan fitur mentah pada sampel kecil label target."),
        M("Membeli label tanpa kurva belajar.", "Ukur akurasi pada beberapa anggaran dan cari anggaran minimal."),
        M("Tidak memantau fungsi pelabelan setelah dipasang.", "Pantau cakupan dan kecocokan antar fungsi tiap periode."),
    ],
    [
        Q("Kapan keuntungan pra latih paling besar pada contoh?", ["Saat label target sedikit", "Saat label sangat banyak", "Saat tidak ada fitur", "Selalu sama"], 0, "Selisih menyempit dari beberapa poin menjadi kurang dari satu poin pada dua ribu label.", hint="Lihat kurva."),
        Q("Apa yang terjadi bila pra latih berasal dari domain yang berbeda?", ["Akurasi turun di bawah tanpa pra latih", "Akurasi naik", "Tidak berubah", "Model tidak bisa dilatih"], 0, "Sekitar nol koma tujuh satu empat lawan nol koma delapan dua tujuh tanpa pra latih.", hint="Transfer negatif."),
        Q("Berapa kira kira label untuk akurasi nol koma sembilan dengan fitur pra latih?", ["Sekitar dua ratus", "Sekitar dua puluh", "Sekitar dua ribu", "Sekitar dua puluh ribu"], 0, "Fitur mentah memerlukan sekitar dua ribu.", hint="Kurva."),
        Q("Sinyal apa yang menandai fungsi pelabelan rusak tanpa label emas?", ["Cakupan melonjak dan kecocokan dengan fungsi lain turun", "Jumlah butir turun", "Fitur bertambah", "Waktu pelatihan naik"], 0, "Fungsi ketiga naik cakupannya dan turun kecocokannya mulai bulan ketujuh.", hint="Dua sinyal."),
        Q("Mengapa ambang lima poin persen perlu dikalibrasi?", ["Variasi bulanan normal bisa berbeda", "Ambang selalu sama", "Poin persen tidak bisa dihitung", "Tidak perlu"], 0, "Ambang terlalu kecil memicu alarm palsu, terlalu besar melewatkan kerusakan.", hint="Variasi normal."),
    ],
    [
        "Pra latih menghemat label terutama bila target menuntut dan label sedikit.",
        "Pra latih dari domain yang tidak cocok bisa lebih buruk daripada tanpa pra latih.",
        "Kurva belajar menentukan anggaran label minimal untuk akurasi target.",
        "Pantau cakupan dan kecocokan fungsi pelabelan tiap periode.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 3, "Label lemah dan semi-supervised", 105, [
    "Membangun dan menilai fungsi pelabelan untuk pengawasan lemah",
    "Menggunakan pseudo label dan penyebaran label dengan memeriksa asumsinya",
    "Menghemat label dengan transfer learning dan memantau fungsi pelabelan"
], [l1, l2, l3], video, REF)
