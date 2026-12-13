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

X1 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("latensi satu layanan berasal dari campuran: sembilan puluh delapan persen permintaan lognormal dengan median dua puluh milidetik dan dua persen sepuluh kali lebih lambat, ukuran rata rata, median, persentil sembilan lima dan sembilan sembilan, dan porsi di atas seratus milidetik, tiga ratus ribu permintaan, parameter adalah asumsi saya")\nr = np.random.default_rng(0)\nn = 300000\nlat = r.lognormal(math.log(20), 0.3, n)\nlat = np.where(r.random(n) < 0.02, lat * 10, lat)\nprint("rata rata", round(float(lat.mean()), 1), "median", round(float(np.median(lat)), 1), "p95", round(float(np.percentile(lat, 95)), 1), "p99", round(float(np.percentile(lat, 99)), 1), "porsi di atas seratus", round(float((lat > 100).mean()), 4))\nprint("kipas keluar: satu permintaan pengguna memanggil n layanan serupa secara paralel dan menunggu yang paling lambat")\nprint("n | median | persentil sembilan sembilan | porsi di atas seratus")\nfor k in (1, 10, 50, 100):\n    m = np.where(r.random((20000, k)) < 0.02, r.lognormal(math.log(20), 0.3, (20000, k)) * 10, r.lognormal(math.log(20), 0.3, (20000, k))).max(axis=1)\n    print(k, round(float(np.median(m)), 1), round(float(np.percentile(m, 99)), 1), round(float((m > 100).mean()), 3))\n'
X2 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("model biaya per kelompok: waktu satu kelompok sama dengan biaya tetap a milidetik ditambah c milidetik per butir, a lima dan c nol koma dua adalah asumsi saya, throughput dalam butir per detik dan latensi kelompok")\na, c = 5.0, 0.2\nprint("ukuran kelompok | latensi kelompok ms | throughput butir per detik")\nfor b in (1, 8, 32, 128, 512):\n    t = a + c * b\n    print(b, round(t, 1), round(b / t * 1000, 1))\nprint("batas atas throughput kapan b menuju tak hingga", round(1000 / c, 1))\n'
X3 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("antrean satu server dengan kedatangan Poisson dan layanan eksponensial rata rata sepuluh milidetik, simulasi rekursi Lindley seratus ribu permintaan, latensi total rata rata dan persentil sembilan lima lawan utilisasi, bandingkan dengan teori satu per mu dikurangi lambda")\nr = np.random.default_rng(0)\nn = 200000\nmu = 100.0\nprint("utilisasi | simulasi rata rata ms | teori rata rata ms | simulasi p95 ms")\nfor rho in (0.5, 0.7, 0.9, 0.95):\n    lam = rho * mu\n    ia = r.exponential(1 / lam, n); sv = r.exponential(1 / mu, n)\n    arr = np.cumsum(ia)\n    w = np.zeros(n); \n    for i in range(1, n):\n        w[i] = max(0.0, w[i - 1] + sv[i - 1] - ia[i])\n    soj = (w + sv) * 1000\n    print(rho, round(float(soj.mean()), 1), round(1000 / (mu - lam), 1), round(float(np.percentile(soj, 95)), 1))\n'
X4 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("hukum Little: jumlah rata rata permintaan dalam sistem sama dengan laju kedatangan dikali waktu rata rata dalam sistem, diperiksa pada antrean satu server dengan utilisasi nol koma delapan, laju delapan puluh per detik")\nr = np.random.default_rng(0)\nn = 100000\nlam, mu = 80.0, 100.0\nia = r.exponential(1 / lam, n); sv = r.exponential(1 / mu, n)\narr = np.cumsum(ia)\nsel = np.zeros(n); w = 0.0\ndep = np.zeros(n)\nfor i in range(n):\n    start = arr[i] if i == 0 else max(arr[i], dep[i - 1])\n    dep[i] = start + sv[i]\nsoj = dep - arr\nT = arr[-1]\nt = np.linspace(T * 0.1, T * 0.9, 20000)\nL = np.searchsorted(arr, t, side="right") - np.searchsorted(dep, t, side="right")\nprint("laju kedatangan terukur", round(n / T, 2))\nprint("waktu rata rata dalam sistem detik", round(float(soj.mean()), 4))\nprint("jumlah rata rata dalam sistem terukur", round(float(L.mean()), 3))\nprint("laju dikali waktu", round(n / T * float(soj.mean()), 3))\n'
Y1 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("antrean dengan c server paralel, kedatangan empat ratus per detik, tiap server melayani rata rata seratus per detik, simulasi seratus ribu permintaan, utilisasi per server, rata rata dan persentil sembilan lima latensi total untuk c lima, enam, delapan, dan sepuluh")\nr = np.random.default_rng(0)\nn = 100000\nlam, mu = 400.0, 100.0\nprint("server | utilisasi | rata rata ms | p95 ms")\nia = r.exponential(1 / lam, n); sv = r.exponential(1 / mu, n)\narr = np.cumsum(ia)\nfor c in (5, 6, 8, 10):\n    free = [0.0] * c; heapq.heapify(free)\n    soj = np.zeros(n)\n    for i in range(n):\n        f = heapq.heappop(free)\n        st = max(arr[i], f)\n        d = st + sv[i]\n        heapq.heappush(free, d)\n        soj[i] = d - arr[i]\n    print(c, round(lam / (c * mu), 3), round(float(soj.mean() * 1000), 1), round(float(np.percentile(soj, 95) * 1000), 1))\n'
Y2 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("penskalaan otomatis dengan jeda: laju kedatangan naik dari tiga ratus ke enam ratus per detik pada detik seratus, tiap server melayani seratus per detik, mulai dengan lima server, kebijakan menambah server sampai utilisasi di bawah nol koma tujuh setelah jeda D detik sejak utilisasi melewati nol koma delapan, model fluida per detik, antrean maksimum dan jumlah detik dengan waktu tunggu di atas dua ratus milidetik")\nprint("jeda D | antrean maksimum | detik dengan tunggu di atas dua ratus ms")\nfor D in (0, 30, 120):\n    servers = 5; backlog = 0.0; mx = 0.0; telat = 0; lewat = None\n    for t in range(400):\n        lam = 300.0 if t < 100 else 600.0\n        cap = servers * 100.0\n        backlog = max(0.0, backlog + lam - cap)\n        if backlog / cap > 0.2:\n            telat += 1\n        mx = max(mx, backlog)\n        if lam / cap > 0.8 and lewat is None:\n            lewat = t\n        if lewat is not None and t >= lewat + D and lam / (servers * 100.0) > 0.7:\n            servers = math.ceil(lam / 70.0)\n    print(D, round(mx, 1), telat)\n'
Y3 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("beban coba ulang: kapasitas server seratus per tik, beban dasar delapan puluh permintaan baru per tik, kapasitas turun ke enam puluh pada tik lima sampai empat belas, permintaan yang tidak terlayani dicoba ulang pada tik berikutnya sampai r kali lalu dibuang, porsi permintaan baru yang akhirnya terlayani dan beban tertinggi yang ditawarkan ke server, dua puluh lima tik, semua permintaan pada satu tik terlayani dengan peluang sama")\nprint("r maksimum coba ulang | porsi terlayani | beban tertinggi")\nfor rmax in (0, 1, 3):\n    level = [0.0] * (rmax + 1)\n    ok = 0.0; tot = 0.0; peak = 0.0\n    for t in range(25):\n        cap = 60.0 if 5 <= t < 15 else 100.0\n        level[0] = 80.0\n        offered = sum(level)\n        peak = max(peak, offered)\n        frac = min(1.0, cap / offered)\n        ok += offered * frac\n        tot += 80.0\n        nxt = [0.0] * (rmax + 1)\n        for i in range(rmax):\n            nxt[i + 1] = level[i] * (1 - frac)\n        level = nxt\n    print(rmax, round(ok / tot, 3), round(peak, 1))\n'
Y4 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("permintaan cadangan: kirim salinan permintaan bila jawaban belum datang setelah h milidetik dan pakai yang lebih dulu, waktu layanan campuran dengan dua persen sepuluh kali lebih lambat, persentil sembilan sembilan dan tambahan beban untuk h empat puluh, tiga puluh, dan dua puluh lima milidetik, tanpa efek antrean")\nr = np.random.default_rng(0)\nn = 300000\ndef layan(m):\n    x = r.lognormal(math.log(20), 0.3, m)\n    return np.where(r.random(m) < 0.02, x * 10, x)\na = layan(n); b = layan(n)\nprint("tanpa cadangan p99", round(float(np.percentile(a, 99)), 1), "p50", round(float(np.median(a)), 1))\nprint("h ms | p99 ms | p50 ms | porsi permintaan yang mengirim salinan")\nfor h in (40, 30, 25):\n    kirim = a > h\n    lat = np.where(kirim, np.minimum(a, h + b), a)\n    print(h, round(float(np.percentile(lat, 99)), 1), round(float(np.median(lat)), 1), round(float(kirim.mean()), 4))\n'
Z1 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pengaruh ragam waktu layanan: satu server, utilisasi nol koma delapan, rata rata layanan sepuluh milidetik tetap, waktu layanan lognormal dengan sigma nol, satu, dan satu koma lima, rata rata dan persentil sembilan lima latensi total, dua ratus ribu permintaan")\nr = np.random.default_rng(0)\nn = 200000\nmean_s = 0.010; lam = 80.0\nprint("sigma | ragam kuadrat koefisien | rata rata ms | p95 ms")\nia = r.exponential(1 / lam, n)\nfor sg in (0.0, 1.0, 1.5):\n    if sg == 0:\n        sv = np.full(n, mean_s)\n    else:\n        sv = r.lognormal(math.log(mean_s) - sg * sg / 2, sg, n)\n    w = np.zeros(n)\n    for i in range(1, n):\n        w[i] = max(0.0, w[i - 1] + sv[i - 1] - ia[i])\n    soj = (w + sv) * 1000\n    print(sg, round(float(sv.var() / sv.mean() ** 2), 2), round(float(soj.mean()), 1), round(float(np.percentile(soj, 95)), 1))\n'
Z2 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pemborosan padding: dua belas ribu teks dengan panjang lognormal, kelompok berisi tiga puluh dua teks dan semua teks dalam kelompok diisi sampai panjang terpanjang, rasio token terhitung terhadap token nyata untuk urutan acak, urutan menurut panjang, dan satu per seratus ember panjang")\nr = np.random.default_rng(0)\nL = np.maximum(1, r.lognormal(math.log(50), 0.8, 12000).astype(int))\ndef rasio(x, b=32):\n    tot = 0\n    for i in range(0, len(x), b):\n        ch = x[i:i + b]\n        tot += max(ch) * len(ch)\n    return tot / x.sum()\nprint("rata rata panjang", round(float(L.mean()), 1), "maksimum", int(L.max()))\nprint("acak", round(float(rasio(L)), 3))\nprint("diurut menurut panjang", round(float(rasio(np.sort(L))), 3))\nidx = r.permutation(len(L))\nember = []\nfor lo in range(0, 4000, 25):\n    pass\nbins = np.digitize(L, np.percentile(L, np.linspace(0, 100, 101)[1:-1]))\nhasil = np.concatenate([L[bins == k] for k in range(100)])\nprint("seratus ember panjang", round(float(rasio(hasil)), 3))\n'
Z3 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("awal dingin: instance dimatikan bila tidak ada permintaan selama T menit, permintaan yang datang sesudah jeda lebih dari T menit mengalami awal dingin, kedatangan Poisson dengan laju lambda per menit, seratus ribu permintaan, porsi awal dingin terukur lawan e pangkat minus lambda kali T")\nr = np.random.default_rng(0)\nprint("lambda per menit | T menit | terukur | teori")\nfor lam, T in ((0.2, 5), (1.0, 5), (5.0, 5), (1.0, 1), (0.1, 5)):\n    gap = r.exponential(1 / lam, 100000)\n    print(lam, T, round(float((gap > T).mean()), 4), round(math.exp(-lam * T), 4))\n'
Z4 = '\nimport math\nimport heapq\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("anggaran latensi: tiga tahap berurutan dengan waktu lognormal, ambil fitur median sepuluh sigma nol koma lima, model median dua puluh sigma nol koma tiga, pasca proses median lima sigma nol koma empat, persentil sembilan sembilan jumlah lawan jumlah persentil sembilan sembilan, dua ratus ribu permintaan")\nr = np.random.default_rng(0)\nn = 200000\nst = [r.lognormal(math.log(m), s, n) for m, s in ((10, 0.5), (20, 0.3), (5, 0.4))]\ntot = st[0] + st[1] + st[2]\np = [float(np.percentile(x, 99)) for x in st]\nprint("p99 tiap tahap", *[round(x, 1) for x in p])\nprint("jumlah p99 tahap", round(sum(p), 1))\nprint("p99 jumlah", round(float(np.percentile(tot, 99)), 1))\nprint("p50 jumlah", round(float(np.median(tot)), 1))\n'

