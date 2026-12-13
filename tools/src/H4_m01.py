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

X1 = '\nimport math\nimport random\nimport numpy as np\n\nimport pandas as pd\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import r2_score\nprint("deret harian lima ribu hari, nilai hari ini diprediksi dari satu fitur rata rata tujuh hari, regresi linear, latih pada tujuh puluh persen awal, rata rata sepuluh ulangan")\nprint("fitur | R kuadrat uji")\nhasil = {"rata rata tujuh hari sampai kemarin": [], "rata rata tujuh hari sampai hari ini": [], "rata rata tujuh hari terpusat": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 5000\n    e = r.normal(0, 1, n)\n    x = np.zeros(n)\n    for t in range(1, n):\n        x[t] = 0.5 * x[t - 1] + e[t]\n    d = pd.Series(x)\n    fitur = {\n        "rata rata tujuh hari sampai kemarin": d.shift(1).rolling(7).mean(),\n        "rata rata tujuh hari sampai hari ini": d.rolling(7).mean(),\n        "rata rata tujuh hari terpusat": d.rolling(7, center=True).mean(),\n    }\n    for k, f in fitur.items():\n        ok = f.notna().values\n        idx = np.where(ok)[0]\n        cut = idx[int(len(idx) * 0.7)]\n        tr = idx[idx < cut]\n        te = idx[idx >= cut]\n        m = LinearRegression().fit(f.values[tr, None], x[tr])\n        hasil[k].append(r2_score(x[te], m.predict(f.values[te, None])))\nfor k, v in hasil.items():\n    print(k, round(float(np.mean(v)), 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.metrics import roc_auc_score\nprint("empat ribu pengguna, label berhenti dalam tiga puluh hari setelah hari prediksi, fitur hari sejak aktivitas terakhir dihitung pada dua tanggal, rata rata sepuluh ulangan")\nprint("tanggal penghitungan fitur | AUC")\na, b = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 4000\n    P = 100\n    E = 190\n    y = (r.random(n) < 0.3).astype(int)\n    henti = P + r.uniform(1, 30, n)\n    jeda = r.exponential(5, n)\n    akhir_E = np.where(y == 1, henti, E) - jeda\n    akhir_P = P - jeda\n    a.append(roc_auc_score(y, E - akhir_E))\n    b.append(roc_auc_score(y, P - akhir_P))\nprint("saat ekspor data pada hari seratus sembilan puluh", round(float(np.mean(a)), 3))\nprint("saat prediksi pada hari seratus", round(float(np.mean(b)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.metrics import roc_auc_score\nprint("tiga ribu pengguna, lima kejadian tiap pengguna, kecenderungan tiap pengguna berbeda, fitur rata rata label pengguna, dinilai pada kejadian kelima, rata rata sepuluh ulangan")\nprint("cara menghitung fitur | AUC pada kejadian kelima")\na, b, c = [], [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 3000\n    p = r.beta(1, 4, n)\n    Y = (r.random((n, 5)) < p[:, None]).astype(int)\n    y = Y[:, 4]\n    semua = Y.mean(axis=1) + r.normal(0, 1e-6, n)\n    lalu = Y[:, :4].mean(axis=1) + r.normal(0, 1e-6, n)\n    tanpa_diri = (Y.sum(axis=1) - Y[:, 4]) / 4 + r.normal(0, 1e-6, n)\n    a.append(roc_auc_score(y, semua))\n    b.append(roc_auc_score(y, lalu))\n    c.append(roc_auc_score(y, p))\nprint("rata rata seluruh kejadian termasuk kejadian kelima", round(float(np.mean(a)), 3))\nprint("rata rata empat kejadian sebelumnya", round(float(np.mean(b)), 3))\nprint("batas atas jika kecenderungan sebenarnya diketahui", round(float(np.mean(c)), 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import KFold, GroupKFold, cross_val_score\nprint("tiga ratus pasien dengan sepuluh pemeriksaan tiap pasien, label tetap per pasien dan acak, fitur berisi sidik jari pasien ditambah derau, hutan acak, rata rata lima ulangan")\nprint("pembagian | akurasi (nilai jujur sekitar nol koma lima)")\na, b = [], []\nfor s in range(5):\n    r = np.random.default_rng(s)\n    pasien = np.repeat(np.arange(300), 10)\n    yp = r.integers(0, 2, 300)\n    y = yp[pasien]\n    sidik = r.normal(0, 1, (300, 8))\n    X = sidik[pasien] + r.normal(0, 0.3, (3000, 8))\n    m = RandomForestClassifier(40, random_state=s, n_jobs=1)\n    a.append(cross_val_score(m, X, y, cv=KFold(5, shuffle=True, random_state=s)).mean())\n    b.append(cross_val_score(m, X, y, cv=GroupKFold(5), groups=pasien).mean())\nprint("acak per baris", round(float(np.mean(a)), 3))\nprint("per pasien", round(float(np.mean(b)), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.metrics import roc_auc_score\nprint("dua ribu akun, enam puluh hari, status penipuan tetap bertahan dengan peluang sembilan puluh persen, label baru terkonfirmasi tujuh hari kemudian")\nprint("fitur | AUC memprediksi status hari ini")\nr = np.random.default_rng(31)\nn, T = 2000, 60\nY = np.zeros((n, T), dtype=int)\nY[:, 0] = r.random(n) < 0.1\nfor t in range(1, T):\n    p = np.where(Y[:, t - 1] == 1, 0.9, 0.03)\n    Y[:, t] = r.random(n) < p\ny = Y[:, 7:].ravel()\nlag1 = Y[:, 6:-1].ravel()\nlag7 = Y[:, :-7].ravel()\nprint("label kemarin (ada saat pelatihan)", round(roc_auc_score(y, lag1 + 0.0), 3))\nprint("label tujuh hari lalu (ada saat dipasang)", round(roc_auc_score(y, lag7 + 0.0), 3))\nprint("rasio butir positif", round(float(y.mean()), 3))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nimport pandas as pd\nfrom sklearn.metrics import roc_auc_score\nprint("deret langkah acak dua puluh ribu titik, tiga puluh persen nilai hilang, fitur selisih nilai terisi hari ini dan kemarin, target naik pada langkah berikutnya, dinilai hanya pada baris yang hilang, rata rata sepuluh ulangan")\nprint("cara mengisi | AUC")\na, b = [], []\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 20000\n    x = np.cumsum(r.normal(0, 1, n))\n    naik = np.r_[(x[1:] > x[:-1]).astype(int), 0]\n    amat = pd.Series(x).mask(r.random(n) < 0.3)\n    hilang = amat.isna().values.copy()\n    hilang[[0, -1]] = False\n    for lst, isi in ((a, amat.interpolate()), (b, amat.ffill())):\n        f = isi.diff().values\n        ok = hilang & ~np.isnan(f)\n        lst.append(roc_auc_score(naik[ok], f[ok] + np.random.default_rng(s).normal(0, 1e-9, ok.sum())))\nprint("interpolasi linear", round(float(np.mean(a)), 3))\nprint("isi dengan nilai terakhir", round(float(np.mean(b)), 3))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import KFold, GroupKFold, cross_val_score\nprint("seribu entitas, label acak tetap per entitas, fitur sidik jari entitas ditambah derau, jumlah baris per entitas bervariasi, hutan acak, rata rata lima ulangan")\nprint("baris per entitas | akurasi acak per baris | akurasi per entitas (jujur sekitar nol koma lima)")\nfor k in (1, 2, 5, 20):\n    a, b = [], []\n    for s in range(5):\n        r = np.random.default_rng(s)\n        ent = np.repeat(np.arange(1000 // k * 1 if k > 1 else 1000), k)\n        ne = ent.max() + 1\n        yp = r.integers(0, 2, ne)\n        sid = r.normal(0, 1, (ne, 8))\n        y = yp[ent]\n        X = sid[ent] + r.normal(0, 0.3, (len(ent), 8))\n        m = RandomForestClassifier(30, random_state=s, n_jobs=1)\n        a.append(cross_val_score(m, X, y, cv=KFold(5, shuffle=True, random_state=s)).mean())\n        b.append(cross_val_score(m, X, y, cv=GroupKFold(5), groups=ent).mean())\n    print(k, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score, log_loss\nfrom sklearn.model_selection import cross_val_predict\nprint("seribu lima ratus butir, dua puluh fitur dengan sinyal lemah, skor hutan acak dipakai sebagai fitur tambahan untuk regresi logistik, rata rata lima ulangan")\nprint("skor hutan acak sebagai fitur | AUC uji | log loss uji")\nhasil = {"dihitung pada data latih sendiri": [], "dihitung di luar lipatan": []}\nfor s in range(5):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 20))\n        z = X[:, :6].sum(axis=1) * 0.35\n        y = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)\n        return X, y\n    X, y = buat(1500)\n    Xt, yt = buat(1500)\n    rf = RandomForestClassifier(50, random_state=s, n_jobs=1).fit(X, y)\n    sin = rf.predict_proba(X)[:, 1]\n    soof = cross_val_predict(RandomForestClassifier(50, random_state=s, n_jobs=1), X, y, cv=5, method="predict_proba")[:, 1]\n    st = rf.predict_proba(Xt)[:, 1]\n    for k, sc in (("dihitung pada data latih sendiri", sin), ("dihitung di luar lipatan", soof)):\n        lr = LogisticRegression(max_iter=1000).fit(np.column_stack([X, sc]), y)\n        p = lr.predict_proba(np.column_stack([Xt, st]))[:, 1]\n        hasil[k].append((roc_auc_score(yt, p), log_loss(yt, p)))\nfor k, v in hasil.items():\n    print(k, *[round(float(x), 3) for x in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nimport pandas as pd\nprint("deret lima ribu hari, tiga fitur disimpan lengkap lalu dihitung ulang hanya dari data sampai hari sebelumnya pada dua ratus hari acak")\nprint("fitur | porsi hari yang nilainya berbeda")\nr = np.random.default_rng(41)\nn = 5000\nx = pd.Series(np.cumsum(r.normal(0, 1, n)) * 0.2 + r.normal(0, 1, n))\ndef f_trailing(d):\n    return d.shift(1).rolling(7).mean()\ndef f_terpusat(d):\n    return d.rolling(7, center=True).mean().shift(1)\ndef f_z(d):\n    return ((d - d.mean()) / d.std()).shift(1)\nhari = r.choice(np.arange(50, n), 200, replace=False)\nfor nama, f in (("rata rata geser sampai kemarin", f_trailing), ("rata rata terpusat", f_terpusat), ("z skor memakai seluruh deret", f_z)):\n    tersimpan = f(x)\n    beda = 0\n    for t in hari:\n        ulang = f(x.iloc[:t]).iloc[t - 1]\n        if not np.isclose(tersimpan.iloc[t - 1], ulang, equal_nan=True):\n            beda += 1\n    print(nama, round(beda / len(hari), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import cross_val_predict\nprint("enam ribu pesanan, tiga ribu pertama untuk pelatihan dan tiga ribu berikutnya untuk produksi, validasi adversarial memisahkan dua periode, hutan acak, rata rata lima ulangan")\nprint("kumpulan fitur | AUC memisahkan dua periode (nol koma lima berarti tidak terpisah)")\na, b = [], []\nfor s in range(5):\n    r = np.random.default_rng(s)\n    n = 6000\n    asli = r.normal(0, 1, (n, 5))\n    nomor = np.arange(n) + r.normal(0, 3, n)\n    umur = np.arange(n) / 10 + r.normal(0, 20, n)\n    periode = (np.arange(n) >= 3000).astype(int)\n    Xa = np.column_stack([asli, nomor, umur])\n    for lst, X in ((a, Xa), (b, asli)):\n        p = cross_val_predict(RandomForestClassifier(30, random_state=s, n_jobs=1), X, periode, cv=5, method="predict_proba")[:, 1]\n        lst.append(roc_auc_score(periode, p))\nprint("lima fitur asli ditambah nomor pesanan dan umur akun", round(float(np.mean(a)), 3))\nprint("hanya lima fitur asli", round(float(np.mean(b)), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nimport pandas as pd\nfrom sklearn.metrics import roc_auc_score\nprint("seribu lima ratus pengguna, fitur diukur tiap jam dan baru tersedia tiga jam setelah diukur, hasil memengaruhi fitur empat jam sebelum kejadian, prediksi dibuat dua jam sebelum kejadian")\nprint("cara menggabungkan | AUC")\nr = np.random.default_rng(42)\nn = 1500\ny = (r.random(n) < 0.3).astype(int)\nt_k = r.uniform(20, 40, n)\nt_p = t_k - 2\njam = np.arange(0, 49)\nu = np.repeat(np.arange(n), len(jam))\nts = np.tile(jam, n).astype(float)\nnilai = r.normal(0, 1, len(u)) + np.where(ts >= np.repeat(t_k, len(jam)) - 4, 1.5, 0.0) * np.repeat(y, len(jam))\nfitur = pd.DataFrame({"pengguna": u, "ts": ts, "tersedia": ts + 3, "nilai": nilai})\nbaris = pd.DataFrame({"pengguna": np.arange(n), "t": t_p, "y": y})\nhasil = {}\nfor nama, kolom in (("menurut waktu ukur", "ts"), ("menurut waktu tersedia", "tersedia")):\n    g = pd.merge_asof(baris.sort_values("t"), fitur.sort_values(kolom), left_on="t", right_on=kolom, by="pengguna", direction="backward")\n    hasil[nama] = round(roc_auc_score(g["y"], g["nilai"]), 3)\nfor k, v in hasil.items():\n    print(k, v)\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.metrics import roc_auc_score\nprint("deret derau murni, target apakah nilai hari ini positif, fitur rata rata sebelumnya dengan jendela dua sampai K plus satu hari, jendela terbaik dipilih pada seribu hari seleksi, rata rata seratus ulangan")\nprint("jumlah jendela dicoba | AUC terbaik pada data seleksi | AUC jendela terpilih pada seribu hari baru")\nfor K in (1, 5, 20, 100):\n    a, b = [], []\n    for s in range(100):\n        r = np.random.default_rng(s)\n        n = 2400\n        x = r.normal(0, 1, n)\n        cs = np.r_[0, np.cumsum(x)]\n        yy = (x > 0).astype(int)\n        sel = np.arange(200, 1200)\n        baru = np.arange(1200, 2200)\n        def auc_w(w, idx):\n            f = (cs[idx] - cs[idx - w]) / w\n            return roc_auc_score(yy[idx], f)\n        skor = [auc_w(w, sel) for w in range(2, 2 + K)]\n        w_best = 2 + int(np.argmax(skor))\n        a.append(max(skor))\n        b.append(auc_w(w_best, baru))\n    print(K, round(float(np.mean(a)), 3), round(float(np.mean(b)), 3))\n'

