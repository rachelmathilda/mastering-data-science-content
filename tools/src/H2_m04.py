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

X1 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(1)\nn_user = 200\nmenit = 3 * 1440\nlaju = r.uniform(0.01, 0.1, n_user)\nkejadian = [np.sort(r.uniform(0, menit, int(r.poisson(l * menit)))) for l in laju]\ndef hitung(u, s):\n    e = kejadian[u]\n    return int(np.searchsorted(e, s, side="right") - np.searchsorted(e, s - 60, side="right"))\nwaktu = r.uniform(2880, 4320, 25)\nprint("fitur: jumlah transaksi dalam enam puluh menit terakhir, dua ratus pengguna, dua puluh lima waktu tanya")\nprint("interval menit | usia rata rata menit | bagian nilai salah | galat absolut rata rata")\nfor interval in [1440, 360, 60, 15, 1, 0.05]:\n    usia = []\n    salah = 0\n    galat = 0\n    total = 0\n    for u in range(n_user):\n        for t in waktu:\n            s = t - 0.05 if interval < 1 else math.floor(t / interval) * interval\n            usia.append(t - s)\n            a = hitung(u, t)\n            b = hitung(u, s)\n            salah += int(a != b)\n            galat += abs(a - b)\n            total += 1\n    print(interval, round(float(np.mean(usia)), 2), round(salah / total, 3), round(galat / total, 3))\n'
X2 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(2)\nlatar = np.sort(r.uniform(0, 120, r.poisson(120)))\nledakan = np.sort(r.uniform(56, 64, 80))\ne = np.sort(np.concatenate([latar, ledakan]))\ntumbling = {}\nfor t in e:\n    k = int(t // 10) * 10\n    tumbling[k] = tumbling.get(k, 0) + 1\nprint("jendela tumbling sepuluh menit")\nfor k in sorted(tumbling):\n    print(k, tumbling[k])\ngeser = []\nfor t in np.arange(10, 120.1, 1.0):\n    n = int(np.searchsorted(e, t, side="right") - np.searchsorted(e, t - 10, side="right"))\n    geser.append((float(t), n))\nmt = max(tumbling.values())\nms, ts = max((n, t) for t, n in geser)\nprint("nilai tertinggi tumbling", mt)\nprint("nilai tertinggi geser", ms, "pada menit", ts)\nprint("ambang enam puluh: alarm tumbling", mt >= 60, "alarm geser", ms >= 60)\nprint("total kejadian", len(e), "ledakan", len(ledakan))\n'
X3 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(3)\nn = 100000\njeda = r.lognormal(math.log(2.0), 1.2, n)\nprint("seratus ribu kejadian, jeda proses lognormal dengan median dua detik")\nprint("median jeda", round(float(np.median(jeda)), 2), "persentil sembilan puluh lima", round(float(np.percentile(jeda, 95)), 2), "persentil sembilan puluh sembilan", round(float(np.percentile(jeda, 99)), 2))\nprint("toleransi detik | bagian dibuang sebagai terlambat | hasil jendela terlambat menunggu detik")\nfor w in [0, 1, 5, 30, 120, 600]:\n    dibuang = float(np.mean(jeda > w))\n    print(w, round(dibuang, 4), w)\n'
X4 = '\nimport math\nimport hashlib\nimport numpy as np\n\nlaju = 500.0\noverhead = 10.0\nper_item = 0.2\nprint("model biaya: overhead sepuluh milidetik per panggilan, nol koma dua milidetik per butir, kedatangan lima ratus per detik")\nprint("ukuran batch | throughput butir per detik | tunggu rata rata ms | latensi rata rata ms")\ndata = list(range(1, 1001))\nsatu = sum(data)\nfor ukuran in [1, 10, 100, 1000, 10000]:\n    proses = overhead + per_item * ukuran\n    throughput = ukuran / proses * 1000\n    tunggu = (ukuran - 1) / 2 / laju * 1000\n    print(ukuran, round(throughput, 1), round(tunggu, 1), round(tunggu + proses, 1))\ntotal = 0\nfor i in range(0, len(data), 100):\n    total += sum(data[i:i + 100])\nprint("hasil per batch sama dengan hasil total", total == satu)\n'
Y1 = '\nimport math\nimport hashlib\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import log_loss\nr = np.random.default_rng(4)\nn_user = 300\nhari = 7\nev = []\nfor u in range(n_user):\n    k = int(r.poisson(3 * hari))\n    t = np.sort(r.uniform(0, hari * 24, k))\n    a = r.exponential(50, k)\n    ev.append((t, a))\ndef fitur(u, s):\n    t, a = ev[u]\n    m = (t <= s) & (t > s - 24)\n    online = float(a[m].sum())\n    h = math.floor(s / 24) * 24\n    m2 = (t <= s) & (t > h)\n    batch = float(a[m2].sum())\n    return online, batch\nX = []\nfor u in range(n_user):\n    for s in r.uniform(24, hari * 24, 12):\n        X.append(fitur(u, float(s)))\nX = np.array(X)\np = 1 / (1 + np.exp(-(X[:, 0] - 150) / 40))\ny = (r.random(len(X)) < p).astype(int)\ntr = np.arange(len(X)) % 2 == 0\nte = ~tr\nprint("contoh latih", int(tr.sum()), "uji", int(te.sum()), "laju positif nyata", round(float(y[te].mean()), 3))\nsama = np.abs(X[:, 0] - X[:, 1]) <= 0.1 * np.maximum(X[:, 0], 1)\nprint("bagian baris dengan fitur batch dan online berbeda lebih dari sepuluh persen", round(float(1 - sama.mean()), 3))\nm_batch = LogisticRegression().fit(X[tr][:, [1]] / 100, y[tr])\nm_on = LogisticRegression().fit(X[tr][:, [0]] / 100, y[tr])\npb = m_batch.predict_proba(X[te][:, [0]] / 100)[:, 1]\npo = m_on.predict_proba(X[te][:, [0]] / 100)[:, 1]\nprint("model latih dengan fitur batch, dilayani dengan fitur online: rata rata prediksi", round(float(pb.mean()), 3), "log loss", round(float(log_loss(y[te], pb)), 3))\nprint("model latih dan dilayani dengan fitur online: rata rata prediksi", round(float(po.mean()), 3), "log loss", round(float(log_loss(y[te], po)), 3))\nprint("bagian diprediksi positif pada ambang setengah: batch", round(float((pb >= 0.5).mean()), 3), "online", round(float((po >= 0.5).mean()), 3), "nyata", round(float(y[te].mean()), 3))\n'
Y2 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(5)\nn = 20000\nnilai = r.integers(10, 100, n)\nbenar = int(nilai.sum())\ndef kirim(mode):\n    diterima = []\n    for i in range(n):\n        while True:\n            hilang = r.random() < 0.05\n            ack_hilang = r.random() < 0.10\n            if not hilang:\n                diterima.append(i)\n            if mode == "paling_banyak_sekali":\n                break\n            if not hilang and not ack_hilang:\n                break\n    return diterima\nprint("dua puluh ribu kejadian, hilang di jalan lima persen, ack hilang sepuluh persen, jumlah benar", benar)\nfor mode in ["paling_banyak_sekali", "paling_sedikit_sekali"]:\n    d = kirim(mode)\n    unik = sorted(set(d))\n    jml = int(sum(nilai[i] for i in d))\n    jml_u = int(sum(nilai[i] for i in unik))\n    print(mode, "diterima", len(d), "unik", len(unik), "ganda", len(d) - len(unik), "jumlah mentah", jml, "jumlah setelah dedup", jml_u)\n'
Y3 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(6)\nx = r.normal(100, 15, 200000)\nn = 0\nrata = 0.0\nm2 = 0.0\nfor v in x:\n    n += 1\n    d = v - rata\n    rata += d / n\n    m2 += d * (v - rata)\nvar = m2 / (n - 1)\nprint("dua ratus ribu nilai")\nprint("rata rata inkremental", round(rata, 6), "numpy", round(float(x.mean()), 6), "selisih", float(abs(rata - x.mean())) < 1e-9)\nprint("varians inkremental", round(var, 4), "numpy", round(float(x.var(ddof=1)), 4), "selisih", float(abs(var - x.var(ddof=1))) < 1e-6)\nprint("angka yang disimpan: inkremental 3, penyimpanan penuh", len(x))\nk = 1000\nres = list(x[:k])\nfor i in range(k, len(x)):\n    j = int(r.integers(0, i + 1))\n    if j < k:\n        res[j] = x[i]\nprint("median penuh", round(float(np.median(x)), 3), "median dari sampel seribu", round(float(np.median(res)), 3), "selisih", round(abs(float(np.median(x)) - float(np.median(res))), 3))\nprint("persentil sembilan puluh sembilan penuh", round(float(np.percentile(x, 99)), 3), "dari sampel", round(float(np.percentile(res, 99)), 3))\n'
Y4 = '\nimport math\nimport hashlib\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nr = np.random.default_rng(7)\nn = 4000\nchurn = r.random(n) < 0.3\nt0 = 60\nsebelum = np.where(churn, 0.02, 0.01) * t0\nsesudah = np.where(churn, 0.15, 0.01) * 60\npit = r.poisson(sebelum)\nnaif = pit + r.poisson(sesudah)\ntr = np.arange(n) % 2 == 0\nte = ~tr\ndef auc(f):\n    m = LogisticRegression().fit(f[tr].reshape(-1, 1), churn[tr])\n    return float(roc_auc_score(churn[te], m.predict_proba(f[te].reshape(-1, 1))[:, 1]))\nprint("empat ribu pengguna, laju churn", round(float(churn.mean()), 3))\nprint("rata rata keluhan sebelum label: churn", round(float(pit[churn].mean()), 2), "tetap", round(float(pit[~churn].mean()), 2))\nprint("rata rata keluhan setelah penggabungan terbaru: churn", round(float(naif[churn].mean()), 2), "tetap", round(float(naif[~churn].mean()), 2))\nprint("AUC uji dengan gabungan tepat waktu", round(auc(pit.astype(float)), 3))\nprint("AUC uji dengan gabungan terbaru yang bocor", round(auc(naif.astype(float)), 3))\n'
Z1 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(8)\nn_unik = 50000\nids = [int(i) for i in range(n_unik)]\ndef nilai_hash(i, garam):\n    h = hashlib.md5((str(garam) + ":" + str(i)).encode()).hexdigest()\n    return int(h[:15], 16) / float(16 ** 15)\nhasil = {64: [], 256: [], 1024: [], 4096: []}\nfor garam in range(10):\n    hs = sorted(nilai_hash(i, garam) for i in ids)\n    for k in hasil:\n        est = (k - 1) / hs[k - 1]\n        hasil[k].append(abs(est - n_unik) / n_unik)\nprint("jumlah unik nyata", n_unik, "sepuluh garam hash berbeda")\nprint("k | angka disimpan | galat relatif rata rata | galat relatif terburuk")\nfor k in hasil:\n    print(k, k, round(float(np.mean(hasil[k])), 4), round(float(np.max(hasil[k])), 4))\n'
Z2 = '\nimport math\nimport hashlib\nimport numpy as np\n\ndef simulasi(lam, mu, detik=3600, benih=9):\n    r = np.random.default_rng(benih)\n    antre = 0.0\n    maks = 0.0\n    tot = 0.0\n    tunggu = []\n    for _ in range(detik):\n        datang = int(r.poisson(lam))\n        antre += datang\n        tunggu.append(antre / mu)\n        antre = max(0.0, antre - mu)\n        maks = max(maks, antre)\n        tot += antre\n    return maks, tot / detik, antre, float(np.percentile(tunggu, 95))\nprint("kapasitas seratus butir per detik, simulasi satu jam")\nprint("laju datang | utilisasi | antrean maksimum | antrean rata rata | antrean akhir | tunggu persentil sembilan puluh lima detik")\nfor lam in [50, 90, 99, 110]:\n    m, a, f, w = simulasi(lam, 100)\n    print(lam, lam / 100, round(m, 1), round(a, 1), round(f, 1), round(w, 2))\n'
Z3 = '\nimport math\nimport hashlib\nimport numpy as np\n\ndef pilih(latensi_detik, perlu_riwayat):\n    if latensi_detik <= 5:\n        return "hibrida" if perlu_riwayat else "stream"\n    if latensi_detik <= 3600:\n        return "micro-batch"\n    return "batch"\nkasus = [\n    ("skor penipuan kartu saat pembayaran", 1, True),\n    ("email rekomendasi harian", 86400, False),\n    ("dasbor operasional", 60, False),\n    ("deteksi anomali sensor", 2, False),\n    ("pelatihan ulang model mingguan", 604800, True),\n]\nprint("tabel keputusan pemrosesan")\nfor nama, lat, riw in kasus:\n    print(nama, "| latensi detik", lat, "| perlu riwayat", riw, "->", pilih(lat, riw))\n'
Z4 = '\nimport math\nimport hashlib\nimport numpy as np\n\nr = np.random.default_rng(10)\njam = 24\nper_jam = 4000\njeda = r.lognormal(math.log(8.0), 0.8, (jam, per_jam))\ninsiden = 14\nmask = r.random(per_jam) < 0.4\njeda[insiden, mask] += 300.0\nsemua = jeda.ravel()\nprint("sehari, empat ribu kejadian per jam, jam empat belas mengalami insiden")\nprint("median", round(float(np.median(semua)), 2), "rata rata", round(float(semua.mean()), 2), "persentil sembilan puluh sembilan", round(float(np.percentile(semua, 99)), 2))\nprint("bagian melewati enam puluh detik seharian", round(float((semua > 60).mean()), 4))\nprint("jam | bagian melewati batas")\ntanda = []\nfor j in range(jam):\n    b = float((jeda[j] > 60).mean())\n    if b > 0.05:\n        tanda.append(j)\n    if j in (12, 13, 14, 15):\n        print(j, round(b, 4))\nprint("jam yang ditandai oleh aturan lima persen", tanda)\nbersih = r.lognormal(math.log(8.0), 0.8, per_jam * jam)\nprint("bagian melewati batas tanpa insiden", round(float((bersih > 60).mean()), 4))\n'

A1 = """
def usia_rata_rata(interval):
    return interval / 2
"""
A2 = """
def jendela_tumbling(waktu, lebar):
    hasil = {}
    for t in waktu:
        k = int(t // lebar) * lebar
        hasil[k] = hasil.get(k, 0) + 1
    return hasil
"""
A3 = """
def hitung_telat(kejadian, toleransi):
    return sum(1 for e, p in kejadian if p - e > toleransi)
"""
A4 = """
def throughput(n, overhead, per_item, ukuran):
    if n == 0:
        return 0.0
    panggilan = -(-n // ukuran)
    total = panggilan * overhead + n * per_item
    return round(n / total, 3)
"""
B1 = """
def tingkat_beda(a, b, toleransi):
    if not a:
        return None
    beda = sum(1 for x, y in zip(a, b) if abs(x - y) > toleransi)
    return round(beda / len(a), 3)
"""
B2 = """
def jumlah_dedup(kejadian):
    lihat = {}
    for i, v in kejadian:
        if i not in lihat:
            lihat[i] = v
    return sum(lihat.values())
"""
B3 = """
def rata_inkremental(nilai):
    hasil = []
    rata = 0.0
    for n, v in enumerate(nilai, 1):
        rata += (v - rata) / n
        hasil.append(rata)
    return hasil
"""
B4 = """
def ambil_sampai(fitur, waktu_label):
    hasil = None
    for t, v in fitur:
        if t <= waktu_label:
            hasil = v
    return hasil
"""
C1 = """
def antrean_stabil(laju_datang, kapasitas):
    return "stabil" if laju_datang < kapasitas else "tidak stabil"
"""
C2 = """
def pelanggaran_sla(jeda, batas):
    if not jeda:
        return None
    return round(sum(1 for j in jeda if j > batas) / len(jeda), 3)
"""
C3 = """
def pilih_pemrosesan(latensi_detik, perlu_riwayat):
    if latensi_detik <= 5:
        return "hibrida" if perlu_riwayat else "stream"
    if latensi_detik <= 3600:
        return "micro-batch"
    return "batch"
"""
C4 = """
def persentil(nilai, p):
    if not nilai:
        return None
    s = sorted(nilai)
    k = -(-p * len(s) // 100)
    return s[int(k) - 1]
"""

l1 = lesson(
    "H2-04-1",
    "Batch lawan stream: kesegaran, jendela, dan waktu kejadian",
    35,
    [
        "Mengukur seberapa usang fitur pada interval batch yang berbeda",
        "Membandingkan jendela tumbling dengan jendela geser pada ledakan kejadian",
        "Menghitung harga toleransi keterlambatan pada waktu kejadian",
        "Menimbang ukuran batch antara throughput dan latensi"
    ],
    [
        tb("Dua cara memproses data", "Pemrosesan batch mengumpulkan data dalam jumlah besar lalu mengolahnya sekaligus pada jadwal tertentu, misalnya tiap malam. Pemrosesan stream mengolah kejadian satu per satu atau dalam kelompok kecil begitu kejadian itu tiba. Keduanya bukan soal mana yang modern, tetapi soal berapa cepat hasil harus tersedia dan berapa biaya yang pantas untuk kecepatan itu."),
        tb("Kesegaran fitur", "Bagi sistem ML, pertanyaan utamanya adalah seberapa segar sebuah fitur saat dipakai. Fitur yang dihitung semalam sudah usang ketika pelanggan membayar sore hari. Pelajaran ini mengukur keusangan itu pada beberapa interval, memakai fitur jumlah transaksi dalam enam puluh menit terakhir milik dua ratus pengguna simulasi."),
        CC(X1, "Kode membuat kejadian transaksi untuk dua ratus pengguna selama tiga hari, lalu membandingkan nilai fitur yang dibaca dari snapshot batch pada berbagai interval dengan nilai yang benar pada saat tanya. Interval kecil mewakili stream dengan jeda tiga detik.", "kesegaran_fitur.py"),
        tb("Membaca keusangan", "Pada interval sehari, usia rata rata fitur sekitar tujuh ratus empat puluh lima menit dan sekitar delapan puluh dua persen nilainya berbeda dari yang benar. Pada interval enam puluh menit usia rata rata sekitar tiga puluh dua menit dan sekitar tujuh puluh dua persen masih salah. Baru pada interval satu menit bagian yang salah turun menjadi sekitar enam persen, dan pada jeda stream yang sangat kecil hanya sekitar setengah persen."),
        tb("Mengapa keusangan itu berarti", "Fitur yang diukur pada jendela satu jam berubah cepat, sehingga snapshot yang berumur setengah jam hampir selalu berbeda dari kenyataan. Fitur yang bergerak lambat, seperti usia akun, hampir tidak terpengaruh interval. Jadi kebutuhan stream ditentukan oleh seberapa cepat fitur berubah dan seberapa besar kerugian bila prediksi memakai nilai lama."),
        tb("Jendela waktu", "Pemrosesan stream mengagregasi kejadian dalam jendela waktu. Jendela tumbling membagi waktu ke potongan tetap yang tidak tumpang tindih. Jendela geser bergerak terus dan selalu menghitung kejadian pada rentang terakhir. Pilihan jendela dapat menentukan apakah sebuah ledakan terdeteksi atau tidak."),
        CC(X2, "Kode membuat kejadian latar selama seratus dua puluh menit lalu menambahkan ledakan delapan puluh kejadian antara menit lima puluh enam dan enam puluh empat. Kode menghitung jumlah per jendela tumbling sepuluh menit dan per jendela geser sepuluh menit, lalu memeriksa apakah ambang enam puluh terlewati.", "tumbling_atau_geser.py"),
        tb("Membaca ledakan", "Ledakan melintasi batas menit enam puluh, sehingga terbelah ke dua jendela tumbling yang masing masing hanya berisi empat puluh lima dan lima puluh enam kejadian. Keduanya di bawah ambang enam puluh, jadi tidak ada alarm. Jendela geser menangkap seluruh ledakan dan mencapai sembilan puluh dua kejadian pada menit enam puluh empat, sehingga alarm berbunyi."),
        tb("Pelajaran dari ledakan", "Batas jendela tumbling bersifat sembarang, dan ledakan yang jatuh di batas bisa lolos. Harga jendela geser adalah komputasi dan keadaan yang lebih banyak, karena nilai harus diperbarui lebih sering. Untuk deteksi anomali yang tidak boleh melewatkan lonjakan, jendela geser biasanya sepadan dengan harganya."),
        tb("Waktu kejadian dan waktu proses", "Kejadian tidak tiba sesuai urutan terjadinya. Ada jeda jaringan, antrean, dan perangkat yang sempat luring. Karena itu kita membedakan waktu kejadian, kapan sesuatu terjadi, dari waktu proses, kapan sistem melihatnya. Agregasi yang benar memakai waktu kejadian, sehingga sistem harus memutuskan berapa lama menunggu kejadian yang terlambat."),
        CC(X3, "Kode membuat seratus ribu kejadian dengan jeda proses berdistribusi lognormal dan median dua detik. Untuk beberapa nilai toleransi, kode menghitung bagian kejadian yang terlambat melewati toleransi dan dibuang dari jendela.", "toleransi_terlambat.py"),
        tb("Membaca harga toleransi", "Median jeda dua detik, tetapi persentil sembilan puluh lima sudah sekitar empat belas detik dan persentil sembilan puluh sembilan sekitar tiga puluh tiga detik. Toleransi satu detik membuang sekitar tujuh puluh dua persen kejadian, toleransi lima detik sekitar dua puluh dua persen, toleransi tiga puluh detik sekitar satu persen, dan toleransi seratus dua puluh detik hanya sekitar tiga per sepuluh ribu."),
        tb("Pertukaran yang tak terhindarkan", "Menunggu lebih lama mengurangi kejadian yang dibuang, tetapi hasil jendela terlambat sebanyak toleransi itu. Tidak ada toleransi yang gratis: yang bisa dilakukan adalah memilihnya dari ekor distribusi jeda yang terukur, bukan dari tebakan. Kejadian yang tetap terlambat sebaiknya ditulis ke jalur koreksi, bukan lenyap."),
        tb("Ukuran batch", "Bahkan sistem stream sering memproses dalam kelompok kecil yang disebut micro-batch. Tiap panggilan memiliki biaya tetap, seperti membuka koneksi atau menulis ke disk, sehingga kelompok yang lebih besar memberi throughput lebih tinggi. Namun kelompok besar membuat kejadian menunggu sampai kelompok penuh."),
        CC(X4, "Kode memakai model biaya: sepuluh milidetik overhead per panggilan, nol koma dua milidetik per butir, dan kedatangan lima ratus butir per detik. Untuk beberapa ukuran batch kode menghitung throughput, waktu tunggu rata rata, dan latensi rata rata, lalu memastikan hasil per batch sama dengan hasil total.", "ukuran_batch.py"),
        tb("Membaca pertukaran", "Dengan ukuran satu, throughput hanya sekitar sembilan puluh delapan butir per detik, di bawah laju datang, dengan latensi sekitar sepuluh milidetik. Ukuran seratus memberi sekitar tiga ribu tiga ratus butir per detik dengan latensi sekitar seratus dua puluh sembilan milidetik. Ukuran seribu menaikkan throughput hanya sedikit lagi, tetapi latensinya sekitar seribu dua ratus milidetik, dan ukuran sepuluh ribu mendekati dua belas detik."),
        tb("Titik yang masuk akal", "Setelah throughput melewati laju datang, menambah ukuran batch hampir tidak menambah manfaat tetapi terus menambah latensi. Ukuran yang layak biasanya yang pertama menaikkan throughput di atas laju datang dengan margin aman. Hasil per batch tetap sama dengan hasil total, jadi pilihan ini hanya soal waktu, bukan kebenaran."),
        tb("Kapan batch sudah cukup", "Tidak semua fitur butuh stream. Fitur yang berubah lambat, seperti kategori favorit pelanggan selama setahun terakhir, cukup dihitung tiap malam, dan memaksanya menjadi stream hanya menambah biaya serta titik kegagalan. Aturan yang berguna: mulailah dengan batch, ukur kerugian akibat keusangan, dan pindahkan ke stream hanya fitur yang kerugiannya nyata dan bisa dinyatakan dalam angka."),
        tb("Biaya tersembunyi stream", "Pipeline stream menuntut pemantauan terus menerus, penanganan kejadian terlambat dan ganda, serta keadaan yang harus dipulihkan setelah gangguan. Biaya ini sering lebih besar daripada biaya komputasinya. Karena itu keputusan memilih stream harus membandingkan keuntungan kesegaran dengan beban operasional yang akan ditanggung tim, bukan hanya dengan kecepatan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, biaya batch memakai model hitung dengan parameter yang dipilih dan bukan pengukuran pada sistem nyata, dan angka keterlambatan bergantung pada distribusi lognormal yang diasumsikan."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih interval batch tanpa mengukur seberapa cepat fitur berubah; memakai jendela tumbling untuk deteksi lonjakan; menebak toleransi keterlambatan tanpa melihat ekor jeda; dan menaikkan ukuran batch terus setelah throughput melewati laju datang."),
        tb("Ringkasan pelajaran", "Kesegaran fitur diukur, bukan diasumsikan. Jendela geser menangkap ledakan yang lolos dari tumbling. Toleransi keterlambatan membeli kelengkapan dengan menunggu. Ukuran batch menukar throughput dengan latensi."),
        E("H2-04-1-ex1", "mudah", "Tulis fungsi `usia_rata_rata(interval)` yang mengembalikan usia rata rata fitur bila snapshot dibuat tiap `interval` menit dan pertanyaan datang merata, yaitu setengah interval.", ST("usia_rata_rata", "interval"), PX("""
assert usia_rata_rata(60) == 30.0
assert usia_rata_rata(1440) == 720.0
assert usia_rata_rata(0) == 0.0
assert usia_rata_rata(1) == 0.5
"""), "Bagi interval dengan dua.", X(A1)),
        E("H2-04-1-ex2", "mudah", "Tulis fungsi `jendela_tumbling(waktu, lebar)` yang menghitung kejadian per jendela. Kembalikan kamus dari awal jendela ke jumlah kejadian, dengan awal jendela kelipatan `lebar`.", ST("jendela_tumbling", "waktu, lebar"), PX("""
assert jendela_tumbling([0, 1, 5, 6, 11], 5) == {0: 2, 5: 2, 10: 1}
assert jendela_tumbling([], 5) == {}
assert jendela_tumbling([4], 5) == {0: 1}
assert jendela_tumbling([5], 5) == {5: 1}
"""), "Awal jendela adalah t dibagi lebar, dibulatkan ke bawah, dikali lebar.", X(A2)),
        E("H2-04-1-ex3", "sedang", "Tulis fungsi `hitung_telat(kejadian, toleransi)` untuk daftar pasangan `(waktu_kejadian, waktu_proses)`. Hitung kejadian yang selisih proses dikurangi kejadian lebih besar dari `toleransi`.", ST("hitung_telat", "kejadian, toleransi"), PX("""
assert hitung_telat([(0, 3), (1, 2), (5, 12)], 2) == 2
assert hitung_telat([], 1) == 0
assert hitung_telat([(1, 3)], 2) == 0
assert hitung_telat([(1, 4)], 2) == 1
"""), "Selisih tepat sama dengan toleransi belum dianggap terlambat.", X(A3)),
        E("H2-04-1-ex4", "menantang", "Tulis fungsi `throughput(n, overhead, per_item, ukuran)` yang mengembalikan butir per satuan waktu, dibulatkan tiga desimal. Banyak panggilan adalah `n` dibagi `ukuran` dibulatkan ke atas, total waktu adalah panggilan kali `overhead` ditambah `n` kali `per_item`, dan nol bila `n` nol.", ST("throughput", "n, overhead, per_item, ukuran"), PX("""
assert throughput(1000, 10, 1, 1) == 0.091
assert throughput(1000, 10, 1, 100) == 0.909
assert throughput(1000, 10, 1, 1000) == 0.99
assert throughput(0, 10, 1, 5) == 0.0
"""), "Pembulatan ke atas bilangan bulat dapat ditulis dengan pembagian lantai negatif.", X(A4)),
    ],
    [
        M("Memilih interval batch tanpa mengukur seberapa cepat fitur berubah.", "Ukur selisih nilai fitur terhadap kenyataan pada beberapa interval."),
        M("Memakai jendela tumbling untuk mendeteksi lonjakan.", "Pakai jendela geser agar ledakan di batas jendela tidak lolos."),
        M("Menebak toleransi keterlambatan.", "Pilih toleransi dari ekor distribusi jeda yang diukur dan jalankan jalur koreksi untuk kejadian yang tetap terlambat."),
    ],
    [
        Q("Mengapa fitur jumlah transaksi satu jam terakhir butuh snapshot yang sering?", ["Nilainya berubah cepat sehingga snapshot lama hampir selalu berbeda dari kenyataan", "Datanya sangat besar", "Modelnya rumit", "Basis datanya lambat"], 0, "Pada interval enam puluh menit sekitar tujuh puluh dua persen nilai masih salah.", hint="Seberapa cepat berubah."),
        Q("Mengapa ledakan di contoh lolos dari jendela tumbling?", ["Ledakan terbelah oleh batas menit enam puluh menjadi dua bagian di bawah ambang", "Ledakan terlalu kecil", "Jendela terlalu panjang", "Kejadian hilang"], 0, "Jendela itu berisi empat puluh lima dan lima puluh enam kejadian.", hint="Batas jendela."),
        Q("Apa yang dibayar saat toleransi keterlambatan dinaikkan?", ["Hasil jendela terlambat sebesar toleransi itu", "Akurasi turun", "Kejadian bertambah", "Memori berkurang"], 0, "Menunggu mengurangi kejadian yang dibuang tetapi menunda hasil.", hint="Menunggu."),
        Q("Mengapa ukuran batch tidak perlu terus dinaikkan setelah throughput melewati laju datang?", ["Manfaat throughput hampir habis sedangkan latensi terus naik", "Hasil menjadi salah", "Memori habis", "Overhead hilang"], 0, "Dari seribu ke sepuluh ribu throughput hampir tidak naik sedangkan latensi mendekati dua belas detik.", hint="Latensi."),
        Q("Waktu mana yang sebaiknya dipakai untuk agregasi yang benar?", ["Waktu kejadian", "Waktu proses", "Waktu tulis berkas", "Waktu server"], 0, "Waktu kejadian mencerminkan kapan sesuatu benar benar terjadi.", hint="Kapan terjadi."),
    ],
    [
        "Ukur kesegaran fitur pada beberapa interval dan hubungkan dengan seberapa cepat fitur berubah.",
        "Jendela geser menangkap lonjakan yang bisa lolos dari jendela tumbling.",
        "Toleransi keterlambatan dipilih dari ekor distribusi jeda dan menunda hasil sebesar toleransi.",
        "Ukuran batch menukar throughput dengan latensi, dan manfaatnya habis setelah melewati laju datang.",
    ],
    [],
)

l2 = lesson(
    "H2-04-2",
    "Konsistensi: skew pelatihan dan layanan, semantik pengiriman, dan keadaan inkremental",
    35,
    [
        "Mengukur akibat definisi fitur batch yang berbeda dari fitur online",
        "Membandingkan semantik pengiriman paling banyak sekali dan paling sedikit sekali",
        "Menghitung statistik secara inkremental dengan keadaan konstan",
        "Menunjukkan kebocoran akibat penggabungan yang tidak tepat waktu"
    ],
    [
        tb("Dua jalur untuk satu fitur", "Fitur yang sama sering dihitung di dua tempat: pipeline batch untuk membuat data latih, dan pipeline online untuk melayani prediksi. Bila kedua jalur memakai definisi yang sedikit berbeda, model belajar dari satu dunia dan bekerja di dunia lain. Gejala ini disebut skew antara pelatihan dan layanan."),
        CC(Y1, "Kode membuat transaksi untuk tiga ratus pengguna selama tujuh hari. Fitur online adalah jumlah nilai transaksi dalam dua puluh empat jam terakhir, sedangkan fitur batch adalah jumlah sejak tengah malam hari itu. Label nyata ditentukan oleh fitur online. Dua model regresi logistik dilatih, satu dengan fitur batch dan satu dengan fitur online, lalu keduanya dilayani dengan fitur online.", "skew_fitur.py"),
        tb("Membaca skew", "Sekitar enam puluh tiga persen baris memiliki fitur batch dan online yang berbeda lebih dari sepuluh persen. Model yang dilatih dengan fitur batch lalu dilayani dengan fitur online memprediksi probabilitas positif rata rata sekitar nol koma lima sembilan, padahal laju nyata sekitar nol koma empat tiga. Model yang konsisten memprediksi sekitar nol koma empat tiga."),
        tb("Akibatnya pada keputusan", "Log loss model dengan skew sekitar nol koma lima, sedangkan model konsisten sekitar nol koma empat. Pada ambang setengah, model dengan skew menandai sekitar enam puluh persen baris sebagai positif, padahal yang nyata hanya sekitar empat puluh tiga persen. Perhatikan bahwa urutan skor dapat tetap baik, tetapi probabilitasnya meleset, dan keputusan berbasis ambang ikut meleset."),
        tb("Cara mencegah skew", "Cara paling kuat adalah memakai satu definisi dan satu kode untuk kedua jalur, atau menurunkan data latih dari log fitur yang benar benar dilayani. Cara lain adalah membandingkan distribusi fitur latih dan layanan secara rutin, seperti pada pembahasan pemantauan nanti, sehingga perbedaan definisi terlihat sebelum merugikan."),
        tb("Semantik pengiriman", "Pada sistem terdistribusi, kejadian bisa hilang atau terkirim ulang. Semantik paling banyak sekali tidak mengulang, sehingga kejadian bisa hilang. Semantik paling sedikit sekali mengulang sampai ada konfirmasi, sehingga kejadian bisa ganda. Semantik tepat sekali, bila ada, biasanya dibangun dari paling sedikit sekali ditambah penghapusan duplikat."),
        CC(Y2, "Kode mengirim dua puluh ribu kejadian. Di setiap percobaan, lima persen pesan hilang di jalan dan sepuluh persen konfirmasi hilang. Kode membandingkan semantik tanpa pengulangan dengan semantik pengulangan sampai berhasil, lalu menghitung jumlah dengan dan tanpa penghapusan duplikat.", "semantik_pengiriman.py"),
        tb("Membaca pengiriman", "Jumlah yang benar adalah satu juta delapan puluh delapan ribu dua ratus empat. Tanpa pengulangan hanya delapan belas ribu sembilan ratus enam puluh tiga kejadian tiba, sehingga jumlahnya sekitar lima persen terlalu kecil. Dengan pengulangan, dua puluh dua ribu seratus enam puluh satu kejadian tiba, termasuk dua ribu seratus enam puluh satu ganda, sehingga jumlah mentah sekitar sebelas persen terlalu besar."),
        tb("Idempotensi", "Setelah penghapusan duplikat berdasarkan id kejadian, jumlahnya kembali tepat satu juta delapan puluh delapan ribu dua ratus empat. Inti caranya adalah membuat pemrosesan idempoten: memproses kejadian yang sama dua kali memberi hasil yang sama seperti satu kali. Tanpa id kejadian yang stabil, hal ini tidak mungkin, jadi id harus dibuat di sumber."),
        tb("Keadaan inkremental", "Stream tidak bisa menyimpan semua kejadian, sehingga banyak statistik dihitung secara inkremental dengan keadaan kecil. Rata rata dan varians dapat diperbarui satu nilai demi satu nilai dengan tiga angka saja. Statistik lain, seperti median dan persentil tinggi, tidak punya pembaruan eksak sekecil itu dan perlu pendekatan."),
        CC(Y3, "Kode menghitung rata rata dan varians dari dua ratus ribu nilai dengan pembaruan inkremental, membandingkannya dengan numpy, lalu memakai sampel reservoir seribu nilai untuk menaksir median dan persentil sembilan puluh sembilan.", "statistik_inkremental.py"),
        tb("Membaca ketepatan", "Rata rata dan varians inkremental sama dengan hasil numpy dalam ketelitian yang diperiksa, dengan keadaan hanya tiga angka dibanding dua ratus ribu nilai bila disimpan penuh. Median dari sampel seribu nilai bergeser sekitar nol koma dua dua tujuh dari median penuh, sedangkan persentil sembilan puluh sembilan menaksir sekitar seratus tiga puluh delapan dibanding seratus tiga puluh lima."),
        tb("Pelajaran dari reservoir", "Sampel kecil cukup baik untuk median, tetapi ekor distribusi dinaksir lebih kasar karena hanya sedikit nilai ekstrem yang masuk. Bila ekor penting, misalnya untuk batas keterlambatan, gunakan sketsa kuantil khusus atau sampel lebih besar, dan laporkan ketidakpastiannya."),
        tb("Kebocoran waktu", "Satu kesalahan lain berasal dari penggabungan fitur dengan label. Bila setiap pengguna digabung dengan nilai fitur terbaru, fitur itu bisa memuat kejadian yang terjadi setelah saat label ditentukan. Model tampak sangat baik di data latih dan gagal saat dipakai."),
        CC(Y4, "Kode membuat empat ribu pengguna dengan label churn pada hari keenam puluh. Keluhan sebelum hari itu hanya sedikit lebih sering pada yang akan churn, tetapi sesudahnya jauh lebih sering. Kode melatih model dengan fitur tepat waktu dan dengan fitur terbaru yang bocor, lalu membandingkan AUC uji.", "kebocoran_waktu.py"),
        tb("Membaca kebocoran", "Laju churn sekitar tiga puluh persen. Sebelum label, rata rata keluhan pengguna yang akan churn sekitar satu koma satu sembilan dibanding nol koma enam dua pada yang bertahan. Pada fitur terbaru, angkanya sekitar sepuluh koma dua enam dibanding satu koma dua tiga. AUC uji dengan gabungan tepat waktu sekitar nol koma enam lima, sedangkan dengan gabungan bocor sekitar nol koma sembilan sembilan tujuh."),
        tb("Mengapa itu menipu", "AUC hampir sempurna terasa menggembirakan, padahal ia hanya mencerminkan informasi yang tidak akan tersedia saat prediksi dibuat. Gabungan tepat waktu, yang hanya memakai nilai fitur dengan waktu tidak melebihi waktu label, memberi gambaran jujur yang jauh lebih sederhana. Setiap gabungan fitur untuk pelatihan perlu diuji dengan pertanyaan: apakah nilai ini sudah ada pada saat itu."),
        tb("Memeriksa skew di praktik", "Skew tidak selalu terlihat dari metrik model. Pemeriksaan yang murah adalah mengambil sampel kejadian, menghitung fitur dengan jalur batch dan jalur online untuk waktu yang sama, lalu membandingkan keduanya seperti pada contoh tadi. Bagian baris yang berbeda melebihi toleransi dicatat sebagai metrik, dan lonjakan pada metrik itu menjadi tanda ada perubahan definisi atau data yang terlambat."),
        tb("Pengiriman dan urutan", "Selain hilang dan ganda, kejadian juga bisa tiba tidak berurutan. Pemrosesan yang bergantung pada urutan, seperti status terakhir pengguna, harus memakai waktu kejadian atau nomor urut, bukan urutan tiba. Dengan begitu pengulangan dan keterlambatan tidak membuat status lama menimpa status baru."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan parameter yang dipilih, probabilitas hilang dan konfirmasi hilang adalah asumsi, dan bocornya fitur dibuat sengaja besar agar jelas. Pada data nyata kebocoran bisa lebih halus dan lebih sulit ditemukan."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menulis fitur dua kali dengan definisi berbeda untuk latih dan layanan; mengandalkan pengiriman paling sedikit sekali tanpa penghapusan duplikat; menyimpan semua nilai padahal statistik inkremental cukup; dan menggabungkan fitur terbaru dengan label tanpa memeriksa waktunya."),
        tb("Ringkasan pelajaran", "Skew meleset pada probabilitas dan keputusan. Pengiriman paling banyak sekali kehilangan, paling sedikit sekali menggandakan, dan idempotensi memperbaikinya. Statistik inkremental hemat tetapi tidak semua eksak. Gabungan tepat waktu mencegah kebocoran."),
        E("H2-04-2-ex1", "mudah", "Tulis fungsi `tingkat_beda(a, b, toleransi)` yang mengembalikan bagian posisi tempat selisih mutlak `a` dan `b` lebih besar dari `toleransi`, dibulatkan tiga desimal, dan `None` bila `a` kosong.", ST("tingkat_beda", "a, b, toleransi"), PX("""
assert tingkat_beda([1, 2, 3], [1, 2, 4], 0) == 0.333
assert tingkat_beda([], [], 0) is None
assert tingkat_beda([1.0], [1.05], 0.1) == 0.0
assert tingkat_beda([1], [2], 0.5) == 1.0
"""), "Pasangkan elemen dengan zip lalu hitung selisih yang melewati toleransi.", X(B1)),
        E("H2-04-2-ex2", "mudah", "Tulis fungsi `jumlah_dedup(kejadian)` untuk daftar pasangan `(id, nilai)`. Jumlahkan nilai satu kali per id, memakai kemunculan pertama.", ST("jumlah_dedup", "kejadian"), PX("""
assert jumlah_dedup([(1, 5), (1, 5), (2, 3)]) == 8
assert jumlah_dedup([]) == 0
assert jumlah_dedup([(1, 5), (1, 7)]) == 5
assert jumlah_dedup([(1, 1)] * 4) == 1
"""), "Simpan nilai pertama tiap id dalam kamus.", X(B2)),
        E("H2-04-2-ex3", "sedang", "Tulis fungsi `rata_inkremental(nilai)` yang mengembalikan daftar rata rata berjalan memakai pembaruan inkremental, yaitu rata rata baru sama dengan rata rata lama ditambah selisih nilai dengan rata rata lama dibagi jumlah nilai sejauh ini.", ST("rata_inkremental", "nilai"), PX("""
assert rata_inkremental([]) == []
assert rata_inkremental([2, 4, 6]) == [2.0, 3.0, 4.0]
assert rata_inkremental([5]) == [5.0]
assert rata_inkremental([1, 2]) == [1.0, 1.5]
"""), "Pakai enumerate dengan awal satu.", X(B3)),
        E("H2-04-2-ex4", "menantang", "Tulis fungsi `ambil_sampai(fitur, waktu_label)` untuk daftar pasangan `(waktu, nilai)` terurut. Kembalikan nilai terakhir dengan waktu tidak lebih besar dari `waktu_label`, atau `None` bila tidak ada.", ST("ambil_sampai", "fitur, waktu_label"), PX("""
f = [(1, "a"), (5, "b")]
assert ambil_sampai(f, 3) == "a"
assert ambil_sampai(f, 5) == "b"
assert ambil_sampai(f, 0) is None
assert ambil_sampai([], 4) is None
assert ambil_sampai(f, 9) == "b"
"""), "Telusuri dan simpan nilai terakhir yang memenuhi syarat waktu.", X(B4)),
    ],
    [
        M("Menulis fitur dua kali dengan definisi berbeda untuk latih dan layanan.", "Pakai satu definisi dan satu kode, atau turunkan data latih dari log fitur yang dilayani."),
        M("Memakai pengiriman paling sedikit sekali tanpa penghapusan duplikat.", "Beri id stabil di sumber dan buat pemrosesan idempoten."),
        M("Menggabungkan fitur terbaru dengan label tanpa memeriksa waktunya.", "Pakai gabungan tepat waktu yang hanya memakai nilai dengan waktu tidak melebihi waktu label."),
    ],
    [
        Q("Apa akibat utama skew pada model dengan fitur batch yang dilayani fitur online?", ["Probabilitas prediksi meleset dan keputusan berbasis ambang ikut meleset", "Model tidak bisa dijalankan", "Data hilang", "Fitur bertambah"], 0, "Rata rata prediksi sekitar nol koma lima sembilan padahal laju nyata sekitar nol koma empat tiga.", hint="Probabilitas."),
        Q("Apa kelemahan semantik paling sedikit sekali?", ["Kejadian bisa ganda sehingga jumlah mentah membengkak", "Kejadian bisa hilang", "Tidak ada konfirmasi", "Terlalu lambat"], 0, "Dua ribu seratus enam puluh satu kejadian ganda membuat jumlah sekitar sebelas persen terlalu besar.", hint="Ganda."),
        Q("Statistik mana yang tidak punya pembaruan inkremental eksak dengan keadaan kecil?", ["Median dan persentil tinggi", "Rata rata", "Jumlah", "Varians"], 0, "Rata rata dan varians dapat diperbarui dengan tiga angka, median perlu pendekatan.", hint="Ekor."),
        Q("Mengapa AUC hampir sempurna pada gabungan terbaru menipu?", ["Fitur memuat kejadian setelah waktu label yang tidak ada saat prediksi", "Model terlalu besar", "Data uji kecil", "AUC salah hitung"], 0, "Gabungan tepat waktu hanya memberi sekitar nol koma enam lima.", hint="Setelah label."),
        Q("Apa inti idempotensi?", ["Memproses kejadian yang sama dua kali memberi hasil yang sama seperti sekali", "Memproses lebih cepat", "Menghapus kejadian lama", "Menyimpan semua kejadian"], 0, "Penghapusan duplikat mengembalikan jumlah yang tepat.", hint="Dua kali sama dengan sekali."),
    ],
    [
        "Skew antara latih dan layanan meleset pada probabilitas, jadi pakai satu definisi fitur.",
        "Paling banyak sekali kehilangan, paling sedikit sekali menggandakan, dan idempotensi memperbaikinya.",
        "Rata rata dan varians dapat dihitung dengan keadaan konstan, ekor distribusi hanya dengan pendekatan.",
        "Gabungan tepat waktu mencegah kebocoran yang membuat AUC tampak sempurna.",
    ],
    [],
)

l3 = lesson(
    "H2-04-3",
    "Sketsa, antrean, memilih pemrosesan, dan memantau kesegaran",
    35,
    [
        "Menaksir jumlah unik dengan sketsa dan mengukur galatnya",
        "Menunjukkan akibat utilisasi mendekati satu pada antrean",
        "Memilih jenis pemrosesan dari latensi dan kebutuhan riwayat",
        "Memantau kesegaran dengan persentil dan pelanggaran batas"
    ],
    [
        tb("Pendekatan untuk stream", "Banyak pertanyaan stream, seperti jumlah pengguna unik hari ini, mahal bila dijawab eksak karena harus menyimpan semua id. Sketsa adalah struktur kecil yang memberi taksiran dengan galat yang dapat dikendalikan. Pelajaran ini mengukur galat itu pada satu sketsa sederhana."),
        CC(Z1, "Kode menaksir jumlah unik lima puluh ribu id dengan sketsa k nilai minimum: setiap id di hash ke bilangan antara nol dan satu, k nilai terkecil disimpan, dan taksirannya adalah k dikurangi satu dibagi nilai terkecil ke k. Kode mengulang dengan sepuluh garam hash dan mencatat galat relatif.", "sketsa_unik.py"),
        tb("Membaca galat", "Dengan hanya enam puluh empat angka tersimpan, galat relatif rata rata sekitar dua belas koma enam persen dan yang terburuk sekitar empat puluh tujuh persen. Dengan dua ratus lima puluh enam angka, rata rata sekitar enam koma tiga persen. Seribu dua puluh empat angka memberi sekitar dua koma tiga persen, dan empat ribu sembilan puluh enam angka sekitar satu persen."),
        tb("Pelajaran dari sketsa", "Memori bertambah empat kali, galat turun kira kira separuh, sesuai kebiasaan akar kuadrat. Sketsa juga tidak terpengaruh kejadian ganda, sehingga cocok untuk stream dengan pengiriman paling sedikit sekali. Harganya adalah ketidakpastian: hasilnya taksiran, dan galat terburuk bisa jauh di atas rata rata, jadi pilih k dengan memperhatikan keduanya."),
        tb("Antrean dan tekanan balik", "Setiap pipeline stream memiliki kapasitas pemrosesan. Bila kejadian datang lebih cepat dari kapasitas, antrean tumbuh tanpa batas. Bila lajunya mendekati kapasitas, antrean sudah panjang sebelum melewatinya karena kedatangan tidak merata."),
        CC(Z2, "Kode mensimulasikan satu jam dengan kapasitas seratus butir per detik dan kedatangan Poisson pada empat laju: lima puluh, sembilan puluh, sembilan puluh sembilan, dan seratus sepuluh. Kode mencatat antrean maksimum, antrean rata rata, antrean akhir, dan persentil sembilan puluh lima waktu tunggu.", "simulasi_antrean.py"),
        tb("Membaca antrean", "Pada utilisasi setengah antrean praktis tidak ada. Pada sembilan puluh persen antrean maksimum sekitar tiga puluh empat butir. Pada sembilan puluh sembilan persen antrean maksimum sekitar seratus lima puluh enam dan rata rata sekitar tiga puluh tujuh. Pada seratus sepuluh persen antrean akhir mencapai tiga puluh lima ribu tujuh ratus lima puluh butir, dan persentil sembilan puluh lima waktu tunggu sekitar tiga ratus empat puluh detik."),
        tb("Akibat bagi desain", "Sistem yang jalan dengan utilisasi hampir penuh rapuh: sedikit lonjakan membuat latensi melonjak, dan saat kapasitas terlewati ia tidak pernah pulih tanpa bantuan. Karena itu kapasitas dirancang dengan ruang cadang, dan sistem perlu tekanan balik, yaitu cara memberi tahu sumber untuk melambat atau menyimpan kelebihan di penyangga yang tahan lama."),
        tb("Memilih jenis pemrosesan", "Pilihan antara batch, micro-batch, stream, atau gabungannya dapat dimulai dari dua pertanyaan. Berapa latensi yang diperlukan, dan apakah prediksi butuh riwayat panjang selain kejadian terbaru. Latensi beberapa detik mengarah ke stream, menit sampai jam ke micro-batch, dan lebih lama ke batch."),
        CC(Z3, "Kode mendefinisikan fungsi pemilih dari latensi dalam detik dan kebutuhan riwayat, lalu menerapkannya pada lima kasus dan mencetak tabel keputusan.", "pilih_pemrosesan.py"),
        tb("Membaca tabel keputusan", "Skor penipuan kartu saat pembayaran butuh latensi satu detik dan riwayat, sehingga hibrida: stream untuk kejadian terbaru dan batch untuk riwayat panjang. Email rekomendasi harian cukup batch. Dasbor operasional dengan latensi satu menit cocok dengan micro-batch. Deteksi anomali sensor dalam dua detik tanpa riwayat adalah stream murni. Pelatihan ulang mingguan adalah batch meski butuh riwayat."),
        tb("Aturan hanyalah titik awal", "Ambang lima detik dan satu jam di fungsi itu adalah pilihan untuk contoh, bukan standar. Keputusan nyata memperhitungkan biaya, kemampuan tim, dan akibat kesalahan. Namun bertanya tentang latensi dan riwayat lebih dulu mencegah memilih stream hanya karena terdengar modern."),
        tb("Memantau kesegaran", "Pipeline yang berjalan masih bisa memberi data usang. Kesegaran dipantau dengan mengukur jeda antara waktu kejadian dan waktu data tersedia, dan melaporkannya sebagai persentil serta bagian yang melewati batas, bukan hanya rata rata."),
        CC(Z4, "Kode membuat sehari data jeda dengan empat ribu kejadian per jam. Pada jam empat belas, empat puluh persen kejadian mendapat tambahan jeda tiga ratus detik. Kode menghitung median, rata rata, persentil sembilan puluh sembilan, bagian yang melewati enam puluh detik per jam, dan jam yang ditandai oleh aturan lima persen.", "pantau_kesegaran.py"),
        tb("Membaca pemantauan", "Median jeda sekitar delapan detik, tetapi rata rata sekitar enam belas detik dan persentil sembilan puluh sembilan sekitar tiga ratus enam detik. Seharian hanya sekitar dua koma dua persen kejadian melewati enam puluh detik, namun pada jam empat belas angkanya sekitar empat puluh persen, sedangkan jam jam lain sekitar setengah persen. Aturan lima persen menandai persis satu jam."),
        tb("Mengapa persentil dan bukan rata rata", "Rata rata dan median menyembunyikan insiden pada sebagian kecil kejadian. Rata rata bergeser tetapi tidak jelas kapan, sedangkan bagian yang melewati batas per jam langsung menunjuk jam bermasalah. Tanpa insiden, bagian melewati batas hanya sekitar setengah persen, sehingga ambang lima persen memberi ruang tanpa alarm palsu pada contoh ini."),
        tb("Sketsa lain yang berguna", "Jumlah unik hanyalah satu contoh. Ada sketsa untuk frekuensi butir yang sering muncul, untuk keanggotaan himpunan dengan galat satu arah, dan untuk kuantil. Semuanya memakai prinsip yang sama: menukar ketepatan dengan memori tetap yang tidak tumbuh bersama data. Sebelum memakainya, tulis galat yang bisa diterima, ukur pada data sampel, dan simpan hasil eksak sesekali dari jalur batch sebagai pembanding."),
        tb("Koreksi dengan jalur batch", "Pola yang sering dipakai pada sistem hibrida adalah membiarkan stream memberi taksiran cepat, lalu jalur batch menghitung ulang nilai eksak dan menimpanya. Pengguna mendapat jawaban segera, dan angka akhir tetap benar. Syaratnya adalah kedua jalur memakai definisi yang sama, atau skew yang dibahas di pelajaran sebelumnya muncul kembali dalam bentuk lain."),
        tb("Ambang peringatan", "Ambang lima persen pada contoh dipilih dengan melihat bahwa kondisi normal hanya menghasilkan sekitar setengah persen pelanggaran. Pada sistem nyata ambang diturunkan dari data historis dan disesuaikan bila terlalu sering menimbulkan alarm palsu. Alarm yang terlalu sering diabaikan orang, dan alarm yang diabaikan sama buruknya dengan tidak ada alarm."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, kapasitas dan laju pada antrean dipilih untuk contoh dan antrean nyata memiliki banyak tahap, insiden dibuat sengaja besar, dan tabel keputusan hanya lima kasus."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menyimpan semua id padahal sketsa cukup; menjalankan sistem dengan utilisasi mendekati penuh; memilih stream tanpa menimbang biaya operasional; dan memantau kesegaran dengan rata rata saja."),
        tb("Ringkasan pelajaran", "Sketsa menukar ketepatan dengan memori. Utilisasi mendekati satu membuat antrean meledak. Latensi dan kebutuhan riwayat memilih jenis pemrosesan. Persentil dan bagian pelanggaran batas menunjuk insiden kesegaran."),
        E("H2-04-3-ex1", "mudah", "Tulis fungsi `antrean_stabil(laju_datang, kapasitas)` yang mengembalikan `\"stabil\"` bila laju datang lebih kecil dari kapasitas, dan `\"tidak stabil\"` selain itu.", ST("antrean_stabil", "laju_datang, kapasitas"), PX("""
assert antrean_stabil(5, 10) == "stabil"
assert antrean_stabil(10, 10) == "tidak stabil"
assert antrean_stabil(11, 10) == "tidak stabil"
assert antrean_stabil(0, 10) == "stabil"
"""), "Bandingkan dengan tanda lebih kecil tegas.", X(C1)),
        E("H2-04-3-ex2", "mudah", "Tulis fungsi `pelanggaran_sla(jeda, batas)` yang mengembalikan bagian nilai pada `jeda` yang lebih besar dari `batas`, dibulatkan tiga desimal, dan `None` bila daftar kosong.", ST("pelanggaran_sla", "jeda, batas"), PX("""
assert pelanggaran_sla([1, 2, 100], 60) == 0.333
assert pelanggaran_sla([], 60) is None
assert pelanggaran_sla([60], 60) == 0.0
assert pelanggaran_sla([61, 62], 60) == 1.0
"""), "Nilai yang sama dengan batas belum melanggar.", X(C2)),
        E("H2-04-3-ex3", "sedang", "Tulis fungsi `pilih_pemrosesan(latensi_detik, perlu_riwayat)`. Bila latensi paling lama lima detik kembalikan `\"hibrida\"` jika perlu riwayat dan `\"stream\"` jika tidak. Bila latensi paling lama tiga ribu enam ratus detik kembalikan `\"micro-batch\"`. Selain itu kembalikan `\"batch\"`.", ST("pilih_pemrosesan", "latensi_detik, perlu_riwayat"), PX("""
assert pilih_pemrosesan(1, False) == "stream"
assert pilih_pemrosesan(1, True) == "hibrida"
assert pilih_pemrosesan(600, False) == "micro-batch"
assert pilih_pemrosesan(86400, False) == "batch"
assert pilih_pemrosesan(86400, True) == "batch"
assert pilih_pemrosesan(3600, True) == "micro-batch"
"""), "Periksa ambang dari yang terkecil.", X(C3)),
        E("H2-04-3-ex4", "menantang", "Tulis fungsi `persentil(nilai, p)` dengan metode peringkat terdekat: urutkan nilai, ambil indeks `ceil(p / 100 * n)` dikurangi satu, dan kembalikan `None` bila daftar kosong.", ST("persentil", "nilai, p"), PX("""
assert persentil([1, 2, 3, 4], 50) == 2
assert persentil([1, 2, 3, 4], 100) == 4
assert persentil([], 50) is None
assert persentil([5], 95) == 5
assert persentil(list(range(1, 11)), 95) == 10
"""), "Pembulatan ke atas dapat ditulis dengan pembagian lantai negatif.", X(C4)),
    ],
    [
        M("Menyimpan semua id padahal sketsa cukup untuk jumlah unik.", "Pakai sketsa dan pilih ukurannya dengan memperhatikan galat rata rata dan terburuk."),
        M("Menjalankan pipeline dengan utilisasi mendekati penuh.", "Sisakan kapasitas cadang dan sediakan tekanan balik."),
        M("Memantau kesegaran hanya dengan rata rata.", "Laporkan persentil dan bagian yang melewati batas per jam."),
    ],
    [
        Q("Apa yang terjadi pada galat sketsa saat memori dinaikkan empat kali?", ["Galat turun kira kira separuh", "Galat hilang", "Galat naik", "Tidak berubah"], 0, "Galat rata rata turun dari sekitar enam koma tiga persen ke dua koma tiga persen lalu ke sekitar satu persen.", hint="Akar kuadrat."),
        Q("Mengapa utilisasi sembilan puluh sembilan persen berbahaya?", ["Kedatangan tidak merata sehingga antrean sudah panjang sebelum kapasitas terlewati", "Kapasitas habis seketika", "Data hilang", "Model rusak"], 0, "Antrean maksimum sekitar seratus lima puluh enam pada contoh itu.", hint="Tidak merata."),
        Q("Kasus mana yang paling cocok dengan jenis hibrida?", ["Skor penipuan saat pembayaran yang butuh kejadian terbaru dan riwayat panjang", "Email harian", "Pelatihan mingguan", "Dasbor menit"], 0, "Stream untuk kejadian terbaru dan batch untuk riwayat.", hint="Dua kebutuhan."),
        Q("Mengapa persentil lebih baik dari rata rata untuk pemantauan kesegaran?", ["Insiden pada sebagian kecil kejadian terlihat jelas pada persentil dan bagian pelanggaran", "Persentil lebih mudah dihitung", "Rata rata salah", "Persentil lebih kecil"], 0, "Jam empat belas menunjukkan sekitar empat puluh persen melewati batas.", hint="Sebagian kecil."),
        Q("Mengapa sketsa cocok untuk stream dengan kejadian ganda?", ["Id ganda menghasilkan hash yang sama sehingga tidak mengubah taksiran", "Sketsa menghapus kejadian ganda lewat konfirmasi", "Sketsa selalu eksak", "Sketsa menyimpan semua id"], 0, "Nilai minimum yang sama tidak bertambah saat id yang sama masuk lagi.", hint="Hash sama."),
    ],
    [
        "Sketsa menukar ketepatan dengan memori dan galatnya turun kira kira separuh tiap memori naik empat kali.",
        "Utilisasi mendekati satu membuat antrean meledak, jadi sisakan kapasitas cadang.",
        "Latensi dan kebutuhan riwayat memilih batch, micro-batch, stream, atau hibrida.",
        "Pantau kesegaran dengan persentil dan bagian pelanggaran batas per jam.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 2"}]
write_module("H2", 4, "Batch dan stream", 105, [
    "Mengukur kesegaran fitur dan memilih jendela serta toleransi keterlambatan",
    "Menjelaskan skew, semantik pengiriman, dan kebocoran waktu dengan angka",
    "Memilih jenis pemrosesan dan memantau kesegaran dengan persentil"
], [l1, l2, l3], video, REF)
