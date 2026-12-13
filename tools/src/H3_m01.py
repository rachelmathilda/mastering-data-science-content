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

X1 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(1)\nN = 100000\nt = np.arange(N)\ny = 50 + 20 * t / N + r.normal(0, 10, N)\nbenar = float(y.mean())\nprint("populasi seratus ribu baris dengan tren naik terhadap waktu, rata rata benar", round(benar, 2))\nprint("seribu baris pertama (kemudahan)", round(float(y[:1000].mean()), 2), "| seribu baris terakhir", round(float(y[-1000:].mean()), 2))\ngal = []\nfor _ in range(500):\n    idx = r.choice(N, 1000, replace=False)\n    gal.append(float(y[idx].mean()) - benar)\ngal = np.array(gal)\nprint("acak sederhana seribu baris, lima ratus ulangan: galat rata rata", round(float(gal.mean()), 3), "simpangan", round(float(gal.std()), 3))\nprint("bagian ulangan dengan galat mutlak di bawah satu", round(float((np.abs(gal) < 1).mean()), 3))\nprint("galat kemudahan pertama", round(float(y[:1000].mean()) - benar, 2), "galat kemudahan terakhir", round(float(y[-1000:].mean()) - benar, 2))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(2)\nukuran = {"umum": 70000, "menengah": 25000, "langka": 5000}\nparam = {"umum": (40, 10), "menengah": (60, 10), "langka": (120, 20)}\npop = {k: r.normal(param[k][0], param[k][1], ukuran[k]) for k in ukuran}\nsemua = np.concatenate(list(pop.values()))\nlabel = np.concatenate([np.full(ukuran[k], i) for i, k in enumerate(ukuran)])\nbenar = float(semua.mean())\nn = 300\nalok = {"umum": 210, "menengah": 75, "langka": 15}\nacak, strat, sedikit = [], [], 0\nfor _ in range(3000):\n    idx = r.choice(len(semua), n, replace=False)\n    acak.append(float(semua[idx].mean()))\n    if int((label[idx] == 2).sum()) < 5:\n        sedikit += 1\n    m = 0.0\n    for k in ukuran:\n        s = r.choice(pop[k], alok[k], replace=False)\n        m += ukuran[k] / len(semua) * float(s.mean())\n    strat.append(m)\nprint("populasi seratus ribu, tiga segmen 70 persen, 25 persen, 5 persen; rata rata benar", round(benar, 3))\nprint("acak sederhana tiga ratus: rata rata taksiran", round(float(np.mean(acak)), 3), "simpangan", round(float(np.std(acak)), 3))\nprint("stratifikasi proporsional: rata rata taksiran", round(float(np.mean(strat)), 3), "simpangan", round(float(np.std(strat)), 3))\nprint("bagian sampel acak dengan kurang dari lima contoh segmen langka", round(sedikit / 3000, 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(3)\nsd = 15.0\nprint("populasi normal dengan simpangan lima belas, dua ribu ulangan")\nprint("n | simpangan rata rata sampel | teori sd per akar n | rasio terhadap n sebelumnya")\nprev = None\nfor n in [100, 400, 1600, 6400]:\n    m = r.normal(100, sd, (2000, n)).mean(axis=1)\n    e = float(m.std())\n    print(n, round(e, 4), round(sd / math.sqrt(n), 4), "-" if prev is None else round(prev / e, 2))\n    prev = e\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(4)\nN = 50000\nlangka = r.random(N) < 0.05\ny = np.where(langka, r.normal(100, 15, N), r.normal(30, 10, N))\nbenar = float(y.mean())\niL = np.flatnonzero(langka)\niU = np.flatnonzero(~langka)\npL = 300 / len(iL)\npU = 700 / len(iU)\nbt, bm, bp = [], [], []\nneff = []\nfor _ in range(1000):\n    a = r.choice(iL, 300, replace=False)\n    b = r.choice(iU, 700, replace=False)\n    idx = np.concatenate([a, b])\n    w = np.concatenate([np.full(300, 1 / pL), np.full(700, 1 / pU)])\n    bt.append(float(y[idx].mean()))\n    bm.append(float((y[idx] * w).sum() / w.sum()))\n    neff.append(float(w.sum() ** 2 / (w ** 2).sum()))\n    bp.append(float(y[r.choice(N, 1000, replace=False)].mean()))\nprint("populasi lima puluh ribu, lima persen segmen langka; rata rata benar", round(benar, 3))\nprint("peluang pilih: langka", round(pL, 3), "lainnya", round(pU, 4), "bobot invers", round(1 / pL, 1), round(1 / pU, 1))\nprint("sampel dengan oversampling tanpa bobot: rata rata taksiran", round(float(np.mean(bt)), 3), "simpangan", round(float(np.std(bt)), 3))\nprint("sampel dengan oversampling berbobot invers: rata rata taksiran", round(float(np.mean(bm)), 3), "simpangan", round(float(np.std(bm)), 3))\nprint("acak proporsional seribu: rata rata taksiran", round(float(np.mean(bp)), 3), "simpangan", round(float(np.std(bp)), 3))\nprint("ukuran sampel efektif Kish", round(float(np.mean(neff)), 1), "dari seribu")\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nn, k, runs = 100, 10, 8000\ndef r_klasik(rng):\n    res = list(range(k))\n    for i in range(k, n):\n        j = rng.randint(0, i)\n        if j < k:\n            res[j] = i\n    return res\ndef pertama(rng):\n    return list(range(k))\ndef separuh(rng):\n    res = list(range(k))\n    for i in range(k, n):\n        if rng.random() < 0.5:\n            res[rng.randrange(k)] = i\n    return res\nprint("aliran seratus butir, reservoir sepuluh, delapan ribu ulangan; peluang ideal tiap butir", k / n)\nfor nama, f in [("algoritma R", r_klasik), ("simpan sepuluh pertama", pertama), ("ganti dengan peluang setengah", separuh)]:\n    rng = random.Random(1)\n    hitung = np.zeros(n)\n    for _ in range(runs):\n        for i in f(rng):\n            hitung[i] += 1\n    fr = hitung / runs\n    print(nama, "| awal", round(float(fr[:10].mean()), 3), "| tengah", round(float(fr[45:55].mean()), 3), "| akhir", round(float(fr[-10:].mean()), 3), "| terkecil", round(float(fr.min()), 3), "| terbesar", round(float(fr.max()), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(5)\nN = 400000\ng = r.random(N) < 0.6\npuas = np.where(g, r.random(N) < 0.8, r.random(N) < 0.4)\nbenar = float(puas.mean())\ndef hasil(resp, nama):\n    ix = np.flatnonzero(resp)\n    naif = float(puas[ix].mean())\n    pa = g.mean()\n    pb = 1 - pa\n    ma = puas[ix][g[ix]].mean()\n    mb = puas[ix][~g[ix]].mean()\n    bobot = float(pa * ma + pb * mb)\n    print(nama, "| responden", len(ix), "| naif", round(naif, 3), "| pascastrata", round(bobot, 3))\nprint("empat ratus ribu pengguna, kelompok A 60 persen puas 0,8, kelompok B puas 0,4, rata rata benar", round(benar, 3))\nresp1 = np.where(g, r.random(N) < 0.5, r.random(N) < 0.1)\nhasil(resp1, "respons bergantung pada kelompok")\nresp2 = np.where(puas, r.random(N) < 0.4, r.random(N) < 0.1)\nhasil(resp2, "respons bergantung pada kepuasan")\nkecil = np.zeros(N, dtype=bool)\nkecil[np.flatnonzero(resp2)[:300]] = True\nhasil(kecil, "respons bergantung pada kepuasan, tiga ratus responden")\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nr = np.random.default_rng(6)\nn = 60000\nx1 = r.normal(0, 1, n)\nx2 = r.normal(0, 1, n)\np = 1 / (1 + np.exp(-(-1.5 + 0.8 * x1 + 1.2 * np.maximum(x1, 0) ** 2 + 0.8 * x2)))\ny = (r.random(n) < p).astype(int)\nX = np.column_stack([x1, x2])\nsetuju = x1 < 0.3\ntr = np.arange(n) % 2 == 0\nte = ~tr\ndef fit(mask):\n    return LogisticRegression().fit(X[mask], y[mask])\nm_sel = fit(tr & setuju)\nm_all = fit(tr)\nexplor = tr & ~setuju & (r.random(n) < 0.1)\nm_exp = fit((tr & setuju) | explor)\ntolak = te & ~setuju\nprint("enam puluh ribu pelamar, disetujui bila x1 kurang dari nol koma tiga, label hanya untuk yang disetujui")\nprint("bagian disetujui", round(float(setuju.mean()), 3), "laju gagal bayar nyata pada yang ditolak", round(float(y[tolak].mean()), 3))\nfor nama, m in [("dilatih pada disetujui saja", m_sel), ("dilatih pada semua", m_all), ("disetujui ditambah sepuluh persen penjelajahan acak", m_exp)]:\n    pr = m.predict_proba(X[te])[:, 1]\n    pt = m.predict_proba(X[tolak])[:, 1]\n    print(nama, "| AUC semua", round(float(roc_auc_score(y[te], pr)), 3), "| rata rata prediksi pada yang ditolak", round(float(pt.mean()), 3), "| koefisien", np.round(m.coef_[0], 2).tolist())\nprint("jumlah contoh penjelajahan", int(explor.sum()))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nr = np.random.default_rng(7)\nT = 20\nper = 2000\ndef data(t):\n    th = 0.12 * t\n    w = np.array([math.cos(th), math.sin(th)])\n    X = r.normal(0, 1, (per, 2))\n    y = ((X @ w + r.normal(0, 0.3, per)) > 0).astype(int)\n    return X, y\nD = [data(t) for t in range(T + 1)]\nXte, yte = D[T]\ndef acc(Xs, ys, w=None):\n    m = LogisticRegression().fit(Xs, ys, sample_weight=w)\n    return float((m.predict(Xte) == yte).mean())\nXa = np.vstack([D[t][0] for t in range(T)])\nya = np.concatenate([D[t][1] for t in range(T)])\numur = np.concatenate([np.full(per, T - 1 - t) for t in range(T)])\nprint("dua puluh periode, hubungan fitur dan label berputar pelan, uji pada periode terbaru")\nprint("semua riwayat", round(acc(Xa, ya), 3))\nfor jendela in [1, 3, 5]:\n    m = umur < jendela\n    print("hanya", jendela, "periode terakhir", round(acc(Xa[m], ya[m]), 3))\nfor ph in [2, 4, 8]:\n    print("bobot meluruh paruh", ph, "periode", round(acc(Xa, ya, 0.5 ** (umur / ph)), 3))\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(8)\nN = 200000\numur = r.normal(35, 10, N)\npendapatan = r.lognormal(math.log(5), 0.6, N)\nkota = r.choice(4, N, p=[0.4, 0.3, 0.2, 0.1])\ndef smd(a, b):\n    s = math.sqrt((a.var() + b.var()) / 2)\n    return float((a.mean() - b.mean()) / s)\ndef tvd(a, b):\n    pa = np.bincount(a, minlength=4) / len(a)\n    pb = np.bincount(b, minlength=4) / len(b)\n    return float(0.5 * np.abs(pa - pb).sum())\nacak = r.choice(N, 2000, replace=False)\nrank = pendapatan.argsort().argsort() / N\nbobot = rank ** 3\nbobot = bobot / bobot.sum()\nmudah = r.choice(N, 2000, replace=False, p=bobot)\nprint("populasi dua ratus ribu, sampel dua ribu; selisih terstandar diatas nol koma satu ditandai")\nprint("sampel | SMD umur | SMD pendapatan | TVD kota")\nfor nama, s in [("acak", acak), ("kemudahan, condong pendapatan tinggi", mudah)]:\n    print(nama, round(smd(umur[s], umur), 3), round(smd(pendapatan[s], pendapatan), 3), round(tvd(kota[s], kota), 3))\nprint("pendapatan rata rata populasi", round(float(pendapatan.mean()), 2), "acak", round(float(pendapatan[acak].mean()), 2), "kemudahan", round(float(pendapatan[mudah].mean()), 2))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(9)\npop = r.lognormal(0, 1, 200000)\nmu = float(pop.mean())\nmed = float(np.median(pop))\nn = 50\nB = 400\nreps = 500\nhit = {"normal rata rata": 0, "bootstrap rata rata": 0, "bootstrap median": 0}\nlebar = {k: [] for k in hit}\nfor _ in range(reps):\n    s = r.choice(pop, n, replace=False)\n    se = s.std(ddof=1) / math.sqrt(n)\n    lo, hi = s.mean() - 1.96 * se, s.mean() + 1.96 * se\n    hit["normal rata rata"] += lo <= mu <= hi\n    lebar["normal rata rata"].append(hi - lo)\n    bs = s[r.integers(0, n, (B, n))]\n    bm = bs.mean(axis=1)\n    lo, hi = np.percentile(bm, [2.5, 97.5])\n    hit["bootstrap rata rata"] += lo <= mu <= hi\n    lebar["bootstrap rata rata"].append(hi - lo)\n    bd = np.median(bs, axis=1)\n    lo, hi = np.percentile(bd, [2.5, 97.5])\n    hit["bootstrap median"] += lo <= med <= hi\n    lebar["bootstrap median"].append(hi - lo)\nprint("populasi lognormal condong, rata rata", round(mu, 3), "median", round(med, 3), "n", n, "ulangan", reps)\nfor k in hit:\n    print(k, "| cakupan", round(hit[k] / reps, 3), "| lebar rata rata", round(float(np.mean(lebar[k])), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom scipy.stats import binom\nr = np.random.default_rng(10)\nk = 30\nprint("berapa baris yang perlu diambil agar mendapat setidaknya tiga puluh contoh positif")\nprint("laju | n untuk harapan tiga puluh | peluang cukup di n itu | n untuk peluang sembilan puluh lima persen | cek simulasi")\nfor p in [0.05, 0.01, 0.001]:\n    n1 = math.ceil(k / p)\n    pr = float(binom.sf(k - 1, n1, p))\n    lo, hi = n1, n1 * 4\n    while lo < hi:\n        mid = (lo + hi) // 2\n        if binom.sf(k - 1, mid, p) >= 0.95:\n            hi = mid\n        else:\n            lo = mid + 1\n    sim = float((r.binomial(lo, p, 20000) >= k).mean())\n    print(p, n1, round(pr, 3), lo, round(sim, 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(11)\nN = 100000\nkel = r.choice(3, N, p=[0.6, 0.3, 0.1])\ngal_p = np.array([0.02, 0.15, 0.4])\nsalah = (r.random(N) < gal_p[kel]).astype(int)\nbenar = float(salah.mean())\nn = 300\ndef acak():\n    idx = r.choice(N, n, replace=False)\n    return float(salah[idx].mean())\ndef prop():\n    m = 0.0\n    for c, a in zip(range(3), [180, 90, 30]):\n        i = np.flatnonzero(kel == c)\n        m += len(i) / N * float(salah[r.choice(i, a, replace=False)].mean())\n    return m\ndef neyman():\n    sd = np.sqrt(gal_p * (1 - gal_p))\n    bagian = np.array([np.sum(kel == c) for c in range(3)]) / N\n    a = sd * bagian\n    alok = np.maximum(2, np.round(n * a / a.sum()).astype(int))\n    m = 0.0\n    for c in range(3):\n        i = np.flatnonzero(kel == c)\n        m += len(i) / N * float(salah[r.choice(i, int(alok[c]), replace=False)].mean())\n    return m, alok.tolist()\ndef hanya_rendah():\n    i = np.flatnonzero(kel == 2)\n    return float(salah[r.choice(i, n, replace=False)].mean())\na = [acak() for _ in range(3000)]\np = [prop() for _ in range(3000)]\nnm = [neyman()[0] for _ in range(3000)]\nh = [hanya_rendah() for _ in range(3000)]\nprint("seratus ribu prediksi, tiga kelompok keyakinan, laju salah nyata", round(benar, 4), "anggaran label", n)\nprint("alokasi Neyman", neyman()[1])\nfor nama, v in [("acak sederhana", a), ("stratifikasi proporsional", p), ("stratifikasi Neyman", nm), ("hanya keyakinan rendah", h)]:\n    print(nama, "| rata rata taksiran", round(float(np.mean(v)), 4), "| simpangan", round(float(np.std(v)), 4))\n'

A1 = """
def galat_baku(sd, n):
    import math
    if n <= 0:
        return None
    return round(sd / math.sqrt(n), 4)
"""
A2 = """
def alokasi_proporsional(ukuran_strata, n):
    total = sum(ukuran_strata.values())
    if total == 0:
        return {k: 0 for k in ukuran_strata}
    dasar = {}
    sisa = {}
    for k in sorted(ukuran_strata):
        v = ukuran_strata[k] * n / total
        dasar[k] = int(v)
        sisa[k] = v - int(v)
    kurang = n - sum(dasar.values())
    for k in sorted(sisa, key=lambda x: (-sisa[x], x))[:kurang]:
        dasar[k] += 1
    return dasar
"""
A3 = """
def bobot_invers(peluang):
    return [round(1 / p, 3) for p in peluang]
"""
A4 = """
def rata_berbobot(nilai, bobot):
    total = sum(bobot)
    if not nilai or total == 0:
        return None
    return round(sum(v * w for v, w in zip(nilai, bobot)) / total, 4)
"""
B1 = """
def reservoir(aliran, k, benih):
    import random
    rng = random.Random(benih)
    res = []
    for i, x in enumerate(aliran):
        if i < k:
            res.append(x)
        else:
            j = rng.randint(0, i)
            if j < k:
                res[j] = x
    return res
"""
B2 = """
def tingkat_respons(rows):
    jumlah = {}
    resp = {}
    for r in rows:
        g = r["g"]
        jumlah[g] = jumlah.get(g, 0) + 1
        resp[g] = resp.get(g, 0) + (1 if r["r"] else 0)
    return {g: round(resp[g] / jumlah[g], 3) for g in jumlah}
"""
B3 = """
def bobot_pascastrata(populasi, sampel):
    tp = sum(populasi.values())
    ts = sum(sampel.values())
    hasil = {}
    for g in populasi:
        if sampel.get(g, 0) > 0:
            hasil[g] = round((populasi[g] / tp) / (sampel[g] / ts), 3)
    return hasil
"""
B4 = """
def bobot_usia(umur, paruh):
    return [round(0.5 ** (u / paruh), 4) for u in umur]
"""
C1 = """
def smd(a, b):
    import math
    if not a or not b:
        return None
    ma = sum(a) / len(a)
    mb = sum(b) / len(b)
    va = sum((x - ma) ** 2 for x in a) / len(a)
    vb = sum((x - mb) ** 2 for x in b) / len(b)
    s = math.sqrt((va + vb) / 2)
    if s == 0:
        return 0.0
    return round((ma - mb) / s, 3)
"""
C2 = """
def selang_bootstrap(nilai, benih, b, alpha):
    import random
    if not nilai:
        return None
    rng = random.Random(benih)
    n = len(nilai)
    rata = []
    for _ in range(b):
        s = [nilai[rng.randrange(n)] for _ in range(n)]
        rata.append(sum(s) / n)
    rata.sort()
    lo = rata[int(alpha / 2 * b)]
    hi = rata[min(b - 1, int((1 - alpha / 2) * b))]
    return lo, hi
"""
C3 = """
def ukuran_sampel_kejadian(p, k):
    import math
    if p <= 0:
        return None
    return math.ceil(round(k / p, 9))
"""
C4 = """
def estimasi_stratifikasi(strata):
    total = sum(n for n, m in strata.values())
    if total == 0:
        return None
    return round(sum(n * m for n, m in strata.values()) / total, 4)
"""

l1 = lesson(
    "H3-01-1",
    "Sampling probabilitas: acak sederhana, stratifikasi, ukuran sampel, dan bobot",
    35,
    [
        "Membandingkan sampel kemudahan dengan sampel acak sederhana pada data bertren",
        "Menunjukkan keuntungan stratifikasi pada populasi dengan segmen langka",
        "Mengukur penurunan galat sampel terhadap ukuran sampel",
        "Memulihkan rata rata populasi dari sampel oversampling dengan bobot invers"
    ],
    [
        tb("Mengapa sampling", "Hampir tidak pernah kita memakai seluruh data. Data terlalu besar untuk dilabeli, terlalu mahal untuk dipelajari, atau memang hanya sebagian yang sempat dikumpulkan. Cara memilih bagian itu menentukan apakah kesimpulan dari sampel berlaku untuk semuanya. Pelajaran ini mengukur akibat cara memilih pada galat taksiran, memakai data simulasi yang kebenarannya kita ketahui."),
        tb("Sampel kemudahan", "Sampel kemudahan mengambil data yang paling mudah didapat: seribu baris pertama, pengguna yang menjawab survei, berkas terbaru. Sampel acak sederhana memberi setiap baris peluang sama untuk terpilih. Perbedaannya paling terasa bila data memiliki tren atau urutan."),
        CC(X1, "Kode membuat seratus ribu baris yang nilainya naik terhadap waktu, lalu membandingkan rata rata seribu baris pertama, seribu baris terakhir, dan lima ratus sampel acak sederhana seribu baris terhadap rata rata sebenarnya.", "kemudahan_lawan_acak.py"),
        tb("Membaca perbandingan", "Rata rata sebenarnya sekitar lima puluh sembilan koma sembilan lima. Seribu baris pertama menaksir sekitar empat puluh sembilan koma lima enam, galat sekitar minus sepuluh. Seribu baris terakhir menaksir sekitar enam puluh sembilan koma lima delapan, galat sekitar plus sembilan koma enam. Sampel acak memiliki galat rata rata hampir nol dan simpangan sekitar nol koma tiga tujuh."),
        tb("Arti galat", "Hampir semua sampel acak, sekitar sembilan puluh sembilan persen, berada dalam satu satuan dari kebenaran, sedangkan kedua sampel kemudahan meleset sekitar sepuluh. Galat sampel kemudahan tidak mengecil bila ukurannya dinaikkan, karena ia adalah bias dan bukan fluktuasi. Galat acak mengecil dengan ukuran, bias tidak."),
        tb("Stratifikasi", "Bila populasi terdiri atas segmen yang jelas, sampel dapat diambil per segmen sesuai proporsinya. Stratifikasi menjamin tiap segmen terwakili dan umumnya menurunkan variasi taksiran, terutama bila segmen berbeda jauh satu sama lain."),
        CC(X2, "Kode membuat populasi seratus ribu dengan tiga segmen berukuran tujuh puluh, dua puluh lima, dan lima persen dengan rata rata berbeda, segmen terkecil bernilai tinggi. Kode membandingkan sampel acak sederhana tiga ratus dengan stratifikasi proporsional tiga ratus dalam tiga ribu ulangan.", "stratifikasi.py"),
        tb("Membaca stratifikasi", "Rata rata sebenarnya sekitar empat puluh sembilan. Kedua cara tidak bias, dengan rata rata taksiran hampir sama dengan kebenaran. Namun simpangan taksiran sampel acak sekitar satu koma dua dua, sedangkan stratifikasi proporsional sekitar nol koma enam, kira kira separuhnya, untuk ukuran sampel yang sama."),
        tb("Mengapa lebih stabil", "Pada sampel acak, jumlah contoh dari segmen tinggi ikut berfluktuasi dan ikut menggoyang rata rata. Pada stratifikasi, jumlahnya tetap, sehingga satu sumber variasi hilang. Sampel acak pada contoh juga hampir selalu memuat cukup contoh segmen langka, hanya satu dari seribu sampel memuat kurang dari lima, tetapi pada segmen yang lebih langka lagi risikonya naik cepat."),
        tb("Ukuran sampel", "Berapa besar sampel yang dibutuhkan? Galat baku rata rata sampel bernilai simpangan populasi dibagi akar jumlah sampel, sehingga untuk menurunkan galat separuhnya sampel harus empat kali lebih banyak."),
        CC(X3, "Kode menarik rata rata sampel dari populasi normal dengan simpangan lima belas pada ukuran seratus, empat ratus, seribu enam ratus, dan enam ribu empat ratus, masing masing dua ribu ulangan. Kode membandingkan simpangan empiris rata rata dengan rumus simpangan dibagi akar n.", "ukuran_sampel.py"),
        tb("Membaca penurunan galat", "Simpangan empiris sekitar satu koma empat lima, nol koma tujuh enam, nol koma tiga tujuh, dan nol koma satu sembilan, sangat dekat dengan rumus yang memberi satu koma lima, nol koma tujuh lima, nol koma tiga tujuh lima, dan nol koma satu delapan tujuh. Tiap kali ukuran dikali empat, galat turun sekitar dua kali."),
        tb("Hasil yang makin kecil", "Dari seratus ke enam ribu empat ratus sampel, ongkos pengumpulan naik enam puluh empat kali tetapi galat hanya turun delapan kali. Pada satu titik, menambah sampel tidak lagi sepadan, dan uang atau waktu lebih baik dipakai untuk mengurangi bias, yang tidak turun walau sampel bertambah."),
        tb("Oversampling dan bobot", "Terkadang kita sengaja mengambil segmen langka lebih banyak dari proporsinya, agar cukup contoh untuk dipelajari. Taksiran rata rata populasi dari sampel seperti itu menjadi bias kecuali tiap contoh diberi bobot kebalikan dari peluang terpilihnya."),
        CC(X4, "Kode membuat populasi lima puluh ribu dengan lima persen segmen langka bernilai tinggi. Sampel seribu diambil dengan tiga ratus dari segmen langka dan tujuh ratus dari sisanya. Kode membandingkan rata rata tanpa bobot, rata rata berbobot invers, dan sampel acak proporsional seribu dalam seribu ulangan.", "oversampling_berbobot.py"),
        tb("Membaca bobot", "Rata rata sebenarnya sekitar tiga puluh tiga koma lima dua. Tanpa bobot, taksirannya sekitar lima puluh satu, jauh meleset, karena segmen langka terwakili berlebihan. Dengan bobot invers taksiran sekitar tiga puluh tiga koma lima dua, tepat. Peluang terpilih segmen langka sekitar nol koma satu dua dua dan sisanya sekitar nol koma nol satu lima, sehingga bobotnya sekitar delapan koma dua dan enam puluh tujuh koma sembilan."),
        tb("Harga bobot", "Simpangan taksiran berbobot sekitar nol koma tiga tujuh, lebih kecil dari sampel acak proporsional yang sekitar nol koma lima enam, karena segmen langka yang bervariasi tinggi diambil lebih banyak. Namun bobot yang tidak seragam mengurangi ukuran sampel efektif ke sekitar tujuh ratus tujuh puluh dari seribu. Bobot yang sangat timpang membuat taksiran tidak stabil, jadi bobot perlu diperiksa."),
        tb("Bias lawan variasi", "Dua jenis galat bekerja berbeda. Variasi adalah fluktuasi acak antar sampel, dan ia mengecil bila sampel membesar atau saat stratifikasi dipakai. Bias adalah selisih sistematis yang sama pada setiap sampel, dan ia hanya hilang bila cara memilih diperbaiki. Pada contoh pertama, sampel acak seribu baris meleset sekitar nol koma tiga tujuh karena variasi, sedangkan sampel kemudahan meleset sekitar sepuluh karena bias. Memisahkan dua jenis galat ini adalah langkah pertama setiap diagnosis sampel."),
        tb("Dari mana populasi berasal", "Semua contoh di sini mengandaikan kita memiliki daftar populasi lengkap. Pada kerja nyata, daftar itu sendiri adalah hasil proses: tabel pelanggan hanya memuat yang pernah mendaftar, log hanya memuat yang menekan tombol. Sebelum memilih cara mengambil sampel, tulis jelas populasi yang ingin dijawab, lalu periksa bagian mana dari populasi itu yang tidak pernah muncul di data. Kesenjangan itu tidak bisa diperbaiki dengan teknik sampling apa pun."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan kebenaran yang diketahui, populasi dianggap lengkap dan dapat dipilih acak, dan simpangan memakai ulangan buatan. Pada data nyata, daftar populasi sering tidak lengkap dan itu sendiri sumber bias."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai baris pertama atau terbaru sebagai sampel; menambah ukuran sampel untuk memperbaiki bias; mengira sampel acak selalu memuat cukup contoh segmen langka; dan melaporkan hasil oversampling tanpa bobot."),
        tb("Ringkasan pelajaran", "Sampel kemudahan bias dan tidak membaik dengan ukuran. Stratifikasi menurunkan variasi bila segmen berbeda. Galat turun sebanding akar ukuran sampel. Oversampling memerlukan bobot invers agar taksiran populasi benar."),
        E("H3-01-1-ex1", "mudah", "Tulis fungsi `galat_baku(sd, n)` yang mengembalikan `sd` dibagi akar `n`, dibulatkan empat desimal, dan `None` bila `n` tidak positif. Impor `math` di dalam fungsi.", ST("galat_baku", "sd, n"), PX("""
assert galat_baku(15, 100) == 1.5
assert galat_baku(15, 0) is None
assert galat_baku(10, 4) == 5.0
assert galat_baku(0, 9) == 0.0
"""), "Periksa n lebih dulu.", X(A1)),
        E("H3-01-1-ex2", "mudah", "Tulis fungsi `bobot_invers(peluang)` yang mengembalikan daftar `1 / p` dibulatkan tiga desimal untuk tiap peluang.", ST("bobot_invers", "peluang"), PX("""
assert bobot_invers([0.5, 0.1, 1]) == [2.0, 10.0, 1.0]
assert bobot_invers([]) == []
assert bobot_invers([0.3]) == [3.333]
"""), "Bobot adalah kebalikan peluang.", X(A3)),
        E("H3-01-1-ex3", "sedang", "Tulis fungsi `rata_berbobot(nilai, bobot)` yang mengembalikan rata rata berbobot dibulatkan empat desimal, dan `None` bila `nilai` kosong atau jumlah bobot nol.", ST("rata_berbobot", "nilai, bobot"), PX("""
assert rata_berbobot([1, 2, 3], [1, 1, 2]) == 2.25
assert rata_berbobot([], []) is None
assert rata_berbobot([5], [0]) is None
assert rata_berbobot([10, 20], [1, 3]) == 17.5
"""), "Bagi jumlah nilai kali bobot dengan jumlah bobot.", X(A4)),
        E("H3-01-1-ex4", "menantang", "Tulis fungsi `alokasi_proporsional(ukuran_strata, n)` untuk kamus nama strata ke ukuran. Kembalikan kamus strata ke jumlah contoh yang jumlahnya tepat `n`. Ambil bagian bulat `ukuran * n / total` lebih dulu, lalu bagikan sisanya satu per satu ke strata dengan sisa pecahan terbesar, dan bila sama, ke nama yang lebih awal secara abjad.", ST("alokasi_proporsional", "ukuran_strata, n"), PX("""
assert alokasi_proporsional({"a": 70, "b": 25, "c": 5}, 100) == {"a": 70, "b": 25, "c": 5}
assert alokasi_proporsional({"a": 70, "b": 25, "c": 5}, 10) == {"a": 7, "b": 3, "c": 0}
assert alokasi_proporsional({}, 5) == {}
assert alokasi_proporsional({"a": 1, "b": 1}, 3) == {"a": 2, "b": 1}
"""), "Urutkan sisa pecahan menurun lalu nama menaik.", X(A2)),
    ],
    [
        M("Memakai baris pertama atau terbaru sebagai sampel.", "Ambil sampel acak, atau stratifikasi menurut waktu dan segmen."),
        M("Menambah ukuran sampel untuk memperbaiki bias.", "Perbaiki cara memilih dan pakai bobot, karena bias tidak turun dengan ukuran."),
        M("Melaporkan hasil oversampling tanpa bobot.", "Beri bobot invers dan periksa ukuran sampel efektif."),
    ],
    [
        Q("Mengapa sampel seribu baris pertama meleset sekitar sepuluh pada data bertren?", ["Baris pertama bukan wakil acak dari seluruh waktu sehingga taksirannya bias", "Ukurannya terlalu kecil", "Datanya rusak", "Simpangan terlalu besar"], 0, "Menambah ukuran tidak memperbaiki bias.", hint="Bias."),
        Q("Berapa kali lebih kecil simpangan taksiran stratifikasi proporsional dibanding acak sederhana pada contoh?", ["Sekitar separuhnya", "Sama", "Sepuluh kali", "Dua kali lebih besar"], 0, "Nol koma enam lawan satu koma dua dua.", hint="Segmen berbeda."),
        Q("Berapa kali sampel harus dikalikan agar galat baku turun separuhnya?", ["Empat kali", "Dua kali", "Delapan kali", "Seratus kali"], 0, "Galat sebanding satu per akar n.", hint="Akar."),
        Q("Mengapa taksiran rata rata tanpa bobot dari sampel oversampling meleset?", ["Segmen langka bernilai tinggi terwakili berlebihan", "Bobotnya salah", "Sampel terlalu kecil", "Segmen langka dibuang"], 0, "Taksiran sekitar lima puluh satu dibanding tiga puluh tiga koma lima dua.", hint="Terwakili berlebihan."),
        Q("Apa akibat bobot invers yang sangat timpang?", ["Ukuran sampel efektif turun dan taksiran menjadi tidak stabil", "Bias naik", "Galat jadi nol", "Sampel tidak acak"], 0, "Pada contoh ukuran efektif sekitar tujuh ratus tujuh puluh dari seribu.", hint="Efektif."),
    ],
    [
        "Bias sampel kemudahan tidak hilang dengan menambah ukuran.",
        "Stratifikasi menurunkan variasi taksiran saat segmen berbeda.",
        "Galat baku turun sebanding akar ukuran sampel, dengan hasil yang makin kecil.",
        "Oversampling butuh bobot invers dan pemeriksaan ukuran sampel efektif.",
    ],
    [],
)

l2 = lesson(
    "H3-01-2",
    "Sampling untuk aliran, bias seleksi, dan data yang berubah",
    35,
    [
        "Memeriksa bahwa algoritma reservoir memberi peluang sama pada setiap butir",
        "Membedakan bias respons yang dapat dikoreksi dari yang tidak",
        "Menunjukkan akibat melatih model hanya pada contoh yang lolos seleksi",
        "Membandingkan jendela dan bobot peluruhan pada data yang bergeser"
    ],
    [
        tb("Sampling dari aliran", "Pada aliran data, panjangnya tidak diketahui dan tidak bisa disimpan seluruhnya. Kita tetap ingin sampel acak seragam berukuran tetap. Sampling reservoir menjawabnya: simpan k butir pertama, lalu butir ke i menggantikan satu butir acak dengan peluang k per i."),
        CC(Y1, "Kode menguji tiga cara menjaga sepuluh butir dari aliran seratus butir dalam delapan ribu ulangan: algoritma reservoir, menyimpan sepuluh pertama, dan mengganti butir acak dengan peluang setengah setiap kali. Kode menghitung seberapa sering tiap posisi terpilih.", "reservoir.py"),
        tb("Membaca peluang", "Peluang ideal tiap butir adalah sepersepuluh. Pada algoritma reservoir, peluang butir awal, tengah, dan akhir sekitar nol koma satu nol dua, nol koma satu, dan nol koma nol sembilan sembilan, dengan terkecil sekitar nol koma nol sembilan satu dan terbesar sekitar nol koma satu nol delapan, selisih yang masuk akal sebagai fluktuasi acak delapan ribu ulangan."),
        tb("Dua cara yang bias", "Menyimpan sepuluh pertama memberi peluang satu pada sepuluh butir awal dan nol pada sisanya. Mengganti dengan peluang setengah memberi butir awal hanya sekitar satu persen peluang dan butir akhir sekitar empat puluh persen. Cara yang terasa wajar ini condong pada butir terbaru, sehingga bukan sampel seragam dan taksiran darinya bias."),
        tb("Bias seleksi pada survei", "Sampel tidak hanya ditentukan oleh peneliti. Orang memutuskan sendiri apakah menjawab survei atau menekan tombol ulasan. Bila keputusan itu berkaitan dengan nilai yang diukur, sampel menjadi bias walau besar. Apakah bias itu dapat dikoreksi bergantung pada apa yang memengaruhi keputusan."),
        CC(Y2, "Kode membuat empat ratus ribu pengguna dari dua kelompok dengan tingkat kepuasan berbeda. Dua skenario respons dibandingkan: peluang menjawab bergantung pada kelompok, dan bergantung pada kepuasan itu sendiri. Untuk tiap skenario kode menghitung rata rata responden dan rata rata setelah dibobot per kelompok, lalu mengulang dengan hanya tiga ratus responden.", "bias_respons.py"),
        tb("Membaca koreksi", "Rata rata kepuasan sebenarnya nol koma enam empat. Bila respons bergantung pada kelompok, rata rata responden naif sekitar nol koma tujuh lima empat, tetapi setelah dibobot per kelompok kembali ke sekitar nol koma enam empat satu. Respons yang bergantung pada kelompok dapat dikoreksi karena kelompok kita ketahui."),
        tb("Bias yang tidak terkoreksi", "Bila respons bergantung pada kepuasan itu sendiri, rata rata naif sekitar nol koma delapan tujuh delapan dan setelah pembobotan per kelompok masih sekitar nol koma delapan lima tujuh, jauh dari nol koma enam empat. Dengan hanya tiga ratus responden angkanya hampir sama, sekitar nol koma delapan sembilan tiga dan nol koma delapan enam tiga. Memperbanyak responden tidak membantu."),
        tb("Pelajaran dari survei", "Pembobotan hanya mengoreksi bias yang dijelaskan oleh variabel yang kita amati. Bila alasan seseorang menjawab adalah jawaban itu sendiri, tidak ada pembobotan yang menyelamatkan. Karena itu, laporkan tingkat respons, bandingkan responden dengan populasi pada variabel yang diketahui, dan jangan menyimpulkan lebih jauh dari yang dijamin cara pengumpulannya."),
        tb("Seleksi dan model ML", "Bentuk bias seleksi yang akrab di ML adalah melatih model hanya pada contoh yang pernah diputuskan oleh sistem lama. Model kredit hanya melihat hasil pembayaran peminjam yang disetujui, dan tidak tahu apa yang akan terjadi pada yang ditolak."),
        CC(Y3, "Kode membuat enam puluh ribu pelamar. Pelamar disetujui bila fitur pertama kurang dari nol koma tiga, dan label hanya terlihat untuk yang disetujui. Hubungan sebenarnya melengkung pada fitur pertama. Tiga model regresi logistik dibandingkan: dilatih pada yang disetujui, pada semua, dan pada yang disetujui ditambah sepuluh persen contoh acak dari yang ditolak.", "bias_seleksi_model.py"),
        tb("Membaca bias seleksi", "Sekitar enam puluh dua persen pelamar disetujui, dan laju gagal bayar nyata pada yang ditolak sekitar nol koma lima delapan satu. Model yang dilatih pada yang disetujui saja memprediksi sekitar nol koma tiga empat empat pada yang ditolak, jauh di bawah kenyataan, dan koefisien fitur pertama hanya sekitar nol koma tujuh enam dibanding satu koma enam lima pada model yang dilatih pada semua."),
        tb("Sepuluh persen penjelajahan", "Dengan tambahan sekitar seribu seratus tiga puluh delapan contoh acak dari yang ditolak, prediksi pada yang ditolak naik menjadi sekitar nol koma empat enam sembilan, dan AUC pada semua pelamar naik dari sekitar nol koma delapan dua menjadi sekitar nol koma delapan empat. Penjelajahan tidak menutup seluruh jarak, tetapi mengurangi bias secara berarti dan harganya sebanding dengan jumlah keputusan yang sengaja dibuat berbeda."),
        tb("Data yang bergeser", "Hubungan antara fitur dan label juga berubah dari waktu ke waktu. Mengambil seluruh riwayat sebagai sampel menaruh data lama dan baru dengan bobot sama, padahal yang relevan bagi prediksi besok adalah data terbaru."),
        CC(Y4, "Kode membuat dua puluh periode data dengan batas keputusan yang berputar perlahan. Model dilatih dengan tiga cara: seluruh riwayat, hanya beberapa periode terakhir, dan seluruh riwayat dengan bobot yang meluruh menurut umur. Semuanya diuji pada periode terbaru.", "sampling_waktu.py"),
        tb("Membaca jendela dan peluruhan", "Seluruh riwayat dengan bobot sama memberi akurasi sekitar nol koma lima sembilan. Hanya satu periode terakhir memberi sekitar nol koma sembilan satu, tiga periode sekitar nol koma delapan delapan, dan lima periode sekitar nol koma delapan enam. Bobot meluruh dengan paruh dua periode memberi sekitar nol koma delapan lima, empat periode sekitar nol koma tujuh tujuh, dan delapan periode sekitar nol koma tujuh."),
        tb("Pertukaran jendela", "Jendela pendek paling baik pada contoh ini karena pergeserannya stabil dan konstan, sedangkan jendela pendek membuang data yang sebenarnya masih berguna bila pergeserannya lambat atau berbalik. Pilihan jendela atau paruh harus diuji pada periode lanjutan yang tidak dipakai melatih, dan pembagian seperti itu dibahas pada modul pembagian data."),
        tb("Mengapa reservoir benar", "Alasan reservoir adil dapat dilihat secara induktif. Setelah i butir, tiap butir ada di reservoir dengan peluang k per i. Butir baru masuk dengan peluang k per i tambah satu, dan butir lama bertahan dengan peluang satu dikurangi satu per i tambah satu, sehingga hasil kalinya tetap k per i tambah satu. Pengujian empiris pada contoh tadi tidak membuktikannya, tetapi cukup untuk menangkap versi yang salah."),
        tb("Mencatat keputusan seleksi", "Bias seleksi bisa dikurangi bila kita mencatat apa yang tidak terlihat. Simpan keputusan sistem lama, skor yang dipakai, dan alasan penolakan, bukan hanya hasil akhir. Catatan itu memungkinkan koreksi berbobot peluang dan evaluasi penjelajahan di kemudian hari. Tanpa catatan, bias seleksi hanya dapat diperkirakan dari asumsi."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, mekanisme seleksi dan respons dibuat dengan rumus yang diketahui, pergeseran konsep berupa rotasi mulus, dan tiap hasil berasal dari satu bangkitan acak sehingga angkanya akan berbeda tipis pada bangkitan lain."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menyimpan butir terbaru atau awal saja dari aliran; mengira pembobotan dapat memperbaiki bias yang berasal dari nilai itu sendiri; melatih model pada contoh yang lolos seleksi tanpa penjelajahan; dan memakai seluruh riwayat sama rata pada data yang bergeser."),
        tb("Ringkasan pelajaran", "Reservoir memberi peluang sama pada tiap butir aliran. Pembobotan mengoreksi bias respons hanya bila penyebabnya teramati. Seleksi memengaruhi model dan penjelajahan acak mengurangi bias. Data bergeser menuntut jendela atau bobot peluruhan."),
        E("H3-01-2-ex1", "mudah", "Tulis fungsi `tingkat_respons(rows)` untuk daftar kamus dengan kunci `g` untuk kelompok dan `r` untuk respons benar atau salah. Kembalikan kamus kelompok ke bagian yang merespons, dibulatkan tiga desimal.", ST("tingkat_respons", "rows"), PX("""
r = [{"g": "a", "r": True}, {"g": "a", "r": False}, {"g": "b", "r": True}]
assert tingkat_respons(r) == {"a": 0.5, "b": 1.0}
assert tingkat_respons([]) == {}
assert tingkat_respons([{"g": "x", "r": False}]) == {"x": 0.0}
"""), "Hitung jumlah dan jumlah responden per kelompok.", X(B2)),
        E("H3-01-2-ex2", "mudah", "Tulis fungsi `bobot_usia(umur, paruh)` yang mengembalikan daftar `0.5 ** (u / paruh)` dibulatkan empat desimal untuk tiap umur.", ST("bobot_usia", "umur, paruh"), PX("""
assert bobot_usia([0, 2, 4], 2) == [1.0, 0.5, 0.25]
assert bobot_usia([], 2) == []
assert bobot_usia([1], 1) == [0.5]
"""), "Setiap paruh waktu, bobot menjadi separuh.", X(B4)),
        E("H3-01-2-ex3", "sedang", "Tulis fungsi `bobot_pascastrata(populasi, sampel)` untuk dua kamus kelompok ke jumlah. Kembalikan kamus kelompok ke bobot, yaitu bagian populasi dibagi bagian sampel, dibulatkan tiga desimal. Kelompok yang tidak ada di sampel dilewati.", ST("bobot_pascastrata", "populasi, sampel"), PX("""
assert bobot_pascastrata({"a": 60, "b": 40}, {"a": 30, "b": 70}) == {"a": 2.0, "b": 0.571}
assert bobot_pascastrata({"a": 60, "b": 40}, {"a": 0, "b": 10}) == {"b": 0.4}
assert bobot_pascastrata({"a": 1}, {"a": 1}) == {"a": 1.0}
"""), "Hitung bagian di populasi dan di sampel lalu bagi.", X(B3)),
        E("H3-01-2-ex4", "menantang", "Tulis fungsi `reservoir(aliran, k, benih)` yang memakai algoritma R dengan `random.Random(benih)`: simpan `k` butir pertama, lalu untuk butir ke indeks `i` pilih `j = rng.randint(0, i)` dan ganti butir ke `j` bila `j < k`. Impor `random` di dalam fungsi.", ST("reservoir", "aliran, k, benih"), PX("""
a = reservoir(range(100), 10, 1)
assert len(a) == 10
assert a == reservoir(range(100), 10, 1)
assert set(a) <= set(range(100))
assert len(set(a)) == 10
assert reservoir([1, 2, 3], 5, 0) == [1, 2, 3]
assert reservoir([], 3, 0) == []
"""), "Hitung indeks dengan enumerate.", X(B1)),
    ],
    [
        M("Menyimpan hanya butir terbaru atau butir awal dari aliran.", "Pakai sampling reservoir agar tiap butir memiliki peluang sama."),
        M("Mengira pembobotan dapat memperbaiki bias yang berasal dari nilai yang diukur.", "Bandingkan responden dengan populasi dan laporkan keterbatasannya."),
        M("Memakai seluruh riwayat sama rata pada data yang bergeser.", "Uji jendela dan paruh peluruhan pada periode lanjutan."),
    ],
    [
        Q("Apa yang salah dari mengganti butir acak dengan peluang setengah pada aliran?", ["Peluang terpilih condong ke butir terbaru sehingga sampel tidak seragam", "Terlalu lambat", "Butir awal selalu terpilih", "Memori habis"], 0, "Butir akhir sekitar empat puluh persen, butir awal sekitar satu persen.", hint="Terbaru."),
        Q("Mengapa pembobotan per kelompok gagal ketika respons bergantung pada kepuasan itu sendiri?", ["Penyebab bias berada pada nilai yang diukur, bukan pada kelompok", "Kelompok terlalu banyak", "Responden terlalu sedikit", "Bobot negatif"], 0, "Taksiran tetap sekitar nol koma delapan lima tujuh dibanding nol koma enam empat.", hint="Nilai itu sendiri."),
        Q("Apa tujuan sepuluh persen penjelajahan acak pada yang ditolak?", ["Memberi label pada wilayah yang tidak pernah dilihat model", "Mempercepat pelatihan", "Mengurangi fitur", "Menaikkan persetujuan"], 0, "Prediksi pada yang ditolak naik dari sekitar nol koma tiga empat ke nol koma empat tujuh.", hint="Wilayah buta."),
        Q("Mengapa jendela satu periode terakhir terbaik pada contoh data bergeser?", ["Hubungan berputar mulus dan konstan sehingga data lama menyesatkan", "Data lama salah", "Jendela pendek selalu terbaik", "Model lebih sederhana"], 0, "Akurasi sekitar nol koma sembilan satu dibanding nol koma lima sembilan untuk seluruh riwayat.", hint="Pergeseran."),
        Q("Apa yang tetap perlu dilakukan walau memilih jendela yang baik?", ["Menguji pilihan pada periode lanjutan yang tidak dipakai melatih", "Menghapus data lama", "Menambah fitur", "Mengabaikan pergeseran"], 0, "Pilihan jendela bisa berubah bila pergeseran melambat atau berbalik.", hint="Uji lanjutan."),
    ],
    [
        "Reservoir memberi peluang seragam pada setiap butir aliran dengan memori tetap.",
        "Pembobotan hanya memperbaiki bias yang dijelaskan oleh variabel teramati.",
        "Model yang dilatih pada contoh lolos seleksi meleset pada yang ditolak, dan penjelajahan acak mengurangi bias.",
        "Pada data bergeser, jendela atau bobot peluruhan dipilih dengan uji periode lanjutan.",
    ],
    [],
)

l3 = lesson(
    "H3-01-3",
    "Menilai sampel: keterwakilan, ketidakpastian, kejadian langka, dan anggaran label",
    35,
    [
        "Memeriksa keterwakilan sampel dengan selisih terstandar dan jarak distribusi",
        "Menguji cakupan selang kepercayaan bootstrap pada data condong",
        "Menghitung ukuran sampel untuk mendapat cukup contoh kejadian langka",
        "Membagi anggaran label dengan stratifikasi menurut keyakinan model"
    ],
    [
        tb("Apakah sampel mewakili", "Setelah sampel diambil, kita perlu memeriksa apakah ia mewakili populasi yang dimaksud, selagi masih bisa diperbaiki. Pemeriksaan sederhana membandingkan sebaran variabel yang diketahui pada sampel dan pada populasi. Dua ukuran yang sering dipakai adalah selisih terstandar untuk variabel numerik dan jarak total variasi untuk variabel kategori."),
        CC(Z1, "Kode membuat populasi dua ratus ribu dengan umur, pendapatan, dan kota. Dua sampel dua ribu dibandingkan: acak dan kemudahan yang condong pada pendapatan tinggi. Kode menghitung selisih terstandar umur dan pendapatan, jarak total variasi kota, dan rata rata pendapatan.", "keterwakilan.py"),
        tb("Membaca keterwakilan", "Sampel acak memiliki selisih terstandar umur sekitar nol koma nol nol sembilan dan pendapatan sekitar minus nol koma nol satu tiga, jarak total variasi kota sekitar nol koma nol nol enam, semuanya jauh di bawah ambang kebiasaan nol koma satu. Sampel kemudahan lolos pada umur, sekitar nol koma nol dua dua, dan kota, sekitar nol koma nol tiga, tetapi selisih terstandar pendapatan sekitar nol koma sembilan delapan satu."),
        tb("Akibat bagi taksiran", "Rata rata pendapatan populasi sekitar lima koma sembilan delapan. Sampel acak memberi sekitar lima koma sembilan tiga, sedangkan sampel kemudahan sekitar sepuluh koma tiga empat, hampir dua kali lipat. Perhatikan bahwa sampel kemudahan tampak wajar pada dua variabel dan hanya gagal pada variabel yang menyebabkan seleksi, sehingga pemeriksaan harus mencakup variabel yang berkaitan dengan cara memilih."),
        tb("Ketidakpastian dengan bootstrap", "Satu sampel memberi satu taksiran, dan kita ingin tahu seberapa jauh taksiran itu bisa meleset. Bootstrap mengambil ulang sampel dengan pengembalian dari sampel itu sendiri, menghitung statistik pada tiap ulangan, dan memakai sebaran hasilnya sebagai selang. Cara ini berlaku untuk statistik yang rumus galatnya sulit, seperti median."),
        CC(Z2, "Kode menarik lima ratus sampel berukuran lima puluh dari populasi lognormal yang condong. Untuk tiap sampel kode menghitung selang rata rata dengan pendekatan normal, selang rata rata dengan bootstrap, dan selang median dengan bootstrap, lalu menghitung seberapa sering selang memuat nilai sebenarnya.", "bootstrap.py"),
        tb("Membaca cakupan", "Selang yang jujur untuk tingkat sembilan puluh lima persen seharusnya memuat nilai sebenarnya sekitar sembilan puluh lima persen kali. Selang rata rata dengan pendekatan normal memuat sekitar delapan puluh delapan koma empat persen, dan bootstrap rata rata sekitar delapan puluh delapan persen. Selang median dengan bootstrap memuat sekitar sembilan puluh lima persen dengan lebar sekitar nol koma tujuh satu."),
        tb("Pelajaran dari cakupan", "Pada data condong dan sampel hanya lima puluh, kedua selang rata rata terlalu optimistis, karena rata rata dipengaruhi nilai ekstrem yang jarang tertangkap sampel kecil. Bootstrap bukan sihir: ia hanya sebaik sampel awalnya. Periksa cakupan lewat simulasi bila keputusan bergantung pada selang, dan pertimbangkan statistik yang lebih tangguh seperti median bila datanya condong."),
        tb("Kejadian langka", "Bila yang dicari kejadian langka, seperti penipuan atau penyakit, sampel acak harus cukup besar agar memuat contoh positif. Harapan sederhana adalah ukuran dikali laju, tetapi memenuhi harapan baru memberi peluang sekitar separuh untuk benar benar mendapat sebanyak itu."),
        CC(Z3, "Kode menghitung untuk tiga laju kejadian, yaitu lima persen, satu persen, dan satu per seribu, ukuran sampel yang berharap memuat tiga puluh positif, peluang benar benar memuat setidaknya tiga puluh pada ukuran itu, dan ukuran terkecil untuk peluang sembilan puluh lima persen, lalu memeriksanya lewat simulasi.", "kejadian_langka.py"),
        tb("Membaca ukuran sampel", "Untuk laju lima persen, enam ratus baris berharap memuat tiga puluh positif, tetapi peluang benar benar mendapatkannya hanya sekitar lima puluh dua persen. Untuk peluang sembilan puluh lima persen dibutuhkan sekitar tujuh ratus delapan puluh enam baris. Untuk laju satu persen dibutuhkan sekitar tiga ribu sembilan ratus empat puluh sembilan, dan untuk satu per seribu sekitar tiga puluh sembilan ribu lima ratus tiga puluh enam."),
        tb("Arti hasilnya", "Ukuran yang dibutuhkan kira kira sepuluh kali lebih besar tiap kali lajunya turun sepuluh kali, dan sekitar tiga puluh satu persen lebih besar dari sekadar harapan bila kita ingin hampir pasti. Simulasi memberi peluang sekitar sembilan puluh lima persen, sesuai hitungan. Karena itu, untuk kejadian sangat langka, sampel acak seragam hampir selalu terlalu mahal dan stratifikasi atau oversampling dengan bobot menjadi pilihan."),
        tb("Anggaran label", "Memberi label itu mahal, jadi pertanyaan yang sama muncul untuk label: item mana yang dilabeli? Untuk menaksir laju salah model, kita bisa memilih item menurut keyakinan model. Item yakin jarang salah, item ragu sering salah, dan membagi anggaran label ke strata keyakinan dapat menurunkan variasi taksiran."),
        CC(Z4, "Kode membuat seratus ribu prediksi dalam tiga kelompok keyakinan dengan laju salah dua, lima belas, dan empat puluh persen. Dengan anggaran tiga ratus label, empat cara dibandingkan dalam tiga ribu ulangan: acak sederhana, stratifikasi proporsional, stratifikasi dengan alokasi Neyman, dan hanya melabeli kelompok keyakinan rendah.", "anggaran_label.py"),
        tb("Membaca anggaran label", "Laju salah sebenarnya sekitar nol koma nol sembilan enam. Acak sederhana memberi simpangan sekitar nol koma nol satu tujuh satu, stratifikasi proporsional sekitar nol koma nol satu lima sembilan, dan alokasi Neyman, yang memberi lebih banyak label pada kelompok yang lebih bervariasi, yaitu seratus lima, seratus tiga puluh empat, dan enam puluh satu, sekitar nol koma nol satu tiga lima."),
        tb("Jebakan melabeli yang ragu saja", "Melabeli hanya item keyakinan rendah memang efisien untuk melatih ulang, tetapi sebagai taksiran laju salah ia menyesatkan: hasilnya sekitar nol koma tiga sembilan enam, jauh dari nol koma nol sembilan enam. Tujuan melabeli menentukan caranya. Untuk melatih, pilih yang paling informatif. Untuk menaksir kinerja, pilih dengan peluang yang diketahui dan beri bobot."),
        tb("Melaporkan sampel", "Laporan yang baik tentang sebuah sampel mencatat populasi yang dimaksud, cara memilih, ukuran, tanggal pengambilan, bagian yang tidak terjangkau, dan hasil pemeriksaan keterwakilan. Dengan catatan itu, orang lain bisa menilai apakah hasilnya berlaku bagi pertanyaan mereka. Tanpa catatan itu, sampel yang baik pun tidak bisa dipercaya, karena pembaca tidak punya dasar untuk membedakannya dari sampel kemudahan."),
        tb("Dari sampling ke pembagian data", "Semua pemeriksaan di pelajaran ini akan dipakai lagi saat data dibagi menjadi data latih, validasi, dan uji. Bila bagian uji tidak mewakili populasi tempat model akan bekerja, metrik uji hanya mengukur sampel itu. Karena itu, modul tentang pembagian data dan kebocoran data nanti memakai kembali gagasan selisih terstandar, stratifikasi, dan pembobotan yang baru kamu lihat."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, populasi lognormal dan kelompok keyakinan dibuat dengan parameter yang dipilih, dan tiap hasil berasal dari bangkitan acak tertentu. Alokasi Neyman mengandaikan laju salah per kelompok diketahui, padahal di praktik perlu ditaksir dulu dari sampel awal."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memeriksa keterwakilan hanya pada variabel yang tampak wajar; memercayai selang kepercayaan tanpa memeriksa cakupannya pada data condong; memakai harapan sebagai ukuran sampel kejadian langka; dan menaksir kinerja model dari item yang dipilih karena ragu."),
        tb("Ringkasan pelajaran", "Keterwakilan diperiksa dengan selisih terstandar dan jarak distribusi pada variabel penyebab seleksi. Bootstrap perlu diperiksa cakupannya. Kejadian langka butuh ukuran jauh di atas harapan. Anggaran label dibagi menurut strata dan dibobot sesuai peluang."),
        E("H3-01-3-ex1", "mudah", "Tulis fungsi `ukuran_sampel_kejadian(p, k)` yang mengembalikan ukuran sampel terkecil dengan harapan setidaknya `k` kejadian, yaitu `ceil(k / p)`. Gunakan `round(k / p, 9)` sebelum pembulatan ke atas untuk menghindari galat desimal, dan kembalikan `None` bila `p` tidak positif. Impor `math` di dalam fungsi.", ST("ukuran_sampel_kejadian", "p, k"), PX("""
assert ukuran_sampel_kejadian(0.01, 30) == 3000
assert ukuran_sampel_kejadian(0.5, 10) == 20
assert ukuran_sampel_kejadian(1, 5) == 5
assert ukuran_sampel_kejadian(0, 5) is None
assert ukuran_sampel_kejadian(0.3, 10) == 34
"""), "Bulatkan ke atas setelah pembagian.", X(C3)),
        E("H3-01-3-ex2", "mudah", "Tulis fungsi `estimasi_stratifikasi(strata)` untuk kamus nama strata ke pasangan `(ukuran_populasi, rata_sampel)`. Kembalikan rata rata berbobot ukuran populasi, dibulatkan empat desimal, dan `None` bila total ukuran nol.", ST("estimasi_stratifikasi", "strata"), PX("""
assert estimasi_stratifikasi({"a": (70, 40), "b": (30, 60)}) == 46.0
assert estimasi_stratifikasi({}) is None
assert estimasi_stratifikasi({"a": (0, 1)}) is None
assert estimasi_stratifikasi({"a": (1, 2)}) == 2.0
"""), "Jumlahkan ukuran kali rata rata lalu bagi dengan jumlah ukuran.", X(C4)),
        E("H3-01-3-ex3", "sedang", "Tulis fungsi `smd(a, b)` untuk dua daftar angka. Kembalikan selisih rata rata dibagi akar rata rata dua varians populasi, dibulatkan tiga desimal. Kembalikan `None` bila ada daftar kosong dan `0.0` bila penyebutnya nol. Impor `math` di dalam fungsi.", ST("smd", "a, b"), PX("""
assert smd([1, 2, 3], [1, 2, 3]) == 0.0
assert smd([2, 4], [1, 3]) == 1.0
assert smd([], [1]) is None
assert smd([5, 5], [5, 5]) == 0.0
assert smd([10, 12], [1, 3]) == 9.0
"""), "Varians populasi dibagi dengan jumlah data, bukan jumlah dikurangi satu.", X(C1)),
        E("H3-01-3-ex4", "menantang", "Tulis fungsi `selang_bootstrap(nilai, benih, b, alpha)` yang mengembalikan pasangan `(bawah, atas)` dari rata rata bootstrap. Pakai `random.Random(benih)`, ambil `b` sampel dengan pengembalian berukuran sama, urutkan rata ratanya, lalu ambil indeks `int(alpha / 2 * b)` dan `min(b - 1, int((1 - alpha / 2) * b))`. Kembalikan `None` bila `nilai` kosong. Impor `random` di dalam fungsi.", ST("selang_bootstrap", "nilai, benih, b, alpha"), PX("""
assert selang_bootstrap([5, 5, 5], 1, 100, 0.05) == (5.0, 5.0)
assert selang_bootstrap([], 1, 10, 0.05) is None
lo, hi = selang_bootstrap(list(range(100)), 1, 500, 0.05)
assert lo <= hi
assert lo < 49.5 < hi
assert hi - lo < 15
"""), "Pilih indeks sampel dengan rng.randrange(n).", X(C2)),
    ],
    [
        M("Memeriksa keterwakilan hanya pada variabel yang tampak wajar.", "Periksa juga variabel yang berkaitan dengan cara sampel dipilih."),
        M("Memercayai selang kepercayaan tanpa memeriksa cakupannya.", "Uji cakupan lewat simulasi dan pertimbangkan statistik yang lebih tangguh pada data condong."),
        M("Memakai harapan sebagai ukuran sampel untuk kejadian langka.", "Hitung ukuran untuk peluang tertentu mendapat cukup kejadian."),
    ],
    [
        Q("Apa yang ditunjukkan sampel kemudahan pada contoh keterwakilan?", ["Tampak wajar pada umur dan kota tetapi sangat berbeda pada pendapatan yang menyebabkan seleksi", "Meleset pada semua variabel", "Sama dengan sampel acak", "Terlalu kecil"], 0, "Selisih terstandar pendapatan sekitar nol koma sembilan delapan satu.", hint="Variabel penyebab."),
        Q("Mengapa selang rata rata pada contoh bootstrap mencakup kurang dari sembilan puluh lima persen?", ["Data condong dan sampel kecil sehingga nilai ekstrem jarang tertangkap", "Bootstrap salah rumus", "Sampel terlalu besar", "Populasi normal"], 0, "Cakupan sekitar delapan puluh delapan persen untuk rata rata.", hint="Condong."),
        Q("Mengapa ukuran sampel berharap tiga puluh positif belum cukup?", ["Peluang benar benar mendapat tiga puluh hanya sekitar separuh", "Tiga puluh terlalu sedikit", "Laju terlalu tinggi", "Sampel harus acak"], 0, "Pada ukuran itu peluangnya sekitar lima puluh dua persen.", hint="Separuh."),
        Q("Apa keuntungan alokasi Neyman pada anggaran label?", ["Memberi lebih banyak label pada kelompok yang lebih bervariasi sehingga simpangan turun", "Menghapus bias", "Menambah label", "Mengurangi kelompok"], 0, "Simpangan sekitar nol koma nol satu tiga lima dibanding nol koma nol satu tujuh satu pada acak.", hint="Variasi."),
        Q("Mengapa melabeli hanya item keyakinan rendah menyesatkan untuk menaksir kinerja?", ["Laju salah pada kelompok itu jauh lebih tinggi dari laju keseluruhan", "Item itu tidak punya label", "Terlalu mahal", "Model berubah"], 0, "Taksirannya sekitar nol koma tiga sembilan enam dibanding nol koma nol sembilan enam.", hint="Tujuan."),
    ],
    [
        "Periksa keterwakilan pada variabel yang berkaitan dengan seleksi, bukan hanya yang tampak wajar.",
        "Uji cakupan selang bootstrap, terutama pada data condong dan sampel kecil.",
        "Kejadian langka membutuhkan ukuran sampel jauh di atas harapan.",
        "Bagi anggaran label ke strata dan beri bobot sesuai peluang agar taksiran kinerja tidak bias.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 1, "Sampling", 105, [
    "Membandingkan sampel acak, stratifikasi, dan sampel berbobot dengan angka",
    "Mengenali bias seleksi pada survei, model, dan data yang bergeser",
    "Memeriksa keterwakilan, ketidakpastian, ukuran sampel kejadian langka, dan anggaran label"
], [l1, l2, l3], video, REF)