A1 = """
def rata_geser(x, w):
    out = []
    for i in range(len(x)):
        v = x[max(0, i - w):i]
        out.append(round(sum(v) / len(v), 3) if v else None)
    return out
"""
A2 = """
def lag_per_grup(grup, waktu, nilai):
    urut = sorted(range(len(grup)), key=lambda i: (grup[i], waktu[i]))
    out = [None] * len(grup)
    for a, b in zip(urut, urut[1:]):
        if grup[a] == grup[b]:
            out[b] = nilai[a]
    return out
"""
A3 = """
def rata_masa_lalu_pengguna(pengguna, y):
    tot, cnt, out = {}, {}, []
    for u, v in zip(pengguna, y):
        if cnt.get(u, 0) == 0:
            out.append(None)
        else:
            out.append(round(tot[u] / cnt[u], 3))
        tot[u] = tot.get(u, 0) + v
        cnt[u] = cnt.get(u, 0) + 1
    return out
"""
A4 = """
def bagi_grup(grup, k):
    nomor = {}
    out = []
    for g in grup:
        if g not in nomor:
            nomor[g] = len(nomor) % k
        out.append(nomor[g])
    return out
"""
B1 = """
def isi_ffill(x):
    out, terakhir = [], None
    for v in x:
        if v is not None:
            terakhir = v
        out.append(terakhir)
    return out
"""
B2 = """
def isi_interpolasi(x):
    out = list(x)
    n = len(x)
    i = 0
    while i < n:
        if x[i] is None:
            j = i
            while j < n and x[j] is None:
                j += 1
            if i > 0 and j < n:
                a, b = x[i - 1], x[j]
                for k in range(i, j):
                    out[k] = round(a + (b - a) * (k - i + 1) / (j - i + 1), 3)
            i = j
        else:
            i += 1
    return out
"""
B3 = """
def ada_kebocoran_fold(grup, fold):
    lihat = {}
    for g, f in zip(grup, fold):
        lihat.setdefault(g, set()).add(f)
    return any(len(s) > 1 for s in lihat.values())
"""
B4 = """
def rata_luar_lipatan(nilai, lipatan):
    out = []
    for i, f in enumerate(lipatan):
        v = [nilai[j] for j in range(len(nilai)) if lipatan[j] != f]
        out.append(round(sum(v) / len(v), 3) if v else None)
    return out
"""
C1 = """
def beda_hitung_ulang(tersimpan, ulang, toleransi):
    if not tersimpan:
        return None
    b = sum(1 for a, c in zip(tersimpan, ulang) if abs(a - c) > toleransi)
    return round(b / len(tersimpan), 3)
"""
C2 = """
def pilih_tersedia(waktu_baris, waktu_catat, tunda, nilai):
    out = []
    for t in waktu_baris:
        terbaik = None
        for w, v in zip(waktu_catat, nilai):
            if w + tunda <= t and (terbaik is None or w > terbaik[0]):
                terbaik = (w, v)
        out.append(None if terbaik is None else terbaik[1])
    return out
"""
C3 = """
def optimisme(skor_pilih, skor_bersih):
    if not skor_pilih:
        return None
    i = max(range(len(skor_pilih)), key=lambda k: skor_pilih[k])
    return round(skor_pilih[i] - skor_bersih[i], 3)
"""
C4 = """
def fitur_monoton(x):
    if len(x) < 3 or x[0] == x[-1]:
        return False
    return all(a <= b for a, b in zip(x, x[1:]))
"""

