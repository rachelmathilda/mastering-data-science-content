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

X1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom sklearn.linear_model import LogisticRegression\nprint("digit delapan kali delapan, seratus gambar latih, geseran satu piksel pada latih, regresi logistik, rata rata sepuluh ulangan")\nprint("salinan geser per gambar | akurasi uji gambar terpusat | akurasi uji gambar yang bergeser satu piksel")\nhasil = {k: [] for k in [0, 2, 5, 10]}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    idx = r.permutation(len(Y))\n    tr, te = idx[:100], idx[100:]\n    Xp = IM[te]\n    Xg = np.array([geser_acak(r, im) for im in Xp])\n    for k in hasil:\n        Xs = [IM[i].ravel() for i in tr]\n        ys = [Y[i] for i in tr]\n        for i in tr:\n            for _ in range(k):\n                Xs.append(geser_acak(r, IM[i]).ravel())\n                ys.append(Y[i])\n        m = LogisticRegression(max_iter=3000).fit(np.array(Xs), np.array(ys))\n        hasil[k].append((m.score(Xp.reshape(len(te), -1), Y[te]), m.score(Xg.reshape(len(te), -1), Y[te])))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom scipy.ndimage import rotate\nfrom sklearn.linear_model import LogisticRegression\nprint("seratus gambar latih, lima salinan per gambar, jenis transformasi berbeda, regresi logistik, rata rata sepuluh ulangan")\nprint("transformasi | akurasi uji")\ndef t_geser(r, im): return geser_acak(r, im)\ndef t_noise(r, im): return np.clip(im + r.normal(0, 0.15, im.shape), 0, 1)\ndef t_putar(r, im): return rotate(im, float(r.uniform(-12, 12)), reshape=False, order=1)\ndef t_balik_h(r, im): return im[:, ::-1]\ndef t_balik_v(r, im): return im[::-1, :]\ndef t_rot180(r, im): return im[::-1, ::-1]\nT = [("tanpa augmentasi", None), ("geser satu piksel", t_geser), ("noise gauss", t_noise), ("putar kecil", t_putar), ("balik horizontal", t_balik_h), ("balik vertikal", t_balik_v), ("putar seratus delapan puluh derajat", t_rot180)]\nhasil = {n: [] for n, _ in T}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    idx = r.permutation(len(Y))\n    tr, te = idx[:100], idx[100:]\n    for n, f in T:\n        Xs = [IM[i].ravel() for i in tr]\n        ys = [Y[i] for i in tr]\n        if f:\n            for i in tr:\n                for _ in range(5):\n                    Xs.append(f(r, IM[i]).ravel())\n                    ys.append(Y[i])\n        m = LogisticRegression(max_iter=3000).fit(np.array(Xs), np.array(ys))\n        hasil[n].append(m.score(IM[te].reshape(len(te), -1), Y[te]))\nfor n, v in hasil.items():\n    print(n, round(float(np.mean(v)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom sklearn.linear_model import LogisticRegression\nprint("lima salinan geser, regresi logistik, jumlah gambar latih berbeda, uji pada gambar yang bergeser satu piksel, rata rata sepuluh ulangan")\nprint("gambar latih | tanpa augmentasi | dengan geseran | selisih")\nfor n in [30, 100, 300, 1000]:\n    a, b = [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        idx = r.permutation(len(Y))\n        tr, te = idx[:n], idx[1000:]\n        X0 = [IM[i].ravel() for i in tr]\n        y0 = [Y[i] for i in tr]\n        X1, y1 = list(X0), list(y0)\n        for i in tr:\n            for _ in range(5):\n                X1.append(geser_acak(r, IM[i]).ravel())\n                y1.append(Y[i])\n        Xt = np.array([geser_acak(r, im).ravel() for im in IM[te]])\n        yt = Y[te]\n        a.append(LogisticRegression(max_iter=3000).fit(np.array(X0), np.array(y0)).score(Xt, yt))\n        b.append(LogisticRegression(max_iter=3000).fit(np.array(X1), np.array(y1)).score(Xt, yt))\n    print(n, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3), round(float(np.mean(b) - np.mean(a)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom sklearn.neighbors import KNeighborsClassifier\nprint("enam ratus gambar, lima salinan ber noise kecil, tetangga terdekat satu, rata rata sepuluh ulangan")\nprint("urutan | akurasi validasi | akurasi uji sungguhan")\nA, B = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    idx = r.permutation(len(Y))\n    pool, te = idx[:600], idx[600:]\n    Xt, yt = IM[te].reshape(len(te), -1), Y[te]\n    X = [IM[i] for i in pool]\n    y = [Y[i] for i in pool]\n    for i in pool:\n        for _ in range(5):\n            X.append(np.clip(IM[i] + r.normal(0, 0.05, IM[i].shape), 0, 1))\n            y.append(Y[i])\n    X = np.array(X).reshape(len(X), -1)\n    y = np.array(y)\n    p = r.permutation(len(y))\n    c = int(0.7 * len(y))\n    m = KNeighborsClassifier(1).fit(X[p[:c]], y[p[:c]])\n    A.append((m.score(X[p[c:]], y[p[c:]]), m.score(Xt, yt)))\n    ptr, pva = pool[:420], pool[420:]\n    Xa = [IM[i] for i in ptr]\n    ya = [Y[i] for i in ptr]\n    for i in ptr:\n        for _ in range(5):\n            Xa.append(np.clip(IM[i] + r.normal(0, 0.05, IM[i].shape), 0, 1))\n            ya.append(Y[i])\n    m = KNeighborsClassifier(1).fit(np.array(Xa).reshape(len(Xa), -1), np.array(ya))\n    B.append((m.score(IM[pva].reshape(len(pva), -1), Y[pva]), m.score(Xt, yt)))\nprint("augmentasi lalu membagi", *[round(float(x), 3) for x in np.mean(A, axis=0)])\nprint("membagi lalu augmentasi", *[round(float(x), 3) for x in np.mean(B, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_classification\nfrom sklearn.ensemble import RandomForestClassifier\nprint("seratus butir latih, dua puluh fitur, lima salinan ber noise, hutan acak, rata rata sepuluh ulangan")\nprint("simpangan baku noise | akurasi uji")\nhasil = {}\nfor s in range(10):\n    X, y = make_classification(n_samples=5100, n_features=20, n_informative=5, n_redundant=3, class_sep=1.0, random_state=s)\n    Xa, ya, Xt, yt = X[:100], y[:100], X[100:], y[100:]\n    r = np.random.default_rng(s)\n    sd = Xa.std(axis=0)\n    for sg in [0.0, 0.1, 0.3, 0.6, 1.0]:\n        if sg == 0.0:\n            Xs, ys = Xa, ya\n        else:\n            Xs = np.vstack([Xa] + [Xa + r.normal(0, 1, Xa.shape) * sd * sg for _ in range(5)])\n            ys = np.concatenate([ya] * 6)\n        m = RandomForestClassifier(60, random_state=s, n_jobs=1).fit(Xs, ys)\n        hasil.setdefault(sg, []).append(m.score(Xt, yt))\nfor sg, v in hasil.items():\n    print(sg, round(float(np.mean(v)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nimport warnings\nwarnings.filterwarnings("ignore")\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.datasets import make_moons\nprint("dua bulan sabit, enam puluh butir latih, jaringan kecil, mixup dengan lima salinan, rata rata sepuluh ulangan")\nprint("alfa mixup | akurasi uji")\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y = make_moons(5060, noise=0.25, random_state=s)\n    Xa, ya, Xt, yt = X[:60], y[:60], X[60:], y[60:]\n    for al in [None, 0.2, 0.4, 1.0]:\n        if al is None:\n            Xs, ys = Xa, ya\n        else:\n            n = 300\n            i, j = r.integers(0, 60, n), r.integers(0, 60, n)\n            lam = r.beta(al, al, (n, 1))\n            Xm = lam * Xa[i] + (1 - lam) * Xa[j]\n            ym = np.where(lam[:, 0] >= 0.5, ya[i], ya[j])\n            Xs, ys = np.vstack([Xa, Xm]), np.concatenate([ya, ym])\n        m = MLPClassifier((32, 32), max_iter=800, random_state=s).fit(Xs, ys)\n        hasil.setdefault(al, []).append(m.score(Xt, yt))\nfor al, v in hasil.items():\n    print(al, round(float(np.mean(v)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.feature_extraction.text import CountVectorizer\nfrom sklearn.linear_model import LogisticRegression\nnc, nf, L = 100, 3, 15\ndef siapkan(r):\n    dasar = r.dirichlet(np.full(nc, 0.3))\n    pa = 0.8 * dasar + 0.2 * r.dirichlet(np.full(nc, 0.3))\n    pb = 0.8 * dasar + 0.2 * r.dirichlet(np.full(nc, 0.3))\n    return pa, pb\ndef dok(r, p, n):\n    c = r.choice(nc, n, p=p)\n    f = r.integers(0, nf, n)\n    return c * nf + f\ndef teks(w):\n    return " ".join("w%d" % t for t in w)\nprint("seratus konsep dengan tiga bentuk kata, dokumen lima belas kata, dua topik yang berbagi delapan puluh persen distribusi konsep, regresi logistik pada bag of words, rata rata sepuluh ulangan")\nprint("dokumen latih | tanpa augmentasi | ganti sinonim | hapus kata | keduanya")\nfor nd in [10, 20, 50, 200]:\n    hasil = {k: [] for k in range(4)}\n    for s in range(10):\n        r = np.random.default_rng(s)\n        pa, pb = siapkan(r)\n        def buat(n):\n            y = r.integers(0, 2, n)\n            return [dok(r, pa if t == 0 else pb, L) for t in y], y\n        Xd, yd = buat(nd)\n        Xe, ye = buat(3000)\n        def sinonim(w, p=0.5):\n            w = w.copy()\n            m = r.random(len(w)) < p\n            w[m] = (w[m] // nf) * nf + r.integers(0, nf, m.sum())\n            return w\n        def hapus(w, p=0.2):\n            return w[r.random(len(w)) >= p]\n        def aug(mode):\n            X, y = list(Xd), list(yd)\n            for w, t in zip(Xd, yd):\n                for _ in range(5):\n                    v = w\n                    if mode in (1, 3):\n                        v = sinonim(v)\n                    if mode in (2, 3):\n                        v = hapus(v)\n                    X.append(v)\n                    y.append(t)\n            return X, np.array(y)\n        cv = CountVectorizer(token_pattern=r"\\S+", lowercase=False)\n        cv.fit([teks(np.arange(nc * nf))])\n        for mode in range(4):\n            X, y = aug(mode) if mode else (Xd, yd)\n            m = LogisticRegression(max_iter=2000).fit(cv.transform([teks(w) for w in X]), y)\n            hasil[mode].append(m.score(cv.transform([teks(w) for w in Xe]), ye))\n    print(nd, *[round(float(np.mean(hasil[k])), 3) for k in range(4)])\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom scipy.ndimage import rotate\nfrom sklearn.svm import SVC\nprint("tiga ratus gambar latih, mesin vektor pendukung RBF, uji pada gambar asli dan yang diganggu, rata rata sepuluh ulangan")\nprint("kondisi uji | tanpa augmentasi | augmentasi geser noise putar")\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    idx = r.permutation(len(Y))\n    tr, te = idx[:300], idx[300:]\n    X0 = [IM[i] for i in tr]\n    y0 = [Y[i] for i in tr]\n    X1, y1 = list(X0), list(y0)\n    for i in tr:\n        for _ in range(6):\n            im = geser_acak(r, IM[i])\n            im = np.clip(im + r.normal(0, 0.1, im.shape), 0, 1)\n            im = rotate(im, float(r.uniform(-10, 10)), reshape=False, order=1)\n            X1.append(im)\n            y1.append(Y[i])\n    m0 = SVC(C=10, gamma=0.02).fit(np.array(X0).reshape(len(X0), -1), np.array(y0))\n    m1 = SVC(C=10, gamma=0.02).fit(np.array(X1).reshape(len(X1), -1), np.array(y1))\n    Xt = IM[te]\n    yt = Y[te]\n    kond = {\n        "asli": Xt,\n        "geser satu piksel": np.array([geser_acak(r, im) for im in Xt]),\n        "noise sedang": np.clip(Xt + r.normal(0, 0.2, Xt.shape), 0, 1),\n        "putar sepuluh derajat": np.array([rotate(im, 10.0, reshape=False, order=1) for im in Xt]),\n    }\n    for k, v in kond.items():\n        f = v.reshape(len(v), -1)\n        hasil.setdefault(k, []).append((m0.score(f, yt), m1.score(f, yt)))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nprint("dua kelas Gauss sepuluh dimensi dengan kovarians sama, empat puluh butir nyata, generator Gauss per kelas dari data nyata, rata rata dua puluh ulangan")\nprint("pelatihan | akurasi uji")\nhasil = {}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    d = 10\n    mu = r.normal(0, 0.45, d)\n    A = r.normal(0, 1, (d, d)) * 0.5 + np.eye(d)\n    def buat(n):\n        y = r.integers(0, 2, n)\n        X = r.normal(0, 1, (n, d)) @ A.T + np.where(y[:, None] == 1, mu, -mu)\n        return X, y\n    X, y = buat(40)\n    Xt, yt = buat(20000)\n    S = []\n    ys = []\n    for c in (0, 1):\n        Xc = X[y == c]\n        m_ = Xc.mean(0)\n        cov = np.cov(Xc.T) + 1e-3 * np.eye(d)\n        S.append(r.multivariate_normal(m_, cov, 1000))\n        ys.append(np.full(1000, c))\n    Xs, ys = np.vstack(S), np.concatenate(ys)\n    Xb, yb = buat(2000)\n    for n, (a, b) in {"nyata empat puluh": (X, y), "nyata ditambah sintetis dua ribu": (np.vstack([X, Xs]), np.concatenate([y, ys])), "hanya sintetis dua ribu": (Xs, ys), "nyata dua ribu (batas atas)": (Xb, yb)}.items():\n        m = LogisticRegression(max_iter=2000).fit(a, b)\n        hasil.setdefault(n, []).append(m.score(Xt, yt))\nfor n, v in hasil.items():\n    print(n, round(float(np.mean(v)), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import f1_score, precision_score, recall_score\nprint("digit sembilan sebagai kelas positif langka: dua puluh positif dan lima ratus negatif latih, sepuluh salinan tambahan untuk positif, rata rata sepuluh ulangan")\nprint("strategi | presisi | recall | F1")\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    pos = r.permutation(np.flatnonzero(Y == 9))\n    neg = r.permutation(np.flatnonzero(Y != 9))\n    tr = np.concatenate([pos[:20], neg[:500]])\n    te = np.concatenate([pos[20:], neg[500:]])\n    yt = (Y[te] == 9).astype(int)\n    Xt = IM[te].reshape(len(te), -1)\n    base = [IM[i] for i in tr]\n    yb = [int(Y[i] == 9) for i in tr]\n    for nama in ["tanpa augmentasi", "duplikat positif", "geser positif"]:\n        X, yy = list(base), list(yb)\n        if nama != "tanpa augmentasi":\n            for i in pos[:20]:\n                for _ in range(10):\n                    X.append(IM[i] if nama == "duplikat positif" else geser_acak(r, IM[i]))\n                    yy.append(1)\n        m = LogisticRegression(max_iter=3000).fit(np.array(X).reshape(len(X), -1), np.array(yy))\n        p = m.predict(Xt)\n        hasil.setdefault(nama, []).append((precision_score(yt, p, zero_division=0), recall_score(yt, p), f1_score(yt, p)))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom sklearn.linear_model import LogisticRegression\nprint("seratus gambar latih, rata rata peluang atas sembilan versi geser pada saat uji, rata rata sepuluh ulangan")\nprint("model | uji biasa | uji dengan augmentasi saat uji")\nhasil = {}\ndd = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]\nfor s in range(10):\n    r = np.random.default_rng(s)\n    idx = r.permutation(len(Y))\n    tr, te = idx[:100], idx[100:]\n    X0 = [IM[i] for i in tr]\n    y0 = [Y[i] for i in tr]\n    X1, y1 = list(X0), list(y0)\n    for i in tr:\n        for _ in range(5):\n            X1.append(geser_acak(r, IM[i]))\n            y1.append(Y[i])\n    for nama, (X, yy) in {"tanpa augmentasi latih": (X0, y0), "dengan augmentasi latih": (X1, y1)}.items():\n        m = LogisticRegression(max_iter=3000).fit(np.array(X).reshape(len(X), -1), np.array(yy))\n        Xt = IM[te]\n        yt = Y[te]\n        p0 = m.predict_proba(Xt.reshape(len(Xt), -1))\n        pa = np.mean([m.predict_proba(np.array([geser(im, dx, dy) for im in Xt]).reshape(len(Xt), -1)) for dx, dy in dd], axis=0)\n        hasil.setdefault(nama, []).append((float((m.classes_[p0.argmax(1)] == yt).mean()), float((m.classes_[pa.argmax(1)] == yt).mean())))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import load_digits\nd = load_digits()\nIM = d.images / 16.0\nY = d.target\ndef geser(img, dx, dy):\n    out = np.zeros_like(img)\n    h, w = img.shape\n    ys = slice(max(dy, 0), h + min(dy, 0))\n    xs = slice(max(dx, 0), w + min(dx, 0))\n    yt = slice(max(-dy, 0), h + min(-dy, 0))\n    xt = slice(max(-dx, 0), w + min(-dx, 0))\n    out[ys, xs] = img[yt, xt]\n    return out\ndef geser_acak(r, img, m=1):\n    while True:\n        dx, dy = int(r.integers(-m, m + 1)), int(r.integers(-m, m + 1))\n        if dx or dy:\n            return geser(img, dx, dy)\ndef rata(f):\n    return f\n\nfrom scipy.ndimage import rotate\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(64)\nidx = r.permutation(len(Y))\ntr, te = idx[:1000], idx[1000:]\nm = LogisticRegression(max_iter=3000).fit(IM[tr].reshape(len(tr), -1), Y[tr])\nXt, yt = IM[te], Y[te]\np0 = m.predict(Xt.reshape(len(Xt), -1))\nok = p0 == yt\nprint("pengawas: regresi logistik dari seribu gambar, akurasi pada gambar asli", round(float(ok.mean()), 3))\nprint("tingkat label bertahan = peluang pengawas masih benar setelah transformasi, pada gambar yang semula benar")\nprint("transformasi | tingkat label bertahan")\ndef ukur(f):\n    v = np.array([f(im) for im in Xt])\n    p = m.predict(v.reshape(len(v), -1))\n    return float((p[ok] == yt[ok]).mean())\nfor k in [1, 2, 3]:\n    print("geser", k, "piksel", round(ukur(lambda im: geser_acak(r, im, k)), 3))\nfor a in [10, 30, 60, 90, 180]:\n    print("putar", a, "derajat", round(ukur(lambda im: rotate(im, float(a), reshape=False, order=1)), 3))\nfor sg in [0.1, 0.3, 0.6]:\n    print("noise", sg, round(ukur(lambda im: np.clip(im + r.normal(0, sg, im.shape), 0, 1)), 3))\nprint("balik horizontal", round(ukur(lambda im: im[:, ::-1]), 3))\nprint("balik vertikal", round(ukur(lambda im: im[::-1, :]), 3))\n'

A1 = """
def geser_gambar(g, dx):
    out = []
    for row in g:
        w = len(row)
        if dx >= 0:
            baru = [0] * min(dx, w) + row[:max(w - dx, 0)]
        else:
            baru = row[min(-dx, w):] + [0] * min(-dx, w)
        out.append(baru)
    return out
"""
A2 = """
def balik_horizontal(g):
    return [row[::-1] for row in g]
"""
A3 = """
def tambah_noise(x, sigma, benih):
    import random
    rng = random.Random(benih)
    return [round(v + rng.gauss(0, sigma), 4) for v in x]
"""
A4 = """
def gandakan(X, y, k):
    X2, y2 = [], []
    for a, b in zip(X, y):
        for _ in range(max(k, 0)):
            X2.append(a)
            y2.append(b)
    return X2, y2
"""
B1 = """
def hapus_kata(tokens, p, benih):
    import random
    if not tokens:
        return []
    rng = random.Random(benih)
    sisa = [t for t in tokens if rng.random() >= p]
    return sisa if sisa else [tokens[0]]
"""
B2 = """
def tukar_sinonim(tokens, kamus, p, benih):
    import random
    rng = random.Random(benih)
    out = []
    for t in tokens:
        if t in kamus and rng.random() < p:
            out.append(rng.choice(kamus[t]))
        else:
            out.append(t)
    return out
"""
B3 = """
def mixup(x1, x2, lam):
    return [round(lam * a + (1 - lam) * b, 4) for a, b in zip(x1, x2)]
"""
B4 = """
def prediksi_tta(daftar):
    n = len(daftar)
    k = len(daftar[0])
    rata = [round(sum(v[j] for v in daftar) / n, 4) for j in range(k)]
    puncak = max(rata)
    return rata, rata.index(puncak)
"""
C1 = """
def kepatuhan_label(asli, setelah):
    if not asli:
        return None
    return round(sum(1 for a, b in zip(asli, setelah) if a == b) / len(asli), 3)
"""
C2 = """
def augmentasi_minoritas(X, y, k):
    n1 = sum(1 for v in y if v == 1)
    minor = 1 if n1 <= len(y) - n1 else 0
    X2, y2 = list(X), list(y)
    for a, b in zip(X, y):
        if b == minor:
            for _ in range(k):
                X2.append(a)
                y2.append(b)
    return X2, y2
"""
C3 = """
def kebocoran_salinan(id_latih, id_val):
    s = set(id_latih)
    return sum(1 for i in id_val if i in s)
"""
C4 = """
def rata_per_kelas(X, y):
    out = {}
    for label in sorted(set(y)):
        baris = [r for r, v in zip(X, y) if v == label]
        out[label] = [round(sum(r[j] for r in baris) / len(baris), 3) for j in range(len(baris[0]))]
    return out
"""

l1 = lesson(
    "H3-05-1",
    "Augmentasi gambar: transformasi yang menjaga label dan variasi yang nyata",
    35,
    [
        "Menerapkan geseran, balikan, noise, dan putaran pada gambar kecil",
        "Menunjukkan bahwa augmentasi harus meniru variasi yang akan terjadi saat dipakai",
        "Mengukur biaya augmentasi pada data yang tidak mengalami variasi itu",
        "Mencegah kebocoran salinan antara data latih dan validasi"
    ],
    [
        tb("Apa itu augmentasi", "Augmentasi data menambah contoh latih dengan mengubah contoh yang ada tanpa mengubah labelnya. Gambar kucing yang digeser sedikit tetap gambar kucing. Tujuannya mengajari model bahwa variasi tertentu tidak penting, dan menambah variasi saat label asli sedikit. Syaratnya satu: transformasi tidak boleh mengubah label yang benar."),
        tb("Data yang dipakai", "Pelajaran ini memakai gambar angka tulisan tangan berukuran delapan kali delapan piksel dari pustaka scikit-learn, sebanyak seribu tujuh ratus sembilan puluh tujuh gambar dengan nilai piksel diskalakan ke rentang nol sampai satu. Gambar sekecil itu membuat satu piksel geseran sudah cukup besar, jadi efeknya mudah dilihat."),
        tb("Dua pertanyaan", "Setiap augmentasi menjawab dua pertanyaan. Pertama, apakah variasi itu akan muncul pada data yang dilayani model? Kedua, apakah label tetap benar setelah transformasi? Bila jawaban pertama tidak, augmentasi hanya membuang kapasitas model. Bila jawaban kedua tidak, augmentasi merusak label."),
        CC(X1, "Kode melatih regresi logistik pada seratus gambar angka dengan nol, dua, lima, dan sepuluh salinan geser satu piksel per gambar. Akurasi diukur pada gambar uji terpusat dan pada gambar uji yang digeser satu piksel, rata rata sepuluh ulangan.", "geseran.py"),
        tb("Membaca geseran", "Tanpa augmentasi akurasi pada gambar terpusat sekitar nol koma delapan delapan empat, tetapi pada gambar yang bergeser hanya sekitar nol koma dua delapan empat. Dengan sepuluh salinan geser, akurasi terpusat turun ke sekitar nol koma tujuh lima satu dan akurasi pada gambar bergeser naik ke sekitar nol koma lima dua delapan."),
        tb("Pertukaran yang jujur", "Augmentasi geseran tidak gratis. Ia membeli ketahanan terhadap geseran dengan harga sembilan poin persen pada gambar terpusat untuk model ini. Bila data nyata selalu terpusat, harga itu tidak terbayar. Bila kamera sering menggeser objek, harga itu murah. Karena itu pertanyaan pertama, apakah variasinya akan muncul, menentukan segalanya."),
        CC(X2, "Kode membandingkan lima salinan per gambar dengan jenis transformasi berbeda: geseran, noise Gauss, putaran kecil, balikan horizontal, balikan vertikal, dan putaran seratus delapan puluh derajat. Akurasi diukur pada gambar uji terpusat.", "jenis_transformasi.py"),
        tb("Membaca jenis transformasi", "Tanpa augmentasi akurasi sekitar nol koma delapan delapan empat. Noise Gauss memberi sekitar nol koma delapan sembilan dan putaran kecil sekitar nol koma delapan delapan lima, tidak merusak. Geseran memberi sekitar nol koma tujuh delapan satu, balikan horizontal sekitar nol koma tujuh enam tujuh, balikan vertikal sekitar nol koma tujuh tiga delapan, dan putaran seratus delapan puluh derajat sekitar nol koma enam enam enam."),
        tb("Transformasi yang merusak label", "Angka tidak simetris. Angka enam yang diputar seratus delapan puluh derajat menyerupai angka sembilan, dan banyak angka lain tidak terbaca setelah dibalik. Transformasi seperti itu mengubah label yang benar, jadi menambahkannya dengan label lama sama dengan menanam label salah. Untuk foto binatang, balikan horizontal aman, sedangkan untuk huruf atau angka tidak."),
        tb("Berapa banyak data", "Semakin banyak gambar asli, apakah manfaat augmentasi mengecil? Jawabannya tergantung pada variasi yang diuji, dan di sini kita melihatnya pada gambar uji yang bergeser."),
        CC(X3, "Kode melatih regresi logistik pada tiga puluh, seratus, tiga ratus, dan seribu gambar, dengan dan tanpa lima salinan geser per gambar, dan menguji pada gambar yang bergeser satu piksel.", "jumlah_gambar.py"),
        tb("Membaca jumlah gambar", "Pada tiga puluh gambar augmentasi menaikkan akurasi dari sekitar nol koma dua empat satu ke sekitar nol koma tiga tujuh empat. Pada seratus, dari sekitar nol koma dua tujuh tujuh ke nol koma empat sembilan enam. Pada tiga ratus, dari sekitar nol koma dua sembilan tiga ke nol koma lima lima sembilan. Pada seribu, dari sekitar nol koma dua sembilan enam ke nol koma enam satu tujuh. Selisihnya malah membesar, karena model tanpa augmentasi tidak pernah melihat geseran berapa pun jumlah gambar aslinya."),
        tb("Pelajaran dari selisih", "Menambah gambar asli tidak mengajari model tentang variasi yang tidak ada di data. Hanya augmentasi, atau data yang memang memuat variasi itu, yang dapat melakukannya. Jadi augmentasi bukan sekadar pengganti data yang sedikit, melainkan cara menyuntikkan pengetahuan tentang invarian."),
        tb("Kebocoran salinan", "Salinan hasil augmentasi sangat mirip dengan aslinya. Bila gambar asli ada di data latih dan salinannya di validasi, model sudah melihat jawabannya."),
        CC(X4, "Kode membandingkan dua urutan pada enam ratus gambar dengan tetangga terdekat satu: menggandakan seluruh gambar dengan lima salinan ber noise kecil lalu membagi, dan membagi lalu menggandakan hanya bagian latih. Akurasi validasi dibandingkan dengan akurasi pada gambar uji yang sama sekali terpisah.", "kebocoran_augmentasi.py"),
        tb("Membaca kebocoran", "Menggandakan sebelum membagi memberi akurasi validasi sekitar satu koma nol nol nol, sempurna, sedangkan akurasi pada gambar uji terpisah sekitar nol koma sembilan delapan. Membagi dulu memberi validasi sekitar nol koma sembilan enam lima dan uji sekitar nol koma sembilan tujuh tiga. Validasi yang bocor melebihi kinerja nyata dan menyembunyikan masalah."),
        tb("Aturan kerja", "Bagi data menjadi latih, validasi, dan uji berdasarkan gambar asli dulu. Lakukan augmentasi hanya pada data latih. Validasi dan uji dibiarkan apa adanya, kecuali bila sengaja mengukur ketahanan terhadap gangguan tertentu. Pada validasi silang, augmentasi dilakukan di dalam tiap lipatan."),
        tb("Noise dan putaran kecil", "Noise Gauss dan putaran kecil tidak menurunkan akurasi pada gambar terpusat di contoh, bahkan noise sedikit menaikkannya, dari sekitar nol koma delapan delapan empat ke sekitar nol koma delapan sembilan. Selisih sekecil itu masih dalam jangkauan variasi antar ulangan, jadi kita hanya menyimpulkan bahwa keduanya aman, bukan bahwa keduanya pasti menaikkan akurasi."),
        tb("Besar transformasi", "Setiap transformasi memiliki besar yang bisa diatur: berapa piksel digeser, berapa derajat diputar, seberapa kuat noise. Besar yang kecil hampir selalu menjaga label tetapi hampir tidak mengajari apa pun. Besar yang terlalu besar mengubah label. Pelajaran ketiga menunjukkan cara mengukur batas itu dengan pengawas."),
        tb("Acak setiap putaran", "Cara yang lazim bukan menyimpan salinan, melainkan menerapkan transformasi acak pada setiap gambar tiap kali dipakai dalam pelatihan. Dengan begitu model tidak melihat gambar yang sama dua kali, dan memori tidak membengkak. Pada contoh kita menyimpan salinan agar jumlahnya terlihat jelas, tetapi prinsipnya sama."),
        tb("Variasi harus berasal dari dunia nyata", "Cara terbaik memilih augmentasi adalah melihat kegagalan model pada data nyata. Bila foto sering datang dalam keadaan miring, putaran kecil layak dicoba. Bila foto sering gelap, ubah kecerahan. Bila model gagal pada tulisan yang bergeser, geser. Augmentasi yang dipilih dari kegagalan nyata hampir selalu lebih berguna daripada daftar transformasi bawaan."),
        tb("Mengukur manfaatnya", "Bandingkan model dengan dan tanpa augmentasi pada dua set: set yang meniru data biasa dan set yang meniru variasi yang dituju. Bila augmentasi hanya menaikkan yang kedua dan menurunkan yang pertama dalam jumlah kecil, keputusannya bergantung pada seberapa sering variasi itu terjadi. Laporkan keduanya, bukan hanya angka yang menguntungkan."),
        tb("Batas contoh", "Contoh ini terbatas. Gambar berukuran delapan kali delapan, modelnya linear atau tetangga terdekat, dan variasi uji dibuat sendiri. Pada gambar yang jauh lebih besar, geseran satu piksel adalah perubahan kecil, sehingga besar transformasi perlu disesuaikan dengan ukuran gambar."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menambahkan transformasi yang mengubah label; menambahkan variasi yang tidak pernah muncul di data nyata; menggandakan data sebelum membagi; dan mengira augmentasi selalu menaikkan akurasi."),
        tb("Ringkasan pelajaran", "Augmentasi harus menjaga label dan meniru variasi nyata. Ia membeli ketahanan dengan harga akurasi pada data tanpa variasi itu. Menambah data asli tidak menggantikan augmentasi bila variasinya tidak ada di data. Bagi data dulu lalu augmentasi."),
        E("H3-05-1-ex1", "mudah", "Tulis fungsi `geser_gambar(g, dx)` yang menggeser tiap baris daftar `g` ke kanan sebanyak `dx` kolom dengan isian nol, dan ke kiri bila `dx` negatif. Elemen yang keluar dari tepi dibuang.", ST("geser_gambar", "g, dx"), PX("""
assert geser_gambar([[1, 2, 3], [4, 5, 6]], 1) == [[0, 1, 2], [0, 4, 5]]
assert geser_gambar([[1, 2, 3]], -1) == [[2, 3, 0]]
assert geser_gambar([[1, 2, 3]], 0) == [[1, 2, 3]]
assert geser_gambar([[1, 2, 3]], 5) == [[0, 0, 0]]
assert geser_gambar([], 1) == []
"""), "Potong baris dan tambahkan nol di sisi yang kosong.", X(A1)),
        E("H3-05-1-ex2", "mudah", "Tulis fungsi `balik_horizontal(g)` yang membalik urutan elemen tiap baris daftar `g`.", ST("balik_horizontal", "g"), PX("""
assert balik_horizontal([[1, 2, 3], [4, 5, 6]]) == [[3, 2, 1], [6, 5, 4]]
assert balik_horizontal([]) == []
assert balik_horizontal([[7]]) == [[7]]
"""), "Pakai irisan terbalik pada tiap baris.", X(A2)),
        E("H3-05-1-ex3", "sedang", "Tulis fungsi `tambah_noise(x, sigma, benih)` yang menambahkan `random.Random(benih).gauss(0, sigma)` ke tiap elemen `x` secara berurutan dan membulatkan empat desimal. Impor `random` di dalam fungsi.", ST("tambah_noise", "x, sigma, benih"), PX("""
a = tambah_noise([1.0, 2.0], 0.5, 1)
assert len(a) == 2 and a != [1.0, 2.0]
assert tambah_noise([1.0, 2.0], 0.5, 1) == a
assert tambah_noise([1.0, 2.0], 0, 3) == [1.0, 2.0]
assert tambah_noise([], 1, 1) == []
"""), "Buat satu generator dan pakai untuk semua elemen.", X(A3)),
        E("H3-05-1-ex4", "menantang", "Tulis fungsi `gandakan(X, y, k)` yang mengembalikan pasangan `(X2, y2)` tempat tiap butir muncul `k` kali berturut turut. Untuk `k` nol atau negatif, hasilnya kosong.", ST("gandakan", "X, y, k"), PX("""
assert gandakan([[1], [2]], [0, 1], 2) == ([[1], [1], [2], [2]], [0, 0, 1, 1])
assert gandakan([[1]], [0], 0) == ([], [])
assert gandakan([], [], 3) == ([], [])
"""), "Ulangi tiap pasangan dengan loop dalam.", X(A4)),
    ],
    [
        M("Menambahkan transformasi yang mengubah label.", "Periksa apakah label tetap benar, misalnya dengan pengawas yang kuat."),
        M("Menggandakan data sebelum membagi.", "Bagi dulu lalu augmentasi hanya pada data latih."),
        M("Menambahkan variasi yang tidak muncul pada data nyata.", "Pilih transformasi yang meniru variasi saat model dipakai."),
    ],
    [
        Q("Apa syarat utama sebuah transformasi augmentasi?", ["Label tetap benar setelah transformasi", "Gambar menjadi lebih besar", "Piksel menjadi nol", "Jumlah kelas bertambah"], 0, "Transformasi yang mengubah label menanam label salah.", hint="Label."),
        Q("Mengapa augmentasi geseran menurunkan akurasi pada gambar terpusat di contoh?", ["Model membagi kapasitasnya untuk geseran yang tidak muncul", "Gambar berkurang", "Kelas berubah", "Label hilang"], 0, "Akurasi terpusat turun dari sekitar nol koma delapan delapan empat ke sekitar nol koma tujuh lima satu pada sepuluh salinan.", hint="Harga."),
        Q("Apa yang terjadi pada manfaat augmentasi saat gambar asli ditambah, pada uji bergeser?", ["Selisih tetap besar bahkan membesar", "Selisih hilang", "Augmentasi merugikan", "Tidak ada hasil"], 0, "Selisih naik dari sekitar nol koma satu tiga tiga ke sekitar nol koma tiga dua.", hint="Lihat selisih."),
        Q("Mengapa menggandakan sebelum membagi menyesatkan?", ["Salinan dari butir yang sama muncul di latih dan validasi", "Data berkurang", "Label berubah", "Fitur hilang"], 0, "Akurasi validasi sempurna, sedangkan uji terpisah sekitar nol koma sembilan delapan.", hint="Salinan."),
        Q("Kapan balikan horizontal aman?", ["Bila label tidak bergantung pada arah kiri kanan", "Selalu", "Tidak pernah", "Hanya untuk angka"], 0, "Angka dan huruf berubah arti saat dibalik, sedangkan foto binatang umumnya tidak.", hint="Simetri."),
    ],
    [
        "Augmentasi harus menjaga label dan meniru variasi yang akan muncul.",
        "Augmentasi membeli ketahanan dengan harga akurasi pada data tanpa variasi itu.",
        "Menambah data asli tidak menggantikan augmentasi untuk variasi yang tidak ada di data.",
        "Bagi data dulu, lalu augmentasi hanya pada data latih.",
    ],
    [],
)

l2 = lesson(
    "H3-05-2",
    "Augmentasi tabular dan teks, mixup, dan ketahanan",
    35,
    [
        "Menambahkan noise pada data tabular dan mengukur besar noise yang bermanfaat",
        "Menguji mixup dan menilai hasilnya dengan jujur",
        "Mengaugmentasi teks lewat penggantian sinonim dan penghapusan kata",
        "Mengukur ketahanan model terhadap gangguan sebelum dan sesudah augmentasi"
    ],
    [
        tb("Bukan hanya gambar", "Augmentasi paling dikenal pada gambar karena transformasinya mudah dibayangkan. Pada data tabular dan teks, transformasi yang menjaga label lebih sulit ditemukan, dan bila dipilih sembarang, justru merusak data. Pelajaran ini mencoba tiga ide dan mengukur hasilnya."),
        tb("Noise pada fitur numerik", "Cara paling sederhana pada data tabular adalah menggandakan butir lalu menambahkan noise kecil ke tiap fitur. Maknanya: butir yang sedikit berbeda dari yang diamati tetap berlabel sama. Besar noise biasanya diukur sebagai pecahan simpangan baku tiap fitur."),
        CC(Y1, "Kode memakai seratus butir latih dengan dua puluh fitur, lima di antaranya informatif, dan menambahkan lima salinan ber noise dengan simpangan baku nol koma satu sampai satu kali simpangan baku fitur. Hutan acak dilatih dan diuji pada lima ribu butir, rata rata sepuluh ulangan.", "noise_tabular.py"),
        tb("Membaca noise", "Tanpa noise akurasi sekitar nol koma delapan satu enam. Noise nol koma satu memberi sekitar nol koma delapan dua tujuh, nol koma tiga memberi puncak sekitar nol koma delapan tiga lima, nol koma enam memberi sekitar nol koma delapan dua lima, dan satu kali simpangan baku memberi sekitar nol koma delapan satu tiga, hampir kembali ke awal."),
        tb("Pola kurva", "Manfaat noise berbentuk lonceng. Noise kecil menghaluskan batas keputusan pohon, noise sedang terbaik, dan noise besar menutupi sinyal. Selisih puncak sekitar dua poin persen, kecil tetapi konsisten pada rata rata sepuluh ulangan. Besar noise adalah pengaturan yang perlu dipilih di validasi, bukan ditebak."),
        tb("Mixup", "Mixup membuat butir baru dengan mencampur dua butir secara linear. Fitur dicampur dengan bobot yang ditarik dari distribusi beta, dan labelnya ikut dicampur atau, pada versi sederhana di sini, dipilih dari butir dengan bobot lebih besar. Ide ini populer pada gambar. Apakah ia membantu pada data tabular kecil?"),
        CC(Y2, "Kode melatih jaringan kecil pada enam puluh titik dua bulan sabit dengan tiga ratus butir mixup untuk alfa nol koma dua, nol koma empat, dan satu, dibandingkan dengan tanpa mixup, rata rata sepuluh ulangan.", "mixup.py"),
        tb("Membaca mixup", "Tanpa mixup akurasi sekitar nol koma sembilan nol sembilan. Dengan alfa nol koma dua sekitar nol koma sembilan nol delapan, dengan nol koma empat sekitar nol koma sembilan, dan dengan satu sekitar nol koma delapan sembilan tujuh. Mixup tidak membantu pada contoh ini, dan makin besar alfa makin sedikit turun."),
        tb("Mengapa mixup gagal di sini", "Campuran dua titik dari kelas berbeda pada dua bulan sabit jatuh di daerah di antara bulan, yang bukan milik kelas mana pun. Labelnya menjadi tebakan, dan jaringan belajar dari tebakan itu. Mixup mengasumsikan bahwa titik di antara dua contoh berperilaku seperti campuran labelnya, yang tidak berlaku pada data berbentuk melengkung. Hasil ini bukan bukti mixup buruk secara umum, hanya bahwa asumsinya perlu diperiksa."),
        tb("Augmentasi teks", "Pada teks, transformasi yang menjaga label lebih halus. Dua yang sederhana adalah mengganti kata dengan sinonim dan menghapus sebagian kata secara acak. Keduanya mengandaikan bahwa maksud dokumen tidak berubah."),
        CC(Y3, "Kode membuat dokumen sintetis dari seratus konsep, masing masing punya tiga bentuk kata yang dipilih acak. Dua topik berbagi delapan puluh persen distribusi konsep, dan tiap dokumen terdiri atas lima belas kata. Regresi logistik pada hitungan kata dilatih pada sepuluh sampai dua ratus dokumen, tanpa augmentasi, dengan penggantian sinonim setengah kata, dengan penghapusan dua puluh persen kata, dan dengan keduanya, masing masing lima salinan.", "augmentasi_teks.py"),
        tb("Membaca teks", "Dengan sepuluh dokumen latih semuanya mendekati tebakan, sekitar nol koma lima nol delapan tanpa augmentasi dan sekitar nol koma lima satu sembilan dengan keduanya. Dengan dua puluh dokumen sekitar nol koma lima tiga dua lawan nol koma lima lima lima. Dengan lima puluh dokumen sekitar nol koma lima delapan delapan lawan nol koma enam dua lima. Dengan dua ratus dokumen sekitar nol koma enam tujuh dua lawan nol koma tujuh tiga satu."),
        tb("Mana yang berguna", "Penggantian sinonim memberi hampir seluruh manfaat, sekitar nol koma tujuh dua sembilan pada dua ratus dokumen, sedangkan penghapusan kata hanya sekitar nol koma enam delapan dua. Alasannya, sinonim menghubungkan tiga bentuk kata yang sama konsepnya sehingga model tidak perlu melihat tiap bentuk di tiap topik. Ini bekerja karena kamus sinonim di simulasi benar. Kamus yang salah akan menukar kata yang berbeda arti."),
        tb("Ketahanan", "Augmentasi juga cara membuat model tahan terhadap gangguan yang akan muncul. Cara memeriksanya adalah menguji model pada versi data yang diganggu, bukan hanya data bersih."),
        CC(Y4, "Kode melatih mesin vektor pendukung RBF pada tiga ratus gambar angka, dengan dan tanpa enam salinan yang digeser, diberi noise, dan diputar. Model diuji pada gambar asli, bergeser satu piksel, ber noise sedang, dan diputar sepuluh derajat.", "ketahanan.py"),
        tb("Membaca ketahanan", "Tanpa augmentasi, akurasi pada gambar asli sekitar nol koma sembilan enam dua, pada gambar bergeser hanya sekitar nol koma tiga tiga tujuh, pada noise sedang sekitar nol koma sembilan tiga tiga, dan pada gambar diputar sekitar nol koma tujuh delapan enam. Dengan augmentasi, nilainya sekitar nol koma sembilan satu tujuh, nol koma tujuh tujuh lima, nol koma delapan, dan nol koma delapan tujuh tujuh."),
        tb("Pertukaran", "Augmentasi menaikkan ketahanan terhadap geseran sekitar empat puluh poin persen dan terhadap putaran sembilan poin persen, tetapi menurunkan akurasi pada gambar asli sekitar lima poin persen. Pada noise sedang, augmentasi bahkan lebih buruk, dari sekitar nol koma sembilan tiga tiga ke sekitar nol koma delapan. Penyebabnya mungkin geseran dan putaran besar mengubah gambar jauh dari data asli, tetapi kita tidak menguji dugaan itu di sini. Yang pasti, tidak semua ketahanan datang bersama."),
        tb("Memilih dengan data", "Karena ada pertukaran, putuskan dengan data. Susun set uji yang mewakili dunia nyata, termasuk persentase gangguan yang sebenarnya muncul, lalu pilih augmentasi yang memberi hasil terbaik pada campuran itu. Jangan memilih hanya dari akurasi gambar bersih."),
        tb("Noise bukan satu ukuran", "Noise yang sama pada semua fitur tidak selalu masuk akal. Fitur yang berupa hitungan, kategori yang di kodekan sebagai angka, atau nilai yang dibatasi tidak boleh digeser sembarangan. Beri noise hanya pada fitur kontinu dan skalakan menurut sebaran tiap fitur, atau gunakan pengetahuan domain untuk menentukan besar gangguan yang wajar."),
        tb("Teks yang sebenarnya", "Pada teks nyata, kamus sinonim jarang sebersih simulasi. Satu kata punya banyak makna, dan sinonim yang cocok di satu kalimat tidak cocok di kalimat lain. Alternatifnya menerjemahkan teks ke bahasa lain lalu kembali, atau memakai model bahasa untuk menulis ulang. Keduanya perlu diperiksa pada sampel untuk memastikan label tetap benar."),
        tb("Mengukur dengan ulangan", "Selisih beberapa poin persen pada data kecil mudah muncul hanya karena acak. Ulangi percobaan dengan benih berbeda dan laporkan rata rata serta sebarannya. Pada contoh ini kita merata ratakan sepuluh ulangan, tetapi pada data nyata dengan pelatihan mahal, minimal bandingkan beberapa benih sebelum menyimpulkan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi atau gambar kecil, modelnya tidak dituning dengan serius, kamus sinonim di simulasi sempurna, dan mixup hanya diuji pada satu bentuk data. Hasil pada data nyata dapat berbeda, terutama untuk teks."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai noise tanpa memilih besarnya; menganggap mixup selalu membantu; memakai kamus sinonim yang tidak diperiksa; dan hanya menguji pada data bersih."),
        tb("Ringkasan pelajaran", "Noise pada data tabular punya besar yang paling baik di tengah. Mixup bergantung pada asumsi linear antar contoh. Sinonim memberi manfaat besar pada teks bila kamusnya benar. Ketahanan harus diukur pada gangguan yang nyata, dan ada pertukaran dengan akurasi bersih."),
        E("H3-05-2-ex1", "mudah", "Tulis fungsi `hapus_kata(tokens, p, benih)` yang memakai `random.Random(benih)` dan mempertahankan tiap token bila `rng.random() >= p`, dalam urutan aslinya. Bila semua terhapus, kembalikan daftar berisi token pertama. Daftar kosong menghasilkan daftar kosong. Impor `random` di dalam fungsi.", ST("hapus_kata", "tokens, p, benih"), PX("""
assert hapus_kata(['a', 'b', 'c'], 0, 1) == ['a', 'b', 'c']
assert hapus_kata(['a', 'b', 'c'], 1, 1) == ['a']
assert hapus_kata([], 0.5, 1) == []
r = hapus_kata(['a', 'b', 'c', 'd', 'e', 'f'], 0.5, 3)
assert len(r) >= 1 and r == sorted(r)
assert hapus_kata(['a', 'b', 'c', 'd', 'e', 'f'], 0.5, 3) == r
"""), "Buat satu generator dan jalankan satu panggilan acak per token.", X(B1)),
        E("H3-05-2-ex2", "sedang", "Tulis fungsi `tukar_sinonim(tokens, kamus, p, benih)` yang memakai `random.Random(benih)`. Untuk tiap token yang ada di `kamus`, tarik `rng.random()` dan bila hasilnya kurang dari `p`, ganti dengan `rng.choice(kamus[token])`. Token lain tidak diubah. Impor `random` di dalam fungsi.", ST("tukar_sinonim", "tokens, kamus, p, benih"), PX("""
assert tukar_sinonim(['a', 'b'], {'a': ['x']}, 1, 1) == ['x', 'b']
assert tukar_sinonim(['a', 'b'], {'a': ['x']}, 0, 1) == ['a', 'b']
assert tukar_sinonim([], {}, 1, 1) == []
r = tukar_sinonim(['a', 'a'], {'a': ['x', 'y']}, 1, 2)
assert all(t in ('x', 'y') for t in r) and len(r) == 2
"""), "Tarik angka acak hanya untuk token yang ada di kamus.", X(B2)),
        E("H3-05-2-ex3", "sedang", "Tulis fungsi `mixup(x1, x2, lam)` yang mengembalikan daftar `lam * a + (1 - lam) * b` untuk tiap pasangan fitur, dibulatkan empat desimal.", ST("mixup", "x1, x2, lam"), PX("""
assert mixup([0, 10], [10, 0], 0.3) == [7.0, 3.0]
assert mixup([1, 2], [3, 4], 1.0) == [1.0, 2.0]
assert mixup([1, 2], [3, 4], 0.0) == [3.0, 4.0]
"""), "Pakai zip.", X(B3)),
        E("H3-05-2-ex4", "menantang", "Tulis fungsi `prediksi_tta(daftar)` yang menerima daftar vektor peluang, satu per versi transformasi, dan mengembalikan pasangan `(rata, indeks)` dengan `rata` adalah rata rata per kelas dibulatkan empat desimal dan `indeks` adalah indeks nilai terbesar, yang pertama bila seri.", ST("prediksi_tta", "daftar"), PX("""
assert prediksi_tta([[0.2, 0.8], [0.6, 0.4]]) == ([0.4, 0.6], 1)
assert prediksi_tta([[0.5, 0.5]]) == ([0.5, 0.5], 0)
assert prediksi_tta([[0.1, 0.9], [0.3, 0.7], [0.2, 0.8]]) == ([0.2, 0.8], 1)
"""), "Rata ratakan per kolom lalu cari indeks puncak.", X(B4)),
    ],
    [
        M("Memakai noise tanpa memilih besarnya.", "Pilih besar noise di validasi, biasanya sebagai pecahan simpangan baku fitur."),
        M("Menganggap mixup selalu membantu.", "Uji pada data sendiri dan periksa asumsi linear antar contoh."),
        M("Menguji ketahanan hanya pada data bersih.", "Sertakan set uji dengan gangguan yang nyata."),
    ],
    [
        Q("Bagaimana bentuk manfaat noise terhadap besar noise di contoh?", ["Seperti lonceng, terbaik di tengah", "Selalu naik", "Selalu turun", "Datar"], 0, "Puncak sekitar nol koma delapan tiga lima pada noise nol koma tiga.", hint="Lihat puncak."),
        Q("Apa hasil mixup pada dua bulan sabit?", ["Tidak membantu", "Naik tajam", "Menaikkan semua", "Model tidak jalan"], 0, "Akurasi turun dari sekitar nol koma sembilan nol sembilan ke sekitar nol koma delapan sembilan tujuh pada alfa satu.", hint="Bandingkan."),
        Q("Mengapa penggantian sinonim membantu pada teks sintetis?", ["Menghubungkan bentuk kata yang satu konsep", "Menambah topik", "Menghapus kata", "Menambah kelas"], 0, "Pada dua ratus dokumen akurasi naik dari sekitar nol koma enam tujuh dua ke sekitar nol koma tujuh dua sembilan.", hint="Konsep."),
        Q("Apa harga augmentasi geser noise putar di contoh ketahanan?", ["Akurasi gambar asli turun sekitar lima poin", "Tidak ada", "Model jadi lambat", "Kelas hilang"], 0, "Dari sekitar nol koma sembilan enam dua ke sekitar nol koma sembilan satu tujuh.", hint="Gambar asli."),
        Q("Bagaimana memutuskan augmentasi yang dipakai?", ["Ukur pada set uji yang mewakili dunia nyata", "Pilih yang paling banyak", "Pilih acak", "Pakai semuanya"], 0, "Ada pertukaran antara akurasi bersih dan ketahanan.", hint="Data nyata."),
    ],
    [
        "Besar noise tabular memiliki nilai terbaik di tengah.",
        "Mixup bergantung pada asumsi linear dan tidak selalu membantu.",
        "Penggantian sinonim membantu bila kamusnya benar.",
        "Ukur ketahanan pada gangguan nyata dan terima pertukarannya.",
    ],
    [],
)

l3 = lesson(
    "H3-05-3",
    "Data sintetis, augmentasi kelas langka, augmentasi saat uji, dan pemeriksaan label",
    35,
    [
        "Menilai kapan data sintetis dari generator yang dipelajari membantu",
        "Mengaugmentasi kelas langka dan membandingkannya dengan duplikasi",
        "Menguji augmentasi saat pengujian dan memahami syaratnya",
        "Mengukur seberapa sering transformasi menjaga label"
    ],
    [
        tb("Data sintetis", "Selain mengubah contoh yang ada, kita dapat membuat contoh baru dari model generatif yang dipelajari dari data. Jika modelnya baik, contoh sintetis memperkaya data. Pertanyaannya apa yang sebenarnya ditambahkan: informasi baru, atau hanya asumsi yang kita masukkan ke generator."),
        CC(Z1, "Kode membuat dua kelas Gauss sepuluh dimensi dengan kovarians yang sama dan hanya empat puluh butir nyata. Untuk tiap kelas, rata rata dan kovarians dipelajari dari data nyata, lalu seribu butir sintetis diambil per kelas. Regresi logistik dilatih pada data nyata, nyata ditambah sintetis, sintetis saja, dan dua ribu data nyata sebagai batas atas, rata rata dua puluh ulangan.", "data_sintetis.py"),
        tb("Membaca data sintetis", "Empat puluh butir nyata memberi akurasi sekitar nol koma sembilan satu tujuh. Ditambah dua ribu butir sintetis, akurasi naik ke sekitar nol koma sembilan enam empat, dan sintetis saja memberi hasil sama. Dua ribu data nyata memberi sekitar nol koma sembilan delapan tiga. Sintetis menutup sekitar tujuh puluh persen jarak ke batas atas."),
        tb("Mengapa ini bekerja di sini", "Keberhasilan itu berasal dari kecocokan bentuk. Datanya memang Gauss, sehingga generator Gauss menebak bentuk yang benar, dan regresi logistik mendapat banyak contoh yang mengikuti bentuk itu. Data sintetis tidak memuat informasi di luar empat puluh butir nyata dan asumsi bentuk Gauss. Bila datanya bukan Gauss, generator yang sama menghasilkan contoh yang memandu model ke arah salah."),
        tb("Pelajaran dari sintetis", "Data sintetis adalah cara menyuntikkan asumsi, bukan cara membuat data. Ia membantu bila asumsinya benar dan merugikan bila salah. Selalu validasi model yang dilatih dengan data sintetis pada data nyata yang terpisah, dan jangan pernah mengevaluasinya pada data sintetis."),
        tb("Augmentasi untuk kelas langka", "Augmentasi sering dipakai pada kelas minoritas. Dua pilihan: menduplikasi contoh minoritas, atau membuat variasi baru dari mereka."),
        CC(Z2, "Kode menjadikan angka sembilan sebagai kelas positif langka dengan dua puluh positif dan lima ratus negatif untuk pelatihan. Tiap positif diberi sepuluh salinan tambahan, berupa duplikat persis atau geseran satu piksel, lalu presisi, recall, dan F1 dihitung pada sisa data, rata rata sepuluh ulangan.", "augmentasi_minoritas.py"),
        tb("Membaca kelas langka", "Tanpa augmentasi presisi sempurna, sekitar satu koma nol nol nol, tetapi recall hanya sekitar nol koma empat lima satu dan F1 sekitar nol koma enam satu sembilan. Duplikat positif memberi presisi sekitar nol koma sembilan dua empat, recall sekitar nol koma delapan dua tiga, dan F1 sekitar nol koma delapan enam sembilan. Positif yang digeser memberi presisi sekitar nol koma tujuh enam lima, recall sekitar nol koma empat delapan enam, dan F1 sekitar nol koma lima sembilan dua."),
        tb("Arti hasilnya", "Duplikasi bekerja seperti bobot kelas, yaitu menggeser keputusan ke arah positif, dan di sini menaikkan F1 sekitar dua puluh lima poin. Geseran justru lebih buruk, karena data uji terpusat dan geseran menambahkan variasi yang tidak muncul. Ini kembali ke pelajaran pertama: transformasi harus meniru variasi nyata, termasuk saat dipakai untuk kelas langka."),
        tb("Augmentasi saat pengujian", "Augmentasi dapat juga diterapkan saat model dipakai: prediksi dibuat untuk beberapa versi masukan lalu peluangnya dirata ratakan. Cara ini disebut augmentasi saat uji."),
        CC(Z3, "Kode melatih regresi logistik pada seratus gambar angka, dengan dan tanpa lima salinan geser per gambar. Pada saat uji, peluang dirata ratakan atas sembilan versi gambar yang digeser nol atau satu piksel ke tiap arah dan dibandingkan dengan prediksi biasa.", "augmentasi_saat_uji.py"),
        tb("Membaca augmentasi saat uji", "Pada model tanpa augmentasi latih, prediksi biasa mencapai sekitar nol koma delapan delapan empat, tetapi dengan augmentasi saat uji turun ke sekitar nol koma lima sembilan sembilan. Pada model berlatih dengan augmentasi, hasilnya sekitar nol koma tujuh delapan satu lawan nol koma tujuh tujuh delapan, praktis sama."),
        tb("Syarat augmentasi saat uji", "Augmentasi saat uji hanya membantu bila model sudah dilatih untuk tahan terhadap transformasi itu. Bila tidak, versi yang digeser memberi suara yang salah dan merusak rata rata. Pada contoh ini, bahkan ketika model dilatih dengan geseran, tidak ada manfaat nyata, karena gambar uji sudah terpusat. Ia berguna ketika data uji memang bervariasi."),
        tb("Memeriksa label", "Kita mulai dengan syarat bahwa transformasi menjaga label. Bagaimana memastikannya? Salah satu cara adalah memakai pengawas, yaitu model kuat yang sudah dilatih, dan menghitung seberapa sering ia masih benar setelah transformasi pada gambar yang semula dikenalinya."),
        CC(Z4, "Kode melatih regresi logistik dari seribu gambar sebagai pengawas, lalu mengukur peluang pengawas masih benar setelah geseran satu sampai tiga piksel, putaran sepuluh sampai seratus delapan puluh derajat, noise, dan balikan, hanya pada gambar yang semula dikenalinya.", "pengawas_label.py"),
        tb("Membaca pengawas", "Pengawas benar pada sekitar nol koma sembilan enam enam gambar asli. Setelah noise nol koma satu, tingkat bertahan sekitar nol koma sembilan tujuh sembilan, noise nol koma tiga sekitar nol koma delapan delapan tiga, dan noise nol koma enam sekitar nol koma lima sembilan tujuh. Putaran sepuluh derajat sekitar nol koma tujuh tiga sembilan, tiga puluh derajat sekitar nol koma tiga nol satu, dan sembilan puluh derajat sekitar nol koma nol sembilan dua. Geseran satu piksel hanya sekitar nol koma tiga nol enam. Balikan horizontal sekitar nol koma empat tiga delapan dan vertikal sekitar nol koma empat."),
        tb("Hati hati menafsirkan", "Angka rendah pada geseran satu piksel tidak berarti geseran mengubah label. Seorang manusia tetap membaca angka yang bergeser satu piksel, jadi labelnya tetap benar. Yang gagal adalah pengawasnya, regresi logistik pada piksel mentah, yang tidak tahan geseran. Pengawas mengukur apakah model tertentu masih mengenali, bukan apakah label masih benar. Karena itu pengawas harus lebih kuat dari model yang dilatih, dan sampel hasil augmentasi sebaiknya juga dilihat langsung oleh manusia."),
        tb("Cara praktis", "Ambil seratus sampel hasil augmentasi, lihat dengan mata, dan hitung berapa yang masih jelas berlabel sama. Bila sampel yang sama dinilai berbeda oleh pengawas dan manusia, percayai manusia dan catat bahwa pengawasnya terlalu lemah. Lakukan pemeriksaan ini tiap kali menambah jenis atau besar transformasi."),
        tb("Kapan sintetis layak dicoba", "Data sintetis layak dicoba bila data nyata sangat sedikit, bentuk data cukup dipahami untuk ditulis sebagai generator, dan ada cukup data nyata terpisah untuk memvalidasi hasilnya. Contohnya data sensor yang mengikuti hukum fisika yang diketahui, atau data keuangan dengan struktur yang jelas. Bila bentuk datanya tidak dipahami, generator yang dipelajari dari sedikit data hanya meniru kekeliruan data itu."),
        tb("Privasi dan sintetis", "Data sintetis juga dipakai untuk melindungi privasi, tetapi sintetis yang dipelajari dari data asli dapat membocorkan contoh aslinya bila generatornya menghafal. Jangan menganggap data sintetis otomatis aman untuk dibagikan. Periksa apakah ada butir sintetis yang hampir sama dengan butir asli sebelum membagikannya."),
        tb("Kelas langka dan jenis augmentasi", "Pada kelas langka, augmentasi bukan pengganti pengumpulan contoh positif yang sungguhan. Duplikasi dan transformasi memperbanyak yang sudah ada, tetapi tidak menambah keragaman positif di luar dua puluh contoh. Bila ada kesempatan, tambah contoh positif baru lewat pelabelan terarah seperti active learning pada modul sebelumnya."),
        tb("Menggabungkan semuanya", "Urutan kerja yang masuk akal: perbaiki data dan label lebih dulu, tentukan variasi nyata yang ingin ditahan model, pilih transformasi yang menjaga label untuk variasi itu, periksa labelnya dengan pengawas dan mata manusia, lalu ukur pada set uji yang mewakili dunia nyata, dan hanya pertahankan augmentasi yang terbukti membantu."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi atau gambar kecil, generator sintetis kebetulan sama bentuknya dengan data, dan pengawas adalah model linear sederhana. Hasil pada gambar besar, teks nyata, atau data tabular nyata dapat berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: mengevaluasi model pada data sintetis; memakai generator yang bentuknya salah; memakai augmentasi saat uji pada model yang tidak dilatih untuk itu; dan menganggap pengawas yang lemah sebagai bukti bahwa label berubah."),
        tb("Ringkasan pelajaran", "Data sintetis memasukkan asumsi, bukan informasi baru. Augmentasi kelas langka harus sesuai variasi nyata. Augmentasi saat uji butuh model yang tahan. Periksa label dengan pengawas yang kuat dan mata manusia."),
        E("H3-05-3-ex1", "mudah", "Tulis fungsi `kepatuhan_label(asli, setelah)` yang mengembalikan proporsi posisi tempat label sama, dibulatkan tiga desimal, dan `None` bila daftar kosong.", ST("kepatuhan_label", "asli, setelah"), PX("""
assert kepatuhan_label([1, 2, 3, 4], [1, 2, 0, 0]) == 0.5
assert kepatuhan_label([], []) is None
assert kepatuhan_label([1], [1]) == 1.0
"""), "Bagi jumlah yang sama dengan jumlah butir.", X(C1)),
        E("H3-05-3-ex2", "sedang", "Tulis fungsi `augmentasi_minoritas(X, y, k)` yang mengembalikan pasangan `(X2, y2)`: salinan `X` dan `y` ditambah `k` salinan tiap butir kelas minoritas di akhir. Minoritas adalah label yang lebih jarang, dengan label `1` bila seri.", ST("augmentasi_minoritas", "X, y, k"), PX("""
assert augmentasi_minoritas([[1], [2], [3]], [0, 0, 1], 2) == ([[1], [2], [3], [3], [3]], [0, 0, 1, 1, 1])
assert augmentasi_minoritas([[1]], [0], 3) == ([[1]], [0])
assert augmentasi_minoritas([[1], [2]], [0, 1], 1) == ([[1], [2], [2]], [0, 1, 1])
"""), "Tentukan label minoritas dulu.", X(C2)),
        E("H3-05-3-ex3", "sedang", "Tulis fungsi `kebocoran_salinan(id_latih, id_val)` yang menerima identitas gambar asli untuk tiap butir latih dan validasi, dan mengembalikan jumlah butir validasi yang identitasnya juga ada di latih.", ST("kebocoran_salinan", "id_latih, id_val"), PX("""
assert kebocoran_salinan([1, 2, 3], [3, 4, 3]) == 2
assert kebocoran_salinan([], [1]) == 0
assert kebocoran_salinan([1], []) == 0
"""), "Ubah id latih menjadi himpunan.", X(C3)),
        E("H3-05-3-ex4", "menantang", "Tulis fungsi `rata_per_kelas(X, y)` yang mengembalikan kamus dari tiap label, diurutkan menurut label, ke daftar rata rata tiap kolom fitur pada butir berlabel itu, dibulatkan tiga desimal. Daftar kosong menghasilkan kamus kosong.", ST("rata_per_kelas", "X, y"), PX("""
assert rata_per_kelas([[1, 2], [3, 4], [5, 6]], [0, 0, 1]) == {0: [2.0, 3.0], 1: [5.0, 6.0]}
assert rata_per_kelas([], []) == {}
assert rata_per_kelas([[1.0]], [7]) == {7: [1.0]}
"""), "Kelompokkan baris menurut label lalu rata ratakan per kolom.", X(C4)),
    ],
    [
        M("Mengevaluasi model pada data sintetis.", "Evaluasi pada data nyata yang terpisah."),
        M("Memakai augmentasi saat uji pada model yang tidak dilatih untuk tahan.", "Latih dengan transformasi yang sama atau tidak memakai augmentasi saat uji."),
        M("Menganggap pengawas yang lemah sebagai bukti label berubah.", "Lihat sampel langsung dan pakai pengawas yang lebih kuat."),
    ],
    [
        Q("Apa yang sebenarnya ditambahkan data sintetis dari generator yang dipelajari?", ["Asumsi bentuk data, bukan informasi baru", "Label baru yang pasti benar", "Fitur baru", "Lebih banyak kelas"], 0, "Sintetis menutup sekitar tujuh puluh persen jarak karena bentuk Gauss cocok dengan data.", hint="Bentuk generator."),
        Q("Strategi mana yang terbaik untuk kelas langka pada contoh angka sembilan?", ["Duplikat positif", "Geser positif", "Tanpa augmentasi", "Semua sama"], 0, "F1 sekitar nol koma delapan enam sembilan lawan nol koma lima sembilan dua dan nol koma enam satu sembilan.", hint="Bandingkan F1."),
        Q("Mengapa augmentasi saat uji merusak model tanpa augmentasi latih?", ["Versi yang digeser memberi suara salah pada rata rata", "Gambar hilang", "Kelas berubah", "Peluang menjadi satu"], 0, "Akurasi turun dari sekitar nol koma delapan delapan empat ke sekitar nol koma lima sembilan sembilan.", hint="Suara."),
        Q("Mengapa tingkat bertahan geseran satu piksel rendah di contoh, padahal labelnya benar?", ["Pengawas linear tidak tahan geseran", "Label berubah", "Gambar hilang", "Pengawas terlalu kuat"], 0, "Manusia tetap membaca angka itu, jadi yang gagal adalah pengawas.", hint="Pengawas."),
        Q("Bagaimana memeriksa augmentasi dengan baik?", ["Lihat sampel langsung dan pakai pengawas yang kuat", "Percaya angka saja", "Tambah transformasi terus", "Hapus validasi"], 0, "Pengawas yang lemah bisa salah menilai, dan manusia dapat memeriksa seratus sampel dengan cepat.", hint="Mata manusia."),
    ],
    [
        "Data sintetis memasukkan asumsi, bukan informasi baru.",
        "Augmentasi kelas langka harus sesuai variasi nyata.",
        "Augmentasi saat uji butuh model yang dilatih tahan terhadap transformasinya.",
        "Periksa label dengan pengawas yang kuat dan lihat sampel langsung.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 5, "Augmentasi data", 105, [
    "Memilih transformasi yang menjaga label dan meniru variasi nyata",
    "Menerapkan augmentasi pada data tabular dan teks serta mengukur ketahanan",
    "Menilai data sintetis, augmentasi kelas langka, dan pemeriksaan label"
], [l1, l2, l3], video, REF)
