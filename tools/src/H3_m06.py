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

X1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nd = 5\nprint("tiga puluh bulan, seribu butir per bulan, hubungan fitur dan label stabil sampai bulan enam belas lalu bergeser makin cepat, regresi logistik, rata rata sepuluh ulangan")\nprint("cara membagi | estimasi akurasi | akurasi sebenarnya pada bulan dua puluh lima sampai tiga puluh")\nA, B = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    w0 = r.normal(0, 1, d)\n    w1 = r.normal(0, 1, d)\n    X = r.normal(0, 1, (30000, d))\n    bulan = np.repeat(np.arange(30), 1000)\n    w = w0[None, :] + (np.maximum(bulan[:, None] - 16, 0) / 13.0) * 5.0 * w1[None, :]\n    y = ((X * w).sum(1) + r.normal(0, 1.0, 30000) > 0).astype(int)\n    depl = bulan >= 24\n    ada = np.flatnonzero(bulan < 24)\n    p = r.permutation(ada)\n    tr, te = p[:18000], p[18000:]\n    m = LogisticRegression(max_iter=500).fit(X[tr], y[tr])\n    A.append((m.score(X[te], y[te]), m.score(X[depl], y[depl])))\n    tr = np.flatnonzero(bulan < 18)\n    te = np.flatnonzero((bulan >= 18) & (bulan < 24))\n    m = LogisticRegression(max_iter=500).fit(X[tr], y[tr])\n    B.append((m.score(X[te], y[te]), m.score(X[depl], y[depl])))\nprint("acak", *[round(float(x), 3) for x in np.mean(A, axis=0)])\nprint("menurut waktu", *[round(float(x), 3) for x in np.mean(B, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import GroupKFold, KFold, cross_val_score\nprint("tiga ratus pengguna dengan dua puluh baris masing masing, label bergantung pada efek pengguna, hutan acak, rata rata lima ulangan")\nprint("cara membagi | akurasi")\na, g, b = [], [], []\nfor s in range(5):\n    r = np.random.default_rng(s)\n    u = 300\n    pusat = r.normal(0, 2, (u, 5))\n    efek = r.normal(0, 1, u)\n    def buat(n_u, pusat, efek):\n        X = np.repeat(pusat, 20, axis=0) + r.normal(0, 0.5, (n_u * 20, 5))\n        y = (np.repeat(efek, 20) + r.normal(0, 0.8, n_u * 20) > 0).astype(int)\n        return X, y, np.repeat(np.arange(n_u), 20)\n    X, y, grup = buat(u, pusat, efek)\n    m = RandomForestClassifier(20, random_state=s, n_jobs=1)\n    a.append(cross_val_score(m, X, y, cv=KFold(5, shuffle=True, random_state=s)).mean())\n    g.append(cross_val_score(m, X, y, cv=GroupKFold(5), groups=grup).mean())\n    Xn, yn, _ = buat(300, r.normal(0, 2, (300, 5)), r.normal(0, 1, 300))\n    b.append(m.fit(X, y).score(Xn, yn))\nprint("validasi silang acak", round(float(np.mean(a)), 3))\nprint("validasi silang per pengguna", round(float(np.mean(g)), 3))\nprint("pengguna baru sungguhan", round(float(np.mean(b)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_classification\nfrom sklearn.ensemble import RandomForestClassifier\nprint("seribu butir unik dengan sinyal lemah, sebagian digandakan dengan noise kecil, hutan acak, rata rata sepuluh ulangan")\nprint("porsi duplikat | akurasi uji bila membagi baris | akurasi uji bila membagi per butir asli | akurasi pada butir baru sungguhan")\nfor frac in [0.0, 0.1, 0.3, 0.5]:\n    a, b, c = [], [], []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        X, y = make_classification(n_samples=6000, n_features=10, n_informative=3, n_redundant=0, class_sep=0.5, flip_y=0.15, random_state=s)\n        Xu, yu, Xn, yn = X[:1000], y[:1000], X[1000:], y[1000:]\n        k = int(frac * 1000 / (1 - frac)) if frac else 0\n        src = r.integers(0, 1000, k)\n        Xd = np.vstack([Xu, Xu[src] + r.normal(0, 0.01, (k, 10))])\n        yd = np.concatenate([yu, yu[src]])\n        idd = np.concatenate([np.arange(1000), src])\n        p = r.permutation(len(yd))\n        c0 = int(0.7 * len(p))\n        m = RandomForestClassifier(60, random_state=s, n_jobs=1).fit(Xd[p[:c0]], yd[p[:c0]])\n        a.append(m.score(Xd[p[c0:]], yd[p[c0:]]))\n        ut = r.permutation(1000)\n        trn = np.isin(idd, ut[:700])\n        m = RandomForestClassifier(60, random_state=s, n_jobs=1).fit(Xd[trn], yd[trn])\n        b.append(m.score(Xd[~trn], yd[~trn]))\n        c.append(m.score(Xn, yn))\n    print(frac, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3), round(float(np.mean(c)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nprint("deret waktu AR satu, fitur sepuluh nilai terakhir, label tanda rata rata sepuluh langkah berikut, hutan acak dalam, rata rata sepuluh ulangan")\nprint("cara membagi | akurasi uji")\ndef deret(r, n):\n    z = np.zeros(n + 25)\n    e = r.normal(0, 1, n + 25)\n    for t in range(1, n + 25):\n        z[t] = 0.9 * z[t - 1] + e[t]\n    X = np.array([z[t - 10:t] for t in range(10, n + 10)])\n    y = np.array([z[t:t + 10].mean() > z[t - 1] for t in range(10, n + 10)]).astype(int)\n    return X, y\nhasil = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    X, y = deret(r, 3000)\n    Xn, yn = deret(r, 3000)\n    n = len(y)\n    c = int(0.7 * n)\n    def uji(tr, te, nama):\n        m = RandomForestClassifier(60, min_samples_leaf=1, random_state=s, n_jobs=1).fit(X[tr], y[tr])\n        hasil.setdefault(nama, []).append(m.score(X[te], y[te]))\n        if nama == "kronologis dengan celah sepuluh":\n            hasil.setdefault("deret baru sungguhan", []).append(m.score(Xn, yn))\n    p = r.permutation(n)\n    uji(p[:c], p[c:], "acak")\n    uji(np.arange(c), np.arange(c, n), "kronologis tanpa celah")\n    uji(np.arange(c - 10), np.arange(c, n), "kronologis dengan celah sepuluh")\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(61)\nacc = 0.85\nprint("akurasi sebenarnya nol koma delapan lima, dua ribu pengulangan set uji")\nprint("ukuran uji | simpangan baku taksiran simulasi | rumus akar p kali satu kurang p dibagi n | lebar selang sembilan puluh lima persen (rumus)")\nfor n in [100, 500, 2000, 10000]:\n    est = r.binomial(n, acc, 2000) / n\n    teori = math.sqrt(acc * (1 - acc) / n)\n    print(n, round(float(est.std()), 4), round(teori, 4), round(2 * 1.96 * teori, 4))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_classification\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import KFold, RepeatedKFold, cross_val_score, train_test_split\nprint("dua ratus butir, regresi logistik, sebaran taksiran akurasi dari empat puluh pengacakan berbeda, lima dataset")\nprint("metode | simpangan baku taksiran antar pengacakan (rata rata lima dataset)")\nres = {"satu bagian uji dua puluh persen": [], "validasi silang lima lipatan": [], "validasi silang sepuluh lipatan": [], "lima kali ulang lima lipatan": []}\nfor s in range(5):\n    X, y = make_classification(n_samples=200, n_features=15, n_informative=5, class_sep=0.8, flip_y=0.1, random_state=s)\n    m = LogisticRegression(max_iter=500)\n    a, b, c, e = [], [], [], []\n    for k in range(40):\n        Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.2, random_state=k)\n        a.append(m.fit(Xa, ya).score(Xb, yb))\n        b.append(cross_val_score(m, X, y, cv=KFold(5, shuffle=True, random_state=k)).mean())\n        c.append(cross_val_score(m, X, y, cv=KFold(10, shuffle=True, random_state=k)).mean())\n        e.append(cross_val_score(m, X, y, cv=RepeatedKFold(n_splits=5, n_repeats=5, random_state=k)).mean())\n    for nama, v in zip(res, [a, b, c, e]):\n        res[nama].append(float(np.std(v)))\nfor nama, v in res.items():\n    print(nama, round(float(np.mean(v)), 4))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nprint("lima ratus butir, empat puluh fitur dengan sinyal lemah, seratus konfigurasi berupa subset acak lima fitur, regresi logistik, rata rata dua puluh ulangan")\nprint("ukuran validasi | skor validasi konfigurasi terbaik | skor uji konfigurasi yang sama | skor uji konfigurasi terbaik sungguhan")\nfor nv in [100, 300]:\n    a, b, c = [], [], []\n    for s in range(20):\n        r = np.random.default_rng(s)\n        w = np.zeros(40)\n        w[:8] = 0.35\n        def buat(n):\n            X = r.normal(0, 1, (n, 40))\n            y = (X @ w + r.normal(0, 1, n) > 0).astype(int)\n            return X, y\n        Xa, ya = buat(200)\n        Xv, yv = buat(nv)\n        Xt, yt = buat(20000)\n        cfg = [r.choice(40, 5, replace=False) for _ in range(100)]\n        sv, st = [], []\n        for f in cfg:\n            m = LogisticRegression(max_iter=300).fit(Xa[:, f], ya)\n            sv.append(m.score(Xv[:, f], yv))\n            st.append(m.score(Xt[:, f], yt))\n        i = int(np.argmax(sv))\n        a.append(sv[i])\n        b.append(st[i])\n        c.append(max(st))\n    print(nv, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3), round(float(np.mean(c)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(64)\nprint("label acak tanpa sinyal, set uji dua ratus butir, N penebak acak, ambil yang terbaik pada set uji lalu uji pada set baru, lima ratus ulangan")\nprint("N percobaan | akurasi terbaik pada set yang dipakai berulang | akurasi pada set baru")\nn = 200\nfor N in [1, 10, 100, 1000]:\n    a, b = [], []\n    for _ in range(500):\n        y = r.integers(0, 2, n)\n        tebak = r.integers(0, 2, (N, n))\n        acc = (tebak == y).mean(axis=1)\n        i = int(np.argmax(acc))\n        a.append(acc[i])\n        yb = r.integers(0, 2, n)\n        b.append(float((tebak[i] == yb).mean()))\n    print(N, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import cross_val_predict\nprint("validasi adversarial: pengklasifikasi membedakan butir latih dari butir uji, sepuluh fitur, dua fitur pertama bergeser pada set uji")\nprint("besar pergeseran | AUC pengklasifikasi (lima lipatan) | dua fitur dengan koefisien mutlak terbesar")\nr = np.random.default_rng(71)\nfor g in [0.0, 0.2, 0.5, 1.0]:\n    Xa = r.normal(0, 1, (3000, 10))\n    Xb = r.normal(0, 1, (3000, 10))\n    Xb[:, :2] += g\n    X = np.vstack([Xa, Xb])\n    y = np.r_[np.zeros(3000), np.ones(3000)]\n    p = cross_val_predict(LogisticRegression(max_iter=500), X, y, cv=5, method="predict_proba")[:, 1]\n    m = LogisticRegression(max_iter=500).fit(X, y)\n    top = np.argsort(-np.abs(m.coef_[0]))[:2]\n    print(g, round(float(roc_auc_score(y, p)), 3), sorted(int(t) for t in top))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.model_selection import KFold\nprint("dua ratus butir, target sangat miring, lima lipatan, dua ratus ulangan")\nprint("cara membagi | simpangan baku rata rata target antar lipatan | simpangan baku R kuadrat antar lipatan")\nr = np.random.default_rng(72)\nres = {"acak": ([], []), "stratifikasi dari lima kuantil": ([], [])}\nfor s in range(200):\n    X = r.normal(0, 1, (200, 3))\n    y = np.exp(0.8 * X[:, 0] + 0.5 * r.normal(0, 1, 200))\n    urut = np.argsort(y)\n    kel = np.empty(200, dtype=int)\n    for q in range(5):\n        kel[urut[q * 40:(q + 1) * 40]] = q\n    lip_a = np.empty(200, dtype=int)\n    for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=s).split(X)):\n        lip_a[te] = i\n    lip_b = np.empty(200, dtype=int)\n    for q in range(5):\n        idx = r.permutation(np.flatnonzero(kel == q))\n        for j, t in enumerate(idx):\n            lip_b[t] = j % 5\n    for nama, lip in [("acak", lip_a), ("stratifikasi dari lima kuantil", lip_b)]:\n        mu, r2 = [], []\n        for i in range(5):\n            te = lip == i\n            m = LinearRegression().fit(X[~te], y[~te])\n            mu.append(y[te].mean())\n            r2.append(m.score(X[te], y[te]))\n        res[nama][0].append(np.std(mu))\n        res[nama][1].append(np.std(r2))\nfor nama, (a, b) in res.items():\n    print(nama, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_classification\nfrom sklearn.linear_model import LogisticRegression\nprint("dua ribu butir, dua puluh fitur, regresi logistik, dua ratus pengacakan")\nprint("porsi uji | butir latih | akurasi sebenarnya model (data baru) | simpangan baku taksiran dari set uji")\nX, y = make_classification(n_samples=52000, n_features=20, n_informative=6, class_sep=0.7, flip_y=0.05, random_state=3)\nXb, yb = X[2000:], y[2000:]\nX, y = X[:2000], y[:2000]\nfor f in [0.1, 0.2, 0.3, 0.5, 0.8]:\n    est, tru = [], []\n    for s in range(200):\n        r = np.random.default_rng(s)\n        p = r.permutation(2000)\n        nt = int(f * 2000)\n        te, tr = p[:nt], p[nt:]\n        m = LogisticRegression(max_iter=500).fit(X[tr], y[tr])\n        est.append(m.score(X[te], y[te]))\n        if s < 40:\n            tru.append(m.score(Xb, yb))\n    print(f, 2000 - int(f * 2000), round(float(np.mean(tru)), 3), round(float(np.std(est)), 4))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nimport hashlib\nprint("sepuluh ribu butir pada versi satu, tiap versi menambah dua ribu butir baru, dua puluh persen untuk uji")\nprint("versi | butir uji versi satu yang masih uji (acak ulang) | yang masuk latih (acak ulang) | masih uji (hash) | masuk latih (hash)")\ndef bucket(i):\n    return int(hashlib.md5(str(i).encode()).hexdigest(), 16) % 100\nr = np.random.default_rng(81)\nuji1 = None\nids1 = np.arange(10000)\nuji1_acak = set(r.choice(ids1, 2000, replace=False).tolist())\nuji1_hash = {int(i) for i in ids1 if bucket(i) < 20}\nfor v in [2, 3, 4]:\n    ids = np.arange(10000 + 2000 * (v - 1))\n    uji_a = set(r.choice(ids, int(0.2 * len(ids)), replace=False).tolist())\n    uji_h = {int(i) for i in ids if bucket(i) < 20}\n    print(v, round(len(uji1_acak & uji_a) / len(uji1_acak), 3), round(len(uji1_acak - uji_a) / len(uji1_acak), 3), round(len(uji1_hash & uji_h) / len(uji1_hash), 3), round(len(uji1_hash - uji_h) / len(uji1_hash), 3))\n'

A1 = """
def bagi_waktu(waktu, rasio):
    urut = sorted(range(len(waktu)), key=lambda i: (waktu[i], i))
    c = int(len(waktu) * rasio)
    return (urut[:c], urut[c:])
"""
A2 = """
def bagi_grup(grup, grup_uji):
    s = set(grup_uji)
    latih = [i for i, g in enumerate(grup) if g not in s]
    uji = [i for i, g in enumerate(grup) if g in s]
    return (latih, uji)
"""
A3 = """
def grup_bersama(latih, uji):
    return sorted(set(latih) & set(uji))
"""
A4 = """
def latih_dengan_celah(idx_latih, awal_uji, celah):
    return [i for i in idx_latih if i < awal_uji - celah]
"""
B1 = """
def std_binomial(p, n):
    import math
    if n <= 0:
        return None
    return round(math.sqrt(p * (1 - p) / n), 4)
"""
B2 = """
def lebar_selang(p, n, z=1.96):
    import math
    if n <= 0:
        return None
    return round(2 * z * math.sqrt(p * (1 - p) / n), 4)
"""
B3 = """
def ukuran_lipatan(n, k):
    if k <= 0:
        return []
    return [n // k + (1 if i < n % k else 0) for i in range(k)]
"""
B4 = """
def optimisme(skor_val, skor_uji):
    if not skor_val or not skor_uji:
        return None
    return round(sum(skor_val) / len(skor_val) - sum(skor_uji) / len(skor_uji), 4)
"""
C1 = """
def bucket_hash(id_, n_bucket):
    import hashlib
    return int(hashlib.md5(str(id_).encode()).hexdigest(), 16) % n_bucket
"""
C2 = """
def bagi_hash(ids, persen_uji):
    import hashlib
    latih, uji = [], []
    for i in ids:
        b = int(hashlib.md5(str(i).encode()).hexdigest(), 16) % 100
        (uji if b < persen_uji else latih).append(i)
    return (latih, uji)
"""
C3 = """
def auc_pasangan(skor_pos, skor_neg):
    if not skor_pos or not skor_neg:
        return None
    total = 0.0
    for a in skor_pos:
        for b in skor_neg:
            if a > b:
                total += 1
            elif a == b:
                total += 0.5
    return round(total / (len(skor_pos) * len(skor_neg)), 3)
"""
C4 = """
def strata_kuantil(nilai, k):
    n = len(nilai)
    urut = sorted(range(n), key=lambda i: (nilai[i], i))
    out = [0] * n
    for r, i in enumerate(urut):
        out[i] = r * k // n
    return out
"""

l1 = lesson(
    "H3-06-1",
    "Membagi menurut waktu, grup, dan duplikat agar tidak bocor",
    35,
    [
        "Menunjukkan bahwa pembagian acak melebih lebihkan kinerja pada data yang bergeser menurut waktu",
        "Mengukur kebocoran antar baris dari grup yang sama",
        "Mengukur kebocoran dari duplikat dan hampir duplikat",
        "Memakai celah waktu saat label menumpang pada beberapa baris"
    ],
    [
        tb("Pembagian menentukan jawaban", "Model yang sama dapat tampak sangat bagus atau biasa saja tergantung cara data dibagi. Pembagian bukan urusan administratif. Ia adalah pernyataan tentang data apa yang akan dihadapi model nanti, dan evaluasi hanya jujur bila pembagiannya meniru kenyataan itu."),
        tb("Aturan dasar", "Set uji harus berhubungan dengan set latih seperti data masa depan berhubungan dengan data masa lalu. Bila model akan dipakai pada pengguna baru, uji pada pengguna baru. Bila akan dipakai pada bulan depan, uji pada bulan yang lebih baru dari latih. Bila ada butir kembar, pastikan kembarannya tidak terpisah antara latih dan uji."),
        tb("Pembagian acak dan waktu", "Pembagian acak mencampur semua periode, sehingga model melihat bulan yang sama dengan yang diujinya. Pada data yang pola dasarnya bergeser, itu memberi gambaran yang terlalu baik tentang performa bulan depan."),
        CC(X1, "Kode mensimulasikan tiga puluh bulan data dengan hubungan fitur dan label yang stabil sampai bulan enam belas, lalu bergeser makin cepat. Model dilatih dengan pembagian acak dan dengan pembagian waktu, lalu estimasinya dibandingkan dengan akurasi sebenarnya pada bulan dua puluh lima sampai tiga puluh.", "acak_atau_waktu.py"),
        tb("Membaca pembagian waktu", "Pembagian acak menaksir akurasi sekitar nol koma delapan dua empat, sedangkan model itu di bulan dua puluh lima sampai tiga puluh hanya mencapai sekitar nol koma enam tujuh enam. Pembagian waktu menaksir sekitar nol koma tujuh dua dua, dan model hasilnya mencapai sekitar nol koma enam satu pada bulan yang sama."),
        tb("Dua pelajaran", "Pertama, pembagian waktu lebih jujur: selisih taksiran dan kenyataan sekitar sebelas poin, dibanding sekitar lima belas poin pada pembagian acak. Kedua, pembagian waktu pun tetap terlalu optimistis di sini, karena pergeseran makin cepat sesudah periode uji. Tidak ada pembagian yang dapat memprediksi pergeseran yang belum terjadi, jadi pemantauan setelah dipasang tetap diperlukan."),
        tb("Kebocoran dari grup", "Banyak data berisi beberapa baris dari entitas yang sama: pengguna, pasien, perangkat, atau toko. Baris dari entitas yang sama saling mirip. Bila sebagian baris pengguna ada di latih dan sebagian di uji, model dapat menghafal pengguna, bukan belajar pola."),
        CC(X2, "Kode membuat tiga ratus pengguna dengan dua puluh baris masing masing. Label bergantung pada efek tersembunyi tiap pengguna dan fitur mencerminkan pusat pengguna. Hutan acak dievaluasi dengan validasi silang acak, validasi silang per pengguna, dan pada tiga ratus pengguna baru sungguhan.", "bocor_grup.py"),
        tb("Membaca grup", "Validasi silang acak melaporkan akurasi sekitar nol koma enam enam lima, padahal pada pengguna baru akurasinya sekitar nol koma lima nol empat, sama dengan tebakan. Validasi silang per pengguna melaporkan sekitar nol koma lima nol satu, dekat dengan kenyataan. Model hanya menghafal pengguna, dan pembagian acak menyembunyikan itu."),
        tb("Aturan grup", "Bila model akan melayani entitas baru, bagi menurut entitas: semua baris satu entitas masuk ke satu sisi. Bila model hanya melayani entitas yang sama, misalnya prediksi personal, pembagian acak per baris bisa tepat, tetapi tetap pastikan bahwa itu yang benar benar terjadi di produksi."),
        tb("Duplikat dan hampir duplikat", "Data nyata sering memuat baris yang sama atau hampir sama: unggahan ulang, salinan ganda dari sistem hulu, atau hasil augmentasi. Bila salinan jatuh di sisi berbeda, uji menjadi pengulangan latih."),
        CC(X3, "Kode memakai seribu butir unik dengan sinyal lemah, lalu menggandakan sebagian dengan noise sangat kecil sehingga porsi duplikat nol, sepuluh, tiga puluh, dan lima puluh persen. Akurasi diukur bila baris dibagi acak, bila dibagi menurut butir asli, dan pada butir baru sungguhan.", "bocor_duplikat.py"),
        tb("Membaca duplikat", "Tanpa duplikat, ketiga cara memberi sekitar nol koma tujuh nol sampai nol koma tujuh satu. Dengan sepuluh persen duplikat, pembagian baris memberi sekitar nol koma tujuh lima lima. Dengan tiga puluh persen sekitar nol koma delapan empat, dan dengan lima puluh persen sekitar nol koma sembilan nol tujuh, padahal akurasi sebenarnya tetap sekitar nol koma tujuh nol lima sampai nol koma tujuh nol tujuh."),
        tb("Menangani duplikat", "Cari duplikat dan hampir duplikat sebelum membagi, kelompokkan salinan ke satu grup, lalu bagi menurut grup itu. Hampir duplikat dapat dicari dengan hash pada fitur yang dibulatkan, jarak pada vektor, atau tanda tangan teks. Hapus duplikat dari set uji pada akhirnya, supaya satu contoh tidak dihitung berkali kali."),
        tb("Label yang bertumpang tindih", "Pada deret waktu, label sering dihitung dari nilai beberapa langkah ke depan. Label baris sekarang memakai nilai yang juga menjadi fitur baris berikutnya. Bila baris itu terpisah antara latih dan uji, ada kebocoran halus."),
        CC(X4, "Kode membuat deret waktu AR dengan fitur sepuluh nilai terakhir dan label tanda rata rata sepuluh langkah berikutnya terhadap nilai terakhir. Hutan acak diuji dengan pembagian acak, kronologis tanpa celah, kronologis dengan celah sepuluh baris, dan pada deret baru sungguhan.", "celah_waktu.py"),
        tb("Membaca celah", "Pembagian acak memberi akurasi sekitar nol koma enam tujuh satu, sedangkan pada deret baru sungguhan akurasinya sekitar nol koma enam lima tiga. Pembagian kronologis tanpa celah memberi sekitar nol koma enam lima dan dengan celah sepuluh baris sekitar nol koma enam lima empat. Kebocoran di sini hanya sekitar dua poin persen karena sinyalnya lemah dan modelnya tidak terlalu menghafal. Pada sinyal yang lebih kuat atau model yang lebih menghafal, efeknya lebih besar."),
        tb("Aturan celah", "Beri celah di antara latih dan uji sepanjang rentang pandang label. Bila label memakai sepuluh langkah ke depan, kosongkan sepuluh baris terakhir latih. Bila fitur memakai jendela mundur, kosongkan juga cukup baris pertama uji agar jendela tidak memuat data latih."),
        tb("Memilih rentang latih dan uji", "Dalam pembagian waktu, periode uji sebaiknya sepanjang periode produksi yang ingin diprediksi. Bila model dipakai satu bulan sebelum dilatih ulang, uji pada satu bulan. Periode uji yang terlalu pendek rentan terhadap musim tertentu, sedangkan yang terlalu panjang membuat model uji kehilangan data terbaru. Banyak tim memakai beberapa jendela uji bergulir lalu melaporkan rata rata dan sebarannya."),
        tb("Pembagian bergulir", "Pembagian bergulir melatih pada periode awal dan menguji pada periode berikutnya, lalu menggeser jendela maju dan mengulang. Hasilnya beberapa taksiran, dan sebarannya memberi tahu seberapa stabil model dari waktu ke waktu. Bila akurasinya turun dari jendela ke jendela, itu tanda pergeseran yang harus ditangani, misalnya lewat pelatihan ulang yang lebih sering."),
        tb("Mengenali grup tersembunyi", "Grup tidak selalu tercatat di kolom. Dua baris dari satu sesi, satu perangkat, atau satu keluarga bisa mirip tanpa ada penanda. Bila akurasi validasi sangat tinggi dibanding perkiraan masuk akal, curigai grup tersembunyi dan cari kolom yang dapat mengidentifikasi entitas, seperti alamat, nama perangkat, atau tanda waktu yang berdekatan."),
        tb("Duplikat antara sumber data", "Kebocoran juga datang dari penggabungan beberapa sumber data. Bila data latih dan data uji dikumpulkan dari sumber yang sama dan tumpang tindih, uji tampak mudah. Periksa kunci unik dan tanda tangan teks sebelum menggabungkan, dan catat sumber tiap baris agar pembagian dapat dilakukan menurut sumber bila perlu."),
        tb("Pemeriksaan cepat", "Ada satu pemeriksaan murah: latih model dengan pembagian yang meniru produksi, lalu dengan pembagian acak, dan bandingkan. Bila pembagian acak jauh lebih tinggi, sebagian akurasi itu berasal dari kebocoran atau pergeseran. Selisihnya sendiri memberi petunjuk seberapa besar masalahnya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, model dipilih sederhana, dan besar efek kebocoran bergantung pada kekuatan sinyal dan kemampuan model menghafal. Yang bersifat umum adalah arah efeknya: pembagian yang tidak meniru produksi melebih lebihkan kinerja."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai pembagian acak pada data yang berubah menurut waktu; membagi per baris padahal model akan melayani entitas baru; membiarkan duplikat terpisah; dan lupa celah pada label yang menumpang."),
        tb("Ringkasan pelajaran", "Pembagian harus meniru produksi: menurut waktu bila memprediksi masa depan, menurut grup bila melayani entitas baru. Duplikat dikelompokkan sebelum dibagi. Beri celah pada label yang bertumpang tindih."),
        E("H3-06-1-ex1", "mudah", "Tulis fungsi `bagi_waktu(waktu, rasio)` yang mengurutkan indeks menurut `waktu` naik, dengan indeks lebih kecil lebih dulu bila waktu sama, lalu mengembalikan pasangan `(latih, uji)`. `latih` berisi `int(n * rasio)` indeks pertama.", ST("bagi_waktu", "waktu, rasio"), PX("""
assert bagi_waktu([3, 1, 2, 4], 0.5) == ([1, 2], [0, 3])
assert bagi_waktu([], 0.5) == ([], [])
assert bagi_waktu([5, 5], 0.5) == ([0], [1])
"""), "Urutkan dengan kunci pasangan waktu dan indeks.", X(A1)),
        E("H3-06-1-ex2", "sedang", "Tulis fungsi `bagi_grup(grup, grup_uji)` yang mengembalikan pasangan `(latih, uji)` berisi indeks. Butir yang grupnya ada di `grup_uji` masuk `uji`, selainnya masuk `latih`, dalam urutan aslinya.", ST("bagi_grup", "grup, grup_uji"), PX("""
assert bagi_grup(['a', 'b', 'a', 'c'], ['a']) == ([1, 3], [0, 2])
assert bagi_grup([], ['a']) == ([], [])
assert bagi_grup(['a'], []) == ([0], [])
"""), "Ubah grup uji menjadi himpunan.", X(A2)),
        E("H3-06-1-ex3", "sedang", "Tulis fungsi `grup_bersama(latih, uji)` yang mengembalikan daftar terurut grup yang muncul di kedua daftar, tanpa pengulangan.", ST("grup_bersama", "latih, uji"), PX("""
assert grup_bersama([1, 2, 3], [3, 4, 2, 2]) == [2, 3]
assert grup_bersama([], [1]) == []
assert grup_bersama([1], [2]) == []
"""), "Pakai irisan himpunan.", X(A3)),
        E("H3-06-1-ex4", "menantang", "Tulis fungsi `latih_dengan_celah(idx_latih, awal_uji, celah)` yang mengembalikan indeks latih yang kurang dari `awal_uji - celah`, dalam urutan aslinya.", ST("latih_dengan_celah", "idx_latih, awal_uji, celah"), PX("""
assert latih_dengan_celah([0, 1, 2, 3, 4, 5], 5, 2) == [0, 1, 2]
assert latih_dengan_celah([0, 1], 1, 0) == [0]
assert latih_dengan_celah([], 3, 1) == []
"""), "Saring dengan batas awal uji dikurangi celah.", X(A4)),
    ],
    [
        M("Memakai pembagian acak pada data yang bergeser menurut waktu.", "Bagi menurut waktu dan latih pada periode yang lebih awal."),
        M("Membagi per baris padahal model melayani entitas baru.", "Bagi menurut entitas agar tiap entitas hanya di satu sisi."),
        M("Membiarkan duplikat terpisah antara latih dan uji.", "Kelompokkan duplikat dan bagi menurut kelompok."),
    ],
    [
        Q("Mengapa pembagian acak terlalu optimistis pada data yang bergeser?", ["Model melihat periode yang sama dengan yang diujinya", "Data berkurang", "Label berubah", "Fitur hilang"], 0, "Taksiran sekitar nol koma delapan dua empat lawan kenyataan sekitar nol koma enam tujuh enam.", hint="Periode."),
        Q("Berapa akurasi validasi silang per pengguna dibanding pengguna baru di contoh?", ["Keduanya sekitar nol koma lima", "Sekitar nol koma sembilan", "Sekitar nol koma tujuh", "Satu"], 0, "Per pengguna sekitar nol koma lima nol satu dan pengguna baru sekitar nol koma lima nol empat.", hint="Tebakan."),
        Q("Apa yang terjadi pada taksiran bila porsi duplikat naik dan pembagian per baris?", ["Taksiran naik jauh melebihi kenyataan", "Taksiran turun", "Taksiran tetap tepat", "Tidak bisa dihitung"], 0, "Dengan lima puluh persen duplikat taksiran sekitar nol koma sembilan nol tujuh lawan kenyataan sekitar nol koma tujuh nol lima.", hint="Salinan."),
        Q("Berapa celah yang diberikan bila label memakai sepuluh langkah ke depan?", ["Sekitar sepuluh baris", "Nol", "Satu", "Seribu"], 0, "Celah menutup baris yang labelnya memakai nilai dari periode uji.", hint="Rentang pandang."),
        Q("Kapan pembagian per baris tidak berbahaya?", ["Bila model memang hanya melayani entitas yang sama", "Selalu", "Tidak pernah", "Bila data kecil"], 0, "Pembagian harus meniru cara model dipakai di produksi.", hint="Produksi."),
    ],
    [
        "Pembagian harus meniru cara model dipakai di produksi.",
        "Bagi menurut waktu untuk prediksi masa depan dan menurut grup untuk entitas baru.",
        "Kelompokkan duplikat sebelum membagi.",
        "Beri celah sepanjang rentang pandang label.",
    ],
    [],
)

l2 = lesson(
    "H3-06-2",
    "Ukuran set evaluasi, validasi silang, dan optimisme dari pemilihan",
    35,
    [
        "Menghitung ketidakpastian taksiran akurasi dari ukuran set uji",
        "Membandingkan satu bagian uji dengan validasi silang dan pengulangannya",
        "Mengukur optimisme saat memilih konfigurasi terbaik di validasi",
        "Menunjukkan bahaya memakai set uji berulang kali"
    ],
    [
        tb("Taksiran, bukan kebenaran", "Akurasi pada set uji adalah taksiran dari akurasi sebenarnya, dan taksiran punya ketidakpastian. Dua model yang tampak berbeda satu poin pada set uji kecil mungkin sama saja. Sebelum membandingkan, ketahui seberapa besar ketidakpastian itu."),
        CC(Y1, "Kode memakai akurasi sebenarnya nol koma delapan lima, mengulang pengambilan set uji dua ribu kali pada empat ukuran, dan membandingkan simpangan baku taksiran dari simulasi dengan rumus akar dari p kali satu kurang p dibagi n.", "ukuran_uji.py"),
        tb("Membaca ukuran uji", "Dengan seratus butir uji, simpangan baku taksiran sekitar nol koma nol tiga lima tujuh dan lebar selang sembilan puluh lima persen sekitar nol koma satu empat. Dengan lima ratus butir, sekitar nol koma nol satu lima delapan dan lebar sekitar nol koma nol enam dua enam. Dengan dua ribu, sekitar nol koma nol nol delapan satu dan nol koma nol tiga satu tiga. Dengan sepuluh ribu, sekitar nol koma nol nol tiga enam dan nol koma nol satu empat. Simulasi cocok dengan rumus."),
        tb("Akibat praktis", "Pada seratus butir uji, akurasi nol koma delapan lima sebenarnya bisa terukur dari sekitar nol koma tujuh lima sampai nol koma sembilan lima. Selisih antar model di bawah lebar selang itu tidak bermakna. Untuk membedakan model yang selisih sebenarnya satu poin, set uji harus sangat besar atau perbandingan harus berpasangan pada butir yang sama."),
        tb("Hanya satu pembagian", "Pembagian latih dan uji tunggal menambah sumber ketidakpastian lain: butir mana yang kebetulan masuk uji. Pada data kecil, pembagian berbeda memberi taksiran yang berbeda jauh."),
        CC(Y2, "Kode memakai dataset dua ratus butir dan membandingkan empat metode taksiran akurasi regresi logistik: satu bagian uji dua puluh persen, validasi silang lima lipatan, validasi silang sepuluh lipatan, dan validasi silang lima lipatan yang diulang lima kali. Tiap metode dijalankan dengan empat puluh pengacakan berbeda, lalu simpangan baku antar pengacakan dicatat dan dirata ratakan pada lima dataset.", "variansi_taksiran.py"),
        tb("Membaca variansi", "Satu bagian uji menghasilkan simpangan baku antar pengacakan sekitar nol koma nol enam tiga. Validasi silang lima lipatan sekitar nol koma nol satu lima, sepuluh lipatan sekitar nol koma nol satu dua, dan lima lipatan diulang lima kali sekitar nol koma nol nol enam dua. Validasi silang berulang memberi taksiran yang sekitar sepuluh kali lebih stabil daripada satu bagian uji."),
        tb("Mengapa validasi silang lebih stabil", "Validasi silang memakai tiap butir sebagai uji tepat satu kali, sehingga taksirannya bersandar pada seluruh data. Pengulangan dengan pembagian berbeda lebih menurunkan pengaruh keberuntungan pembagian. Harganya waktu komputasi, dan karena itu pada data besar satu bagian uji yang besar cukup."),
        tb("Memilih konfigurasi", "Bila kita mencoba banyak konfigurasi, mengambil yang terbaik di validasi, lalu melaporkan skor validasinya, hasilnya optimistis. Skor tertinggi di antara banyak percobaan bercampur dengan keberuntungan."),
        CC(Y3, "Kode memakai lima ratus butir dengan empat puluh fitur dan sinyal lemah di delapan fitur pertama. Seratus konfigurasi berupa subset acak lima fitur dilatih, yang terbaik di validasi dipilih, lalu skornya dibandingkan dengan skor pada dua puluh ribu butir uji. Validasi berukuran seratus dan tiga ratus.", "optimisme_pemilihan.py"),
        tb("Membaca optimisme", "Dengan validasi seratus butir, konfigurasi terbaik memiliki skor validasi sekitar nol koma tujuh nol tujuh, tetapi skornya pada data uji hanya sekitar nol koma enam satu satu. Konfigurasi terbaik sungguhan bernilai sekitar nol koma enam empat empat. Dengan validasi tiga ratus butir, skor validasi sekitar nol koma enam enam tiga lawan uji sekitar nol koma enam satu tujuh."),
        tb("Dua kerugian", "Ada dua kerugian. Skor validasi melebih lebihkan hasil sebenarnya hampir sepuluh poin pada validasi kecil. Dan konfigurasi yang dipilih bukan yang terbaik, hanya yang beruntung di validasi. Validasi yang lebih besar mengurangi keduanya. Karena itu simpan set uji terpisah yang tidak dipakai untuk memilih, supaya taksiran akhir tidak ikut optimistis."),
        tb("Memakai set uji berulang", "Godaan terkait adalah memakai set uji untuk memutuskan sesuatu: menyetel ambang, memilih model, lalu mengulang bila hasilnya kurang. Setiap kali set uji dipakai untuk keputusan, ia berubah menjadi validasi."),
        CC(Y4, "Kode membuat label acak tanpa sinyal dan set uji dua ratus butir. Sebanyak N penebak acak diuji pada set itu, yang terbaik dipilih, lalu diuji lagi pada set baru. Hasilnya dirata ratakan pada lima ratus ulangan.", "set_uji_berulang.py"),
        tb("Membaca set uji berulang", "Dengan satu percobaan akurasi sekitar nol koma lima nol satu pada set yang dipakai dan sekitar nol koma empat sembilan sembilan pada set baru. Dengan sepuluh percobaan, set yang dipakai menunjukkan sekitar nol koma lima lima enam, dengan seratus sekitar nol koma lima delapan sembilan, dan dengan seribu sekitar nol koma enam satu empat. Pada set baru, hasilnya tetap sekitar nol koma lima."),
        tb("Pelajaran dari set berulang", "Tidak ada sinyal sama sekali, tetapi kita memperoleh akurasi sekitar enam puluh satu persen hanya dengan memilih yang terbaik dari seribu tebakan. Itulah yang terjadi bila set uji dipakai berulang kali. Cara mencegahnya: buat tiga set, pakai set uji sekali di akhir, dan bila terpaksa dipakai lebih dari sekali, laporkan jumlah percobaan."),
        tb("Validasi silang bersarang", "Bila data terlalu kecil untuk tiga set, gunakan validasi silang bersarang: lingkar luar menaksir kinerja, lingkar dalam memilih konfigurasi. Tiap lipatan luar memilih konfigurasi hanya dari data latihnya, jadi taksiran luar tidak ikut optimistis. Harganya waktu komputasi yang jauh lebih besar."),
        tb("Perbandingan berpasangan", "Dua model yang diuji pada butir yang sama dapat dibandingkan lebih tajam daripada dua taksiran terpisah. Hitung selisih benar salah per butir lalu periksa apakah rata rata selisihnya jelas berbeda dari nol. Butir yang dijawab sama oleh kedua model tidak menyumbang apa pun, sehingga yang menentukan hanyalah butir tempat mereka berbeda, dan itu lebih sedikit daripada seluruh set uji."),
        tb("Berapa besar set uji", "Rumus lebar selang dapat dibalik untuk menentukan ukuran set uji. Bila kita ingin selang selebar tiga poin persen pada akurasi sekitar delapan puluh lima persen, kita memerlukan sekitar dua ribu butir. Kelas langka menuntut lebih banyak lagi, karena yang menentukan adalah jumlah positif, seperti pada modul tentang kelas timpang."),
        tb("Mengapa lipatan tidak independen", "Taksiran validasi silang tidak seindependen yang tampak, karena latih tiap lipatan banyak yang sama. Karena itu selang kepercayaan yang dihitung seolah lipatan independen terlalu sempit. Gunakan sebaran antar pengulangan sebagai petunjuk ketidakpastian, dan hati hati menyatakan satu model lebih baik hanya dari selisih kecil antar lipatan."),
        tb("Menjaga disiplin set uji", "Disiplin yang praktis: simpan set uji di berkas terpisah yang tidak dimuat selama pengembangan, catat tiap kali ia dipakai, dan putuskan di awal bahwa hasil di set uji tidak mengubah keputusan pemilihan model. Bila Anda harus mengubah model setelah melihat uji, anggap set uji itu sudah terpakai dan kumpulkan set baru."),
        tb("Validasi sebagai anggaran", "Pikirkan validasi sebagai anggaran informasi. Tiap kali Anda memakainya untuk memilih sesuatu, sebagian dari anggaran itu habis. Konfigurasi dengan sedikit pilihan menghabiskan sedikit, sedangkan pencarian dengan ribuan konfigurasi menghabiskan banyak. Semakin banyak pilihan, semakin besar validasi yang diperlukan agar taksirannya tetap bermakna."),
        tb("Melaporkan jujur", "Saat melaporkan hasil, tulis ukuran set uji, metode pembagian, jumlah konfigurasi yang dicoba, dan selang atau sebaran antar pengulangan. Laporan yang hanya memuat satu angka akurasi tidak memberi pembaca cara menilai seberapa bisa dipercaya angka itu."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, modelnya regresi logistik, konfigurasinya subset fitur acak, dan jumlah percobaan dipilih untuk ilustrasi. Besar optimisme pada data nyata bergantung pada jumlah konfigurasi, ukuran validasi, dan kekuatan sinyal."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: membandingkan model dari selisih kecil tanpa selang; mengandalkan satu pembagian pada data kecil; melaporkan skor validasi konfigurasi terbaik sebagai hasil akhir; dan memakai set uji berulang kali."),
        tb("Ringkasan pelajaran", "Ukuran uji menentukan ketidakpastian taksiran. Validasi silang berulang lebih stabil daripada satu bagian uji. Memilih yang terbaik di validasi menghasilkan optimisme. Set uji dipakai sekali di akhir."),
        E("H3-06-2-ex1", "mudah", "Tulis fungsi `std_binomial(p, n)` yang mengembalikan `sqrt(p * (1 - p) / n)` dibulatkan empat desimal, dan `None` bila `n` tidak positif. Impor `math` di dalam fungsi.", ST("std_binomial", "p, n"), PX("""
assert std_binomial(0.85, 100) == 0.0357
assert std_binomial(0.5, 0) is None
assert std_binomial(0.5, 10000) == 0.005
"""), "Periksa n sebelum membagi.", X(B1)),
        E("H3-06-2-ex2", "sedang", "Tulis fungsi `lebar_selang(p, n, z=1.96)` yang mengembalikan `2 * z * sqrt(p * (1 - p) / n)` dibulatkan empat desimal, dan `None` bila `n` tidak positif. Impor `math` di dalam fungsi.", ST("lebar_selang", "p, n, z=1.96"), PX("""
assert lebar_selang(0.85, 100) == 0.14
assert lebar_selang(0.5, 100) == 0.196
assert lebar_selang(0.5, 0) is None
assert lebar_selang(0.5, 100, 1.0) == 0.1
"""), "Kalikan dua kali z dengan simpangan baku.", X(B2)),
        E("H3-06-2-ex3", "sedang", "Tulis fungsi `ukuran_lipatan(n, k)` yang mengembalikan daftar ukuran `k` lipatan untuk `n` butir, dengan `n // k` butir tiap lipatan dan `n % k` lipatan pertama mendapat satu butir tambahan. Bila `k` tidak positif, kembalikan daftar kosong.", ST("ukuran_lipatan", "n, k"), PX("""
assert ukuran_lipatan(10, 3) == [4, 3, 3]
assert ukuran_lipatan(9, 3) == [3, 3, 3]
assert ukuran_lipatan(2, 3) == [1, 1, 0]
assert ukuran_lipatan(5, 0) == []
"""), "Gunakan pembagian bulat dan sisa.", X(B3)),
        E("H3-06-2-ex4", "menantang", "Tulis fungsi `optimisme(skor_val, skor_uji)` yang mengembalikan rata rata `skor_val` dikurangi rata rata `skor_uji`, dibulatkan empat desimal, dan `None` bila salah satu daftar kosong.", ST("optimisme", "skor_val, skor_uji"), PX("""
assert optimisme([0.9, 0.8], [0.7, 0.7]) == 0.15
assert optimisme([], [1]) is None
assert optimisme([0.5], [0.5]) == 0.0
"""), "Hitung dua rata rata terpisah.", X(B4)),
    ],
    [
        M("Membandingkan model dari selisih kecil tanpa selang.", "Hitung lebar selang dari ukuran uji dan bandingkan berpasangan."),
        M("Melaporkan skor validasi konfigurasi terbaik sebagai hasil akhir.", "Laporkan skor pada set uji terpisah atau validasi silang bersarang."),
        M("Memakai set uji berulang kali.", "Pakai set uji sekali di akhir dan catat jumlah percobaan bila terpaksa."),
    ],
    [
        Q("Berapa lebar selang sembilan puluh lima persen untuk akurasi nol koma delapan lima pada seratus butir uji?", ["Sekitar nol koma satu empat", "Sekitar nol koma nol satu", "Sekitar nol koma lima", "Nol"], 0, "Simpangan baku sekitar nol koma nol tiga lima tujuh dikali dua kali satu koma sembilan enam.", hint="Rumus."),
        Q("Mana yang paling stabil antar pengacakan?", ["Validasi silang lima lipatan diulang lima kali", "Satu bagian uji", "Validasi silang lima lipatan", "Semua sama"], 0, "Simpangan baku sekitar nol koma nol nol enam dua lawan nol koma nol enam tiga.", hint="Bandingkan."),
        Q("Mengapa skor validasi konfigurasi terbaik terlalu optimistis?", ["Yang tertinggi di antara banyak percobaan bercampur keberuntungan", "Data berkurang", "Model berubah", "Label berubah"], 0, "Skor validasi sekitar nol koma tujuh nol tujuh lawan skor uji sekitar nol koma enam satu satu.", hint="Keberuntungan."),
        Q("Apa yang terjadi bila set uji dipakai memilih dari seribu penebak acak?", ["Akurasi tampak sekitar enam puluh satu persen walau tanpa sinyal", "Tetap lima puluh persen", "Turun", "Tidak bisa dihitung"], 0, "Pada set baru hasilnya tetap sekitar lima puluh persen.", hint="Set baru."),
        Q("Kapan validasi silang bersarang dipakai?", ["Bila data kecil dan memilih konfigurasi", "Bila data besar", "Tidak pernah", "Bila tanpa model"], 0, "Lingkar luar menaksir kinerja dan lingkar dalam memilih konfigurasi.", hint="Dua lingkar."),
    ],
    [
        "Ukuran uji menentukan ketidakpastian taksiran akurasi.",
        "Validasi silang berulang lebih stabil daripada satu bagian uji.",
        "Memilih yang terbaik di validasi menghasilkan optimisme.",
        "Pakai set uji sekali di akhir.",
    ],
    [],
)

l3 = lesson(
    "H3-06-3",
    "Pergeseran antar bagian, stratifikasi, rasio pembagian, dan pembagian yang stabil",
    35,
    [
        "Mendeteksi perbedaan distribusi antar bagian dengan validasi adversarial",
        "Membagi target kontinu dengan strata kuantil",
        "Memahami pertukaran porsi uji dan jumlah data latih",
        "Membuat pembagian yang stabil dengan hash identitas"
    ],
    [
        tb("Apakah latih dan uji sama", "Pembagian yang benar secara prosedur masih dapat menghasilkan bagian yang berbeda distribusinya, misalnya karena uji dikumpulkan di periode atau wilayah lain. Perbedaan itu membuat taksiran tidak mewakili apa pun. Kita perlu cara memeriksa apakah dua bagian berasal dari distribusi yang sama."),
        tb("Validasi adversarial", "Idenya sederhana: latih pengklasifikasi untuk membedakan butir latih dari butir uji. Bila kedua bagian berasal dari distribusi yang sama, pengklasifikasi tidak dapat membedakan dan AUC-nya sekitar setengah. Bila ia dapat, AUC melebihi setengah, dan koefisien atau kepentingan fiturnya menunjukkan fitur mana yang berbeda."),
        CC(Z1, "Kode membuat dua bagian dengan sepuluh fitur normal baku. Pada bagian uji, dua fitur pertama digeser sebesar nol, nol koma dua, nol koma lima, dan satu. Regresi logistik dilatih untuk membedakan bagian, AUC diukur dengan lima lipatan, dan dua fitur dengan koefisien mutlak terbesar dicatat.", "validasi_adversarial.py"),
        tb("Membaca AUC", "Tanpa pergeseran AUC sekitar nol koma empat delapan enam, mendekati setengah. Pergeseran nol koma dua memberi sekitar nol koma lima enam delapan, nol koma lima sekitar nol koma enam sembilan empat, dan satu sekitar nol koma delapan empat empat. Pada tiga kasus terakhir, dua fitur dengan koefisien terbesar adalah dua fitur yang kita geser, yaitu fitur nol dan satu. Tanpa pergeseran, fitur terbesar acak saja."),
        tb("Menindaklanjuti", "AUC tinggi bukan berarti pembagian salah, tetapi evaluasi harus ditafsirkan dengan hati hati. Pilihan yang masuk akal: memilih validasi yang paling mirip uji, memberi bobot pada butir latih yang mirip uji, menghapus fitur yang hanya menandai periode, atau mengumpulkan data pelatihan dari kondisi yang lebih mirip produksi. Pergeseran yang disengaja, seperti produksi yang memang berbeda dari data lama, tidak perlu dihapus tetapi perlu diketahui."),
        tb("Stratifikasi untuk target kontinu", "Pada klasifikasi kita menstratifikasi menurut kelas. Pada regresi dengan target sangat miring, pembagian acak dapat menghasilkan lipatan yang rata ratanya berbeda jauh. Caranya: bagi target menjadi kuantil, lalu perlakukan kuantil sebagai kelas."),
        CC(Z2, "Kode memakai dua ratus butir dengan target miring dan membandingkan lima lipatan acak dengan lima lipatan yang distratifikasi menurut lima kuantil target. Simpangan baku rata rata target antar lipatan dan simpangan baku R kuadrat antar lipatan dirata ratakan pada dua ratus ulangan.", "strata_kuantil.py"),
        tb("Membaca stratifikasi", "Pembagian acak menghasilkan simpangan baku rata rata target antar lipatan sekitar nol koma dua empat empat dan simpangan baku R kuadrat sekitar nol koma satu enam tiga. Stratifikasi menurunkannya ke sekitar nol koma satu lima tujuh dan nol koma satu nol delapan. Lipatan menjadi lebih sebanding, dan perbandingan antar lipatan tidak terlalu terpengaruh oleh keberuntungan."),
        tb("Porsi uji", "Berapa persen data diberikan untuk uji? Uji yang besar memberi taksiran stabil, tetapi mengurangi data latih sehingga model yang diuji lebih lemah daripada yang akan dipakai."),
        CC(Z3, "Kode memakai dua ribu butir dan porsi uji sepuluh sampai delapan puluh persen. Untuk tiap porsi, dua ratus pengacakan dicatat simpangan baku taksirannya, dan empat puluh model pertama diuji pada lima puluh ribu butir baru untuk mengukur akurasi sebenarnya.", "porsi_uji.py"),
        tb("Membaca porsi", "Akurasi sebenarnya model hampir tidak berubah dari sepuluh sampai lima puluh persen uji, sekitar nol koma tujuh satu tujuh sampai nol koma tujuh dua, lalu turun menjadi sekitar nol koma tujuh nol lima pada delapan puluh persen uji, saat hanya empat ratus butir latih. Simpangan baku taksiran turun dari sekitar nol koma nol tiga satu sembilan pada sepuluh persen ke sekitar nol koma nol satu sembilan empat pada dua puluh persen, dan sekitar nol koma nol satu satu pada lima puluh persen."),
        tb("Memilih porsi", "Pada contoh ini porsi uji dua puluh sampai tiga puluh persen adalah titik tengah yang baik: taksiran cukup stabil dan model hampir sama kuatnya dengan yang dilatih pada data lebih banyak. Pada data sangat besar, satu persen sudah cukup karena jumlah butir ujinya besar. Pada data sangat kecil, gunakan validasi silang daripada satu bagian uji."),
        tb("Pembagian yang stabil", "Bila data bertambah, pembagian acak yang diulang menghasilkan set uji yang berbeda tiap kali. Butir yang dulu menjadi uji dapat berakhir di latih, dan model baru telah melihat butir yang dahulu dipakai untuk mengujinya."),
        CC(Z4, "Kode memakai sepuluh ribu butir pada versi satu dengan dua puluh persen untuk uji, lalu menambah dua ribu butir tiap versi. Pembagian acak ulang dibandingkan dengan pembagian hash identitas butir, dan yang dicatat adalah porsi uji versi satu yang masih uji atau masuk latih pada versi berikutnya.", "pembagian_hash.py"),
        tb("Membaca pembagian hash", "Dengan acak ulang, hanya sekitar dua puluh persen butir uji versi satu yang tetap uji pada versi berikutnya, dan sekitar delapan puluh persen berpindah ke latih. Dengan hash, seratus persen tetap uji dan tidak ada yang masuk latih. Pada versi empat acak ulang memberi sekitar nol koma satu sembilan satu yang tetap uji dan nol koma delapan nol sembilan yang berpindah."),
        tb("Cara kerja hash", "Hitung hash dari identitas stabil butir, misalnya nomor pengguna atau identitas dokumen, lalu ambil sisa pembagiannya terhadap seratus. Butir dengan nilai di bawah dua puluh menjadi uji. Karena hash hanya bergantung pada identitas, butir yang sama selalu jatuh di sisi yang sama, tidak peduli kapan atau berapa kali pembagian dilakukan. Syaratnya, identitas harus stabil dan unik per entitas, dan untuk pembagian per grup, hash grupnya, bukan barisnya."),
        tb("Fitur penanda periode", "Validasi adversarial sering menemukan fitur yang hanya menandai periode atau sumber, seperti nomor versi aplikasi, tanda waktu, atau kode kampanye. Model yang memakainya belajar pola yang tidak berlaku di masa depan. Bila fitur seperti itu muncul sebagai pembeda terbesar, pertimbangkan membuangnya, kecuali memang menjadi bagian dari tugas."),
        tb("Pembobotan butir latih", "Bila produksi memang berbeda dari data lama, kita bisa memberi bobot lebih besar pada butir latih yang mirip produksi. Bobotnya dapat dihitung dari peluang pengklasifikasi adversarial: butir yang terlihat seperti uji diberi bobot tinggi. Cara ini hanya membantu bila ada cukup butir latih yang mirip, dan perlu divalidasi pada data produksi sungguhan."),
        tb("Strata ganda", "Kadang kita ingin menjaga beberapa hal sekaligus, misalnya kelas dan wilayah. Gabungkan keduanya menjadi satu kunci strata, lalu bagi menurut kunci itu. Bila ada kombinasi dengan terlalu sedikit butir, gabungkan kombinasi kecil menjadi satu strata lain, supaya tiap strata dapat dibagi ke semua lipatan."),
        tb("Pembagian reproduksi", "Selain hash, pembagian dapat dibuat stabil dengan menyimpan daftar identitas set uji di berkas dan memuatnya kembali pada tiap versi. Cara ini memerlukan penyimpanan, tetapi memungkinkan pembagian yang tidak bisa dibangun dari hash, misalnya bila uji dipilih menurut tanggal tertentu. Apa pun cara yang dipilih, versi pembagian perlu dicatat bersama versi data dan model."),
        tb("Pembagian dan privasi", "Hash identitas pengguna menghindari penyimpanan daftar uji yang berisi identitas, tetapi hash pendek dapat dibalik bila ruang identitas kecil. Bila identitas sensitif, tambahkan garam rahasia pada identitas sebelum di hash, dan simpan garam itu terpisah dari data."),
        tb("Pembagian untuk beberapa tujuan", "Satu pembagian jarang melayani semua tujuan. Pembagian untuk menilai model baru pada pengguna baru berbeda dari pembagian untuk memantau pelatihan ulang bulanan. Tuliskan tujuan tiap set di dokumen proyek, dan buat set terpisah untuk tujuan yang berbeda, supaya hasil tidak dicampur secara tidak sengaja."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, pergeseran fitur dibuat sederhana, dan pengklasifikasi adversarial hanya model linear yang tidak menangkap pergeseran antar fitur. Pembagian hash menjamin kestabilan, tetapi tidak menjamin proporsi kelas tepat sama, jadi pada kelas langka tetap periksa jumlah positifnya."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: membiarkan bagian uji berbeda distribusi tanpa memeriksa; mengacak ulang pembagian tiap versi data; memberi terlalu sedikit data uji atau terlalu banyak; dan lupa menstratifikasi target miring."),
        tb("Ringkasan pelajaran", "Validasi adversarial memeriksa kesamaan distribusi antar bagian. Strata kuantil menjaga lipatan regresi sebanding. Porsi uji dipilih dari pertukaran antara stabilitas taksiran dan data latih. Pembagian hash menjaga set uji tetap sama antar versi data."),
        E("H3-06-3-ex1", "mudah", "Tulis fungsi `bucket_hash(id_, n_bucket)` yang mengembalikan `int(md5(str(id_).encode()).hexdigest(), 16) % n_bucket`. Impor `hashlib` di dalam fungsi.", ST("bucket_hash", "id_, n_bucket"), PX("""
assert bucket_hash(1, 100) == 11
assert bucket_hash(1, 100) == bucket_hash(1, 100)
assert all(0 <= bucket_hash(i, 7) < 7 for i in range(50))
"""), "Pakai `hashlib.md5` pada string dari id.", X(C1)),
        E("H3-06-3-ex2", "sedang", "Tulis fungsi `bagi_hash(ids, persen_uji)` yang mengembalikan pasangan `(latih, uji)` berisi id, tempat id masuk `uji` bila `md5(str(id).encode())` diubah ke bilangan bulat dan sisa pembagiannya terhadap seratus kurang dari `persen_uji`. Urutan asli dipertahankan. Impor `hashlib` di dalam fungsi.", ST("bagi_hash", "ids, persen_uji"), PX("""
assert bagi_hash(list(range(10)), 20) == ([0, 3, 5, 7, 9], [1, 2, 4, 6, 8])
assert 150 < len(bagi_hash(list(range(1000)), 20)[1]) < 250
assert bagi_hash([], 20) == ([], [])
"""), "Ulangi tiap id dan tambahkan ke daftar yang sesuai.", X(C2)),
        E("H3-06-3-ex3", "sedang", "Tulis fungsi `auc_pasangan(skor_pos, skor_neg)` yang mengembalikan rata rata atas semua pasangan positif dan negatif dengan nilai satu bila skor positif lebih besar, setengah bila sama, nol bila lebih kecil, dibulatkan tiga desimal. Kembalikan `None` bila salah satu daftar kosong.", ST("auc_pasangan", "skor_pos, skor_neg"), PX("""
assert auc_pasangan([0.9, 0.8], [0.3, 0.2]) == 1.0
assert auc_pasangan([0.5], [0.5]) == 0.5
assert auc_pasangan([], [1]) is None
assert auc_pasangan([0.2], [0.9]) == 0.0
assert auc_pasangan([0.9, 0.4], [0.5]) == 0.5
"""), "Dua loop bersarang atas semua pasangan.", X(C3)),
        E("H3-06-3-ex4", "menantang", "Tulis fungsi `strata_kuantil(nilai, k)` yang mengurutkan indeks menurut `(nilai, indeks)` lalu memberi tiap butir nomor strata `peringkat * k // n`, dengan `peringkat` dimulai dari nol. Kembalikan daftar nomor strata menurut urutan asli.", ST("strata_kuantil", "nilai, k"), PX("""
assert strata_kuantil([10, 30, 20, 40], 2) == [0, 1, 0, 1]
assert strata_kuantil([], 3) == []
assert strata_kuantil([5, 5, 5], 3) == [0, 1, 2]
assert strata_kuantil([4, 3, 2, 1, 0, 9], 3) == [2, 1, 1, 0, 0, 2]
"""), "Isi hasil pada posisi asli saat menelusuri urutan.", X(C4)),
    ],
    [
        M("Membiarkan bagian uji berbeda distribusi tanpa memeriksa.", "Jalankan validasi adversarial dan periksa fitur penyebabnya."),
        M("Mengacak ulang pembagian tiap versi data.", "Pakai hash identitas agar set uji stabil."),
        M("Tidak menstratifikasi target regresi yang miring.", "Bagi target menjadi kuantil dan stratifikasi."),
    ],
    [
        Q("Berapa AUC pengklasifikasi adversarial bila kedua bagian berasal dari distribusi yang sama?", ["Sekitar setengah", "Sekitar satu", "Sekitar nol", "Selalu tinggi"], 0, "Pada contoh tanpa pergeseran AUC sekitar nol koma empat delapan enam.", hint="Tidak bisa membedakan."),
        Q("Apa kegunaan koefisien pengklasifikasi adversarial?", ["Menunjukkan fitur yang membedakan latih dari uji", "Menaikkan akurasi", "Menghapus duplikat", "Menambah data"], 0, "Pada contoh dua fitur yang digeser muncul sebagai koefisien terbesar.", hint="Fitur."),
        Q("Apa efek stratifikasi kuantil pada contoh target miring?", ["Simpangan baku target antar lipatan turun", "Naik", "Tetap", "Model gagal"], 0, "Dari sekitar nol koma dua empat empat ke sekitar nol koma satu lima tujuh.", hint="Bandingkan."),
        Q("Mengapa pembagian acak ulang merusak set uji antar versi?", ["Butir uji lama berpindah ke latih", "Data berkurang", "Label berubah", "Fitur hilang"], 0, "Sekitar delapan puluh persen butir uji versi satu masuk latih.", hint="Perpindahan."),
        Q("Apa syarat identitas untuk pembagian hash?", ["Stabil dan unik per entitas", "Selalu angka", "Selalu acak", "Boleh berubah"], 0, "Hash hanya bergantung pada identitas, sehingga identitas yang berubah membuat butir berpindah sisi.", hint="Stabil."),
    ],
    [
        "Validasi adversarial memeriksa apakah latih dan uji berdistribusi sama.",
        "Stratifikasi kuantil menjaga lipatan regresi sebanding.",
        "Porsi uji menukar stabilitas taksiran dengan data latih.",
        "Pembagian hash menjaga set uji stabil antar versi data.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 6, "Membagi data dengan benar", 105, [
    "Membagi data menurut waktu, grup, dan duplikat agar evaluasi tidak bocor",
    "Menghitung ketidakpastian taksiran dan menghindari optimisme dari pemilihan",
    "Memeriksa pergeseran antar bagian, menstratifikasi target, dan membuat pembagian yang stabil"
], [l1, l2, l3], video, REF)