l1 = lesson(
    "H4-01-1",
    "Fitur waktu dan riwayat: jendela geser, tanggal ekspor, riwayat pengguna, dan pembagian per grup",
    35,
    [
        "Membedakan jendela geser yang sah dari yang memakai masa depan",
        "Menghitung fitur pada tanggal prediksi, bukan tanggal ekspor",
        "Membangun fitur riwayat pengguna tanpa memakai label sendiri",
        "Membagi data per grup agar entitas yang sama tidak terpecah"
    ],
    [
        tb("Kebocoran di tingkat fitur", "Pelajaran kebocoran data sebelumnya membahas kebocoran sebagai masalah evaluasi. Modul ini melihatnya dari sisi rekayasa fitur: kode yang membuat fitur sering menyelipkan informasi dari masa depan tanpa disadari. Hampir semua contohnya berupa satu baris yang tampak wajar, seperti sebuah rata rata, sebuah penggabungan, atau sebuah pengisian nilai hilang."),
        tb("Jendela geser", "Fitur paling umum pada data waktu adalah rata rata geser atas beberapa hari terakhir. Pertanyaannya selalu sama: jendela itu berakhir di mana? Jendela yang berakhir kemarin sah untuk memprediksi hari ini. Jendela yang berakhir hari ini sudah memuat nilai yang hendak diprediksi, dan jendela yang terpusat memuat hari hari sesudahnya."),
        CC(X1, "Kode membuat deret harian dengan ketergantungan lemah pada hari sebelumnya. Tiga fitur rata rata tujuh hari dibandingkan: sampai kemarin, sampai hari ini, dan terpusat. Regresi linear dilatih pada tujuh puluh persen awal dan diuji pada sisanya, dirata ratakan sepuluh ulangan.", "jendela_geser.py"),
        tb("Membaca jendela geser", "Fitur yang sah, rata rata sampai kemarin, hanya memberi R kuadrat sekitar nol koma nol lima tujuh. Rata rata yang berakhir hari ini memberi sekitar nol koma dua tiga satu, dan rata rata terpusat sekitar nol koma empat tiga tujuh. Kedua angka yang lebih tinggi terlihat seperti kemajuan, padahal keduanya memuat nilai target sendiri."),
        tb("Mengapa kebocoran ini licin", "Selisihnya tidak berupa angka hampir sempurna, jadi tidak memicu kecurigaan. Fitur terpusat menaikkan skor beberapa kali lipat tetapi masih jauh dari satu. Kebocoran semacam ini lolos pemeriksaan kewajaran, dan hanya terlihat bila kita membandingkan dengan fitur yang dihitung dengan benar."),
        tb("Aturan praktis jendela", "Gunakan jendela yang berakhir sebelum waktu prediksi, misalnya dengan menggeser deret satu langkah sebelum menghitung rata rata. Hindari opsi terpusat pada fitur untuk prediksi. Opsi itu cocok untuk menghaluskan grafik pada analisis, bukan untuk fitur model."),
        tb("Tanggal ekspor", "Bentuk lain adalah fitur relatif terhadap tanggal tertentu, seperti jumlah hari sejak aktivitas terakhir. Bila fitur dihitung saat data diekspor, tanggal acuannya adalah tanggal ekspor, bukan tanggal prediksi. Pelanggan yang sudah berhenti tampak lama tidak aktif, padahal pada tanggal prediksi mereka masih aktif."),
        CC(X2, "Kode membuat empat ribu pengguna. Sebagian berhenti dalam tiga puluh hari setelah hari prediksi seratus. Fitur hari sejak aktivitas terakhir dihitung dua kali: pada hari ekspor seratus sembilan puluh dan pada hari prediksi seratus.", "tanggal_ekspor.py"),
        tb("Membaca tanggal ekspor", "Pada tanggal ekspor, AUC fitur itu sekitar satu koma nol nol nol karena pelanggan yang berhenti sudah lama diam. Pada tanggal prediksi, AUC sekitar nol koma empat sembilan empat, tidak lebih baik dari kebetulan. Fitur yang tampak sempurna ternyata tidak punya informasi sama sekali pada saat yang penting."),
        tb("Fitur relatif terhadap sekarang", "Semua fitur yang memuat kata sejak, hingga, atau terakhir perlu diperiksa. Tanyakan: sekarang menurut siapa? Dalam pelatihan, sekarang harus berarti waktu prediksi tiap butir, bukan waktu menjalankan skrip. Solusinya menyimpan waktu prediksi sebagai kolom dan menghitung semua selisih terhadap kolom itu."),
        tb("Riwayat pengguna", "Fitur populer lain adalah riwayat pengguna, misalnya tingkat konversi masa lalu atau rata rata label sebelumnya. Fitur ini kuat karena perilaku orang cenderung konsisten. Tetapi bila rata rata dihitung atas semua kejadian pengguna, label kejadian yang sedang diprediksi ikut terhitung."),
        CC(X3, "Kode membuat tiga ribu pengguna dengan lima kejadian dan kecenderungan yang berbeda. Fitur rata rata label dihitung dengan tiga cara dan dinilai pada kejadian kelima: seluruh lima kejadian, empat kejadian sebelumnya, dan kecenderungan sebenarnya sebagai batas atas.", "riwayat_pengguna.py"),
        tb("Membaca riwayat", "Rata rata atas seluruh kejadian memberi AUC sekitar nol koma delapan tujuh enam. Rata rata empat kejadian sebelumnya memberi sekitar nol koma enam tujuh tujuh. Batas atas, bila kecenderungan sebenarnya diketahui, hanya sekitar nol koma tujuh tujuh empat. Fitur yang melampaui batas atas pasti bocor, karena tidak ada fitur sah yang boleh lebih baik daripada kebenaran."),
        tb("Pembanding oracle", "Gagasan batas atas berguna di luar simulasi. Jika kita tahu penyebab sebenarnya dari hasil, atau punya perkiraan wajar skor terbaik yang mungkin, fitur yang melampauinya patut dicurigai. Pada data nyata, perkiraannya dapat berupa reliabilitas pelabelan atau skor ahli manusia."),
        tb("Riwayat harus mengecualikan baris sendiri", "Fitur riwayat dihitung dari kejadian yang terjadi sebelum kejadian yang diprediksi, dalam urutan waktu, dengan nilai awal yang jelas bila belum ada riwayat. Pada latihan di akhir pelajaran kamu menulis perhitungan seperti itu, dengan nilai kosong bagi kejadian pertama."),
        tb("Entitas yang sama di dua sisi", "Kebocoran terakhir pada pelajaran ini bukan tentang waktu. Bila satu pasien, pengguna, atau perangkat punya banyak baris, pembagian acak per baris menaruh baris entitas yang sama di data latih dan data uji. Model cukup mengenali entitas, tidak perlu mempelajari pola yang berlaku umum."),
        CC(X4, "Kode membuat tiga ratus pasien dengan sepuluh pemeriksaan tiap pasien. Label tetap per pasien dan acak, dan fitur hanyalah sidik jari pasien ditambah derau. Hutan acak dievaluasi dengan pembagian acak per baris dan dengan pembagian per pasien.", "per_pasien.py"),
        tb("Membaca pembagian", "Pembagian acak per baris memberi akurasi sekitar nol koma delapan tujuh tujuh pada label yang sebenarnya acak. Pembagian per pasien memberi sekitar nol koma empat delapan enam, yaitu kebetulan. Angka pertama tidak mengukur kemampuan menggeneralisasi, hanya kemampuan menghafal pasien yang sama."),
        tb("Kapan harus membagi per grup", "Bagi per grup bila ada kolom yang mengidentifikasi sumber, seperti pasien, pengguna, perangkat, toko, atau berkas asal. Pertanyaannya: apakah di produksi model akan melihat entitas baru atau entitas lama? Bila yang baru, pembagian harus meniru itu dengan GroupKFold atau sejenisnya."),
        tb("Memeriksa tumpang tindih", "Pemeriksaan sederhana: hitung berapa entitas yang muncul di data latih dan data uji sekaligus. Bila angkanya tidak nol padahal produksi hanya melihat entitas baru, pembagian perlu diperbaiki. Pemeriksaan ini murah dan dapat dijalankan otomatis di setiap pelatihan."),
        tb("Kombinasi waktu dan grup", "Kadang kedua aturan berlaku sekaligus: data punya urutan waktu dan banyak entitas. Dalam kasus itu, bagi menurut waktu bila produksi memprediksi masa depan, dan pastikan fitur riwayat tiap entitas hanya memakai kejadian sebelum waktu prediksinya. Kombinasi ini lebih sulit tetapi paling jujur."),
        tb("Menulis fitur sebagai fungsi waktu", "Cara paling aman menghindari ketiga kebocoran waktu adalah menulis setiap fitur sebagai fungsi dengan dua masukan: data mentah dan waktu prediksi. Fungsi itu hanya boleh membaca data dengan waktu lebih awal dari masukan kedua. Aturan ini mudah ditegakkan lewat uji otomatis, dan membuat kode pelatihan serta kode produksi memakai fungsi yang sama."),
        tb("Pilihan opsi pustaka", "Banyak pustaka menyediakan opsi yang tampak sepele tetapi menentukan arah waktu, seperti opsi terpusat pada jendela geser atau cara mengisi nilai hilang. Biasakan membaca dokumentasi opsi itu dan menuliskan alasannya di katalog fitur. Opsi bawaan tidak selalu aman untuk prediksi."),
        tb("Latihan pemeriksaan sendiri", "Ambil satu fitur yang sudah kamu pakai dan jawab tiga hal. Sampai kapan data yang dipakai fitur itu? Siapa atau apa yang mengisinya? Apakah nilainya akan sama bila dihitung ulang pada waktu prediksi? Bila ada jawaban yang tidak pasti, fitur itu layak diuji dengan pelajaran ketiga."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan kebocoran yang dibuat jelas. Besar selisihnya bergantung pada pilihan parameter, seperti kekuatan ketergantungan antar hari dan jumlah kejadian per pengguna, dan tidak boleh dianggap angka umum."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai jendela terpusat atau jendela yang memuat hari ini; menghitung fitur relatif pada tanggal ekspor; menghitung riwayat atas seluruh kejadian termasuk milik sendiri; dan membagi per baris padahal entitas berulang."),
        tb("Ringkasan pelajaran", "Jendela fitur harus berakhir sebelum waktu prediksi. Fitur relatif harus memakai tanggal prediksi, bukan tanggal ekspor. Riwayat pengguna harus mengecualikan kejadian yang sedang diprediksi. Pembagian harus per grup bila entitas berulang."),
        E("H4-01-1-ex1", "mudah", "Tulis fungsi `rata_geser(x, w)` yang mengembalikan daftar rata rata dari paling banyak `w` nilai tepat sebelum tiap posisi, tidak termasuk posisi itu, dibulatkan tiga desimal. Posisi tanpa nilai sebelumnya diberi `None`.", ST("rata_geser", "x, w"), PX("""
assert rata_geser([1, 2, 3, 4], 2) == [None, 1.0, 1.5, 2.5]
assert rata_geser([], 3) == []
assert rata_geser([5], 1) == [None]
assert rata_geser([1, 2, 3, 4], 10) == [None, 1.0, 1.5, 2.0]
"""), "Ambil irisan dari `max(0, i - w)` sampai `i`.", X(A1)),
        E("H4-01-1-ex2", "sedang", "Tulis fungsi `lag_per_grup(grup, waktu, nilai)` yang untuk tiap baris mengembalikan nilai baris sebelumnya pada grup yang sama menurut urutan `waktu`, atau `None` bila tidak ada. Hasil mengikuti urutan baris asli.", ST("lag_per_grup", "grup, waktu, nilai"), PX("""
assert lag_per_grup(['a', 'a', 'b', 'a'], [2, 1, 1, 3], [20, 10, 5, 30]) == [10, None, None, 20]
assert lag_per_grup([], [], []) == []
assert lag_per_grup(['a'], [1], [9]) == [None]
assert lag_per_grup(['b', 'a', 'b'], [2, 1, 1], [7, 8, 9]) == [9, None, None]
"""), "Urutkan indeks menurut grup lalu waktu, kemudian pasangkan tetangga.", X(A2)),
        E("H4-01-1-ex3", "sedang", "Tulis fungsi `rata_masa_lalu_pengguna(pengguna, y)` yang untuk tiap kejadian, dalam urutan yang diberikan, mengembalikan rata rata `y` pengguna itu pada kejadian sebelumnya, dibulatkan tiga desimal, atau `None` bila belum ada.", ST("rata_masa_lalu_pengguna", "pengguna, y"), PX("""
assert rata_masa_lalu_pengguna(['u', 'u', 'v', 'u'], [1, 0, 1, 1]) == [None, 1.0, None, 0.5]
assert rata_masa_lalu_pengguna([], []) == []
assert rata_masa_lalu_pengguna(['u'], [1]) == [None]
assert rata_masa_lalu_pengguna(['u', 'u', 'u'], [1, 1, 0]) == [None, 1.0, 1.0]
"""), "Hitung fitur dulu, baru tambahkan label ke total.", X(A3)),
        E("H4-01-1-ex4", "menantang", "Tulis fungsi `bagi_grup(grup, k)` yang memberi nomor lipatan dari nol sampai `k - 1` ke tiap baris sehingga baris dengan grup sama selalu satu lipatan. Grup diberi nomor menurut urutan kemunculan pertama, lalu dimodulo `k`.", ST("bagi_grup", "grup, k"), PX("""
assert bagi_grup(['a', 'b', 'a', 'c'], 2) == [0, 1, 0, 0]
assert bagi_grup([], 3) == []
assert bagi_grup(['x', 'x'], 5) == [0, 0]
"""), "Simpan kamus dari grup ke nomor.", X(A4)),
    ],
    [
        M("Memakai rata rata geser terpusat atau yang berakhir hari ini sebagai fitur.", "Geser deret satu langkah sebelum menghitung jendela."),
        M("Menghitung fitur relatif terhadap tanggal ekspor.", "Simpan waktu prediksi tiap butir dan hitung selisih terhadapnya."),
        M("Menghitung riwayat pengguna atas seluruh kejadian termasuk milik sendiri.", "Hitung hanya dari kejadian sebelumnya dalam urutan waktu."),
    ],
    [
        Q("Fitur mana yang sah untuk memprediksi nilai hari ini?", ["Rata rata tujuh hari sampai kemarin", "Rata rata tujuh hari terpusat", "Rata rata tujuh hari sampai hari ini", "Rata rata seluruh deret"], 0, "Hanya jendela yang berakhir sebelum hari ini yang sah; R kuadratnya sekitar nol koma nol lima tujuh.", hint="Jendela harus berakhir lebih awal."),
        Q("Mengapa fitur hari sejak aktivitas terakhir pada tanggal ekspor bocor?", ["Pelanggan yang berhenti tampak lama diam padahal saat prediksi masih aktif", "Terlalu banyak hari", "Label berubah", "Hari tidak dapat dihitung"], 0, "AUC satu koma nol nol nol pada ekspor lawan sekitar nol koma empat sembilan empat pada tanggal prediksi.", hint="Sekarang menurut siapa."),
        Q("Apa tanda kuat bahwa fitur riwayat bocor?", ["Skornya melampaui batas atas dari kecenderungan sebenarnya", "Skornya rendah", "Skornya sama dengan baseline", "Ia punya banyak nilai kosong"], 0, "Rata rata seluruh kejadian memberi sekitar nol koma delapan tujuh enam, di atas batas atas sekitar nol koma tujuh tujuh empat.", hint="Tidak boleh lebih baik dari kebenaran."),
        Q("Kapan pembagian harus per grup?", ["Saat satu entitas punya banyak baris dan produksi melihat entitas baru", "Saat data kecil", "Saat label seimbang", "Saat fitur sedikit"], 0, "Pembagian per baris memberi sekitar nol koma delapan tujuh tujuh pada label acak, per pasien sekitar nol koma empat delapan enam.", hint="Entitas berulang."),
        Q("Mengapa kebocoran jendela terpusat sulit dilihat?", ["Skor naik beberapa kali lipat tetapi tetap jauh dari sempurna", "Skor turun", "Tidak mengubah skor", "Model menolak fitur"], 0, "R kuadrat naik dari sekitar nol koma nol lima tujuh ke nol koma empat tiga tujuh, masih jauh dari satu.", hint="Tidak mencolok."),
    ],
    [
        "Jendela fitur harus berakhir sebelum waktu prediksi.",
        "Fitur relatif harus memakai tanggal prediksi, bukan tanggal ekspor.",
        "Riwayat pengguna harus mengecualikan kejadian yang sedang diprediksi.",
        "Pembagian harus per grup bila entitas berulang.",
    ],
    [],
)

