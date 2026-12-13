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

X1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(1)\nn = 20000\numur_benar = r.integers(18, 70, n)\nisi = r.random(n) < 0.82\nsalah_ketik = r.random(n) < 0.06\nasal = r.random(n) < 0.04\numur_form = np.where(salah_ketik, umur_benar * 10, umur_benar).astype(float)\numur_form = np.where(asal, r.integers(0, 200, n), umur_form)\numur_form = np.where(isi, umur_form, np.nan)\nprint("data isian formulir, dua puluh ribu pengguna")\nprint("porsi kosong", round(float(np.isnan(umur_form).mean()), 3))\nada = ~np.isnan(umur_form)\ntidak_sah = (umur_form < 13) | (umur_form > 100)\nprint("porsi tidak masuk akal di antara yang terisi", round(float(tidak_sah[ada].mean()), 3))\nprint("rata rata umur sebenarnya", round(float(umur_benar.mean()), 2), "rata rata dari formulir tanpa pembersihan", round(float(np.nanmean(umur_form)), 2), "setelah membuang yang tidak masuk akal", round(float(umur_form[ada & ~tidak_sah].mean()), 2))\n'
X2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(3)\ndef buat(n, benih):\n    r = np.random.default_rng(benih)\n    X = r.normal(0, 1, (n, 3))\n    y = (r.random(n) < sig(-1.0 + 1.2 * X[:, 0] + 0.8 * X[:, 1])).astype(int)\n    return X, y\nXp, yp = buat(60000, 1)\nsetuju = r.random(len(yp)) < sig(-0.5 + 1.5 * Xp[:, 0])\nprint("porsi pengguna yang setuju membagikan data", round(float(setuju.mean()), 3))\nprint("porsi positif populasi", round(float(yp.mean()), 3), "di antara yang setuju", round(float(yp[setuju].mean()), 3))\nXu, yu = buat(20000, 2)\nm_acak = LogisticRegression(max_iter=1000).fit(Xp[:6000], yp[:6000])\nidx = np.where(setuju)[0][:6000]\nm_pilih = LogisticRegression(max_iter=1000).fit(Xp[idx], yp[idx])\nfor nama, m in (("dilatih pada sampel acak", m_acak), ("dilatih pada yang setuju", m_pilih)):\n    p = m.predict_proba(Xu)[:, 1]\n    print(nama, "AUC pada populasi", round(float(roc_auc_score(yu, p)), 4), "rata rata peluang", round(float(p.mean()), 3), "porsi positif sebenarnya", round(float(yu.mean()), 3))\nsetuju2 = r.random(len(yp)) < sig(-1.0 + 2.0 * yp)\nprint("pemilihan bergantung langsung pada hasil: porsi positif di antara yang terpilih", round(float(yp[setuju2].mean()), 3))\nidx2 = np.where(setuju2)[0][:6000]\nm2 = LogisticRegression(max_iter=1000).fit(Xp[idx2], yp[idx2])\np2 = m2.predict_proba(Xu)[:, 1]\nprint("dilatih pada yang terpilih menurut hasil: AUC", round(float(roc_auc_score(yu, p2)), 4), "rata rata peluang", round(float(p2.mean()), 3), "porsi positif sebenarnya", round(float(yu.mean()), 3))\n'
X3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(5)\nN = 2000000\nlaju = 0.002\nbenar = laju\nprint("dua juta peristiwa dengan tingkat peristiwa langka", laju)\nfor q in (0.1, 0.01, 0.001):\n    n = int(N * q)\n    hasil = []\n    kosong = 0\n    for _ in range(200):\n        x = r.binomial(n, laju)\n        hasil.append(x / n)\n        kosong += x == 0\n    hasil = np.array(hasil)\n    print("sampel", q, "jumlah baris", n, "rata rata peristiwa positif", round(float(laju * n), 1), "simpangan baku taksiran", round(float(hasil.std()), 5), "porsi sampel tanpa positif", round(kosong / 200, 3))\n'
X4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(7)\nn = 30000\nX = r.normal(0, 1, (n, 2))\npihak3 = r.normal(0, 1, n)\ny = (r.random(n) < sig(-1.0 + 1.0 * X[:, 0] + 0.6 * X[:, 1] + 1.0 * pihak3)).astype(int)\ncocok = r.random(n) < sig(0.2 + 1.2 * X[:, 0] - 1.0 * pihak3)\nprint("porsi baris yang cocok dengan penyedia pihak ketiga", round(float(cocok.mean()), 3))\nprint("rata rata fitur pihak ketiga: semua", round(float(pihak3.mean()), 3), "hanya yang cocok", round(float(pihak3[cocok].mean()), 3))\nprint("porsi positif: semua", round(float(y.mean()), 3), "hanya yang cocok", round(float(y[cocok].mean()), 3))\ntr = np.arange(n) < 15000\nte = ~tr\nF = np.column_stack([X, np.where(cocok, pihak3, 0.0), cocok.astype(float)])\nm = LogisticRegression(max_iter=1000).fit(F[tr], y[tr])\nprint("AUC pada baris cocok", round(float(roc_auc_score(y[te & cocok], m.predict_proba(F[te & cocok])[:, 1])), 4), "pada baris tidak cocok", round(float(roc_auc_score(y[te & ~cocok], m.predict_proba(F[te & ~cocok])[:, 1])), 4))\nm0 = LogisticRegression(max_iter=1000).fit(X[tr], y[tr])\nprint("AUC tanpa fitur pihak ketiga pada baris cocok", round(float(roc_auc_score(y[te & cocok], m0.predict_proba(X[te & cocok])[:, 1])), 4), "pada baris tidak cocok", round(float(roc_auc_score(y[te & ~cocok], m0.predict_proba(X[te & ~cocok])[:, 1])), 4))\n'
Y1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(9)\nn = 50000\nx = r.normal(50, 10, n)\nz = r.normal(0, 1, n)\ny = x + 5 * z + r.normal(0, 5, n)\nprint("rata rata sebenarnya y", round(float(y.mean()), 2))\nskema = {\n    "hilang acak": r.random(n) < 0.3,\n    "hilang bergantung x": r.random(n) < sig((x - 50) / 5),\n    "hilang bergantung y sendiri": r.random(n) < sig((y - y.mean()) / 4),\n}\nfor nama, h in skema.items():\n    ada = ~h\n    print(nama, "porsi hilang", round(float(h.mean()), 3), "rata rata dari yang ada", round(float(y[ada].mean()), 2), "imputasi rata rata", round(float(np.where(ada, y, y[ada].mean()).mean()), 2))\n'
Y2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(11)\nn = 100000\nid_unik = np.arange(n)\nklik = r.random(n) < 0.05\ndup = r.random(n) < 0.08\nulang = r.integers(2, 4, n)\nids = np.concatenate([id_unik, np.repeat(id_unik[dup], ulang[dup] - 1)])\nk = np.concatenate([klik, np.repeat(klik[dup], ulang[dup] - 1)])\nprint("peristiwa unik", n, "baris di log", len(ids), "porsi baris duplikat", round(float(1 - n / len(ids)), 3))\nprint("tingkat klik sebenarnya", round(float(klik.mean()), 4), "dari log mentah", round(float(k.mean()), 4))\n_, pertama = np.unique(ids, return_index=True)\nprint("tingkat klik setelah deduplikasi", round(float(k[pertama].mean()), 4))\ndup_klik = klik & dup\nprint("duplikasi dipicu klik: porsi duplikat pada klik 0.4 dan pada bukan klik 0.05")\ndupk = np.where(klik, r.random(n) < 0.4, r.random(n) < 0.05)\nids2 = np.concatenate([id_unik, np.repeat(id_unik[dupk], 1)])\nk2 = np.concatenate([klik, np.repeat(klik[dupk], 1)])\nprint("tingkat klik dari log mentah", round(float(k2.mean()), 4), "sebenarnya", round(float(klik.mean()), 4))\n'
Y3 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(13)\nn = 200000\nkualitas = r.normal(0, 1, n)\nposisi = r.integers(1, 6, n)\nprop = {1: 0.5, 2: 0.3, 3: 0.2, 4: 0.12, 5: 0.08}\nlihat = r.random(n) < np.array([prop[p] for p in posisi])\ntarik = sig(-2.0 + 0.8 * kualitas)\nklik = lihat & (r.random(n) < tarik)\nprint("klik bergantung pada posisi, dan pada kualitas hanya bila dilihat")\nfor p in range(1, 6):\n    m = posisi == p\n    print("posisi", p, "rata rata kualitas", round(float(kualitas[m].mean()), 3), "tingkat klik", round(float(klik[m].mean()), 4))\ntinggi = kualitas > 1.0\nrendah = kualitas < -1.0\nprint("percobaan: butir berkualitas tinggi ditaruh di posisi lima dan rendah di posisi satu")\nposx = np.where(tinggi, 5, np.where(rendah, 1, 3))\nlihatx = r.random(n) < np.array([prop[p] for p in posx])\nklikx = lihatx & (r.random(n) < tarik)\nprint("tingkat klik butir tinggi", round(float(klikx[tinggi].mean()), 4), "butir rendah", round(float(klikx[rendah].mean()), 4))\nw = 1 / np.array([prop[p] for p in posx])\nprint("setelah koreksi bobot invers peluang dilihat: tinggi", round(float((klikx * w)[tinggi].mean()), 4), "rendah", round(float((klikx * w)[rendah].mean()), 4))\nprint("klik sebenarnya bila dilihat tinggi", round(float(tarik[tinggi].mean()), 4), "rendah", round(float(tarik[rendah].mean()), 4))\n'
Y4 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(15)\nhari = 60\ndata = []\nfor d in range(hari):\n    n = 500\n    durasi = r.lognormal(1.6, 0.6, n)\n    if d >= 40:\n        durasi = durasi * 1000\n    data.append(durasi)\nmed = np.array([np.median(x) for x in data])\nprint("median durasi harian, hari nol sampai tiga puluh sembilan dan empat puluh sampai lima puluh sembilan")\nprint("median rata rata sebelum", round(float(med[:40].mean()), 2), "sesudah", round(float(med[40:].mean()), 1))\nsah = lambda x: (x > 0) & (x < 3600)\nprint("porsi baris di luar rentang nol sampai tiga ribu enam ratus detik sebelum perubahan", round(float(np.mean([1 - sah(x).mean() for x in data[:40]])), 4), "sesudah", round(float(np.mean([1 - sah(x).mean() for x in data[40:]])), 4))\ndasar = med[:30].mean()\nalarm = [d for d in range(hari) if med[d] / dasar > 5 or med[d] / dasar < 0.2]\nprint("hari pertama alarm rasio median", alarm[0] if alarm else None, "jumlah hari alarm", len(alarm))\nrata_hasil = np.array([x.mean() for x in data])\nprint("rata rata durasi sesudah dibanding sebelum", round(float(rata_hasil[40:].mean() / rata_hasil[:40].mean()), 1), "kali")\n'
Z1 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(17)\nn = 20000\nkodepos = r.integers(0, 300, n)\nlahir = r.integers(1950, 2006, n)\nkelamin = r.integers(0, 2, n)\ndef unik(*kolom):\n    kunci = list(zip(*kolom))\n    from collections import Counter\n    c = Counter(kunci)\n    return sum(1 for k in kunci if c[k] == 1) / len(kunci)\nprint("dua puluh ribu catatan, tiga atribut semi pengenal")\nprint("porsi catatan unik pada kode pos, tahun lahir, kelamin", round(unik(kodepos, lahir, kelamin), 3))\nprint("tanpa kelamin", round(unik(kodepos, lahir), 3))\nprint("tahun lahir dikelompokkan lima tahunan", round(unik(kodepos, lahir // 5, kelamin), 3))\nprint("tahun lahir sepuluh tahunan dan kode pos tiga puluhan", round(unik(kodepos // 10, lahir // 10, kelamin), 3))\nprint("hanya kelompok sepuluh tahunan dan kelamin", round(unik(lahir // 10, kelamin), 3))\n'
Z2 = '\nimport math\nimport numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\n\ndef sig(a):\n    return 1 / (1 + np.exp(-a))\n\nr = np.random.default_rng(19)\nn = 20000\nbobot = 1 / np.arange(1, 121)\nbobot = bobot / bobot.sum()\nkota = r.choice(120, n, p=bobot)\nhit = np.bincount(kota, minlength=120)\nprint("jumlah kota", 120, "jumlah catatan", n)\nfor k in (5, 20, 50, 100):\n    lolos = hit >= k\n    cakupan = hit[lolos].sum() / n\n    print("ambang minimum kelompok", k, "kota yang dilaporkan", int(lolos.sum()), "porsi catatan tercakup", round(float(cakupan), 3))\n'
Z3 = '\nSUMBER = {\n    "isian pengguna": {"cakupan": 0.9, "kesegaran": 0.9, "kualitas": 0.5, "biaya_rendah": 0.9, "legal": 0.8},\n    "log sistem": {"cakupan": 1.0, "kesegaran": 1.0, "kualitas": 0.8, "biaya_rendah": 0.8, "legal": 0.8},\n    "pihak ketiga": {"cakupan": 0.6, "kesegaran": 0.5, "kualitas": 0.7, "biaya_rendah": 0.3, "legal": 0.6},\n    "basis data internal": {"cakupan": 0.7, "kesegaran": 0.6, "kualitas": 0.9, "biaya_rendah": 0.9, "legal": 0.9},\n}\nBOBOT = {"cakupan": 3, "kesegaran": 2, "kualitas": 3, "biaya_rendah": 1, "legal": 3}\ndef skor(s):\n    return sum(BOBOT[k] * s[k] for k in BOBOT) / sum(BOBOT.values())\nfor nama in sorted(SUMBER, key=lambda n: -skor(SUMBER[n])):\n    print(nama, "skor", round(skor(SUMBER[nama]), 3))\nSYARAT = {"legal": 0.7}\nlolos = [n for n in SUMBER if all(SUMBER[n][k] >= v for k, v in SYARAT.items())]\nprint("lolos syarat legal minimal nol koma tujuh", sorted(lolos))\nprint("terbaik setelah syarat", max(lolos, key=lambda n: skor(SUMBER[n])))\n'
Z4 = '\nBATCH = [\n    {"id": 1, "umur": 25, "tarif": 12000.0, "kota": "A"},\n    {"id": 2, "umur": 240, "tarif": 15000.0, "kota": "A"},\n    {"id": 3, "umur": None, "tarif": 9000.0, "kota": "B"},\n    {"id": 4, "umur": 31, "tarif": -500.0, "kota": "B"},\n    {"id": 5, "umur": 44, "tarif": 20000.0, "kota": None},\n    {"id": 5, "umur": 44, "tarif": 20000.0, "kota": "C"},\n]\nATURAN = {"umur": (13, 100), "tarif": (0, 100000)}\ndef validasi(batch, aturan):\n    hasil = {k: 0 for k in aturan}\n    for r in batch:\n        for k, (lo, hi) in aturan.items():\n            v = r.get(k)\n            if v is None or v < lo or v > hi:\n                hasil[k] += 1\n    return hasil\nprint("jumlah baris", len(BATCH))\nv = validasi(BATCH, ATURAN)\nprint("pelanggaran per kolom", v)\nids = [r["id"] for r in BATCH]\nprint("id duplikat", len(ids) - len(set(ids)))\nprint("baris dengan kota kosong", sum(1 for r in BATCH if r["kota"] is None))\ngagal = sum(1 for r in BATCH if any(r.get(k) is None or r[k] < lo or r[k] > hi for k, (lo, hi) in ATURAN.items()))\nprint("baris yang lolos semua aturan", len(BATCH) - gagal, "dari", len(BATCH))\n'

A1 = """
def porsi_hilang(rows, kolom):
    if not rows:
        return None
    return round(sum(1 for r in rows if r.get(kolom) is None) / len(rows), 3)
"""
A2 = """
def porsi_tidak_sah(nilai, minv, maxv):
    ada = [v for v in nilai if v is not None]
    if not ada:
        return None
    return round(sum(1 for v in ada if v < minv or v > maxv) / len(ada), 3)
"""
A3 = """
def taksiran_tingkat(x, n):
    import math
    if n <= 0:
        return None
    p = x / n
    se = math.sqrt(p * (1 - p) / n)
    return (round(p, 4), round(max(0.0, p - 1.96 * se), 4), round(min(1.0, p + 1.96 * se), 4))
"""
A4 = """
def tingkat_cocok(kiri, kanan):
    if not kiri:
        return None
    s = set(kanan)
    return round(sum(1 for k in kiri if k in s) / len(kiri), 3)
"""
B1 = """
def rata_rata_ada(nilai):
    ada = [v for v in nilai if v is not None]
    if not ada:
        return None
    return round(sum(ada) / len(ada), 3)
"""
B2 = """
def hapus_duplikat(events):
    terlihat = set()
    hasil = []
    for e in events:
        if e["id"] not in terlihat:
            terlihat.add(e["id"])
            hasil.append(e)
    return hasil
"""
B3 = """
def ctr_koreksi(klik, posisi, prop):
    if not klik:
        return None
    return round(sum(k / prop[p] for k, p in zip(klik, posisi)) / len(klik), 3)
"""
B4 = """
def deteksi_pergeseran(a, b, faktor=5):
    import statistics
    if not a or not b:
        return None
    ma, mb = statistics.median(a), statistics.median(b)
    if ma == 0 or mb == 0:
        return None
    rasio = mb / ma
    return rasio >= faktor or rasio <= 1 / faktor
"""
C1 = """
def porsi_unik(records, kunci):
    if not records:
        return None
    from collections import Counter
    k = [tuple(r[c] for c in kunci) for r in records]
    c = Counter(k)
    return round(sum(1 for x in k if c[x] == 1) / len(k), 3)
"""
C2 = """
def tekan_kecil(hitungan, k):
    return {g: n for g, n in hitungan.items() if n >= k}
"""
C3 = """
def pilih_sumber(sumber, bobot):
    total = sum(bobot.values())
    if not sumber or total == 0:
        return None
    def skor(n):
        return sum(bobot[c] * sumber[n].get(c, 0) for c in bobot) / total
    return sorted(sumber, key=lambda n: (-round(skor(n), 9), n))[0]
"""
C4 = """
def validasi_batch(records, aturan):
    hasil = {k: 0 for k in aturan}
    for r in records:
        for k, (lo, hi) in aturan.items():
            v = r.get(k)
            if v is None or v < lo or v > hi:
                hasil[k] += 1
    return hasil
"""

l1 = lesson(
    "H2-01-1",
    "Jenis sumber data dan sifat masing masing",
    35,
    [
        "Membedakan data isian pengguna, log sistem, basis data internal, dan data pihak ketiga",
        "Mengukur seberapa jauh isian pengguna yang tidak dibersihkan menyesatkan sebuah rata rata",
        "Membedakan pemilihan berdasarkan fitur dari pemilihan berdasarkan hasil pada data yang hanya dibagikan sebagian pengguna",
        "Menghitung ukuran sampel log untuk peristiwa langka dan akibat kecocokan sebagian pada data pihak ketiga"
    ],
    [
        tb("Dari mana data datang", "Sistem machine learning hanya sebaik data yang masuk ke dalamnya, dan data datang dari beberapa sumber dengan sifat berbeda. Isian pengguna ditulis manusia lewat formulir. Log sistem dicatat otomatis oleh aplikasi dan peladen. Basis data internal menyimpan catatan bisnis seperti transaksi dan pelanggan. Data pihak ketiga dibeli atau dipinjam dari penyedia luar. Memahami sifat tiap sumber menentukan cara membersihkan, memadukan, dan memercayainya."),
        tb("Isian pengguna", "Isian pengguna kaya makna tetapi rapuh. Orang melewatkan kolom, salah ketik, atau mengisi seenaknya karena kolom itu wajib. Karena sumbernya manusia, validasi di antarmuka dan pemeriksaan di penyimpanan sama sama diperlukan. Pelajaran ini mulai dari simulasi isian umur yang berisi ketiga masalah itu."),
        CC(X1, "Kode mensimulasikan dua puluh ribu pengguna yang mengisi umur di formulir. Delapan belas persen kolom kosong, enam persen salah ketik dengan tambahan nol di belakang, dan empat persen diisi angka sembarang antara nol dan seratus sembilan puluh sembilan. Kode membandingkan rata rata umur sebenarnya dengan rata rata dari formulir sebelum dan sesudah membuang nilai yang tidak masuk akal.", "isian_pengguna.py"),
        tb("Membaca isian umur", "Porsi kolom kosong adalah nol koma satu tujuh delapan, dan di antara yang terisi nol koma nol delapan dua tidak masuk akal. Rata rata umur sebenarnya sekitar empat puluh tiga koma lima lima, sedangkan rata rata dari formulir tanpa pembersihan sekitar enam puluh delapan koma delapan delapan. Setelah membuang nilai di luar tiga belas sampai seratus tahun, rata rata kembali sekitar empat puluh tiga koma delapan satu."),
        tb("Apa yang diajarkan", "Hanya sedikit salah ketik sudah menggeser rata rata sangat jauh, karena kesalahan berupa kelipatan sepuluh sangat besar. Aturan rentang sederhana membuang hampir seluruh kerusakan itu. Pelajarannya praktis: sebelum rata rata atau fitur dihitung dari isian pengguna, pasang aturan rentang dan hitung berapa baris yang dibuang, lalu laporkan angka itu."),
        tb("Isian yang dibagikan sebagian", "Tidak semua pengguna mau membagikan data. Bila yang membagikan berbeda dari yang tidak, data yang terkumpul menjadi sampel bias. Akibatnya bergantung pada apa yang menentukan pembagian: fitur yang kita amati atau hasil yang ingin kita prediksi."),
        CC(X2, "Kode membuat enam puluh ribu pengguna dengan tiga fitur dan hasil biner. Pertama, pembagian data bergantung pada fitur pertama. Kedua, pembagian bergantung langsung pada hasil. Untuk tiap kasus, kode melatih regresi logistik pada enam ribu pengguna terpilih dan membandingkannya dengan model yang dilatih pada sampel acak, lalu menilai pada populasi baru.", "pemilihan_bias.py"),
        tb("Membaca pemilihan", "Sebanyak nol koma empat satu dua pengguna setuju, dan porsi positif di antara mereka nol koma empat empat lima, jauh di atas populasi nol koma tiga dua enam. Namun model yang dilatih pada yang setuju mencapai AUC nol koma delapan nol lima lima pada populasi, sama dengan nol koma delapan nol lima dua dari sampel acak, dan rata rata peluangnya nol koma tiga satu enam dibanding hasil sebenarnya nol koma tiga dua empat. Ketika pemilihan bergantung langsung pada hasil, porsi positif terpilih nol koma lima enam delapan. AUC tetap nol koma delapan nol lima empat, tetapi rata rata peluang naik ke nol koma empat sembilan satu sementara hasil sebenarnya nol koma tiga dua empat."),
        tb("Dua jenis pemilihan", "Pemilihan yang hanya bergantung pada fitur yang kita amati hampir tidak merusak model: hubungan fitur dengan hasil tetap sama di dalam subpopulasi, dan urutannya tetap baik. Pemilihan yang bergantung pada hasil merusak kalibrasi: urutan masih baik, tetapi peluang menjadi terlalu tinggi, sehingga keputusan berbasis ambang meleset. Bacaan ini hanya berlaku untuk simulasi dan model sederhana; pada data nyata, sulit memastikan apa yang menentukan pembagian."),
        tb("Log sistem", "Log dicatat otomatis sehingga lengkap dan murah, tetapi berukuran besar dan sering diambil sampelnya sebelum disimpan. Untuk peristiwa langka, sampel yang terlalu kecil membuat taksiran sangat bising bahkan bisa tanpa satu pun contoh positif."),
        CC(X3, "Kode mengasumsikan dua juta peristiwa dengan tingkat peristiwa langka nol koma nol nol dua. Untuk tiga laju pengambilan sampel, kode mengulang dua ratus kali pengambilan dan mencetak jumlah baris, rata rata jumlah positif, simpangan baku taksiran tingkat, dan porsi sampel yang tidak mengandung satu pun positif.", "sampel_log.py"),
        tb("Membaca sampel log", "Sampel sepuluh persen berisi dua ratus ribu baris dan rata rata empat ratus positif, simpangan baku taksiran nol koma nol nol nol satu. Sampel satu persen berisi dua puluh ribu baris dan empat puluh positif, simpangan baku nol koma nol nol nol tiga empat. Sampel satu per seribu hanya berisi dua ribu baris dan empat positif, simpangan baku nol koma nol nol satu nol enam, dan nol koma nol tiga lima sampel tidak mengandung satu positif pun."),
        tb("Menyesuaikan sampel", "Simpangan baku nol koma nol nol satu nol enam terhadap tingkat sebenarnya nol koma nol nol dua berarti galat relatif sekitar separuh, sehingga sampel satu per seribu tidak layak untuk peristiwa langka ini. Untuk peristiwa langka, ambil sampel berdasarkan kelas, simpan semua positif dan sebagian negatif, lalu catat bobot pengambilannya supaya taksiran tetap dapat dikoreksi."),
        tb("Data pihak ketiga", "Data pihak ketiga menawarkan fitur yang tidak dimiliki sendiri, tetapi sering hanya cocok dengan sebagian pengguna, dan yang cocok bisa berbeda dari yang tidak. Kecocokan juga bergantung pada kunci penghubung seperti surel atau nomor telepon."),
        CC(X4, "Kode mensimulasikan tiga puluh ribu pengguna dengan dua fitur sendiri dan satu fitur pihak ketiga. Kecocokan dengan penyedia lebih mungkin pada pengguna dengan fitur pertama tinggi dan fitur pihak ketiga rendah. Kode melatih model dengan dan tanpa fitur pihak ketiga, lalu menghitung AUC pada baris cocok dan tidak cocok.", "pihak_ketiga.py"),
        tb("Membaca kecocokan", "Hanya nol koma lima tiga empat baris yang cocok. Rata rata fitur pihak ketiga pada semua baris sekitar nol, tetapi pada baris yang cocok sekitar minus nol koma tiga dua tujuh, jadi yang cocok tidak mewakili semua. Dengan fitur pihak ketiga, AUC pada baris cocok nol koma delapan satu delapan tiga dan pada yang tidak cocok nol koma tujuh lima tiga empat. Tanpa fitur itu, keduanya sekitar nol koma tujuh lima empat lima dan nol koma tujuh lima dua sembilan."),
        tb("Akibat bagi keputusan", "Fitur pihak ketiga hanya menambah kinerja pada baris yang cocok, sekitar enam poin AUC, dan tidak pada yang lain. Nilai penuh sumber itu karenanya bergantung pada porsi kecocokan, dan memakai rata rata fitur dari baris cocok sebagai wakil semua akan menyesatkan. Hitung kecocokan, bandingkan yang cocok dengan yang tidak, dan uji kinerja pada keduanya sebelum membayar sumber itu."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan mekanisme pemilihan yang saya pilih, sedangkan pada data nyata mekanisme itu tidak diketahui. Hasil bahwa pemilihan berdasarkan fitur tidak merusak hanya berlaku untuk model sederhana pada hubungan yang sama di semua subpopulasi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menghitung rata rata dari isian yang belum dibersihkan; menganggap data yang terkumpul mewakili semua pengguna; mengambil sampel log tanpa memeriksa berapa positif yang tersisa; dan menilai sumber pihak ketiga dari baris yang cocok saja."),
        tb("Ringkasan pelajaran", "Tiap sumber punya sifat sendiri. Isian pengguna perlu aturan rentang, pembagian data sebagian perlu diperiksa apakah bergantung pada hasil, sampel log untuk peristiwa langka harus cukup besar, dan sumber pihak ketiga hanya bernilai pada baris yang cocok."),
        E("H2-01-1-ex1", "mudah", "Tulis fungsi `porsi_hilang(rows, kolom)` untuk daftar kamus yang mengembalikan porsi baris yang nilai `kolom`-nya `None` atau tidak ada, dibulatkan tiga desimal, atau `None` bila daftar kosong.", ST("porsi_hilang", "rows, kolom"), PX("""
assert porsi_hilang([{"a": 1}, {"a": None}, {}], "a") == 0.667
assert porsi_hilang([], "a") is None
assert porsi_hilang([{"a": 1}], "a") == 0.0
assert porsi_hilang([{"b": 1}], "a") == 1.0
"""), "Pakai get supaya kolom yang tidak ada dihitung hilang.", X(A1)),
        E("H2-01-1-ex2", "mudah", "Tulis fungsi `porsi_tidak_sah(nilai, minv, maxv)` yang mengabaikan `None` dan mengembalikan porsi nilai di luar rentang `minv` sampai `maxv` dibulatkan tiga desimal, atau `None` bila tidak ada nilai.", ST("porsi_tidak_sah", "nilai, minv, maxv"), PX("""
assert porsi_tidak_sah([1, 5, 200, None], 0, 100) == 0.333
assert porsi_tidak_sah([None], 0, 1) is None
assert porsi_tidak_sah([], 0, 1) is None
assert porsi_tidak_sah([0, 100], 0, 100) == 0.0
"""), "Buang None lebih dulu lalu hitung yang di luar rentang.", X(A2)),
        E("H2-01-1-ex3", "sedang", "Tulis fungsi `taksiran_tingkat(x, n)` yang mengembalikan tupel `(p, bawah, atas)` dengan `p = x / n`, galat baku `sqrt(p * (1 - p) / n)`, batas bawah `max(0, p - 1.96 * se)` dan batas atas `min(1, p + 1.96 * se)`, semuanya dibulatkan empat desimal. Kembalikan `None` bila `n` nol atau kurang.", ST("taksiran_tingkat", "x, n"), PX("""
assert taksiran_tingkat(50, 1000) == (0.05, 0.0365, 0.0635)
assert taksiran_tingkat(0, 100) == (0.0, 0.0, 0.0)
assert taksiran_tingkat(5, 0) is None
assert taksiran_tingkat(100, 100) == (1.0, 1.0, 1.0)
"""), "Hitung galat baku lalu potong batas ke nol dan satu.", X(A3)),
        E("H2-01-1-ex4", "menantang", "Tulis fungsi `tingkat_cocok(kiri, kanan)` yang mengembalikan porsi elemen `kiri` yang ada di `kanan`, dibulatkan tiga desimal, atau `None` bila `kiri` kosong. Elemen berulang di `kiri` dihitung tiap kali.", ST("tingkat_cocok", "kiri, kanan"), PX("""
assert tingkat_cocok([1, 2, 3, 4], [2, 4, 9]) == 0.5
assert tingkat_cocok([], [1]) is None
assert tingkat_cocok([1], []) == 0.0
assert tingkat_cocok([1, 1], [1]) == 1.0
"""), "Ubah kanan menjadi himpunan agar pencarian cepat.", X(A4)),
    ],
    [
        M("Menghitung rata rata dari isian pengguna tanpa aturan rentang.", "Pasang aturan rentang dan laporkan jumlah baris yang dibuang."),
        M("Menganggap data yang dibagikan sebagian pengguna mewakili semua.", "Bandingkan porsi hasil dan fitur antara yang membagikan dan populasi."),
        M("Menilai sumber pihak ketiga hanya dari baris yang cocok.", "Hitung kecocokan dan uji kinerja pada baris cocok dan tidak cocok."),
    ],
    [
        Q("Apa penyebab rata rata umur formulir jauh dari sebenarnya?", ["Salah ketik kelipatan sepuluh dan angka sembarang", "Terlalu banyak data", "Terlalu sedikit kolom", "Model rusak"], 0, "Rata rata mentah sekitar enam puluh delapan koma delapan delapan lawan sekitar empat puluh tiga koma lima lima.", hint="Nilai besar."),
        Q("Apa yang rusak ketika pembagian data bergantung langsung pada hasil?", ["Kalibrasi peluang, walau urutan tetap baik", "AUC jatuh ke nol koma lima", "Jumlah fitur", "Waktu pelatihan"], 0, "Rata rata peluang naik ke sekitar nol koma empat sembilan satu, AUC tetap sekitar nol koma delapan nol lima empat.", hint="Peluang."),
        Q("Mengapa sampel satu per seribu tidak layak untuk peristiwa langka pada contoh?", ["Galat relatifnya sekitar separuh dan sebagian sampel tanpa positif", "Terlalu mahal", "Terlalu cepat", "Data hilang"], 0, "Simpangan baku sekitar nol koma nol nol satu nol enam terhadap tingkat nol koma nol nol dua.", hint="Empat positif."),
        Q("Apa yang ditunjukkan rata rata fitur pihak ketiga pada baris cocok?", ["Yang cocok tidak mewakili semua baris", "Fitur itu rusak", "Semua baris cocok", "Tidak ada arti"], 0, "Rata rata sekitar minus nol koma tiga dua tujuh pada yang cocok dan sekitar nol pada semua.", hint="Perbandingan."),
        Q("Pada baris mana fitur pihak ketiga menambah kinerja?", ["Hanya baris yang cocok", "Semua baris", "Hanya yang tidak cocok", "Tidak ada"], 0, "AUC baris cocok naik dari sekitar nol koma tujuh lima empat lima ke nol koma delapan satu delapan tiga.", hint="Cocok."),
    ],
    [
        "Isian pengguna butuh aturan rentang sebelum dipakai menghitung apa pun.",
        "Pembagian data yang bergantung pada hasil merusak kalibrasi, walau urutan tetap baik.",
        "Sampel log untuk peristiwa langka harus menyimpan cukup banyak positif.",
        "Nilai sumber pihak ketiga hanya berlaku pada baris yang cocok.",
    ],
    [],
)

l2 = lesson(
    "H2-01-2",
    "Kualitas sumber: data hilang, duplikat, bias posisi, dan perubahan skema",
    35,
    [
        "Membedakan tiga pola data hilang dan menunjukkan akibatnya pada rata rata",
        "Menunjukkan bahwa duplikat acak hanya menggelembungkan jumlah baris sedangkan duplikat yang dipicu hasil membiaskan tingkat",
        "Mengoreksi bias posisi pada klik dengan bobot invers peluang dilihat",
        "Mendeteksi perubahan satuan atau skema dari pergeseran median dan aturan rentang"
    ],
    [
        tb("Mengapa kualitas diukur", "Data dari sumber mana pun membawa cacat. Sebagian cacat acak dan jinak, sebagian sistematis dan merusak. Pelajaran ini membedakannya pada empat kasus umum: data hilang, duplikat, bias posisi pada umpan balik implisit, dan perubahan skema yang diam diam. Tiap kasus diukur dengan simulasi supaya akibatnya terlihat dalam angka."),
        tb("Tiga pola data hilang", "Data hilang bisa acak sepenuhnya, bergantung pada fitur lain yang kita amati, atau bergantung pada nilai yang hilang itu sendiri. Pola pertama jinak untuk rata rata, pola kedua membiaskan bila fitur itu berkorelasi dengan nilainya, dan pola ketiga membiaskan hampir selalu."),
        CC(Y1, "Kode membuat lima puluh ribu nilai y yang bergantung pada x. Tiga skema kehilangan diuji: hilang acak, hilang bergantung pada x, dan hilang bergantung pada nilai y sendiri. Untuk tiap skema, kode menghitung rata rata dari nilai yang ada dan rata rata setelah imputasi dengan rata rata.", "pola_hilang.py"),
        tb("Membaca pola hilang", "Rata rata sebenarnya sekitar lima puluh. Dengan hilang acak, sekitar nol koma tiga nol satu data hilang dan rata rata dari yang ada sekitar lima puluh koma nol lima, nyaris tepat. Dengan hilang bergantung pada x, separuh data hilang dan rata rata turun ke sekitar empat puluh tiga koma sembilan satu. Dengan hilang bergantung pada y sendiri, rata rata turun ke sekitar empat puluh satu koma lima delapan."),
        tb("Imputasi rata rata tidak memperbaiki", "Imputasi dengan rata rata memberi rata rata yang sama persis dengan rata rata dari yang ada, jadi tidak memperbaiki bias, hanya menutupi lubangnya. Untuk pola kedua, imputasi yang memakai x dapat membantu karena informasi kehilangan ada di x. Untuk pola ketiga, tidak ada imputasi dari data yang ada yang dapat memulihkan, karena penyebabnya adalah nilai yang tidak kita lihat."),
        tb("Duplikat", "Log sering berisi baris ganda karena pengiriman ulang jaringan atau percobaan ulang pekerjaan. Bila duplikat terjadi acak, jumlah baris menggelembung tetapi tingkat seperti tingkat klik hampir tidak berubah. Bila kemungkinan duplikat bergantung pada hasil, tingkatnya bias."),
        CC(Y2, "Kode membuat seratus ribu peristiwa klik dengan tingkat lima persen. Dalam kasus pertama, delapan persen peristiwa diduplikasi acak dua atau tiga kali. Dalam kasus kedua, peristiwa klik diduplikasi dengan peluang empat puluh persen dan peristiwa bukan klik dengan peluang lima persen. Kode menghitung tingkat klik dari log mentah dan setelah deduplikasi.", "duplikat_log.py"),
        tb("Membaca duplikat", "Pada duplikasi acak, log berisi sekitar seratus sebelas ribu tujuh ratus tujuh puluh tujuh baris untuk seratus ribu peristiwa, yaitu nol koma satu nol lima baris adalah duplikat, tetapi tingkat klik mentah nol koma nol lima nol satu hampir sama dengan nol koma nol lima sebenarnya. Pada duplikasi yang dipicu klik, tingkat dari log mentah menjadi nol koma nol enam empat sembilan, jauh di atas nol koma nol lima."),
        tb("Apa yang dilakukan", "Berikan identitas unik pada tiap peristiwa saat dibuat, dan hapus duplikat berdasarkan identitas itu sebelum menghitung apa pun. Pantau juga jumlah baris per identitas, karena lonjakan duplikat tanda adanya masalah di hulu."),
        tb("Bias posisi", "Umpan balik implisit seperti klik dipengaruhi tempat butir ditampilkan: butir di posisi atas lebih sering dilihat sehingga lebih sering diklik, terlepas dari mutunya. Melatih model pada klik mentah membuatnya belajar menyukai butir yang kebetulan ditaruh di atas."),
        CC(Y3, "Kode membuat dua ratus ribu tampilan dengan mutu butir yang tidak bergantung pada posisi, peluang dilihat yang turun menurut posisi, dan klik terjadi bila dilihat lalu tertarik. Kode mencetak tingkat klik per posisi, lalu percobaan di mana butir bermutu tinggi ditaruh di posisi lima dan butir bermutu rendah di posisi satu, dengan dan tanpa bobot invers peluang dilihat.", "bias_posisi.py"),
        tb("Membaca bias posisi", "Mutu rata rata sama di semua posisi, tetapi tingkat klik turun dari nol koma nol tujuh satu lima di posisi satu ke nol koma nol empat tiga delapan, nol koma nol dua sembilan tujuh, nol koma nol satu tujuh, dan nol koma nol satu dua tujuh di posisi lima. Pada percobaan, tingkat klik mentah butir bermutu tinggi hanya nol koma nol dua lima sembilan dan butir bermutu rendah nol koma nol dua nol delapan, nyaris sama. Dengan koreksi bobot, nilainya nol koma tiga dua empat satu dan nol koma nol empat satu enam, dekat dengan klik sebenarnya bila dilihat, yaitu nol koma tiga satu delapan tiga dan nol koma nol empat nol tiga."),
        tb("Memakai koreksi", "Koreksi bobot invers peluang dilihat memulihkan perbedaan mutu yang tersembunyi oleh posisi. Syaratnya peluang dilihat per posisi diketahui atau ditaksir, misalnya dari percobaan yang mengacak posisi, dan bobot yang sangat besar membuat taksiran bising. Pada produksi, sebagian kecil lalu lintas biasanya dipakai untuk mengacak posisi demi mengumpulkan data tak bias."),
        tb("Perubahan skema yang diam", "Perubahan paling berbahaya adalah yang tidak memunculkan galat: satuan kolom berubah dari detik ke milidetik, kategori diganti nama, atau fungsi hulu mengubah cara menghitung. Kode tetap berjalan dan angka tetap muncul, tetapi artinya sudah lain."),
        CC(Y4, "Kode mensimulasikan enam puluh hari durasi sesi dengan lima ratus sesi per hari. Mulai hari keempat puluh, satuan berubah menjadi seribu kali lebih besar. Kode mencetak median harian rata rata sebelum dan sesudah, porsi baris di luar rentang masuk akal, hari pertama alarm dari rasio median terhadap garis dasar tiga puluh hari pertama, dan rasio rata rata durasi.", "perubahan_satuan.py"),
        tb("Membaca perubahan satuan", "Median harian rata rata sekitar empat koma sembilan tujuh sebelum perubahan dan sekitar empat ribu sembilan ratus tujuh puluh dua sesudahnya. Porsi baris di luar rentang nol sampai tiga ribu enam ratus detik naik dari nol ke nol koma tujuh nol nol satu. Alarm rasio median menyala pada hari keempat puluh, tepat pada hari perubahan, dan rata rata durasi sesudahnya sekitar seribu tujuh kali lebih besar."),
        tb("Dua pemeriksaan murah", "Dua pemeriksaan sederhana menangkap perubahan ini pada hari pertama: aturan rentang pada tiap kolom penting, dan pemantauan median atau rata rata harian dengan batas rasio terhadap garis dasar. Keduanya murah, tidak butuh model, dan sebaiknya dijalankan sebelum data masuk ke pelatihan."),
        tb("Menanggapi alarm", "Alarm perlu pemilik dan prosedur: siapa yang diberi tahu, apakah pelatihan dan penyajian ditahan, dan bagaimana data yang sudah rusak dilabeli ulang atau dibuang. Tanpa prosedur, alarm hanya menambah kebisingan, dan data rusak tetap masuk ke model."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan mekanisme yang saya pilih, tiga pola hilang dan dua pola duplikat hanyalah contoh, dan koreksi posisi memakai peluang dilihat yang diketahui, padahal pada data nyata peluang itu harus ditaksir."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: mengimputasi rata rata dan menganggap bias hilang; membiarkan duplikat karena tingkatnya tampak sama; melatih pada klik mentah tanpa koreksi posisi; dan tidak memantau perubahan satuan atau skema."),
        tb("Ringkasan pelajaran", "Pola hilang menentukan apakah rata rata bias, duplikat acak menggelembungkan jumlah baris sedangkan duplikat berpola membiaskan tingkat, bias posisi dikoreksi dengan bobot invers, dan perubahan skema ditangkap dengan aturan rentang dan pemantauan median."),
        E("H2-01-2-ex1", "mudah", "Tulis fungsi `rata_rata_ada(nilai)` yang mengabaikan `None` dan mengembalikan rata rata nilai sisanya dibulatkan tiga desimal, atau `None` bila tidak ada nilai.", ST("rata_rata_ada", "nilai"), PX("""
assert rata_rata_ada([1, None, 3]) == 2.0
assert rata_rata_ada([None]) is None
assert rata_rata_ada([]) is None
assert rata_rata_ada([2.5]) == 2.5
"""), "Saring None lebih dulu.", X(B1)),
        E("H2-01-2-ex2", "mudah", "Tulis fungsi `hapus_duplikat(events)` untuk daftar kamus yang punya kunci `id`. Pertahankan hanya kemunculan pertama tiap `id` dengan urutan asli.", ST("hapus_duplikat", "events"), PX("""
assert [e["id"] for e in hapus_duplikat([{"id": 1, "v": "a"}, {"id": 2}, {"id": 1, "v": "b"}])] == [1, 2]
assert hapus_duplikat([]) == []
assert hapus_duplikat([{"id": 1, "v": "a"}, {"id": 1, "v": "b"}])[0]["v"] == "a"
assert len(hapus_duplikat([{"id": 1}, {"id": 1}, {"id": 1}])) == 1
"""), "Simpan himpunan id yang sudah terlihat.", X(B2)),
        E("H2-01-2-ex3", "sedang", "Tulis fungsi `ctr_koreksi(klik, posisi, prop)` dengan `prop` kamus posisi ke peluang dilihat. Kembalikan rata rata dari `klik[i] / prop[posisi[i]]` dibulatkan tiga desimal, atau `None` bila daftar kosong.", ST("ctr_koreksi", "klik, posisi, prop"), PX("""
assert ctr_koreksi([1, 0, 1], [1, 2, 2], {1: 0.5, 2: 0.25}) == 2.0
assert ctr_koreksi([], [], {}) is None
assert ctr_koreksi([0, 0], [1, 1], {1: 0.5}) == 0.0
assert ctr_koreksi([1], [1], {1: 1.0}) == 1.0
"""), "Bagi tiap klik dengan peluang dilihat posisinya lalu rata ratakan.", X(B3)),
        E("H2-01-2-ex4", "menantang", "Tulis fungsi `deteksi_pergeseran(a, b, faktor=5)` yang membandingkan median `b` terhadap median `a` dengan `statistics.median`. Kembalikan `True` bila rasio `mb / ma` sedikitnya `faktor` atau paling besar `1 / faktor`, dan `False` bila tidak. Kembalikan `None` bila ada daftar kosong atau median nol.", ST("deteksi_pergeseran", "a, b, faktor=5"), PX("""
assert deteksi_pergeseran([1, 2, 3], [2000, 3000, 4000]) is True
assert deteksi_pergeseran([1, 2, 3], [2, 3, 4]) is False
assert deteksi_pergeseran([], [1]) is None
assert deteksi_pergeseran([0, 0], [1]) is None
assert deteksi_pergeseran([10, 10], [1, 1]) is True
assert deteksi_pergeseran([10, 10], [1, 1], 20) is False
"""), "Hitung dua median lalu periksa rasio terhadap batas atas dan bawah.", X(B4)),
    ],
    [
        M("Mengimputasi dengan rata rata dan menganggap bias hilang.", "Selidiki apa yang menyebabkan data hilang dan pakai fitur yang menjelaskannya bila ada."),
        M("Membiarkan duplikat karena tingkat tampak sama.", "Hapus duplikat berdasarkan identitas peristiwa dan periksa apakah duplikat berpola."),
        M("Melatih pada klik mentah tanpa koreksi posisi.", "Koreksi dengan bobot invers peluang dilihat atau acak posisi pada sebagian lalu lintas."),
    ],
    [
        Q("Apa yang terjadi pada rata rata bila data hilang bergantung pada nilai itu sendiri?", ["Rata rata dari yang ada bias, dan imputasi rata rata tidak memperbaikinya", "Rata rata tetap benar", "Rata rata menjadi nol", "Data bertambah"], 0, "Rata rata turun ke sekitar empat puluh satu koma lima delapan dari sekitar lima puluh.", hint="Penyebab."),
        Q("Mengapa duplikat acak tidak membiaskan tingkat klik pada contoh?", ["Duplikat tidak bergantung pada hasil sehingga proporsi klik tetap", "Duplikat dihapus otomatis", "Klik tidak terhitung", "Data kecil"], 0, "Tingkat mentah sekitar nol koma nol lima nol satu lawan nol koma nol lima sebenarnya.", hint="Acak."),
        Q("Apa yang dikoreksi bobot invers peluang dilihat?", ["Bias posisi yang menyembunyikan perbedaan mutu butir", "Duplikat", "Data hilang", "Perubahan satuan"], 0, "Tingkat klik terkoreksi sekitar nol koma tiga dua empat satu dan nol koma nol empat satu enam.", hint="Posisi."),
        Q("Kapan alarm rasio median menyala pada contoh perubahan satuan?", ["Pada hari perubahan itu sendiri", "Dua minggu kemudian", "Tidak pernah", "Sebelum perubahan"], 0, "Hari keempat puluh adalah hari pertama alarm.", hint="Hari pertama."),
        Q("Apa dua pemeriksaan murah untuk perubahan skema?", ["Aturan rentang dan pemantauan median terhadap garis dasar", "Menambah fitur dan menambah data", "Mengganti model dan metrik", "Menghapus kolom"], 0, "Keduanya tidak butuh model dan menangkap perubahan pada hari pertama.", hint="Murah."),
    ],
    [
        "Pola kehilangan data menentukan apakah rata rata bias.",
        "Duplikat berpola membiaskan tingkat, duplikat acak hanya menggelembungkan jumlah baris.",
        "Bobot invers peluang dilihat mengoreksi bias posisi pada klik.",
        "Aturan rentang dan pemantauan median menangkap perubahan skema yang diam.",
    ],
    [],
)

l3 = lesson(
    "H2-01-3",
    "Privasi, memilih sumber, dan kontrak data",
    35,
    [
        "Mengukur seberapa banyak catatan yang unik pada atribut semi pengenal dan bagaimana generalisasi menurunkannya",
        "Menghitung cakupan yang hilang akibat menekan kelompok kecil pada laporan agregat",
        "Memilih sumber data dengan skor berbobot dan syarat minimal yang tidak dapat ditawar",
        "Menulis pemeriksaan kontrak data yang menghitung pelanggaran per aturan"
    ],
    [
        tb("Tiga pertanyaan sebelum memakai sumber", "Sebelum sebuah sumber dipakai, ada tiga pertanyaan di luar kualitas teknis: apakah kita boleh memakainya, apakah pemakaiannya membocorkan identitas, dan apakah sumber itu layak dibanding pilihan lain. Pelajaran ini menjawabnya dengan angka pada simulasi, lalu menutup dengan kontrak data yang membuat jawaban itu dapat diperiksa terus menerus. Pelajaran ini bukan nasihat hukum; aturan yang berlaku di tempatmu perlu dipastikan dengan ahli."),
        tb("Atribut semi pengenal", "Nama dan nomor identitas jelas pengenal, tetapi gabungan atribut biasa seperti kode pos, tahun lahir, dan jenis kelamin sering sudah cukup mengidentifikasi seseorang bila dipadukan dengan data lain. Ukuran sederhananya adalah porsi catatan yang unik pada gabungan atribut itu: catatan unik mudah dilacak, sedangkan catatan yang kembar dengan banyak catatan lain terlindung dalam keramaian."),
        CC(Z1, "Kode membuat dua puluh ribu catatan dengan kode pos tiga ratus nilai, tahun lahir dari seribu sembilan ratus lima puluh sampai dua ribu lima, dan jenis kelamin. Kode menghitung porsi catatan unik untuk gabungan atribut penuh, tanpa jenis kelamin, dan dengan beberapa tingkat generalisasi.", "catatan_unik.py"),
        tb("Membaca keunikan", "Pada gabungan kode pos, tahun lahir, dan jenis kelamin, nol koma lima empat sembilan catatan unik. Tanpa jenis kelamin porsinya nol koma tiga nol satu. Bila tahun lahir dikelompokkan per lima tahun, porsinya turun ke nol koma nol lima delapan. Dengan tahun lahir per sepuluh tahun dan kode pos dikelompokkan per sepuluh, tidak ada catatan unik. Hanya kelompok sepuluh tahunan dan jenis kelamin juga tidak menyisakan satu pun."),
        tb("Pelajaran keunikan", "Lebih dari separuh catatan dapat diidentifikasi dari tiga atribut yang tampak tidak berbahaya. Generalisasi, yaitu mengganti nilai tepat dengan kelompok, menurunkan keunikan dengan cepat, tetapi harga yang dibayar adalah kehalusan data. Keunikan nol pada contoh ini tidak menjamin tidak ada risiko lain, sebab penyerang bisa memakai atribut tambahan dan pengetahuan luar."),
        tb("Menekan kelompok kecil", "Laporan agregat juga bisa membocorkan bila kelompoknya kecil: kelompok berisi tiga orang hampir sama dengan menyebut orangnya. Aturan umumnya menekan kelompok di bawah ambang minimum. Harganya adalah cakupan yang hilang."),
        CC(Z2, "Kode membagi dua puluh ribu catatan ke seratus dua puluh kota dengan sebaran miring, sehingga sedikit kota besar menampung banyak catatan. Untuk empat ambang minimum, kode menghitung berapa kota yang tetap dilaporkan dan porsi catatan yang masih tercakup.", "tekan_kelompok_kecil.py"),
        tb("Membaca penekanan", "Dengan ambang lima dan dua puluh, seluruh seratus dua puluh kota tetap dilaporkan dengan cakupan seratus persen. Dengan ambang lima puluh, hanya tujuh puluh delapan kota yang dilaporkan dan cakupan nol koma sembilan satu sembilan. Dengan ambang seratus, hanya tiga puluh enam kota dan cakupan nol koma tujuh tujuh enam."),
        tb("Menimbang ambang", "Ambang yang lebih tinggi melindungi lebih baik tetapi membuang lebih banyak, dan yang terbuang adalah kota kecil, yang sering justru kelompok yang paling perlu terlihat. Karena itu, ambang dipilih bersama pihak yang bertanggung jawab atas privasi dan pihak yang memakai laporan, dan penekanan harus diumumkan agar pembaca tahu ada yang dihilangkan."),
        tb("Meminimalkan data", "Cara paling kuat melindungi privasi adalah tidak menyimpan yang tidak dibutuhkan. Untuk tiap atribut, tanyakan apakah model atau laporan benar benar memakainya, dan bila hanya butuh kelompok kasar, simpan kelompok kasar sejak awal. Data yang tidak pernah dikumpulkan tidak bisa bocor, tidak perlu dilindungi, dan tidak perlu dihapus ketika diminta."),
        tb("Lisensi dan izin pemakaian", "Selain privasi, tiap sumber punya syarat pemakaian: izin pengguna yang terbatas pada tujuan tertentu, lisensi penyedia yang melarang pemakaian ulang, atau batas masa simpan. Catat syarat itu bersama sumbernya, karena data yang boleh dipakai untuk laporan belum tentu boleh dipakai untuk melatih model."),
        tb("Memilih sumber", "Bila ada beberapa sumber, pilihan bisa dibantu skor berbobot atas kriteria seperti cakupan, kesegaran, kualitas, biaya, dan aspek hukum. Skor merangkum perbandingan, tetapi tidak boleh menutupi syarat minimal: sumber yang gagal pada syarat hukum tidak dipakai berapa pun skornya."),
        CC(Z3, "Kode menilai empat sumber pada lima kriteria dari nol sampai satu dengan bobot yang saya pilih, mengurutkan menurut skor, lalu menyaring sumber yang nilai hukumnya di bawah nol koma tujuh sebelum memilih yang terbaik. Semua nilai kriteria adalah karangan saya.", "pilih_sumber.py"),
        tb("Membaca skor sumber", "Skor tertinggi dimiliki log sistem, sekitar nol koma delapan delapan tiga, lalu basis data internal nol koma delapan, isian pengguna nol koma tujuh tujuh lima, dan pihak ketiga nol koma lima delapan tiga. Syarat hukum minimal nol koma tujuh menyingkirkan pihak ketiga, dan yang terbaik dari sisanya tetap log sistem."),
        tb("Hati hati dengan skor", "Nilai kriteria di sini karangan, jadi urutannya tidak berarti untuk sumber nyata. Yang bernilai adalah kebiasaan menuliskan kriteria, bobot, dan syarat minimal secara terbuka, sehingga pilihan dapat diperdebatkan dan diperbarui ketika kondisi berubah. Syarat minimal diperiksa lebih dulu daripada skor, supaya sumber yang terlarang tidak menang karena unggul pada kriteria lain."),
        tb("Kontrak data", "Kontrak data adalah kesepakatan tertulis antara pemilik sumber dan pemakainya tentang kolom, tipe, rentang, kesegaran, dan siapa yang dihubungi bila rusak. Kontrak yang hanya berupa dokumen mudah usang, sehingga lebih baik diubah menjadi pemeriksaan otomatis."),
        CC(Z4, "Kode menulis fungsi validasi yang menghitung pelanggaran per kolom dari aturan rentang, lalu menjalankannya pada enam baris contoh yang memuat umur tidak masuk akal, umur kosong, tarif negatif, id ganda, dan kota kosong.", "kontrak_data.py"),
        tb("Membaca pelanggaran", "Dari enam baris, kolom umur punya dua pelanggaran: satu nilai dua ratus empat puluh dan satu kosong. Kolom tarif punya satu pelanggaran, yaitu nilai negatif. Ada satu id ganda dan satu kota kosong. Hanya tiga dari enam baris yang lolos semua aturan rentang."),
        tb("Menindaklanjuti hasil", "Pemeriksaan hanya berguna bila hasilnya menentukan tindakan. Tetapkan batas pelanggaran yang menghentikan pipeline, batas yang hanya memicu peringatan, dan pemilik yang dihubungi untuk tiap sumber. Simpan juga baris yang gagal di tempat karantina supaya penyebabnya dapat diselidiki."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, keunikan bergantung pada sebaran atribut yang saya pilih, ambang penekanan dan skor sumber adalah karangan, dan pelajaran ini tidak menggantikan peraturan perlindungan data yang berlaku."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menganggap atribut biasa aman karena bukan nama; melaporkan kelompok kecil tanpa penekanan; memilih sumber hanya dari skor tanpa syarat minimal; dan membiarkan kontrak data berupa dokumen yang tidak diperiksa."),
        tb("Ringkasan pelajaran", "Gabungan atribut biasa dapat mengidentifikasi, generalisasi menurunkan keunikan dengan harga kehalusan, penekanan kelompok kecil menukar cakupan dengan perlindungan, sumber dipilih dengan syarat minimal dan skor, dan kontrak data diperiksa otomatis."),
        E("H2-01-3-ex1", "mudah", "Tulis fungsi `porsi_unik(records, kunci)` untuk daftar kamus dan daftar nama kolom `kunci`. Kembalikan porsi baris yang tupel nilai kuncinya muncul tepat satu kali, dibulatkan tiga desimal, atau `None` bila daftar kosong.", ST("porsi_unik", "records, kunci"), PX("""
R = [{"a": 1, "b": 1}, {"a": 1, "b": 2}, {"a": 1, "b": 1}, {"a": 2, "b": 3}]
assert porsi_unik(R, ["a", "b"]) == 0.5
assert porsi_unik(R, ["a"]) == 0.25
assert porsi_unik([], ["a"]) is None
assert porsi_unik([{"a": 1}], ["a"]) == 1.0
"""), "Hitung kemunculan tiap tupel dengan Counter.", X(C1)),
        E("H2-01-3-ex2", "mudah", "Tulis fungsi `tekan_kecil(hitungan, k)` yang mengembalikan kamus baru berisi hanya kelompok yang jumlahnya sedikitnya `k`.", ST("tekan_kecil", "hitungan, k"), PX("""
assert tekan_kecil({"a": 10, "b": 3, "c": 5}, 5) == {"a": 10, "c": 5}
assert tekan_kecil({}, 3) == {}
assert tekan_kecil({"a": 1}, 2) == {}
assert tekan_kecil({"a": 2}, 2) == {"a": 2}
"""), "Saring pasangan kamus dengan syarat jumlah di atas atau sama dengan k.", X(C2)),
        E("H2-01-3-ex3", "sedang", "Tulis fungsi `pilih_sumber(sumber, bobot)` dengan `sumber` kamus nama ke kamus kriteria dan `bobot` kamus kriteria ke bobot. Skor sumber adalah jumlah `bobot[c] * nilai` dibagi total bobot, dan kriteria yang tidak ada bernilai nol. Kembalikan nama dengan skor terbesar, dan bila sama nama menaik. Kembalikan `None` bila `sumber` kosong atau total bobot nol.", ST("pilih_sumber", "sumber, bobot"), PX("""
S1 = {"x": {"p": 1, "q": 0}, "y": {"p": 0, "q": 1}, "z": {"p": 0.5, "q": 0.5}}
assert pilih_sumber(S1, {"p": 2, "q": 1}) == "x"
assert pilih_sumber({}, {"p": 1}) is None
assert pilih_sumber(S1, {"p": 0}) is None
assert pilih_sumber(S1, {"p": 1, "q": 2}) == "y"
assert pilih_sumber({"b": {"p": 1}, "a": {"p": 1}}, {"p": 1}) == "a"
"""), "Hitung skor tiap sumber lalu urutkan dengan kunci skor negatif dan nama.", X(C3)),
        E("H2-01-3-ex4", "menantang", "Tulis fungsi `validasi_batch(records, aturan)` dengan `aturan` kamus kolom ke pasangan `(minimum, maksimum)`. Kembalikan kamus kolom ke jumlah baris yang nilainya `None`, tidak ada, atau di luar rentang.", ST("validasi_batch", "records, aturan"), PX("""
assert validasi_batch([{"u": 5}, {"u": 500}, {}], {"u": (0, 100)}) == {"u": 2}
assert validasi_batch([], {"u": (0, 1)}) == {"u": 0}
assert validasi_batch([{"u": 1, "t": -1}], {"u": (0, 5), "t": (0, 5)}) == {"u": 0, "t": 1}
assert validasi_batch([{"u": 5}], {}) == {}
"""), "Telusuri tiap baris dan tiap aturan, dan tambahkan hitungan saat nilai tidak sah.", X(C4)),
    ],
    [
        M("Menganggap atribut biasa aman karena bukan nama.", "Ukur porsi catatan yang unik pada gabungan atribut sebelum membagikan data."),
        M("Melaporkan agregat kelompok kecil tanpa penekanan.", "Tekan kelompok di bawah ambang dan umumkan penekanan itu."),
        M("Memilih sumber dari skor tanpa memeriksa syarat minimal.", "Periksa syarat minimal lebih dulu, baru urutkan sisanya dengan skor."),
    ],
    [
        Q("Apa yang ditunjukkan porsi catatan unik sekitar nol koma lima empat sembilan pada tiga atribut biasa?", ["Lebih dari separuh catatan dapat diidentifikasi dari atribut yang tampak tidak berbahaya", "Semua catatan aman", "Data salah", "Atribut tidak berguna"], 0, "Porsi unik turun ke nol koma nol lima delapan bila tahun lahir dikelompokkan lima tahunan.", hint="Unik."),
        Q("Apa harga yang dibayar saat ambang penekanan dinaikkan ke seratus?", ["Cakupan turun ke sekitar nol koma tujuh tujuh enam", "Tidak ada harga", "Cakupan naik", "Kota bertambah"], 0, "Hanya tiga puluh enam kota yang dilaporkan.", hint="Cakupan."),
        Q("Mengapa syarat hukum diperiksa sebelum skor?", ["Sumber terlarang tidak boleh menang karena unggul pada kriteria lain", "Skor tidak bisa dihitung", "Hukum tidak penting", "Agar lebih cepat"], 0, "Pihak ketiga tersingkir oleh syarat minimal nol koma tujuh.", hint="Syarat."),
        Q("Mengapa nilai kriteria pada contoh sumber tidak boleh ditiru langsung?", ["Semuanya karangan, hanya kebiasaan menuliskan kriteria yang bernilai", "Semuanya benar", "Terlalu rendah", "Terlalu tinggi"], 0, "Skor bergantung pada angka rekaan.", hint="Karangan."),
        Q("Apa yang membuat kontrak data berguna dibanding dokumen biasa?", ["Diperiksa otomatis dengan batas dan pemilik yang jelas", "Lebih panjang", "Lebih indah", "Tidak perlu diperbarui"], 0, "Dokumen yang tidak diperiksa cepat usang.", hint="Otomatis."),
    ],
    [
        "Gabungan atribut biasa dapat mengidentifikasi, jadi ukur keunikannya.",
        "Penekanan kelompok kecil menukar cakupan dengan perlindungan.",
        "Periksa syarat minimal sebelum menghitung skor sumber.",
        "Ubah kontrak data menjadi pemeriksaan otomatis dengan pemilik yang jelas.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 2"}]
write_module("H2", 1, "Sumber data", 105, [
    "Membedakan sumber data dan sifatnya serta mengukur akibat isian kotor, pemilihan, dan sampel log",
    "Mengukur akibat data hilang, duplikat, bias posisi, dan perubahan skema",
    "Menilai privasi, memilih sumber dengan syarat minimal, dan menulis pemeriksaan kontrak data"
], [l1, l2, l3], video, REF)
