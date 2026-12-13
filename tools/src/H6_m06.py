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

X1 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pembagian lalu lintas berdasarkan hash: pengguna masuk kelompok baru bila hash md5 dari garam dan id modulo seratus kurang dari porsi, seratus ribu id, porsi kelompok terukur, kestabilan untuk id yang sama, dan tumpang tindih kelompok sepuluh persen bila garam diganti")\ndef bucket(uid, salt):\n    return int(hashlib.md5((salt + ":" + str(uid)).encode()).hexdigest(), 16) % 100\nids = ["u" + str(i) for i in range(100000)]\nb1 = np.array([bucket(i, "eksperimen_a") for i in ids])\nb2 = np.array([bucket(i, "eksperimen_b") for i in ids])\nprint("porsi target | porsi terukur")\nfor p in (1, 5, 10, 50):\n    print(p, round(float((b1 < p).mean()), 4))\nprint("stabil untuk id yang sama", all(bucket(i, "eksperimen_a") == b for i, b in zip(ids[:1000], b1[:1000])))\na = b1 < 10; c = b2 < 10\nprint("porsi kelompok b di dalam kelompok a", round(float(c[a].mean()), 3), "diharapkan", 0.1)\n'
X2 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("kenari: laju galat dasar lima persen naik jadi enam persen pada model baru, ukuran sampel per kelompok untuk uji dua sisi alfa nol koma nol lima dan daya delapan puluh persen, lalu jam sampai terdeteksi pada lalu lintas dua ratus ribu permintaan per jam untuk porsi kenari satu, lima, dan sepuluh persen, ditambah pengecekan daya lewat simulasi")\nr = np.random.default_rng(0)\nza, zb = 1.96, 0.8416\ndef n_per(p, d):\n    return math.ceil(2 * (za + zb) ** 2 * p * (1 - p) / d ** 2)\nfor d in (0.01, 0.005):\n    print("selisih", d, "n per kelompok", n_per(0.05, d))\nn = n_per(0.05, 0.01)\nx1 = r.binomial(n, 0.05, 4000); x2 = r.binomial(n, 0.06, 4000)\npp = (x1 + x2) / (2 * n)\nz = (x2 / n - x1 / n) / np.sqrt(2 * pp * (1 - pp) / n)\nprint("daya simulasi pada n", n, round(float((z > 1.96).mean()), 3))\nprint("porsi kenari | permintaan kenari per jam | jam sampai n tercapai")\nfor f in (0.01, 0.05, 0.1):\n    per = f * 200000\n    print(f, per, round(n / per, 2))\n'
X3 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("galat acak pada uji A A: dua kelompok dengan laju sama sepuluh persen, dua ribu uji untuk n per kelompok lima ratus, dua ribu, sepuluh ribu, dan lima puluh ribu, deviasi baku selisih, porsi uji dengan selisih mutlak di atas nol koma lima poin, dan porsi uji yang signifikan pada alfa nol koma nol lima")\nr = np.random.default_rng(0)\nprint("n per kelompok | deviasi baku selisih | porsi selisih mutlak di atas nol koma lima poin | porsi signifikan")\nfor n in (500, 2000, 10000, 50000):\n    a = r.binomial(n, 0.1, 2000) / n; b = r.binomial(n, 0.1, 2000) / n\n    d = b - a\n    pp = (a + b) / 2\n    z = d / np.sqrt(2 * pp * (1 - pp) / n)\n    print(n, round(float(d.std()), 4), round(float((np.abs(d) > 0.005).mean()), 3), round(float((np.abs(z) > 1.96).mean()), 3))\n'
X4 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("ketidakcocokan rasio sampel: seratus ribu pengguna dibagi lima puluh lima puluh, tetapi pada kelompok baru enam puluh persen pengguna dengan aktivitas di atas persentil sembilan puluh lima gagal tercatat karena galat, statistik z untuk rasio dan selisih rata rata aktivitas yang tampak padahal efek sebenarnya nol")\nr = np.random.default_rng(0)\nn = 100000\nact = r.lognormal(0, 1, n)\ngrp = r.random(n) < 0.5\nthr = np.percentile(act, 95)\nhilang = grp & (act > thr) & (r.random(n) < 0.6)\ntercatat = ~hilang\nnb = int((grp & tercatat).sum()); na = int((~grp & tercatat).sum())\nz = (nb - (nb + na) / 2) / math.sqrt((nb + na) * 0.25)\nprint("jumlah kontrol", na, "jumlah baru", nb, "z rasio", round(z, 2))\nma = act[~grp & tercatat].mean(); mb = act[grp & tercatat].mean()\nprint("rata rata aktivitas kontrol", round(float(ma), 3), "baru", round(float(mb), 3), "selisih relatif", round(float((mb - ma) / ma), 3))\n'
Y1 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("daya uji: laju dasar lima persen, uji dua sisi alfa nol koma nol lima, seribu uji simulasi, daya untuk kenaikan nol koma lima dan satu poin pada n per kelompok dua ribu, delapan ribu, dan tiga puluh ribu")\nr = np.random.default_rng(0)\nprint("n per kelompok | daya naik nol koma lima poin | daya naik satu poin")\nfor n in (2000, 8000, 30000):\n    out = []\n    for d in (0.005, 0.01):\n        a = r.binomial(n, 0.05, 1000); b = r.binomial(n, 0.05 + d, 1000)\n        pp = (a + b) / (2 * n)\n        z = (b / n - a / n) / np.sqrt(2 * pp * (1 - pp) / n)\n        out.append(float((z > 1.96).mean()))\n    print(n, *[round(v, 3) for v in out])\n'
Y2 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy.stats import norm\nprint("mengintip hasil: sepuluh pemeriksaan antara dengan n yang bertambah dua ribu per kelompok tiap pemeriksaan sampai dua puluh ribu, laju dasar lima persen, berhenti pada pemeriksaan pertama yang signifikan, porsi positif palsu tanpa efek dan daya untuk kenaikan satu poin, untuk satu pemeriksaan akhir, sepuluh pemeriksaan tanpa koreksi, dan sepuluh pemeriksaan dengan koreksi Bonferroni, dua ribu simulasi")\nr = np.random.default_rng(0)\nK, nb = 10, 2000\nzb = norm.ppf(1 - 0.05 / K / 2)\nprint("ambang Bonferroni", round(float(zb), 3))\ndef jalan(efek):\n    a = np.cumsum(r.binomial(nb, 0.05, (2000, K)), axis=1)\n    b = np.cumsum(r.binomial(nb, 0.05 + efek, (2000, K)), axis=1)\n    n = nb * np.arange(1, K + 1)\n    pp = (a + b) / (2 * n)\n    z = (b / n - a / n) / np.sqrt(2 * pp * (1 - pp) / n)\n    return z\nprint("cara | positif palsu | daya")\nz0 = jalan(0.0); z1 = jalan(0.01)\nfor nama, f in (("satu pemeriksaan akhir", lambda z: np.abs(z[:, -1]) > 1.96), ("sepuluh tanpa koreksi", lambda z: (np.abs(z) > 1.96).any(axis=1)), ("sepuluh dengan Bonferroni", lambda z: (np.abs(z) > zb).any(axis=1))):\n    print(nama, round(float(f(z0).mean()), 3), round(float(f(z1).mean()), 3))\n'
Y3 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("efek kebaruan: kenaikan sebenarnya pada hari d adalah nol koma nol nol lima ditambah nol koma nol dua lima kali e pangkat minus d per tiga, laju dasar sepuluh persen, lima ribu pengguna per kelompok per hari, rata rata dua ratus ulangan, lawan rata rata hari satu sampai tiga, satu sampai empat belas, dan sebelas sampai empat belas")\nr = np.random.default_rng(0)\nd = np.arange(1, 15)\nbenar = 0.005 + 0.025 * np.exp(-d / 3)\nest = np.zeros((200, 14))\nfor i in range(200):\n    a = r.binomial(5000, 0.1, 14) / 5000; b = r.binomial(5000, 0.1 + benar) / 5000\n    est[i] = b - a\nm = est.mean(axis=0)\nprint("hari | kenaikan sebenarnya | kenaikan terukur rata rata")\nfor k in (0, 1, 2, 6, 13):\n    print(d[k], round(float(benar[k]), 4), round(float(m[k]), 4))\nprint("rata rata terukur hari satu sampai tiga", round(float(m[:3].mean()), 4))\nprint("rata rata terukur hari satu sampai empat belas", round(float(m.mean()), 4))\nprint("rata rata terukur hari sebelas sampai empat belas", round(float(m[10:].mean()), 4))\n'
Y4 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom scipy.stats import norm\nprint("banyak metrik: sepuluh metrik bebas dengan statistik z normal baku, tanpa efek pada semuanya, porsi uji dengan paling tidak satu metrik signifikan pada alfa nol koma nol lima untuk tanpa koreksi, Bonferroni, dan Holm, serta daya mendeteksi satu metrik dengan efek tiga simpangan baku, dua ribu simulasi")\nr = np.random.default_rng(0)\nm = 10; n = 2000\ndef holm(p, a=0.05):\n    o = np.argsort(p); rej = np.zeros(len(p), bool)\n    for k, i in enumerate(o):\n        if p[i] <= a / (m - k):\n            rej[i] = True\n        else:\n            break\n    return rej\nprint("cara | positif palsu paling tidak satu | daya metrik dengan efek")\nfor efek in (0.0, 3.0):\n    Z = r.normal(0, 1, (n, m)); Z[:, 0] += efek\n    P = 2 * (1 - norm.cdf(np.abs(Z)))\n    nk = (P < 0.05)\n    bf = (P < 0.05 / m)\n    ho = np.array([holm(p) for p in P])\n    if efek == 0.0:\n        print("tanpa koreksi", round(float(nk.any(axis=1).mean()), 3), "Bonferroni", round(float(bf.any(axis=1).mean()), 3), "Holm", round(float(ho.any(axis=1).mean()), 3))\n    else:\n        print("daya tanpa koreksi", round(float(nk[:, 0].mean()), 3), "Bonferroni", round(float(bf[:, 0].mean()), 3), "Holm", round(float(ho[:, 0].mean()), 3))\n'
Z1 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("bandit lawan uji tetap: tiga varian dengan laju sukses sepuluh, dua belas, dan lima belas persen, dua puluh ribu permintaan, tiga puluh ulangan, pembagian tetap sepertiga sepertiga sepertiga lawan Thompson sampling Beta, jumlah sukses rata rata dan porsi lalu lintas ke varian terbaik")\nr = np.random.default_rng(0)\np = np.array([0.10, 0.12, 0.15]); N = 20000\nsuk_t, por_t, suk_b, por_b = [], [], [], []\nfor _ in range(30):\n    a = np.ones(3); b = np.ones(3); suk = 0; best = 0\n    for t in range(N):\n        k = int(np.argmax(r.beta(a, b)))\n        y = r.random() < p[k]\n        a[k] += y; b[k] += 1 - y\n        suk += y; best += (k == 2)\n    suk_b.append(suk); por_b.append(best / N)\n    k = np.arange(N) % 3\n    y = r.random(N) < p[k]\n    suk_t.append(y.sum()); por_t.append(float((k == 2).mean()))\nprint("cara | sukses rata rata | porsi ke varian terbaik")\nprint("pembagian tetap", round(float(np.mean(suk_t)), 1), round(float(np.mean(por_t)), 3))\nprint("Thompson", round(float(np.mean(suk_b)), 1), round(float(np.mean(por_b)), 3))\nprint("maksimum teoretis", N * 0.15)\n'
Z2 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pemicu mundur: laju galat dasar lima persen, pemicu bila rata rata galat pada jendela W permintaan terakhir melebihi lima persen ditambah tiga kali simpangan baku jendela, kerusakan menaikkan laju ke tujuh persen, laju jendela di atas ambang pada kondisi sehat dan rata rata jumlah permintaan sampai terdeteksi setelah kerusakan, dua ratus ulangan")\nr = np.random.default_rng(0)\nprint("W | ambang | porsi jendela sehat di atas ambang | rata rata permintaan sampai terdeteksi")\nfor W in (100, 500, 2000):\n    thr = 0.05 + 3 * math.sqrt(0.05 * 0.95 / W)\n    s = (r.random(200000) < 0.05).astype(float)\n    c = np.cumsum(np.r_[0, s]); roll = (c[W:] - c[:-W]) / W\n    fa = float((roll > thr).mean())\n    dl = []\n    for _ in range(200):\n        x = (r.random(6000) < 0.07).astype(float)\n        c2 = np.cumsum(np.r_[0, x]); rr = (c2[W:] - c2[:-W]) / W\n        idx = np.where(rr > thr)[0]\n        dl.append(idx[0] + W if len(idx) else 6000)\n    print(W, round(thr, 4), round(fa, 4), round(float(np.mean(dl)), 1))\n'
Z3 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pengurangan ragam CUPED: metrik y berkorelasi nol koma enam dengan metrik pra eksperimen x, dua ribu pengguna per kelompok, efek sebenarnya satu satuan, seribu ulangan, deviasi baku taksiran efek tanpa dan dengan penyesuaian, dan rata rata taksiran")\nr = np.random.default_rng(0)\nn = 2000; rho = 0.6\nraw, cup = [], []\nfor _ in range(1000):\n    x = r.normal(100, 20, 2 * n)\n    y = 50 + rho * 10 * (x - 100) / 20 + math.sqrt(1 - rho ** 2) * 10 * r.normal(0, 1, 2 * n)\n    t = np.r_[np.zeros(n), np.ones(n)].astype(bool)\n    y = y + 1.0 * t\n    th = np.cov(x, y)[0, 1] / x.var(ddof=1)\n    ya = y - th * (x - x.mean())\n    raw.append(y[t].mean() - y[~t].mean()); cup.append(ya[t].mean() - ya[~t].mean())\nprint("deviasi baku mentah", round(float(np.std(raw)), 4), "CUPED", round(float(np.std(cup)), 4))\nprint("rasio ragam", round(float(np.var(cup) / np.var(raw)), 3), "diharapkan", round(1 - rho ** 2, 3))\nprint("rata rata taksiran mentah", round(float(np.mean(raw)), 3), "CUPED", round(float(np.mean(cup)), 3))\n'
Z4 = '\nimport math\nimport hashlib\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("efek berbeda per segmen: delapan puluh persen pengguna segmen A dengan kenaikan dua poin dan dua puluh persen segmen B dengan penurunan tiga poin, laju dasar sepuluh persen, seribu ulangan untuk n per kelompok dua ribu dan dua puluh ribu, porsi ulangan di mana efek keseluruhan signifikan positif dan efek segmen B signifikan negatif, serta taksiran efek keseluruhan rata rata")\nr = np.random.default_rng(0)\ndef z(a, na, b, nb):\n    pp = (a + b) / (na + nb)\n    return (b / nb - a / na) / np.sqrt(pp * (1 - pp) * (1 / na + 1 / nb))\nprint("n per kelompok | taksiran keseluruhan rata rata | porsi keseluruhan signifikan positif | porsi segmen B signifikan negatif")\nfor n in (2000, 20000):\n    nA = int(0.8 * n); nB = n - nA\n    ca = r.binomial(nA, 0.10, 1000) + r.binomial(nB, 0.10, 1000)\n    cb = r.binomial(nA, 0.12, 1000) + r.binomial(nB, 0.07, 1000)\n    zt = z(ca, n, cb, n)\n    za = r.binomial(nB, 0.10, 1000); zb = r.binomial(nB, 0.07, 1000)\n    zs = z(za, nB, zb, nB)\n    print(n, round(float((cb / n - ca / n).mean()), 4), round(float((zt > 1.96).mean()), 3), round(float((zs < -1.96).mean()), 3))\n'

