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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("latensi total satu permintaan: di cloud sama dengan waktu jaringan pulang pergi ditambah antrean dan komputasi, di perangkat sama dengan komputasi yang lebih lambat, tiga kualitas jaringan, seratus ribu permintaan, batas seratus milidetik, semua parameter adalah asumsi saya")\nr = np.random.default_rng(0)\nn = 100000\nprint("jaringan | cara | median ms | persentil sembilan lima ms | porsi lebih dari seratus ms")\nfor nama, med, sg in (("baik", 30, 0.3), ("sedang", 60, 0.5), ("buruk", 150, 0.8)):\n    rtt = r.lognormal(math.log(med), sg, n)\n    cloud = rtt + 8 + r.exponential(5, n)\n    edge = r.lognormal(math.log(45), 0.2, n)\n    for cara, v in (("cloud", cloud), ("perangkat", edge)):\n        print(nama, cara, round(float(np.median(v)), 1), round(float(np.percentile(v, 95)), 1), round(float((v > 100).mean()), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("titik impas jumlah permintaan per perangkat per bulan antara cloud dan perangkat, biaya cloud dua per sepuluh ribu dolar per permintaan, biaya perangkat hanya unduhan model dengan delapan sen per gigabyte, semua angka adalah asumsi, biaya rekayasa dan energi tidak dihitung")\nc = 0.0002\nprint("ukuran model MB | pembaruan per bulan | biaya unduhan per bulan dolar | titik impas permintaan per bulan")\nfor mb in (5, 50, 500):\n    for u in (1, 4):\n        d = mb / 1024 * 0.08 * u\n        print(mb, u, round(d, 5), round(d / c, 1))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("ketersediaan: koneksi pengguna berpindah antara terhubung dan terputus sebagai rantai Markov dengan porsi waktu terputus tertentu dan rata rata durasi terputus sepuluh permintaan, dua ribu pengguna dengan seratus permintaan, porsi permintaan yang terjawab jika hanya cloud lawan hibrida dengan model perangkat sebagai cadangan, kualitas diasumsikan nol koma delapan satu untuk cloud dan nol koma tujuh empat untuk perangkat")\nprint("porsi terputus | terjawab hanya cloud | kualitas rata rata hanya cloud dengan tebakan nol koma lima untuk yang gagal | kualitas rata rata hibrida")\nfor pi in (0.02, 0.1, 0.3):\n    r = np.random.default_rng(0)\n    p_off_to_on = 0.1\n    p_on_to_off = p_off_to_on * pi / (1 - pi)\n    ans = []\n    for u in range(2000):\n        st = r.random() > pi\n        for t in range(100):\n            ans.append(st)\n            st = (r.random() > p_on_to_off) if st else (r.random() < p_off_to_on)\n    a = np.array(ans)\n    print(pi, round(float(a.mean()), 3), round(float(np.where(a, 0.81, 0.5).mean()), 3), round(float(np.where(a, 0.81, 0.74).mean()), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.metrics import roc_auc_score\nprint("anggaran ukuran model di perangkat: pohon boosting kedalaman tiga dengan jumlah pohon berbeda, AUC uji dan jumlah simpul total, rata rata tiga ulangan")\nprint("pohon | simpul total | AUC")\nres = {}\nfor s in range(3):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 10))\n        sc = X[:, 0] * X[:, 1] + np.sin(2 * X[:, 2]) + 0.7 * X[:, 3] - 0.5 * (X[:, 4] > 0.5)\n        return X, (r.random(n) < 1 / (1 + np.exp(-1.5 * sc))).astype(int)\n    X, y = buat(4000); Xt, yt = buat(10000)\n    for k in (5, 20, 100, 200):\n        m = GradientBoostingClassifier(n_estimators=k, max_depth=3, random_state=s).fit(X, y)\n        res.setdefault(k, []).append((sum(t[0].tree_.node_count for t in m.estimators_), roc_auc_score(yt, m.predict_proba(Xt)[:, 1])))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import GradientBoostingClassifier\nfrom sklearn.linear_model import LogisticRegression\nprint("kaskade: model logistik kecil di perangkat menjawab bila yakin dan mengirim butir yang paling tidak yakin ke model boosting besar di cloud, akurasi gabungan lawan porsi yang dikirim, rata rata lima ulangan")\nprint("porsi dikirim ke cloud | akurasi gabungan")\nres = {}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 10))\n        sc = X[:, 0] * X[:, 1] + np.sin(2 * X[:, 2]) + 0.7 * X[:, 3] - 0.5 * (X[:, 4] > 0.5)\n        return X, (r.random(n) < 1 / (1 + np.exp(-3 * sc))).astype(int)\n    X, y = buat(4000); Xt, yt = buat(10000)\n    pe = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    pc = GradientBoostingClassifier(n_estimators=100, max_depth=3, random_state=s).fit(X, y).predict_proba(Xt)[:, 1]\n    urut = np.argsort(np.abs(pe - 0.5))\n    for f in (0.0, 0.1, 0.2, 0.3, 0.5, 1.0):\n        kirim = np.zeros(len(yt), bool); kirim[urut[:int(f * len(yt))]] = True\n        p = np.where(kirim, pc, pe)\n        res.setdefault(f, []).append(((p > 0.5) == yt).mean())\nfor f, v in res.items():\n    print(f, round(float(np.mean(v)), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.decomposition import PCA\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("komputasi terbagi: perangkat mengirim k komponen utama saja, bukan enam puluh fitur mentah, dengan empat byte per angka, AUC regresi logistik di cloud dan byte per permintaan, data dibangkitkan dari delapan faktor laten, rata rata sepuluh ulangan")\nprint("k | byte per permintaan | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    W = r.normal(0, 1, (8, 60))\n    def buat(n):\n        Z = r.normal(0, 1, (n, 8))\n        X = Z @ W + 1.0 * r.normal(0, 1, (n, 60))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(Z @ np.array([1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3]))))).astype(int)\n    X, y = buat(3000); Xt, yt = buat(10000)\n    for k in (2, 4, 8, 16, 60):\n        if k == 60:\n            A, B = X, Xt\n        else:\n            p = PCA(k, random_state=0).fit(X); A, B = p.transform(X), p.transform(Xt)\n        m = LogisticRegression(max_iter=1000).fit(A, y)\n        res.setdefault(k, []).append(roc_auc_score(yt, m.decision_function(B)))\nfor k, v in res.items():\n    print(k, k * 4, round(float(np.mean(v)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("privasi lewat derau di perangkat: tiap fitur diberi derau Gauss berdeviasi baku s sebelum dikirim, model di cloud dilatih dan diuji pada data berderau, AUC lawan s, ini bukan jaminan privasi formal, rata rata sepuluh ulangan")\nprint("s | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 10))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]))))).astype(int)\n    X, y = buat(5000); Xt, yt = buat(10000)\n    for sd in (0.0, 0.5, 1.0, 2.0, 4.0):\n        A = X + r.normal(0, sd, X.shape); B = Xt + r.normal(0, sd, Xt.shape)\n        m = LogisticRegression(max_iter=500).fit(A, y)\n        res.setdefault(sd, []).append(roc_auc_score(yt, m.decision_function(B)))\nfor sd, v in res.items():\n    print(sd, round(float(np.mean(v)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("pembelajaran federasi mainan: sepuluh klien masing masing dua ratus butir, regresi logistik numpy dengan lima langkah lokal per putaran lalu rata rata bobot, dibandingkan dengan pelatihan terpusat dan pelatihan lokal saja, data seragam lawan data yang bias per klien, AUC pada data uji gabungan, rata rata lima ulangan")\ndef sig(z):\n    return 1 / (1 + np.exp(-z))\ndef lokal(w, X, y, langkah=5, lr=0.5):\n    w = w.copy()\n    for _ in range(langkah):\n        w -= lr * X.T @ (sig(X @ w) - y) / len(y)\n    return w\nprint("data | cara | AUC")\nres = {}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    wt = np.array([1.0, 0.8, 0.6, 0.4, 0.2, 0.0])\n    for nama, geser in (("seragam", 0.0), ("bias per klien", 2.0)):\n        b = r.normal(0, geser, 10)\n        def buat(k, n):\n            X = r.normal(0, 1, (n, 6)); X[:, 5] = 1.0\n            return X, (r.random(n) < sig(X[:, :5] @ wt[:5] * 1.0 + b[k])).astype(int)\n        tr = [buat(k, 200) for k in range(10)]; te = [buat(k, 500) for k in range(10)]\n        Xt = np.vstack([a for a, _ in te]); yt = np.concatenate([c for _, c in te])\n        Xa = np.vstack([a for a, _ in tr]); ya = np.concatenate([c for _, c in tr])\n        m = LogisticRegression(max_iter=500).fit(Xa[:, :5], ya)\n        res.setdefault((nama, "terpusat"), []).append(roc_auc_score(yt, m.decision_function(Xt[:, :5])))\n        w = np.zeros(6)\n        for rnd in range(30):\n            w = np.mean([lokal(w, X, y) for X, y in tr], axis=0)\n        res.setdefault((nama, "federasi tiga puluh putaran"), []).append(roc_auc_score(yt, Xt @ w))\n        a = []\n        for X, y in tr:\n            wl = np.zeros(6)\n            for _ in range(30):\n                wl = lokal(wl, X, y)\n            a.append(roc_auc_score(yt, Xt @ wl))\n        res.setdefault((nama, "lokal saja rata rata"), []).append(np.mean(a))\nfor (nama, cara), v in res.items():\n    print(nama, cara, round(float(np.mean(v)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("penyebaran versi model baru ke sepuluh ribu perangkat: tiap hari perangkat aktif memperbarui dengan peluang p, sepuluh persen perangkat tidak aktif sama sekali, porsi perangkat pada versi baru setelah d hari untuk p nol koma dua lima dan nol koma nol lima, asumsi saya")\nr = np.random.default_rng(0)\nN = 10000\naktif = r.random(N) > 0.1\nprint("p | hari 1 | hari 3 | hari 7 | hari 14 | hari 30")\nfor p in (0.25, 0.05):\n    baru = np.zeros(N, bool)\n    out = {}\n    for d in range(1, 31):\n        baru |= aktif & (r.random(N) < p)\n        out[d] = baru.mean()\n    print(p, *[round(float(out[d]), 3) for d in (1, 3, 7, 14, 30)])\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("energi per prediksi: perangkat memakai daya dua watt selama empat puluh milidetik, permintaan ke cloud memakai biaya bangun radio nol koma tiga joule per kelompok permintaan ditambah dua mikrojoule per byte, semua angka adalah asumsi saya")\nprint("muatan byte | permintaan per kelompok | energi cloud joule per permintaan | energi perangkat joule")\nedge = 2.0 * 0.04\nfor byte in (1000, 100000):\n    for k in (1, 10):\n        print(byte, k, round((0.3 + byte * 2e-6 * k) / k, 4), round(edge, 4))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.metrics import roc_auc_score\nprint("pemantauan dari sampel telemetri: seratus ribu prediksi dengan AUC sebenarnya sekitar nol koma delapan, hanya sebagian porsi f yang memiliki label, deviasi baku taksiran AUC antar dua puluh ulangan")\nr = np.random.default_rng(0)\nn = 100000\ny = (r.random(n) < 0.3).astype(int)\ns = r.normal(0, 1, n) + 1.2 * y\nprint("AUC penuh", round(float(roc_auc_score(y, s)), 3))\nprint("porsi berlabel | jumlah | deviasi baku taksiran AUC")\nfor f in (0.001, 0.01, 0.1):\n    k = int(f * n)\n    a = []\n    for _ in range(20):\n        i = r.choice(n, k, replace=False)\n        a.append(roc_auc_score(y[i], s[i]))\n    print(f, k, round(float(np.std(a)), 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pemilihan jalur per permintaan: batas waktu seratus milidetik, perangkat selalu empat puluh lima milidetik dengan kualitas nol koma tujuh empat, cloud butuh waktu jaringan ditambah sepuluh milidetik dengan kualitas nol koma delapan satu, permintaan yang melewati batas diberi kualitas nol koma lima, jaringan berpindah antara keadaan baik dan buruk, kebijakan adaptif memakai rata rata bergerak waktu jaringan, semua angka adalah asumsi saya")\nr = np.random.default_rng(0)\nn = 20000\nburuk = False\nrtt = np.zeros(n)\nfor t in range(n):\n    if buruk:\n        buruk = r.random() > 0.05\n    else:\n        buruk = r.random() < 0.02\n    rtt[t] = r.lognormal(math.log(250 if buruk else 40), 0.3)\ncloud = rtt + 10\nprint("kebijakan | porsi tepat waktu | kualitas rata rata")\nq = {"selalu cloud": np.where(cloud <= 100, 0.81, 0.5), "selalu perangkat": np.full(n, 0.74)}\nest = 40.0; kual = []\nfor t in range(n):\n    if est + 10 <= 80:\n        kual.append(0.81 if cloud[t] <= 100 else 0.5)\n    else:\n        kual.append(0.74)\n    if est + 10 <= 80:\n        est = 0.7 * est + 0.3 * rtt[t]\n    else:\n        est = 0.95 * est + 0.05 * 40\nq["adaptif"] = np.array(kual)\nfor k, v in q.items():\n    ok = float((v > 0.5).mean())\n    print(k, round(ok, 3), round(float(v.mean()), 3))\n'

A1 = """
def latensi_cloud(rtt, antrean, komputasi):
    return round(rtt + antrean + komputasi, 2)
"""
A2 = """
def porsi_lewat_batas(waktu, batas):
    if not waktu:
        return 0.0
    return round(sum(1 for w in waktu if w > batas) / len(waktu), 3)
"""
A3 = """
def titik_impas_biaya(ukuran_mb, update, harga_gb, biaya_per_permintaan):
    if biaya_per_permintaan <= 0:
        return None
    return round(ukuran_mb / 1024 * harga_gb * update / biaya_per_permintaan, 1)
"""
A4 = """
def ketersediaan_hibrida(porsi_terputus, q_cloud, q_edge):
    return round((1 - porsi_terputus) * q_cloud + porsi_terputus * q_edge, 3)
"""
B1 = """
def pilih_anggaran(opsi, anggaran):
    layak = [o for o in opsi if o[1] <= anggaran]
    if not layak:
        return None
    return max(layak, key=lambda o: (o[2], -o[1]))[0]
"""
B2 = """
def indeks_kirim(yakin, f):
    k = int(f * len(yakin))
    urut = sorted(range(len(yakin)), key=lambda i: (yakin[i], i))
    return sorted(urut[:k])
"""
B3 = """
def porsi_byte(k, n_fitur):
    return round(k / n_fitur, 4)
"""
B4 = """
def rata_federasi(daftar_bobot, jumlah):
    total = sum(jumlah)
    d = len(daftar_bobot[0])
    return [round(sum(w[j] * n for w, n in zip(daftar_bobot, jumlah)) / total, 4) for j in range(d)]
"""
C1 = """
def porsi_versi_baru(p, hari, aktif=1.0):
    return round(aktif * (1 - (1 - p) ** hari), 3)
"""
C2 = """
def energi_cloud(byte, k, tail=0.3, j_per_byte=2e-6):
    return round((tail + byte * j_per_byte * k) / k, 4)
"""
C3 = """
import math
def sd_proporsi(n, p):
    if n <= 0:
        return None
    return round(math.sqrt(p * (1 - p) / n), 4)
"""
C4 = """
def pilih_jalur(est_rtt, overhead, batas, margin=0.8):
    if est_rtt + overhead <= batas * margin:
        return "cloud"
    return "perangkat"
"""

l1 = lesson(
    "H6-03-1",
    "Edge atau cloud: latensi jaringan, biaya, ketersediaan saat terputus, dan anggaran ukuran model",
    35,
    [
        "Membandingkan latensi cloud dan perangkat pada kualitas jaringan berbeda",
        "Menghitung titik impas biaya antara menyajikan dari cloud dan mengirim model ke perangkat",
        "Menghitung ketersediaan dan kualitas rata rata saat koneksi terputus",
        "Memilih ukuran model yang muat dalam anggaran perangkat"
    ],
    [
        tb("Dua tempat menjalankan model", "Model dapat dijalankan di server, yaitu cloud, atau di perangkat pengguna, yaitu edge. Di cloud, perangkat mengirim masukan lewat jaringan dan menerima jawaban. Di edge, model dikirim ke perangkat dan semua perhitungan terjadi di sana. Keduanya punya kelebihan dan biaya yang berbeda, dan banyak sistem memakai keduanya sekaligus. Pelajaran ini mengukur empat pertimbangan dasar: latensi, biaya, ketersediaan, dan ukuran model."),
        tb("Latensi dan jaringan", "Waktu yang dirasakan pengguna di cloud adalah waktu jaringan pulang pergi ditambah antrean dan komputasi di server. Di edge, waktu itu hanya komputasi di perangkat, yang biasanya lebih lambat dari server tetapi tidak bergantung pada jaringan. Karena waktu jaringan sangat bervariasi, yang perlu dilihat bukan hanya median, tetapi juga ekor distribusi."),
        CC(X1, "Kode membangkitkan seratus ribu permintaan untuk tiga kualitas jaringan dengan waktu pulang pergi berdistribusi lognormal. Cloud memakai waktu jaringan ditambah delapan milidetik komputasi dan antrean eksponensial, sedangkan perangkat memakai komputasi sekitar empat puluh lima milidetik. Dilaporkan median, persentil sembilan lima, dan porsi yang melewati seratus milidetik. Semua parameter adalah asumsi saya.", "latensi_edge_cloud.py"),
        tb("Membaca latensi", "Pada jaringan baik, cloud memberi median sekitar empat puluh dua koma sembilan milidetik dan persentil sembilan lima sekitar enam puluh empat koma tiga, tidak ada yang lewat seratus. Perangkat memberi median empat puluh lima dan persentil sembilan lima sekitar enam puluh dua koma lima. Pada jaringan sedang, cloud memberi median sekitar tujuh puluh tiga koma dua, persentil sembilan lima sekitar seratus empat puluh sembilan koma sembilan, dan sekitar dua puluh tiga persen melewati seratus. Pada jaringan buruk, cloud memberi median sekitar seratus enam puluh tiga, persentil sembilan lima sekitar lima ratus tujuh puluh, dan sekitar tujuh puluh lima persen melewati seratus. Perangkat tetap sekitar empat puluh lima dan persentil sembilan lima sekitar enam puluh dua koma enam pada ketiganya."),
        tb("Arti latensi", "Pada jaringan baik cloud dan perangkat setara dalam simulasi ini, dan cloud sedikit lebih cepat pada median. Pada jaringan buruk, perangkat lebih cepat sekitar tiga setengah kali pada median dan sembilan kali pada persentil sembilan lima. Jadi pilihan bergantung pada jaringan pengguna yang sebenarnya, bukan jaringan kantor pengembang. Angka ini memakai asumsi komputasi perangkat yang tetap, padahal perangkat nyata melambat saat panas atau baterai rendah."),
        tb("Biaya", "Cloud memungut biaya per permintaan untuk komputasi dan lalu lintas. Edge memindahkan biaya itu menjadi biaya mengirim model ke perangkat, dan biaya itu muncul tiap kali model diperbarui, bukan tiap permintaan. Karena itu ada jumlah permintaan per perangkat di mana edge mulai lebih murah."),
        CC(X2, "Kode menghitung titik impas jumlah permintaan per perangkat per bulan. Biaya cloud diasumsikan dua per sepuluh ribu dolar per permintaan dan biaya unduhan delapan sen per gigabyte, untuk model lima, lima puluh, dan lima ratus megabita dengan satu atau empat pembaruan per bulan. Biaya rekayasa dan energi tidak dihitung.", "titik_impas_edge.py"),
        tb("Membaca titik impas", "Model lima megabita dengan satu pembaruan per bulan impas pada sekitar dua permintaan per bulan dan dengan empat pembaruan pada sekitar tujuh koma delapan. Model lima puluh megabita impas pada sekitar sembilan belas koma lima dan tujuh puluh delapan koma satu permintaan. Model lima ratus megabita impas pada sekitar seratus sembilan puluh lima koma tiga dan tujuh ratus delapan puluh satu koma dua permintaan."),
        tb("Arti titik impas", "Bila perangkat membuat ratusan permintaan per bulan, biaya unduhan hampir tidak berarti dibanding biaya cloud. Pada angka asumsi ini, biaya langsung bukan penghalang edge, jadi keputusan lebih sering ditentukan oleh hal lain: waktu pengembangan untuk beragam perangkat, ruang penyimpanan, dan energi. Angka biaya per permintaan cloud sangat bergantung pada model dan penyedia, sehingga hasil ini hanya contoh cara menghitung."),
        tb("Ketersediaan", "Cloud bergantung pada koneksi. Saat pengguna tidak terhubung, permintaan gagal kecuali ada cadangan. Model di perangkat tetap menjawab, walau kualitasnya mungkin lebih rendah. Pola hibrida memakai cloud saat terhubung dan model perangkat sebagai cadangan."),
        CC(X3, "Kode mensimulasikan dua ribu pengguna dengan seratus permintaan, dan koneksi berpindah antara terhubung dan terputus sebagai rantai Markov dengan porsi waktu terputus dua, sepuluh, dan tiga puluh persen. Dibandingkan porsi permintaan yang terjawab oleh cloud saja, kualitas rata rata bila yang gagal diberi tebakan nol koma lima, dan kualitas rata rata hibrida. Kualitas cloud diasumsikan nol koma delapan satu dan perangkat nol koma tujuh empat.", "ketersediaan_hibrida.py"),
        tb("Membaca ketersediaan", "Dengan dua persen waktu terputus, cloud menjawab sekitar sembilan puluh delapan persen permintaan. Kualitas rata rata cloud saja sekitar nol koma delapan nol empat dan hibrida sekitar nol koma delapan nol sembilan. Dengan sepuluh persen terputus, cloud menjawab sekitar sembilan puluh persen, kualitas cloud saja sekitar nol koma tujuh tujuh sembilan dan hibrida sekitar nol koma delapan nol tiga. Dengan tiga puluh persen terputus, cloud menjawab sekitar tujuh puluh persen, kualitas cloud saja sekitar nol koma tujuh satu delapan dan hibrida sekitar nol koma tujuh delapan sembilan."),
        tb("Arti ketersediaan", "Pada tiga puluh persen waktu terputus, hibrida lebih baik sekitar tujuh poin kualitas daripada cloud saja walau model perangkat lebih lemah, karena jawaban yang sedikit lebih buruk lebih berguna daripada tidak ada jawaban. Kualitas diasumsikan, dan ia bergantung pada nilai tebakan yang dipakai untuk permintaan yang gagal. Porsi waktu terputus nyata harus diukur dari telemetri."),
        tb("Anggaran ukuran model", "Perangkat membatasi ukuran model karena ruang unduhan, memori, dan waktu komputasi. Karena akurasi naik pelan dengan ukuran, sering ada model jauh lebih kecil yang cukup baik. Pertanyaannya adalah model terbaik yang masih muat dalam anggaran."),
        CC(X4, "Kode melatih pohon boosting kedalaman tiga dengan lima, dua puluh, seratus, dan dua ratus pohon pada empat ribu butir. Dilaporkan jumlah simpul total sebagai ukuran model dan AUC pada sepuluh ribu data uji, rata rata tiga ulangan.", "anggaran_ukuran.py"),
        tb("Membaca anggaran ukuran", "Lima pohon memakai sekitar tujuh puluh lima simpul dengan AUC sekitar nol koma tujuh lima nol. Dua puluh pohon memakai tiga ratus simpul dengan AUC nol koma tujuh tujuh nol. Seratus pohon memakai sekitar seribu empat ratus enam puluh sembilan simpul dengan AUC nol koma delapan satu tiga. Dua ratus pohon memakai sekitar dua ribu delapan ratus sembilan puluh lima simpul dengan AUC nol koma delapan dua satu."),
        tb("Arti anggaran ukuran", "Dari dua puluh ke seratus pohon, AUC naik sekitar empat koma tiga poin dengan simpul sekitar lima kali lebih banyak. Dari seratus ke dua ratus pohon, simpul hampir dua kali lipat sementara AUC hanya naik sekitar nol koma delapan poin. Bila anggaran perangkat hanya cukup untuk sekitar tiga ratus simpul, pilihan terbaik di antara keempat adalah dua puluh pohon dengan AUC sekitar nol koma tujuh tujuh. Jumlah simpul bukan satuan memori, dan anggaran nyata harus dihitung dalam byte dan waktu pada perangkat tujuan."),
        tb("Menggabungkan pertimbangan", "Keempat pertimbangan jarang searah. Jaringan buruk dan perangkat sering terputus condong ke edge. Model besar yang tidak muat di perangkat condong ke cloud. Karena itu pilihan sering berbentuk kombinasi, yang dibahas pada pelajaran berikutnya, dengan edge untuk jawaban cepat dan cloud untuk kasus sulit."),
        tb("Mengukur di perangkat sungguhan", "Semua angka latensi di atas berasal dari simulasi, dan satu satunya cara memperoleh angka sebenarnya adalah mengukur pada perangkat yang dipakai pengguna. Pengukuran yang berguna mencakup beberapa kelas perangkat, dari yang murah sampai yang mahal, dalam keadaan dingin dan panas, serta pada jaringan yang direkam dari pengguna nyata. Hasilnya dilaporkan sebagai distribusi, bukan satu angka."),
        tb("Pertanyaan pembuka", "Sebelum memilih tempat menjalankan model, ajukan lima pertanyaan. Berapa batas waktu respons produk? Seberapa sering pengguna terputus atau berjaringan buruk? Apakah data masukan boleh meninggalkan perangkat? Seberapa besar model yang cukup baik? Dan berapa biaya per permintaan yang dapat ditanggung? Jawaban yang saling bertentangan menunjukkan perlunya kombinasi."),
        tb("Dampak pada pengujian", "Model di edge menambah ruang pengujian: versi sistem operasi, jenis perangkat keras, dan kondisi daya. Satu hasil bagus pada satu telepon tidak menjamin hasil yang sama pada telepon lain, sehingga daftar perangkat uji perlu dipilih dari data penggunaan, bukan dari perangkat yang kebetulan dimiliki tim."),
        tb("Batas contoh", "Contoh ini terbatas. Semua parameter jaringan, biaya, dan kualitas adalah asumsi saya, bukan pengukuran. Latensi perangkat dianggap tetap. Biaya hanya mencakup unduhan dan permintaan. Jumlah simpul pohon dipakai sebagai ukuran, bukan byte."),
        E("H6-03-1-ex1", "mudah", "Tulis fungsi `latensi_cloud(rtt, antrean, komputasi)` yang mengembalikan jumlah ketiganya dalam milidetik, dibulatkan dua desimal.", ST("latensi_cloud", "rtt, antrean, komputasi"), PX("""
assert latensi_cloud(30, 5, 8) == 43
assert latensi_cloud(0, 0, 0) == 0
assert latensi_cloud(60.5, 2.25, 8) == 70.75
assert latensi_cloud(100, 0, 10) == 110
"""), "Jumlahkan lalu bulatkan.", X(A1)),
        E("H6-03-1-ex2", "sedang", "Tulis fungsi `porsi_lewat_batas(waktu, batas)` yang mengembalikan porsi nilai dalam `waktu` yang lebih besar dari `batas` (ketat), dibulatkan tiga desimal. Kembalikan `0.0` bila daftar kosong.", ST("porsi_lewat_batas", "waktu, batas"), PX("""
assert porsi_lewat_batas([50, 120, 100, 300], 100) == 0.5
assert porsi_lewat_batas([], 100) == 0.0
assert porsi_lewat_batas([100, 100], 100) == 0.0
assert porsi_lewat_batas([101], 100) == 1.0
"""), "Nilai yang tepat sama dengan batas belum melewati.", X(A2)),
        E("H6-03-1-ex3", "sedang", "Tulis fungsi `titik_impas_biaya(ukuran_mb, update, harga_gb, biaya_per_permintaan)` yang mengembalikan jumlah permintaan per bulan di mana biaya unduhan `ukuran_mb / 1024 * harga_gb * update` sama dengan biaya cloud, dibulatkan satu desimal. Kembalikan `None` bila `biaya_per_permintaan` nol atau kurang.", ST("titik_impas_biaya", "ukuran_mb, update, harga_gb, biaya_per_permintaan"), PX("""
assert titik_impas_biaya(50, 1, 0.08, 0.0002) == 19.5
assert titik_impas_biaya(500, 4, 0.08, 0.0002) == 781.2
assert titik_impas_biaya(5, 1, 0.08, 0.0002) == 2.0
assert titik_impas_biaya(50, 1, 0.08, 0) is None
"""), "Bagi biaya unduhan dengan biaya satu permintaan.", X(A3)),
        E("H6-03-1-ex4", "menantang", "Tulis fungsi `ketersediaan_hibrida(porsi_terputus, q_cloud, q_edge)` yang mengembalikan kualitas rata rata bila cloud dipakai saat terhubung dan perangkat saat terputus, yaitu `(1 - porsi_terputus) * q_cloud + porsi_terputus * q_edge`, dibulatkan tiga desimal.", ST("ketersediaan_hibrida", "porsi_terputus, q_cloud, q_edge"), PX("""
assert ketersediaan_hibrida(0.1, 0.81, 0.74) == 0.803
assert ketersediaan_hibrida(0, 0.81, 0.74) == 0.81
assert ketersediaan_hibrida(1, 0.81, 0.74) == 0.74
assert ketersediaan_hibrida(0.3, 0.81, 0.74) == 0.789
"""), "Ini rata rata tertimbang dua kualitas.", X(A4)),
    ],
    [
        M("Memilih edge atau cloud hanya dari median latensi.", "Lihat persentil sembilan lima dan porsi yang melewati batas pada jaringan pengguna yang sebenarnya."),
        M("Menghitung biaya edge hanya dari unduhan model.", "Tambahkan biaya pengembangan per perangkat, ruang penyimpanan, dan energi."),
        M("Tidak menyediakan cadangan saat pengguna terputus.", "Siapkan model perangkat atau hasil tersimpan dan ukur kualitasnya."),
    ],
    [
        Q("Pada jaringan buruk di simulasi, berapa kira kira persentil sembilan lima cloud dibanding perangkat?", ["Sekitar lima ratus tujuh puluh milidetik lawan sekitar enam puluh dua", "Sama", "Cloud lebih cepat", "Keduanya nol"], 0, "Sekitar tujuh puluh lima persen permintaan cloud melewati seratus milidetik dan perangkat tidak ada.", hint="Lihat baris jaringan buruk."),
        Q("Apa arti titik impas sembilan belas koma lima permintaan per bulan pada model lima puluh megabita dan satu pembaruan?", ["Di atas jumlah itu edge lebih murah pada angka asumsi", "Edge selalu lebih mahal", "Cloud gratis", "Model terlalu besar"], 0, "Biaya unduhan sebanding dengan biaya sekitar sembilan belas koma lima permintaan cloud.", hint="Bandingkan dua biaya."),
        Q("Mengapa hibrida lebih baik pada tiga puluh persen waktu terputus?", ["Perangkat menjawab saat cloud tidak terjangkau", "Perangkat selalu lebih akurat", "Cloud lebih murah", "Koneksi diperbaiki"], 0, "Kualitas hibrida sekitar nol koma tujuh delapan sembilan lawan nol koma tujuh satu delapan untuk cloud saja.", hint="Yang gagal diberi tebakan."),
        Q("Dari model dengan dua puluh pohon ke seratus pohon, apa yang terjadi?", ["AUC naik sekitar empat koma tiga poin dan simpul sekitar lima kali lebih banyak", "AUC turun", "Simpul sama", "AUC naik dua puluh poin"], 0, "Dari nol koma tujuh tujuh nol ke nol koma delapan satu tiga.", hint="Lihat kolom simpul dan AUC."),
        Q("Apa pelajaran dari asumsi dalam contoh ini?", ["Angka biaya dan kualitas harus diganti dengan pengukuran sistem sendiri", "Angka sudah berlaku di mana pun", "Biaya tidak penting", "Latensi tidak penting"], 0, "Semua parameter jaringan, biaya, dan kualitas adalah asumsi.", hint="Bagian batas contoh."),
    ],
    [
        "Latensi cloud bergantung pada jaringan, jadi lihat persentil sembilan lima dan porsi yang melewati batas.",
        "Titik impas biaya dihitung dari ukuran model, jumlah pembaruan, dan biaya per permintaan.",
        "Model perangkat sebagai cadangan menaikkan kualitas rata rata saat koneksi sering terputus.",
        "Pilih model terbaik yang masih muat dalam anggaran ukuran.",
    ],
    [],
)

l2 = lesson(
    "H6-03-2",
    "Kombinasi edge dan cloud: kaskade, komputasi terbagi, derau privasi, dan pembelajaran federasi",
    35,
    [
        "Mengukur kaskade dengan model kecil di perangkat dan model besar di cloud",
        "Menghitung byte yang dikirim pada komputasi terbagi dan dampaknya pada AUC",
        "Menilai biaya akurasi dari derau yang ditambahkan di perangkat",
        "Memahami rata rata bobot pada pembelajaran federasi dan batas hasil mainan"
    ],
    [
        tb("Memakai keduanya", "Edge dan cloud tidak harus dipilih salah satu. Perangkat dapat menjawab kasus mudah sendiri dan menyerahkan kasus sulit ke cloud. Perangkat dapat memproses masukan menjadi ringkasan kecil sebelum mengirimnya. Perangkat dapat menambahkan derau agar data mentah tidak meninggalkannya. Atau model dapat dilatih dari data banyak perangkat tanpa mengumpulkan data itu. Pelajaran ini mengukur keempatnya pada simulasi."),
        tb("Kaskade", "Pada kaskade, model kecil di perangkat menghitung probabilitas, dan hanya butir yang paling tidak pasti, yaitu probabilitasnya paling dekat dengan nol koma lima, dikirim ke model besar di cloud. Porsi yang dikirim mengatur kompromi antara kualitas dan biaya jaringan."),
        CC(Y1, "Kode melatih regresi logistik sebagai model perangkat dan pohon boosting seratus pohon sebagai model cloud pada data dengan aturan label non linear. Sebagian butir paling tidak pasti dari model perangkat dikirim ke cloud, dengan porsi nol, sepuluh, dua puluh, tiga puluh, lima puluh, dan seratus persen. Akurasi gabungan dihitung pada sepuluh ribu data uji, rata rata lima ulangan.", "kaskade.py"),
        tb("Membaca kaskade", "Tanpa mengirim apa pun akurasi sekitar nol koma enam sembilan nol. Mengirim sepuluh persen memberi sekitar nol koma tujuh satu satu, dua puluh persen sekitar nol koma tujuh tiga nol, tiga puluh persen sekitar nol koma tujuh empat enam, lima puluh persen sekitar nol koma tujuh enam sembilan, dan seratus persen sekitar nol koma tujuh sembilan tiga."),
        tb("Arti kaskade", "Selisih seluruhnya sekitar sepuluh koma tiga poin. Mengirim tiga puluh persen butir sudah memulihkan sekitar lima koma enam poin, atau sedikit lebih dari separuh selisih, dan lima puluh persen memulihkan sekitar tujuh koma sembilan poin, atau sekitar tiga perempat. Manfaat per butir yang dikirim menurun, karena butir yang dikirim lebih dulu adalah yang paling tidak pasti bagi model perangkat. Hasil ini bergantung pada aturan label non linear yang saya buat, yang sulit bagi model linear."),
        tb("Komputasi terbagi", "Pada komputasi terbagi, perangkat menjalankan bagian pertama model dan mengirim hasil perantara, bukan masukan mentah. Bila hasil perantara jauh lebih kecil, jaringan terpakai lebih sedikit. Contoh sederhananya adalah mengirim beberapa komponen utama sebagai ganti semua fitur."),
        CC(Y2, "Kode membangkitkan enam puluh fitur dari delapan faktor laten ditambah derau. Perangkat mengirim k komponen utama dengan empat byte per angka, dan cloud melatih regresi logistik pada komponen itu. Dibandingkan k dua, empat, delapan, enam belas, dan semua enam puluh fitur, dengan AUC pada sepuluh ribu data uji, rata rata sepuluh ulangan.", "komputasi_terbagi.py"),
        tb("Membaca komputasi terbagi", "Dengan dua komponen dan delapan byte AUC sekitar nol koma enam tiga empat. Dengan empat komponen dan enam belas byte sekitar nol koma tujuh dua lima. Dengan delapan komponen dan tiga puluh dua byte sekitar nol koma delapan lima dua. Dengan enam belas komponen dan enam puluh empat byte sekitar nol koma delapan lima satu. Dengan semua fitur dan dua ratus empat puluh byte sekitar nol koma delapan empat enam."),
        tb("Arti komputasi terbagi", "Delapan komponen memberi AUC setara bahkan sedikit di atas semua fitur dengan sekitar tiga belas persen byte. Hasil ini menguntungkan karena data saya dibangkitkan dari tepat delapan faktor laten, jadi delapan komponen menangkap hampir semua sinyal. Pada data nyata tidak ada angka ajaib seperti itu, dan jumlah komponen yang cukup harus dicari dari data. Selisih nol koma nol nol enam di atas semua fitur kecil dan tidak diuji kepentingannya. Perangkat juga harus menyimpan dan menjalankan transformasi komponen utama."),
        tb("Derau di perangkat", "Untuk menjaga data mentah, perangkat dapat menambahkan derau acak pada masukan sebelum mengirimnya. Derau yang lebih besar menyembunyikan lebih banyak, tetapi mengurangi sinyal yang dapat dipelajari cloud. Derau Gauss sederhana seperti di sini bukan jaminan privasi formal, dan jaminan formal membutuhkan mekanisme dan analisis tersendiri."),
        CC(Y3, "Kode menambahkan derau Gauss berdeviasi baku s pada tiap fitur sebelum dikirim, untuk s nol, nol koma lima, satu, dua, dan empat. Regresi logistik di cloud dilatih dan diuji pada data berderau, pada lima ribu butir latih dan sepuluh ribu butir uji, rata rata sepuluh ulangan. Sepuluh fitur berbobot menurun.", "derau_privasi.py"),
        tb("Membaca derau", "Tanpa derau AUC sekitar nol koma delapan lima delapan. Dengan s nol koma lima sekitar nol koma delapan satu enam. Dengan satu sekitar nol koma tujuh empat tiga. Dengan dua sekitar nol koma enam lima satu. Dengan empat sekitar nol koma lima tujuh sembilan."),
        tb("Arti derau", "Derau berdeviasi baku nol koma lima, setengah dari simpangan baku fitur, mengurangi sekitar empat poin AUC. Derau sebesar simpangan baku fitur mengurangi sekitar sebelas koma lima poin, dan derau empat kali sinyal membuat AUC hampir acak. Kompromi privasi dan kualitas ini nyata dan harus dipilih sadar. Besar penurunan bergantung pada jumlah fitur dan bobotnya, dan keamanan sebenarnya dari derau tertentu tidak diukur di sini."),
        tb("Pembelajaran federasi", "Pembelajaran federasi melatih model dari data yang tetap di perangkat. Tiap perangkat memperbarui model dengan data lokalnya, lalu server merata ratakan pembaruan, biasanya dengan bobot sesuai jumlah data tiap perangkat, dan mengirim model hasil rata rata kembali. Pada contoh ini dipakai regresi logistik dengan lima langkah lokal per putaran."),
        CC(Y4, "Kode membuat sepuluh klien dengan dua ratus butir masing masing. Pada satu pengaturan data seragam, pada pengaturan lain tiap klien punya geseran intersep acak sendiri. Dibandingkan pelatihan terpusat, federasi tiga puluh putaran, dan pelatihan lokal saja yang dirata ratakan AUC-nya, pada data uji gabungan lima ribu butir, rata rata lima ulangan.", "federasi_mainan.py"),
        tb("Membaca federasi", "Pada data seragam, terpusat dan federasi sama sekitar nol koma delapan nol lima, dan pelatihan lokal saja sekitar nol koma tujuh sembilan tujuh. Pada data bias per klien, terpusat dan federasi sama sekitar nol koma tujuh dua tujuh, dan lokal saja sekitar nol koma tujuh satu empat."),
        tb("Arti federasi", "Federasi mencapai AUC yang sama dengan pelatihan terpusat pada tiga desimal, dan lebih baik daripada pelatihan lokal saja, sekitar nol koma delapan poin pada data seragam dan sekitar satu koma tiga poin pada data bias. Ini mainan: klien yang berbeda hanya dalam satu geseran dan modelnya linear, yang kasus mudah untuk federasi. Pada data yang sangat berbeda antar klien atau model yang dalam, federasi dikenal lebih sulit, tetapi itu tidak diukur di sini."),
        tb("Memilih pola", "Keempat pola menjawab kebutuhan berbeda. Kaskade menjawab biaya dan kualitas ketika sebagian besar kasus mudah. Komputasi terbagi menjawab beban jaringan ketika masukan besar tetapi sinyalnya padat. Derau di perangkat menjawab kekhawatiran data mentah meninggalkan perangkat. Federasi menjawab ketiadaan data terpusat. Kebutuhan yang tidak ada pada produk sebaiknya tidak dipenuhi, karena tiap pola menambah komponen yang harus dipelihara dan diuji."),
        tb("Kompleksitas yang ikut", "Setiap pola menambah titik kegagalan. Kaskade membutuhkan dua model yang versinya harus cocok dan ambang yang dikalibrasi. Komputasi terbagi membutuhkan transformasi di perangkat yang identik dengan yang dipakai saat pelatihan. Derau dan federasi membutuhkan pemantauan yang tidak melihat data mentah. Karena itu perhitungan manfaat sebaiknya memuat biaya pemeliharaan, bukan hanya angka kualitas."),
        tb("Menguji kombinasi", "Pengujian kombinasi tidak cukup dengan menguji tiap bagian terpisah. Sistem harus diuji sebagai satu kesatuan pada jaringan buruk, saat model cloud tidak menjawab, dan saat versi perangkat lebih lama daripada versi cloud. Banyak kegagalan nyata muncul di sambungan antar bagian, yang tidak terlihat dari metrik tiap model."),
        tb("Mengukur biaya jaringan", "Pada kaskade dan komputasi terbagi, hasil yang dilaporkan adalah kualitas, tetapi keputusan juga bergantung pada byte yang dikirim dan jumlah permintaan ke cloud. Karena itu tabel hasil sebaiknya selalu memuat kedua sumbu, kualitas dan biaya, supaya pilihan titik kerja dapat dibahas dengan angka dan bukan dengan kesan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan model yang dipakai sederhana. Kaskade memakai satu aturan label non linear. Hasil komputasi terbagi diuntungkan oleh data dengan delapan faktor laten. Derau Gauss bukan jaminan privasi formal. Federasi mainan tidak mencakup komunikasi, perangkat yang tidak hadir, atau serangan."),
        E("H6-03-2-ex1", "mudah", "Tulis fungsi `porsi_byte(k, n_fitur)` yang mengembalikan `k / n_fitur` dibulatkan empat desimal.", ST("porsi_byte", "k, n_fitur"), PX("""
assert porsi_byte(8, 60) == 0.1333
assert porsi_byte(60, 60) == 1.0
assert porsi_byte(2, 60) == 0.0333
assert porsi_byte(0, 60) == 0.0
"""), "Gunakan `round` dengan empat desimal.", X(B3)),
        E("H6-03-2-ex2", "sedang", "Tulis fungsi `indeks_kirim(yakin, f)` yang menerima daftar nilai keyakinan dan porsi `f`, lalu mengembalikan indeks `int(f * len(yakin))` butir dengan keyakinan terendah (seri dipilih indeks lebih kecil), terurut menaik.", ST("indeks_kirim", "yakin, f"), PX("""
assert indeks_kirim([0.9, 0.1, 0.5, 0.3], 0.5) == [1, 3]
assert indeks_kirim([0.9, 0.1], 0) == []
assert indeks_kirim([0.9, 0.1, 0.5, 0.3], 1.0) == [0, 1, 2, 3]
assert indeks_kirim([0.5, 0.5, 0.5], 0.34) == [0]
"""), "Urutkan indeks menurut pasangan keyakinan dan indeks, lalu urutkan hasil.", X(B2)),
        E("H6-03-2-ex3", "sedang", "Tulis fungsi `pilih_anggaran(opsi, anggaran)` yang menerima daftar tupel `(nama, ukuran, auc)` dan mengembalikan nama opsi dengan AUC tertinggi di antara yang `ukuran <= anggaran`. Bila AUC sama, pilih ukuran lebih kecil. Kembalikan `None` bila tidak ada yang muat.", ST("pilih_anggaran", "opsi, anggaran"), PX("""
o = [('a', 75, 0.75), ('b', 300, 0.77), ('c', 1468, 0.813), ('d', 2894, 0.821)]
assert pilih_anggaran(o, 400) == 'b'
assert pilih_anggaran(o, 2000) == 'c'
assert pilih_anggaran([('a', 75, 0.75)], 50) is None
assert pilih_anggaran([('a', 75, 0.75), ('d', 2894, 0.821)], 5000) == 'd'
"""), "Saring dulu yang muat, lalu `max` dengan kunci pasangan AUC dan ukuran negatif.", X(B1)),
        E("H6-03-2-ex4", "menantang", "Tulis fungsi `rata_federasi(daftar_bobot, jumlah)` yang menerima daftar vektor bobot klien dan jumlah data tiap klien, lalu mengembalikan rata rata tertimbang per posisi dibulatkan empat desimal.", ST("rata_federasi", "daftar_bobot, jumlah"), PX("""
assert rata_federasi([[1, 0], [3, 4]], [1, 1]) == [2.0, 2.0]
assert rata_federasi([[1, 0], [3, 4]], [3, 1]) == [1.5, 1.0]
assert rata_federasi([[2.0]], [5]) == [2.0]
assert rata_federasi([[1, 1], [2, 2], [3, 3]], [1, 1, 2]) == [2.25, 2.25]
"""), "Jumlahkan bobot dikali jumlah data lalu bagi dengan total data.", X(B4)),
    ],
    [
        M("Mengirim semua butir ke cloud padahal sebagian besar mudah.", "Ukur kurva kualitas terhadap porsi yang dikirim dan pilih titiknya."),
        M("Menganggap derau sembarang sebagai jaminan privasi.", "Pilih mekanisme dengan analisis formal bila jaminan dibutuhkan dan ukur biaya kualitasnya."),
        M("Menyimpulkan federasi selalu setara terpusat dari satu contoh mudah.", "Uji dengan data yang sangat berbeda antar klien dan model yang sebenarnya."),
    ],
    [
        Q("Berapa akurasi gabungan bila lima puluh persen butir paling tidak pasti dikirim ke cloud pada simulasi?", ["Sekitar nol koma tujuh enam sembilan", "Sekitar nol koma enam sembilan nol", "Sekitar nol koma nol", "Sekitar satu"], 0, "Cloud saja memberi nol koma tujuh sembilan tiga dan perangkat saja nol koma enam sembilan nol.", hint="Baris nol koma lima."),
        Q("Mengapa delapan komponen utama cukup pada contoh komputasi terbagi?", ["Data dibangkitkan dari tepat delapan faktor laten", "Selalu begitu", "Karena empat byte", "Karena cloud kuat"], 0, "Pada data nyata jumlah komponen yang cukup harus dicari.", hint="Cara data dibuat."),
        Q("Apa yang terjadi pada AUC saat derau berdeviasi baku satu ditambahkan?", ["Turun dari sekitar nol koma delapan lima delapan menjadi sekitar nol koma tujuh empat tiga", "Tetap sama", "Naik", "Menjadi nol"], 0, "Penurunan sekitar sebelas koma lima poin.", hint="Baris s sama dengan satu."),
        Q("Apa yang dilakukan server pada pembelajaran federasi?", ["Merata ratakan bobot dari perangkat, tertimbang jumlah data", "Mengumpulkan semua data mentah", "Menghapus model", "Mengganti label"], 0, "Data tetap di perangkat dan hanya pembaruan model yang dikirim.", hint="Rata rata tertimbang."),
        Q("Apa batas utama contoh federasi mainan?", ["Klien hanya berbeda dalam satu geseran dan modelnya linear", "Terlalu banyak klien", "Tidak ada hasil", "Data nyata"], 0, "Kasus yang lebih sulit tidak diukur.", hint="Bagian batas contoh."),
    ],
    [
        "Kaskade memulihkan sebagian besar selisih dengan mengirim hanya butir paling tidak pasti.",
        "Komputasi terbagi menghemat byte bila ringkasan kecil menangkap sinyal, tetapi jumlah komponen harus dicari dari data.",
        "Derau di perangkat menukar privasi dengan kualitas, dan bukan jaminan formal.",
        "Federasi mainan menyamai pelatihan terpusat, tetapi kasus sulit tidak diukur.",
    ],
    [],
)

l3 = lesson(
    "H6-03-3",
    "Operasi di perangkat: penyebaran versi, energi, pemantauan dari sampel, dan pemilihan jalur saat jaringan berubah",
    35,
    [
        "Memperkirakan berapa lama versi model baru sampai ke sebagian besar perangkat",
        "Membandingkan energi satu prediksi di perangkat dan lewat radio",
        "Mengukur ketidakpastian metrik dari sampel telemetri kecil",
        "Memilih jalur cloud atau perangkat per permintaan dari perkiraan waktu jaringan"
    ],
    [
        tb("Setelah model dikirim", "Memilih edge berarti mengelola ribuan sampai jutaan salinan model di tangan pengguna. Kita tidak mengendalikan kapan perangkat memperbarui, berapa baterainya, atau kapan ia terhubung. Pelajaran ini mengukur empat akibat praktisnya pada simulasi: kecepatan penyebaran versi, energi, kemampuan memantau, dan pemilihan jalur saat jaringan berubah."),
        tb("Penyebaran versi", "Model baru tidak sampai ke semua perangkat sekaligus. Perangkat memperbarui saat terhubung dan memenuhi syarat, misalnya sedang mengisi daya, sehingga sebagian ada pada versi lama untuk waktu lama. Selama itu sistem melayani beberapa versi bersamaan, dan semua versi harus tetap berfungsi."),
        CC(Z1, "Kode mensimulasikan sepuluh ribu perangkat dengan sepuluh persen tidak aktif sama sekali. Tiap hari perangkat aktif yang belum memperbarui memperbarui dengan peluang p, yaitu nol koma dua lima atau nol koma nol lima. Dilaporkan porsi perangkat pada versi baru setelah satu, tiga, tujuh, empat belas, dan tiga puluh hari. Semua angka adalah asumsi saya.", "penyebaran_versi.py"),
        tb("Membaca penyebaran", "Dengan p nol koma dua lima, porsi pada versi baru sekitar nol koma dua satu empat setelah satu hari, nol koma lima nol lima setelah tiga hari, nol koma tujuh tujuh sembilan setelah tujuh hari, nol koma delapan delapan dua setelah empat belas hari, dan nol koma delapan sembilan enam setelah tiga puluh hari. Dengan p nol koma nol lima, sekitar nol koma nol empat enam, nol koma satu dua tujuh, nol koma dua enam lima, nol koma empat lima tiga, dan nol koma tujuh."),
        tb("Arti penyebaran", "Pada p nol koma dua lima, hampir semua perangkat aktif sudah pada versi baru setelah dua minggu, dan sisanya adalah perangkat yang tidak pernah aktif sehingga porsi menempel di sekitar sembilan puluh persen. Pada p nol koma nol lima, setelah sebulan baru tujuh puluh persen. Selama jangka itu versi lama tetap dipakai, jadi tidak boleh ada perubahan yang membuat versi lama berhenti bekerja, misalnya menghapus titik akhir atau mengubah format tanpa kompatibilitas."),
        tb("Energi per prediksi", "Baterai adalah anggaran nyata di perangkat. Menjalankan model memakai daya sebesar daya komputasi dikali waktu. Mengirim ke cloud memakai energi radio, yang mencakup biaya membangunkan radio dan biaya per byte. Karena biaya membangunkan radio dapat besar, mengelompokkan beberapa permintaan dalam satu bangun dapat menghemat banyak."),
        CC(Z2, "Kode menghitung energi dengan asumsi: perangkat memakai dua watt selama empat puluh milidetik, sedangkan permintaan cloud memakai nol koma tiga joule per bangun radio ditambah dua mikrojoule per byte. Dihitung energi per permintaan untuk muatan seribu dan seratus ribu byte, dengan satu dan sepuluh permintaan per bangun. Angka angka ini adalah asumsi, bukan pengukuran.", "energi_prediksi.py"),
        tb("Membaca energi", "Perangkat memakai sekitar nol koma nol delapan joule per prediksi. Cloud dengan muatan seribu byte memakai sekitar nol koma tiga nol dua joule bila tiap permintaan membangunkan radio dan sekitar nol koma nol tiga dua bila sepuluh permintaan dikelompokkan. Dengan muatan seratus ribu byte, sekitar nol koma lima joule sendiri dan sekitar nol koma dua tiga bila sepuluh dikelompokkan."),
        tb("Arti energi", "Dengan asumsi ini, satu permintaan cloud kecil memakai sekitar empat kali energi prediksi di perangkat, dan mengelompokkan sepuluh permintaan membuatnya sekitar dua setengah kali lebih hemat daripada perangkat. Dengan muatan besar, cloud tetap lebih boros walau dikelompokkan. Jadi kesimpulan bergantung pada angka daya dan ukuran muatan, yang perlu diukur pada perangkat sebenarnya, dan model perangkat yang jauh lebih besar akan mengubah hitungannya."),
        tb("Memantau dari sampel", "Model di perangkat sulit dipantau karena label dan masukan tidak otomatis kembali ke server. Biasanya hanya sampel kecil prediksi yang punya label dan dikirim sebagai telemetri. Pertanyaannya adalah seberapa kecil sampel itu masih berguna untuk memantau metrik seperti AUC."),
        CC(Z3, "Kode membangkitkan seratus ribu prediksi dengan AUC sebenarnya sekitar nol koma delapan. Dari situ diambil sampel berlabel dengan porsi nol koma nol nol satu, nol koma nol satu, dan nol koma satu, lalu AUC dihitung ulang dua puluh kali. Dilaporkan deviasi baku taksiran AUC antar ulangan.", "telemetri_sampel.py"),
        tb("Membaca telemetri", "AUC pada seluruh data sekitar nol koma tujuh sembilan sembilan. Dengan seratus butir berlabel, deviasi baku taksiran sekitar nol koma nol empat tujuh. Dengan seribu butir sekitar nol koma nol satu empat. Dengan sepuluh ribu butir sekitar nol koma nol nol empat."),
        tb("Arti telemetri", "Dengan seratus butir, taksiran AUC dapat meleset sekitar empat sampai lima poin dalam satu deviasi baku, sehingga penurunan kecil tidak terdeteksi. Dengan sepuluh ribu butir, deviasi bakunya kurang dari setengah poin. Deviasi baku turun kira kira berbanding terbalik dengan akar jumlah sampel, dan dari seratus ke sepuluh ribu butir turunnya sekitar dua belas kali, dekat dengan sepuluh kali yang diharapkan dari aturan itu. Karena itu rencana telemetri harus menetapkan jumlah sampel berlabel yang cukup untuk perubahan yang ingin dideteksi."),
        tb("Memilih jalur saat jaringan berubah", "Karena kualitas jaringan berubah dari waktu ke waktu, perangkat dapat memilih jalur per permintaan. Ia memperkirakan waktu jaringan dari permintaan terakhir, dan memakai cloud hanya bila perkiraan itu masih memberi sisa dalam batas waktu. Bila tidak, ia memakai model perangkat."),
        CC(Z4, "Kode mensimulasikan dua puluh ribu permintaan dengan jaringan yang berpindah antara keadaan baik dan buruk sebagai rantai Markov. Batas waktu seratus milidetik, perangkat selalu empat puluh lima milidetik dengan kualitas nol koma tujuh empat, dan cloud butuh waktu jaringan ditambah sepuluh milidetik dengan kualitas nol koma delapan satu. Permintaan yang melewati batas diberi kualitas nol koma lima. Dibandingkan selalu cloud, selalu perangkat, dan kebijakan adaptif dari rata rata bergerak waktu jaringan.", "jalur_adaptif.py"),
        tb("Membaca pemilihan jalur", "Selalu cloud tepat waktu pada sekitar tujuh puluh satu persen permintaan dengan kualitas rata rata sekitar nol koma tujuh satu sembilan. Selalu perangkat tepat waktu pada semua permintaan dengan kualitas nol koma tujuh empat. Kebijakan adaptif tepat waktu pada sekitar sembilan puluh tujuh koma lima persen permintaan dengan kualitas rata rata sekitar nol koma tujuh tujuh empat."),
        tb("Arti pemilihan jalur", "Selalu cloud kalah dari selalu perangkat karena jaringan buruk sering membuat permintaan melewati batas, dan permintaan itu diberi kualitas rendah. Kebijakan adaptif lebih baik sekitar tiga koma empat poin kualitas daripada selalu perangkat, karena memakai cloud saat jaringan baik. Hasil ini dipengaruhi seluruhnya oleh angka asumsi, terutama kualitas dua model dan seberapa lama jaringan buruk bertahan. Kebijakan adaptif tetap salah saat jaringan baru berubah, dan sisa dua setengah persen permintaan yang terlambat adalah akibatnya."),
        tb("Daftar periksa operasi", "Sebelum menyebar model ke perangkat, tanyakan hal hal berikut. Apakah semua versi yang masih beredar tetap kompatibel dengan server? Apakah ada rencana mundur bila versi baru bermasalah? Berapa sampel berlabel yang akan kembali untuk memantau kualitas? Berapa energi yang dipakai pada perangkat termurah? Dan apa yang terjadi saat jaringan atau model gagal? Jawaban yang hanya berupa harapan perlu diganti dengan pengukuran."),
        tb("Menghubungkan keempat hasil", "Keempat hasil saling berkaitan. Penyebaran yang lambat berarti telemetri dari versi baru datang sedikit demi sedikit, sehingga keputusan untuk mundur harus menunggu sampel yang cukup. Energi yang dipakai menentukan seberapa sering pengguna mengizinkan pembaruan di latar belakang. Pemilihan jalur menentukan permintaan mana yang menghasilkan label yang kembali. Karena itu operasi di perangkat dirancang sebagai satu sistem, bukan empat masalah terpisah."),
        tb("Rencana mundur", "Karena versi baru dapat bermasalah dan penyebarannya lambat, rencana mundur perlu ada sejak awal. Cara umum adalah menyimpan versi lama di perangkat dan memiliki sakelar jarak jauh yang memilih versi aktif. Dengan begitu mundur tidak menunggu pengguna memperbarui lagi. Rencana ini harus diuji sebelum dibutuhkan, termasuk pada perangkat yang jarang terhubung."),
        tb("Metrik operasi yang layak dipantau", "Beberapa metrik sederhana cukup untuk memulai: porsi perangkat pada tiap versi, porsi permintaan yang memakai cadangan, waktu jawab pada persentil sembilan lima, energi per prediksi pada perangkat termurah, dan jumlah sampel berlabel yang kembali per hari. Tiap metrik punya batas peringatan yang disepakati lebih dulu."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan hampir semua parameter adalah asumsi saya, termasuk peluang pembaruan, daya perangkat, biaya radio, dan kualitas dua model. Perilaku perangkat nyata, seperti pembatasan latar belakang oleh sistem operasi, tidak dimodelkan. Pemilihan jalur memakai satu pola perubahan jaringan."),
        E("H6-03-3-ex1", "mudah", "Tulis fungsi `porsi_versi_baru(p, hari, aktif=1.0)` yang mengembalikan porsi perangkat pada versi baru setelah `hari` hari, yaitu `aktif * (1 - (1 - p) ** hari)`, dibulatkan tiga desimal.", ST("porsi_versi_baru", "p, hari, aktif=1.0"), PX("""
assert porsi_versi_baru(0.25, 1) == 0.25
assert porsi_versi_baru(0.25, 3) == 0.578
assert porsi_versi_baru(0.05, 7, 0.9) == 0.271
assert porsi_versi_baru(0.5, 0) == 0.0
"""), "Peluang belum memperbarui setelah beberapa hari adalah `(1 - p) ** hari`.", X(C1)),
        E("H6-03-3-ex2", "sedang", "Tulis fungsi `energi_cloud(byte, k, tail=0.3, j_per_byte=2e-6)` yang mengembalikan energi per permintaan bila `k` permintaan berbagi satu bangun radio: `(tail + byte * j_per_byte * k) / k`, dibulatkan empat desimal.", ST("energi_cloud", "byte, k, tail=0.3, j_per_byte=2e-6"), PX("""
assert energi_cloud(1000, 1) == 0.302
assert energi_cloud(1000, 10) == 0.032
assert energi_cloud(100000, 1) == 0.5
assert energi_cloud(100000, 10) == 0.23
"""), "Biaya bangun dibagi rata ke semua permintaan dalam kelompok.", X(C2)),
        E("H6-03-3-ex3", "sedang", "Tulis fungsi `sd_proporsi(n, p)` yang mengembalikan deviasi baku taksiran proporsi `sqrt(p * (1 - p) / n)`, dibulatkan empat desimal. Kembalikan `None` bila `n` nol atau kurang.", ST("sd_proporsi", "n, p"), PX("""
assert sd_proporsi(100, 0.5) == 0.05
assert sd_proporsi(10000, 0.5) == 0.005
assert sd_proporsi(0, 0.5) is None
assert sd_proporsi(400, 0.1) == 0.015
"""), "Impor `math` di dalam fungsi dan gunakan `math.sqrt`.", X(C3)),
        E("H6-03-3-ex4", "menantang", "Tulis fungsi `pilih_jalur(est_rtt, overhead, batas, margin=0.8)` yang mengembalikan `\"cloud\"` bila `est_rtt + overhead <= batas * margin` dan `\"perangkat\"` bila tidak.", ST("pilih_jalur", "est_rtt, overhead, batas, margin=0.8"), PX("""
assert pilih_jalur(40, 10, 100) == 'cloud'
assert pilih_jalur(80, 10, 100) == 'perangkat'
assert pilih_jalur(70, 10, 100) == 'cloud'
assert pilih_jalur(50, 10, 50, 1.0) == 'perangkat'
"""), "Bandingkan dengan batas dikali margin, dan batas sama masih lolos.", X(C4)),
    ],
    [
        M("Mengira semua perangkat langsung memakai model baru.", "Rencanakan agar beberapa versi hidup bersamaan dan ukur kecepatan penyebaran."),
        M("Memantau model perangkat dari sampel telemetri yang terlalu kecil.", "Tentukan jumlah sampel berlabel dari perubahan metrik yang ingin dideteksi."),
        M("Menetapkan jalur cloud atau perangkat sekali untuk semua kondisi jaringan.", "Pilih jalur per permintaan dari perkiraan waktu jaringan dan ukur permintaan yang terlambat."),
    ],
    [
        Q("Berapa porsi perangkat pada versi baru setelah tujuh hari dengan p nol koma dua lima pada simulasi?", ["Sekitar nol koma tujuh tujuh sembilan", "Sekitar nol koma dua", "Sekitar satu", "Sekitar nol"], 0, "Porsi itu menempel di sekitar nol koma sembilan karena sepuluh persen perangkat tidak aktif.", hint="Kolom hari tujuh."),
        Q("Mengapa mengelompokkan permintaan menghemat energi radio pada asumsi contoh?", ["Biaya membangunkan radio dibagi ke banyak permintaan", "Bit menjadi lebih sedikit", "Model lebih kecil", "Baterai lebih besar"], 0, "Dari sekitar nol koma tiga nol dua ke nol koma nol tiga dua joule per permintaan pada muatan seribu byte.", hint="Bangun radio."),
        Q("Berapa kira kira deviasi baku taksiran AUC dari seratus butir berlabel?", ["Sekitar nol koma nol empat tujuh", "Sekitar nol koma nol nol empat", "Nol", "Sekitar nol koma lima"], 0, "Dengan sepuluh ribu butir sekitar nol koma nol nol empat.", hint="Baris porsi nol koma nol nol satu."),
        Q("Mengapa selalu cloud kalah dari selalu perangkat pada simulasi pemilihan jalur?", ["Jaringan buruk membuat banyak permintaan melewati batas dan diberi kualitas rendah", "Cloud tidak akurat", "Perangkat lebih besar", "Batas waktu nol"], 0, "Selalu cloud tepat waktu pada sekitar tujuh puluh satu persen permintaan.", hint="Lihat porsi tepat waktu."),
        Q("Apa yang tidak boleh dilupakan saat versi lama masih beredar?", ["Versi lama harus tetap kompatibel dengan server", "Menghapus titik akhir lama segera", "Mengabaikan versi lama", "Mengubah format tanpa kompatibilitas"], 0, "Pada p nol koma nol lima baru tujuh puluh persen perangkat pada versi baru setelah sebulan.", hint="Penyebaran lambat."),
    ],
    [
        "Penyebaran versi lambat, jadi beberapa versi hidup bersamaan dan harus kompatibel.",
        "Energi radio sebagian besar adalah biaya bangun, dan pengelompokan menurunkannya.",
        "Sampel telemetri kecil memberi taksiran metrik yang sangat berderau.",
        "Kebijakan jalur adaptif menaikkan kualitas dan jumlah permintaan tepat waktu bila jaringan berubah.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 6"}]
write_module("H6", 3, "Edge vs cloud", 105, [
    "Membandingkan edge dan cloud dari latensi, biaya, ketersediaan, dan anggaran ukuran model",
    "Merancang kombinasi kaskade, komputasi terbagi, derau privasi, dan pembelajaran federasi serta mengukur batasnya",
    "Mengoperasikan model di perangkat: penyebaran versi, energi, pemantauan dari sampel, dan pemilihan jalur adaptif"
], [l1, l2, l3], video, REF)
