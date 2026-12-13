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

X1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, _ = buat(1)\nXte, yte, _ = buat(2)\nprint("porsi positif", round(float(yte.mean()), 3))\nmayor = max(yte.mean(), 1 - yte.mean())\nprint("baseline mayoritas akurasi", round(float(mayor), 4), "AUC 0.5")\naturan = (Xte[:, 0] > 0).astype(int)\nprint("aturan satu fitur dengan ambang nol akurasi", round(float((aturan == yte).mean()), 4), "AUC", round(float(roc_auc_score(yte, Xte[:, 0])), 4))\nfor nama, m in (("regresi logistik", LogisticRegression(max_iter=1000)), ("pohon kedalaman tiga", DecisionTreeClassifier(max_depth=3, random_state=0)), ("boosting", GradientBoostingClassifier(random_state=0))):\n    m.fit(Xtr, ytr)\n    print(nama, "akurasi", round(float(m.score(Xte, yte)), 4), "AUC", round(float(roc_auc_score(yte, m.predict_proba(Xte)[:, 1])), 4))\n'
X2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, _ = buat(1, 6000)\nma = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\nmb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)\nXp, yp, _ = buat(3, 200000)\naa = (ma.predict(Xp) == yp).astype(float)\nab = (mb.predict(Xp) == yp).astype(float)\nprint("akurasi sebenarnya pada dua ratus ribu contoh logistik", round(float(aa.mean()), 4), "boosting", round(float(ab.mean()), 4), "selisih", round(float(ab.mean() - aa.mean()), 4))\nr = np.random.default_rng(5)\nfor n in (200, 1000, 5000):\n    benar = 0\n    sd = []\n    for _ in range(400):\n        i = r.integers(0, len(yp), n)\n        d = ab[i].mean() - aa[i].mean()\n        sd.append(d)\n        benar += d > 0\n    print("ukuran dev", n, "porsi dev yang memilih model yang benar", round(benar / 400, 3), "simpangan baku selisih", round(float(np.std(sd)), 4))\n'
X3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, _ = buat(1, 3000, 30)\nXdv, ydv, _ = buat(2, 600, 30)\nXte, yte, _ = buat(3, 20000, 30)\nr = np.random.default_rng(8)\nhasil = []\nfor k in range(100):\n    kol = [0, 1, 2] + [int(c) for c in r.choice(np.arange(3, Xtr.shape[1]), 5, replace=False)]\n    m = LogisticRegression(max_iter=500).fit(Xtr[:, kol], ytr)\n    hasil.append((roc_auc_score(ydv, m.predict_proba(Xdv[:, kol])[:, 1]), roc_auc_score(yte, m.predict_proba(Xte[:, kol])[:, 1])))\nh = np.array(hasil)\nb = int(np.argmax(h[:, 0]))\nprint("seratus variasi yang selalu memuat tiga fitur berguna ditambah lima fitur derau acak, dev enam ratus contoh")\nprint("terbaik di dev: AUC dev", round(float(h[b, 0]), 4), "AUC uji", round(float(h[b, 1]), 4))\nprint("rata rata AUC dev", round(float(h[:, 0].mean()), 4), "rata rata AUC uji", round(float(h[:, 1].mean()), 4))\nprint("AUC uji terbaik sebenarnya", round(float(h[:, 1].max()), 4), "rentang AUC uji", round(float(h[:, 1].max() - h[:, 1].min()), 4))\nprint("peringkat uji dari pilihan dev", int((h[:, 1] > h[b, 1]).sum()) + 1, "dari seratus")\n'
X4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, _ = buat(1, 8000, 0)\nXte, yte, _ = buat(2, 8000, 0)\ndef auc(kol):\n    m = GradientBoostingClassifier(random_state=0).fit(Xtr[:, kol], ytr)\n    return roc_auc_score(yte, m.predict_proba(Xte[:, kol])[:, 1])\nsemua = [0, 1, 2]\npenuh = auc(semua)\nprint("model boosting dengan tiga fitur, AUC penuh", round(float(penuh), 4))\nfor k in semua:\n    sisa = [c for c in semua if c != k]\n    print("tanpa fitur", k, "AUC", round(float(auc(sisa)), 4), "penurunan", round(float(penuh - auc(sisa)), 4))\nprint("hanya fitur nol AUC", round(float(auc([0])), 4), "hanya fitur satu dan dua", round(float(auc([1, 2])), 4))\n'
Y1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXte, yte, _ = buat(2, 20000)\nprint("kurva belajar: galat latih dan galat dev menurut jumlah data latih")\nfor nama, mk in (("regresi logistik", lambda: LogisticRegression(max_iter=1000)), ("pohon tanpa batas", lambda: DecisionTreeClassifier(random_state=0))):\n    for n in (200, 1000, 5000):\n        Xtr, ytr, _ = buat(1, n)\n        m = mk().fit(Xtr, ytr)\n        print(nama, "n", n, "galat latih", round(float(1 - m.score(Xtr, ytr)), 3), "galat dev", round(float(1 - m.score(Xte, yte)), 3))\n'
Y2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nr = np.random.default_rng(3)\nn = 20000\nX = r.normal(0, 1, (n, 4))\nsegmen = np.where(X[:, 3] > 1.0, "baru", "lama")\np = sig(-0.5 + 1.2 * X[:, 0] + 0.8 * X[:, 1])\np = np.where(segmen == "baru", sig(-0.5 + 0.2 * X[:, 0] + 0.2 * X[:, 1] + 1.5 * X[:, 2]), p)\ny = (r.random(n) < p).astype(int)\nidx = np.arange(n) < 12000\nm = LogisticRegression(max_iter=1000).fit(X[idx][:, :2], y[idx])\npred = m.predict(X[~idx][:, :2])\nyt = y[~idx]\nst = segmen[~idx]\nsalah = pred != yt\nprint("galat dev keseluruhan", round(float(salah.mean()), 3))\nfor s in ("lama", "baru"):\n    mk = st == s\n    print("segmen", s, "porsi data", round(float(mk.mean()), 3), "galat", round(float(salah[mk].mean()), 3), "porsi dari seluruh galat", round(float(salah[mk].sum() / salah.sum()), 3))\nbayes = np.minimum(p[~idx], 1 - p[~idx])\nprint("galat Bayes segmen lama", round(float(bayes[st == "lama"].mean()), 3), "segmen baru", round(float(bayes[st == "baru"].mean()), 3))\nprint("galat bila segmen baru dibuat sebaik galat Bayes", round(float((salah[st == "lama"].sum() + bayes[st == "baru"].sum()) / len(yt)), 3))\n'
Y3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, ptr = buat(1, 8000)\nXte, yte, pte = buat(2, 20000)\nbayes = float(np.minimum(pte, 1 - pte).mean())\nprint("galat Bayes dari peluang sebenarnya", round(bayes, 3))\nfor nama, m in (("regresi logistik", LogisticRegression(max_iter=1000)), ("pohon kedalaman tiga", DecisionTreeClassifier(max_depth=3, random_state=0)), ("boosting", GradientBoostingClassifier(random_state=0)), ("pohon tanpa batas", DecisionTreeClassifier(random_state=0))):\n    m.fit(Xtr, ytr)\n    lat, dev = 1 - m.score(Xtr, ytr), 1 - m.score(Xte, yte)\n    print(nama, "latih", round(float(lat), 3), "dev", round(float(dev), 3), "bias terhindarkan", round(float(lat - bayes), 3), "varians", round(float(dev - lat), 3))\n'
Y4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXte, yte, _ = buat(2, 20000)\nprint("galat dev menurut jumlah data latih, rata rata tiga benih")\nfor nama, mk in (("regresi logistik", lambda: LogisticRegression(max_iter=1000)), ("boosting", lambda: GradientBoostingClassifier(random_state=0))):\n    for n in (500, 1000, 2000, 4000, 8000):\n        e = []\n        for b in range(3):\n            Xtr, ytr, _ = buat(10 + b, n)\n            e.append(1 - mk().fit(Xtr, ytr).score(Xte, yte))\n        print(nama, "n", n, "galat dev", round(float(np.mean(e)), 4))\n'
Z1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, _ = buat(1, 4000)\nXte, yte, _ = buat(2, 4000)\nprint("model boosting yang sama dengan benih berbeda, data latih yang sama")\na = []\nfor s in range(10):\n    m = GradientBoostingClassifier(subsample=0.7, random_state=s).fit(Xtr, ytr)\n    a.append(roc_auc_score(yte, m.predict_proba(Xte)[:, 1]))\na = np.array(a)\nprint("AUC terkecil", round(float(a.min()), 4), "terbesar", round(float(a.max()), 4), "rentang", round(float(a.max() - a.min()), 4), "simpangan baku", round(float(a.std()), 4))\nm2 = LogisticRegression(max_iter=1000).fit(Xtr, ytr)\nprint("AUC regresi logistik", round(float(roc_auc_score(yte, m2.predict_proba(Xte)[:, 1])), 4))\nprint("jumlah benih yang boostingnya melampaui logistik", int((a > roc_auc_score(yte, m2.predict_proba(Xte)[:, 1])).sum()), "dari sepuluh")\n'
Z2 = '\nimport hashlib\nimport json\ndef kunci(cfg):\n    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:8]\nLOG = []\ndef catat(cfg, metrik):\n    LOG.append({"id": kunci(cfg), "cfg": cfg, "metrik": metrik})\ncatat({"model": "logistik", "c": 1.0, "benih": 1}, 0.8002)\ncatat({"benih": 1, "c": 1.0, "model": "logistik"}, 0.8002)\ncatat({"model": "logistik", "c": 0.1, "benih": 1}, 0.7991)\ncatat({"model": "boosting", "pohon": 100, "benih": 1}, 0.8123)\nids = [e["id"] for e in LOG]\nprint("jumlah catatan", len(LOG), "jumlah id unik", len(set(ids)))\nprint("catatan satu dan dua memiliki id sama", ids[0] == ids[1])\nfor e in sorted(LOG, key=lambda e: -e["metrik"]):\n    print(e["id"], e["cfg"]["model"], e["metrik"])\nprint("panjang id", len(ids[0]))\n'
Z3 = '\nIDE = [\n    ("fitur riwayat pesanan", 6, 0.7, 3),\n    ("bersihkan label", 5, 0.8, 2),\n    ("ganti ke boosting", 3, 0.6, 1),\n    ("jaringan saraf", 8, 0.3, 8),\n    ("tambah data segmen baru", 7, 0.7, 5),\n]\ndef skor(i):\n    return i[1] * i[2] / i[3]\nurut = sorted(IDE, key=lambda i: (-skor(i), i[0]))\nfor i in urut:\n    print(i[0], "dampak", i[1], "keyakinan", i[2], "usaha", i[3], "skor", round(skor(i), 3))\nanggaran = 6\nterpakai = 0\npilih = []\nfor i in urut:\n    if terpakai + i[3] <= anggaran:\n        pilih.append(i[0])\n        terpakai += i[3]\nprint("anggaran", anggaran, "terpilih", pilih, "terpakai", terpakai)\n'
Z4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\ndef buat(benih, n=10000, derau=4):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3 + derau))\n    p = sig(-1.2 + 1.2 * X[:, 0] + 0.6 * X[:, 1] + 1.4 * ((X[:, 1] > 0.3) & (X[:, 2] > 0.3)))\n    y = (r.random(n) < p).astype(int)\n    return X, y, p\n\nXtr, ytr, _ = buat(1, 8000, 4)\nXte, yte, _ = buat(2, 8000, 4)\nterpilih = []\nsisa = list(range(Xtr.shape[1]))\nprint("pemilihan fitur maju, nilai tiap kenaikan AUC dianggap satu poin sama dengan dua belas juta rupiah dan biaya satu iterasi tiga juta")\nsebelum = 0.5\nfor langkah in range(1, 6):\n    terbaik, nilai = None, -1\n    for k in sisa:\n        m = LogisticRegression(max_iter=1000).fit(Xtr[:, terpilih + [k]], ytr)\n        a = roc_auc_score(yte, m.predict_proba(Xte[:, terpilih + [k]])[:, 1])\n        if a > nilai:\n            terbaik, nilai = k, a\n    terpilih.append(terbaik)\n    sisa.remove(terbaik)\n    naik = nilai - sebelum\n    nilai_juta = naik * 100 * 12\n    print("iterasi", langkah, "tambah fitur", terbaik, "AUC", round(float(nilai), 4), "kenaikan", round(float(naik), 4), "nilai juta rupiah", round(float(nilai_juta), 2), "layak" if nilai_juta >= 3 else "tidak layak")\n    sebelum = nilai\n'