A1 = """
import hashlib
def bucket(user_id, salt, persen):
    h = int(hashlib.md5((salt + ":" + str(user_id)).encode()).hexdigest(), 16)
    return h % 100 < persen
"""
A2 = """
import math
def ukuran_sampel(p, delta, z_a=1.96, z_b=0.8416):
    return math.ceil(round(2 * (z_a + z_b) ** 2 * p * (1 - p) / delta ** 2, 6))
"""
A3 = """
import math
def z_dua_proporsi(x1, n1, x2, n2):
    if n1 <= 0 or n2 <= 0:
        return None
    pp = (x1 + x2) / (n1 + n2)
    se = math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
    if se == 0:
        return None
    return round((x2 / n2 - x1 / n1) / se, 3)
"""
A4 = """
def peluang_fp_intip(alfa, k):
    return round(1 - (1 - alfa) ** k, 4)
"""
B1 = """
def bonferroni(alfa, m):
    return round(alfa / m, 6)
"""
B2 = """
def holm(pvals, alfa=0.05):
    m = len(pvals)
    urut = sorted(range(m), key=lambda i: pvals[i])
    tolak = [False] * m
    for k, i in enumerate(urut):
        if pvals[i] <= alfa / (m - k):
            tolak[i] = True
        else:
            break
    return tolak
"""
B3 = """
def cuped_theta(x, y):
    n = len(x)
    if n == 0:
        return 0.0
    mx = sum(x) / n
    my = sum(y) / n
    vx = sum((a - mx) ** 2 for a in x)
    if vx == 0:
        return 0.0
    return round(sum((a - mx) * (b - my) for a, b in zip(x, y)) / vx, 4)
"""
B4 = """
def cuped_adjust(y, x, theta):
    if not x:
        return []
    mx = sum(x) / len(x)
    return [round(b - theta * (a - mx), 4) for a, b in zip(x, y)]
"""
C1 = """
import math
def ucb1(menang, coba, total):
    for i, c in enumerate(coba):
        if c == 0:
            return i
    skor = [m / c + math.sqrt(2 * math.log(total) / c) for m, c in zip(menang, coba)]
    return skor.index(max(skor))
"""
C2 = """
def deteksi_rollback(deret, ambang, jendela):
    for i in range(jendela - 1, len(deret)):
        w = deret[i - jendela + 1:i + 1]
        if sum(w) / jendela > ambang:
            return i
    return None
"""
C3 = """
def lift_gabungan(efek, bobot):
    return round(sum(e * b for e, b in zip(efek, bobot)), 4)
"""
C4 = """
import math
def hari_deteksi(n_per_hari, n_butuh):
    if n_per_hari <= 0:
        return None
    return math.ceil(n_butuh / n_per_hari)
"""