A1 = """
import math
def persentil(x, q):
    if not x:
        return None
    s = sorted(x)
    i = max(0, math.ceil(q / 100 * len(s)) - 1)
    return s[min(i, len(s) - 1)]
"""
A2 = """
def throughput(b, a, c):
    return round(b / (a + b * c) * 1000, 1)
"""
A3 = """
def utilisasi(lam, mu):
    if mu <= 0:
        return None
    return round(lam / mu, 4)
"""
A4 = """
def sojourn_mm1(lam, mu):
    if lam >= mu:
        return None
    return round(1 / (mu - lam), 4)
"""
B1 = """
def little(lam, w):
    return round(lam * w, 4)
"""
B2 = """
def peluang_lambat_fanout(p, n):
    return round(1 - (1 - p) ** n, 4)
"""
B3 = """
import math
def server_minimum(lam, mu, rho_maks):
    return math.ceil(lam / (mu * rho_maks))
"""
B4 = """
def sisa_backlog(arus, kapasitas):
    out = []
    b = 0
    for a in arus:
        b = max(0, b + a - kapasitas)
        out.append(b)
    return out
"""
C1 = """
def rasio_padding(panjang, ukuran_batch):
    if not panjang:
        return 1.0
    tot = 0
    for i in range(0, len(panjang), ukuran_batch):
        ch = panjang[i:i + ukuran_batch]
        tot += max(ch) * len(ch)
    return round(tot / sum(panjang), 4)
"""
C2 = """
import math
def peluang_cold(lam, t):
    return round(math.exp(-lam * t), 4)
"""
C3 = """
def beban_coba_ulang(lam, r, p_gagal):
    return round(lam * sum(p_gagal ** i for i in range(r + 1)), 4)
"""
C4 = """
def anggaran_tahap(slo, bobot):
    total = sum(bobot)
    return [round(slo * b / total, 2) for b in bobot]
"""