A1 = """
def akurasi_mayoritas(y):
    if not y:
        return None
    n1 = sum(1 for v in y if v == 1)
    return round(max(n1, len(y) - n1) / len(y), 3)
"""
A2 = """
def galat_baku_akurasi(acc, n):
    import math
    if n <= 0:
        return None
    return round(math.sqrt(acc * (1 - acc) / n), 4)
"""
A3 = """
def ablasi(skor_penuh, skor_tanpa):
    hasil = [(f, round(skor_penuh - s, 3)) for f, s in skor_tanpa.items()]
    return sorted(hasil, key=lambda t: (-t[1], t[0]))
"""
A4 = """
def ukuran_dev_minimum(selisih, p=0.8, z=1.96):
    import math
    return math.ceil(2 * z ** 2 * p * (1 - p) / selisih ** 2)
"""
B1 = """
def diagnosis(err_latih, err_dev, err_target):
    bias = round(err_latih - err_target, 3)
    varians = round(err_dev - err_latih, 3)
    if bias > varians:
        return "bias"
    if varians > bias:
        return "varians"
    return "seimbang"
"""
B2 = """
def porsi_galat(jumlah, kategori):
    total = sum(jumlah.values())
    if total == 0:
        return None
    return round(jumlah.get(kategori, 0) / total, 3)
"""
B3 = """
def celah_kurva(err_latih, err_dev):
    return [round(d - l, 3) for l, d in zip(err_latih, err_dev)]
"""
B4 = """
def ekstrapolasi_pangkat(n1, e1, n2, e2, n3):
    import math
    b = math.log(e1 / e2) / math.log(n2 / n1)
    return round(e2 * (n2 / n3) ** b, 3)
"""
C1 = """
def rentang_benih(skor):
    if not skor:
        return None
    return round(max(skor) - min(skor), 4)
"""
C2 = """
def hash_konfigurasi(cfg):
    import hashlib
    import json
    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:8]
"""
C3 = """
def urutkan_ide(ide):
    def skor(i):
        return i[1] * i[2] / i[3]
    return [i[0] for i in sorted(ide, key=lambda i: (-skor(i), i[0]))]
"""
C4 = """
def iterasi_layak(gain, biaya):
    n = 0
    for g in gain:
        if g < biaya:
            break
        n += 1
    return n
"""