l1 = lesson(
    "H6-06-1",
    "Dasar rilis bertahap: pembagian lalu lintas, kenari, ukuran sampel, uji A A, dan ketidakcocokan rasio",
    35,
    [
        "Menjelaskan mengapa model baru dirilis bertahap dan bagaimana lalu lintas dibagi secara stabil",
        "Menghitung ukuran sampel dan lama kenari untuk selisih yang ingin dideteksi",
        "Menunjukkan seberapa besar selisih yang muncul hanya karena kebetulan pada uji A A",
        "Mendeteksi ketidakcocokan rasio sampel sebagai tanda galat pencatatan"
    ],
    [
        tb("Mengapa tidak langsung semua", "Model baru yang menang pada data uji belum tentu menang di produksi. Datanya berbeda, pipa fiturnya berbeda, dan pengguna bereaksi terhadap keputusan model. Merilis ke semua pengguna sekaligus berarti seluruh pengguna menanggung risikonya. Rilis bertahap membatasi risiko itu: model baru melayani sebagian kecil lalu lintas lebih dulu, hasilnya dibandingkan dengan model lama pada waktu yang sama, dan porsinya dinaikkan hanya bila hasilnya sehat. Pelajaran ini mengukur empat dasar yang membuat perbandingan itu dapat dipercaya."),
        tb("Pembagian yang stabil", "Cara pembagian lalu lintas menentukan segalanya. Mengundi tiap permintaan secara acak membuat satu pengguna kadang melihat model lama dan kadang model baru, sehingga pengalamannya tidak konsisten dan pengukuran per pengguna menjadi kabur. Cara yang umum adalah pembagian berdasarkan hash: gabungkan garam eksperimen dengan id pengguna, hitung hash, ambil sisa bagi seratus, lalu masukkan pengguna ke kelompok baru bila hasilnya kurang dari porsi target. Id yang sama selalu jatuh ke kelompok yang sama selama garamnya tetap."),
        CC(X1, "Kode membagi seratus ribu id dengan hash dari garam dan id. Dicetak porsi kelompok baru yang terukur untuk porsi target satu, lima, sepuluh, dan lima puluh persen, kestabilan untuk id yang sama, dan seberapa banyak kelompok sepuluh persen dari garam kedua berada di dalam kelompok sepuluh persen dari garam pertama.", "pembagian_hash.py"),
        tb("Membaca pembagian hash", "Porsi terukur mendekati target: nol koma nol satu nol nol untuk satu persen, nol koma nol empat delapan delapan untuk lima persen, nol koma nol sembilan delapan delapan untuk sepuluh persen, dan nol koma empat sembilan tujuh sembilan untuk lima puluh persen. Id yang sama tetap di kelompok yang sama. Bila garam diganti, kelompok sepuluh persen yang baru hanya sembilan koma tujuh persen berada di dalam kelompok lama, mendekati sepuluh persen yang diharapkan bila dua pembagian saling bebas."),
        tb("Mengapa garam penting", "Hasil terakhir itu alasan setiap eksperimen memakai garam sendiri. Bila dua eksperimen memakai garam yang sama, pengguna yang sama masuk kelompok baru di keduanya, sehingga efek eksperimen pertama bercampur dengan efek eksperimen kedua. Dengan garam berbeda, pembagian saling bebas dan eksperimen dapat berjalan bersamaan tanpa saling mengganggu. Garam juga tidak boleh diubah di tengah eksperimen karena akan memindahkan pengguna antar kelompok."),
        tb("Kenari dan ukuran sampel", "Kenari adalah rilis ke porsi kecil lalu lintas, misalnya satu sampai sepuluh persen, untuk menangkap masalah besar sebelum menyentuh semua pengguna. Pertanyaan praktisnya: berapa lama kenari harus berjalan. Jawabannya bergantung pada selisih yang ingin dideteksi. Untuk dua proporsi, ukuran sampel per kelompok kira kira dua kali kuadrat jumlah z alfa dan z beta, dikali p dikali satu kurang p, dibagi kuadrat selisih."),
        CC(X2, "Kode menghitung ukuran sampel per kelompok untuk galat dasar lima persen yang naik menjadi enam persen, memeriksa daya lewat simulasi, lalu menghitung jam yang dibutuhkan pada lalu lintas dua ratus ribu permintaan per jam untuk porsi kenari satu, lima, dan sepuluh persen.", "kenari_sampel.py"),
        tb("Membaca ukuran sampel", "Untuk mendeteksi kenaikan galat satu poin dibutuhkan sekitar tujuh ribu empat ratus lima puluh tujuh permintaan per kelompok, dan untuk setengah poin sekitar dua puluh sembilan ribu delapan ratus dua puluh tujuh, sekitar empat kali lipat karena selisih berada dalam kuadrat. Simulasi pada ukuran pertama memberi daya sekitar nol koma tujuh enam delapan, sedikit di bawah target nol koma delapan, karena rumus ini hanya pendekatan. Pada kenari satu persen dibutuhkan sekitar tiga koma tujuh tiga jam, pada lima persen sekitar tiga perempat jam, dan pada sepuluh persen sekitar tiga puluh tujuh per seratus jam."),
        tb("Arti kenari", "Kenari kecil bukan berarti kenari lambat selamanya. Pada lalu lintas besar kenari satu persen sudah cukup cepat. Tetapi hitungan ini mengabaikan pola harian dan mingguan, sehingga kenari yang hanya berjalan beberapa jam bisa menangkap jam sibuk saja. Banyak tim mengatur batas bawah durasi, misalnya sehari penuh, selain batas ukuran sampel."),
        tb("Uji A A", "Sebelum memercayai uji A B, jalankan uji A A: dua kelompok yang mendapat model yang sama. Selisih apa pun yang muncul hanya kebetulan, jadi uji A A menunjukkan seberapa besar derau yang harus dilampaui sebuah efek. Uji A A juga memeriksa mesin pembagian dan pencatatan: bila porsi uji A A yang signifikan jauh di atas lima persen pada alfa nol koma nol lima, ada yang salah dengan pipa."),
        CC(X3, "Kode menjalankan dua ribu uji A A untuk laju sepuluh persen pada ukuran sampel per kelompok lima ratus, dua ribu, sepuluh ribu, dan lima puluh ribu. Dicetak simpangan baku selisih, porsi uji dengan selisih mutlak di atas setengah poin, dan porsi uji yang signifikan.", "uji_a_a.py"),
        tb("Membaca uji A A", "Simpangan baku selisih mengecil dari nol koma nol satu delapan enam pada lima ratus ke nol koma nol nol satu sembilan pada lima puluh ribu. Porsi uji dengan selisih mutlak di atas setengah poin turun dari sekitar tujuh puluh delapan persen ke kurang dari satu persen. Porsi yang signifikan tetap sekitar lima persen pada semua ukuran, sesuai alfa. Jadi pada sampel kecil selisih besar adalah hal biasa, sedangkan uji signifikansi menjaga tingkat positif palsu tetap sama."),
        tb("Ketidakcocokan rasio sampel", "Bila pembagian dirancang lima puluh lima puluh tetapi jumlah pengguna yang tercatat jauh dari itu, ada ketidakcocokan rasio sampel. Penyebabnya hampir selalu galat teknis: pencatatan gagal pada satu kelompok, pengguna yang crash tidak tercatat, atau bot disaring tidak seimbang. Masalahnya bukan jumlahnya saja. Pengguna yang hilang biasanya tidak acak, sehingga kelompok yang tersisa tidak lagi sebanding."),
        CC(X4, "Kode membagi seratus ribu pengguna lima puluh lima puluh, lalu pada kelompok baru enam puluh persen pengguna dengan aktivitas di atas persentil sembilan puluh lima gagal tercatat. Dicetak jumlah tiap kelompok, statistik z rasio, dan selisih rata rata aktivitas yang tampak padahal efek sebenarnya nol.", "ketidakcocokan_rasio.py"),
        tb("Membaca ketidakcocokan", "Kelompok kontrol berisi empat puluh sembilan ribu delapan ratus dua puluh pengguna dan kelompok baru empat puluh delapan ribu enam ratus tujuh puluh tiga. Statistik z rasio sekitar minus tiga koma enam lima, jauh di luar yang wajar. Rata rata aktivitas turun dari satu koma enam empat lima menjadi satu koma empat empat, selisih relatif sekitar minus dua belas koma lima persen, padahal model tidak mengubah apa pun. Efek itu murni akibat pengguna aktif yang hilang dari satu sisi."),
        tb("Kebiasaan yang baik", "Periksa rasio sampel sebelum melihat metrik. Bila rasio tidak cocok, hentikan analisis dan cari penyebab teknis, jangan mencoba menyesuaikan angkanya. Uji A A berkala dan pemeriksaan rasio sampel adalah pemeriksaan yang murah dan menangkap banyak kegagalan diam diam sebelum keputusan diambil."),
        tb("Rilis bertahap sebagai tangga", "Dalam praktik rilis bertahap berupa tangga porsi, misalnya satu, lima, dua puluh lima, lalu seratus persen. Tiap anak tangga punya syarat lulus yang ditulis sebelum rilis: metrik galat, latensi, dan metrik bisnis tidak boleh lebih buruk dari batas tertentu, dan rasio sampel harus cocok. Menulis syarat lebih dulu mencegah godaan menafsirkan hasil sesuai harapan setelah melihat angkanya. Anak tangga yang lebih kecil menangkap kerusakan besar dengan murah, sedangkan anak tangga yang lebih besar dibutuhkan untuk selisih kecil yang hanya terlihat pada sampel besar."),
        tb("Dua jenis kegagalan", "Kenari menjawab dua pertanyaan yang berbeda. Pertanyaan pertama: apakah model baru rusak, misalnya galat melonjak, latensi naik, atau keluaran kosong. Itu terlihat cepat dan tidak membutuhkan sampel besar. Pertanyaan kedua: apakah model baru lebih baik daripada yang lama dengan selisih kecil. Itu membutuhkan sampel besar dan waktu lebih lama. Mencampur keduanya membuat tim menunggu terlalu lama untuk hal yang jelas, atau menyimpulkan terlalu cepat untuk hal yang halus."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan laju dan aktivitas yang dipilih sendiri. Rumus ukuran sampel mengasumsikan dua kelompok sama besar, pengamatan bebas, dan uji dua sisi. Ketidakcocokan rasio pada contoh dibuat dengan hilangnya pengguna aktif, sedangkan di dunia nyata penyebabnya beragam dan perlu diselidiki satu per satu."),
        E("H6-06-1-ex1", "mudah", "Tulis fungsi `bucket(user_id, salt, persen)` yang mengembalikan `True` bila `int(md5(salt + \":\" + str(user_id)).hexdigest(), 16) % 100 < persen`, dengan `md5` dari `hashlib` dan teks di-encode. Hasil untuk masukan yang sama harus selalu sama.", ST("bucket", "user_id, salt, persen"), PX("""
assert bucket("u1", "s", 100) is True
assert bucket("u1", "s", 0) is False
assert bucket("u1", "s", 50) == bucket("u1", "s", 50)
assert 400 < sum(bucket("u" + str(i), "s", 50) for i in range(1000)) < 600
"""), "Impor hashlib di dalam fungsi dan bandingkan sisa bagi dengan persen.", X(A1)),
        E("H6-06-1-ex2", "sedang", "Tulis fungsi `ukuran_sampel(p, delta, z_a=1.96, z_b=0.8416)` yang mengembalikan `ceil(round(2 * (z_a + z_b) ** 2 * p * (1 - p) / delta ** 2, 6))` sebagai ukuran sampel per kelompok.", ST("ukuran_sampel", "p, delta, z_a=1.96, z_b=0.8416"), PX("""
assert ukuran_sampel(0.05, 0.01) == 7457
assert ukuran_sampel(0.05, 0.005) == 29827
assert ukuran_sampel(0.5, 0.1) == 393
assert ukuran_sampel(0.1, 0.02) == 3533
"""), "Bulatkan dulu ke enam desimal lalu ambil langit langit.", X(A2)),
        E("H6-06-1-ex3", "sedang", "Tulis fungsi `z_dua_proporsi(x1, n1, x2, n2)` yang mengembalikan statistik z dengan proporsi gabungan `(x1 + x2) / (n1 + n2)`, yaitu `(x2/n2 - x1/n1)` dibagi galat baku, dibulatkan tiga desimal. Kembalikan `None` bila `n1` atau `n2` tidak positif atau galat baku nol.", ST("z_dua_proporsi", "x1, n1, x2, n2"), PX("""
assert z_dua_proporsi(50, 1000, 70, 1000) == 1.883
assert z_dua_proporsi(10, 0, 5, 100) is None
assert z_dua_proporsi(0, 100, 0, 100) is None
assert z_dua_proporsi(100, 1000, 100, 1000) == 0.0
"""), "Galat baku adalah akar dari pp kali satu kurang pp kali jumlah kebalikan n.", X(A3)),
        E("H6-06-1-ex4", "menantang", "Tulis fungsi `peluang_fp_intip(alfa, k)` yang mengembalikan peluang paling tidak satu positif palsu dari `k` pemeriksaan bebas, yaitu `1 - (1 - alfa) ** k` dibulatkan empat desimal.", ST("peluang_fp_intip", "alfa, k"), PX("""
assert peluang_fp_intip(0.05, 1) == 0.05
assert peluang_fp_intip(0.05, 10) == 0.4013
assert peluang_fp_intip(0.01, 5) == 0.049
assert peluang_fp_intip(0, 3) == 0
"""), "Hitung peluang tidak ada positif palsu lalu kurangkan dari satu.", X(A4)),
    ],
    [
        M("Membagi lalu lintas dengan undian acak tiap permintaan.", "Bagi berdasarkan hash dari garam dan id pengguna agar pengguna tetap di kelompok yang sama."),
        M("Memakai garam yang sama untuk beberapa eksperimen.", "Beri tiap eksperimen garam sendiri agar pembagiannya saling bebas."),
        M("Menganalisis metrik sebelum memeriksa rasio sampel.", "Periksa rasio sampel lebih dulu dan hentikan analisis bila tidak cocok."),
    ],
    [
        Q("Mengapa pembagian berdasarkan hash lebih baik daripada undian tiap permintaan?", ["Pengguna yang sama tetap di kelompok yang sama", "Hash lebih cepat dari undian", "Hash menaikkan akurasi model", "Hash menghilangkan derau"], 0, "Id yang sama dan garam yang sama selalu menghasilkan kelompok yang sama.", hint="Pikirkan pengalaman satu pengguna."),
        Q("Bila garam diganti, berapa porsi kelompok sepuluh persen yang baru berada di kelompok lama?", ["Sekitar sepuluh persen", "Seratus persen", "Nol", "Sekitar lima puluh persen"], 0, "Terukur nol koma sembilan tujuh lawan diharapkan nol koma satu.", hint="Pembagiannya saling bebas."),
        Q("Bagaimana ukuran sampel berubah bila selisih yang dideteksi dibagi dua?", ["Sekitar empat kali lebih besar", "Dua kali lebih besar", "Tidak berubah", "Setengahnya"], 0, "Dari tujuh ribu empat ratus lima puluh tujuh ke dua puluh sembilan ribu delapan ratus dua puluh tujuh.", hint="Selisih berada dalam kuadrat."),
        Q("Apa yang ditunjukkan porsi signifikan sekitar lima persen pada uji A A?", ["Uji menjaga tingkat positif palsu sesuai alfa", "Model baru lebih baik", "Sampel terlalu kecil", "Ada galat pencatatan"], 0, "Pada semua ukuran porsinya sekitar nol koma nol lima.", hint="Tidak ada efek sebenarnya."),
        Q("Apa tanda ketidakcocokan rasio sampel dalam contoh?", ["Kelompok baru lebih kecil dan z sekitar minus tiga koma enam lima", "Rata rata aktivitas sama", "Kedua kelompok persis sama besar", "Daya terlalu tinggi"], 0, "Empat puluh delapan ribu enam ratus tujuh puluh tiga lawan empat puluh sembilan ribu delapan ratus dua puluh.", hint="Bandingkan jumlah dua kelompok."),
    ],
    [
        "Bagi lalu lintas dengan hash dari garam eksperimen dan id pengguna, dan beri tiap eksperimen garam sendiri.",
        "Ukuran sampel naik dengan kuadrat kebalikan selisih, jadi setengah selisih butuh sekitar empat kali sampel.",
        "Uji A A menunjukkan derau dan memeriksa pipa pembagian dan pencatatan.",
        "Periksa rasio sampel sebelum metrik, karena pengguna yang hilang tidak acak dan menciptakan efek palsu.",
    ],
    [],
)

l2 = lesson(
    "H6-06-2",
    "Mengambil keputusan dari eksperimen: daya uji, mengintip, efek kebaruan, dan banyak metrik",
    35,
    [
        "Mengukur daya uji pada berbagai ukuran sampel dan selisih",
        "Menunjukkan bahwa mengintip hasil berulang menaikkan positif palsu dan bagaimana koreksi menanganinya",
        "Mengenali efek kebaruan yang meluruh dan memilih jendela pengukuran yang tepat",
        "Menjelaskan koreksi Bonferroni dan Holm untuk banyak metrik"
    ],
    [
        tb("Dari angka ke keputusan", "Melihat selisih pada dua kelompok belum sama dengan memutuskan. Keputusan yang baik membutuhkan tiga hal: tahu seberapa besar peluang sebuah uji menangkap efek yang nyata, tahu kapan boleh melihat hasil, dan tahu berapa banyak pertanyaan yang diajukan pada data yang sama. Pelajaran ini mengukur masing masing dengan simulasi, dan setiap angka berlaku untuk simulasi itu, bukan untuk semua eksperimen."),
        tb("Daya uji", "Daya uji adalah peluang sebuah uji menyatakan signifikan ketika efek memang ada. Daya rendah berbahaya dengan dua cara: efek nyata terlewat, dan efek yang kebetulan lolos cenderung terlihat terlalu besar. Daya bergantung pada ukuran sampel, besar efek, dan laju dasar."),
        CC(Y1, "Kode menghitung daya lewat seribu simulasi untuk laju dasar lima persen pada kenaikan setengah poin dan satu poin, dengan ukuran sampel per kelompok dua ribu, delapan ribu, dan tiga puluh ribu.", "daya_uji.py"),
        tb("Membaca daya", "Pada dua ribu per kelompok daya hanya sekitar nol koma satu satu tiga untuk setengah poin dan nol koma dua delapan sembilan untuk satu poin. Pada delapan ribu daya naik ke nol koma tiga nol satu dan nol koma tujuh delapan enam. Pada tiga puluh ribu daya mencapai nol koma delapan nol empat dan nol koma sembilan sembilan delapan. Jadi sampel yang cukup untuk satu poin sama sekali tidak cukup untuk setengah poin."),
        tb("Arti daya", "Hasil tidak signifikan dari uji berdaya rendah hampir tidak memberi informasi. Itu bukan bukti tidak ada efek, hanya bukti bahwa uji tidak mampu melihatnya. Karena itu ukuran sampel dihitung sebelum eksperimen dimulai, dari selisih terkecil yang masih berarti bagi bisnis, bukan dari data yang sudah terkumpul."),
        tb("Mengintip hasil", "Godaan umum adalah melihat hasil setiap hari dan berhenti begitu terlihat signifikan. Tiap pemeriksaan adalah kesempatan baru untuk positif palsu, sehingga peluang total melebihi alfa. Pemeriksaan berulang boleh dilakukan bila memakai desain yang memang memperhitungkannya, misalnya ambang yang dikoreksi."),
        CC(Y2, "Kode mensimulasikan sepuluh pemeriksaan antara dengan dua ribu pengguna tambahan per kelompok tiap pemeriksaan, berhenti pada pemeriksaan pertama yang signifikan. Dibandingkan satu pemeriksaan akhir, sepuluh pemeriksaan tanpa koreksi, dan sepuluh pemeriksaan dengan ambang Bonferroni, untuk positif palsu pada tanpa efek dan daya pada kenaikan satu poin.", "mengintip.py"),
        tb("Membaca mengintip", "Satu pemeriksaan akhir memberi positif palsu sekitar nol koma nol empat sembilan dan daya nol koma sembilan sembilan empat. Sepuluh pemeriksaan tanpa koreksi menaikkan positif palsu menjadi nol koma satu delapan delapan, hampir empat kali lipat, dengan daya yang nyaris sama. Dengan ambang Bonferroni dua koma delapan nol tujuh positif palsu turun ke nol koma nol dua enam dan daya tetap nol koma sembilan enam satu."),
        tb("Arti koreksi", "Ambang yang lebih ketat membuat mengintip aman, dengan harga daya yang turun sedikit pada contoh ini. Bonferroni cukup konservatif karena pemeriksaan sebenarnya saling berkorelasi, dan ada metode berurutan yang lebih efisien. Prinsipnya sama: aturan berhenti harus ditetapkan sebelum melihat data, dan jumlah pemeriksaan harus dihitung."),
        tb("Efek kebaruan", "Pengguna sering bereaksi kuat terhadap sesuatu yang baru, lalu kembali ke kebiasaan semula. Eksperimen yang hanya berjalan beberapa hari mengukur reaksi itu, bukan efek jangka panjang. Efek kebaruan terlihat sebagai kenaikan besar di awal yang meluruh."),
        CC(Y3, "Kode memodelkan kenaikan sebenarnya yang meluruh secara eksponensial dari kenaikan awal tinggi ke batas setengah poin, dengan lima ribu pengguna per kelompok per hari, dan mencetak kenaikan sebenarnya dan terukur pada beberapa hari serta rata rata terukur untuk tiga jendela hari.", "efek_kebaruan.py"),
        tb("Membaca kebaruan", "Pada hari pertama kenaikan sebenarnya sekitar nol koma nol dua dua sembilan, pada hari ketujuh nol koma nol nol tujuh empat, dan pada hari keempat belas nol koma nol nol lima dua. Kenaikan terukur mengikuti dengan derau kecil karena dirata ratakan dua ratus ulangan. Rata rata hari satu sampai tiga sekitar nol koma nol satu delapan, rata rata empat belas hari sekitar nol koma nol nol sembilan lima, dan rata rata hari sebelas sampai empat belas sekitar nol koma nol nol lima empat."),
        tb("Memilih jendela", "Mengambil keputusan dari tiga hari pertama melebih lebihkan efek jangka panjang sekitar tiga kali lipat pada contoh ini. Yang menyesatkan juga bukan hanya angkanya, tetapi bentuk grafiknya: efek menurun, dan keputusan harus memperhitungkan ke mana ia menuju. Praktik yang baik adalah menjalankan eksperimen cukup lama, melihat tren harian, dan membandingkan pengguna baru yang belum pernah melihat versi lama dengan pengguna lama."),
        tb("Efek rata rata", "Efek keseluruhan adalah rata rata berbobot dari efek bagian bagiannya, entah bagian itu hari, segmen, atau jenis perangkat. Bobotnya adalah porsi tiap bagian. Menghitung rata rata dari bagian bagian itu menunjukkan dari mana angka keseluruhan berasal dan bagian mana yang menarik angkanya naik atau turun."),
        tb("Banyak metrik", "Eksperimen biasanya mengukur banyak metrik sekaligus. Bila sepuluh metrik bebas diuji pada alfa nol koma nol lima padahal tidak ada efek sama sekali, peluang paling tidak satu terlihat signifikan jauh di atas lima persen."),
        CC(Y4, "Kode mensimulasikan sepuluh metrik bebas. Dibandingkan tanpa koreksi, koreksi Bonferroni, dan koreksi Holm untuk peluang paling tidak satu positif palsu saat tanpa efek, dan untuk daya mendeteksi satu metrik yang efeknya tiga simpangan baku.", "banyak_metrik.py"),
        tb("Membaca banyak metrik", "Tanpa koreksi peluang paling tidak satu positif palsu sekitar nol koma tiga sembilan sembilan, sedangkan dengan Bonferroni dan Holm sekitar nol koma nol lima tiga. Harganya terlihat pada daya: untuk satu metrik dengan efek tiga simpangan baku daya turun dari nol koma delapan empat delapan menjadi nol koma lima tujuh lima. Holm dan Bonferroni memberi hasil sama di sini karena hanya satu efek nyata, dan keunggulan Holm baru tampak bila ada beberapa efek."),
        tb("Memilih metrik", "Cara paling kuat mengurangi masalah ini adalah menetapkan satu metrik utama sebelum eksperimen dan menandai metrik lain sebagai pengaman atau penjelas. Metrik utama diuji pada alfa penuh, dan metrik pengaman hanya perlu menunjukkan bahwa tidak ada kemunduran yang berarti."),
        tb("Merencanakan sebelum mulai", "Tiga angka perlu ditulis sebelum eksperimen berjalan: selisih terkecil yang masih berarti, ukuran sampel yang dibutuhkan untuk selisih itu pada daya yang dipilih, dan lama eksperimen dalam hari. Lama dihitung dari ukuran sampel dibagi lalu lintas harian, lalu dibulatkan ke atas ke kelipatan minggu penuh agar pola hari kerja dan akhir pekan terwakili sama. Bila lamanya tidak masuk akal, pilihannya adalah menerima selisih minimum yang lebih besar, mengurangi derau dengan teknik pengurangan ragam, atau memutuskan bahwa eksperimen tidak layak dijalankan."),
        tb("Hasil nol yang berguna", "Hasil tidak signifikan tetap bisa berguna bila uji punya daya cukup. Selang kepercayaan yang sempit di sekitar nol berarti efek yang berarti hampir pasti tidak ada, dan keputusan merilis atau tidak dapat didasarkan pada biaya dan manfaat lain. Selang yang lebar berarti data belum menjawab pertanyaan, dan jawaban yang jujur adalah belum tahu. Melaporkan selang jauh lebih informatif daripada hanya melaporkan signifikan atau tidak."),
        tb("Metrik pengaman", "Selain metrik utama, eksperimen model biasanya memantau metrik pengaman seperti latensi, laju galat, dan keluhan pengguna. Metrik pengaman tidak dipakai untuk membuktikan kemenangan, melainkan untuk memastikan tidak ada kemunduran yang berarti. Karena tujuannya berbeda, ambang untuk metrik pengaman sering ditetapkan sebagai batas kemunduran yang boleh diterima, bukan sebagai uji signifikansi biasa."),
        tb("Batas contoh", "Contoh ini terbatas. Semua adalah simulasi dengan laju, jumlah pemeriksaan, dan metrik bebas yang dipilih sendiri. Metrik nyata sering berkorelasi, sehingga angka positif palsu tanpa koreksi di dunia nyata biasanya lebih kecil dari angka contoh, tetapi tidak nol. Efek kebaruan dimodelkan sebagai peluruhan eksponensial, padahal bentuk nyata bervariasi."),
        E("H6-06-2-ex1", "mudah", "Tulis fungsi `bonferroni(alfa, m)` yang mengembalikan ambang `alfa / m` dibulatkan enam desimal.", ST("bonferroni", "alfa, m"), PX("""
assert bonferroni(0.05, 10) == 0.005
assert bonferroni(0.05, 1) == 0.05
assert bonferroni(0.01, 4) == 0.0025
assert bonferroni(0.05, 3) == 0.016667
"""), "Bagi alfa dengan jumlah uji lalu bulatkan.", X(B1)),
        E("H6-06-2-ex2", "menantang", "Tulis fungsi `holm(pvals, alfa=0.05)` yang mengembalikan daftar boolean menurut urutan asal. Urutkan nilai p dari kecil. Untuk urutan ke `k` (mulai dari nol) tolak bila p kurang dari atau sama dengan `alfa / (m - k)`, dan berhenti pada yang pertama gagal.", ST("holm", "pvals, alfa=0.05"), PX("""
assert holm([0.001, 0.04, 0.03]) == [True, False, False]
assert holm([0.01, 0.02]) == [True, True]
assert holm([]) == []
assert holm([0.5]) == [False]
"""), "Simpan indeks asal saat mengurutkan agar hasil sesuai urutan asal.", X(B2)),
        E("H6-06-2-ex3", "sedang", "Tulis fungsi `hari_deteksi(n_per_hari, n_butuh)` yang mengembalikan jumlah hari `ceil(n_butuh / n_per_hari)`. Kembalikan `None` bila `n_per_hari` nol atau negatif.", ST("hari_deteksi", "n_per_hari, n_butuh"), PX("""
assert hari_deteksi(1000, 7457) == 8
assert hari_deteksi(0, 5) is None
assert hari_deteksi(5000, 5000) == 1
assert hari_deteksi(100, 1) == 1
"""), "Periksa pembagi lebih dulu lalu ambil langit langit.", X(C4)),
        E("H6-06-2-ex4", "sedang", "Tulis fungsi `lift_gabungan(efek, bobot)` yang mengembalikan jumlah `efek[i] * bobot[i]` dibulatkan empat desimal, yaitu efek keseluruhan dari efek tiap bagian.", ST("lift_gabungan", "efek, bobot"), PX("""
assert lift_gabungan([2, -3], [0.8, 0.2]) == 1.0
assert lift_gabungan([1], [1]) == 1.0
assert lift_gabungan([2, -3], [0.5, 0.5]) == -0.5
assert lift_gabungan([], []) == 0.0
"""), "Jumlahkan hasil kali pasangan lalu bulatkan.", X(C3)),
    ],
    [
        M("Menyimpulkan tidak ada efek dari hasil tidak signifikan pada uji berdaya rendah.", "Hitung daya sebelum eksperimen dan laporkan selang kepercayaan, bukan hanya signifikan atau tidak."),
        M("Berhenti begitu hasil pertama terlihat signifikan.", "Tetapkan jumlah pemeriksaan dan ambang terkoreksi sebelum eksperimen berjalan."),
        M("Memutuskan dari beberapa hari pertama saja.", "Jalankan cukup lama untuk melihat tren dan bandingkan pengguna baru dengan pengguna lama."),
    ],
    [
        Q("Berapa daya pada tiga puluh ribu per kelompok untuk kenaikan setengah poin?", ["Sekitar nol koma delapan nol empat", "Sekitar nol koma satu", "Sekitar nol koma lima", "Hampir satu"], 0, "Tabel menunjukkan nol koma delapan nol empat untuk setengah poin dan nol koma sembilan sembilan delapan untuk satu poin.", hint="Baris tiga puluh ribu, kolom pertama."),
        Q("Berapa positif palsu sepuluh pemeriksaan tanpa koreksi pada contoh?", ["Sekitar nol koma satu delapan delapan", "Sekitar nol koma nol lima", "Sekitar nol koma lima", "Nol"], 0, "Hampir empat kali lipat satu pemeriksaan akhir yang sekitar nol koma nol empat sembilan.", hint="Bandingkan dengan satu pemeriksaan akhir."),
        Q("Apa risiko mengambil keputusan dari tiga hari pertama pada efek kebaruan?", ["Efek jangka panjang terlalu dilebihkan", "Efek terlalu diremehkan", "Tidak ada risiko", "Daya turun ke nol"], 0, "Rata rata tiga hari pertama sekitar nol koma nol satu delapan lawan sekitar nol koma nol nol lima empat pada hari terakhir.", hint="Bandingkan rata rata awal dan akhir."),
        Q("Mengapa Holm dan Bonferroni sama dalam contoh banyak metrik?", ["Hanya satu metrik yang punya efek nyata", "Holm selalu sama dengan Bonferroni", "Datanya terlalu besar", "Daya nol"], 0, "Keunggulan Holm baru muncul bila ada beberapa efek nyata.", hint="Berapa metrik yang diberi efek?"),
        Q("Apa cara paling kuat mengurangi masalah banyak metrik?", ["Menetapkan satu metrik utama sebelum eksperimen", "Menambah metrik", "Menghapus koreksi", "Melihat hasil lebih sering"], 0, "Metrik utama diuji pada alfa penuh dan lainnya menjadi pengaman.", hint="Tentukan sebelum melihat data."),
    ],
    [
        "Hitung ukuran sampel dari selisih terkecil yang berarti sebelum eksperimen, karena uji berdaya rendah hampir tidak memberi informasi.",
        "Mengintip berulang tanpa koreksi menaikkan positif palsu, jadi tetapkan jumlah pemeriksaan dan ambang lebih dulu.",
        "Efek kebaruan meluruh, sehingga jendela pendek melebihkan efek jangka panjang.",
        "Banyak metrik menaikkan peluang positif palsu, jadi pilih satu metrik utama dan koreksi sisanya.",
    ],
    [],
)

l3 = lesson(
    "H6-06-3",
    "Rilis yang adaptif: bandit, pemicu mundur otomatis, pengurangan ragam CUPED, dan efek per segmen",
    35,
    [
        "Membandingkan pembagian tetap dengan bandit Thompson pada jumlah sukses",
        "Merancang pemicu mundur otomatis dan mengukur keseimbangan antara alarm palsu dan kecepatan",
        "Menjelaskan CUPED dan mengukur pengurangan ragamnya",
        "Menunjukkan bahwa efek keseluruhan dapat menyembunyikan segmen yang dirugikan"
    ],
    [
        tb("Melampaui uji dua kelompok", "Uji dua kelompok yang tetap adalah titik awal, tetapi rilis nyata sering membutuhkan lebih: mengalihkan lalu lintas ke varian yang lebih baik selama eksperimen, mundur otomatis saat ada kerusakan, mengurangi derau agar eksperimen lebih cepat, dan memeriksa apakah ada kelompok pengguna yang dirugikan. Pelajaran ini mengukur keempatnya dengan simulasi."),
        tb("Bandit", "Pada uji tetap, tiap varian mendapat porsi lalu lintas yang sama sampai selesai, termasuk varian yang jelas buruk. Bandit mengalihkan porsi secara bertahap ke varian yang tampak lebih baik. Thompson sampling melakukannya dengan mengambil satu nilai acak dari distribusi keyakinan tiap varian, lalu memilih varian dengan nilai tertinggi. Varian yang belum pasti tetap sesekali terpilih, sehingga eksplorasi berlangsung sendiri."),
        CC(Z1, "Kode membandingkan pembagian tetap sepertiga sepertiga sepertiga dengan Thompson sampling Beta untuk tiga varian dengan laju sukses sepuluh, dua belas, dan lima belas persen pada dua puluh ribu permintaan, rata rata tiga puluh ulangan. Dicetak jumlah sukses rata rata dan porsi lalu lintas ke varian terbaik.", "bandit_thompson.py"),
        tb("Membaca bandit", "Pembagian tetap menghasilkan sekitar dua ribu empat ratus enam puluh tujuh koma sembilan sukses dengan sepertiga lalu lintas ke varian terbaik. Thompson menghasilkan sekitar dua ribu sembilan ratus enam puluh tujuh koma enam sukses dengan sekitar sembilan puluh tiga persen lalu lintas ke varian terbaik. Maksimum teoretis, bila varian terbaik dipilih sejak awal, adalah tiga ribu. Kerugian terhadap maksimum turun dari sekitar lima ratus tiga puluh dua menjadi sekitar tiga puluh dua."),
        tb("Harga bandit", "Bandit tidak gratis. Karena lalu lintas tidak seimbang, selisih antar varian yang tidak terpilih diperkirakan dengan kurang pasti, dan analisis sesudahnya lebih rumit daripada uji tetap. Bandit cocok bila biaya merugi tinggi dan tujuannya memaksimalkan hasil selama berjalan, misalnya memilih tampilan, dan kurang cocok bila tujuannya mengukur efek dengan tepat untuk keputusan sekali saja. Contoh ini juga mengasumsikan laju sukses tetap, padahal laju nyata bisa berubah sepanjang hari."),
        tb("Mundur otomatis", "Rilis yang rusak harus bisa dimundurkan dengan cepat, dan manusia sering terlalu lambat. Pemicu otomatis memantau metrik seperti laju galat pada jendela W permintaan terakhir dan memicu mundur bila melebihi ambang. Ambang yang terlalu rendah menimbulkan alarm palsu, dan ambang yang terlalu tinggi membuat kerusakan terlambat terdeteksi."),
        CC(Z2, "Kode memakai laju galat dasar lima persen dan ambang lima persen ditambah tiga kali simpangan baku jendela. Kerusakan menaikkan laju ke tujuh persen. Untuk jendela seratus, lima ratus, dan dua ribu permintaan dicetak ambang, porsi jendela sehat di atas ambang, dan rata rata permintaan sampai terdeteksi dari dua ratus ulangan.", "pemicu_mundur.py"),
        tb("Membaca pemicu", "Ambang menyempit dari nol koma satu satu lima empat pada jendela seratus ke nol koma nol enam empat enam pada dua ribu. Porsi jendela sehat di atas ambang kecil di semuanya, sekitar nol koma nol nol dua delapan, nol koma nol nol empat empat, dan nol. Rata rata permintaan sampai terdeteksi naik dari sekitar tujuh ratus sebelas ke sekitar seribu dan lalu dua ribu tujuh puluh tiga. Jendela besar lebih tenang tetapi lebih lambat."),
        tb("Arti pemicu", "Dua catatan penting. Pertama, waktu deteksi dihitung dari awal kerusakan dan mencakup lebar jendela, sehingga jendela besar tidak mungkin lebih cepat dari lebarnya. Kedua, ulangan yang tidak pernah terdeteksi dicatat sebagai enam ribu, jadi rata rata untuk jendela kecil mengandung deteksi yang terjadi karena derau. Jendela seratus mendeteksi relatif cepat bukan karena pembacaannya tajam, tetapi karena ambangnya tinggi dan sesekali dilampaui kebetulan. Penjelasan ini masuk akal, tetapi tidak diuji terpisah dalam contoh. Pada praktiknya jendela dipadukan dengan syarat beberapa jendela berturut turut."),
        tb("Pengurangan ragam", "Derau eksperimen sebagian berasal dari perbedaan lama antar pengguna yang tidak ada hubungannya dengan model, misalnya pengguna yang memang aktif sejak sebelum eksperimen. CUPED memakai metrik pra eksperimen x yang berkorelasi dengan metrik y untuk mengurangi derau itu. Metrik disesuaikan menjadi y dikurangi theta kali x dikurangi rata rata x, dengan theta kovarians x dan y dibagi ragam x. Penyesuaian tidak mengubah efek yang diharapkan karena x diukur sebelum perlakuan."),
        CC(Z3, "Kode mensimulasikan metrik y yang berkorelasi nol koma enam dengan metrik pra eksperimen x pada dua ribu pengguna per kelompok dan efek sebenarnya satu satuan. Dibandingkan simpangan baku taksiran efek tanpa dan dengan penyesuaian CUPED serta rata rata taksiran dari seribu ulangan.", "cuped.py"),
        tb("Membaca CUPED", "Simpangan baku taksiran turun dari sekitar nol koma tiga nol dua satu menjadi sekitar nol koma dua empat dua empat. Rasio ragam sekitar nol koma enam empat empat, cocok dengan satu kurang kuadrat korelasi, yaitu satu kurang nol koma tiga enam yang sama dengan nol koma enam empat. Rata rata taksiran hampir tidak berubah, sekitar nol koma sembilan delapan empat tanpa penyesuaian dan nol koma sembilan sembilan tiga dengan penyesuaian, keduanya dekat satu."),
        tb("Arti CUPED", "Ragam turun sekitar tiga puluh enam persen, yang sama dengan sampel lebih sedikit pada hasil yang sama, atau eksperimen lebih pendek. Manfaatnya bergantung pada korelasi: bila x hampir tidak berkorelasi dengan y, penyesuaian hampir tidak membantu. Pengguna baru tidak punya x sehingga tidak ikut diperbaiki."),
        tb("Efek per segmen", "Efek keseluruhan adalah rata rata berbobot dari efek tiap segmen. Rata rata yang positif dapat menutupi segmen yang dirugikan. Pada contoh ini delapan puluh persen pengguna naik dua poin dan dua puluh persen turun tiga poin, sehingga efek keseluruhan sekitar satu poin."),
        CC(Z4, "Kode mensimulasikan segmen A yang naik dua poin dan segmen B yang turun tiga poin dengan laju dasar sepuluh persen. Dicetak taksiran efek keseluruhan rata rata, porsi ulangan di mana efek keseluruhan signifikan positif, dan porsi ulangan di mana segmen B signifikan negatif, untuk dua ribu dan dua puluh ribu per kelompok.", "efek_segmen.py"),
        tb("Membaca segmen", "Pada dua ribu per kelompok efek keseluruhan terlihat sekitar nol koma nol satu nol empat, signifikan positif hanya pada sekitar dua puluh satu persen ulangan, dan segmen B terdeteksi turun pada sekitar tiga puluh satu persen. Pada dua puluh ribu efek keseluruhan signifikan positif pada sekitar sembilan puluh persen ulangan, dan segmen B terdeteksi turun pada hampir semua. Jadi eksperimen yang cukup besar menyetujui rilis sambil melihat segmen yang dirugikan, sedangkan yang kecil sering tidak melihat keduanya."),
        tb("Memeriksa segmen dengan hati hati", "Memeriksa banyak segmen membawa kembali masalah banyak metrik, sehingga pilih segmen yang penting dan ditetapkan sebelumnya, misalnya wilayah, perangkat, dan pengguna baru lawan lama. Bila ada segmen dengan kemunduran, keputusannya soal nilai, bukan sekadar statistik: apakah kenaikan bagi sebagian besar pengguna sepadan dengan kerugian bagi sebagian kecil."),
        tb("Memilih pendekatan", "Ringkasnya, tiap alat menjawab pertanyaan berbeda. Uji tetap menjawab seberapa besar efeknya dengan ketidakpastian yang jelas. Bandit menjawab bagaimana memaksimalkan hasil selama belajar. Pemicu mundur menjawab bagaimana membatasi kerusakan ketika sesuatu salah. CUPED menjawab bagaimana mendapat jawaban yang sama dengan lebih sedikit pengguna. Analisis segmen menjawab siapa yang diuntungkan dan siapa yang dirugikan. Rilis yang matang biasanya memakai beberapa sekaligus, tetapi tiap alat perlu dipakai untuk pertanyaan yang cocok dengannya."),
        tb("Mencatat keputusan", "Apa pun alat yang dipakai, catat hipotesis, metrik utama, ukuran sampel, aturan berhenti, dan hasil akhir, termasuk eksperimen yang tidak menemukan apa apa. Catatan itu mencegah pengulangan eksperimen yang sama, memungkinkan peninjauan keputusan di kemudian hari, dan membuat tim jujur tentang berapa banyak hal yang dicoba sebelum sesuatu berhasil. Eksperimen yang hasilnya tidak disimpan akan memunculkan positif palsu yang sama berulang kali."),
        tb("Batas contoh", "Contoh ini terbatas. Semua adalah simulasi dengan laju yang dipilih sendiri. Bandit mengasumsikan laju tetap dan umpan balik segera. Pemicu mundur mengasumsikan galat bebas antar permintaan. CUPED mengasumsikan korelasi tetap antara metrik pra dan pasca eksperimen. Pembagian segmen dibuat tepat dua, padahal segmen nyata tumpang tindih."),
        E("H6-06-3-ex1", "sedang", "Tulis fungsi `ucb1(menang, coba, total)` yang mengembalikan indeks lengan dengan skor tertinggi, yaitu `menang / coba + sqrt(2 * ln(total) / coba)`. Bila ada lengan dengan `coba` nol, kembalikan indeks pertama yang belum dicoba. Pada skor sama pilih indeks terkecil.", ST("ucb1", "menang, coba, total"), PX("""
assert ucb1([5, 3], [10, 10], 20) == 0
assert ucb1([0, 0], [0, 0], 0) == 0
assert ucb1([1, 5], [1, 10], 11) == 0
assert ucb1([5, 1], [100, 1], 101) == 1
"""), "Periksa lengan yang belum dicoba lebih dulu sebelum menghitung skor.", X(C1)),
        E("H6-06-3-ex2", "sedang", "Tulis fungsi `deteksi_rollback(deret, ambang, jendela)` yang mengembalikan indeks pertama `i` di mana rata rata `jendela` nilai terakhir hingga `i` lebih besar dari `ambang`. Kembalikan `None` bila tidak pernah terjadi.", ST("deteksi_rollback", "deret, ambang, jendela"), PX("""
assert deteksi_rollback([0, 0, 1, 1, 1], 0.5, 3) == 3
assert deteksi_rollback([0, 0], 0.5, 3) is None
assert deteksi_rollback([1], 0.5, 1) == 0
assert deteksi_rollback([], 0.1, 2) is None
"""), "Mulai dari indeks `jendela - 1` dan hitung rata rata irisan.", X(C2)),
        E("H6-06-3-ex3", "sedang", "Tulis fungsi `cuped_theta(x, y)` yang mengembalikan jumlah `(a - mx) * (b - my)` dibagi jumlah `(a - mx) ** 2`, dibulatkan empat desimal. Kembalikan `0.0` bila daftar kosong atau ragam `x` nol.", ST("cuped_theta", "x, y"), PX("""
assert cuped_theta([1, 2, 3], [2, 4, 6]) == 2.0
assert cuped_theta([1, 1, 1], [1, 2, 3]) == 0.0
assert cuped_theta([1, 2], [1, 1]) == 0.0
assert cuped_theta([0, 1, 2, 3], [1, 3, 5, 7]) == 2.0
"""), "Hitung rata rata `x` dan `y` lebih dulu.", X(B3)),
        E("H6-06-3-ex4", "mudah", "Tulis fungsi `cuped_adjust(y, x, theta)` yang mengembalikan daftar `y[i] - theta * (x[i] - mean(x))` dibulatkan empat desimal. Kembalikan daftar kosong bila `x` kosong.", ST("cuped_adjust", "y, x, theta"), PX("""
assert cuped_adjust([2, 4, 6], [1, 2, 3], 2) == [4.0, 4.0, 4.0]
assert cuped_adjust([], [], 1) == []
assert cuped_adjust([5, 5], [1, 3], 0) == [5.0, 5.0]
assert cuped_adjust([1, 2], [0, 2], 0.5) == [1.5, 1.5]
"""), "Kurangi rata rata `x` dari tiap `x` sebelum dikali theta.", X(B4)),
    ],
    [
        M("Memakai bandit untuk mengukur efek yang tepat bagi keputusan sekali saja.", "Pakai uji tetap bila tujuannya estimasi efek, dan bandit bila tujuannya memaksimalkan hasil selama berjalan."),
        M("Memicu mundur dari satu jendela kecil dengan ambang rendah.", "Pilih lebar jendela dan ambang dari alarm palsu dan kecepatan yang diukur, dan syaratkan beberapa jendela berturut turut."),
        M("Hanya melihat efek keseluruhan.", "Periksa segmen penting yang ditetapkan sebelumnya dan putuskan secara sadar bila ada yang dirugikan."),
    ],
    [
        Q("Berapa kerugian terhadap maksimum pada Thompson dalam contoh?", ["Sekitar tiga puluh dua sukses", "Sekitar lima ratus tiga puluh dua", "Nol", "Sekitar tiga ribu"], 0, "Tiga ribu dikurangi sekitar dua ribu sembilan ratus enam puluh tujuh koma enam.", hint="Maksimum dikurangi rata rata Thompson."),
        Q("Mengapa jendela besar lebih lambat mendeteksi kerusakan?", ["Waktu deteksi mencakup lebar jendela", "Jendela besar tidak sensitif", "Kerusakan lebih kecil", "Ambangnya lebih tinggi"], 0, "Rata rata permintaan sampai terdeteksi naik dari sekitar tujuh ratus sebelas menjadi sekitar dua ribu tujuh puluh tiga.", hint="Jendela perlu terisi."),
        Q("Berapa rasio ragam CUPED pada contoh?", ["Sekitar nol koma enam empat empat", "Sekitar satu", "Sekitar nol koma satu", "Sekitar dua"], 0, "Cocok dengan satu kurang kuadrat korelasi nol koma enam.", hint="Bandingkan ragam dengan dan tanpa penyesuaian."),
        Q("Apa yang terjadi pada rata rata taksiran efek setelah CUPED?", ["Hampir tidak berubah", "Naik dua kali", "Menjadi nol", "Berubah arah"], 0, "Sekitar nol koma sembilan delapan empat dan nol koma sembilan sembilan tiga.", hint="x diukur sebelum perlakuan."),
        Q("Apa pelajaran dari contoh segmen pada dua ribu per kelompok?", ["Efek keseluruhan sering tidak terdeteksi dan segmen yang dirugikan juga sering terlewat", "Segmen selalu terdeteksi", "Efek keseluruhan selalu signifikan", "Ukuran sampel tidak penting"], 0, "Sekitar dua puluh satu persen dan tiga puluh satu persen lawan sekitar sembilan puluh persen dan hampir semuanya pada dua puluh ribu.", hint="Bandingkan dua ukuran sampel."),
    ],
    [
        "Bandit memaksimalkan hasil selama berjalan, sedangkan uji tetap lebih cocok untuk mengukur efek yang tepat.",
        "Jendela dan ambang pemicu mundur mengatur keseimbangan antara alarm palsu dan kecepatan deteksi.",
        "CUPED memangkas ragam sebesar kuadrat korelasi dengan metrik pra eksperimen tanpa mengubah efek yang diharapkan.",
        "Periksa segmen penting yang ditetapkan sebelumnya karena rata rata positif dapat menutupi kerugian bagi sebagian pengguna.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 6"}]
write_module("H6", 6, "Rilis bertahap", 105, [
    "Membagi lalu lintas secara stabil dan menghitung ukuran sampel, uji A A, dan ketidakcocokan rasio",
    "Mengambil keputusan dari eksperimen dengan memperhitungkan daya, mengintip, efek kebaruan, dan banyak metrik",
    "Memakai bandit, pemicu mundur, CUPED, dan analisis segmen pada rilis"
], [l1, l2, l3], video, REF)
