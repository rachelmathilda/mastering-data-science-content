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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("hutan acak yang sama dilatih berulang kali, aliran acak yang terus berjalan lawan benih dikunci, AUC uji, simpangan baku antar sepuluh pelatihan pada data yang sama, tiga ratus butir latih")\nr = np.random.default_rng(0)\ndef buat(n):\n    X = r.normal(0, 1, (n, 6))\n    z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 0.8 * np.sin(2 * X[:, 3])\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\nX, y = buat(300)\nXt, yt = buat(3000)\naliran = np.random.RandomState(123)\nbebas = [roc_auc_score(yt, RandomForestClassifier(30, random_state=aliran, n_jobs=1).fit(X, y).predict_proba(Xt)[:, 1]) for _ in range(10)]\nkunci = [roc_auc_score(yt, RandomForestClassifier(30, random_state=7, n_jobs=1).fit(X, y).predict_proba(Xt)[:, 1]) for _ in range(10)]\nbeda = [roc_auc_score(yt, RandomForestClassifier(30, random_state=s, n_jobs=1).fit(X, y).predict_proba(Xt)[:, 1]) for s in range(10)]\nprint("aliran berjalan:    rentang", round(max(bebas) - min(bebas), 4), "simpangan baku", round(float(np.std(bebas)), 4))\nprint("benih dikunci sama:  rentang", round(max(kunci) - min(kunci), 4), "simpangan baku", round(float(np.std(kunci)), 4))\nprint("sepuluh benih berbeda: rentang", round(max(beda) - min(beda), 4), "simpangan baku", round(float(np.std(beda)), 4))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nimport hashlib\nprint("sidik jari data memakai hash, tiga versi data dengan perbedaan kecil, delapan karakter pertama hash dan jumlah baris")\ndef sidik(A):\n    return hashlib.sha256(np.ascontiguousarray(A).tobytes()).hexdigest()[:8]\nr = np.random.default_rng(0)\nA = r.normal(0, 1, (1000, 4))\nB = A.copy()\nB[500, 2] += 1e-9\nC = A[:-1]\nD = A.astype(np.float32)\nfor nama, M in (("data asli", A), ("satu nilai berubah sangat kecil", B), ("satu baris dibuang", C), ("tipe angka diubah", D), ("data asli diulang", A.copy())):\n    print(nama, sidik(M), len(M))\nprint("urutan baris diacak", sidik(A[np.random.default_rng(1).permutation(1000)]))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nimport io\nimport json\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("enam konfigurasi hutan acak dicatat sebagai baris json pada satu berkas teks, lalu dibaca kembali untuk menyusun tabel dan memilih yang terbaik menurut validasi, nilai uji hanya dilaporkan")\nr = np.random.default_rng(0)\ndef buat(n):\n    X = r.normal(0, 1, (n, 6))\n    z = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 0.8 * np.sin(2 * X[:, 3])\n    return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\nX, y = buat(400)\nXv, yv = buat(600)\nXt, yt = buat(3000)\nlog = io.StringIO()\nfor i, (leaf, mf) in enumerate([(1, 0.3), (1, 0.7), (5, 0.3), (5, 0.7), (20, 0.3), (20, 0.7)]):\n    m = RandomForestClassifier(40, min_samples_leaf=leaf, max_features=mf, random_state=0, n_jobs=1).fit(X, y)\n    log.write(json.dumps({"run": i, "params": {"min_samples_leaf": leaf, "max_features": mf}, "val_auc": round(roc_auc_score(yv, m.predict_proba(Xv)[:, 1]), 4), "test_auc": round(roc_auc_score(yt, m.predict_proba(Xt)[:, 1]), 4)}) + "\\n")\nbaris = [json.loads(t) for t in log.getvalue().splitlines()]\nprint("jumlah baris tercatat", len(baris))\nfor b in sorted(baris, key=lambda b: -b["val_auc"]):\n    print(b["run"], b["params"], b["val_auc"], b["test_auc"])\nterbaik = max(baris, key=lambda b: b["val_auc"])\nprint("terbaik menurut validasi: run", terbaik["run"], "uji", terbaik["test_auc"], "uji tertinggi sebenarnya", max(b["test_auc"] for b in baris))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nimport hashlib\nimport json\nprint("id run dari hash konfigurasi, urutan kunci tidak boleh memengaruhi id tetapi nilai yang berbeda harus")\ndef id_run(cfg):\n    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:8]\na = {"model": "rf", "n_pohon": 100, "daun": 5, "benih": 1}\nb = {"benih": 1, "daun": 5, "n_pohon": 100, "model": "rf"}\nc = dict(a, benih=2)\nd = dict(a, daun=5.0)\ne = dict(a, n_pohon="100")\nfor nama, cfg in (("asli", a), ("urutan kunci dibalik", b), ("benih diganti", c), ("daun lima sebagai desimal", d), ("jumlah pohon sebagai teks", e)):\n    print(nama, id_run(cfg))\nprint("id tanpa sort_keys untuk dua urutan kunci", hashlib.sha256(json.dumps(a).encode()).hexdigest()[:8], hashlib.sha256(json.dumps(b).encode()).hexdigest()[:8])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import train_test_split\nprint("tiga sumber acak pada satu proyek: pemisahan data, benih model, dan keduanya, simpangan baku AUC uji antar dua puluh pengulangan, dua ratus butir, dua model, dan selisih rata rata dua model")\nprint("yang diganti | simpangan baku AUC hutan | simpangan baku selisih hutan dikurangi logistik")\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(0)\nX = r.normal(0, 1, (400, 6))\nz = X[:, :3] @ np.array([1.2, 0.8, 0.5]) + 0.8 * np.sin(2 * X[:, 3])\ny = (r.random(400) < 1 / (1 + np.exp(-z))).astype(int)\ndef jalan(sp, sm):\n    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.5, random_state=sp, stratify=y)\n    a = roc_auc_score(yb, RandomForestClassifier(30, random_state=sm, n_jobs=1).fit(Xa, ya).predict_proba(Xb)[:, 1])\n    b = roc_auc_score(yb, LogisticRegression(max_iter=500).fit(Xa, ya).predict_proba(Xb)[:, 1])\n    return a, a - b\nfor nama, f in (("hanya pemisahan data", lambda s: jalan(s, 0)), ("hanya benih model", lambda s: jalan(0, s)), ("keduanya", lambda s: jalan(s, s + 100))):\n    v = np.array([f(s) for s in range(20)])\n    print(nama, round(float(v[:, 0].std()), 4), round(float(v[:, 1].std()), 4))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import StratifiedKFold\nprint("tabel ablasi kelompok fitur dengan lima benih pemisahan, rata rata dan simpangan baku AUC, lalu apakah selisih terhadap model penuh lebih besar dari dua kali simpangan baku selisih")\nr = np.random.default_rng(0)\nn = 600\nX = r.normal(0, 1, (n, 9))\nz = X[:, :3] @ np.array([1.0, 0.7, 0.5]) + 0.25 * X[:, 3:6].sum(1) + 0.0 * X[:, 6:].sum(1)\ny = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\nkel = {"model penuh": list(range(9)), "tanpa kelompok kuat": list(range(3, 9)), "tanpa kelompok lemah": [0, 1, 2, 6, 7, 8], "tanpa kelompok derau": list(range(6))}\nres = {k: [] for k in kel}\nfor s in range(5):\n    for tr, te in StratifiedKFold(5, shuffle=True, random_state=s).split(X, y):\n        for k, c in kel.items():\n            res[k].append(roc_auc_score(y[te], LogisticRegression(max_iter=500).fit(X[tr][:, c], y[tr]).predict_proba(X[te][:, c])[:, 1]))\npen = np.array(res["model penuh"])\nprint("konfigurasi | rata rata AUC | selisih terhadap model penuh | simpangan baku selisih | selisih melampaui dua kali simpangan baku")\nfor k, v in res.items():\n    d = np.array(v) - pen\n    print(k, round(float(np.mean(v)), 3), round(float(d.mean()), 4), round(float(d.std()), 4), bool(abs(d.mean()) > 2 * d.std()) if k != "model penuh" else "-")\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, roc_auc_score\nprint("model yang sama dinilai pada dua versi data yang proporsi positifnya berbeda, statistik data dicatat bersama metrik, rata rata sepuluh ulangan")\nprint("versi data | proporsi positif | akurasi | AUC")\nfor nama, b in (("versi A", 0.0), ("versi B", -2.0), ("versi C", 2.0)):\n    res = []\n    for s in range(10):\n        r = np.random.default_rng(s)\n        def buat(n, bb):\n            X = r.normal(0, 1, (n, 4))\n            return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.2, 0.8, 0.5, 0.0]) + bb)))).astype(int)\n        X, y = buat(3000, 0.0)\n        Xt, yt = buat(3000, b)\n        m = LogisticRegression(max_iter=500).fit(X, y)\n        res.append((yt.mean(), accuracy_score(yt, m.predict(Xt)), roc_auc_score(yt, m.predict_proba(Xt)[:, 1])))\n    print(nama, *[round(float(v), 3) for v in np.mean(res, axis=0)])\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy import stats\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import StratifiedKFold\nprint("dua model dengan selisih nyata kecil dinilai pada lipatan yang sama, uji berpasangan lawan uji tidak berpasangan pada AUC sepuluh lipatan, berapa sering selisih terdeteksi pada tingkat lima persen, empat puluh ulangan data")\ndet = {"uji berpasangan": 0, "uji tidak berpasangan": 0}\nsel = []\nfor s in range(40):\n    r = np.random.default_rng(s)\n    X = r.normal(0, 1, (600, 6))\n    z = X[:, :3] @ np.array([1.0, 0.7, 0.5]) + 0.3 * X[:, 3]\n    y = (r.random(600) < 1 / (1 + np.exp(-z))).astype(int)\n    a, b = [], []\n    for tr, te in StratifiedKFold(10, shuffle=True, random_state=s).split(X, y):\n        a.append(roc_auc_score(y[te], LogisticRegression(max_iter=500).fit(X[tr], y[tr]).predict_proba(X[te])[:, 1]))\n        c = [0, 1, 2]\n        b.append(roc_auc_score(y[te], LogisticRegression(max_iter=500).fit(X[tr][:, c], y[tr]).predict_proba(X[te][:, c])[:, 1]))\n    sel.append(np.mean(np.array(a) - np.array(b)))\n    det["uji berpasangan"] += int(stats.ttest_rel(a, b).pvalue < 0.05)\n    det["uji tidak berpasangan"] += int(stats.ttest_ind(a, b).pvalue < 0.05)\nprint("selisih rata rata AUC antar model", round(float(np.mean(sel)), 4))\nfor k, v in det.items():\n    print(k, round(v / 40, 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("skor validasi dan uji dicatat tiap putaran boosting, dibandingkan memilih putaran terbaik menurut validasi dengan memakai putaran terakhir, rata rata sepuluh ulangan")\nprint("cara memilih putaran | rata rata putaran terpilih | AUC uji")\nres = {"putaran terakhir": [], "putaran terbaik menurut validasi": []}\nrb = []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X[:, :3] @ np.array([1.0, 0.8, 0.6])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(300)\n    Xv, yv = buat(500)\n    Xt, yt = buat(3000)\n    m = GradientBoostingClassifier(n_estimators=150, learning_rate=0.2, max_depth=3, random_state=s).fit(X, y)\n    sv = [roc_auc_score(yv, p[:, 1]) for p in m.staged_predict_proba(Xv)]\n    st = [roc_auc_score(yt, p[:, 1]) for p in m.staged_predict_proba(Xt)]\n    k = int(np.argmax(sv))\n    res["putaran terakhir"].append(st[-1])\n    res["putaran terbaik menurut validasi"].append(st[k])\n    rb.append(k + 1)\nprint("putaran terakhir", 150, round(float(np.mean(res["putaran terakhir"])), 3))\nprint("putaran terbaik menurut validasi", round(float(np.mean(rb)), 1), round(float(np.mean(res["putaran terbaik menurut validasi"])), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("sepuluh benih model pada data yang sama, melaporkan benih terbaik menurut data uji lawan rata rata semua benih lawan benih terbaik menurut validasi, dengan data uji baru yang tidak dipakai memilih, rata rata dua puluh ulangan data")\nprint("cara melaporkan | AUC yang dilaporkan | AUC pada data segar")\nrep = {"benih terbaik menurut data uji": [], "rata rata sepuluh benih": [], "benih terbaik menurut validasi": []}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 6))\n        z = X[:, :3] @ np.array([1.0, 0.8, 0.5]) + 0.5 * np.sin(2 * X[:, 3])\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(250)\n    Xv, yv = buat(250)\n    Xt, yt = buat(250)\n    Xf, yf = buat(5000)\n    ms = [RandomForestClassifier(20, random_state=k, n_jobs=1).fit(X, y) for k in range(10)]\n    sv = [roc_auc_score(yv, m.predict_proba(Xv)[:, 1]) for m in ms]\n    st = [roc_auc_score(yt, m.predict_proba(Xt)[:, 1]) for m in ms]\n    sf = [roc_auc_score(yf, m.predict_proba(Xf)[:, 1]) for m in ms]\n    i = int(np.argmax(st))\n    rep["benih terbaik menurut data uji"].append((st[i], sf[i]))\n    rep["rata rata sepuluh benih"].append((np.mean(st), np.mean(sf)))\n    j = int(np.argmax(sv))\n    rep["benih terbaik menurut validasi"].append((st[j], sf[j]))\nfor k, v in rep.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nimport json\nfrom sklearn.linear_model import LogisticRegression\nprint("koefisien regresi logistik disimpan sebagai teks json tanpa pickle lalu dimuat kembali, selisih prediksi terbesar untuk penyimpanan penuh dan untuk koefisien yang dibulatkan")\nr = np.random.default_rng(0)\nX = r.normal(0, 1, (2000, 5))\ny = (r.random(2000) < 1 / (1 + np.exp(-(X @ np.array([1.2, 0.8, 0.5, 0.2, 0.0]))))).astype(int)\nm = LogisticRegression(max_iter=1000).fit(X, y)\np0 = m.predict_proba(X)[:, 1]\ndef muat(teks):\n    d = json.loads(teks)\n    w, b = np.array(d["koef"]), d["bias"]\n    return 1 / (1 + np.exp(-(X @ w + b)))\npenuh = json.dumps({"koef": m.coef_[0].tolist(), "bias": float(m.intercept_[0])})\nbulat = json.dumps({"koef": [round(v, 2) for v in m.coef_[0]], "bias": round(float(m.intercept_[0]), 2)})\nprint("ukuran teks penuh", len(penuh), "ukuran teks dibulatkan", len(bulat))\nprint("selisih prediksi terbesar, penyimpanan penuh", float(np.abs(muat(penuh) - p0).max()))\nprint("selisih prediksi terbesar, dibulatkan dua desimal", round(float(np.abs(muat(bulat) - p0).max()), 4))\nprint("porsi keputusan pada ambang setengah yang berubah setelah pembulatan", round(float(np.mean((muat(bulat) > 0.5) != (p0 > 0.5))), 4))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.preprocessing import StandardScaler\nprint("hasil dilaporkan dari log yang lupa mencatat langkah standardisasi, mengulang dari log memberi hasil berbeda, tetangga terdekat, rata rata sepuluh ulangan")\nprint("pengulangan | AUC uji")\nres = {"asli, dengan standardisasi": [], "diulang dari log tanpa langkah standardisasi": [], "diulang lengkap dari log yang benar": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 5)) * np.array([1, 1, 1, 100, 100])\n        z = (X[:, :3] / 1) @ np.array([1.2, 0.8, 0.5]) + 0.0 * X[:, 3]\n        return X, (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n    X, y = buat(500)\n    Xt, yt = buat(3000)\n    sc = StandardScaler().fit(X)\n    asli = roc_auc_score(yt, KNeighborsClassifier(25).fit(sc.transform(X), y).predict_proba(sc.transform(Xt))[:, 1])\n    tanpa = roc_auc_score(yt, KNeighborsClassifier(25).fit(X, y).predict_proba(Xt)[:, 1])\n    lengkap = roc_auc_score(yt, KNeighborsClassifier(25).fit(StandardScaler().fit(X).transform(X), y).predict_proba(StandardScaler().fit(X).transform(Xt))[:, 1])\n    res["asli, dengan standardisasi"].append(asli)\n    res["diulang dari log tanpa langkah standardisasi"].append(tanpa)\n    res["diulang lengkap dari log yang benar"].append(lengkap)\nfor k, v in res.items():\n    print(k, round(float(np.mean(v)), 3))\n'

A1 = """
def id_konfigurasi(cfg):
    import hashlib
    import json
    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:8]
"""
A2 = """
def hash_data(baris):
    import hashlib
    teks = "\\n".join(",".join(str(v) for v in b) for b in baris)
    return hashlib.sha256(teks.encode()).hexdigest()[:8]
"""
A3 = """
def catat_run(log, nama, params, metrik):
    import json
    log.append(json.dumps({"nama": nama, "params": params, "metrik": metrik}, sort_keys=True))
    return log
"""
A4 = """
def run_terbaik(log, metrik, tinggi=True):
    import json
    terbaik = None
    nilai = None
    for t in log:
        r = json.loads(t)
        v = r["metrik"][metrik]
        if nilai is None or (v > nilai if tinggi else v < nilai):
            nilai = v
            terbaik = r["nama"]
    return terbaik
"""
B1 = """
def melampaui_derau(selisih, sd_seed, faktor=2):
    return abs(selisih) > faktor * sd_seed
"""
B2 = """
def seed_terbaik_menurut_val(val, uji):
    if not val:
        return None
    i = 0
    for k in range(1, len(val)):
        if val[k] > val[i]:
            i = k
    return uji[i]
"""
B3 = """
def selisih_berpasangan(a, b):
    n = len(a)
    if n < 2:
        return None
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    sd = (sum((v - m) ** 2 for v in d) / (n - 1)) ** 0.5
    return (round(m, 4), round(sd / n ** 0.5, 4))
"""
B4 = """
def statistik_data(y, x):
    if not y:
        return None
    return {"n": len(y), "positif": round(sum(y) / len(y), 3), "rata_x": round(sum(x) / len(x), 3)}
"""
C1 = """
def iterasi_terbaik(skor_val):
    if not skor_val:
        return None
    i = 0
    for k in range(1, len(skor_val)):
        if skor_val[k] > skor_val[i]:
            i = k
    return i + 1
"""
C2 = """
def muat_koef(teks):
    import json
    d = json.loads(teks)
    return (d["koef"], d["bias"])
"""
C3 = """
def beda_konfigurasi(a, b):
    return sorted(k for k in set(a) | set(b) if a.get(k, "<tidak ada>") != b.get(k, "<tidak ada>"))
"""
C4 = """
def bisa_direproduksi(log_run, konfig_wajib):
    p = log_run.get("params", {})
    return all(k in p for k in konfig_wajib)
"""

l1 = lesson(
    "H5-04-1",
    "Dasar pencatatan: benih acak, sidik jari data, dan id konfigurasi",
    35,
    [
        "Menjelaskan mengapa hasil eksperimen yang tidak dicatat tidak dapat dipercaya atau diulang",
        "Mengukur seberapa besar benih acak menggeser metrik pada data yang sama",
        "Membuat sidik jari data dan id konfigurasi dengan hash yang stabil",
        "Menyimpan catatan run sebagai baris json dan membacanya kembali"
    ],
    [
        tb("Mengapa eksperimen perlu dicatat", "Pengembangan model berisi puluhan sampai ratusan percobaan: fitur ditambah, parameter diubah, data dibersihkan ulang. Tanpa catatan, yang tersisa hanya ingatan tentang model yang tampak paling baik. Seminggu kemudian tidak ada yang tahu data versi mana yang dipakai, benih berapa, atau langkah praproses apa. Pencatatan eksperimen adalah kebiasaan menyimpan semua hal yang menentukan hasil, supaya hasil itu dapat diperiksa, dibandingkan, dan diulang."),
        tb("Apa yang harus dicatat", "Catatan minimal satu run mencakup lima kelompok: kode atau versi kode, data dan cara membaginya, konfigurasi atau parameter, lingkungan seperti versi pustaka, dan hasil berupa metrik. Satu kelompok yang hilang sudah cukup untuk membuat run tidak dapat diulang. Kita akan melihat contoh nyata dari akibatnya di pelajaran ketiga."),
        tb("Sumber ketidakpastian yang pertama", "Banyak algoritma memakai bilangan acak: pemisahan data, inisialisasi bobot, pengambilan sampel bootstrap, urutan butir saat pelatihan. Bila benih acak tidak dikunci, dua pelatihan dengan kode dan data yang sama memberi hasil yang berbeda. Pertanyaannya adalah seberapa besar bedanya, karena itu menentukan selisih mana yang layak dipercaya."),
        CC(X1, "Kode melatih hutan acak tiga puluh pohon pada data simulasi tiga ratus butir sebanyak sepuluh kali dalam tiga cara: dengan satu aliran acak yang terus berjalan tanpa benih baru tiap kali, dengan benih sama, dan dengan sepuluh benih berbeda. AUC dihitung pada tiga ribu butir uji dan dilaporkan rentang serta simpangan baku.", "pengaruh_benih.py"),
        tb("Membaca pengaruh benih", "Dengan aliran acak yang terus berjalan, sepuluh pelatihan pada data yang sama memberi AUC dengan rentang sekitar nol koma nol satu lima tujuh dan simpangan baku sekitar nol koma nol nol empat tujuh. Dengan benih dikunci, rentang dan simpangan baku sama dengan nol: sepuluh pelatihan menghasilkan angka yang persis sama. Sepuluh benih berbeda memberi rentang sekitar nol koma nol satu enam sembilan dan simpangan baku sekitar nol koma nol nol lima, hampir sama dengan kasus aliran berjalan."),
        tb("Arti pengaruh benih", "Pada simulasi ini benih saja menggeser AUC sekitar satu koma enam sampai satu koma tujuh poin dari yang terendah ke yang tertinggi, padahal tidak ada yang berubah selain angka acak. Perbaikan model yang hanya sebesar satu poin tidak dapat dibedakan dari pergantian benih. Mengunci benih membuat hasil dapat diulang persis, tetapi tidak menghilangkan ketidakpastian itu, hanya menyembunyikannya di balik satu angka. Ukuran yang jujur adalah mengulang dengan beberapa benih."),
        tb("Sidik jari data", "Hasil bergantung pada data yang tepat, dan data berubah tanpa kita sadari: ada baris yang dibuang, kolom yang dibulatkan, urutan yang dikocok. Cara murah untuk mengenali data adalah hash, yaitu ringkasan pendek yang berubah bila isi data berubah sedikit pun. Hash dari isi data disimpan bersama catatan run, dan dua run dengan hash sama berarti memakai data yang sama."),
        CC(X2, "Kode menghitung hash sha dua lima enam dari byte matriks seribu baris, lalu membandingkan lima versi: data asli, satu nilai diubah sebesar satu per satu miliar, satu baris dibuang, tipe angka diubah ke float tiga puluh dua, dan salinan data asli. Terakhir urutan baris diacak.", "sidik_jari_data.py"),
        tb("Membaca sidik jari data", "Data asli dan salinannya memberi hash yang sama, sedangkan keempat perubahan memberi hash yang berbeda semua: perubahan satu nilai sebesar satu per satu miliar, membuang satu baris, mengganti tipe angka, dan mengacak urutan baris. Hash tidak memberi tahu apa yang berubah, hanya bahwa sesuatu berubah. Itu cukup untuk mencegah kekeliruan terbesar, yaitu membandingkan dua run yang ternyata memakai data berbeda."),
        tb("Catatan tentang hash", "Hash yang sama bukan jaminan bahwa isinya sama menurut arti bisnis. Mengacak urutan baris mengubah hash walau isi himpunan data sama, dan mengganti tipe angka mengubah hash walau nilainya sama. Kadang itu yang diinginkan dan kadang tidak. Putuskan sejak awal apa yang dihitung: byte mentah, atau isi yang sudah diurutkan dan diseragamkan tipenya. Untuk data besar, hash dihitung per berkas atau per partisi, bukan dari seluruh data dalam memori."),
        tb("Id konfigurasi", "Konfigurasi sebuah run adalah kamus parameter. Supaya run dapat dicari dan dua run dengan konfigurasi sama dikenali, konfigurasi diubah menjadi teks yang baku lalu di hash menjadi id pendek. Kuncinya adalah teks yang baku: kamus dengan isi sama tetapi urutan kunci berbeda harus memberi id sama."),
        CC(X4, "Kode membuat id run dari hash json konfigurasi dengan kunci diurutkan. Lima konfigurasi dibandingkan: asli, urutan kunci dibalik, benih diganti, nilai lima ditulis sebagai lima koma nol, dan jumlah pohon ditulis sebagai teks. Terakhir id tanpa pengurutan kunci untuk dua urutan.", "id_konfigurasi.py"),
        tb("Membaca id konfigurasi", "Urutan kunci dibalik memberi id yang sama dengan yang asli, sedangkan mengganti benih memberi id berbeda. Menulis nilai lima sebagai lima koma nol juga memberi id berbeda, begitu pula menulis jumlah pohon sebagai teks. Tanpa pengurutan kunci dua urutan memberi dua id berbeda. Jadi pengurutan kunci wajib, dan tipe nilai ikut menentukan id."),
        tb("Arti id konfigurasi", "Dua tipe galat muncul dari sini. Galat pertama, id yang berbeda untuk konfigurasi yang sama, membuat satu eksperimen tercatat dua kali. Galat kedua, id yang sama untuk konfigurasi yang berbeda, lebih berbahaya tetapi tidak terjadi di sini karena nilai yang berbeda memberi hash yang berbeda. Praktik baiknya: seragamkan tipe parameter sebelum dicatat, misalnya selalu bilangan bulat untuk jumlah pohon."),
        tb("Catatan sebagai baris json", "Format catatan paling sederhana adalah satu baris json per run di sebuah berkas teks, dengan kolom nama run, parameter, dan metrik. Format ini aman ditambah di akhir, mudah dibaca manusia, dan dapat dibaca banyak alat. Mulai dengan berkas seperti ini sebelum memakai layanan pelacak penuh, karena kebiasaan menulis catatan lebih penting daripada alatnya."),
        CC(X3, "Kode menjalankan enam konfigurasi hutan acak dan menulis tiap run sebagai satu baris json ke berkas teks di memori. Baris dibaca kembali, diurutkan menurut AUC validasi, dan run terbaik menurut validasi dibandingkan dengan nilai uji.", "catatan_json.py"),
        tb("Membaca catatan json", "Enam baris tercatat dan terbaca kembali. Run terbaik menurut validasi memakai daun minimum lima dan fraksi fitur nol koma tiga, dengan AUC validasi sekitar nol koma delapan nol nol tiga dan AUC uji sekitar nol koma tujuh delapan tiga lima. Run dengan AUC uji tertinggi mencapai sekitar nol koma tujuh delapan sembilan. Rentang validasi antar enam konfigurasi sekitar nol koma nol satu enam, dan rentang uji sekitar nol koma nol satu nol enam."),
        tb("Arti catatan json", "Catatan memungkinkan dua hal yang sulit dilakukan dari ingatan: memilih berdasarkan angka validasi dan bukan kesan, dan melaporkan nilai uji run terpilih tanpa melihat seluruh nilai uji untuk memilih. Pada contoh ini run yang dipilih validasi tidak sama dengan yang terbaik di uji, selisihnya sekitar setengah poin. Itu wajar, dan justru itulah alasan nilai uji tidak dipakai untuk memilih."),
        tb("Kebiasaan yang membuat catatan berguna", "Catatan hanya berguna bila ditulis otomatis. Bila mencatat bergantung pada kemauan di tengah malam, sebagian run akan terlewat, dan justru run yang gagal sering paling sedikit dicatat. Buat satu fungsi yang membungkus pelatihan dan penulisan catatan, lalu jalankan semua percobaan lewat fungsi itu. Catat juga run yang jelek, karena run yang jelek memberi tahu apa yang sudah dicoba dan tidak berhasil, sehingga orang lain atau diri sendiri di bulan depan tidak mengulanginya."),
        tb("Nama run dan catatan bebas", "Selain id yang dihasilkan mesin, beri tiap run satu kalimat tujuan, misalnya fitur apa yang diuji. Id membuat run dapat dicari, sedangkan kalimat tujuan membuatnya dapat dipahami. Dua hal ini saling melengkapi dan tidak saling menggantikan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi sederhana dengan satu pengacak, dan pengaruh benih bergantung pada ukuran data: dengan tiga ratus butir latih pengaruhnya sekitar satu koma enam sampai satu koma tujuh poin, dan pada data jauh lebih besar akan lebih kecil. Enam konfigurasi itu sedikit, dan selisih validasi dan uji dari satu pembagian tidak dapat digeneralisasi. Hash menunjukkan perbedaan, bukan penyebabnya."),
        E("H5-04-1-ex1", "mudah", "Tulis fungsi `id_konfigurasi(cfg)` yang mengubah kamus `cfg` menjadi teks json dengan kunci diurutkan, menghitung hash sha dua lima enam dari teks itu, dan mengembalikan delapan karakter pertama dari hash heksadesimal. Gunakan `hashlib` dan `json`.", ST("id_konfigurasi", "cfg"), PX("""
assert id_konfigurasi({"a": 1, "b": 2}) == id_konfigurasi({"b": 2, "a": 1})
assert id_konfigurasi({"a": 1}) != id_konfigurasi({"a": 2})
assert len(id_konfigurasi({})) == 8
assert id_konfigurasi({"a": 1}) != id_konfigurasi({"a": "1"})
"""), "Gunakan `json.dumps` dengan `sort_keys=True` lalu `hexdigest` dan ambil delapan karakter pertama.", X(A1)),
        E("H5-04-1-ex2", "sedang", "Tulis fungsi `hash_data(baris)` yang menerima daftar baris, tiap baris daftar nilai. Gabungkan nilai tiap baris dengan koma, gabungkan baris dengan baris baru, lalu kembalikan delapan karakter pertama hash sha dua lima enam teks itu.", ST("hash_data", "baris"), PX("""
assert hash_data([[1, 2], [3, 4]]) == hash_data([[1, 2], [3, 4]])
assert hash_data([[1, 2], [3, 4]]) != hash_data([[3, 4], [1, 2]])
assert hash_data([[1, 2]]) != hash_data([[1, 3]])
assert len(hash_data([])) == 8
"""), "Ubah tiap nilai menjadi teks dengan `str` sebelum digabung.", X(A2)),
        E("H5-04-1-ex3", "sedang", "Tulis fungsi `catat_run(log, nama, params, metrik)` yang menambahkan satu baris teks json ke daftar `log` berisi kunci `nama`, `params`, dan `metrik` dengan kunci diurutkan, lalu mengembalikan `log`.", ST("catat_run", "log, nama, params, metrik"), PX("""
import json
log = catat_run([], "r1", {"a": 1}, {"auc": 0.7})
assert len(log) == 1
assert json.loads(log[0]) == {"nama": "r1", "params": {"a": 1}, "metrik": {"auc": 0.7}}
assert len(catat_run(log, "r2", {}, {})) == 2
assert catat_run([], "r", {}, {})[0] == '{"metrik": {}, "nama": "r", "params": {}}'
"""), "Pakai `json.dumps(..., sort_keys=True)` lalu `append`.", X(A3)),
        E("H5-04-1-ex4", "menantang", "Tulis fungsi `run_terbaik(log, metrik, tinggi=True)` yang membaca daftar baris json bentuk `{\"nama\": ..., \"params\": ..., \"metrik\": {...}}` dan mengembalikan nama run dengan nilai terbaik pada metrik yang diminta. Bila `tinggi` salah, nilai terkecil yang terbaik. Bila ada nilai sama, pilih run yang tercatat lebih dulu. Kembalikan `None` untuk log kosong.", ST("run_terbaik", "log, metrik, tinggi=True"), PX("""
import json
def baris(n, m):
    return json.dumps({"nama": n, "params": {}, "metrik": m})
assert run_terbaik([], "auc") is None
assert run_terbaik([baris("a", {"auc": 0.7}), baris("b", {"auc": 0.8})], "auc") == "b"
assert run_terbaik([baris("a", {"rmse": 3}), baris("b", {"rmse": 2})], "rmse", False) == "b"
assert run_terbaik([baris("a", {"auc": 0.7}), baris("b", {"auc": 0.7})], "auc") == "a"
"""), "Bandingkan dengan tanda lebih besar secara tegas agar run pertama menang saat seri.", X(A4)),
    ],
    [
        M("Mengunci benih lalu menganggap hasil pasti benar.", "Benih tetap hanya membuat hasil dapat diulang. Ulangi dengan beberapa benih untuk melihat besar ketidakpastian."),
        M("Membandingkan dua run tanpa memeriksa bahwa datanya sama.", "Catat hash data pada tiap run dan bandingkan dulu sebelum membandingkan metrik."),
        M("Menulis konfigurasi tanpa urutan baku.", "Urutkan kunci dan seragamkan tipe nilai sebelum membuat id."),
    ],
    [
        Q("Apa fungsi mengunci benih acak?", ["Membuat hasil dapat diulang persis", "Menghilangkan ketidakpastian model", "Membuat model lebih akurat", "Mempercepat pelatihan"], 0, "Benih tetap memberi hasil sama untuk kode dan data yang sama, tetapi tidak mengubah seberapa sensitif model pada benih.", hint="Lihat rentang dengan benih dikunci."),
        Q("Pada simulasi, kira kira berapa geser AUC hanya karena benih yang berbeda?", ["Sekitar satu sampai dua poin", "Nol", "Sekitar dua puluh poin", "Tidak dapat diukur"], 0, "Rentang sepuluh benih sekitar nol koma nol satu tujuh dan simpangan baku sekitar nol koma nol nol lima.", hint="Lihat rentang AUC."),
        Q("Apa yang ditunjukkan hash data yang berbeda antara dua run?", ["Data berubah, tanpa menyebut apa yang berubah", "Model berubah", "Metrik naik", "Benih sama"], 0, "Hash hanya mendeteksi perbedaan isi, bukan penyebab.", hint="Hash adalah ringkasan."),
        Q("Mengapa kunci json diurutkan sebelum membuat id konfigurasi?", ["Agar kamus yang sama dengan urutan berbeda memberi id sama", "Agar id lebih pendek", "Agar hash lebih aman", "Agar json lebih cepat dibaca"], 0, "Tanpa pengurutan dua urutan kunci memberi dua id berbeda.", hint="Lihat id tanpa pengurutan."),
        Q("Mengapa nilai uji tidak dipakai memilih run terbaik?", ["Pemilihan memakai nilai uji membuat nilai itu terlalu optimistis", "Nilai uji tidak pernah dicatat", "Nilai uji selalu rendah", "Validasi tidak ada"], 0, "Run yang dipilih validasi dan run terbaik di uji tidak sama, dan memilih di uji membuat laporan menjadi bias.", hint="Pilih dengan validasi."),
    ],
    [
        "Catat kode, data, konfigurasi, lingkungan, dan hasil untuk tiap run.",
        "Benih yang dikunci membuat hasil dapat diulang, bukan pasti.",
        "Hash data dan id konfigurasi membuat run dapat dikenali dan dibandingkan.",
        "Baris json per run adalah awal pencatatan yang cukup sederhana.",
    ],
    [],
)

l2 = lesson(
    "H5-04-2",
    "Membandingkan run dengan jujur: derau benih, ablasi, statistik data, dan uji berpasangan",
    35,
    [
        "Memisahkan sumber acak pada pemisahan data dan pada model",
        "Menyusun tabel ablasi dan menilai selisihnya terhadap derau",
        "Mencatat statistik data agar perubahan metrik dapat dijelaskan",
        "Membandingkan dua model pada lipatan yang sama dengan uji berpasangan"
    ],
    [
        tb("Selisih yang tampak belum tentu nyata", "Setelah ada catatan, godaan berikutnya adalah membaca tabel run dan menyimpulkan bahwa angka yang lebih tinggi berarti model yang lebih baik. Selisih kecil bisa saja berasal dari derau. Perbandingan yang jujur selalu menanyakan dulu seberapa besar derau itu, lalu apakah selisihnya melebihi derau."),
        tb("Dua sumber acak", "Pada satu proyek ada setidaknya dua sumber keacakan. Pertama pemisahan data: butir mana yang masuk latih dan mana yang masuk uji. Kedua benih model: inisialisasi, bootstrap, urutan butir. Keduanya dapat dikunci, tetapi bila dikunci, kita tidak tahu seberapa besar masing masing mengguncang hasil. Mengukurnya perlu mengganti satu sumber sambil menahan yang lain."),
        CC(Y1, "Kode memakai empat ratus butir dibagi dua sama besar. Dua puluh pengulangan dijalankan dalam tiga cara: hanya pemisahan data yang diganti, hanya benih hutan acak yang diganti, dan keduanya. Dilaporkan simpangan baku AUC hutan acak dan simpangan baku selisih AUC hutan acak dikurangi regresi logistik.", "sumber_acak.py"),
        tb("Membaca dua sumber acak", "Simpangan baku AUC hutan sekitar nol koma nol satu tujuh delapan bila hanya pemisahan diganti, sekitar nol koma nol satu lima bila hanya benih model diganti, dan sekitar nol koma nol dua bila keduanya diganti. Simpangan baku selisih terhadap regresi logistik adalah sekitar nol koma nol satu tujuh dua, nol koma nol satu lima, dan nol koma nol dua empat dua. Jadi kedua sumber sama sama penting, dan keduanya digabung memberi derau yang paling besar."),
        tb("Arti dua sumber acak", "Kedua sumber hampir sama besar pada simulasi ini. Mengunci benih model dan hanya mengganti pemisahan, atau sebaliknya, memberi gambaran derau yang terlalu kecil. Derau terbesar muncul ketika semuanya dibiarkan bebas, sekitar dua poin AUC pada satu simpangan baku selisih. Selisih kurang dari dua poin antar model pada satu pembagian data tidak dapat dibedakan dari derau."),
        tb("Ablasi", "Ablasi adalah menghilangkan satu bagian sistem, misalnya satu kelompok fitur, lalu melihat seberapa jauh metrik turun. Tabel ablasi menjawab bagian mana yang benar benar berkontribusi. Agar adil, tiap baris tabel memakai lipatan yang sama, dan yang dilaporkan adalah selisih terhadap model penuh, bukan hanya nilai mutlak."),
        CC(Y2, "Kode membangun data simulasi dengan sembilan fitur: tiga fitur kuat, tiga fitur lemah, dan tiga fitur derau. Empat konfigurasi dinilai pada lima kali validasi silang lima lipatan: model penuh, tanpa kelompok kuat, tanpa kelompok lemah, dan tanpa kelompok derau. Selisih tiap konfigurasi terhadap model penuh dibandingkan dengan dua kali simpangan baku selisih.", "tabel_ablasi.py"),
        tb("Membaca tabel ablasi", "Model penuh memberi AUC sekitar nol koma tujuh tujuh lima. Tanpa kelompok kuat turun ke sekitar nol koma lima lima enam, selisih sekitar nol koma dua satu sembilan, jauh melampaui dua kali simpangan baku selisih. Tanpa kelompok lemah turun ke sekitar nol koma tujuh lima delapan, selisih sekitar nol koma nol satu enam enam, dan tidak melampaui dua kali simpangan baku sekitar nol koma nol satu lima tiga. Tanpa kelompok derau naik sedikit ke sekitar nol koma tujuh tujuh sembilan, selisih sekitar nol koma nol nol empat tiga, dan juga tidak melampaui derau."),
        tb("Arti tabel ablasi", "Kelompok kuat jelas penting. Kelompok derau tidak memberi apa apa, dan membuangnya tidak merugikan. Kelompok lemah adalah kasus yang sulit: pada simulasi ini ia memang membawa sinyal kecil karena saya yang membuatnya, tetapi selisihnya tidak melampaui batas dua kali simpangan baku. Aturan dua kali simpangan baku adalah patokan kasar yang cenderung melewatkan efek kecil, dan tidak berarti kelompok lemah tidak berguna."),
        tb("Catatan tentang batas dua kali simpangan baku", "Dua puluh lima nilai AUC dari lima kali lima lipatan tidak saling bebas karena data latih antar lipatan saling tumpang tindih, sehingga simpangan baku selisih cenderung terlalu kecil bila dianggap derau murni. Karena itu aturan ini hanya patokan kasar untuk menyaring selisih yang jelas kecil. Untuk keputusan penting, tambah benih dan ukur kembali."),
        tb("Mencatat statistik data", "Metrik tidak berubah hanya karena model berubah. Data juga berubah: proporsi positif bergeser, ada kolom yang kosong, rata rata fitur naik. Bila statistik data dicatat bersama metrik, perubahan metrik dapat dihubungkan dengan perubahan data dan tidak dikira sebagai kemajuan atau kemunduran model."),
        CC(Y3, "Kode melatih satu regresi logistik pada data dengan proporsi positif sekitar setengah, lalu menilainya pada tiga versi data uji yang proporsi positifnya digeser lewat intersep. Dicatat proporsi positif, akurasi, dan AUC, rata rata sepuluh ulangan.", "statistik_data.py"),
        tb("Membaca statistik data", "Pada versi A proporsi positif sekitar nol koma empat sembilan delapan, akurasi sekitar nol koma tujuh tiga empat, dan AUC sekitar nol koma delapan satu empat. Pada versi B proporsi positif turun ke sekitar nol koma satu sembilan empat, akurasi turun ke sekitar nol koma enam empat empat, dan AUC sekitar nol koma delapan dua satu. Pada versi C proporsi positif naik ke sekitar nol koma delapan nol sembilan, akurasi sekitar nol koma enam tiga delapan, dan AUC sekitar nol koma delapan dua lima."),
        tb("Arti statistik data", "Akurasi turun sekitar sembilan sampai sepuluh poin pada dua versi yang proporsinya bergeser, sedangkan AUC bergerak kurang dari dua poin. Tanpa catatan proporsi positif, orang bisa mengira modelnya rusak. Dengan catatan, jelas bahwa data ujinya berbeda, dan akurasi yang memakai ambang tetap kemungkinan besar ikut terkena geseran itu, penjelasan yang masuk akal tetapi tidak diuji secara terpisah. Saya tidak menguji penjelasan rinci mengapa AUC bergerak pelan ke atas, jadi gerakan kecil itu tidak perlu ditafsirkan."),
        tb("Perbandingan berpasangan", "Bila dua model dinilai pada lipatan yang sama, nilai lipatan yang mudah dan lipatan yang sulit memengaruhi keduanya dengan cara serupa. Uji berpasangan memakai selisih per lipatan, sehingga kesulitan lipatan saling meniadakan. Uji tidak berpasangan menganggap dua daftar nilai berasal dari kelompok berbeda dan mencampur variasi antar lipatan ke dalam derau."),
        CC(Y4, "Kode membandingkan regresi logistik dengan tiga fitur lawan tiga ditambah satu fitur lemah pada sepuluh lipatan yang sama. Dilakukan empat puluh ulangan data. Untuk tiap ulangan dihitung uji t berpasangan dan uji t tidak berpasangan, lalu dicatat berapa sering p kurang dari nol koma nol lima.", "uji_berpasangan.py"),
        tb("Membaca uji berpasangan", "Selisih rata rata AUC antar kedua model sekitar nol koma nol nol lima, sangat kecil. Uji berpasangan mendeteksinya pada sekitar dua belas koma lima persen ulangan, yaitu lima dari empat puluh. Uji tidak berpasangan tidak mendeteksinya sama sekali, nol dari empat puluh. Angka dua belas koma lima persen adalah daya uji, bukan tingkat galat, karena selisihnya memang ada pada simulasi ini."),
        tb("Arti uji berpasangan", "Pada selisih sekecil ini kedua uji sama sama jarang mendeteksi, tetapi uji berpasangan jelas lebih peka karena membuang variasi antar lipatan. Tetap ingat bahwa lipatan validasi silang tidak bebas, sehingga nilai p dari uji ini cenderung terlalu optimistis. Pakai uji ini sebagai alat membandingkan kepekaan, bukan sebagai bukti kuat bahwa satu model lebih baik."),
        tb("Cara menyajikan perbandingan", "Sajikan perbandingan sebagai rata rata dengan simpangan baku dari beberapa benih, bukan satu angka. Tulis jumlah benih dan cara pembagian data di bawah tabel. Pembaca yang melihat dua model dengan rata rata hampir sama dan simpangan baku besar akan paham bahwa pilihan di antaranya tidak penting, dan itu informasi yang berguna. Laporan yang hanya menampilkan satu angka terbaik menyembunyikan informasi ini."),
        tb("Kapan perlu lebih banyak ulangan", "Tambah ulangan bila selisih berada di sekitar batas derau dan keputusannya mahal, misalnya mengganti model di produksi. Bila selisihnya jelas besar, seperti kelompok kuat pada tabel ablasi, lima ulangan sudah cukup. Biaya ulangan perlu seimbang dengan taruhan keputusan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan dua puluh pengulangan atau empat puluh ulangan terlalu sedikit untuk mengukur simpangan baku dengan teliti. Tabel ablasi memakai satu pembagian peran fitur yang saya tentukan sendiri, dan hasil pada kelompok lemah tergantung pada kekuatan yang saya pilih. Angka dua belas koma lima persen dari empat puluh ulangan berarti lima kejadian, sehingga bergantung sekali pada benih."),
        E("H5-04-2-ex1", "mudah", "Tulis fungsi `melampaui_derau(selisih, sd_seed, faktor=2)` yang mengembalikan benar bila nilai mutlak `selisih` lebih besar dari `faktor * sd_seed`.", ST("melampaui_derau", "selisih, sd_seed, faktor=2"), PX("""
assert melampaui_derau(0.01, 0.02) is False
assert melampaui_derau(-0.05, 0.02) is True
assert melampaui_derau(0.04, 0.02) is False
assert melampaui_derau(0.04, 0.02, 1) is True
"""), "Gunakan `abs` dan perbandingan tegas.", X(B1)),
        E("H5-04-2-ex2", "sedang", "Tulis fungsi `seed_terbaik_menurut_val(val, uji)` yang memilih indeks dengan nilai `val` terbesar, dan bila ada nilai sama memilih indeks yang lebih awal, lalu mengembalikan nilai `uji` pada indeks itu. Kembalikan `None` bila `val` kosong.", ST("seed_terbaik_menurut_val", "val, uji"), PX("""
assert seed_terbaik_menurut_val([0.7, 0.8, 0.75], [0.6, 0.5, 0.9]) == 0.5
assert seed_terbaik_menurut_val([], []) is None
assert seed_terbaik_menurut_val([0.7, 0.7], [0.1, 0.2]) == 0.1
"""), "Telusuri indeks dan ganti hanya bila nilai baru lebih besar.", X(B2)),
        E("H5-04-2-ex3", "sedang", "Tulis fungsi `statistik_data(y, x)` yang mengembalikan kamus dengan kunci `n` berisi banyak butir, `positif` berisi proporsi label satu dibulatkan tiga desimal, dan `rata_x` berisi rata rata `x` dibulatkan tiga desimal. Kembalikan `None` bila `y` kosong.", ST("statistik_data", "y, x"), PX("""
assert statistik_data([1, 0, 0, 0], [1, 2, 3, 4]) == {"n": 4, "positif": 0.25, "rata_x": 2.5}
assert statistik_data([], []) is None
assert statistik_data([1, 1], [0.5, 1.5]) == {"n": 2, "positif": 1.0, "rata_x": 1.0}
"""), "Proporsi positif adalah jumlah label dibagi banyak butir.", X(B4)),
        E("H5-04-2-ex4", "menantang", "Tulis fungsi `selisih_berpasangan(a, b)` yang menghitung selisih per pasangan `a - b`, lalu mengembalikan pasangan rata rata selisih dan galat baku rata rata, yaitu simpangan baku sampel selisih (pembagi `n - 1`) dibagi akar `n`. Bulatkan keduanya empat desimal. Kembalikan `None` bila kurang dari dua pasangan.", ST("selisih_berpasangan", "a, b"), PX("""
assert selisih_berpasangan([0.8, 0.7, 0.9], [0.7, 0.6, 0.8]) == (0.1, 0.0)
assert selisih_berpasangan([1], [0]) is None
assert selisih_berpasangan([3, 5], [1, 1]) == (3.0, 1.0)
"""), "Simpangan baku sampel memakai pembagi `n - 1`.", X(B3)),
    ],
    [
        M("Menyimpulkan model lebih baik dari selisih satu pembagian data.", "Ulangi dengan banyak benih dan pembagian, lalu bandingkan selisih dengan derau."),
        M("Menyajikan tabel ablasi hanya dengan nilai mutlak.", "Sajikan selisih terhadap model penuh bersama simpangan baku selisih."),
        M("Membandingkan metrik tanpa mencatat statistik data.", "Catat proporsi positif dan ringkasan fitur agar perubahan metrik dapat dijelaskan."),
    ],
    [
        Q("Pada simulasi, sumber acak mana yang paling besar menggeser hasil?", ["Keduanya diganti sekaligus", "Hanya benih model", "Tidak ada", "Hanya pemisahan data"], 0, "Simpangan baku selisih sekitar nol koma nol dua empat dua pada keduanya diganti dan sekitar nol koma nol satu lima sampai nol koma nol satu tujuh pada yang lain.", hint="Lihat tiga baris."),
        Q("Pada tabel ablasi, apa arti selisih yang tidak melampaui dua kali simpangan baku?", ["Efeknya tidak jelas terpisah dari derau, bukan pasti nol", "Fitur pasti tidak berguna", "Model rusak", "Data bocor"], 0, "Kelompok lemah punya sinyal kecil yang tidak lolos patokan kasar.", hint="Patokan kasar."),
        Q("Apa yang dijelaskan oleh statistik data pada contoh proporsi positif?", ["Akurasi turun karena data uji bergeser, bukan karena model rusak", "AUC naik banyak", "Model dilatih ulang", "Benih berubah"], 0, "Akurasi turun sekitar sembilan sampai sepuluh poin sedangkan AUC bergerak kurang dari dua poin.", hint="Bandingkan akurasi dan AUC."),
        Q("Mengapa uji berpasangan lebih peka dari uji tidak berpasangan pada lipatan yang sama?", ["Ia membuang variasi antar lipatan lewat selisih per lipatan", "Ia memakai lebih banyak data", "Ia mengubah metrik", "Ia mengurangi jumlah lipatan"], 0, "Kesulitan lipatan memengaruhi kedua model dengan cara serupa dan saling meniadakan.", hint="Selisih per lipatan."),
        Q("Berapa kali uji berpasangan mendeteksi selisih pada empat puluh ulangan?", ["Sekitar lima kali, dua belas koma lima persen", "Hampir selalu", "Tidak pernah", "Dua puluh kali"], 0, "Uji tidak berpasangan tidak mendeteksi sama sekali.", hint="Lihat dua angka."),
    ],
    [
        "Selisih metrik harus dibandingkan dengan derau yang diukur dari banyak benih.",
        "Tabel ablasi melaporkan selisih terhadap model penuh.",
        "Statistik data dicatat agar perubahan metrik dapat dijelaskan.",
        "Uji berpasangan memakai selisih per lipatan dan lebih peka pada lipatan yang sama.",
    ],
    [],
)

l3 = lesson(
    "H5-04-3",
    "Dari catatan ke laporan: putaran terbaik, benih terbaik, penyimpanan model, dan pengulangan dari log",
    35,
    [
        "Mencatat kurva per iterasi dan memilih iterasi dengan validasi",
        "Mengenali dan menghindari pelaporan benih terbaik",
        "Menyimpan dan memuat parameter model dalam format teks",
        "Menguji apakah sebuah run dapat diulang dari catatannya"
    ],
    [
        tb("Catatan juga mencakup perjalanan pelatihan", "Satu angka akhir tidak menceritakan bagaimana model sampai di sana. Untuk model yang dilatih bertahap seperti boosting dan jaringan saraf, catat skor validasi pada tiap iterasi. Kurva itu memberi tahu kapan model berhenti belajar dan kapan mulai menghafal, dan memungkinkan memilih iterasi dengan alasan yang dapat diperiksa."),
        CC(Z1, "Kode melatih boosting seratus lima puluh putaran dengan laju belajar nol koma dua pada tiga ratus butir, mencatat AUC validasi dan uji pada tiap putaran, lalu membandingkan memakai putaran terakhir dengan memakai putaran terbaik menurut validasi. Rata rata sepuluh ulangan.", "kurva_iterasi.py"),
        tb("Membaca kurva iterasi", "Memakai putaran terakhir memberi AUC uji sekitar nol koma tujuh tiga lima. Memakai putaran terbaik menurut validasi memberi sekitar nol koma tujuh lima enam, dengan putaran terpilih rata rata sekitar empat belas koma sembilan. Selisihnya sekitar dua poin AUC, hanya dengan berhenti lebih awal."),
        tb("Arti kurva iterasi", "Dugaan yang masuk akal, tetapi tidak diuji, adalah bahwa laju belajar yang besar membuat model menghafal data latih dalam sekitar lima belas putaran, dan putaran sisanya tidak membantu bahkan merugikan. Catatan per putaran membuat ini terlihat, dan pemilihan putaran memakai data validasi, bukan data uji. Bila hanya skor akhir yang dicatat, kerugian ini tidak pernah terlihat."),
        tb("Godaan melaporkan benih terbaik", "Setelah beberapa benih dijalankan, mudah sekali melaporkan yang tertinggi. Skor tertinggi dari sepuluh percobaan hampir pasti di atas rata rata, bahkan bila semua percobaan identik secara statistik. Melaporkan skor terbaik tanpa menyebut sepuluh percobaan adalah bentuk memilih hasil yang menguntungkan."),
        CC(Z2, "Kode melatih sepuluh hutan acak dengan benih berbeda pada data yang sama, lalu menilai tiga cara melaporkan: benih dengan AUC tertinggi pada data uji, rata rata sepuluh benih, dan benih terbaik menurut data validasi. Tiap angka yang dilaporkan dibandingkan dengan AUC pada lima ribu butir segar yang tidak dipakai memilih. Rata rata dua puluh ulangan data.", "benih_terbaik.py"),
        tb("Membaca laporan benih", "Benih terbaik menurut data uji dilaporkan sekitar nol koma tujuh empat delapan, tetapi pada data segar hanya sekitar nol koma tujuh tiga dua. Rata rata sepuluh benih dilaporkan sekitar nol koma tujuh dua enam dan pada data segar sekitar nol koma tujuh dua sembilan. Benih terbaik menurut validasi dilaporkan sekitar nol koma tujuh tiga dan pada data segar sekitar nol koma tujuh dua sembilan."),
        tb("Arti laporan benih", "Melaporkan benih terbaik menurut data uji melebih lebihkan sekitar satu koma enam poin. Dua cara jujur, rata rata benih dan benih terbaik menurut validasi, melaporkan angka yang dekat dengan kenyataan pada data segar. Perbedaan kualitas sebenarnya antar benih pada data segar kecil, sekitar nol koma nol nol tiga, jadi pilihan benih bukan tempat mencari perbaikan."),
        tb("Menyimpan model sebagai teks", "Model perlu disimpan agar hasil dapat dipakai ulang. Untuk model sederhana seperti regresi logistik, cukup simpan koefisien dan bias sebagai json, yang dapat dibaca manusia, dapat dibandingkan dengan perubahan versi, dan tidak berisiko seperti format biner yang menjalankan kode saat dimuat. Untuk model besar ada format khusus, tetapi prinsipnya sama: simpan semua angka yang menentukan prediksi."),
        CC(Z3, "Kode melatih regresi logistik pada dua ribu butir, menyimpan koefisien dan bias sebagai teks json penuh dan sebagai teks yang dibulatkan dua desimal, lalu memuat keduanya kembali dan membandingkan prediksi dengan model asli.", "simpan_koefisien.py"),
        tb("Membaca penyimpanan koefisien", "Teks penuh panjangnya sekitar seratus empat puluh satu karakter dan memuat ulang prediksi yang identik sampai ketelitian bilangan desimal komputer, selisih terbesar sekitar nol. Teks yang dibulatkan panjangnya sekitar lima puluh lima karakter, selisih prediksi terbesar sekitar nol koma nol nol lima empat, dan porsi keputusan pada ambang setengah yang berubah sekitar nol koma nol nol satu lima, yaitu tiga dari dua ribu butir."),
        tb("Arti penyimpanan koefisien", "Pembulatan membuat catatan lebih singkat tetapi tidak identik. Selisih kecil itu mungkin tidak penting untuk laporan, namun penting bila hasil harus persis sama untuk audit. Putuskan sejak awal apakah catatan dipakai untuk membaca atau untuk memulihkan model, dan simpan penuh bila yang kedua. Alat pelacak eksperimen seperti MLflow dan Weights and Biases melakukan penyimpanan seperti ini dan menambah antarmuka untuk mencari, tetapi tidak menggantikan kebiasaan memikirkan apa yang perlu dicatat."),
        tb("Pengulangan dari catatan", "Ujian terakhir pencatatan adalah mengulang. Ambil catatan satu run, jalankan ulang hanya dari isinya, dan lihat apakah metrik cocok. Bila tidak cocok, ada yang belum dicatat. Ujian ini jarang dilakukan sampai ada kebutuhan mendesak, padahal kekurangan catatan paling murah ditemukan sebelum kebutuhan itu datang."),
        CC(Z4, "Kode membuat data dengan tiga fitur informatif berskala satu dan dua fitur derau berskala seratus, lalu melatih tetangga terdekat dengan dua puluh lima tetangga. Dibandingkan tiga hasil: model asli dengan standardisasi, pengulangan dari log yang lupa mencatat standardisasi, dan pengulangan dari log yang lengkap. Rata rata sepuluh ulangan.", "ulang_dari_log.py"),
        tb("Membaca pengulangan dari log", "Model asli memberi AUC uji sekitar nol koma tujuh delapan empat. Pengulangan dari log yang lengkap memberi angka yang sama persis. Pengulangan dari log yang tidak mencatat langkah standardisasi memberi sekitar nol koma lima nol dua, hampir setara tebakan acak."),
        tb("Arti pengulangan dari log", "Langkah praproses yang tidak dicatat dapat mengubah hasil secara drastis. Contoh ini memakai skala fitur yang ekstrem dan model berbasis jarak, sehingga dampaknya besar. Pada model pohon, dampak lupa standardisasi hampir tidak ada, tetapi lupa mencatat cara menangani nilai kosong atau cara membagi data bisa sama merusaknya. Daftar yang wajib ada pada log perlu diperiksa mesin, bukan diandalkan pada ingatan."),
        tb("Daftar periksa log", "Log yang layak memuat benih, versi atau hash data, langkah praproses beserta parameternya, jenis model beserta parameternya, versi pustaka, dan metrik dengan data yang dipakai menghitungnya. Fungsi yang memeriksa daftar ini sebelum run disimpan mencegah catatan yang cacat. Menolak menyimpan run yang tidak lengkap lebih baik daripada menyimpannya lalu menemukan kekurangannya sebulan kemudian."),
        tb("Mencatat data uji dengan hati hati", "Data uji sebaiknya dipakai sedikit mungkin kali. Setiap kali nilai uji dilihat dan memengaruhi keputusan, data uji berubah menjadi data validasi tanpa kita sadari. Catat kapan nilai uji dihitung, dan batasi pada keputusan akhir. Catatan yang menunjukkan nilai uji dihitung pada dua puluh run adalah tanda peringatan bahwa laporan akhir mungkin terlalu optimistis."),
        tb("Catatan untuk kerja tim", "Pada kerja tim catatan menjadi bahasa bersama. Orang yang tidak ikut menjalankan percobaan dapat membaca tabel run dan bertanya mengapa satu konfigurasi dipilih. Pastikan catatan dapat dicari menurut id, menurut data, dan menurut metrik, dan simpan di tempat yang sama dengan kode supaya versi kode dapat dilacak dari run. Pemilik catatan perlu jelas, karena catatan tanpa pemilik cepat usang."),
        tb("Menyimpan lingkungan", "Hasil yang sama persis tidak dijamin walau kode, data, dan benih sama, bila versi pustaka berbeda. Algoritma dapat berubah antar versi, begitu pula nilai bawaan parameter. Catat versi pustaka utama seperti numpy dan sklearn bersama setiap run, atau simpan berkas kebutuhan lengkap. Bila hasil berbeda setelah pembaruan pustaka, catatan versi memberi petunjuk pertama."),
        tb("Ukuran catatan yang wajar", "Catatan tidak perlu menyimpan semua prediksi. Cukup simpan hash data, parameter, metrik ringkas, dan lokasi artefak besar bila ada. Catatan yang terlalu berat membuat orang malas menulisnya, sedangkan catatan yang terlalu ringan tidak cukup untuk mengulang. Mulailah dengan lima kelompok tadi dan tambah bila ada run yang ternyata tidak dapat diulang."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan angka adalah rata rata sepuluh sampai dua puluh ulangan. Contoh tetangga terdekat memakai skala yang saya buat ekstrem untuk membuat efeknya terlihat. Selisih dua poin pada kurva iterasi berlaku untuk laju belajar yang besar yang saya pilih, dan pada laju belajar kecil selisihnya akan berbeda. Contoh benih memakai data kecil dua ratus lima puluh butir, sehingga selisih benih terbaik lebih besar dari pada data besar."),
        E("H5-04-3-ex1", "mudah", "Tulis fungsi `iterasi_terbaik(skor_val)` yang mengembalikan nomor iterasi dengan skor validasi tertinggi, dihitung mulai dari satu. Bila ada skor sama, pilih iterasi lebih awal. Kembalikan `None` bila daftar kosong.", ST("iterasi_terbaik", "skor_val"), PX("""
assert iterasi_terbaik([0.5, 0.7, 0.6]) == 2
assert iterasi_terbaik([]) is None
assert iterasi_terbaik([0.9, 0.8, 0.9]) == 1
assert iterasi_terbaik([0.1]) == 1
"""), "Ganti kandidat hanya bila skor baru lebih besar, lalu tambah satu pada indeks.", X(C1)),
        E("H5-04-3-ex2", "sedang", "Tulis fungsi `muat_koef(teks)` yang membaca teks json berisi kunci `koef` dan `bias` dan mengembalikan pasangan berisi daftar koefisien dan bias.", ST("muat_koef", "teks"), PX("""
assert muat_koef('{"koef": [1.5, -2], "bias": 0.25}') == ([1.5, -2], 0.25)
assert muat_koef('{"koef": [], "bias": 0}') == ([], 0)
assert muat_koef('{"bias": 1, "koef": [3]}') == ([3], 1)
"""), "Gunakan `json.loads` dan ambil dua kunci.", X(C2)),
        E("H5-04-3-ex3", "sedang", "Tulis fungsi `beda_konfigurasi(a, b)` yang mengembalikan daftar terurut kunci yang nilainya berbeda antara kamus `a` dan `b`, termasuk kunci yang hanya ada pada salah satunya.", ST("beda_konfigurasi", "a, b"), PX("""
assert beda_konfigurasi({"a": 1, "b": 2}, {"a": 1, "b": 3}) == ["b"]
assert beda_konfigurasi({"a": 1}, {"a": 1}) == []
assert beda_konfigurasi({"a": 1}, {"a": 1, "c": 0}) == ["c"]
assert beda_konfigurasi({}, {}) == []
"""), "Gabungkan himpunan kunci lalu bandingkan dengan nilai bawaan yang tidak mungkin muncul.", X(C3)),
        E("H5-04-3-ex4", "menantang", "Tulis fungsi `bisa_direproduksi(log_run, konfig_wajib)` yang mengembalikan benar bila semua nama pada daftar `konfig_wajib` ada sebagai kunci pada kamus `log_run[\"params\"]`. Bila `log_run` tidak punya kunci `params`, anggap kosong.", ST("bisa_direproduksi", "log_run, konfig_wajib"), PX("""
assert bisa_direproduksi({"params": {"benih": 1, "skala": "ya"}}, ["benih", "skala"]) is True
assert bisa_direproduksi({"params": {"benih": 1}}, ["benih", "skala"]) is False
assert bisa_direproduksi({}, []) is True
assert bisa_direproduksi({}, ["benih"]) is False
"""), "Gunakan `get` dengan kamus kosong sebagai bawaan lalu `all`.", X(C4)),
    ],
    [
        M("Hanya mencatat skor akhir model yang dilatih bertahap.", "Catat skor validasi pada tiap iterasi dan pilih iterasi dengan validasi."),
        M("Melaporkan benih terbaik menurut data uji.", "Laporkan rata rata benih dengan simpangan baku, atau pilih benih dengan validasi."),
        M("Menganggap run dapat diulang tanpa mengujinya.", "Ulangi run dari catatannya dan bandingkan metrik, serta periksa kelengkapan log secara otomatis."),
    ],
    [
        Q("Apa untungnya mencatat skor validasi tiap iterasi?", ["Iterasi terbaik dapat dipilih dengan validasi, bukan iterasi akhir", "Pelatihan lebih cepat", "Data uji tidak diperlukan", "Model lebih kecil"], 0, "Putaran terbaik memberi AUC sekitar nol koma tujuh lima enam lawan sekitar nol koma tujuh tiga lima untuk putaran terakhir.", hint="Bandingkan dua angka."),
        Q("Mengapa melaporkan benih terbaik menurut data uji menyesatkan?", ["Skor tertinggi dari banyak percobaan condong di atas kenyataan", "Benih tidak berpengaruh", "Data uji terlalu kecil", "Benih terbaik selalu salah"], 0, "Skor dilaporkan sekitar nol koma tujuh empat delapan tetapi hanya sekitar nol koma tujuh tiga dua pada data segar.", hint="Bandingkan laporan dan data segar."),
        Q("Cara melaporkan mana yang dekat dengan kenyataan pada data segar?", ["Rata rata benih atau benih terbaik menurut validasi", "Benih terbaik menurut data uji", "Benih terburuk", "Benih pertama saja"], 0, "Keduanya sekitar nol koma tujuh dua sampai nol koma tujuh tiga dan cocok dengan data segar.", hint="Dua cara yang jujur."),
        Q("Apa risiko membulatkan koefisien saat menyimpan model?", ["Prediksi tidak persis sama dengan model asli", "Model tidak dapat dimuat", "Hash berubah menjadi sama", "Benih hilang"], 0, "Selisih prediksi terbesar sekitar nol koma nol nol lima empat pada contoh.", hint="Bandingkan dua penyimpanan."),
        Q("Apa pelajaran dari pengulangan log yang lupa mencatat standardisasi?", ["Langkah praproses yang tidak dicatat dapat menghancurkan pengulangan", "Standardisasi selalu menurunkan AUC", "Tetangga terdekat tidak dapat diulang", "Log tidak perlu diperiksa"], 0, "AUC sekitar nol koma lima nol dua lawan sekitar nol koma tujuh delapan empat pada model asli.", hint="Lihat tiga hasil."),
    ],
    [
        "Catat skor per iterasi dan pilih iterasi dengan data validasi.",
        "Laporkan rata rata benih, bukan benih terbaik menurut data uji.",
        "Simpan parameter model sebagai teks penuh bila hasil harus persis sama.",
        "Uji pengulangan dari log dan periksa kelengkapan log dengan kode.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 5"}]
write_module("H5", 4, "Pencatatan eksperimen", 105, [
    "Mencatat benih, data, konfigurasi, dan metrik tiap run dengan id yang stabil",
    "Membandingkan run dengan memperhitungkan derau benih, ablasi, dan uji berpasangan",
    "Melaporkan hasil dengan jujur dan memastikan run dapat diulang dari catatannya"
], [l1, l2, l3], video, REF)