l1 = lesson(
    "H1-05-1",
    "Baseline, set dev, dan ablasi: memulai siklus dengan murah",
    35,
    [
        "Membangun baseline sederhana dan membaca model lain relatif terhadapnya",
        "Menunjukkan bahwa ukuran set dev menentukan apakah perbedaan kecil antar model dapat dipilih dengan benar",
        "Menunjukkan bahwa memilih dari banyak variasi hampir identik pada set dev kecil menghasilkan pilihan yang hampir acak",
        "Memakai ablasi untuk mengetahui fitur mana yang menanggung kinerja"
    ],
    [
        tb("Siklus yang dimulai kecil", "Pengembangan machine learning di produksi berjalan sebagai siklus: mencoba sesuatu, mengukur, mendiagnosis, lalu mencoba lagi. Siklus yang sehat dimulai kecil dan murah, karena jumlah putaran yang sanggup dijalankan menentukan seberapa jauh sistem bisa membaik. Pelajaran ini membahas tiga fondasinya: baseline, set dev yang cukup besar, dan ablasi untuk mengetahui apa yang sebenarnya bekerja."),
        tb("Baseline", "Baseline adalah penyelesaian paling sederhana yang masuk akal: menebak kelas mayoritas, aturan satu fitur, atau model linear. Tujuannya bukan menang, melainkan memberi titik acuan. Tanpa baseline, angka akurasi sebuah model kompleks tidak bisa dinilai, karena kita tidak tahu apakah orang lain dengan aturan sederhana sudah mendekatinya."),
        CC(X1, "Kode membuat data simulasi dengan tiga fitur berguna dan empat fitur derau, lalu membandingkan baseline mayoritas, aturan satu fitur, regresi logistik, pohon kedalaman tiga, dan boosting pada akurasi dan AUC.", "baseline_pertama.py"),
        tb("Membaca baseline", "Porsi positif adalah nol koma tiga dua dua, sehingga tebakan mayoritas sudah memberi akurasi nol koma enam tujuh delapan tiga dengan AUC nol koma lima. Aturan satu fitur memberi akurasi nol koma enam lima tujuh empat, bahkan lebih rendah dari mayoritas, tetapi AUC nol koma tujuh empat sembilan tiga. Regresi logistik mencapai akurasi nol koma tujuh enam empat empat dan AUC nol koma delapan nol delapan dua, pohon kedalaman tiga nol koma tujuh lima tiga dan nol koma tujuh delapan dua dua, dan boosting nol koma tujuh enam tujuh dua dan nol koma delapan satu empat enam."),
        tb("Dua pelajaran dari baseline", "Pertama, akurasi saja menyesatkan pada data tak seimbang: aturan yang jelas informatif tampak lebih buruk dari menebak mayoritas. Karena itu baseline perlu dinilai dengan lebih dari satu ukuran. Kedua, selisih antara regresi logistik dan boosting kecil, sekitar nol koma nol nol enam pada AUC, jadi pada data ini model sederhana sudah menangkap hampir semua yang dapat ditangkap."),
        tb("Set dev dan kemampuan memilih", "Siklus bergantung pada set dev, yaitu data yang dipakai membandingkan percobaan. Bila set dev terlalu kecil, selisih antar percobaan tenggelam dalam kebisingan sampel dan pilihan menjadi hampir acak. Berapa besar yang cukup bergantung pada selisih terkecil yang ingin dibedakan."),
        CC(X2, "Kode melatih regresi logistik dan boosting, menghitung akurasi sebenarnya pada dua ratus ribu contoh, lalu mengambil set dev acak berukuran dua ratus, seribu, dan lima ribu sebanyak empat ratus kali. Untuk tiap ukuran, kode menghitung berapa kali set dev memilih model yang benar benar lebih baik.", "ukuran_dev.py"),
        tb("Membaca ukuran dev", "Selisih akurasi sebenarnya hanya sekitar nol koma nol nol empat delapan, dengan boosting lebih baik. Dengan dev dua ratus contoh, pilihan benar hanya nol koma lima tiga lima dari waktu, nyaris lemparan koin, dengan simpangan baku selisih nol koma nol satu tujuh lima. Dengan seribu contoh pilihan benar nol koma tujuh nol delapan dan dengan lima ribu contoh nol koma sembilan, dengan simpangan baku nol koma nol nol tiga lima."),
        tb("Apa artinya bagi tim", "Bila dua model hanya berbeda sekitar setengah poin akurasi, set dev lima ribu pun masih salah memilih sekitar satu dari sepuluh kali. Konsekuensinya praktis: perubahan yang lebih kecil dari kebisingan dev tidak layak dikejar lewat dev kecil, dan perbandingan harus memakai set dev yang sama untuk semua percobaan agar kebisingannya sama."),
        tb("Memilih dari banyak variasi", "Masalah lain muncul ketika puluhan variasi hampir identik dibandingkan pada set dev kecil dan yang terbaik dipilih. Bila variasinya memang hampir sama baik, yang terbaik di dev hanyalah yang kebetulan paling beruntung."),
        CC(X3, "Kode membuat seratus variasi regresi logistik yang selalu memuat tiga fitur berguna dan ditambah lima fitur derau acak dari tiga puluh. Variasi dinilai pada dev enam ratus contoh dan pada uji dua puluh ribu contoh. Kode mencetak pilihan terbaik di dev beserta angkanya di uji.", "pilih_dari_variasi.py"),
        tb("Membaca pilihan variasi", "Pilihan terbaik di dev punya AUC dev nol koma tujuh tujuh tiga lima dan AUC uji nol koma delapan nol empat satu. Rata rata AUC dev seratus variasi nol koma tujuh enam sembilan tiga dan rata rata AUC uji nol koma delapan nol empat lima, jadi dev kecil ini berbeda dari uji sekitar tiga poin pada semua variasi. AUC uji seluruh variasi hanya berbeda sekitar nol koma nol nol dua satu dari yang terkecil ke terbesar, dan pilihan dev berperingkat delapan puluh tiga dari seratus di uji."),
        tb("Pilihan yang praktis acak", "Variasi yang dibandingkan di sini sebenarnya setara di uji. Pilihan dari dev enam ratus contoh tidak lebih baik dari menunjuk satu variasi secara acak. Pelajarannya: kerja keras menyetel variasi kecil pada dev kecil tidak menambah kinerja nyata, dan waktu lebih baik dipakai untuk perubahan yang selisihnya jelas lebih besar dari kebisingan."),
        tb("Ablasi", "Ablasi adalah mencabut satu komponen, misalnya satu fitur, lalu mengukur seberapa besar kinerja turun. Hasilnya menunjukkan komponen mana yang menanggung kinerja dan mana yang boleh dihapus untuk menyederhanakan sistem."),
        CC(X4, "Kode melatih boosting dengan tiga fitur, lalu mencabut tiap fitur satu per satu dan melatih ulang. Kode juga mencoba hanya fitur pertama dan hanya fitur kedua beserta ketiga, lalu mencetak AUC uji.", "ablasi_fitur.py"),
        tb("Membaca ablasi", "AUC penuh adalah nol koma delapan satu sembilan dua. Tanpa fitur nol AUC turun menjadi nol koma enam tujuh tiga satu, penurunan nol koma satu empat enam satu. Tanpa fitur satu turun menjadi nol koma tujuh lima delapan sembilan, penurunan nol koma nol enam nol dua. Tanpa fitur dua turun menjadi nol koma delapan nol empat delapan, penurunan hanya nol koma nol satu empat empat. Hanya fitur nol mencapai nol koma tujuh empat delapan empat, sedangkan hanya fitur satu dan dua mencapai nol koma enam tujuh tiga satu."),
        tb("Hati hati menafsirkan ablasi", "Penurunan kecil tidak berarti fitur dua tidak penting. Pada data ini fitur dua berinteraksi dengan fitur satu, jadi nilainya muncul bersama fitur satu dan tampak kecil bila diukur sendiri. Ablasi satu per satu memberi gambaran awal, dan penafsirannya perlu didukung kombinasi seperti hanya fitur satu dan dua."),
        tb("Mulai kecil, tumbuh terukur", "Urutan kerja yang sehat: bangun baseline dalam hitungan jam, tetapkan set dev yang cukup besar dan tetap, ukur dengan beberapa metrik, lalu tambahkan kompleksitas hanya bila setiap tambahan mengalahkan baseline dengan selisih yang lebih besar dari kebisingan dev. Setiap tambahan juga diuji dengan ablasi supaya sistem tidak menumpuk komponen yang tidak berguna."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan hubungan yang saya pilih, ukuran dev yang dicoba hanya tiga, variasi pada contoh pilihan adalah variasi derau yang sengaja setara, dan pada data nyata ada variasi yang memang lebih baik dari yang lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: langsung membangun model rumit tanpa baseline; menilai baseline hanya dengan akurasi; menyetel variasi kecil pada set dev kecil; dan menyimpulkan fitur tidak penting dari ablasi tunggal tanpa memeriksa interaksi."),
        tb("Ringkasan pelajaran", "Baseline memberi acuan, set dev menentukan apakah perbedaan kecil dapat dipilih dengan benar, memilih dari variasi setara menghasilkan pilihan praktis acak, dan ablasi menunjukkan komponen yang menanggung kinerja."),
        E("H1-05-1-ex1", "mudah", "Tulis fungsi `akurasi_mayoritas(y)` yang mengembalikan akurasi tebakan kelas mayoritas dari daftar nol dan satu, dibulatkan tiga desimal, atau `None` bila kosong.", ST("akurasi_mayoritas", "y"), PX("""
assert akurasi_mayoritas([1, 1, 0]) == 0.667
assert akurasi_mayoritas([]) is None
assert akurasi_mayoritas([0, 0, 0, 1]) == 0.75
assert akurasi_mayoritas([1, 0]) == 0.5
"""), "Hitung jumlah satu dan ambil yang terbesar antara satu dan nol.", X(A1)),
        E("H1-05-1-ex2", "mudah", "Tulis fungsi `galat_baku_akurasi(acc, n)` yang mengembalikan `sqrt(acc * (1 - acc) / n)` dibulatkan empat desimal, atau `None` bila `n` nol atau kurang.", ST("galat_baku_akurasi", "acc, n"), PX("""
assert galat_baku_akurasi(0.8, 100) == 0.04
assert galat_baku_akurasi(0.5, 0) is None
assert galat_baku_akurasi(1.0, 50) == 0.0
assert galat_baku_akurasi(0.76, 1000) == 0.0135
"""), "Pakai math.sqrt di dalam fungsi.", X(A2)),
        E("H1-05-1-ex3", "sedang", "Tulis fungsi `ablasi(skor_penuh, skor_tanpa)` dengan `skor_tanpa` kamus fitur ke skor tanpa fitur itu. Kembalikan daftar pasangan `(fitur, penurunan)` dengan penurunan `skor_penuh - skor` dibulatkan tiga desimal, diurutkan dari penurunan terbesar, dan bila sama menurut nama fitur menaik.", ST("ablasi", "skor_penuh, skor_tanpa"), PX("""
assert ablasi(0.8, {"a": 0.7, "b": 0.75, "c": 0.7}) == [("a", 0.1), ("c", 0.1), ("b", 0.05)]
assert ablasi(0.8, {}) == []
assert ablasi(0.9, {"x": 0.9}) == [("x", 0.0)]
assert ablasi(0.8, {"a": 0.85})[0][1] == -0.05
"""), "Bangun daftar pasangan lalu urutkan dengan kunci ganda.", X(A3)),
        E("H1-05-1-ex4", "menantang", "Tulis fungsi `ukuran_dev_minimum(selisih, p=0.8, z=1.96)` yang mengembalikan `ceil(2 * z ** 2 * p * (1 - p) / selisih ** 2)` sebagai ukuran dev kasar untuk membedakan dua model berpeluang benar `p` dengan selisih akurasi tertentu.", ST("ukuran_dev_minimum", "selisih, p=0.8, z=1.96"), PX("""
assert ukuran_dev_minimum(0.01) == 12294
assert ukuran_dev_minimum(0.05) == 492
assert ukuran_dev_minimum(0.02, 0.5) == 4802
assert ukuran_dev_minimum(0.1) == 123
"""), "Impor math di dalam fungsi dan bulatkan ke atas.", X(A4)),
    ],
    [
        M("Langsung membangun model rumit tanpa baseline.", "Mulai dari baseline mayoritas, aturan sederhana, dan model linear."),
        M("Menyetel variasi kecil pada set dev yang terlalu kecil.", "Hitung ukuran dev yang dibutuhkan untuk membedakan selisih yang dikejar."),
        M("Menyimpulkan fitur tidak penting dari ablasi satu per satu.", "Periksa juga kombinasi fitur yang mungkin berinteraksi."),
    ],
    [
        Q("Mengapa aturan satu fitur tampak lebih buruk dari baseline mayoritas pada akurasi?", ["Data tak seimbang sehingga akurasi menyesatkan, padahal AUC aturan jauh di atas nol koma lima", "Aturan itu rusak", "Mayoritas selalu menang", "AUC salah hitung"], 0, "Akurasi aturan sekitar nol koma enam lima tujuh empat, mayoritas nol koma enam tujuh delapan tiga, tetapi AUC aturan nol koma tujuh empat sembilan tiga.", hint="Ukuran."),
        Q("Apa yang ditunjukkan dev dua ratus contoh pada selisih setengah poin akurasi?", ["Pilihan benar hanya sedikit di atas lemparan koin", "Pilihan selalu benar", "Pilihan selalu salah", "Dev tidak berpengaruh"], 0, "Porsi pilihan benar sekitar nol koma lima tiga lima.", hint="Kebisingan."),
        Q("Mengapa variasi terbaik di dev pada contoh tidak lebih baik dari variasi acak?", ["Variasinya setara di uji dan dev kecil hanya menunjukkan kebetulan", "Dev selalu benar", "Variasi sangat berbeda", "Uji rusak"], 0, "Rentang AUC uji sekitar nol koma nol nol dua satu dan peringkat uji pilihan dev delapan puluh tiga dari seratus.", hint="Setara."),
        Q("Apa yang diukur ablasi?", ["Penurunan kinerja saat satu komponen dicabut", "Waktu pelatihan", "Ukuran data", "Jumlah kelas"], 0, "Tanpa fitur nol AUC turun sekitar nol koma satu empat enam satu.", hint="Cabut."),
        Q("Mengapa ablasi tunggal fitur dua tampak kecil walau fitur itu bernilai?", ["Fitur dua berinteraksi dengan fitur satu", "Fitur dua derau", "Ablasi salah hitung", "Fitur dua tidak dipakai"], 0, "Hanya fitur satu dan dua memberi AUC yang jauh lebih tinggi dari kebetulan, tetapi nilai fitur dua muncul bersama fitur satu.", hint="Interaksi."),
    ],
    [
        "Mulai dari baseline sederhana dan nilai dengan lebih dari satu metrik.",
        "Ukuran set dev menentukan apakah selisih kecil dapat dipilih dengan benar.",
        "Menyetel variasi setara pada dev kecil menghasilkan pilihan praktis acak.",
        "Ablasi menunjukkan komponen yang menanggung kinerja, dengan hati hati pada interaksi.",
    ],
    [],
)

l2 = lesson(
    "H1-05-2",
    "Diagnosis: bias, varians, analisis kesalahan, dan arah perbaikan",
    35,
    [
        "Membaca kurva belajar untuk membedakan masalah bias dari masalah varians",
        "Memakai galat Bayes yang diketahui pada simulasi untuk menghitung bias yang terhindarkan",
        "Menghitung batas atas perbaikan dari analisis kesalahan per segmen",
        "Membandingkan manfaat menambah data dengan mengganti model memakai kurva galat"
    ],
    [
        tb("Dari angka ke arah", "Setelah baseline berjalan, pertanyaan berikutnya adalah apa yang dikerjakan selanjutnya: menambah data, mengganti model, menambah fitur, atau membersihkan label. Diagnosis menjawabnya dengan membandingkan galat latih, galat dev, dan galat yang mungkin dicapai. Pelajaran ini mengerjakan diagnosis dengan tiga alat: kurva belajar, galat Bayes, dan analisis kesalahan."),
        tb("Bias dan varians", "Galat latih yang tinggi menandakan bias: model terlalu sederhana atau fiturnya kurang. Selisih besar antara galat dev dan galat latih menandakan varians: model terlalu menyesuaikan data latih. Keduanya meminta obat berbeda, sehingga mengobati yang salah membuang waktu."),
        CC(Y1, "Kode melatih regresi logistik dan pohon tanpa batas kedalaman pada tiga ukuran data latih, dua ratus, seribu, dan lima ribu, lalu mencetak galat latih dan galat dev pada dua puluh ribu contoh.", "kurva_belajar.py"),
        tb("Membaca dua kurva", "Regresi logistik: galat latih nol koma dua nol lima dan dev nol koma dua lima enam pada dua ratus contoh, lalu nol koma dua empat tujuh dan nol koma dua empat pada seribu, dan nol koma dua empat dua dan nol koma dua empat pada lima ribu. Galat latih dan dev bertemu di sekitar nol koma dua empat dan tidak turun lagi. Pohon tanpa batas: galat latih nol koma nol pada semua ukuran, galat dev nol koma tiga nol enam, nol koma tiga dua enam, dan nol koma tiga dua."),
        tb("Dua pola", "Pola regresi logistik adalah bias: kedua kurva bertemu pada galat yang tinggi, dan menambah data tidak membantu. Pola pohon adalah varians: galat latih nol, dev jauh lebih besar, dan celahnya tidak menyempit dengan data tambahan sebanyak ini. Obatnya berbeda: bias butuh model lebih ekspresif atau fitur baru, varians butuh regularisasi, model lebih sederhana, atau data yang jauh lebih banyak."),
        tb("Galat yang mungkin dicapai", "Diagnosis butuh patokan galat terbaik yang mungkin, sering disebut galat Bayes. Pada data nyata patokan itu didekati dengan kinerja manusia atau ahli. Pada simulasi, kita punya keunggulan: peluang sebenarnya diketahui, sehingga galat Bayes dapat dihitung."),
        CC(Y3, "Kode menghitung galat Bayes dari peluang sebenarnya pada data uji, lalu melatih empat model dan mencetak galat latih, galat dev, bias yang terhindarkan sebagai galat latih dikurangi galat Bayes, dan varians sebagai galat dev dikurangi galat latih.", "bias_varians.py"),
        tb("Membaca bias dan varians", "Galat Bayes adalah nol koma dua dua tujuh. Regresi logistik: latih nol koma dua empat satu, dev nol koma dua empat, bias terhindarkan nol koma nol satu tiga, varians praktis nol. Pohon kedalaman tiga: latih nol koma dua empat, dev nol koma dua empat delapan, bias nol koma nol satu tiga, varians nol koma nol nol delapan. Boosting: latih nol koma dua nol delapan, dev nol koma dua tiga empat, varians nol koma nol dua enam. Pohon tanpa batas: latih nol dan dev nol koma tiga dua, varians nol koma tiga dua."),
        tb("Bias negatif", "Boosting dan pohon tanpa batas memiliki galat latih di bawah galat Bayes sehingga bias terhindarkan bernilai negatif. Itu tanda menghafal derau: tidak ada model yang jujur dapat melampaui galat Bayes, jadi galat latih di bawahnya berarti model mengingat contoh latih. Pada data nyata, galat latih yang jauh lebih rendah dari kinerja manusia adalah tanda yang sama."),
        tb("Kapan menambah data membantu", "Menambah data mengecilkan varians, tetapi tidak mengubah bias. Karena itu kurva galat dev menurut jumlah data bisa dipakai memutuskan apakah pengumpulan data layak diinvestasikan."),
        CC(Y4, "Kode melatih regresi logistik dan boosting pada lima ukuran data latih dari lima ratus sampai delapan ribu, dengan tiga benih data berbeda, lalu mencetak rata rata galat dev pada dua puluh ribu contoh.", "data_atau_model.py"),
        tb("Membaca kurva data", "Regresi logistik hampir datar: galat dev nol koma dua empat satu enam pada lima ratus contoh dan nol koma dua empat pada delapan ribu. Boosting turun terus: nol koma dua enam tiga empat, nol koma dua lima satu satu, nol koma dua empat tiga empat, nol koma dua tiga tujuh sembilan, dan nol koma dua tiga dua sembilan. Boosting yang pada lima ratus contoh jauh lebih buruk dari regresi logistik melampauinya pada empat ribu contoh."),
        tb("Menimbang investasi", "Untuk regresi logistik, menggandakan data praktis tidak berguna, jadi uang lebih baik dibelanjakan untuk fitur atau model yang lebih ekspresif. Untuk boosting, setiap penggandaan data masih menurunkan galat dev, meski penurunannya mengecil. Karena itu keputusan data lawan model bergantung pada di titik mana kita berada pada kurva."),
        tb("Analisis kesalahan", "Diagnosis umum belum menunjuk tempat kesalahan. Analisis kesalahan membagi kesalahan menurut kategori, segmen, atau penyebab, lalu menghitung berapa porsi kesalahan yang dapat dihapus bila kategori itu diperbaiki."),
        CC(Y2, "Kode membuat segmen pengguna baru yang kecil dengan hubungan fitur berbeda dari pengguna lama, melatih satu model pada dua fitur, lalu menghitung galat tiap segmen, porsi segmen dari seluruh galat, galat Bayes tiap segmen, dan galat total bila segmen baru dapat dibuat sebaik galat Bayes.", "analisis_kesalahan.py"),
        tb("Membaca kesalahan per segmen", "Galat dev keseluruhan adalah nol koma dua sembilan delapan. Segmen lama, nol koma delapan empat empat dari data, punya galat nol koma dua tujuh dua dan menyumbang nol koma tujuh tujuh satu dari seluruh kesalahan. Segmen baru, nol koma satu lima enam dari data, punya galat nol koma empat tiga delapan dan menyumbang nol koma dua dua sembilan. Galat Bayes segmen lama nol koma dua enam tiga dan segmen baru nol koma dua lima empat."),
        tb("Batas atas perbaikan", "Bila segmen baru dapat dibuat sebaik galat Bayes, galat total turun dari nol koma dua sembilan delapan ke nol koma dua enam sembilan, yaitu sekitar tiga poin. Itu batas atas yang mahal dicapai, dan hampir semua kesalahan lain berasal dari segmen lama yang galatnya sudah dekat galat Bayes. Angka ini mengingatkan bahwa sebagian besar kesalahan mungkin tidak dapat dihapus."),
        tb("Menimbang usaha", "Segmen baru tampak buruk dengan galat hampir setengah, tetapi porsinya kecil, dan perbaikan sempurnanya hanya menurunkan galat total sekitar tiga poin. Ukuran usaha harus dibandingkan dengan batas atas itu sebelum membangun fitur khusus segmen, dan batas atas itu menuntun urutan pekerjaan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan galat Bayes diketahui karena saya yang menentukan peluangnya, sedangkan pada data nyata patokan itu hanya perkiraan. Kurva data hanya sampai delapan ribu contoh dan tidak boleh diekstrapolasi jauh."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menambah data untuk masalah bias; menambah kompleksitas model untuk masalah varians; mengabaikan patokan galat terbaik; dan mengejar kategori kesalahan yang batas atas perbaikannya kecil."),
        tb("Ringkasan pelajaran", "Galat latih tinggi menandakan bias, celah dev dan latih besar menandakan varians. Galat di bawah galat Bayes menandakan hafalan. Kurva data memutuskan apakah menambah data layak, dan analisis kesalahan memberi batas atas perbaikan per kategori."),
        E("H1-05-2-ex1", "mudah", "Tulis fungsi `diagnosis(err_latih, err_dev, err_target)` yang menghitung bias terhindarkan `err_latih - err_target` dan varians `err_dev - err_latih`, keduanya dibulatkan tiga desimal. Kembalikan `\"bias\"` bila bias lebih besar, `\"varians\"` bila varians lebih besar, dan `\"seimbang\"` bila sama.", ST("diagnosis", "err_latih, err_dev, err_target"), PX("""
assert diagnosis(0.15, 0.2, 0.05) == "bias"
assert diagnosis(0.06, 0.2, 0.05) == "varians"
assert diagnosis(0.1, 0.15, 0.05) == "seimbang"
assert diagnosis(0.05, 0.05, 0.05) == "seimbang"
"""), "Bulatkan sebelum membandingkan.", X(B1)),
        E("H1-05-2-ex2", "mudah", "Tulis fungsi `porsi_galat(jumlah, kategori)` yang mengembalikan porsi kesalahan sebuah kategori dari total, dibulatkan tiga desimal. Kategori yang tidak ada bernilai nol, dan total nol menghasilkan `None`.", ST("porsi_galat", "jumlah, kategori"), PX("""
assert porsi_galat({"a": 3, "b": 1}, "a") == 0.75
assert porsi_galat({}, "a") is None
assert porsi_galat({"a": 0}, "a") is None
assert porsi_galat({"a": 1, "b": 3}, "c") == 0.0
"""), "Jumlahkan nilai kamus dan pakai get dengan nilai bawaan nol.", X(B2)),
        E("H1-05-2-ex3", "sedang", "Tulis fungsi `celah_kurva(err_latih, err_dev)` yang mengembalikan daftar selisih `dev - latih` per titik, tiap nilai dibulatkan tiga desimal.", ST("celah_kurva", "err_latih, err_dev"), PX("""
assert celah_kurva([0.2, 0.1], [0.25, 0.3]) == [0.05, 0.2]
assert celah_kurva([], []) == []
assert celah_kurva([0.3], [0.28]) == [-0.02]
assert celah_kurva([0.0, 0.0], [0.3, 0.32]) == [0.3, 0.32]
"""), "Pasangkan dua daftar dengan zip.", X(B3)),
        E("H1-05-2-ex4", "menantang", "Tulis fungsi `ekstrapolasi_pangkat(n1, e1, n2, e2, n3)` yang menaksir galat pada `n3` dengan hukum pangkat `e = a * n ** -b`. Hitung `b = log(e1 / e2) / log(n2 / n1)` dan kembalikan `e2 * (n2 / n3) ** b` dibulatkan tiga desimal.", ST("ekstrapolasi_pangkat", "n1, e1, n2, e2, n3"), PX("""
assert ekstrapolasi_pangkat(100, 0.4, 200, 0.3, 400) == 0.225
assert ekstrapolasi_pangkat(100, 0.2, 200, 0.2, 800) == 0.2
assert ekstrapolasi_pangkat(1000, 0.3, 2000, 0.24, 4000) == 0.192
assert ekstrapolasi_pangkat(10, 0.5, 100, 0.05, 1000) == 0.005
"""), "Hitung eksponen dari dua titik lalu terapkan ke titik ketiga.", X(B4)),
    ],
    [
        M("Menambah data untuk masalah bias.", "Bila galat latih sudah tinggi, tambah kapasitas model atau fitur."),
        M("Menyederhanakan model atau mengurangi fitur untuk masalah bias.", "Bedakan bias dan varians dari galat latih dan celah dev sebelum memilih obat."),
        M("Mengejar kategori kesalahan tanpa menghitung batas atas perbaikannya.", "Hitung galat total bila kategori itu dibuat sebaik patokan."),
    ],
    [
        Q("Apa yang ditunjukkan galat latih nol dan galat dev nol koma tiga dua pada pohon tanpa batas?", ["Varians tinggi karena model menghafal data latih", "Bias tinggi", "Model sempurna", "Data terlalu sedikit untuk dilatih"], 0, "Celahnya sekitar nol koma tiga dua.", hint="Celah."),
        Q("Mengapa menambah data tidak membantu regresi logistik pada contoh?", ["Galatnya dibatasi bias, bukan varians", "Data sudah cukup besar sehingga tak ada gunanya", "Model rusak", "Dev salah"], 0, "Galat dev sekitar nol koma dua empat pada semua ukuran data.", hint="Datar."),
        Q("Apa arti galat latih di bawah galat Bayes?", ["Model menghafal derau", "Model sempurna", "Galat Bayes salah", "Tidak ada arti"], 0, "Boosting punya galat latih sekitar nol koma dua nol delapan, di bawah galat Bayes nol koma dua dua tujuh.", hint="Batas."),
        Q("Apa pelajaran kurva data boosting?", ["Setiap penggandaan data masih menurunkan galat dev, dengan penurunan mengecil", "Data tidak berguna", "Galat naik terus", "Kurvanya datar"], 0, "Galat dev turun dari sekitar nol koma dua enam tiga ke nol koma dua tiga dua sembilan.", hint="Turun."),
        Q("Mengapa perbaikan sempurna segmen baru hanya menurunkan galat total sekitar tiga poin?", ["Segmen itu kecil dan galat segmen lama sudah dekat galat Bayes", "Segmen baru tidak punya galat", "Galat Bayes nol", "Model sempurna"], 0, "Galat total turun dari sekitar nol koma dua sembilan delapan ke nol koma dua enam sembilan.", hint="Porsi."),
    ],
    [
        "Galat latih tinggi menandakan bias, celah dev dan latih besar menandakan varians.",
        "Galat latih di bawah galat Bayes menandakan hafalan derau.",
        "Kurva galat menurut data memutuskan apakah menambah data layak.",
        "Analisis kesalahan memberi batas atas perbaikan sebelum membangun fitur khusus.",
    ],
    [],
)

l3 = lesson(
    "H1-05-3",
    "Eksperimen terlacak, prioritas ide, dan kapan berhenti",
    35,
    [
        "Mengukur kebisingan antar benih acak dan memakainya sebagai ambang perubahan yang berarti",
        "Mencatat eksperimen dengan identitas konfigurasi yang dapat direproduksi",
        "Mengurutkan ide perbaikan menurut dampak, keyakinan, dan usaha dalam anggaran tertentu",
        "Menentukan kapan iterasi berikutnya tidak lagi layak dilakukan"
    ],
    [
        tb("Siklus yang dapat dipercaya", "Siklus iterasi hanya berguna bila hasilnya dapat dipercaya dan dapat diulang. Tanpa pencatatan, setelah beberapa minggu tidak ada yang ingat konfigurasi mana menghasilkan angka mana. Tanpa ukuran kebisingan, tim merayakan perbaikan yang sebenarnya hanya variasi acak. Pelajaran ini menutup modul dengan kebisingan benih, pencatatan, prioritas, dan aturan berhenti."),
        tb("Kebisingan benih", "Banyak algoritma memiliki unsur acak, misalnya subsampling pada boosting. Melatih model yang sama dengan benih berbeda memberi angka berbeda. Selisih antar percobaan yang lebih kecil dari kebisingan ini tidak dapat dibedakan dari kebetulan."),
        CC(Z1, "Kode melatih boosting dengan subsampling tujuh puluh persen sepuluh kali pada data latih yang sama dengan benih berbeda, lalu menghitung AUC uji. Sebagai pembanding, kode melatih regresi logistik sekali dan menghitung berapa benih boosting yang melampauinya.", "kebisingan_benih.py"),
        tb("Membaca kebisingan", "AUC boosting berkisar dari nol koma delapan nol satu sampai nol koma delapan nol empat tujuh, rentang nol koma nol nol tiga tujuh, dengan simpangan baku sekitar nol koma nol nol satu. Regresi logistik mencapai nol koma delapan nol lima, lebih tinggi dari semua sepuluh benih boosting, jadi tidak satu pun benih melampauinya."),
        tb("Memakai kebisingan sebagai ambang", "Rentang antar benih sekitar empat per seribu AUC berarti perubahan di bawah itu tidak berarti, dan perbandingan dua model sebaiknya memakai beberapa benih lalu melaporkan rentang. Pada data ini, regresi logistik tidak kalah dari boosting, dan boosting tidak pantas dipilih hanya karena kompleks."),
        tb("Mencatat eksperimen", "Pencatatan sederhana sudah cukup: untuk tiap percobaan simpan konfigurasi lengkap, metrik, dan identitas yang dihitung dari konfigurasi. Identitas dari hash isi konfigurasi punya sifat berguna: konfigurasi sama selalu menghasilkan identitas sama, walau urutan penulisan kuncinya berbeda."),
        CC(Z2, "Kode menghitung identitas dari hash sha dua lima enam atas konfigurasi yang diserialisasi dengan kunci terurut, lalu mencatat empat percobaan, dua di antaranya konfigurasi sama dengan urutan kunci berbeda, dan mencetak tabel urut metrik.", "log_eksperimen.py"),
        tb("Membaca log", "Ada empat catatan tetapi hanya tiga identitas unik. Catatan pertama dan kedua memiliki identitas yang sama, karena isinya sama walau urutan kuncinya berbeda. Panjang identitas delapan karakter. Tabel urut metrik menampilkan boosting nol koma delapan satu dua tiga di atas, lalu dua catatan logistik nol koma delapan nol nol dua, dan logistik dengan c lebih kecil nol koma tujuh sembilan sembilan satu."),
        tb("Mengapa identitas berguna", "Identitas konfigurasi menemukan percobaan duplikat sebelum dijalankan ulang, menghubungkan metrik dengan konfigurasi yang menghasilkannya, dan memudahkan memeriksa apakah percobaan benar benar dapat diulang dengan benih yang sama. Pencatatan lengkap juga memuat versi data, versi kode, dan benih, yang tidak ada pada contoh sederhana ini."),
        tb("Memilih ide", "Daftar ide perbaikan biasanya lebih panjang dari waktu yang tersedia. Pemeringkatan sederhana memberi tiap ide skor dampak yang diharapkan kali keyakinan dibagi usaha. Skor itu kasar, tetapi memaksa tim menyebut asumsinya."),
        CC(Z3, "Kode memberi lima ide perbaikan skor dampak kali keyakinan dibagi usaha dengan angka yang saya pilih, mengurutkannya, lalu memilih dari atas selama usaha total tidak melebihi anggaran enam satuan.", "prioritas_ide.py"),
        tb("Membaca prioritas", "Skor tertinggi dimiliki membersihkan label, dua, lalu ganti ke boosting, satu koma delapan, dan fitur riwayat pesanan, satu koma empat. Menambah data segmen baru mendapat sekitar nol koma sembilan delapan, dan jaringan saraf sekitar nol koma tiga. Dengan anggaran enam, tiga ide teratas terpilih dengan usaha tepat enam."),
        tb("Hati hati dengan skor", "Angka dampak dan keyakinan di sini hanya karangan. Skor berguna sebagai alat diskusi, bukan hasil hitungan yang benar. Cara mengujinya: setelah ide dikerjakan, bandingkan dampak yang terukur dengan yang diperkirakan, lalu perbaiki cara memperkirakan. Dari kebiasaan itu keyakinan tim menjadi lebih terkalibrasi."),
        tb("Merancang tinjauan percobaan", "Setelah beberapa percobaan, luangkan waktu singkat untuk tinjauan: apa yang diharapkan, apa yang terjadi, dan apa yang akan diubah. Tulis dalam satu paragraf yang disimpan bersama log. Tinjauan membuat pelajaran dari percobaan gagal tidak hilang dan mencegah tim mengulang ide yang sama dengan nama berbeda."),
        tb("Memisahkan eksplorasi dari pelaporan", "Eksplorasi boleh longgar dan cepat, memakai set dev yang sama berulang kali. Sebelum melaporkan angka kepada pihak lain, jalankan konfigurasi terpilih sekali pada data uji yang belum disentuh dan catat hasilnya. Pemisahan ini menjaga angka laporan tetap jujur walau eksplorasi sudah memilih dari banyak percobaan."),
        tb("Kapan berhenti", "Setiap iterasi berbiaya. Iterasi layak dilakukan selama nilai tambahannya lebih besar dari biayanya, dan nilai tambahan biasanya mengecil seiring iterasi."),
        CC(Z4, "Kode melakukan pemilihan fitur maju pada tujuh fitur, tiga berguna dan empat derau, dan pada tiap iterasi menambah fitur yang paling menaikkan AUC. Satu poin AUC dianggap bernilai dua belas juta rupiah dan satu iterasi berbiaya tiga juta rupiah, angka karangan saya.", "kapan_berhenti.py"),
        tb("Membaca iterasi", "Iterasi pertama menaikkan AUC dari nol koma lima ke nol koma tujuh empat enam satu, setara nilai sangat besar. Iterasi kedua menambah nol koma nol lima delapan tujuh, iterasi ketiga nol koma nol nol tiga delapan dengan nilai sekitar empat koma enam juta rupiah, masih di atas biaya tiga juta. Iterasi keempat hanya menambah nol koma nol nol nol satu dengan nilai sekitar nol koma satu tiga juta, dan iterasi kelima praktis nol."),
        tb("Aturan berhenti", "Dengan angka karangan ini, aturan sederhananya berhenti setelah iterasi ketiga karena iterasi keempat tidak menutup biayanya. Titik berhenti sebenarnya bergantung pada nilai satu poin AUC dan biaya iterasi, yang harus diperkirakan bersama pihak bisnis. Yang penting adalah kebiasaannya: tulis aturan berhenti di awal sehingga proyek tidak berlarut larut."),
        tb("Ketika iterasi berhenti membantu", "Kurva yang mendatar menandakan bahwa pendekatan sekarang sudah mendekati batasnya. Pilihan berikutnya bukan iterasi yang sama, melainkan perubahan arah: data jenis baru, fitur dari sumber lain, atau framing berbeda. Perubahan arah punya biaya dan risiko lebih besar, karena itu perlu diputuskan secara sadar."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, kebisingan benih diukur hanya pada sepuluh benih dan satu algoritma, skor ide dan nilai rupiah adalah karangan saya, dan pemilihan fitur maju tidak mencerminkan semua jenis iterasi yang dilakukan tim nyata."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: merayakan perbaikan yang lebih kecil dari kebisingan benih; tidak mencatat konfigurasi lengkap; memperlakukan skor prioritas sebagai kebenaran; dan terus beriterasi tanpa aturan berhenti."),
        tb("Ringkasan pelajaran", "Kebisingan benih menjadi ambang perbaikan yang berarti, identitas konfigurasi membuat percobaan dapat dilacak, skor prioritas membantu memilih ide dalam anggaran, dan aturan berhenti yang tertulis mencegah iterasi tanpa akhir."),
        E("H1-05-3-ex1", "mudah", "Tulis fungsi `rentang_benih(skor)` yang mengembalikan `max(skor) - min(skor)` dibulatkan empat desimal, atau `None` bila daftar kosong.", ST("rentang_benih", "skor"), PX("""
assert rentang_benih([0.8, 0.81, 0.805]) == 0.01
assert rentang_benih([]) is None
assert rentang_benih([0.7]) == 0.0
assert rentang_benih([0.8012, 0.7999]) == 0.0013
"""), "Kurangkan nilai terkecil dari terbesar.", X(C1)),
        E("H1-05-3-ex2", "sedang", "Tulis fungsi `hash_konfigurasi(cfg)` yang mengembalikan delapan karakter pertama dari heksadesimal `sha256` atas `json.dumps(cfg, sort_keys=True).encode()`. Impor `hashlib` dan `json` di dalam fungsi.", ST("hash_konfigurasi", "cfg"), PX("""
a = hash_konfigurasi({"a": 1, "b": 2})
b = hash_konfigurasi({"b": 2, "a": 1})
c = hash_konfigurasi({"a": 1, "b": 3})
assert a == b
assert a != c
assert len(a) == 8
assert hash_konfigurasi({}) == hash_konfigurasi({})
"""), "Serialisasi dengan kunci terurut lalu hash.", X(C2)),
        E("H1-05-3-ex3", "sedang", "Tulis fungsi `urutkan_ide(ide)` dengan `ide` daftar tupel `(nama, dampak, keyakinan, usaha)`. Skor tiap ide adalah `dampak * keyakinan / usaha`. Kembalikan daftar nama dari skor terbesar, dan bila skor sama urut nama menaik.", ST("urutkan_ide", "ide"), PX("""
assert urutkan_ide([("x", 6, 0.5, 3), ("y", 5, 0.8, 2), ("z", 3, 0.6, 1)]) == ["y", "z", "x"]
assert urutkan_ide([]) == []
assert urutkan_ide([("b", 1, 1, 1), ("a", 1, 1, 1)]) == ["a", "b"]
assert urutkan_ide([("p", 8, 0.3, 8), ("q", 1, 1, 1)]) == ["q", "p"]
"""), "Urutkan dengan kunci berisi skor negatif lalu nama.", X(C3)),
        E("H1-05-3-ex4", "menantang", "Tulis fungsi `iterasi_layak(gain, biaya)` yang menghitung berapa elemen `gain` dari awal yang masing masing sedikitnya `biaya`, dan berhenti pada elemen pertama yang kurang dari `biaya`.", ST("iterasi_layak", "gain, biaya"), PX("""
assert iterasi_layak([10, 5, 3, 1], 3) == 3
assert iterasi_layak([1, 5], 3) == 0
assert iterasi_layak([], 3) == 0
assert iterasi_layak([4, 4], 3) == 2
"""), "Hentikan hitungan begitu ada nilai di bawah biaya.", X(C4)),
    ],
    [
        M("Merayakan perbaikan yang lebih kecil dari kebisingan benih.", "Ukur rentang antar benih dan laporkan perbandingan dengan beberapa benih."),
        M("Tidak mencatat konfigurasi lengkap dan benihnya.", "Catat konfigurasi, benih, versi data, dan versi kode dengan identitas dari hash."),
        M("Beriterasi terus tanpa aturan berhenti.", "Tulis nilai satu poin metrik dan biaya iterasi, lalu berhenti saat tambahan tidak menutup biaya."),
    ],
    [
        Q("Apa yang ditunjukkan rentang AUC antar benih boosting pada contoh?", ["Selisih di bawah sekitar empat per seribu tidak dapat dibedakan dari kebisingan", "Boosting selalu menang", "Benih tidak berpengaruh", "AUC tidak stabil sama sekali"], 0, "Rentangnya sekitar nol koma nol nol tiga tujuh.", hint="Rentang."),
        Q("Mengapa catatan satu dan dua memiliki identitas yang sama pada contoh log?", ["Isi konfigurasinya sama walau urutan kunci berbeda", "Metrik sama", "Panjang kunci sama", "Kebetulan"], 0, "Serialisasi memakai kunci terurut sehingga urutan penulisan tidak berpengaruh.", hint="Terurut."),
        Q("Apa fungsi skor dampak kali keyakinan dibagi usaha?", ["Alat diskusi yang memaksa tim menyebut asumsinya", "Hasil hitungan pasti", "Pengganti percobaan", "Ukuran kinerja model"], 0, "Angka dampak dan keyakinan pada contoh adalah karangan.", hint="Diskusi."),
        Q("Pada contoh pemilihan fitur maju, iterasi keempat tidak layak karena apa?", ["Nilai tambahannya tidak menutup biaya iterasi", "Fiturnya terlalu mahal", "Modelnya error", "Datanya hilang"], 0, "Nilainya sekitar nol koma satu tiga juta rupiah lawan biaya tiga juta.", hint="Biaya."),
        Q("Apa yang sebaiknya dilakukan ketika kurva perbaikan mendatar?", ["Mengubah arah, misalnya data atau fitur jenis baru", "Mengulang iterasi yang sama", "Menghapus baseline", "Menghentikan semua pengukuran"], 0, "Iterasi sejenis sudah mendekati batasnya.", hint="Arah."),
    ],
    [
        "Kebisingan antar benih menjadi ambang perbaikan yang berarti.",
        "Identitas konfigurasi dari hash membuat percobaan dapat dilacak dan diulang.",
        "Skor prioritas membantu diskusi, bukan kebenaran hitungan.",
        "Tulis aturan berhenti di awal agar iterasi tidak berlarut larut.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 1"}, {"book": "Machine Learning Yearning (Andrew Ng)", "chapters": "bab 1 sampai 4"}]
write_module("H1", 5, "Siklus pengembangan iteratif", 105, [
    "Memulai siklus dengan baseline, set dev yang cukup besar, dan ablasi",
    "Mendiagnosis bias, varians, dan batas atas perbaikan dari kurva dan analisis kesalahan",
    "Mencatat eksperimen, memprioritaskan ide, dan menentukan kapan berhenti"
], [l1, l2, l3], video, REF)