l1 = lesson(
    "H6-04-1",
    "Latensi dan throughput: persentil, kipas keluar, kelompok, antrean satu server, dan hukum Little",
    35,
    [
        "Menjelaskan mengapa persentil lebih informatif daripada rata rata untuk latensi",
        "Menghitung efek kipas keluar pada ekor latensi",
        "Membaca hubungan antara ukuran kelompok, latensi, dan throughput",
        "Memakai teori antrean dasar dan hukum Little untuk memperkirakan latensi pada beban tertentu"
    ],
    [
        tb("Dua ukuran berbeda", "Latensi adalah waktu yang dibutuhkan satu permintaan dari dikirim sampai dijawab. Throughput adalah jumlah permintaan yang dapat dilayani per satuan waktu. Keduanya terkait tetapi tidak sama: sistem dapat punya throughput tinggi dan latensi buruk, misalnya bila ia menahan permintaan untuk dikelompokkan. Pelajaran ini mengukur keduanya pada simulasi, dan menjelaskan mengapa ekor latensi, bukan rata rata, yang menentukan pengalaman pengguna."),
        tb("Rata rata menyembunyikan ekor", "Latensi hampir tidak pernah simetris. Sebagian kecil permintaan sangat lambat karena antrean, pengumpulan sampah, cache yang dingin, atau perangkat yang sibuk. Rata rata ikut tertarik oleh permintaan lambat itu tetapi tidak menunjukkannya. Karena itu latensi dilaporkan sebagai persentil: median untuk pengalaman tipikal dan persentil sembilan lima atau sembilan sembilan untuk pengalaman terburuk yang masih sering terjadi."),
        CC(X1, "Kode membangkitkan tiga ratus ribu latensi dari campuran: sembilan puluh delapan persen berdistribusi lognormal dengan median dua puluh milidetik, dan dua persen sepuluh kali lebih lambat. Dihitung rata rata, median, persentil sembilan lima, persentil sembilan sembilan, dan porsi di atas seratus milidetik. Lalu satu permintaan pengguna memanggil n layanan serupa secara paralel dan menunggu yang paling lambat, untuk n satu, sepuluh, lima puluh, dan seratus. Semua parameter adalah asumsi saya.", "persentil_kipas.py"),
        tb("Membaca persentil", "Rata rata sekitar dua puluh empat koma tujuh milidetik, median sekitar dua puluh koma dua, persentil sembilan lima sekitar tiga puluh lima koma nol, dan persentil sembilan sembilan sekitar seratus sembilan puluh sembilan koma empat. Sekitar satu koma sembilan tujuh persen permintaan melewati seratus milidetik."),
        tb("Membaca kipas keluar", "Dengan satu layanan, median sekitar dua puluh koma satu dan persentil sembilan sembilan sekitar seratus sembilan puluh tujuh koma tiga, dan sekitar dua persen melewati seratus. Dengan sepuluh layanan, median sekitar tiga puluh tiga, persentil sembilan sembilan sekitar tiga ratus tiga puluh dua koma tujuh, dan sekitar delapan belas koma tujuh persen melewati seratus. Dengan lima puluh layanan, median sekitar seratus tujuh puluh dua dan sekitar enam puluh tiga koma dua persen melewati seratus. Dengan seratus layanan, median sekitar dua ratus dua puluh enam koma enam dan sekitar delapan puluh enam koma lima persen melewati seratus."),
        tb("Arti persentil dan kipas keluar", "Persentil sembilan sembilan hampir sepuluh kali median, sedangkan rata rata hanya sekitar dua puluh dua persen di atas median. Sistem yang hanya memantau rata rata tidak melihat satu dari lima puluh permintaan yang lambat. Pada kipas keluar, peluang paling tidak satu panggilan lambat adalah satu dikurangi peluang semuanya cepat, yaitu sekitar nol koma delapan enam tujuh untuk seratus layanan dari dua persen per layanan, sesuai dengan simulasi. Jadi layanan yang tampak jarang lambat dapat membuat permintaan gabungan hampir selalu lambat."),
        tb("Kelompok dan throughput", "Menjalankan model pada kelompok biasanya meningkatkan throughput karena biaya tetap per panggilan dibagi ke banyak butir. Harganya adalah latensi tiap kelompok yang lebih panjang, sehingga ukuran kelompok adalah kompromi antara dua ukuran itu."),
        CC(X2, "Kode memakai model biaya sederhana: waktu satu kelompok sama dengan lima milidetik tetap ditambah nol koma dua milidetik per butir. Dihitung latensi kelompok dan throughput untuk ukuran satu, delapan, tiga puluh dua, seratus dua puluh delapan, dan lima ratus dua belas. Angka a dan c adalah asumsi saya, bukan pengukuran model nyata.", "kelompok_throughput.py"),
        tb("Membaca kelompok", "Ukuran satu memberi latensi sekitar lima koma dua milidetik dan throughput sekitar seratus sembilan puluh dua koma tiga butir per detik. Ukuran delapan memberi sekitar enam koma enam dan seribu dua ratus dua belas. Ukuran tiga puluh dua memberi sekitar sebelas koma empat dan dua ribu delapan ratus tujuh. Ukuran seratus dua puluh delapan memberi sekitar tiga puluh koma enam dan empat ribu seratus delapan puluh tiga. Ukuran lima ratus dua belas memberi sekitar seratus tujuh koma empat dan empat ribu tujuh ratus enam puluh tujuh. Batas atas throughput sama dengan lima ribu."),
        tb("Arti kelompok", "Dari satu ke tiga puluh dua butir, throughput naik sekitar empat belas kali sementara latensi kelompok hanya naik sedikit lebih dari dua kali. Dari seratus dua puluh delapan ke lima ratus dua belas, throughput hanya naik sekitar empat belas persen sedangkan latensi naik hampir tiga setengah kali. Karena itu ada titik di mana kelompok lebih besar hanya memperlambat. Bentuk linear model biaya ini hanya pendekatan, dan kurva nyata bergantung pada perangkat keras dan model."),
        tb("Antrean satu server", "Latensi sebenarnya mencakup waktu menunggu dalam antrean. Untuk satu server dengan kedatangan acak Poisson dan layanan eksponensial, waktu rata rata dalam sistem sama dengan satu dibagi selisih laju layanan dan laju kedatangan. Bila laju kedatangan mendekati laju layanan, penyebutnya menuju nol dan latensi meledak."),
        CC(X3, "Kode mensimulasikan satu server dengan layanan eksponensial rata rata sepuluh milidetik, sehingga laju layanan seratus per detik, dua ratus ribu permintaan, dengan utilisasi nol koma lima, nol koma tujuh, nol koma sembilan, dan nol koma sembilan lima. Waktu dalam sistem dihitung dengan rekursi Lindley dan dibandingkan dengan rumus teori.", "antrean_satu_server.py"),
        tb("Membaca antrean", "Pada utilisasi nol koma lima simulasi memberi rata rata sekitar dua puluh koma dua milidetik lawan teori dua puluh, dan persentil sembilan lima sekitar enam puluh koma sembilan. Pada nol koma tujuh sekitar tiga puluh tiga koma tiga lawan tiga puluh tiga koma tiga, dan persentil sembilan lima sekitar sembilan puluh sembilan koma enam. Pada nol koma sembilan sekitar seratus dua lawan seratus, dan persentil sembilan lima sekitar tiga ratus empat koma sembilan. Pada nol koma sembilan lima sekitar seratus sembilan puluh sembilan koma tujuh lawan dua ratus, dan persentil sembilan lima sekitar lima ratus sembilan puluh satu koma lima."),
        tb("Arti antrean", "Dari utilisasi nol koma lima ke nol koma sembilan rata rata naik sekitar lima kali, dan dari nol koma sembilan ke nol koma sembilan lima naik dua kali lagi. Simulasi cocok dengan teori dalam sekitar dua persen. Karena latensi naik sangat tajam pada utilisasi tinggi, sistem yang berjalan di dekat kapasitas penuh tidak punya cadangan untuk lonjakan. Banyak tim memilih utilisasi sekitar separuh sampai tujuh puluh persen demi ekor latensi yang terkendali."),
        tb("Hukum Little", "Hukum Little menghubungkan tiga besaran pada sistem yang stabil: jumlah rata rata permintaan dalam sistem sama dengan laju kedatangan dikali waktu rata rata dalam sistem. Hukum ini tidak bergantung pada distribusi kedatangan atau layanan, sehingga berguna untuk memperkirakan konkurensi yang harus ditangani."),
        CC(X4, "Kode mensimulasikan seratus ribu permintaan pada satu server dengan laju kedatangan delapan puluh per detik dan laju layanan seratus per detik. Dihitung laju kedatangan terukur, waktu rata rata dalam sistem, jumlah rata rata permintaan dalam sistem pada dua puluh ribu titik waktu, dan hasil kali laju dengan waktu.", "hukum_little.py"),
        tb("Membaca hukum Little", "Laju kedatangan terukur sekitar delapan puluh koma dua dua per detik dan waktu rata rata dalam sistem sekitar nol koma nol lima dua satu detik. Jumlah rata rata dalam sistem yang dihitung langsung sekitar empat koma satu satu sembilan, sedangkan laju dikali waktu sekitar empat koma satu tujuh enam."),
        tb("Arti hukum Little", "Kedua angka berbeda sekitar satu setengah persen, selisih yang wajar untuk pengukuran pada rentang waktu hingga dan efek tepi. Dengan hukum ini kita dapat memperkirakan: bila layanan menerima seribu permintaan per detik dan tiap permintaan rata rata berada dalam sistem lima puluh milidetik, rata rata ada lima puluh permintaan sedang diproses. Angka itu menentukan jumlah utas, koneksi, atau memori yang harus tersedia."),
        tb("Menentukan batas latensi", "Batas latensi yang masuk akal berasal dari produk, bukan dari kemampuan sistem. Pertanyaannya adalah berapa lama pengguna mau menunggu, dan berapa persen permintaan boleh melewatinya. Kalimat seperti sembilan puluh sembilan persen permintaan selesai dalam dua ratus milidetik adalah tujuan yang dapat diukur dan dipantau, berbeda dari kalimat bahwa sistem harus cepat."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan semua parameter adalah asumsi saya. Model biaya kelompok adalah garis lurus sederhana. Teori antrean memakai kedatangan Poisson dan layanan eksponensial, padahal lalu lintas nyata sering berkelompok. Tidak ada waktu nyata yang diukur."),
        E("H6-04-1-ex1", "mudah", "Tulis fungsi `persentil(x, q)` yang mengurutkan `x` dan mengembalikan nilai pada peringkat terdekat: indeks `ceil(q / 100 * len(x)) - 1` dengan batas bawah nol. Kembalikan `None` bila daftar kosong.", ST("persentil", "x, q"), PX("""
assert persentil(list(range(1, 11)), 50) == 5
assert persentil(list(range(1, 11)), 95) == 10
assert persentil([5], 99) == 5
assert persentil([], 50) is None
assert persentil([3, 1, 2], 100) == 3
"""), "Impor `math` di dalam fungsi dan urutkan daftar lebih dulu.", X(A1)),
        E("H6-04-1-ex2", "sedang", "Tulis fungsi `throughput(b, a, c)` yang mengembalikan butir per detik untuk kelompok `b` butir dengan waktu kelompok `a + b * c` milidetik, yaitu `b / (a + b * c) * 1000`, dibulatkan satu desimal.", ST("throughput", "b, a, c"), PX("""
assert throughput(1, 5, 0.2) == 192.3
assert throughput(32, 5, 0.2) == 2807.0
assert throughput(512, 5, 0.2) == 4767.2
assert throughput(8, 0, 1) == 1000.0
"""), "Waktu dalam milidetik, jadi kalikan seribu untuk per detik.", X(A2)),
        E("H6-04-1-ex3", "sedang", "Tulis fungsi `utilisasi(lam, mu)` yang mengembalikan `lam / mu` dibulatkan empat desimal, atau `None` bila `mu` nol atau kurang.", ST("utilisasi", "lam, mu"), PX("""
assert utilisasi(80, 100) == 0.8
assert utilisasi(0, 100) == 0.0
assert utilisasi(50, 0) is None
assert utilisasi(150, 100) == 1.5
"""), "Periksa penyebut sebelum membagi.", X(A3)),
        E("H6-04-1-ex4", "menantang", "Tulis fungsi `sojourn_mm1(lam, mu)` yang mengembalikan waktu rata rata dalam sistem antrean satu server `1 / (mu - lam)` dibulatkan empat desimal, atau `None` bila `lam` sama dengan atau lebih besar dari `mu`.", ST("sojourn_mm1", "lam, mu"), PX("""
assert sojourn_mm1(50, 100) == 0.02
assert sojourn_mm1(90, 100) == 0.1
assert sojourn_mm1(100, 100) is None
assert sojourn_mm1(0, 100) == 0.01
"""), "Sistem tidak stabil bila kedatangan mencapai kapasitas.", X(A4)),
    ],
    [
        M("Melaporkan hanya rata rata latensi.", "Laporkan median, persentil sembilan lima, dan persentil sembilan sembilan, serta porsi yang melewati batas produk."),
        M("Menjalankan server mendekati utilisasi penuh demi hemat biaya.", "Sisakan cadangan kapasitas karena latensi naik tajam mendekati seratus persen."),
        M("Mengira kelompok yang lebih besar selalu lebih baik.", "Ukur kurva latensi dan throughput dan pilih ukuran di mana kenaikan throughput sudah kecil."),
    ],
    [
        Q("Mengapa persentil sembilan sembilan lebih informatif daripada rata rata pada contoh?", ["Rata rata sekitar dua puluh empat koma tujuh sedangkan persentil sembilan sembilan sekitar dua ratus milidetik", "Persentil lebih kecil", "Rata rata selalu salah", "Persentil sama dengan median"], 0, "Rata rata menyembunyikan dua persen permintaan yang sepuluh kali lebih lambat.", hint="Bandingkan dua angka itu."),
        Q("Mengapa kipas keluar memperburuk ekor?", ["Permintaan menunggu yang paling lambat dari banyak panggilan", "Panggilan menjadi lebih cepat", "Antrean hilang", "Median turun"], 0, "Dengan seratus layanan sekitar delapan puluh enam koma lima persen permintaan melewati seratus milidetik.", hint="Peluang paling tidak satu lambat."),
        Q("Apa yang terjadi pada throughput dari kelompok seratus dua puluh delapan ke lima ratus dua belas pada model biaya contoh?", ["Naik sekitar empat belas persen sementara latensi naik hampir tiga setengah kali", "Naik empat kali", "Turun", "Sama persis"], 0, "Mendekati batas atas lima ribu butir per detik.", hint="Lihat tabel kelompok."),
        Q("Apa yang terjadi pada rata rata latensi dari utilisasi nol koma sembilan ke nol koma sembilan lima?", ["Naik sekitar dua kali menjadi sekitar dua ratus milidetik", "Turun", "Tetap", "Naik sepuluh persen"], 0, "Rumusnya satu per selisih laju layanan dan laju kedatangan.", hint="Penyebut mengecil."),
        Q("Berapa rata rata permintaan dalam sistem bila laju seribu per detik dan waktu lima puluh milidetik?", ["Lima puluh", "Seribu", "Dua puluh", "Lima"], 0, "Laju dikali waktu menurut hukum Little.", hint="Satu ribu dikali nol koma nol lima."),
    ],
    [
        "Laporkan persentil latensi, karena rata rata menyembunyikan ekor.",
        "Kipas keluar membuat permintaan gabungan hampir selalu menunggu panggilan yang lambat.",
        "Kelompok menaikkan throughput dengan harga latensi, dan manfaatnya menurun.",
        "Latensi naik tajam mendekati kapasitas, dan hukum Little menghubungkan laju, waktu, dan konkurensi.",
    ],
    [],
)

l2 = lesson(
    "H6-04-2",
    "Kapasitas dan lonjakan: banyak server, penskalaan yang terlambat, coba ulang, dan permintaan cadangan",
    35,
    [
        "Menentukan jumlah server dari laju kedatangan, laju layanan, dan utilisasi yang diinginkan",
        "Menilai dampak jeda penskalaan otomatis pada antrean saat beban naik",
        "Membaca efek coba ulang pada beban dan keberhasilan saat kapasitas turun",
        "Menilai permintaan cadangan sebagai cara memotong ekor latensi"
    ],
    [
        tb("Dari satu server ke banyak", "Layanan nyata memakai banyak server. Pertanyaan perencanaan menjadi: berapa server yang dibutuhkan agar latensi tetap terkendali pada beban yang diharapkan, dan apa yang terjadi saat beban berubah lebih cepat daripada kapasitas. Pelajaran ini mengukur kapasitas, penskalaan, coba ulang, dan permintaan cadangan pada simulasi."),
        tb("Banyak server paralel", "Dengan beberapa server yang berbagi satu antrean, permintaan menunggu hanya bila semua server sibuk, jadi latensi menurun cepat saat server ditambah, lalu mendatar mendekati waktu layanan itu sendiri. Utilisasi per server adalah laju kedatangan dibagi hasil kali jumlah server dan laju layanan satu server."),
        CC(Y1, "Kode mensimulasikan seratus ribu permintaan dengan laju kedatangan empat ratus per detik dan layanan eksponensial rata rata sepuluh milidetik per server. Antrean dilayani oleh lima, enam, delapan, dan sepuluh server paralel. Dihitung utilisasi per server, rata rata dan persentil sembilan lima latensi total.", "banyak_server.py"),
        tb("Membaca banyak server", "Dengan lima server utilisasi sekitar nol koma delapan, rata rata sekitar enam belas koma nol milidetik, dan persentil sembilan lima sekitar empat puluh tiga koma dua. Dengan enam server utilisasi sekitar nol koma enam enam tujuh, rata rata sekitar sebelas koma lima, dan persentil sembilan lima sekitar tiga puluh dua koma lima. Dengan delapan server sekitar sepuluh koma dua dan tiga puluh koma tiga. Dengan sepuluh server sekitar sepuluh koma nol dan tiga puluh koma satu."),
        tb("Arti banyak server", "Dari lima ke enam server, persentil sembilan lima turun sekitar sepuluh koma tujuh milidetik, sedangkan dari delapan ke sepuluh hanya sekitar nol koma dua. Lantai latensi di sini sekitar waktu layanan sendiri: rata rata sepuluh dan persentil sembilan lima sekitar tiga puluh untuk layanan eksponensial. Menambah server melewati utilisasi sekitar separuh hampir hanya menambah biaya. Aturan praktis memilih jumlah server minimum yang menjaga utilisasi di bawah batas, misalnya nol koma tujuh sampai nol koma delapan."),
        tb("Penskalaan otomatis", "Penskalaan otomatis menambah server saat beban naik. Tetapi server baru membutuhkan waktu untuk dimulai, memuat model, dan menghangat. Selama jeda itu, kapasitas lama menahan beban baru dan antrean menumpuk."),
        CC(Y2, "Kode memakai model fluida per detik: laju kedatangan naik dari tiga ratus ke enam ratus per detik pada detik seratus, dengan lima server yang masing masing melayani seratus per detik. Kebijakan mulai menambah server setelah utilisasi melewati nol koma delapan dan jeda D detik, sampai utilisasi di bawah nol koma tujuh. Dibandingkan jeda nol, tiga puluh, dan seratus dua puluh detik, dengan antrean maksimum dan jumlah detik dengan waktu tunggu di atas dua ratus milidetik.", "penskalaan_jeda.py"),
        tb("Membaca penskalaan", "Dengan jeda nol, antrean maksimum sekitar seratus permintaan dan tidak ada detik dengan tunggu di atas dua ratus milidetik. Dengan jeda tiga puluh detik, antrean maksimum sekitar tiga ribu seratus dan sekitar tiga puluh sembilan detik di atas batas. Dengan jeda seratus dua puluh detik, antrean maksimum sekitar dua belas ribu seratus dan sekitar seratus lima puluh sembilan detik di atas batas."),
        tb("Arti penskalaan", "Kelebihan beban seratus permintaan per detik terus menumpuk selama jeda, sehingga antrean tumbuh hampir sebanding dengan lamanya jeda. Jeda empat kali lebih panjang menghasilkan antrean sekitar empat kali lebih besar dan waktu di atas batas sekitar empat kali lebih lama. Model fluida ini tidak memodelkan kegagalan atau penurunan kapasitas saat server baru menghangat, jadi kenyataannya dapat lebih buruk. Untuk lonjakan yang diperkirakan, kapasitas cadangan atau penskalaan terjadwal lebih dapat diandalkan daripada penskalaan reaktif."),
        tb("Coba ulang", "Klien biasanya mencoba ulang permintaan yang gagal atau kedaluwarsa. Coba ulang menolong saat kegagalan sebentar, tetapi menambah beban pada server yang sedang kesulitan. Karena kegagalan dapat memicu beban tambahan, jumlah coba ulang dan jeda antar percobaan perlu dibatasi."),
        CC(Y3, "Kode memakai model diskrit dengan kapasitas seratus per tik dan delapan puluh permintaan baru per tik. Kapasitas turun ke enam puluh pada tik lima sampai empat belas. Permintaan yang tidak terlayani dicoba ulang pada tik berikutnya sampai r kali lalu dibuang. Dibandingkan r nol, satu, dan tiga, dengan porsi permintaan baru yang akhirnya terlayani dan beban tertinggi yang ditawarkan ke server.", "coba_ulang.py"),
        tb("Membaca coba ulang", "Tanpa coba ulang, sekitar sembilan puluh persen permintaan terlayani dan beban tertinggi delapan puluh. Dengan satu coba ulang, sekitar sembilan puluh satu koma tujuh persen terlayani dan beban tertinggi sekitar seratus dua puluh. Dengan tiga coba ulang, sekitar sembilan puluh empat koma delapan persen dan beban tertinggi sekitar dua ratus satu koma satu."),
        tb("Arti coba ulang", "Dalam model ini coba ulang menaikkan keberhasilan sekitar empat koma delapan poin pada tiga percobaan, tetapi beban yang ditawarkan ke server naik sekitar dua setengah kali dari beban dasar. Penurunan kapasitas pada contoh pendek, jadi coba ulang punya waktu untuk berhasil. Bila penurunan lebih panjang atau lebih berat, beban tambahan itu memperlama pemulihan, dan model ini tidak mencakup klien yang menyerah atau memperlambat jeda. Praktik umum adalah jeda yang bertambah dan batas jumlah percobaan."),
        tb("Permintaan cadangan", "Cara lain menangani ekor adalah mengirim salinan permintaan ke server lain bila jawaban belum datang setelah waktu tertentu, lalu memakai yang lebih dulu. Cara ini memotong ekor karena peluang dua server lambat sekaligus kecil. Harganya adalah beban tambahan dari salinan itu."),
        CC(Y4, "Kode mensimulasikan waktu layanan campuran dengan dua persen sepuluh kali lebih lambat. Salinan permintaan dikirim bila jawaban belum datang setelah empat puluh, tiga puluh, atau dua puluh lima milidetik, dan yang lebih dulu dipakai. Dihitung persentil sembilan sembilan, median, dan porsi permintaan yang mengirim salinan. Efek antrean dari beban tambahan tidak dimodelkan.", "permintaan_cadangan.py"),
        tb("Membaca permintaan cadangan", "Tanpa cadangan, persentil sembilan sembilan sekitar seratus sembilan puluh sembilan koma empat milidetik dan median sekitar dua puluh koma dua. Dengan penundaan empat puluh milidetik, persentil sembilan sembilan sekitar enam puluh koma dua dan sekitar tiga persen permintaan mengirim salinan. Dengan tiga puluh, sekitar lima puluh koma enam dan sekitar sepuluh koma enam persen. Dengan dua puluh lima, sekitar empat puluh enam koma satu dan sekitar dua puluh empat koma empat persen. Median tidak berubah."),
        tb("Arti permintaan cadangan", "Dengan tambahan beban sekitar tiga persen, persentil sembilan sembilan turun dari hampir dua ratus ke sekitar enam puluh milidetik, penurunan lebih dari dua pertiga. Menurunkan penundaan memberi sedikit perbaikan lagi tetapi beban tambahan naik tajam. Hasil ini optimistis karena beban tambahan tidak memperpanjang antrean, dan permintaan lambat diasumsikan bebas antar server. Bila lambat karena penyebab bersama, salinan tidak membantu."),
        tb("Menghitung kapasitas dengan hukum Little", "Hukum Little yang dibahas pada pelajaran sebelumnya dapat dipakai langsung untuk merencanakan kapasitas. Bila laju kedatangan puncak adalah lima ratus per detik dan waktu layanan rata rata dua puluh milidetik, jumlah permintaan yang sedang diproses rata rata sepuluh. Jumlah itu menentukan berapa utas atau koneksi paralel yang dibutuhkan, dan jumlah server dihitung dari kapasitas tiap server serta utilisasi tujuan."),
        tb("Menyiapkan margin", "Perhitungan rata rata tidak cukup karena beban datang berkelompok. Margin dipilih dari lonjakan terburuk yang pernah diamati, bukan dari rata rata harian. Dengan data beban per menit selama beberapa minggu, kita dapat menghitung rasio antara puncak dan rata rata, lalu memakai rasio itu untuk menentukan kapasitas cadangan. Rasio ini harus diperbarui setiap kali pola penggunaan berubah, misalnya setelah promosi."),
        tb("Mengamati antrean sendiri", "Panjang antrean adalah sinyal yang lebih cepat daripada latensi untuk menunjukkan kelebihan beban, karena ia naik sebelum pengguna merasakan penundaan. Karena itu antrean yang tumbuh terus lebih baik dijadikan pemicu penskalaan dan peringatan daripada utilisasi rata rata saja."),
        tb("Menguji dengan beban buatan", "Semua perhitungan kapasitas harus diverifikasi dengan uji beban yang meniru pola nyata: laju kedatangan yang bergelombang, campuran ukuran masukan, dan kegagalan sebagian server. Hasilnya dibandingkan dengan perkiraan teori. Selisih besar menunjukkan asumsi yang salah, misalnya layanan yang tidak eksponensial atau antrean yang tidak dibagi rata."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan parameter asumsi saya. Model penskalaan memakai fluida tanpa penghangatan server. Model coba ulang memakai kapasitas yang jatuh pendek dan klien yang selalu mencoba ulang pada tik berikutnya. Permintaan cadangan mengabaikan efek antrean."),
        E("H6-04-2-ex1", "mudah", "Tulis fungsi `little(lam, w)` yang mengembalikan jumlah rata rata permintaan dalam sistem, yaitu `lam * w`, dibulatkan empat desimal.", ST("little", "lam, w"), PX("""
assert little(80, 0.05) == 4.0
assert little(0, 1) == 0
assert little(100, 0.5) == 50.0
assert little(2.5, 2) == 5.0
"""), "Kalikan laju dengan waktu.", X(B1)),
        E("H6-04-2-ex2", "sedang", "Tulis fungsi `peluang_lambat_fanout(p, n)` yang mengembalikan peluang paling tidak satu dari `n` panggilan lambat bila tiap panggilan lambat dengan peluang `p`, yaitu `1 - (1 - p) ** n`, dibulatkan empat desimal.", ST("peluang_lambat_fanout", "p, n"), PX("""
assert peluang_lambat_fanout(0.01, 1) == 0.01
assert peluang_lambat_fanout(0.01, 100) == 0.634
assert peluang_lambat_fanout(0, 50) == 0
assert peluang_lambat_fanout(0.5, 2) == 0.75
"""), "Hitung peluang semua panggilan cepat lebih dulu.", X(B2)),
        E("H6-04-2-ex3", "sedang", "Tulis fungsi `server_minimum(lam, mu, rho_maks)` yang mengembalikan jumlah server terkecil agar utilisasi per server tidak melebihi `rho_maks`, yaitu `ceil(lam / (mu * rho_maks))`.", ST("server_minimum", "lam, mu, rho_maks"), PX("""
assert server_minimum(400, 100, 0.8) == 5
assert server_minimum(400, 100, 0.5) == 8
assert server_minimum(0, 100, 0.8) == 0
assert server_minimum(90, 100, 0.9) == 1
"""), "Impor `math` di dalam fungsi dan bulatkan ke atas.", X(B3)),
        E("H6-04-2-ex4", "menantang", "Tulis fungsi `sisa_backlog(arus, kapasitas)` yang menerima daftar kedatangan per tik dan kapasitas per tik, lalu mengembalikan daftar antrean sesudah tiap tik, dengan antrean baru `max(0, antrean + kedatangan - kapasitas)`.", ST("sisa_backlog", "arus, kapasitas"), PX("""
assert sisa_backlog([5, 5, 5], 3) == [2, 4, 6]
assert sisa_backlog([1, 1], 3) == [0, 0]
assert sisa_backlog([10, 0, 0], 4) == [6, 2, 0]
assert sisa_backlog([], 3) == []
"""), "Perbarui antrean tik demi tik dan simpan tiap nilai.", X(B4)),
    ],
    [
        M("Menambah server tanpa batas karena latensi terus turun.", "Hentikan saat kenaikan manfaat kecil dan pilih utilisasi tujuan."),
        M("Mengandalkan penskalaan otomatis reaktif untuk lonjakan yang dapat diperkirakan.", "Siapkan kapasitas cadangan atau penskalaan terjadwal."),
        M("Mengizinkan coba ulang tanpa batas dari klien.", "Batasi jumlah coba ulang dan tambahkan jeda yang bertambah."),
    ],
    [
        Q("Berapa jumlah server minimum agar utilisasi tidak lebih dari nol koma delapan untuk empat ratus per detik dan seratus per server?", ["Lima", "Empat", "Delapan", "Dua"], 0, "Empat ratus dibagi delapan puluh sama dengan lima.", hint="Bulatkan ke atas."),
        Q("Apa yang terjadi bila jeda penskalaan dari tiga puluh menjadi seratus dua puluh detik pada simulasi?", ["Antrean maksimum naik dari sekitar tiga ribu ke dua belas ribu", "Antrean turun", "Tidak berubah", "Beban turun"], 0, "Kelebihan beban terus menumpuk selama jeda.", hint="Antrean tumbuh sebanding jeda."),
        Q("Apa harga coba ulang tiga kali pada simulasi?", ["Beban tertinggi ke server sekitar dua setengah kali beban dasar", "Keberhasilan turun", "Tidak ada harga", "Server berhenti"], 0, "Keberhasilan naik sekitar empat koma delapan poin tetapi beban tertinggi sekitar dua ratus satu.", hint="Kolom beban tertinggi."),
        Q("Berapa kira kira persentil sembilan sembilan dengan penundaan salinan empat puluh milidetik?", ["Sekitar enam puluh milidetik", "Sekitar dua ratus", "Sekitar dua puluh", "Sekitar seribu"], 0, "Dengan tambahan beban sekitar tiga persen.", hint="Tabel permintaan cadangan."),
        Q("Kapan permintaan cadangan tidak membantu?", ["Saat kelambatan berasal dari penyebab bersama di semua server", "Saat server cepat", "Saat median kecil", "Saat beban rendah"], 0, "Salinan hanya membantu bila kelambatan bebas antar server.", hint="Dua server sekaligus lambat."),
    ],
    [
        "Tambah server sampai utilisasi tujuan, karena manfaatnya mendatar sesudahnya.",
        "Jeda penskalaan membuat antrean tumbuh sebanding dengan lamanya jeda.",
        "Coba ulang menaikkan keberhasilan pada kegagalan pendek tetapi menambah beban server.",
        "Permintaan cadangan memotong ekor latensi dengan sedikit beban tambahan bila kelambatan bebas antar server.",
    ],
    [],
)

l3 = lesson(
    "H6-04-3",
    "Ragam waktu layanan, padding, awal dingin, dan anggaran latensi antar tahap",
    35,
    [
        "Menjelaskan mengapa ragam waktu layanan memperpanjang antrean walau rata rata sama",
        "Mengukur pemborosan padding pada kelompok dengan panjang masukan beragam",
        "Memperkirakan porsi awal dingin dari laju kedatangan dan waktu mati",
        "Membagi anggaran latensi antar tahap tanpa menjumlahkan persentil"
    ],
    [
        tb("Detail yang menentukan ekor", "Pelajaran sebelumnya memakai teori antrean dengan layanan eksponensial. Pada sistem nyata, waktu layanan bergantung pada ukuran masukan, instance mungkin dingin, dan layanan terdiri dari beberapa tahap berurutan. Pelajaran ini mengukur empat detail itu, karena masing masing dapat menggeser latensi jauh lebih besar daripada yang diperkirakan dari rata rata."),
        tb("Ragam waktu layanan", "Dua server dengan rata rata waktu layanan sama dapat berperilaku sangat berbeda bila ragamnya berbeda. Layanan yang kadang sangat lama membuat permintaan di belakangnya menunggu. Rumus Pollaczek dan Khinchine menyatakan bahwa rata rata waktu tunggu sebanding dengan satu ditambah kuadrat koefisien variasi layanan."),
        CC(Z1, "Kode mensimulasikan satu server dengan kedatangan Poisson delapan puluh per detik dan waktu layanan rata rata sepuluh milidetik, sehingga utilisasi nol koma delapan. Waktu layanan dibuat tetap, atau lognormal dengan sigma satu atau satu koma lima, dengan rata rata dijaga sama. Dihitung kuadrat koefisien variasi, rata rata latensi total, dan persentil sembilan lima.", "ragam_layanan.py"),
        tb("Membaca ragam layanan", "Dengan layanan tetap, kuadrat koefisien variasi nol, rata rata sekitar tiga puluh koma empat milidetik dan persentil sembilan lima sekitar tujuh puluh tujuh koma lima. Dengan sigma satu, kuadrat koefisien variasi sekitar satu koma enam sembilan, rata rata sekitar enam puluh empat koma tujuh, dan persentil sembilan lima sekitar dua ratus lima belas. Dengan sigma satu koma lima, kuadrat koefisien variasi sekitar delapan koma lima, rata rata sekitar dua ratus sepuluh koma lima, dan persentil sembilan lima sekitar delapan ratus enam puluh empat koma empat."),
        tb("Arti ragam layanan", "Rata rata layanan sama sepuluh milidetik, tetapi rata rata latensi naik sekitar dua kali pada sigma satu dan sekitar tujuh kali pada sigma satu koma lima. Rumus memberi waktu tunggu rata rata sama dengan utilisasi dibagi satu dikurangi utilisasi, kali setengah dari satu ditambah kuadrat koefisien variasi, kali rata rata layanan. Dengan utilisasi nol koma delapan faktor pertama empat, jadi waktu tunggu empat puluh kali setengah dari satu ditambah kuadrat koefisien variasi. Untuk layanan tetap itu sekitar dua puluh milidetik, dan bersama sepuluh milidetik layanan menjadi tiga puluh. Untuk kuadrat koefisien variasi satu koma enam sembilan, sekitar lima puluh empat ditambah sepuluh, hampir enam puluh empat, dekat dengan simulasi enam puluh empat koma tujuh. Jadi sistem dengan ukuran masukan yang sangat beragam membutuhkan kapasitas lebih besar, atau pemisahan jalur untuk masukan besar."),
        tb("Padding pada kelompok", "Model yang memproses kelompok sering menuntut semua butir berukuran sama, sehingga butir yang lebih pendek diisi atau dipadatkan sampai sepanjang butir terpanjang. Isi itu memakai komputasi tanpa menambah informasi. Bila panjang masukan sangat beragam, pemborosannya besar kecuali butir dikelompokkan menurut panjang."),
        CC(Z2, "Kode membangkitkan dua belas ribu teks dengan panjang lognormal dan membentuk kelompok tiga puluh dua teks. Tiap teks diisi sampai panjang terpanjang dalam kelompoknya. Dihitung rasio token yang dihitung terhadap token nyata untuk urutan acak, urutan menurut panjang, dan seratus ember panjang berdasarkan persentil.", "padding_kelompok.py"),
        tb("Membaca padding", "Panjang rata rata sekitar enam puluh delapan koma empat token dan maksimum sekitar seribu seratus tujuh puluh empat. Rasio token pada urutan acak sekitar empat koma nol tiga tiga, pada urutan menurut panjang sekitar satu koma nol tiga dua, dan pada seratus ember sekitar satu koma nol tujuh delapan."),
        tb("Arti padding", "Pada urutan acak sekitar tiga perempat komputasi terbuang untuk isi, karena satu teks panjang di tiap kelompok memaksa tiga puluh satu teks lain diisi. Mengurutkan menurut panjang atau memakai ember hampir menghilangkan pemborosan. Harganya adalah penundaan: kelompok yang menunggu butir dengan panjang serupa menambah waktu tunggu, dan urutan jawaban harus dipulihkan. Besar pemborosan bergantung pada sebaran panjang yang saya pilih, dan hanya sebaran data sendiri yang dapat dipakai."),
        tb("Awal dingin", "Platform tanpa server dan penskalaan agresif mematikan instance yang menganggur untuk menghemat biaya. Permintaan pertama sesudah mati harus memulai instance dan memuat model, sehingga jauh lebih lambat. Porsi permintaan yang mengalami awal dingin bergantung pada laju kedatangan dan waktu mati."),
        CC(Z3, "Kode membangkitkan seratus ribu selang antar kedatangan eksponensial untuk beberapa laju per menit dan waktu mati T menit. Permintaan yang datang sesudah selang lebih panjang dari T dianggap mengalami awal dingin. Porsi terukur dibandingkan dengan e pangkat minus laju dikali T.", "awal_dingin.py"),
        tb("Membaca awal dingin", "Dengan laju nol koma dua per menit dan T lima menit, porsi terukur sekitar nol koma tiga enam tujuh lawan teori nol koma tiga enam tujuh sembilan. Dengan laju satu, sekitar nol koma nol nol enam delapan lawan nol koma nol nol enam tujuh. Dengan laju lima, sekitar nol. Dengan laju satu dan T satu menit, sekitar nol koma tiga enam sembilan. Dengan laju nol koma satu, sekitar nol koma enam nol lima lawan nol koma enam nol enam lima."),
        tb("Arti awal dingin", "Layanan yang menerima satu permintaan tiap lima menit dengan waktu mati lima menit mengalami awal dingin pada sekitar tiga puluh tujuh persen permintaan, dan layanan dengan satu permintaan tiap sepuluh menit pada sekitar enam puluh persen. Menaikkan laju dari satu tiap lima menit menjadi satu tiap menit menurunkan porsinya dari sekitar tiga puluh tujuh persen menjadi sekitar nol koma tujuh persen. Karena itu layanan berlalu lintas rendah paling sering terkena awal dingin, dan solusinya adalah instance minimum yang tetap hidup atau pemanasan berkala."),
        tb("Anggaran latensi", "Permintaan sering melewati beberapa tahap berurutan, misalnya mengambil fitur, menjalankan model, dan memproses hasil. Batas latensi untuk seluruh permintaan harus dibagi ke tahap tahap itu. Menjumlahkan persentil sembilan sembilan tiap tahap terlihat aman, tetapi terlalu pesimistis, karena jarang semua tahap lambat bersamaan."),
        CC(Z4, "Kode membangkitkan waktu tiga tahap berurutan dengan distribusi lognormal: ambil fitur dengan median sepuluh dan sigma nol koma lima, model dengan median dua puluh dan sigma nol koma tiga, dan pasca proses dengan median lima dan sigma nol koma empat. Dihitung persentil sembilan sembilan tiap tahap, jumlahnya, dan persentil sembilan sembilan jumlah waktu, dari dua ratus ribu permintaan.", "anggaran_tahap.py"),
        tb("Membaca anggaran", "Persentil sembilan sembilan tiap tahap sekitar tiga puluh dua koma satu, empat puluh koma dua, dan dua belas koma tujuh milidetik, berjumlah sekitar delapan puluh lima. Persentil sembilan sembilan dari jumlah waktu sekitar enam puluh empat koma empat. Median jumlah sekitar tiga puluh enam koma lima."),
        tb("Arti anggaran", "Jumlah persentil tahap melebihi persentil jumlah sekitar dua puluh koma enam milidetik, atau sekitar tiga puluh dua persen, karena tahap tahap yang bebas tidak lambat bersamaan. Jumlah persentil adalah batas atas yang aman tetapi mahal, sedangkan persentil jumlah membutuhkan ukuran gabungan dari data nyata. Pada sistem nyata tahap tahap yang berkorelasi, misalnya karena server yang sama sibuk, mengecilkan selisih ini, dan simulasi ini mengasumsikan tahap bebas."),
        tb("Daftar periksa latensi", "Sebelum melepas layanan, periksa hal hal ini. Apakah batas latensi dinyatakan sebagai persentil? Apakah utilisasi puncak cukup rendah untuk menjaga ekor? Apakah ukuran masukan yang sangat besar ditangani terpisah? Apakah awal dingin diukur pada lalu lintas terendah? Dan apakah anggaran tiap tahap dihitung dari pengukuran gabungan? Jawaban yang masih berupa dugaan diganti dengan pengukuran."),
        tb("Mengukur dari data sendiri", "Ketiga detail di atas bergantung pada data yang tidak ada di simulasi. Ragam waktu layanan nyata dapat diambil dari log, sebaran panjang masukan dari data penggunaan, dan laju kedatangan dari metrik lalu lintas per menit. Dengan masukan itu, simulasi serupa dapat dijalankan ulang sebelum perubahan besar, misalnya sebelum mengganti model yang lebih lambat atau sebelum menaikkan batas waktu mati."),
        tb("Prioritas perbaikan", "Bila ekor latensi buruk, urutkan penyebabnya dari yang paling murah diperbaiki. Pengelompokan menurut panjang dan instance minimum biasanya murah dan efektif. Memisahkan jalur untuk masukan panjang membutuhkan lebih banyak rekayasa. Menambah kapasitas paling mudah tetapi paling mahal. Ukur dulu penyebab terbesar pada persentil yang dikeluhkan sebelum memilih."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan parameter asumsi saya. Waktu layanan dan panjang masukan dibangkitkan dari lognormal. Awal dingin hanya menghitung porsi, bukan lama keterlambatannya. Tiga tahap pada anggaran diasumsikan bebas satu sama lain."),
        E("H6-04-3-ex1", "mudah", "Tulis fungsi `peluang_cold(lam, t)` yang mengembalikan `exp(-lam * t)` dibulatkan empat desimal.", ST("peluang_cold", "lam, t"), PX("""
assert peluang_cold(0, 5) == 1.0
assert peluang_cold(1, 0) == 1.0
assert peluang_cold(1, 1) == 0.3679
assert peluang_cold(0.2, 5) == 0.3679
"""), "Impor `math` di dalam fungsi.", X(C2)),
        E("H6-04-3-ex2", "sedang", "Tulis fungsi `anggaran_tahap(slo, bobot)` yang membagi `slo` menurut `bobot` dan mengembalikan daftar nilai dibulatkan dua desimal.", ST("anggaran_tahap", "slo, bobot"), PX("""
assert anggaran_tahap(100, [1, 1]) == [50.0, 50.0]
assert anggaran_tahap(100, [2, 3, 5]) == [20.0, 30.0, 50.0]
assert anggaran_tahap(90, [1, 2]) == [30.0, 60.0]
assert anggaran_tahap(0, [1]) == [0.0]
"""), "Bagi tiap bobot dengan jumlah semua bobot.", X(C4)),
        E("H6-04-3-ex3", "sedang", "Tulis fungsi `beban_coba_ulang(lam, r, p_gagal)` yang mengembalikan beban yang ditawarkan ke server bila tiap permintaan dicoba ulang sampai `r` kali dengan peluang gagal `p_gagal` tiap percobaan, yaitu `lam * (1 + p + p ** 2 + ... + p ** r)`, dibulatkan empat desimal.", ST("beban_coba_ulang", "lam, r, p_gagal"), PX("""
assert beban_coba_ulang(100, 0, 0.5) == 100
assert beban_coba_ulang(100, 1, 0.5) == 150
assert beban_coba_ulang(100, 3, 0.5) == 187.5
assert beban_coba_ulang(100, 2, 0) == 100
"""), "Jumlahkan pangkat peluang gagal dari nol sampai `r`.", X(C3)),
        E("H6-04-3-ex4", "menantang", "Tulis fungsi `rasio_padding(panjang, ukuran_batch)` yang membagi daftar menjadi kelompok berurutan berisi `ukuran_batch` butir (kelompok terakhir boleh lebih pendek) dan mengembalikan jumlah token yang dihitung, yaitu panjang terpanjang tiap kelompok dikali isi kelompok, dibagi jumlah token nyata, dibulatkan empat desimal. Kembalikan `1.0` bila daftar kosong.", ST("rasio_padding", "panjang, ukuran_batch"), PX("""
assert rasio_padding([1, 1, 1, 1], 2) == 1.0
assert rasio_padding([1, 3], 2) == 1.5
assert rasio_padding([1, 3, 2], 2) == 1.3333
assert rasio_padding([], 2) == 1.0
"""), "Potong daftar dengan langkah `ukuran_batch` dan ambil `max` tiap potongan.", X(C1)),
    ],
    [
        M("Menyamakan dua layanan hanya karena rata rata waktu layanannya sama.", "Ukur ragam waktu layanan dan pisahkan jalur untuk masukan yang sangat panjang."),
        M("Membangun kelompok dari butir acak dengan panjang beragam.", "Kelompokkan menurut panjang dan ukur penundaan tambahan."),
        M("Menjumlahkan persentil sembilan sembilan tiap tahap sebagai anggaran.", "Ukur persentil gabungan dan gunakan jumlah persentil hanya sebagai batas atas."),
    ],
    [
        Q("Apa yang terjadi pada rata rata latensi bila sigma layanan naik dari nol ke satu pada simulasi dengan rata rata layanan tetap?", ["Naik dari sekitar tiga puluh ke sekitar enam puluh lima milidetik", "Turun", "Tidak berubah", "Menjadi nol"], 0, "Kuadrat koefisien variasi sekitar satu koma enam sembilan.", hint="Kolom rata rata."),
        Q("Berapa rasio token pada kelompok acak dibanding urutan menurut panjang?", ["Sekitar empat koma nol tiga lawan satu koma nol tiga", "Sama", "Satu lawan empat", "Nol"], 0, "Sekitar tiga perempat komputasi terbuang pada urutan acak.", hint="Tiga puluh satu teks diisi."),
        Q("Berapa peluang awal dingin dengan laju satu per menit dan waktu mati lima menit?", ["Sekitar nol koma nol nol tujuh", "Sekitar nol koma lima", "Sekitar satu", "Sekitar nol koma tiga"], 0, "E pangkat minus lima sekitar nol koma nol nol enam tujuh.", hint="E pangkat minus laju kali T."),
        Q("Mengapa jumlah persentil sembilan sembilan melebihi persentil jumlah pada contoh anggaran?", ["Tahap tahap bebas jarang lambat bersamaan", "Median lebih besar", "Ada kesalahan hitung", "Tahap hilang"], 0, "Delapan puluh lima lawan sekitar enam puluh empat koma empat milidetik.", hint="Bebas satu sama lain."),
        Q("Apa solusi umum untuk awal dingin pada layanan berlalu lintas rendah?", ["Instance minimum yang tetap hidup atau pemanasan berkala", "Menambah ragam", "Menurunkan utilisasi", "Menghapus model"], 0, "Layanan berlalu lintas rendah paling sering terkena.", hint="Jangan biarkan mati."),
    ],
    [
        "Ragam waktu layanan memperpanjang antrean walau rata rata sama.",
        "Padding pada kelompok membuang komputasi bila panjang masukan beragam, dan pengelompokan menurut panjang mengurangi itu.",
        "Porsi awal dingin sama dengan e pangkat minus laju kali waktu mati.",
        "Jumlah persentil tahap adalah batas atas, ukur persentil gabungan.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 6"}]
write_module("H6", 4, "Latency dan throughput", 105, [
    "Mengukur latensi dengan persentil dan menjelaskan kipas keluar, kelompok, antrean, dan hukum Little",
    "Merencanakan kapasitas dengan banyak server, penskalaan, coba ulang, dan permintaan cadangan",
    "Menjelaskan efek ragam layanan, padding, awal dingin, dan anggaran latensi antar tahap"
], [l1, l2, l3], video, REF)