l2 = lesson(
    "H4-01-2",
    "Fitur dari sumber lain: label tertunda, pengisian nilai hilang, entitas berulang, dan skor model",
    35,
    [
        "Mengenali fitur label sebelumnya yang baru terkonfirmasi setelah jeda",
        "Memilih cara mengisi nilai hilang yang tidak memakai masa depan",
        "Mengukur seberapa jauh baris berulang membesarkan skor validasi",
        "Membuat fitur dari skor model lain di luar lipatan"
    ],
    [
        tb("Fitur yang dibuat dari proses lain", "Pelajaran pertama membahas fitur yang dihitung dari kolom waktu. Pelajaran ini membahas fitur yang dibuat dari proses lain: label masa lalu, nilai hasil pengisian, entitas yang berulang, dan keluaran model lain. Masing masing tampak biasa dan masing masing dapat membawa informasi dari masa depan."),
        tb("Label sebelumnya sebagai fitur", "Pada banyak masalah, status sebelumnya adalah fitur paling kuat. Akun yang ditandai penipuan kemarin kemungkinan besar masih penipuan hari ini. Tetapi label sering baru dikonfirmasi setelah jeda, misalnya setelah penyelidikan beberapa hari. Di tabel pelatihan, label kemarin selalu ada. Di produksi, label kemarin belum ada."),
        CC(Y1, "Kode mensimulasikan dua ribu akun selama enam puluh hari. Status penipuan bertahan dengan peluang sembilan puluh persen dan muncul baru dengan peluang tiga persen. AUC label kemarin dibandingkan dengan AUC label tujuh hari lalu, yang menggambarkan jeda konfirmasi tujuh hari.", "label_tertunda.py"),
        tb("Membaca label tertunda", "Label kemarin memberi AUC sekitar nol koma sembilan tiga empat. Label tujuh hari lalu memberi sekitar nol koma enam delapan dua. Model yang dilatih dengan fitur pertama akan menyaksikan fitur kedua di produksi, jadi kekuatan yang dihitung saat validasi tidak akan terulang."),
        tb("Menetapkan jeda saat melatih", "Perbaikannya memakai jeda yang sama saat membangun fitur pelatihan: hanya label yang sudah terkonfirmasi pada waktu prediksi yang boleh dipakai. Jeda itu sendiri perlu diukur dari proses nyata, bukan ditebak, dan dapat berubah ketika proses penyelidikan berubah."),
        tb("Pengisian nilai hilang", "Nilai hilang pada data deret waktu sering diisi dengan interpolasi. Interpolasi linear menarik garis antara nilai terakhir dan nilai berikutnya yang teramati, sehingga nilai berikutnya, yang berasal dari masa depan, ikut menentukan nilai yang diisikan."),
        CC(Y2, "Kode membuat langkah acak dua puluh ribu titik dengan tiga puluh persen nilai hilang. Fitur adalah selisih nilai terisi hari ini dan kemarin, target adalah apakah deret naik pada langkah berikutnya, dan penilaian hanya pada baris yang aslinya hilang. Dua cara pengisian dibandingkan.", "isi_nilai_hilang.py"),
        tb("Membaca pengisian", "Interpolasi linear memberi AUC sekitar nol koma tujuh sembilan dua pada baris yang hilang. Pengisian dengan nilai terakhir memberi sekitar nol koma empat sembilan delapan, yaitu tanpa sinyal. Sinyal besar itu bukan kemampuan model, melainkan sisa nilai masa depan yang terselip lewat garis interpolasi."),
        tb("Aturan pengisian", "Untuk fitur yang dipakai memprediksi, isilah hanya dengan data sebelum waktu prediksi, misalnya nilai terakhir atau rata rata jendela sebelumnya. Interpolasi tetap sah untuk analisis dan grafik. Bila interpolasi diperlukan, lakukan di dalam proses yang hanya melihat data sampai titik tersebut."),
        tb("Entitas berulang", "Pelajaran pertama menunjukkan baris dari pasien yang sama di dua sisi pembagian. Semakin banyak baris per entitas, semakin besar kebocorannya. Kita dapat mengukurnya dengan memvariasikan jumlah baris tiap entitas pada label acak, dan membandingkan pembagian acak dengan pembagian per entitas."),
        CC(Y3, "Kode membuat seribu butir dengan jumlah baris per entitas satu, dua, lima, dan dua puluh. Label acak dan tetap per entitas, fitur adalah sidik jari entitas ditambah derau. Hutan acak dievaluasi dengan pembagian acak per baris dan per entitas, rata rata lima ulangan.", "baris_per_entitas.py"),
        tb("Membaca baris per entitas", "Dengan satu baris per entitas, kedua pembagian memberi sekitar nol koma empat sembilan. Dengan dua baris, pembagian acak memberi sekitar nol koma enam satu tujuh. Dengan lima baris, sekitar nol koma delapan nol empat. Dengan dua puluh baris, sekitar nol koma sembilan enam tujuh. Pembagian per entitas tetap berkisar sekitar nol koma lima di semua kasus."),
        tb("Arti hasil itu", "Skor palsu naik tajam bahkan pada dua baris per entitas. Entitas yang tampak hanya sedikit berulang sudah cukup merusak skor validasi. Karena itu pemeriksaan jumlah entitas yang muncul di dua sisi pembagian sebaiknya dilakukan pada setiap proyek, bukan hanya ketika ada kecurigaan."),
        tb("Skor model sebagai fitur", "Tumpukan model, atau stacking, memakai keluaran satu model sebagai fitur model lain. Bila model pertama menghitung skor untuk baris yang sama dengan yang dipakainya belajar, skor itu terlalu yakin. Model kedua lalu bersandar pada skor tersebut dan mengabaikan fitur lain yang lebih jujur."),
        CC(Y4, "Kode membuat seribu lima ratus butir dengan dua puluh fitur dan sinyal lemah. Skor hutan acak ditambahkan sebagai fitur untuk regresi logistik, dihitung dengan dua cara: pada data latih sendiri dan di luar lipatan dengan lima lipatan. Hasil diuji pada seribu lima ratus butir baru, rata rata lima ulangan.", "skor_model.py"),
        tb("Membaca skor model", "Skor yang dihitung pada data latih sendiri memberi AUC sekitar nol koma enam empat delapan dan log loss sekitar nol koma tujuh lima. Skor di luar lipatan memberi AUC sekitar nol koma tujuh dan log loss sekitar nol koma enam dua sembilan. Skor yang bocor membuat model kedua lebih buruk pada kedua ukuran."),
        tb("Aturan skor di luar lipatan", "Fitur dari model lain harus dihitung dengan prediksi di luar lipatan untuk data pelatihan, dan dengan model penuh untuk data baru. Pola ini juga berlaku untuk encoding target dan fitur turunan lain yang belajar dari label. Ia sama dengan aturan pipeline yang dibahas pada modul sebelumnya."),
        tb("Gabungan beberapa sumber", "Proyek nyata sering menggabungkan beberapa dari sumber ini sekaligus: label tertunda, nilai terisi, entitas berulang, dan skor model. Karena itu setiap fitur perlu tercatat sumbernya. Katalog fitur yang mencantumkan asal dan jeda membuat gabungan ini dapat diperiksa."),
        tb("Memeriksa dengan perbandingan", "Cara praktis menguji fitur dari sumber lain adalah membandingkan skor dengan dan tanpa fitur itu pada pembagian yang meniru produksi. Selisih besar yang tidak bisa dijelaskan oleh proses nyata adalah tanda untuk menelusuri fitur itu lebih jauh sebelum dipakai."),
        tb("Mengukur jeda label", "Jeda konfirmasi label bukan angka tunggal. Sebagian kasus dikonfirmasi dalam sehari dan sebagian dalam berminggu minggu. Ukurlah sebaran jedanya dari catatan proses, lalu pakai batas yang aman, misalnya persentil tinggi, saat membangun fitur. Dengan begitu fitur pelatihan tidak lebih lengkap daripada fitur di produksi."),
        tb("Label tertunda dan pelatihan", "Jeda label juga memengaruhi data latih itu sendiri. Kejadian terbaru belum punya label yang pasti, sehingga bila dipakai apa adanya, label yang belum terkonfirmasi tampak sebagai kelas negatif. Biasanya data terbaru dipotong sampai jeda terlewati, atau dibobot dengan hati hati."),
        tb("Pengisian dan penanda hilang", "Selain mengisi nilai, tambahkan kolom penanda bahwa nilai tadinya hilang. Pola hilangnya data sering membawa informasi sah, misalnya sensor yang mati. Tetapi penanda itu sendiri harus diperiksa: bila nilai hilang baru muncul setelah hasil terjadi, penanda itu juga bocor."),
        tb("Menghitung entitas yang tumpang tindih", "Untuk membuktikan bahwa pembagian aman, hitung irisan himpunan entitas pada data latih dan data uji. Irisan kosong berarti model tidak dapat menghafal entitas. Pemeriksaan ini sama pentingnya dengan menghitung ukuran data, dan murah dijalankan pada setiap pelatihan."),
        tb("Entitas yang terselubung", "Entitas tidak selalu punya kolom identitas yang jelas. Foto dari orang yang sama, kalimat dari dokumen yang sama, atau transaksi dari perangkat yang sama dapat terselubung. Bila ada kemungkinan itu, bentuk kelompok dari metadata seperti nama berkas atau perangkat dan bagi menurut kelompok tersebut."),
        tb("Stacking dan jumlah lapisan", "Semakin banyak lapisan model yang saling memakai keluaran, semakin penting disiplin di luar lipatan. Satu lapisan yang bocor membuat lapisan di atasnya belajar dari skor yang terlalu yakin. Bangun tumpukan dengan prosedur yang sama untuk semua lapisan dan uji pada data yang tidak disentuh sama sekali."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, dan besar selisih bergantung pada parameter seperti ketahanan status, persentase nilai hilang, dan jumlah pohon. Pada data nyata arah masalahnya sama tetapi besarnya berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai label sebelumnya tanpa memperhitungkan jeda konfirmasi; mengisi nilai hilang dengan interpolasi untuk fitur prediksi; membagi per baris padahal entitas berulang; dan memakai skor model dari data latih sendiri sebagai fitur."),
        tb("Ringkasan pelajaran", "Label sebelumnya harus dihormati jedanya. Pengisian nilai hilang tidak boleh melihat masa depan. Entitas berulang membesarkan skor validasi dengan cepat. Skor model sebagai fitur harus dihitung di luar lipatan."),
        E("H4-01-2-ex1", "mudah", "Tulis fungsi `isi_ffill(x)` yang mengganti tiap `None` dengan nilai tidak kosong terakhir sebelumnya. Nilai `None` di awal tetap `None`.", ST("isi_ffill", "x"), PX("""
assert isi_ffill([None, 1, None, None, 2]) == [None, 1, 1, 1, 2]
assert isi_ffill([]) == []
assert isi_ffill([3, None]) == [3, 3]
"""), "Simpan nilai tidak kosong terakhir saat melangkah.", X(B1)),
        E("H4-01-2-ex2", "sedang", "Tulis fungsi `isi_interpolasi(x)` yang mengisi deret `None` di antara dua nilai teramati dengan interpolasi linear dibulatkan tiga desimal. `None` di tepi tetap `None`.", ST("isi_interpolasi", "x"), PX("""
assert isi_interpolasi([1, None, 3]) == [1, 2.0, 3]
assert isi_interpolasi([None, 1]) == [None, 1]
assert isi_interpolasi([1, None, None, 4]) == [1, 2.0, 3.0, 4]
assert isi_interpolasi([2, None]) == [2, None]
"""), "Cari ujung deret None lalu hitung langkah sama besar.", X(B2)),
        E("H4-01-2-ex3", "sedang", "Tulis fungsi `ada_kebocoran_fold(grup, fold)` yang mengembalikan `True` bila ada grup yang muncul pada lebih dari satu lipatan.", ST("ada_kebocoran_fold", "grup, fold"), PX("""
assert ada_kebocoran_fold(['a', 'a', 'b'], [0, 1, 0]) is True
assert ada_kebocoran_fold(['a', 'b'], [0, 1]) is False
assert ada_kebocoran_fold([], []) is False
"""), "Kumpulkan himpunan lipatan untuk tiap grup.", X(B3)),
        E("H4-01-2-ex4", "menantang", "Tulis fungsi `rata_luar_lipatan(nilai, lipatan)` yang untuk tiap baris mengembalikan rata rata `nilai` pada baris dengan lipatan berbeda, dibulatkan tiga desimal, atau `None` bila tidak ada.", ST("rata_luar_lipatan", "nilai, lipatan"), PX("""
assert rata_luar_lipatan([1, 2, 3, 4], [0, 0, 1, 1]) == [3.5, 3.5, 1.5, 1.5]
assert rata_luar_lipatan([1], [0]) == [None]
assert rata_luar_lipatan([], []) == []
assert rata_luar_lipatan([1, 2, 6], [0, 1, 2]) == [4.0, 3.5, 1.5]
"""), "Untuk tiap baris, saring baris dengan lipatan sama.", X(B4)),
    ],
    [
        M("Memakai label kemarin sebagai fitur tanpa memperhitungkan jeda konfirmasi.", "Pakai hanya label yang sudah terkonfirmasi pada waktu prediksi."),
        M("Mengisi nilai hilang dengan interpolasi untuk fitur prediksi.", "Isi dengan nilai terakhir atau rata rata jendela sebelumnya."),
        M("Memakai skor model dari data latih sendiri sebagai fitur.", "Hitung skor di luar lipatan untuk data pelatihan."),
    ],
    [
        Q("Mengapa label kemarin bisa bocor sebagai fitur?", ["Di produksi label baru terkonfirmasi setelah jeda", "Label terlalu kecil", "Label tidak biner", "Label berubah tiap jam"], 0, "AUC sekitar nol koma sembilan tiga empat dengan label kemarin lawan sekitar nol koma enam delapan dua dengan jeda tujuh hari.", hint="Konfirmasi butuh waktu."),
        Q("Cara pengisian mana yang tidak memakai masa depan?", ["Nilai terakhir sebelumnya", "Interpolasi linear", "Rata rata seluruh deret", "Nilai berikutnya"], 0, "Pengisian dengan nilai terakhir memberi AUC sekitar nol koma empat sembilan delapan, tanpa sinyal palsu.", hint="Hanya melihat ke belakang."),
        Q("Apa yang terjadi pada skor validasi ketika baris per entitas bertambah?", ["Skor palsu naik tajam pada pembagian acak", "Skor turun", "Skor tetap", "Skor tidak terdefinisi"], 0, "Dengan dua puluh baris per entitas, pembagian acak memberi sekitar nol koma sembilan enam tujuh pada label acak.", hint="Model menghafal entitas."),
        Q("Bagaimana skor model sebaiknya dihitung untuk dipakai sebagai fitur?", ["Di luar lipatan untuk data pelatihan", "Pada data latih sendiri", "Pada data uji", "Acak"], 0, "Skor di luar lipatan memberi log loss sekitar nol koma enam dua sembilan lawan nol koma tujuh lima.", hint="Jangan menilai baris yang dipelajari."),
        Q("Mengapa pembagian per entitas tetap sekitar nol koma lima pada label acak?", ["Model tidak dapat menghafal entitas yang belum pernah dilihat", "Datanya terlalu sedikit", "Hutan acak gagal", "Label hilang"], 0, "Pembagian per entitas memberi sekitar nol koma empat enam sampai nol koma empat sembilan di semua kasus.", hint="Entitas baru."),
    ],
    [
        "Label sebelumnya harus dihormati jedanya.",
        "Pengisian nilai hilang tidak boleh melihat masa depan.",
        "Entitas berulang membesarkan skor validasi dengan cepat.",
        "Skor model sebagai fitur dihitung di luar lipatan.",
    ],
    [],
)

l3 = lesson(
    "H4-01-3",
    "Mengaudit fitur: hitung ulang, validasi adversarial, penggabungan tersedia, dan pencarian fitur",
    35,
    [
        "Menguji fitur dengan menghitung ulang pada data yang dipotong",
        "Memakai validasi adversarial untuk menemukan fitur yang mengikuti waktu",
        "Menggabungkan fitur menurut waktu tersedia, bukan waktu ukur",
        "Mengukur optimisme dari mencoba banyak variasi fitur"
    ],
    [
        tb("Dari mencegah ke memeriksa", "Dua pelajaran sebelumnya menunjukkan bentuk kebocoran fitur. Pelajaran ini menyediakan pemeriksaan yang dapat dijalankan pada fitur apa pun tanpa perlu menebak jenis kebocorannya: hitung ulang pada data yang dipotong, validasi adversarial, penggabungan menurut waktu tersedia, dan pengukuran optimisme pencarian."),
        tb("Uji hitung ulang", "Uji paling langsung berbunyi begini. Pilih beberapa baris acak. Untuk tiap baris, potong data mentah sampai tepat sebelum waktu prediksi dan hitung ulang fitur hanya dari potongan itu. Bandingkan dengan nilai yang tersimpan di tabel pelatihan. Fitur sah selalu sama, sedangkan fitur yang memakai masa depan berbeda."),
        CC(Z1, "Kode membuat deret lima ribu hari dan tiga fungsi fitur: rata rata geser sampai kemarin, rata rata terpusat, dan z skor yang memakai rata rata serta simpangan baku seluruh deret. Untuk dua ratus hari acak, fitur tersimpan dibandingkan dengan fitur yang dihitung ulang dari data yang dipotong sebelum hari itu.", "hitung_ulang.py"),
        tb("Membaca uji hitung ulang", "Rata rata geser sampai kemarin berbeda pada porsi nol dari hari yang diuji, jadi aman. Rata rata terpusat berbeda pada semua hari, yaitu porsi satu koma nol. Z skor yang memakai seluruh deret juga berbeda pada semua hari. Uji ini tidak peduli bagaimana kebocoran terjadi, hanya apakah nilainya bergantung pada data masa depan."),
        tb("Menjadikannya uji otomatis", "Uji hitung ulang cocok dijalankan otomatis pada setiap fitur baru. Syaratnya, fungsi fitur menerima data dan waktu prediksi. Bila fungsi itu dapat dijalankan pada data terpotong, fungsi yang sama dapat dipakai di produksi, sehingga uji ini sekaligus mengurangi selisih antara pelatihan dan produksi."),
        tb("Validasi adversarial", "Pemeriksaan kedua tidak memerlukan label. Latih model untuk menebak apakah suatu baris berasal dari periode pelatihan atau periode berikutnya. Jika model dapat menebak dengan baik, ada fitur yang berbeda antar periode. Fitur seperti nomor pesanan atau umur akun yang membesar seiring waktu termasuk yang paling mudah ketahuan."),
        CC(Z2, "Kode membuat enam ribu pesanan, tiga ribu pertama sebagai periode pelatihan dan tiga ribu berikutnya sebagai produksi. Fiturnya lima fitur acak, ditambah nomor pesanan dan umur akun yang naik seiring waktu. Hutan acak dilatih untuk membedakan periode dengan lima lipatan, rata rata lima ulangan.", "adversarial.py"),
        tb("Membaca validasi adversarial", "Dengan nomor pesanan dan umur akun, model memisahkan dua periode dengan AUC sekitar nol koma sembilan tiga satu. Hanya dengan lima fitur asli, AUC sekitar nol koma lima nol satu, tidak lebih baik dari kebetulan. Fitur yang menaikkan AUC adalah fitur yang menyandi waktu, dan mereka tidak akan berguna pada periode yang belum terlihat."),
        tb("Fitur yang menyandi waktu", "Fitur seperti ini punya ciri jelas: nilainya tidak pernah turun dari baris ke baris bila diurutkan menurut waktu. Pada latihan di akhir pelajaran kamu menulis pemeriksaan sederhana untuk ciri itu. Fitur bermacam macam yang tidak monoton tetap dapat menyandi waktu, jadi validasi adversarial lebih umum."),
        tb("Waktu tersedia lawan waktu ukur", "Banyak fitur diukur pada satu waktu tetapi baru tersedia di sistem beberapa jam kemudian karena penundaan pemrosesan. Menggabungkan menurut waktu ukur memakai nilai yang di produksi belum ada pada waktu prediksi. Menggabungkan menurut waktu tersedia meniru kenyataan itu."),
        CC(Z3, "Kode membuat seribu lima ratus pengguna dengan fitur diukur tiap jam dan baru tersedia tiga jam kemudian. Hasil memengaruhi fitur mulai empat jam sebelum kejadian dan prediksi dibuat dua jam sebelum kejadian. Penggabungan as of dengan pandas dilakukan menurut waktu ukur dan menurut waktu tersedia.", "waktu_tersedia.py"),
        tb("Membaca penggabungan", "Menurut waktu ukur, AUC sekitar nol koma delapan tujuh lima, karena baris yang diukur sebelum waktu prediksi sudah memuat dampak hasil. Menurut waktu tersedia, AUC sekitar nol koma empat enam sembilan, tanpa sinyal, karena nilai bermuatan itu belum tersedia saat prediksi. Angka kedua adalah yang akan terlihat di produksi."),
        tb("Catat dua waktu", "Pada tabel fitur, simpan dua kolom: kapan nilai diukur dan kapan nilai tersedia. Penggabungan memakai kolom kedua. Banyak toko fitur menyediakan penggabungan seperti ini, tetapi bila tidak, lakukan sendiri dengan penggabungan as of dan kolom waktu tersedia."),
        tb("Pencarian fitur dan optimisme", "Bahaya terakhir bukan di kode fitur, melainkan di prosesnya. Setiap kali kita mencoba variasi fitur, seperti ukuran jendela yang berbeda, dan memilih yang terbaik pada data yang sama, kita memilih berdasarkan sebagian kebetulan. Semakin banyak variasi dicoba, semakin besar optimismenya."),
        CC(Z4, "Kode memakai deret derau murni dan target apakah nilai hari ini positif. Fitur adalah rata rata hari sebelumnya dengan jendela berbeda. Jendela terbaik dipilih pada seribu hari seleksi dari sejumlah jendela dicoba, lalu dinilai pada seribu hari baru, rata rata seratus ulangan.", "optimisme_pencarian.py"),
        tb("Membaca optimisme", "Dengan satu jendela, AUC pada data seleksi sekitar nol koma lima nol satu dan pada data baru sekitar nol koma empat sembilan sembilan. Dengan seratus jendela, AUC seleksi naik ke sekitar nol koma lima satu delapan, sedangkan pada data baru tetap sekitar nol koma empat sembilan delapan. Skor pada data seleksi naik tanpa ada sinyal sebenarnya."),
        tb("Mengapa kenaikannya kecil", "Kenaikan ini kecil karena jendela yang berdekatan saling berkorelasi, sehingga seratus jendela tidak berarti seratus percobaan bebas. Variasi yang lebih beragam, seperti seratus fitur yang tidak berkorelasi, berpotensi menaikkan optimisme lebih besar, tetapi contoh ini tidak mengukurnya. Intinya sama: skor data seleksi tidak boleh dilaporkan sebagai performa."),
        tb("Menyisihkan data akhir", "Cara melindungi diri adalah menyisihkan data akhir yang tidak dipakai untuk memilih fitur, jendela, atau pengaturan apa pun. Data itu dinilai sekali pada akhir. Bila pencarian dilanjutkan setelah melihat skor akhir, data itu sudah menjadi data seleksi dan perlu diganti dengan data baru."),
        tb("Menggabungkan semua pemeriksaan", "Rangkaian pemeriksaan yang masuk akal: uji hitung ulang untuk tiap fitur baru, validasi adversarial pada tiap pelatihan ulang, penggabungan menurut waktu tersedia, dan data akhir yang dinilai sekali. Satu pemeriksaan tidak menangkap semuanya, tetapi gabungan keempatnya menutup banyak jalan masuk kebocoran."),
        tb("Siapa yang menjalankan uji", "Pemeriksaan fitur paling efektif bila dijalankan oleh sistem, bukan oleh ingatan orang. Masukkan uji hitung ulang dan validasi adversarial ke dalam pipeline pelatihan sehingga setiap pelatihan ulang otomatis diperiksa. Gagal pada uji berarti pelatihan berhenti dan pemilik fitur diberi tahu."),
        tb("Toleransi pada hitung ulang", "Hasil hitung ulang jarang sama persis karena pembulatan dan urutan operasi. Tetapkan toleransi kecil yang masuk akal dan hitung porsi baris yang melampauinya. Porsi yang mendekati nol berarti aman, sedangkan porsi yang besar menunjukkan fitur bergantung pada sesuatu di luar potongan data."),
        tb("Sampel baris untuk diuji", "Menghitung ulang semua baris bisa mahal. Cukup pilih ratusan baris acak dan pastikan sampel mencakup awal, tengah, dan akhir periode, serta entitas dengan riwayat panjang dan pendek. Kebocoran yang bergantung pada panjang riwayat sering hanya terlihat pada kasus ekstrem."),
        tb("Menafsirkan AUC adversarial", "AUC adversarial yang tinggi tidak selalu berarti kebocoran. Ia juga muncul saat perilaku pengguna benar benar bergeser. Bedanya, fitur yang menyandi waktu tidak punya makna sebab akibat bagi hasil. Telusuri fitur yang paling menyumbang pemisahan, lalu putuskan apakah ia layak dipertahankan."),
        tb("Pemilik fitur", "Setiap fitur sebaiknya punya pemilik yang menjawab pertanyaan tentang asal, waktu tersedia, dan jeda. Tanpa pemilik, katalog fitur cepat usang dan uji otomatis kehilangan konteks. Pemilik juga yang memperbarui uji ketika sumber data berubah."),
        tb("Dari audit ke kebiasaan", "Audit satu kali menemukan kebocoran yang ada. Kebiasaan mencegah kebocoran baru. Dua hal yang paling berguna adalah menulis fitur sebagai fungsi yang menerima waktu prediksi, dan menyisihkan data akhir yang hanya dinilai sekali."),
        tb("Batas contoh", "Contoh ini terbatas. Data adalah simulasi dan kebocorannya dibuat jelas. Uji hitung ulang hanya mendeteksi ketergantungan pada data masa depan, bukan kebocoran lewat label. Validasi adversarial menandai perbedaan periode, termasuk pergeseran yang sah. Optimisme pencarian bergantung pada korelasi antar variasi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: percaya fitur sah tanpa pernah menghitung ulangnya pada data terpotong; membiarkan fitur yang menyandi waktu seperti nomor urut masuk ke model; menggabungkan menurut waktu ukur; dan melaporkan skor data seleksi sebagai performa akhir."),
        tb("Ringkasan pelajaran", "Hitung ulang pada data terpotong membuktikan sebuah fitur tidak memakai masa depan. Validasi adversarial menemukan fitur yang menyandi waktu. Penggabungan harus memakai waktu tersedia. Pencarian fitur menambah optimisme pada data seleksi."),
        E("H4-01-3-ex1", "mudah", "Tulis fungsi `beda_hitung_ulang(tersimpan, ulang, toleransi)` yang mengembalikan porsi posisi dengan selisih mutlak lebih besar dari `toleransi`, dibulatkan tiga desimal. Daftar kosong menghasilkan `None`.", ST("beda_hitung_ulang", "tersimpan, ulang, toleransi"), PX("""
assert beda_hitung_ulang([1, 2, 3], [1, 2.5, 3], 0.1) == 0.333
assert beda_hitung_ulang([], [], 0.1) is None
assert beda_hitung_ulang([1], [1.05], 0.1) == 0.0
"""), "Hitung pasangan yang berbeda lalu bagi dengan panjang.", X(C1)),
        E("H4-01-3-ex2", "sedang", "Tulis fungsi `pilih_tersedia(waktu_baris, waktu_catat, tunda, nilai)` yang untuk tiap waktu baris mengembalikan nilai dengan `waktu_catat` terbesar di antara yang memenuhi `waktu_catat + tunda <= waktu_baris`, atau `None` bila tidak ada.", ST("pilih_tersedia", "waktu_baris, waktu_catat, tunda, nilai"), PX("""
assert pilih_tersedia([10], [1, 8], 3, [5, 7]) == [5]
assert pilih_tersedia([2], [1], 3, [5]) == [None]
assert pilih_tersedia([11], [1, 8], 3, [5, 7]) == [7]
assert pilih_tersedia([10, 4], [8, 1], 3, [7, 5]) == [5, 5]
"""), "Saring catatan yang sudah tersedia lalu ambil waktu catat terbesar.", X(C2)),
        E("H4-01-3-ex3", "sedang", "Tulis fungsi `optimisme(skor_pilih, skor_bersih)` yang mengambil posisi skor terbesar pada `skor_pilih` dan mengembalikan selisih `skor_pilih` dikurangi `skor_bersih` pada posisi itu, dibulatkan tiga desimal. Daftar kosong menghasilkan `None`.", ST("optimisme", "skor_pilih, skor_bersih"), PX("""
assert optimisme([0.6, 0.7, 0.65], [0.5, 0.52, 0.55]) == 0.18
assert optimisme([0.9], [0.5]) == 0.4
assert optimisme([], []) is None
"""), "Cari indeks skor terbesar dengan max atas range.", X(C3)),
        E("H4-01-3-ex4", "menantang", "Tulis fungsi `fitur_monoton(x)` yang mengembalikan `True` bila `x` punya sekurangnya tiga nilai, nilai pertama berbeda dari terakhir, dan tidak pernah turun dari satu posisi ke posisi berikutnya.", ST("fitur_monoton", "x"), PX("""
assert fitur_monoton([1, 2, 2, 5]) is True
assert fitur_monoton([1, 3, 2]) is False
assert fitur_monoton([4, 4, 4]) is False
assert fitur_monoton([1, 2]) is False
"""), "Periksa panjang, ujung, lalu semua pasangan tetangga.", X(C4)),
    ],
    [
        M("Percaya fitur sah tanpa menghitung ulangnya pada data terpotong.", "Jalankan uji hitung ulang pada tiap fitur baru."),
        M("Membiarkan fitur yang menyandi waktu, seperti nomor urut, masuk ke model.", "Gunakan validasi adversarial dan buang fitur yang memisahkan periode."),
        M("Menggabungkan fitur menurut waktu ukur.", "Gabungkan menurut waktu tersedia di produksi."),
    ],
    [
        Q("Apa yang dibuktikan uji hitung ulang pada data terpotong?", ["Fitur tidak bergantung pada data masa depan", "Model akurat", "Label seimbang", "Data bersih"], 0, "Rata rata geser sampai kemarin berbeda pada porsi nol, sedangkan terpusat dan z skor seluruh deret pada porsi satu koma nol.", hint="Sebuah fitur yang aman selalu sama."),
        Q("Apa arti AUC adversarial yang tinggi?", ["Ada fitur yang berbeda antar periode, misalnya yang menyandi waktu", "Model sangat akurat", "Label bocor", "Data sedikit"], 0, "Dengan nomor pesanan dan umur akun AUC sekitar nol koma sembilan tiga satu; tanpa keduanya sekitar nol koma lima nol satu.", hint="Dua periode dapat dibedakan."),
        Q("Mengapa penggabungan menurut waktu ukur bisa bocor?", ["Nilai yang diukur lebih awal belum tersedia di produksi saat prediksi", "Waktu ukur tidak ada", "Data terlalu besar", "Label hilang"], 0, "AUC sekitar nol koma delapan tujuh lima menurut waktu ukur dan sekitar nol koma empat enam sembilan menurut waktu tersedia.", hint="Penundaan pemrosesan."),
        Q("Apa yang terjadi pada skor data seleksi bila lebih banyak variasi fitur dicoba?", ["Naik meski tidak ada sinyal sebenarnya", "Turun", "Tidak berubah", "Menjadi nol"], 0, "AUC seleksi naik dari sekitar nol koma lima nol satu ke nol koma lima satu delapan sementara data baru tetap sekitar nol koma empat sembilan delapan.", hint="Memilih yang terbaik pada data yang sama."),
        Q("Mengapa kenaikan optimisme pada contoh pencarian jendela kecil?", ["Jendela yang berdekatan saling berkorelasi", "Data terlalu bersih", "Model kuat", "Label seimbang"], 0, "Seratus jendela tidak setara seratus percobaan bebas.", hint="Variasinya mirip."),
    ],
    [
        "Hitung ulang pada data terpotong membuktikan fitur tidak memakai masa depan.",
        "Validasi adversarial menemukan fitur yang menyandi waktu.",
        "Penggabungan harus memakai waktu tersedia.",
        "Pencarian fitur menambah optimisme pada data seleksi.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 4"}]
write_module("H4", 1, "Kebocoran data pada fitur", 105, [
    "Menghitung fitur waktu, riwayat, dan relatif tanpa memakai masa depan",
    "Mengenali kebocoran dari label tertunda, pengisian nilai, entitas berulang, dan skor model",
    "Mengaudit fitur dengan hitung ulang, validasi adversarial, waktu tersedia, dan data akhir"
], [l1, l2, l3], video, REF)
