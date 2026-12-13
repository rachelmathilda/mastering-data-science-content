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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("empat ribu titik acak pada petak sepuluh kali sepuluh, label satu bila jarak ke pusat kota kurang dari tiga ditambah derau, rata rata sepuluh ulangan")\nprint("masukan dan model | AUC uji")\nhasil = {"koordinat mentah dengan regresi logistik": [], "jarak ke pusat dengan regresi logistik": [], "sel satu kali satu satu panas dengan regresi logistik": [], "koordinat mentah dengan hutan acak": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        P = r.uniform(0, 10, (n, 2))\n        d = np.hypot(P[:, 0] - 5, P[:, 1] - 5)\n        y = (d + r.normal(0, 0.5, n) < 3).astype(int)\n        return P, y\n    P, y = buat(4000)\n    Pt, yt = buat(4000)\n    hasil["koordinat mentah dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression().fit(P, y).predict_proba(Pt)[:, 1]))\n    f = lambda Q: np.hypot(Q[:, 0] - 5, Q[:, 1] - 5)[:, None]\n    hasil["jarak ke pusat dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression().fit(f(P), y).predict_proba(f(Pt))[:, 1]))\n    g = lambda Q: (np.floor(Q[:, 0]) * 10 + np.floor(Q[:, 1])).astype(int)[:, None]\n    oh = OneHotEncoder(handle_unknown="ignore").fit(g(P))\n    hasil["sel satu kali satu satu panas dengan regresi logistik"].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(oh.transform(g(P)), y).predict_proba(oh.transform(g(Pt)))[:, 1]))\n    hasil["koordinat mentah dengan hutan acak"].append(roc_auc_score(yt, RandomForestClassifier(60, min_samples_leaf=5, random_state=s, n_jobs=1).fit(P, y).predict_proba(Pt)[:, 1]))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("tiga ratus titik acak pada kotak satu derajat kali satu derajat di sekitar lintang tertentu, tetangga terdekat menurut jarak haversine dibandingkan dengan jarak Euclid pada satuan derajat, rata rata dua puluh ulangan")\nprint("lintang | panjang satu derajat bujur dalam km | porsi titik yang tetangga terdekatnya berbeda")\ndef hav(la1, lo1, la2, lo2):\n    p1, p2 = np.radians(la1), np.radians(la2)\n    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(np.radians(lo2 - lo1) / 2) ** 2\n    return 6371.0 * 2 * np.arcsin(np.sqrt(a))\nfor L in (0, 30, 60, 80):\n    beda = []\n    for s in range(20):\n        r = np.random.default_rng(s)\n        la = L + r.uniform(-0.5, 0.5, 300)\n        lo = r.uniform(0, 1, 300)\n        D1 = hav(la[:, None], lo[:, None], la[None, :], lo[None, :])\n        D2 = np.hypot(la[:, None] - la[None, :], lo[:, None] - lo[None, :])\n        np.fill_diagonal(D1, np.inf)\n        np.fill_diagonal(D2, np.inf)\n        beda.append(np.mean(D1.argmin(1) != D2.argmin(1)))\n    print(L, round(float(hav(L, 0, L, 1)), 1), round(float(np.mean(beda)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pengkodean posisi sinus dan kosinus dengan dimensi enam puluh empat, rata rata kemiripan kosinus antara posisi p dan posisi p ditambah jarak, atas lima ratus posisi")\nprint("jarak antar posisi | rata rata kemiripan kosinus")\nd = 64\ndef pe(p):\n    i = np.arange(d // 2)\n    w = 1.0 / 10000 ** (2 * i / d)\n    v = np.zeros((len(p), d))\n    v[:, 0::2] = np.sin(p[:, None] * w)\n    v[:, 1::2] = np.cos(p[:, None] * w)\n    return v\nP = np.arange(500)\nA = pe(P)\nfor j in (1, 2, 4, 8, 16, 32, 64, 128, 256):\n    a, b = A[:500 - j], A[j:]\n    cs = (a * b).sum(1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1))\n    print(j, round(float(cs.mean()), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("lima ribu urutan sepanjang dua belas token dari dua puluh token, label satu bila token nol langsung diikuti token satu, regresi logistik, rata rata sepuluh ulangan")\nprint("masukan | AUC uji")\na, b = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        U = r.integers(0, 20, (n, 12))\n        pos = r.random(n) < 0.5\n        for i in np.where(pos)[0]:\n            j = r.integers(0, 11)\n            U[i, j], U[i, j + 1] = 0, 1\n        y = np.array([int(any(u[k] == 0 and u[k + 1] == 1 for k in range(11))) for u in U])\n        return U, y\n    def bag(U):\n        return np.stack([np.bincount(u, minlength=20) for u in U]).astype(float)\n    def bi(U):\n        M = np.zeros((len(U), 400))\n        for i, u in enumerate(U):\n            for k in range(11):\n                M[i, u[k] * 20 + u[k + 1]] += 1\n        return M\n    U, y = buat(5000)\n    Ut, yt = buat(5000)\n    a.append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(bag(U), y).predict_proba(bag(Ut))[:, 1]))\n    b.append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(bi(U), y).predict_proba(bi(Ut))[:, 1]))\nprint("hitungan token tanpa urutan", round(float(np.mean(a)), 3))\nprint("hitungan pasangan token berurutan", round(float(np.mean(b)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("tiga ratus pengguna dan dua ratus butir, peringkat berasal dari lima faktor laten ditambah derau, dua puluh persen terobservasi, faktorisasi matriks dengan kuadrat terkecil bergantian, RMSE pada peringkat yang disembunyikan, rata rata lima ulangan")\nprint("dimensi embedding | RMSE latih | RMSE uji")\ndef als(R, M, k, lam, r, it=15):\n    nu, ni = R.shape\n    U = r.normal(0, 0.1, (nu, k))\n    V = r.normal(0, 0.1, (ni, k))\n    for _ in range(it):\n        for u in range(nu):\n            idx = M[u]\n            A = V[idx].T @ V[idx] + lam * np.eye(k)\n            U[u] = np.linalg.solve(A, V[idx].T @ R[u, idx])\n        for i in range(ni):\n            idx = M[:, i]\n            A = U[idx].T @ U[idx] + lam * np.eye(k)\n            V[i] = np.linalg.solve(A, U[idx].T @ R[idx, i])\n    return U, V\nfor k in (1, 2, 5, 10, 20):\n    tr, te = [], []\n    for s in range(5):\n        r = np.random.default_rng(s)\n        U0 = r.normal(0, 1, (300, 5))\n        V0 = r.normal(0, 1, (200, 5))\n        R = U0 @ V0.T + r.normal(0, 1, (300, 200))\n        obs = r.random((300, 200)) < 0.2\n        latih = obs & (r.random((300, 200)) < 0.8)\n        uji = obs & ~latih\n        U, V = als(R, latih, k, 1.0, r)\n        P = U @ V.T\n        tr.append(np.sqrt(np.mean((P[latih] - R[latih]) ** 2)))\n        te.append(np.sqrt(np.mean((P[uji] - R[uji]) ** 2)))\n    print(k, round(float(np.mean(tr)), 3), round(float(np.mean(te)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef sesi(r, z, n_sesi, ukuran=8, bobot=None):\n    n_item = len(z)\n    C = np.zeros((n_item, n_item))\n    for _ in range(n_sesi):\n        t = r.normal(0, 1, z.shape[1])\n        a = 2.0 * z @ t\n        if bobot is not None:\n            a = a + np.log(bobot)\n        p = np.exp(a - a.max())\n        p /= p.sum()\n        it = r.choice(n_item, ukuran, replace=False, p=p)\n        for i in it:\n            C[i, it] += 1\n        C[it, it] -= 1\n    return C\ndef ppmi(C):\n    tot = C.sum()\n    pi = C.sum(1, keepdims=True) / tot\n    pj = C.sum(0, keepdims=True) / tot\n    with np.errstate(divide="ignore", invalid="ignore"):\n        m = np.log((C / tot) / (pi * pj))\n    m[~np.isfinite(m)] = 0.0\n    return np.maximum(m, 0.0)\ndef embed(C, d):\n    U, s, Vt = np.linalg.svd(ppmi(C), full_matrices=False)\n    return U[:, :d] * np.sqrt(s[:d])\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("empat ratus butir dengan empat faktor laten, tiga ribu sesi tanpa label membentuk embedding dengan delapan dimensi, hanya enam ratus baris berlabel, regresi logistik, rata rata sepuluh ulangan")\nprint("masukan butir | AUC uji")\na, b = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    z = r.normal(0, 1, (400, 4))\n    C = sesi(r, z, 3000)\n    E = embed(C, 8)\n    def buat(n):\n        k = r.integers(0, 400, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2 * z[k, 0]))).astype(int)\n        return k, y\n    k, y = buat(600)\n    kt, yt = buat(5000)\n    oh = OneHotEncoder(handle_unknown="ignore").fit(k[:, None])\n    a.append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(oh.transform(k[:, None]), y).predict_proba(oh.transform(kt[:, None]))[:, 1]))\n    b.append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(E[k], y).predict_proba(E[kt])[:, 1]))\nprint("satu panas dari nomor butir", round(float(np.mean(a)), 3))\nprint("embedding dari sesi tanpa label", round(float(np.mean(b)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef sesi(r, z, n_sesi, ukuran=8, bobot=None):\n    n_item = len(z)\n    C = np.zeros((n_item, n_item))\n    for _ in range(n_sesi):\n        t = r.normal(0, 1, z.shape[1])\n        a = 2.0 * z @ t\n        if bobot is not None:\n            a = a + np.log(bobot)\n        p = np.exp(a - a.max())\n        p /= p.sum()\n        it = r.choice(n_item, ukuran, replace=False, p=p)\n        for i in it:\n            C[i, it] += 1\n        C[it, it] -= 1\n    return C\ndef ppmi(C):\n    tot = C.sum()\n    pi = C.sum(1, keepdims=True) / tot\n    pj = C.sum(0, keepdims=True) / tot\n    with np.errstate(divide="ignore", invalid="ignore"):\n        m = np.log((C / tot) / (pi * pj))\n    m[~np.isfinite(m)] = 0.0\n    return np.maximum(m, 0.0)\ndef embed(C, d):\n    U, s, Vt = np.linalg.svd(ppmi(C), full_matrices=False)\n    return U[:, :d] * np.sqrt(s[:d])\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("sama dengan percobaan sebelumnya, tetapi dimensi embedding divariasikan, rata rata sepuluh ulangan")\nprint("dimensi embedding | AUC uji")\ndims = (1, 2, 4, 8, 16, 32, 64)\nhasil = {d: [] for d in dims}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    z = r.normal(0, 1, (400, 4))\n    C = sesi(r, z, 3000)\n    def buat(n):\n        k = r.integers(0, 400, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2 * z[k, 0]))).astype(int)\n        return k, y\n    k, y = buat(600)\n    kt, yt = buat(5000)\n    for d in dims:\n        E = embed(C, d)\n        hasil[d].append(roc_auc_score(yt, LogisticRegression(max_iter=1000).fit(E[k], y).predict_proba(E[kt])[:, 1]))\nfor d, v in hasil.items():\n    print(d, round(float(np.mean(v)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef sesi(r, z, n_sesi, ukuran=8, bobot=None):\n    n_item = len(z)\n    C = np.zeros((n_item, n_item))\n    for _ in range(n_sesi):\n        t = r.normal(0, 1, z.shape[1])\n        a = 2.0 * z @ t\n        if bobot is not None:\n            a = a + np.log(bobot)\n        p = np.exp(a - a.max())\n        p /= p.sum()\n        it = r.choice(n_item, ukuran, replace=False, p=p)\n        for i in it:\n            C[i, it] += 1\n        C[it, it] -= 1\n    return C\ndef ppmi(C):\n    tot = C.sum()\n    pi = C.sum(1, keepdims=True) / tot\n    pj = C.sum(0, keepdims=True) / tot\n    with np.errstate(divide="ignore", invalid="ignore"):\n        m = np.log((C / tot) / (pi * pj))\n    m[~np.isfinite(m)] = 0.0\n    return np.maximum(m, 0.0)\ndef embed(C, d):\n    U, s, Vt = np.linalg.svd(ppmi(C), full_matrices=False)\n    return U[:, :d] * np.sqrt(s[:d])\n\nprint("empat ratus butir dengan popularitas yang sangat berbeda, embedding delapan dimensi dari sesi, sepuluh tetangga terdekat dicari dengan hasil kali titik lawan kosinus, kebenaran dari kosinus faktor laten, rata rata sepuluh ulangan")\nprint("ukuran kemiripan | presisi pada sepuluh teratas | rata rata persentil popularitas butir yang ditemukan")\na, b, pa, pb = [], [], [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    z = r.normal(0, 1, (400, 4))\n    w = np.exp(r.normal(0, 1.5, 400))\n    C = sesi(r, z, 3000, bobot=w)\n    E = embed(C, 8)\n    zn = z / np.linalg.norm(z, axis=1, keepdims=True)\n    T = zn @ zn.T\n    np.fill_diagonal(T, -np.inf)\n    benar = np.argsort(-T, 1)[:, :10]\n    En = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-12)\n    pop = np.argsort(np.argsort(C.sum(1))) / 399.0\n    for nama, M, lp, lq in (("titik", E @ E.T, a, pa), ("kosinus", En @ En.T, b, pb)):\n        M = M.copy()\n        np.fill_diagonal(M, -np.inf)\n        top = np.argsort(-M, 1)[:, :10]\n        lp.append(np.mean([len(set(top[i]) & set(benar[i])) / 10 for i in range(400)]))\n        lq.append(pop[top].mean())\nprint("hasil kali titik", round(float(np.mean(a)), 3), round(float(np.mean(pa)), 3))\nprint("kosinus", round(float(np.mean(b)), 3), round(float(np.mean(pb)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef sesi(r, z, n_sesi, ukuran=8, bobot=None):\n    n_item = len(z)\n    C = np.zeros((n_item, n_item))\n    for _ in range(n_sesi):\n        t = r.normal(0, 1, z.shape[1])\n        a = 2.0 * z @ t\n        if bobot is not None:\n            a = a + np.log(bobot)\n        p = np.exp(a - a.max())\n        p /= p.sum()\n        it = r.choice(n_item, ukuran, replace=False, p=p)\n        for i in it:\n            C[i, it] += 1\n        C[it, it] -= 1\n    return C\ndef ppmi(C):\n    tot = C.sum()\n    pi = C.sum(1, keepdims=True) / tot\n    pj = C.sum(0, keepdims=True) / tot\n    with np.errstate(divide="ignore", invalid="ignore"):\n        m = np.log((C / tot) / (pi * pj))\n    m[~np.isfinite(m)] = 0.0\n    return np.maximum(m, 0.0)\ndef embed(C, d):\n    U, s, Vt = np.linalg.svd(ppmi(C), full_matrices=False)\n    return U[:, :d] * np.sqrt(s[:d])\n\nfrom scipy.linalg import orthogonal_procrustes\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("dua embedding dilatih dari dua kumpulan sesi berbeda atas butir yang sama, model dilatih dengan embedding pertama, rata rata sepuluh ulangan")\nprint("embedding yang dipakai saat produksi | kosinus rata rata antar vektor butir yang sama | AUC uji")\nhasil = {"embedding pertama (sama dengan pelatihan)": [], "embedding kedua tanpa penyelarasan": [], "embedding kedua setelah penyelarasan": []}\ncos = {k: [] for k in hasil}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    z = r.normal(0, 1, (400, 4))\n    E1 = embed(sesi(r, z, 3000), 8)\n    E2 = embed(sesi(r, z, 3000), 8)\n    R, _ = orthogonal_procrustes(E2, E1)\n    E3 = E2 @ R\n    def buat(n):\n        k = r.integers(0, 400, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2 * z[k, 0]))).astype(int)\n        return k, y\n    k, y = buat(2000)\n    kt, yt = buat(5000)\n    m = LogisticRegression(max_iter=1000).fit(E1[k], y)\n    for nama, E in (("embedding pertama (sama dengan pelatihan)", E1), ("embedding kedua tanpa penyelarasan", E2), ("embedding kedua setelah penyelarasan", E3)):\n        hasil[nama].append(roc_auc_score(yt, m.predict_proba(E[kt])[:, 1]))\n        cs = (E * E1).sum(1) / (np.linalg.norm(E, axis=1) * np.linalg.norm(E1, axis=1) + 1e-12)\n        cos[nama].append(cs.mean())\nfor k in hasil:\n    print(k, round(float(np.mean(cos[k])), 3), round(float(np.mean(hasil[k])), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef sesi(r, z, n_sesi, ukuran=8, bobot=None):\n    n_item = len(z)\n    C = np.zeros((n_item, n_item))\n    for _ in range(n_sesi):\n        t = r.normal(0, 1, z.shape[1])\n        a = 2.0 * z @ t\n        if bobot is not None:\n            a = a + np.log(bobot)\n        p = np.exp(a - a.max())\n        p /= p.sum()\n        it = r.choice(n_item, ukuran, replace=False, p=p)\n        for i in it:\n            C[i, it] += 1\n        C[it, it] -= 1\n    return C\ndef ppmi(C):\n    tot = C.sum()\n    pi = C.sum(1, keepdims=True) / tot\n    pj = C.sum(0, keepdims=True) / tot\n    with np.errstate(divide="ignore", invalid="ignore"):\n        m = np.log((C / tot) / (pi * pj))\n    m[~np.isfinite(m)] = 0.0\n    return np.maximum(m, 0.0)\ndef embed(C, d):\n    U, s, Vt = np.linalg.svd(ppmi(C), full_matrices=False)\n    return U[:, :d] * np.sqrt(s[:d])\n\nfrom sklearn.linear_model import LogisticRegression, Ridge\nfrom sklearn.metrics import roc_auc_score\nprint("empat ratus butir, tiga ratus dua puluh pertama punya sesi dan delapan puluh terakhir baru tanpa sesi, atribut butir adalah faktor laten ditambah derau, AUC hanya pada baris butir baru, rata rata sepuluh ulangan")\nprint("cara mengisi embedding butir baru | AUC pada butir baru")\nhasil = {"vektor nol": [], "rata rata embedding butir lama": [], "regresi dari atribut ke embedding": [], "model langsung dari atribut": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    z = r.normal(0, 1, (400, 4))\n    atr = z + r.normal(0, 0.5, (400, 4))\n    C = sesi(r, z[:320], 3000)\n    E = np.zeros((400, 8))\n    E[:320] = embed(C, 8)\n    def buat(n, lo, hi):\n        k = r.integers(lo, hi, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-2 * z[k, 0]))).astype(int)\n        return k, y\n    k, y = buat(2000, 0, 320)\n    kt, yt = buat(5000, 320, 400)\n    m = LogisticRegression(max_iter=1000).fit(E[k], y)\n    rg = Ridge(1.0).fit(atr[:320], E[:320])\n    cand = {"vektor nol": np.zeros((400, 8)), "rata rata embedding butir lama": np.tile(E[:320].mean(0), (400, 1)), "regresi dari atribut ke embedding": rg.predict(atr)}\n    for nama, F in cand.items():\n        p = m.predict_proba(F[kt])[:, 1]\n        hasil[nama].append(roc_auc_score(yt, p) if len(set(np.round(p, 9))) > 1 else 0.5)\n    md = LogisticRegression(max_iter=1000).fit(atr[k], y)\n    hasil["model langsung dari atribut"].append(roc_auc_score(yt, md.predict_proba(atr[kt])[:, 1]))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\ndef sesi(r, z, n_sesi, ukuran=8, bobot=None):\n    n_item = len(z)\n    C = np.zeros((n_item, n_item))\n    for _ in range(n_sesi):\n        t = r.normal(0, 1, z.shape[1])\n        a = 2.0 * z @ t\n        if bobot is not None:\n            a = a + np.log(bobot)\n        p = np.exp(a - a.max())\n        p /= p.sum()\n        it = r.choice(n_item, ukuran, replace=False, p=p)\n        for i in it:\n            C[i, it] += 1\n        C[it, it] -= 1\n    return C\ndef ppmi(C):\n    tot = C.sum()\n    pi = C.sum(1, keepdims=True) / tot\n    pj = C.sum(0, keepdims=True) / tot\n    with np.errstate(divide="ignore", invalid="ignore"):\n        m = np.log((C / tot) / (pi * pj))\n    m[~np.isfinite(m)] = 0.0\n    return np.maximum(m, 0.0)\ndef embed(C, d):\n    U, s, Vt = np.linalg.svd(ppmi(C), full_matrices=False)\n    return U[:, :d] * np.sqrt(s[:d])\n\nprint("embedding enam belas dimensi atas empat ratus butir, sepuluh tetangga terdekat menurut kosinus pada angka desimal penuh dibandingkan dengan pada angka yang dikuantisasi, rata rata sepuluh ulangan")\nprint("ketelitian | bit per angka | porsi sepuluh tetangga yang sama | ukuran tabel relatif")\ndef top(E):\n    En = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-12)\n    M = En @ En.T\n    np.fill_diagonal(M, -np.inf)\n    return np.argsort(-M, 1)[:, :10]\nhasil = {32: [], 8: [], 4: [], 2: []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    z = r.normal(0, 1, (400, 4))\n    E = embed(sesi(r, z, 3000), 16)\n    ref = top(E)\n    for bit in hasil:\n        if bit == 32:\n            Q = E\n        else:\n            lv = 2 ** (bit - 1) - 1\n            sk = np.abs(E).max() / lv\n            Q = np.round(E / sk).clip(-lv, lv) * sk\n        t = top(Q)\n        hasil[bit].append(np.mean([len(set(t[i]) & set(ref[i])) / 10 for i in range(400)]))\nfor bit, v in hasil.items():\n    print(bit, round(float(np.mean(v)), 3), round(bit / 32, 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import OneHotEncoder\nfrom sklearn.metrics import roc_auc_score\nprint("tiga ribu titik latih pada petak seratus kali seratus, peluang label berubah mulus menurut lokasi, satu panas atas sel dengan jumlah sel per sisi berbeda, rata rata sepuluh ulangan")\nprint("sel per sisi | porsi titik uji pada sel tanpa data latih | AUC uji")\nfor m in (2, 5, 10, 20, 50, 100):\n    tak, au = [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n):\n            P = r.uniform(0, 100, (n, 2))\n            p = 1 / (1 + np.exp(-3 * np.sin(P[:, 0] / 15) * np.cos(P[:, 1] / 15)))\n            return P, (r.random(n) < p).astype(int)\n        P, y = buat(3000)\n        Pt, yt = buat(10000)\n        g = lambda Q: (np.minimum((Q[:, 0] / (100 / m)).astype(int), m - 1) * m + np.minimum((Q[:, 1] / (100 / m)).astype(int), m - 1))[:, None]\n        oh = OneHotEncoder(handle_unknown="ignore").fit(g(P))\n        mod = LogisticRegression(max_iter=1000).fit(oh.transform(g(P)), y)\n        au.append(roc_auc_score(yt, mod.predict_proba(oh.transform(g(Pt)))[:, 1]))\n        lihat = set(map(tuple, g(P)))\n        tak.append(np.mean([tuple(c) not in lihat for c in g(Pt)]))\n    print(m, round(float(np.mean(tak)), 3), round(float(np.mean(au)), 3))\n'

A1 = """
def jarak_haversine(lat1, lon1, lat2, lon2):
    import math
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return round(6371.0 * 2 * math.asin(math.sqrt(a)), 1)
"""
A2 = """
def sel_grid(lat, lon, ukuran):
    import math
    return (math.floor(lat / ukuran), math.floor(lon / ukuran))
"""
A3 = """
def kodekan_posisi(pos, i, d):
    import math
    k = i - (i % 2)
    sudut = pos / 10000 ** (k / d)
    return round(math.sin(sudut) if i % 2 == 0 else math.cos(sudut), 3)
"""
A4 = """
def ada_bigram(urutan, a, b):
    return any(x == a and y == b for x, y in zip(urutan, urutan[1:]))
"""
B1 = """
def rata_embedding(daftar_id, tabel):
    v = [tabel[i] for i in daftar_id if i in tabel]
    if not v:
        return None
    return [round(sum(k) / len(v), 3) for k in zip(*v)]
"""
B2 = """
def kemiripan_kosinus(u, v):
    import math
    nu = math.sqrt(sum(a * a for a in u))
    nv = math.sqrt(sum(b * b for b in v))
    if nu == 0 or nv == 0:
        return None
    return round(sum(a * b for a, b in zip(u, v)) / (nu * nv), 3)
"""
B3 = """
def tetangga_terdekat(q, tabel, k):
    import math
    nq = math.sqrt(sum(a * a for a in q))
    hasil = []
    for i, v in enumerate(tabel):
        nv = math.sqrt(sum(b * b for b in v))
        if nv == 0 or nq == 0:
            continue
        hasil.append((-sum(a * b for a, b in zip(q, v)) / (nq * nv), i))
    hasil.sort()
    return [i for _, i in hasil[:max(k, 0)]]
"""
B4 = """
def rmse_terobservasi(prediksi, nyata, mask):
    import math
    d = [(p - n) ** 2 for p, n, m in zip(prediksi, nyata, mask) if m]
    if not d:
        return None
    return round(math.sqrt(sum(d) / len(d)), 3)
"""
C1 = """
def kuantisasi_int(v, skala, bit):
    lv = 2 ** (bit - 1) - 1
    return [max(-lv, min(lv, round(x / skala))) for x in v]
"""
C2 = """
def ukuran_tabel_bita(n, d, bit):
    return n * d * bit // 8
"""
C3 = """
def isi_dingin(id_butir, tabel, rata):
    return tabel[id_butir] if id_butir in tabel else rata
"""
C4 = """
def selaras_tanda(u, v):
    if sum(a * b for a, b in zip(u, v)) < 0:
        return [-b for b in v]
    return list(v)
"""

l1 = lesson(
    "H4-03-1",
    "Fitur posisi: koordinat, jarak di bumi, sel grid, posisi dalam urutan, dan urutan token",
    35,
    [
        "Mengubah koordinat mentah menjadi fitur yang dapat dipakai model",
        "Menghitung jarak di bumi dengan benar dan memahami kesalahan jarak derajat",
        "Memahami pengkodean posisi sinus dan kosinus untuk urutan",
        "Menangkap urutan token dengan pasangan token"
    ],
    [
        tb("Posisi sebagai fitur", "Banyak data punya posisi: lokasi di peta, letak kata dalam kalimat, urutan klik dalam sesi. Memasukkan posisi apa adanya jarang berhasil, karena model tidak tahu bahwa dua angka koordinat bersama membentuk titik, atau bahwa kata kedua berkaitan dengan kata pertama. Pelajaran ini membahas cara mengubah posisi menjadi fitur."),
        tb("Koordinat mentah", "Lintang dan bujur adalah dua angka biasa bagi model linear. Bila label bergantung pada jarak ke suatu titik, seperti pusat kota, hubungannya berupa lingkaran di peta, dan tidak ada kombinasi linear dua koordinat yang dapat menggambarnya."),
        CC(X1, "Kode membuat empat ribu titik acak pada petak sepuluh kali sepuluh. Label satu bila jarak ke pusat kota kurang dari tiga ditambah derau. Empat pendekatan dibandingkan: koordinat mentah dengan regresi logistik, jarak ke pusat, sel satu kali satu dengan satu panas, dan koordinat mentah dengan hutan acak, rata rata sepuluh ulangan.", "fitur_koordinat.py"),
        tb("Membaca koordinat", "Koordinat mentah dengan regresi logistik memberi AUC sekitar nol koma lima nol satu, setara kebetulan. Fitur jarak ke pusat memberi sekitar nol koma sembilan tujuh delapan. Sel satu kali satu dengan satu panas memberi sekitar nol koma sembilan enam enam, dan hutan acak pada koordinat mentah sekitar nol koma sembilan tujuh satu."),
        tb("Tiga cara menangani koordinat", "Cara pertama adalah fitur rekayasa yang memuat pengetahuan, seperti jarak ke pusat atau ke fasilitas terdekat. Cara kedua adalah sel grid yang membuat model belajar nilai tiap sel. Cara ketiga memakai model yang dapat memotong ruang, seperti pohon. Fitur rekayasa paling hemat data bila kita tahu apa yang penting."),
        tb("Jarak di bumi", "Lintang dan bujur adalah sudut, bukan jarak. Satu derajat lintang selalu sekitar seratus sebelas kilometer, tetapi satu derajat bujur menyusut mendekati kutub. Jarak Euclid pada satuan derajat karena itu salah, dan kesalahannya membesar dengan lintang. Rumus haversine menghitung jarak sepanjang permukaan bola."),
        CC(X2, "Kode mengambil tiga ratus titik acak pada kotak satu derajat di sekitar lintang tertentu. Tetangga terdekat menurut haversine dibandingkan dengan menurut jarak Euclid pada satuan derajat. Panjang satu derajat bujur dalam kilometer juga dicetak, rata rata dua puluh ulangan.", "jarak_derajat.py"),
        tb("Membaca jarak derajat", "Di khatulistiwa, satu derajat bujur sekitar seratus sebelas koma dua kilometer dan tetangga terdekat hampir selalu sama. Di lintang tiga puluh, panjangnya sekitar sembilan puluh enam koma tiga kilometer dan sekitar lima persen titik berbeda tetangga. Di lintang enam puluh, sekitar lima puluh lima koma enam kilometer dan sekitar dua puluh empat koma lima persen berbeda. Di lintang delapan puluh, sekitar sembilan belas koma tiga kilometer dan lebih dari separuh berbeda."),
        tb("Aturan jarak", "Pakai haversine, atau ubah koordinat ke proyeksi dalam meter, sebelum menghitung jarak atau memakai model berbasis jarak. Untuk wilayah kecil dekat khatulistiwa, kesalahan derajat kecil. Untuk negara yang membentang jauh dari khatulistiwa atau data di lintang tinggi, kesalahannya tidak boleh diabaikan."),
        tb("Sel grid dan ukuran sel", "Sel grid mengubah titik menjadi kategori. Ukuran sel adalah pilihan: sel besar kehilangan detail, sel kecil membuat banyak sel hanya berisi sedikit titik. Pelajaran ketiga mengukur kompromi ini. Sistem seperti geohash adalah sel bersarang dengan ukuran berbeda untuk tiap panjang kode."),
        tb("Posisi dalam urutan", "Dalam teks atau sesi klik, posisi adalah indeks dalam urutan. Model yang menerima semua token sekaligus, seperti transformer, tidak tahu urutan kecuali kita menambahkannya. Pengkodean posisi sinus dan kosinus memberi tiap posisi vektor dari gelombang dengan frekuensi berbeda."),
        CC(X3, "Kode membuat pengkodean posisi sinus dan kosinus berdimensi enam puluh empat, lalu menghitung rata rata kemiripan kosinus antara posisi p dan posisi p ditambah jarak, atas lima ratus posisi.", "pengkodean_posisi.py"),
        tb("Membaca pengkodean posisi", "Posisi bersebelahan sangat mirip, sekitar nol koma sembilan enam enam. Kemiripan turun menjadi sekitar nol koma delapan delapan empat pada jarak dua, nol koma tujuh empat delapan pada jarak empat, dan sekitar nol koma enam pada jarak enam belas sampai tiga puluh dua. Pada jarak seratus dua puluh delapan sekitar nol koma dua delapan empat."),
        tb("Arti pengkodean posisi", "Kemiripan menurun seiring jarak tetapi tidak monoton: pada jarak dua ratus lima puluh enam sekitar nol koma tiga lima empat, lebih tinggi daripada pada jarak seratus dua puluh delapan. Itu akibat banyak gelombang berfrekuensi berbeda. Pengkodean ini memberi tanda jarak relatif yang cukup halus, dan tidak perlu dipelajari dari data."),
        tb("Urutan token", "Untuk model sederhana pada teks atau sesi, ada cara yang lebih langsung: hitung pasangan token yang berurutan. Pasangan seperti token nol diikuti token satu menyimpan urutan lokal yang hilang bila token hanya dihitung sebagai kantong."),
        CC(X4, "Kode membuat lima ribu urutan dua belas token dari dua puluh token. Label satu bila token nol langsung diikuti token satu. Regresi logistik dibandingkan pada hitungan token tanpa urutan dan hitungan pasangan token berurutan, rata rata sepuluh ulangan.", "pasangan_token.py"),
        tb("Membaca pasangan token", "Hitungan token tanpa urutan memberi AUC sekitar nol koma sembilan nol dua, karena label hanya mungkin satu bila kedua token ada, sehingga kehadiran keduanya sudah memberi petunjuk. Hitungan pasangan token berurutan memberi satu koma nol nol nol, karena fitur itu persis aturan labelnya."),
        tb("Hati hati dengan contoh bersih", "Angka sempurna pada contoh ini terjadi karena labelnya sendiri aturan tentang pasangan token. Pada data nyata, urutan membawa sinyal yang lebih halus. Pelajarannya adalah arah: kantong token kehilangan urutan, pasangan token menyimpannya, dan selisihnya diukur dengan membandingkan keduanya pada validasi yang jujur."),
        tb("Mengatur ledakan fitur", "Pasangan token berlipat ganda: dua puluh token menghasilkan empat ratus pasangan, dan kosakata ribuan menghasilkan jutaan. Batasi dengan membuang pasangan jarang, memakai hashing seperti pada pelajaran berikutnya, atau beralih ke embedding. Pada praktiknya model modern mempelajari representasi urutan, tetapi fitur pasangan sering menjadi baseline yang kuat."),
        tb("Posisi relatif dan absolut", "Posisi absolut berarti nomor indeks, sedangkan posisi relatif berarti jarak antar dua elemen. Untuk banyak masalah, jarak relatif lebih penting daripada nomor indeks, karena pola yang sama dapat muncul di awal maupun di akhir urutan. Fitur seperti jarak antar dua token atau selang waktu antar klik menangkap hal itu."),
        tb("Fitur jarak yang bermakna", "Jarak mentah ke pusat kota hanyalah satu contoh. Fitur lokasi yang sering berguna antara lain jarak ke fasilitas terdekat, jumlah tempat serupa dalam radius tertentu, dan kepadatan titik di sekitar. Fitur seperti itu menyandi pengetahuan tentang dunia dan membantu model dengan data sedikit, tetapi perlu dihitung dengan jarak yang benar."),
        tb("Privasi lokasi", "Koordinat yang tepat dapat mengidentifikasi seseorang. Sebelum dipakai sebagai fitur, pertimbangkan membulatkan koordinat atau memakai sel yang cukup besar. Sel juga membuat fitur lebih stabil, karena titik yang bergeser sedikit tetap berada di sel yang sama dan mendapat nilai fitur yang sama."),
        tb("Batas grid", "Sel grid memotong ruang di garis yang sembarang. Dua titik yang berdekatan tetapi berseberangan garis sel mendapat fitur yang sama sekali berbeda. Untuk mengurangi efek itu, gunakan dua grid yang digeser setengah sel, atau gabungkan fitur grid dengan fitur jarak yang mulus."),
        tb("Menguji fitur posisi", "Fitur posisi mudah bocor lewat pembagian data: titik yang berdekatan di peta cenderung mirip, sehingga pembagian acak membuat data uji berada di dekat data latih. Bila produksi akan melihat wilayah baru, bagi data menurut wilayah atau sel besar, seperti pada pembagian per grup di modul sebelumnya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan bentuk label yang saya tetapkan, misalnya lingkaran di peta dan aturan pasangan token. Kemiripan pada pengkodean posisi dihitung untuk dimensi enam puluh empat saja. Pada data nyata, hubungan posisi dengan label lebih bercampur."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memasukkan lintang dan bujur mentah pada model linear; memakai jarak Euclid pada satuan derajat; membiarkan model tanpa informasi urutan menerima urutan sebagai kantong; dan membuat pasangan token tanpa membatasi jumlahnya."),
        tb("Ringkasan pelajaran", "Koordinat mentah perlu diubah menjadi jarak atau sel agar berguna bagi model linear. Jarak di bumi dihitung dengan haversine. Pengkodean posisi memberi tanda jarak relatif pada urutan. Pasangan token menyimpan urutan lokal."),
        E("H4-03-1-ex1", "mudah", "Tulis fungsi `jarak_haversine(lat1, lon1, lat2, lon2)` yang mengembalikan jarak dalam kilometer dengan jari jari bumi `6371.0`, dibulatkan satu desimal. Impor `math` di dalam fungsi.", ST("jarak_haversine", "lat1, lon1, lat2, lon2"), PX("""
assert jarak_haversine(0, 0, 0, 0) == 0.0
assert jarak_haversine(0, 0, 0, 1) == 111.2
assert jarak_haversine(60, 0, 60, 1) == 55.6
assert jarak_haversine(-6.2, 106.8, -7.25, 112.75) == 667.3
"""), "Ubah derajat ke radian lalu pakai rumus a dan arcsin.", X(A1)),
        E("H4-03-1-ex2", "sedang", "Tulis fungsi `sel_grid(lat, lon, ukuran)` yang mengembalikan tuple `(lantai lat / ukuran, lantai lon / ukuran)` sebagai bilangan bulat. Impor `math` di dalam fungsi.", ST("sel_grid", "lat, lon, ukuran"), PX("""
assert sel_grid(1.5, 2.5, 1.0) == (1, 2)
assert sel_grid(-0.5, 0.5, 1.0) == (-1, 0)
assert sel_grid(10, 10, 5) == (2, 2)
assert sel_grid(-6.2, 106.8, 0.5) == (-13, 213)
"""), "Pakai math.floor agar nilai negatif benar.", X(A2)),
        E("H4-03-1-ex3", "sedang", "Tulis fungsi `kodekan_posisi(pos, i, d)` yang mengembalikan elemen indeks `i` dari pengkodean posisi sinus dan kosinus berdimensi `d`. Dengan `k = i - (i % 2)` dan sudut `pos / 10000 ** (k / d)`, indeks genap memakai sinus dan indeks ganjil memakai kosinus, dibulatkan tiga desimal.", ST("kodekan_posisi", "pos, i, d"), PX("""
assert kodekan_posisi(0, 0, 4) == 0.0
assert kodekan_posisi(0, 1, 4) == 1.0
assert kodekan_posisi(1, 0, 4) == 0.841
assert kodekan_posisi(2, 2, 4) == 0.02
assert kodekan_posisi(2, 3, 4) == 1.0
"""), "Pasangan indeks genap dan ganjil memakai sudut yang sama.", X(A3)),
        E("H4-03-1-ex4", "menantang", "Tulis fungsi `ada_bigram(urutan, a, b)` yang mengembalikan `True` bila elemen `a` langsung diikuti elemen `b` pada `urutan`.", ST("ada_bigram", "urutan, a, b"), PX("""
assert ada_bigram([3, 0, 1, 5], 0, 1) is True
assert ada_bigram([1, 0], 0, 1) is False
assert ada_bigram([], 0, 1) is False
assert ada_bigram([0, 0, 1], 0, 1) is True
"""), "Periksa pasangan tetangga dengan zip.", X(A4)),
    ],
    [
        M("Memasukkan lintang dan bujur mentah pada model linear.", "Buat fitur jarak ke titik penting atau sel grid."),
        M("Memakai jarak Euclid pada satuan derajat.", "Pakai haversine atau proyeksi dalam meter."),
        M("Menerima urutan sebagai kantong token pada masalah yang bergantung urutan.", "Tambahkan pasangan token atau pengkodean posisi."),
    ],
    [
        Q("Mengapa koordinat mentah gagal pada regresi logistik untuk contoh pusat kota?", ["Label berbentuk lingkaran sehingga tidak ada garis lurus yang memisahkan", "Koordinat terlalu kecil", "Model terlalu kuat", "Label acak"], 0, "AUC sekitar nol koma lima nol satu lawan sekitar nol koma sembilan tujuh delapan dengan fitur jarak ke pusat.", hint="Bentuk label."),
        Q("Mengapa jarak Euclid pada satuan derajat salah di lintang tinggi?", ["Satu derajat bujur menyusut mendekati kutub", "Derajat tidak bisa dijumlah", "Lintang tidak ada", "Bumi datar"], 0, "Di lintang delapan puluh satu derajat bujur sekitar sembilan belas koma tiga kilometer dan lebih dari separuh tetangga terdekat berbeda.", hint="Bujur."),
        Q("Apa yang diberikan pengkodean posisi sinus dan kosinus?", ["Tanda posisi dan jarak relatif tanpa dipelajari dari data", "Label otomatis", "Skala fitur", "Kategori baru"], 0, "Kemiripan turun dari sekitar nol koma sembilan enam enam pada jarak satu ke sekitar nol koma dua delapan empat pada jarak seratus dua puluh delapan.", hint="Frekuensi berbeda."),
        Q("Mengapa kantong token masih mendapat AUC sekitar nol koma sembilan nol dua pada contoh pasangan?", ["Label hanya mungkin satu bila kedua token hadir", "Kantong menyimpan urutan", "Data bocor", "Model tak butuh fitur"], 0, "Pasangan berurutan memberi satu koma nol nol nol karena fiturnya persis aturan label.", hint="Kehadiran saja sudah memberi petunjuk."),
        Q("Apa risiko fitur pasangan token?", ["Jumlah fitur berlipat ganda dengan ukuran kosakata", "Kehilangan urutan", "Skor turun", "Tidak dapat dihitung"], 0, "Dua puluh token menghasilkan empat ratus pasangan.", hint="Kuadrat."),
    ],
    [
        "Koordinat mentah perlu diubah menjadi jarak atau sel agar berguna bagi model linear.",
        "Jarak di bumi dihitung dengan haversine, bukan jarak derajat.",
        "Pengkodean posisi memberi tanda jarak relatif pada urutan.",
        "Pasangan token menyimpan urutan lokal.",
    ],
    [],
)

l2 = lesson(
    "H4-03-2",
    "Embedding: faktorisasi matriks, embedding dari sesi, dimensi, dan pencarian tetangga",
    35,
    [
        "Menjelaskan embedding sebagai vektor padat yang dipelajari",
        "Memilih dimensi embedding dengan data uji",
        "Memakai embedding dari data tanpa label untuk membantu data berlabel sedikit",
        "Mencari tetangga dengan kosinus dan memahami bias popularitas"
    ],
    [
        tb("Apa itu embedding", "Embedding adalah vektor padat dengan beberapa puluh angka yang mewakili sebuah objek, seperti pengguna, butir, atau kata. Vektor itu dipelajari dari data sehingga objek yang mirip mendapat vektor yang berdekatan. Satu panas memperlakukan semua kategori sebagai berjarak sama, sedangkan embedding membawa kemiripan."),
        tb("Dua cara mendapatkannya", "Embedding dapat dilatih langsung untuk tugas, seperti pada faktorisasi matriks dan jaringan saraf, atau dibangun dari data tanpa label, seperti pasangan objek yang muncul bersama. Pelajaran ini memakai dua cara itu dengan numpy dan sklearn saja, tanpa kerangka jaringan saraf."),
        tb("Faktorisasi matriks", "Pada data peringkat pengguna terhadap butir, kita mencari vektor untuk tiap pengguna dan tiap butir sehingga hasil kali titiknya mendekati peringkat yang teramati. Kuadrat terkecil bergantian menyelesaikannya dengan menetapkan satu sisi lalu memecahkan sisi lainnya secara bergantian."),
        CC(Y1, "Kode membuat tiga ratus pengguna dan dua ratus butir dengan peringkat dari lima faktor laten ditambah derau. Dua puluh persen peringkat terobservasi dan sebagian disembunyikan. Faktorisasi dengan dimensi embedding berbeda dinilai dengan RMSE pada peringkat tersembunyi, rata rata lima ulangan.", "faktorisasi_matriks.py"),
        tb("Membaca dimensi", "Dimensi satu memberi RMSE uji sekitar dua koma dua enam lima dan dimensi dua sekitar dua koma nol enam dua. Dimensi lima, yang sama dengan jumlah faktor sebenarnya, memberi sekitar satu koma satu enam empat, terbaik. Dimensi sepuluh naik ke sekitar satu koma empat sembilan dan dimensi dua puluh ke sekitar satu koma tujuh satu lima."),
        tb("Pelatihan lawan uji", "RMSE latih terus turun, dari sekitar dua koma nol tujuh sembilan pada dimensi satu menjadi sekitar nol koma dua empat lima pada dimensi dua puluh. Selisihnya dengan RMSE uji adalah ciri overfitting: dimensi yang terlalu besar menghafal derau. Dimensi embedding harus dipilih dengan data yang disembunyikan, bukan dengan galat latih."),
        tb("Embedding dari sesi", "Bila tidak ada peringkat tetapi ada sesi, yaitu kumpulan butir yang muncul bersama, kita dapat menghitung seberapa sering dua butir muncul bersama. Matriks hitungan itu diubah menjadi informasi bersama positif titik demi titik, lalu didekomposisi dengan SVD. Hasilnya embedding tanpa satu label pun."),
        tb("Mengapa embedding membantu data berlabel sedikit", "Misalkan label hanya ada untuk sedikit baris, tetapi sesi tanpa label berlimpah. Satu panas untuk nomor butir hanya dapat belajar dari baris butir itu sendiri. Embedding dari sesi menaruh butir yang mirip berdekatan, sehingga label satu butir ikut menginformasikan butir lain."),
        CC(Y2, "Kode membuat empat ratus butir dengan empat faktor laten dan tiga ribu sesi tanpa label. Embedding delapan dimensi dibangun dari sesi. Hanya enam ratus baris berlabel, dengan peluang label bergantung pada faktor laten. Regresi logistik dengan satu panas dibandingkan dengan embedding pada lima ribu baris uji, rata rata sepuluh ulangan.", "embedding_sesi.py"),
        tb("Membaca embedding sesi", "Satu panas dari nomor butir memberi AUC sekitar nol koma tujuh dua enam. Embedding dari sesi tanpa label memberi sekitar nol koma delapan tiga empat. Kenaikan lebih dari sepuluh poin berasal dari data tanpa label yang tidak dipakai satu panas."),
        tb("Memilih dimensi", "Pada pengaturan yang sama, kita dapat memvariasikan dimensi embedding. Dimensi terlalu kecil tidak menampung struktur, dimensi terlalu besar menambah derau dan parameter yang harus dipelajari dari baris berlabel yang sedikit."),
        CC(Y3, "Kode mengulang percobaan sebelumnya dengan dimensi embedding satu, dua, empat, delapan, enam belas, tiga puluh dua, dan enam puluh empat, rata rata sepuluh ulangan.", "dimensi_embedding.py"),
        tb("Membaca dimensi embedding", "Dimensi satu memberi AUC sekitar nol koma lima tiga delapan, dua sekitar nol koma enam tiga tujuh, dan empat sekitar nol koma tujuh lima lima. Dimensi delapan memberi sekitar nol koma delapan tiga empat dan dimensi enam belas sekitar nol koma delapan tiga dua. Setelah itu menurun pelan, ke sekitar nol koma delapan dua delapan pada tiga puluh dua dan sekitar nol koma delapan satu sembilan pada enam puluh empat."),
        tb("Pola yang umum", "Kurvanya naik tajam lalu mendatar dan melandai turun. Dimensi sebenarnya dari data pada simulasi adalah empat, tetapi dimensi delapan terbaik karena embedding dari sesi bercampur derau. Pada data nyata tidak ada dimensi benar yang diketahui, sehingga dimensi dipilih lewat validasi dan sering cukup di antara belasan sampai ratusan."),
        tb("Mencari tetangga", "Pemakaian embedding yang paling umum adalah mencari butir paling mirip. Ukuran kemiripan yang dipilih berpengaruh: hasil kali titik dipengaruhi panjang vektor, sedangkan kosinus hanya melihat arah. Butir populer cenderung memiliki vektor panjang, sehingga hasil kali titik cenderung menaruh butir populer di atas."),
        CC(Y4, "Kode membuat empat ratus butir dengan popularitas yang sangat berbeda dan embedding delapan dimensi dari sesi. Sepuluh tetangga dicari dengan hasil kali titik dan dengan kosinus, lalu presisi terhadap tetangga sebenarnya dari kosinus faktor laten dan rata rata persentil popularitas hasil dilaporkan, rata rata sepuluh ulangan.", "pencarian_tetangga.py"),
        tb("Membaca pencarian", "Hasil kali titik memberi presisi sekitar nol koma dua tiga lima dan persentil popularitas hasil sekitar nol koma tujuh delapan delapan. Kosinus memberi presisi sekitar nol koma tiga satu empat dan persentil sekitar nol koma lima tujuh dua. Kosinus lebih tepat dan kurang bias terhadap butir populer, walaupun tetap sedikit condong ke populer."),
        tb("Arti hasil pencarian", "Presisi di bawah satu pada kedua ukuran wajar, karena embedding dibangun dari sesi berderau dan kebenaran ditentukan dari faktor laten. Yang penting adalah perbandingan: kosinus menang pada kedua ukuran. Untuk rekomendasi, bias popularitas dapat mengurangi keragaman dan perlu dipantau."),
        tb("Memakai embedding sebagai fitur", "Embedding dapat dipakai sebagai masukan model lain, dirata ratakan untuk mewakili sekumpulan butir, atau dipakai langsung untuk mencari kemiripan. Rata rata vektor dari beberapa butir adalah cara sederhana mewakili sesi atau pengguna. Latihan di akhir pelajaran meminta kamu menulis rata rata itu dan kosinus."),
        tb("Pelatihan embedding bersama tugas", "Embedding juga dapat dilatih bersama model untuk tugas akhir, seperti lapisan embedding pada jaringan saraf. Pendekatan itu menyesuaikan vektor langsung dengan label, tetapi butuh banyak baris berlabel dan kerangka jaringan saraf. Embedding dari data tanpa label lebih murah dan sering menjadi titik awal yang baik sebelum investasi yang lebih besar."),
        tb("Menilai kualitas embedding", "Embedding tidak punya skor tunggal. Nilailah lewat tugas turunan, seperti AUC pada model yang memakainya, lewat pencarian tetangga yang dapat dibaca manusia, atau lewat pemeriksaan pada kelompok yang diketahui. Embedding yang tampak bagus pada tugas satu belum tentu baik pada tugas lain, jadi uji pada tugas yang akan dijalankan."),
        tb("Embedding dan kategori jarang", "Butir yang jarang muncul pada sesi mendapat embedding yang berisik karena datanya sedikit. Pantau jumlah kemunculan tiap butir dan perlakukan butir jarang seperti kategori baru, dengan cadangan yang aman. Pelajaran ketiga membahas butir tanpa sesi sama sekali."),
        tb("Ukuran dan biaya", "Tabel embedding berukuran jumlah butir dikali dimensi. Untuk jutaan butir dan ratusan dimensi, tabel itu memakan memori besar dan menjadi bagian dari biaya produksi. Pilihan dimensi karena itu bukan hanya soal akurasi, tetapi juga soal memori dan kecepatan pencarian, yang dibahas lagi pada pelajaran berikutnya."),
        tb("Pembelajaran dari contoh simulasi", "Percobaan di pelajaran ini sengaja memakai struktur laten yang diketahui supaya hasilnya dapat dinilai. Pada data nyata struktur itu tidak diketahui dan embedding hanya dapat dinilai lewat tugas. Kebiasaan yang dapat dibawa adalah selalu membandingkan embedding dengan baseline sederhana seperti satu panas pada data uji yang sama."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan struktur laten yang saya tetapkan, ukuran kecil, dan embedding dari SVD sederhana. Embedding nyata dilatih dari data jauh lebih besar dengan jaringan saraf. Angka di sini hanya menunjukkan arah, bukan besarnya pada data nyata."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih dimensi dari galat latih; mengabaikan data tanpa label yang dapat membentuk embedding; memakai hasil kali titik untuk mencari tetangga tanpa memikirkan popularitas; dan menganggap embedding tidak perlu dievaluasi."),
        tb("Ringkasan pelajaran", "Embedding membawa kemiripan yang tidak dimiliki satu panas. Dimensi dipilih dengan data tersembunyi. Embedding dari data tanpa label membantu saat label sedikit. Kosinus mengurangi bias popularitas dibanding hasil kali titik."),
        E("H4-03-2-ex1", "mudah", "Tulis fungsi `rata_embedding(daftar_id, tabel)` yang mengembalikan rata rata vektor pada `tabel` untuk tiap id di `daftar_id`, dibulatkan tiga desimal per elemen. Id yang tidak ada di `tabel` dilewati dan bila tidak ada satu pun, kembalikan `None`.", ST("rata_embedding", "daftar_id, tabel"), PX("""
assert rata_embedding([1, 2], {1: [1.0, 2.0], 2: [3.0, 4.0]}) == [2.0, 3.0]
assert rata_embedding([9], {1: [1.0]}) is None
assert rata_embedding([], {}) is None
assert rata_embedding([1, 9], {1: [1.0, 2.0]}) == [1.0, 2.0]
"""), "Kumpulkan vektor yang ada lalu rata ratakan per posisi dengan zip.", X(B1)),
        E("H4-03-2-ex2", "sedang", "Tulis fungsi `kemiripan_kosinus(u, v)` yang mengembalikan kosinus sudut antara dua vektor, dibulatkan tiga desimal, dan `None` bila salah satu panjangnya nol. Impor `math` di dalam fungsi.", ST("kemiripan_kosinus", "u, v"), PX("""
assert kemiripan_kosinus([1, 0], [0, 1]) == 0.0
assert kemiripan_kosinus([1, 1], [2, 2]) == 1.0
assert kemiripan_kosinus([0, 0], [1, 1]) is None
assert kemiripan_kosinus([1, 0], [-1, 0]) == -1.0
"""), "Bagi hasil kali titik dengan hasil kali panjang.", X(B2)),
        E("H4-03-2-ex3", "sedang", "Tulis fungsi `tetangga_terdekat(q, tabel, k)` yang mengembalikan indeks `k` vektor pada daftar `tabel` dengan kosinus tertinggi terhadap `q`, diurutkan menurun dan pada kosinus sama menurut indeks naik. Vektor dengan panjang nol dilewati. Impor `math` di dalam fungsi.", ST("tetangga_terdekat", "q, tabel, k"), PX("""
assert tetangga_terdekat([1, 0], [[0, 1], [1, 0.1], [2, 0], [0, 0]], 2) == [2, 1]
assert tetangga_terdekat([0, 0], [[1, 1]], 1) == []
assert tetangga_terdekat([1, 0], [], 3) == []
assert tetangga_terdekat([1, 0], [[1, 0], [1, 0]], 1) == [0]
"""), "Urutkan pasangan kosinus negatif dan indeks.", X(B3)),
        E("H4-03-2-ex4", "menantang", "Tulis fungsi `rmse_terobservasi(prediksi, nyata, mask)` yang mengembalikan akar rata rata kuadrat selisih hanya pada posisi dengan `mask` benar, dibulatkan tiga desimal, atau `None` bila tidak ada posisi. Impor `math` di dalam fungsi.", ST("rmse_terobservasi", "prediksi, nyata, mask"), PX("""
assert rmse_terobservasi([1, 2, 3], [1, 4, 3], [True, True, False]) == 1.414
assert rmse_terobservasi([1], [2], [False]) is None
assert rmse_terobservasi([], [], []) is None
assert rmse_terobservasi([0, 0], [3, 4], [True, True]) == 3.536
"""), "Kumpulkan kuadrat selisih pada posisi yang mask-nya benar.", X(B4)),
    ],
    [
        M("Memilih dimensi embedding dari galat latih.", "Pilih dengan data yang disembunyikan."),
        M("Memakai hasil kali titik untuk mencari tetangga tanpa memikirkan popularitas.", "Pakai kosinus atau normalkan vektor."),
        M("Mengabaikan data tanpa label yang dapat membentuk embedding.", "Bangun embedding dari sesi atau pasangan yang muncul bersama."),
    ],
    [
        Q("Dimensi embedding mana terbaik pada faktorisasi matriks contoh?", ["Lima, sama dengan jumlah faktor sebenarnya", "Satu", "Dua puluh", "Sepuluh"], 0, "RMSE uji terendah, sekitar satu koma satu enam empat, pada dimensi lima; dimensi dua puluh sekitar satu koma tujuh satu lima.", hint="Lihat RMSE uji."),
        Q("Mengapa RMSE latih tidak cocok memilih dimensi?", ["Ia terus turun karena model menghafal derau", "Ia selalu naik", "Ia tidak dapat dihitung", "Ia sama dengan RMSE uji"], 0, "RMSE latih turun sampai sekitar nol koma dua empat lima pada dimensi dua puluh sementara RMSE uji naik.", hint="Overfitting."),
        Q("Mengapa embedding dari sesi membantu saat label hanya enam ratus baris?", ["Butir mirip berdekatan sehingga label satu butir menginformasikan yang lain", "Embedding menambah label", "Sesi punya label", "Satu panas tidak bisa dilatih"], 0, "AUC sekitar nol koma delapan tiga empat lawan sekitar nol koma tujuh dua enam dengan satu panas.", hint="Berbagi informasi."),
        Q("Apa kelemahan hasil kali titik untuk mencari tetangga?", ["Cenderung menaruh butir populer di atas", "Terlalu lambat", "Menghasilkan bilangan negatif", "Tidak dapat dihitung"], 0, "Persentil popularitas hasil sekitar nol koma tujuh delapan delapan dengan hasil kali titik dan sekitar nol koma lima tujuh dua dengan kosinus.", hint="Panjang vektor."),
        Q("Bagaimana kurva AUC terhadap dimensi embedding pada contoh sesi?", ["Naik tajam sampai dimensi delapan lalu melandai turun", "Naik terus", "Turun terus", "Tidak berubah"], 0, "AUC sekitar nol koma delapan tiga empat pada dimensi delapan dan sekitar nol koma delapan satu sembilan pada enam puluh empat.", hint="Tidak monoton."),
    ],
    [
        "Embedding membawa kemiripan yang tidak dimiliki satu panas.",
        "Dimensi embedding dipilih dengan data tersembunyi.",
        "Embedding dari data tanpa label membantu saat label sedikit.",
        "Kosinus mengurangi bias popularitas dibanding hasil kali titik.",
    ],
    [],
)

l3 = lesson(
    "H4-03-3",
    "Embedding dan posisi di produksi: versi embedding, butir baru, kuantisasi, dan ukuran sel",
    35,
    [
        "Menjelaskan mengapa embedding dari dua pelatihan tidak dapat dicampur",
        "Menangani butir baru yang belum punya embedding",
        "Mengukur biaya kuantisasi terhadap kualitas pencarian",
        "Memilih ukuran sel grid dengan data tersembunyi"
    ],
    [
        tb("Embedding adalah artefak model", "Embedding yang dilatih ulang adalah artefak baru, bukan versi yang lebih segar dari artefak lama. Model hilir yang dilatih dengan satu embedding bergantung pada koordinat tepat embedding itu. Pelajaran ini membahas empat masalah produksi: versi embedding, butir baru, ukuran tabel, dan resolusi sel posisi."),
        tb("Dua pelatihan, dua ruang", "Embedding dari dua pelatihan atas data yang sama dapat berbeda rotasi atau tanda tiap dimensi, karena SVD dan faktorisasi lain tidak menentukan arah sumbu secara unik. Dua vektor untuk butir yang sama bisa berlawanan tanda dan keduanya benar."),
        CC(Z1, "Kode membangun dua embedding dari dua kumpulan sesi atas butir yang sama. Regresi logistik dilatih dengan embedding pertama, lalu diuji dengan embedding pertama, embedding kedua tanpa penyelarasan, dan embedding kedua setelah penyelarasan rotasi dengan Procrustes, rata rata sepuluh ulangan.", "versi_embedding.py"),
        tb("Membaca versi embedding", "Dengan embedding pertama, kosinus rata rata antar vektor sama dengan sekitar nol koma sembilan sembilan delapan dan AUC sekitar nol koma delapan tiga lima. Dengan embedding kedua tanpa penyelarasan, kosinusnya hanya sekitar nol koma dua dua enam dan AUC jatuh ke sekitar nol koma empat tujuh, bahkan di bawah kebetulan. Setelah penyelarasan, kosinus sekitar nol koma tujuh lima dua dan AUC kembali sekitar nol koma delapan tiga lima."),
        tb("Arti hasil versi", "AUC di bawah kebetulan menunjukkan tanda dimensi yang terbalik, dan model memberi prediksi yang berlawanan. Karena itu, embedding tidak boleh diganti tanpa melatih ulang model hilir, atau tanpa menyelaraskan ruangnya. Model dan embedding harus disimpan, diberi versi, dan dikerahkan sebagai satu pasangan."),
        tb("Penyelarasan", "Penyelarasan memerlukan butir yang sama pada dua embedding, lalu mencari rotasi yang paling mendekatkan keduanya. Kosinus setelah penyelarasan hanya sekitar nol koma tujuh lima dua pada contoh ini, tidak satu, karena dua embedding dibangun dari sesi berbeda dan berisik. Pada latihan di akhir pelajaran kamu menulis langkah kecil yang membalik tanda vektor agar searah."),
        tb("Butir baru", "Butir yang baru ditambahkan belum muncul pada sesi, sehingga tidak punya embedding. Pada produksi ini umum: produk baru, pengguna baru, artikel baru. Model hilir yang tidak menangani kasus ini memberi prediksi konstan atau galat."),
        CC(Z2, "Kode membangun embedding dari sesi untuk tiga ratus dua puluh butir pertama, sedangkan delapan puluh butir terakhir tidak punya sesi. Atribut tiap butir adalah faktor laten ditambah derau. Empat cara mengisi embedding butir baru dibandingkan pada baris butir baru: vektor nol, rata rata embedding butir lama, regresi dari atribut ke embedding, dan model langsung dari atribut, rata rata sepuluh ulangan.", "butir_baru.py"),
        tb("Membaca butir baru", "Vektor nol dan rata rata embedding memberi AUC sekitar nol koma lima, tepat kebetulan, karena semua butir baru mendapat vektor yang sama. Regresi dari atribut ke embedding memberi sekitar nol koma delapan satu sembilan, sama dengan model yang langsung memakai atribut."),
        tb("Arti hasil butir baru", "Fitur yang menjelaskan butir tanpa sejarah, seperti atribut atau deskripsi, adalah satu satunya sumber informasi bagi butir baru. Pada contoh ini regresi ke ruang embedding tidak lebih baik daripada memakai atribut langsung, jadi kerumitannya belum terbayar. Nilainya muncul bila model hilir juga memakai fitur lain dari embedding."),
        tb("Strategi butir baru", "Tetapkan sebelumnya: jalur terpisah untuk butir yang belum punya embedding, pemantauan porsinya, dan jadwal membangun embedding setelah sesi cukup terkumpul. Butir baru tanpa strategi akan diam diam menerima prediksi yang sama dengan butir lain yang tidak dikenal."),
        tb("Ukuran tabel dan kuantisasi", "Tabel embedding besar dapat dikecilkan dengan kuantisasi: menyimpan tiap angka dengan lebih sedikit bit. Penghematannya langsung, tetapi pencarian tetangga menjadi kurang tepat. Pertanyaannya, berapa bit yang cukup."),
        CC(Z3, "Kode membangun embedding enam belas dimensi atas empat ratus butir. Tetangga terdekat menurut kosinus pada angka penuh dibandingkan dengan pada angka yang dikuantisasi ke delapan, empat, dan dua bit. Porsi sepuluh tetangga yang sama dan ukuran tabel relatif dilaporkan, rata rata sepuluh ulangan.", "kuantisasi.py"),
        tb("Membaca kuantisasi", "Delapan bit mempertahankan sekitar sembilan puluh delapan koma enam persen tetangga dengan ukuran seperempat. Empat bit mempertahankan sekitar tujuh puluh sembilan koma dua persen dengan ukuran seperdelapan. Dua bit hanya sekitar sembilan koma tiga persen, tidak berguna."),
        tb("Memilih ketelitian", "Delapan bit hampir tidak mengubah kualitas pencarian sambil memangkas ukuran tiga perempat, sehingga pilihan awal yang masuk akal. Empat bit perlu diuji pada tugas nyata, sedangkan dua bit pada contoh ini merusak pencarian. Selalu ukur pada tugas, jangan menebak dari jumlah bit."),
        tb("Resolusi sel posisi", "Masalah posisi serupa muncul pada sel grid. Sel besar kehilangan detail dan sel kecil menyisakan banyak sel tanpa data latih. Pelajaran pertama menyebut kompromi ini, dan percobaan berikut mengukurnya."),
        CC(Z4, "Kode membuat tiga ribu titik latih pada petak seratus kali seratus dengan peluang label yang berubah mulus menurut lokasi. Satu panas atas sel dengan jumlah sel per sisi dua sampai seratus dipakai, lalu porsi titik uji pada sel tanpa data latih dan AUC uji dilaporkan, rata rata sepuluh ulangan.", "ukuran_sel.py"),
        tb("Membaca ukuran sel", "Dengan dua sel per sisi AUC hanya sekitar nol koma lima empat empat, karena detail hilang. Dengan lima sel per sisi sekitar nol koma tujuh enam, dengan sepuluh sekitar nol koma tujuh sembilan empat, terbaik, dan dengan dua puluh sekitar nol koma tujuh tujuh satu. Dengan lima puluh sel per sisi, tiga puluh persen titik uji jatuh pada sel tanpa data latih dan AUC turun ke sekitar nol koma enam enam lima, dan dengan seratus sel per sisi sekitar tujuh puluh empat persen dengan AUC sekitar nol koma lima tujuh satu."),
        tb("Arti ukuran sel", "Kurvanya berbentuk bukit. Sel kecil menghasilkan banyak titik uji di sel yang belum pernah dilihat, dan titik itu mendapat prediksi konstan. Pilihan ukuran sel harus dibuat dengan data tersembunyi, dan hasilnya bergantung pada jumlah data latih dan kehalusan fungsinya."),
        tb("Sel bertingkat", "Cara praktis adalah memakai beberapa resolusi sekaligus, misalnya sel besar dan sel kecil, supaya sel kecil yang kosong dapat bersandar pada sel besar. Embedding sel juga dapat dilatih dari data tanpa label, seperti yang dilakukan embedding butir pada pelajaran dua."),
        tb("Menyimpan skala kuantisasi", "Kuantisasi memerlukan skala yang dipakai untuk mengubah angka menjadi bilangan bulat dan sebaliknya. Skala itu bagian dari artefak dan harus disimpan bersama tabel. Skala yang berbeda antar versi membuat vektor lama dan baru tidak dapat dibandingkan walaupun bit sama."),
        tb("Pencarian tetangga skala besar", "Untuk jutaan butir, membandingkan satu kueri dengan semua vektor terlalu lambat, sehingga dipakai indeks pencarian hampiran yang menukar sedikit ketepatan dengan kecepatan. Ukur ketepatan itu seperti mengukur kuantisasi: bandingkan sepuluh tetangga hasil hampiran dengan hasil pencarian penuh pada sampel kueri."),
        tb("Pemantauan embedding", "Pantau juga distribusi embedding di produksi: rata rata panjang vektor, porsi butir tanpa embedding, dan kemiripan antar versi. Perubahan mendadak pada angka angka itu sering lebih cepat terlihat daripada penurunan metrik bisnis, dan menunjukkan bahwa embedding atau data sesinya berubah."),
        tb("Uji kompatibilitas versi", "Sebelum menggantikan embedding, jalankan uji kompatibilitas: ambil sampel butir, hitung vektor dari versi lama dan baru, dan bandingkan kosinus setelah penyelarasan. Bila kosinus rendah, model hilir perlu dilatih ulang, dan penggantian harus dilakukan bersamaan dengan model."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi: struktur laten, fungsi lokasi, dan ukuran tabel saya tetapkan. Hasil kuantisasi bergantung pada sebaran angka embedding dan pada empat ratus butir, dan pada tabel yang jauh lebih besar bisa berbeda. Hasil butir baru juga bergantung pada seberapa informatif atribut."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: mengganti embedding tanpa melatih ulang atau menyelaraskan model hilir; memberi butir baru vektor nol tanpa strategi; memilih jumlah bit kuantisasi tanpa mengukur pada tugas; dan memilih ukuran sel dari galat latih."),
        tb("Ringkasan pelajaran", "Embedding dan model hilir dikerahkan sebagai pasangan berversi. Butir baru memerlukan jalur dan fitur sendiri. Kuantisasi delapan bit hemat dan tepat pada contoh ini. Ukuran sel dipilih dengan data tersembunyi."),
        E("H4-03-3-ex1", "mudah", "Tulis fungsi `kuantisasi_int(v, skala, bit)` yang membagi tiap nilai `v` dengan `skala`, membulatkan dengan `round`, lalu memotong ke selang `-lv` sampai `lv` dengan `lv = 2 ** (bit - 1) - 1`.", ST("kuantisasi_int", "v, skala, bit"), PX("""
assert kuantisasi_int([0.5, -1.0, 3.0], 0.25, 4) == [2, -4, 7]
assert kuantisasi_int([0.1], 1.0, 8) == [0]
assert kuantisasi_int([300.0], 1.0, 8) == [127]
assert kuantisasi_int([], 1.0, 4) == []
"""), "Potong dengan min dan max setelah membulatkan.", X(C1)),
        E("H4-03-3-ex2", "sedang", "Tulis fungsi `ukuran_tabel_bita(n, d, bit)` yang mengembalikan ukuran tabel dalam byte untuk `n` butir, `d` dimensi, dan `bit` bit per angka, sebagai `n * d * bit // 8`.", ST("ukuran_tabel_bita", "n, d, bit"), PX("""
assert ukuran_tabel_bita(1000, 16, 32) == 64000
assert ukuran_tabel_bita(1000, 16, 8) == 16000
assert ukuran_tabel_bita(10, 3, 4) == 15
"""), "Hitung bit total lalu bagi delapan.", X(C2)),
        E("H4-03-3-ex3", "sedang", "Tulis fungsi `isi_dingin(id_butir, tabel, rata)` yang mengembalikan `tabel[id_butir]` bila id ada pada kamus `tabel`, dan `rata` bila tidak.", ST("isi_dingin", "id_butir, tabel, rata"), PX("""
assert isi_dingin(1, {1: [1, 2]}, [0, 0]) == [1, 2]
assert isi_dingin(5, {1: [1, 2]}, [0, 0]) == [0, 0]
assert isi_dingin(0, {}, [9]) == [9]
"""), "Periksa keanggotaan id pada kamus.", X(C3)),
        E("H4-03-3-ex4", "menantang", "Tulis fungsi `selaras_tanda(u, v)` yang mengembalikan salinan `v` bila hasil kali titik `u` dan `v` tidak negatif, dan `v` dengan semua elemen dibalik tandanya bila negatif.", ST("selaras_tanda", "u, v"), PX("""
assert selaras_tanda([1, 0], [-1, 0]) == [1, 0]
assert selaras_tanda([1, 1], [1, 0]) == [1, 0]
assert selaras_tanda([0, 0], [3, 4]) == [3, 4]
assert selaras_tanda([1, 2], [-2, -1]) == [2, 1]
"""), "Hitung hasil kali titik dulu.", X(C4)),
    ],
    [
        M("Mengganti embedding tanpa melatih ulang atau menyelaraskan model hilir.", "Kerahkan embedding dan model sebagai pasangan berversi."),
        M("Memberi butir baru vektor nol tanpa strategi.", "Sediakan jalur dan fitur sendiri untuk butir tanpa sejarah."),
        M("Memilih jumlah bit kuantisasi tanpa mengukur pada tugas.", "Ukur pencarian atau AUC pada tugas nyata."),
    ],
    [
        Q("Mengapa AUC jatuh di bawah kebetulan pada embedding kedua tanpa penyelarasan?", ["Tanda atau rotasi dimensi berbeda sehingga prediksi berbalik", "Data hilang", "Label berubah", "Model terlalu besar"], 0, "AUC sekitar nol koma empat tujuh dengan kosinus rata rata hanya sekitar nol koma dua dua enam.", hint="Sumbu tidak unik."),
        Q("Mengapa vektor nol buruk untuk butir baru?", ["Semua butir baru mendapat prediksi yang sama", "Terlalu besar", "Tidak dapat disimpan", "Menambah label"], 0, "AUC sekitar nol koma lima, tepat kebetulan.", hint="Tidak ada pembeda."),
        Q("Berapa bit kuantisasi yang aman pada contoh ini?", ["Delapan bit", "Dua bit", "Satu bit", "Tidak ada"], 0, "Delapan bit mempertahankan sekitar nol koma sembilan delapan enam tetangga dengan ukuran seperempat; dua bit hanya sekitar nol koma nol sembilan tiga.", hint="Hampir tidak ada kehilangan."),
        Q("Mengapa AUC turun saat sel terlalu kecil?", ["Banyak titik uji jatuh pada sel tanpa data latih", "Sel terlalu besar", "Label berubah", "Model tidak linear"], 0, "Pada seratus sel per sisi sekitar tujuh puluh empat persen titik uji berada di sel tanpa data latih.", hint="Sel kosong."),
        Q("Bagaimana embedding sebaiknya dikerahkan?", ["Sebagai pasangan berversi dengan model hilir", "Terpisah dari model", "Diganti tiap hari", "Tanpa versi"], 0, "Model hilir bergantung pada koordinat tepat embedding tempat ia dilatih.", hint="Artefak."),
    ],
    [
        "Embedding dan model hilir dikerahkan sebagai pasangan berversi.",
        "Butir baru memerlukan jalur dan fitur sendiri.",
        "Kuantisasi delapan bit hemat dan tepat pada contoh ini.",
        "Ukuran sel posisi dipilih dengan data tersembunyi.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 4"}]
write_module("H4", 3, "Fitur posisi dan embedding", 105, [
    "Mengubah koordinat dan urutan menjadi fitur yang berguna",
    "Membangun dan menilai embedding, termasuk dimensi dan pencarian tetangga",
    "Menjalankan embedding dan fitur posisi di produksi dengan versi, butir baru, kuantisasi, dan ukuran sel"
], [l1, l2, l3], video, REF)
