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

X1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.metrics import roc_auc_score\nprint("prediksi batch yang dihitung ulang tiap k jam lawan skor yang selalu segar, risiko tiap pengguna berubah perlahan tiap jam, dua ribu pengguna, AUC dan galat rata rata terhadap skor segar, rata rata sepuluh ulangan")\nprint("selang hitung ulang k jam | AUC | galat mutlak rata rata")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    T, N = 200, 2000\n    z = np.zeros((T, N)); z[0] = r.normal(0, 1, N)\n    for t in range(1, T):\n        z[t] = 0.97 * z[t - 1] + 0.243 * r.normal(0, 1, N)\n    y = (r.random((T, N)) < 1 / (1 + np.exp(-2 * z))).astype(int)\n    for k in (1, 6, 24, 72):\n        auc, mae = [], []\n        for t in range(100, 200, 10):\n            tb = (t // k) * k\n            auc.append(roc_auc_score(y[t], z[tb])); mae.append(np.abs(z[t] - z[tb]).mean())\n        res.setdefault(k, []).append((np.mean(auc), np.mean(mae)))\nfor k, v in res.items():\n    print(k, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nprint("biaya per prediksi diukur sebagai jumlah simpul pohon yang dikunjungi, hutan acak lima puluh pohon, lalu titik impas porsi pengguna aktif antara menghitung semua pengguna secara batch dan menghitung hanya yang meminta secara online, dengan biaya tambahan tetap per permintaan online yang saya tetapkan sebagai asumsi")\nr = np.random.default_rng(0)\nX = r.normal(0, 1, (4000, 8)); y = (r.random(4000) < 1 / (1 + np.exp(-(X[:, :3] @ np.array([1.0, 0.8, 0.6]))))).astype(int)\nm = RandomForestClassifier(50, min_samples_leaf=5, random_state=0, n_jobs=1).fit(X, y)\nXu = r.normal(0, 1, (20000, 8))\nvisit = 0\nfor tr in m.estimators_:\n    visit += np.asarray(tr.decision_path(Xu).sum(axis=1)).ravel()\nv = float(np.mean(visit))\nprint("rata rata simpul dikunjungi per prediksi", round(v, 1))\nprint("biaya tambahan per permintaan online | permintaan per pengguna aktif | titik impas porsi pengguna aktif")\nfor o in (0, 100, 300, 1000):\n    for mm in (1, 3):\n        print(o, mm, round(v / (mm * (v + o)), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("prediksi batch hanya ada untuk pengguna yang sudah ada saat pekerjaan malam berjalan, pengguna baru memakai nilai bawaan, AUC pada permintaan hari itu untuk porsi pengguna baru nol, sepuluh, dan tiga puluh persen, dibandingkan dengan menghitung online, rata rata sepuluh ulangan")\nprint("porsi pengguna baru | AUC batch dengan nilai bawaan | AUC online")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        X = r.normal(0, 1, (n, 4))\n        return X, (r.random(n) < 1 / (1 + np.exp(-(X @ np.array([1.0, 0.8, 0.6, 0.4]))))).astype(int)\n    X, y = buat(3000); Xt, yt = buat(10000)\n    p = LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xt)[:, 1]\n    for f in (0.0, 0.1, 0.3):\n        baru = r.random(10000) < f\n        pb = np.where(baru, y.mean(), p)\n        res.setdefault(f, []).append((roc_auc_score(yt, pb), roc_auc_score(yt, p)))\nfor f, v in res.items():\n    print(f, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
X4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("cache hasil prediksi dengan masa berlaku, lima ribu kunci dengan popularitas miring, lima puluh ribu permintaan pada waktu acak, hit rate dan umur rata rata hasil yang dilayani dari cache untuk beberapa masa berlaku")\nr = np.random.default_rng(0)\nn_kunci, n_req = 5000, 50000\nbobot = 1 / np.arange(1, n_kunci + 1) ** 1.1; bobot /= bobot.sum()\nkunci = r.choice(n_kunci, n_req, p=bobot)\nwaktu = np.sort(r.uniform(0, 1000, n_req))\nprint("masa berlaku | hit rate | umur rata rata saat dilayani | umur terbesar")\nfor ttl in (1, 10, 60, 300):\n    simpan = {}\n    hit, umur = 0, []\n    for k, t in zip(kunci, waktu):\n        if k in simpan and t - simpan[k] < ttl:\n            hit += 1; umur.append(t - simpan[k])\n        else:\n            simpan[k] = t\n    print(ttl, round(hit / n_req, 3), round(float(np.mean(umur)), 2), round(float(np.max(umur)), 1))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("tiga cara menyajikan fitur: fitur stabil dan fitur segar dari data kemarin, fitur stabil dari batch dan fitur segar online, serta semua fitur dihitung online, AUC dan biaya fitur stabil per permintaan sebagai jumlah baris riwayat yang dibaca, riwayat seribu baris per pengguna, rata rata sepuluh ulangan")\nprint("cara | AUC | baris riwayat dibaca per permintaan")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    def buat(n):\n        st = r.normal(0, 1, n); fr = r.normal(0, 1, n)\n        kemarin = 0.3 * fr + math.sqrt(1 - 0.09) * r.normal(0, 1, n)\n        y = (r.random(n) < 1 / (1 + np.exp(-(1.0 * st + 1.0 * fr)))).astype(int)\n        return st, fr, kemarin, y\n    st, fr, kem, y = buat(5000); st2, fr2, kem2, y2 = buat(20000)\n    for nama, A, B, biaya in (("semua dari batch kemarin", np.c_[st, kem], np.c_[st2, kem2], 0), ("hibrida: stabil dari batch, segar online", np.c_[st, fr], np.c_[st2, fr2], 0), ("semua dihitung online", np.c_[st, fr], np.c_[st2, fr2], 1000)):\n        p = LogisticRegression(max_iter=500).fit(A, y).predict_proba(B)[:, 1]\n        res.setdefault(nama, []).append((roc_auc_score(y2, p), biaya))\nfor nama, v in res.items():\n    print(nama, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("pengelompokan mikro permintaan online: permintaan tiba secara Poisson dengan laju seribu per detik, batch ditutup bila penuh atau lewat dua puluh milidetik sejak permintaan pertama, dua puluh ribu permintaan, jumlah panggilan model dan waktu tunggu tambahan")\nr = np.random.default_rng(0)\nlam = 1000.0\ntiba = np.cumsum(r.exponential(1 / lam, 20000))\nprint("ukuran batch maksimum | jumlah panggilan | rata rata tunggu milidetik | persentil sembilan lima tunggu milidetik")\nfor b in (1, 4, 16, 64):\n    tunggu, panggilan, i = [], 0, 0\n    while i < len(tiba):\n        j = i\n        while j + 1 < len(tiba) and j + 1 - i < b and tiba[j + 1] - tiba[i] <= 0.02:\n            j += 1\n        tutup = tiba[i] + 0.02 if (j - i + 1) < b else tiba[j]\n        for q in range(i, j + 1):\n            tunggu.append((tutup - tiba[q]) * 1000)\n        panggilan += 1; i = j + 1\n    print(b, panggilan, round(float(np.mean(tunggu)), 2), round(float(np.percentile(tunggu, 95)), 2))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nprint("fitur jumlah kejadian sepuluh menit terakhir: dihitung dengan jendela geser pada waktu permintaan, dengan jendela tetap yang sedang berjalan dan direset tiap sepuluh menit, dan dengan jendela tetap terakhir yang sudah selesai, label bergantung pada hitungan jendela geser, dua puluh ribu pengguna, rata rata sepuluh ulangan, AUC")\nprint("cara menghitung fitur | AUC")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 20000\n    laju = r.gamma(2.0, 0.15, n)\n    jum = r.poisson(laju * 60)\n    mx = int(jum.max())\n    pos = r.uniform(0, 60, (n, mx)); pos[np.arange(mx)[None, :] >= jum[:, None]] = -1e9\n    t = r.uniform(10, 60, n)\n    geser = ((pos > (t - 10)[:, None]) & (pos <= t[:, None])).sum(1)\n    awal = (np.floor(t / 10) * 10)\n    berjalan = ((pos > awal[:, None]) & (pos <= t[:, None])).sum(1)\n    selesai = ((pos > (awal - 10)[:, None]) & (pos <= awal[:, None])).sum(1)\n    y = (r.random(n) < 1 / (1 + np.exp(-(0.5 * (geser - 3))))).astype(int)\n    for nama, f in (("jendela geser", geser), ("jendela tetap sedang berjalan", berjalan), ("jendela tetap terakhir yang selesai", selesai)):\n        res.setdefault(nama, []).append(roc_auc_score(y, f))\nfor nama, v in res.items():\n    print(nama, round(float(np.mean(v)), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("menghitung ulang prediksi secara periodik lawan berdasarkan peristiwa, nilai yang berubah perlahan dengan lonjakan sesekali, jumlah penghitungan ulang dan galat mutlak rata rata antara nilai sebenarnya dan nilai yang tersimpan, rata rata dua puluh deret")\nprint("cara | jumlah penghitungan ulang rata rata | galat mutlak rata rata")\nres = {}\nfor s in range(20):\n    r = np.random.default_rng(s)\n    T = 2000\n    x = np.zeros(T)\n    for t in range(1, T):\n        x[t] = x[t - 1] + 0.02 * r.normal() + (1.5 * r.normal() if r.random() < 0.01 else 0.0)\n    for thr in (0.2, 0.5, 1.0):\n        simp, n_ref, gal = x[0], 1, []\n        for t in range(T):\n            if abs(x[t] - simp) > thr:\n                simp = x[t]; n_ref += 1\n            gal.append(abs(x[t] - simp))\n        res.setdefault("berdasarkan peristiwa ambang " + str(thr), []).append((n_ref, np.mean(gal)))\n        k = max(1, int(round(T / n_ref)))\n        simp, g2 = x[0], []\n        for t in range(T):\n            if t % k == 0:\n                simp = x[t]\n            g2.append(abs(x[t] - simp))\n        res.setdefault("periodik dengan jumlah sama ambang " + str(thr), []).append((T / k, np.mean(g2)))\nfor nama, v in res.items():\n    print(nama, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.metrics import roc_auc_score\nprint("layanan online gagal dengan peluang q, cadangannya skor dari batch semalam atau nilai konstan, risiko tiap pengguna berubah perlahan, AUC untuk q nol, lima, dua puluh, dan lima puluh persen, rata rata sepuluh ulangan")\nprint("peluang gagal | AUC cadangan batch semalam | AUC cadangan konstan")\nres = {}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    T, N = 120, 4000\n    z = np.zeros((T, N)); z[0] = r.normal(0, 1, N)\n    for t in range(1, T):\n        z[t] = 0.97 * z[t - 1] + 0.243 * r.normal(0, 1, N)\n    t = 100\n    y = (r.random(N) < 1 / (1 + np.exp(-2 * z[t]))).astype(int)\n    tb = (t // 24) * 24\n    for q in (0.0, 0.05, 0.2, 0.5):\n        gagal = r.random(N) < q\n        cad = np.where(gagal, z[tb], z[t]); kon = np.where(gagal, 0.0, z[t])\n        res.setdefault(q, []).append((roc_auc_score(y, cad), roc_auc_score(y, kon)))\nfor q, v in res.items():\n    print(q, *[round(float(a), 3) for a in np.mean(v, axis=0)])\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nprint("umur prediksi saat dilayani untuk pekerjaan batch tiap H jam dengan keterlambatan penyelesaian L jam, permintaan merata dalam waktu, umur diukur dari batas data pekerjaan, rata rata, persentil sembilan lima, dan porsi yang lebih tua dari dua puluh empat jam")\nr = np.random.default_rng(0)\nt = r.uniform(240, 1000, 200000)\nprint("H | L | umur rata rata jam | persentil sembilan lima jam | porsi lebih tua dari dua puluh empat jam")\nfor H_, L in ((24, 2), (24, 6), (6, 2), (1, 0.5)):\n    sel = np.floor((t - L) / H_) * H_\n    umur = t - sel\n    print(H_, L, round(float(umur.mean()), 2), round(float(np.percentile(umur, 95)), 2), round(float((umur > 24).mean()), 3))\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nprint("pekerjaan batch dijalankan dua kali pada data yang sama, hutan acak dengan benih sama, hutan acak dengan benih berbeda, dan regresi logistik, porsi keputusan pada ambang nol koma lima yang berubah antar dua pekerjaan dan selisih probabilitas rata rata, lima ribu butir yang dinilai")\nr = np.random.default_rng(0)\nX = r.normal(0, 1, (1500, 6)); y = (r.random(1500) < 1 / (1 + np.exp(-(X[:, :3] @ np.array([1.0, 0.8, 0.6]) + 0.5 * np.sin(2 * X[:, 3]))))).astype(int)\nXs = r.normal(0, 1, (5000, 6))\ndef hutan(seed): return RandomForestClassifier(30, random_state=seed, n_jobs=1).fit(X, y).predict_proba(Xs)[:, 1]\ndef logit(): return LogisticRegression(max_iter=500).fit(X, y).predict_proba(Xs)[:, 1]\nprint("cara | porsi keputusan berubah | selisih probabilitas rata rata")\nfor nama, a, b in (("hutan acak benih sama", hutan(0), hutan(0)), ("hutan acak benih berbeda", hutan(0), hutan(1)), ("regresi logistik", logit(), logit())):\n    print(nama, round(float(np.mean((a > 0.5) != (b > 0.5))), 4), round(float(np.abs(a - b).mean()), 4))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\nimport warnings\nwarnings.filterwarnings("ignore")\n\nfrom sklearn.metrics import roc_auc_score\nprint("kebocoran waktu pada pekerjaan batch: label adalah apakah aktivitas pada sepuluh hari setelah hari tiga puluh di atas median, fitur sah memakai riwayat sepuluh hari sebelum hari tiga puluh, fitur bocor memakai sepuluh hari sebelum sampai sepuluh hari sesudah hari tiga puluh, dua puluh ribu pengguna, AUC rata rata sepuluh ulangan")\nprint("fitur | AUC")\nres = {"fitur sah sampai hari tiga puluh": [], "fitur bocor melewati hari tiga puluh": []}\nfor s in range(10):\n    r = np.random.default_rng(s)\n    n = 20000\n    laju = r.gamma(2.0, 1.0, n)\n    hari = r.poisson(laju[:, None], (n, 60))\n    masa_depan = hari[:, 30:40].sum(1)\n    y = (masa_depan > np.median(masa_depan)).astype(int)\n    sah = hari[:, 20:30].sum(1); bocor = hari[:, 20:40].sum(1)\n    res["fitur sah sampai hari tiga puluh"].append(roc_auc_score(y, sah)); res["fitur bocor melewati hari tiga puluh"].append(roc_auc_score(y, bocor))\nfor nama, v in res.items():\n    print(nama, round(float(np.mean(v)), 3))\n'

A1 = """
def umur_prediksi(waktu_hitung, waktu_pakai):
    return max(0, waktu_pakai - waktu_hitung)
"""
A2 = """
def titik_impas(biaya_batch, biaya_online, permintaan_per_aktif=1):
    if biaya_online <= 0 or permintaan_per_aktif <= 0:
        return None
    return round(min(1.0, biaya_batch / (permintaan_per_aktif * biaya_online)), 3)
"""
A3 = """
def hit_rate(permintaan, ttl):
    if not permintaan:
        return 0.0
    simpan = {}
    hit = 0
    for t, k in permintaan:
        if k in simpan and t - simpan[k] < ttl:
            hit += 1
        else:
            simpan[k] = t
    return round(hit / len(permintaan), 3)
"""
A4 = """
def umur_hit_rata(permintaan, ttl):
    simpan = {}
    umur = []
    for t, k in permintaan:
        if k in simpan and t - simpan[k] < ttl:
            umur.append(t - simpan[k])
        else:
            simpan[k] = t
    if not umur:
        return None
    return round(sum(umur) / len(umur), 3)
"""
B1 = """
def jumlah_panggilan(n, ukuran):
    return -(-n // ukuran)
"""
B2 = """
def tunggu_rata(ukuran, laju):
    if laju <= 0:
        return None
    return round((ukuran - 1) / (2 * laju), 4)
"""
B3 = """
def jendela_tumbling(waktu, lebar):
    out = {}
    for t in waktu:
        i = int(t // lebar)
        out[i] = out.get(i, 0) + 1
    return out
"""
B4 = """
def refresh_event(nilai, ambang):
    if not nilai:
        return []
    out = [0]
    terakhir = nilai[0]
    for i in range(1, len(nilai)):
        if abs(nilai[i] - terakhir) > ambang:
            out.append(i)
            terakhir = nilai[i]
    return out
"""
C1 = """
def fallback(online, cache, default):
    if online is not None:
        return online
    if cache is not None:
        return cache
    return default
"""
C2 = """
def porsi_melanggar(umur, sla):
    if not umur:
        return 0.0
    return round(sum(1 for u in umur if u > sla) / len(umur), 3)
"""
C3 = """
def berubah_antar_run(p1, p2, ambang=0.5):
    if not p1:
        return 0.0
    return round(sum(1 for a, b in zip(p1, p2) if (a > ambang) != (b > ambang)) / len(p1), 4)
"""
C4 = """
def gabung_as_of(waktu_label, riwayat):
    out = []
    for t in waktu_label:
        nilai = None
        for w, v in riwayat:
            if w <= t:
                nilai = v
            else:
                break
        out.append(nilai)
    return out
"""

l1 = lesson(
    "H6-01-1",
    "Batch dan online: keusangan prediksi, biaya, nilai bawaan untuk pengguna baru, dan cache",
    35,
    [
        "Membedakan prediksi batch dan prediksi online serta kapan masing masing cocok",
        "Mengukur keusangan prediksi batch terhadap kecepatan perubahan data",
        "Menghitung titik impas biaya antara menghitung semua dan menghitung saat diminta",
        "Menilai cache hasil prediksi dengan hit rate dan umur data"
    ],
    [
        tb("Dua cara menyajikan prediksi", "Setelah model dilatih dan dievaluasi, ia harus menyajikan prediksi kepada sistem lain. Ada dua pola dasar. Pada prediksi batch, prediksi dihitung terlebih dulu untuk banyak butir sekaligus, misalnya tiap malam, lalu disimpan dan dibaca saat diperlukan. Pada prediksi online, prediksi dihitung saat ada permintaan, dengan fitur yang tersedia pada saat itu. Pilihan antara keduanya menentukan arsitektur, biaya, dan seberapa segar jawabannya."),
        tb("Ciri batch", "Batch cocok bila semua masukan diketahui sebelumnya dan jawaban tidak perlu seketika, seperti rekomendasi harian atau skor risiko mingguan. Kelebihannya sederhana: pekerjaan dapat dijadwalkan pada jam sepi, dihitung dalam jumlah besar dengan efisien, dan diperiksa sebelum dipakai. Kekurangannya adalah jawaban dapat usang, dan komputasi terbuang untuk pengguna yang tidak pernah meminta."),
        tb("Ciri online", "Online cocok bila masukan baru ada saat permintaan atau jawaban harus mencerminkan keadaan terkini, seperti deteksi penipuan saat transaksi atau terjemahan teks yang baru diketik. Kelebihannya adalah kesegaran dan tidak ada komputasi untuk pengguna yang tidak meminta. Kekurangannya adalah batas waktu respons yang ketat, kebutuhan layanan yang selalu hidup, dan kegagalan layanan langsung terlihat oleh pengguna."),
        tb("Keusangan", "Ukuran pertama untuk memilih adalah seberapa cepat kebenaran berubah. Prediksi batch yang dihitung pada waktu tertentu menggambarkan keadaan pada waktu itu, dan makin lama ia dipakai makin jauh dari keadaan sekarang. Kecepatan perubahan tergantung pada domain, jadi harus diukur, bukan ditebak."),
        CC(X1, "Kode membuat risiko dua ribu pengguna yang berubah perlahan tiap jam dengan korelasi nol koma sembilan tujuh antar jam, dan label yang diambil dari risiko saat itu. Skor batch dihitung ulang tiap satu, enam, dua puluh empat, dan tujuh puluh dua jam, lalu dinilai pada label saat ini. Dilaporkan AUC dan galat mutlak rata rata terhadap skor segar, rata rata sepuluh ulangan.", "keusangan_batch.py"),
        tb("Membaca keusangan batch", "Dengan penghitungan ulang tiap jam, AUC sekitar nol koma delapan enam satu dan galat nol. Tiap enam jam AUC sekitar nol koma delapan tiga enam dan galat sekitar nol koma dua tiga lima. Tiap dua puluh empat jam AUC sekitar nol koma tujuh enam dua dan galat sekitar nol koma lima dua empat. Tiap tujuh puluh dua jam AUC sekitar nol koma enam tiga nol dan galat sekitar nol koma delapan tujuh enam."),
        tb("Arti keusangan batch", "Pada data yang berubah sepelan ini, menghitung ulang tiap enam jam hanya kehilangan sekitar dua setengah poin AUC, sedangkan tiap dua puluh empat jam kehilangan hampir sepuluh poin dan tiap tujuh puluh dua jam kehilangan lebih dari dua puluh tiga poin. Laju perubahan itu adalah parameter yang saya pilih. Pada domain lain, seperti harga yang berubah per detik, batch harian akan jauh lebih buruk, sedangkan pada preferensi yang hampir tetap batch bulanan pun cukup."),
        tb("Biaya komputasi", "Ukuran kedua adalah biaya. Batch menghitung untuk semua butir, sedangkan online hanya untuk yang meminta, tetapi tiap permintaan online membawa biaya tambahan: menerima permintaan, mengambil fitur, dan menjawab dengan cepat. Titik impas menunjukkan porsi pengguna aktif di mana kedua cara memakan biaya sama."),
        CC(X2, "Kode mengukur biaya prediksi hutan acak lima puluh pohon sebagai jumlah simpul yang dikunjungi pada dua puluh ribu butir, lalu menghitung titik impas porsi pengguna aktif untuk beberapa nilai biaya tambahan per permintaan online dan satu atau tiga permintaan per pengguna aktif. Biaya tambahan adalah asumsi yang saya pilih, bukan hasil pengukuran.", "titik_impas_biaya.py"),
        tb("Membaca titik impas", "Rata rata sekitar lima ratus sembilan puluh delapan simpul dikunjungi per prediksi. Tanpa biaya tambahan dan satu permintaan per pengguna aktif, batch dan online sama bila semua pengguna aktif. Dengan biaya tambahan tiga ratus per permintaan titik impas sekitar nol koma enam enam enam untuk satu permintaan per pengguna dan sekitar nol koma dua dua dua untuk tiga permintaan. Dengan biaya tambahan seribu titik impasnya sekitar nol koma tiga tujuh empat dan nol koma satu dua lima."),
        tb("Arti titik impas", "Pada biaya tambahan tiga ratus dan satu permintaan per pengguna, online lebih murah bila kurang dari sekitar dua pertiga pengguna aktif tiap hari. Bila tiap pengguna aktif meminta tiga kali, batas itu turun ke sekitar nol koma dua dua dua, jadi batch menang pada porsi aktif yang jauh lebih kecil. Angka biaya tambahan di sini sepenuhnya asumsi. Pada sistem nyata harus diukur, termasuk biaya mengambil fitur, yang sering lebih besar dari biaya model."),
        tb("Pengguna baru dan cakupan", "Masalah praktis batch adalah cakupan. Pekerjaan malam hanya menghitung untuk butir yang ada pada saat itu. Pengguna yang mendaftar siang hari tidak punya prediksi sampai pekerjaan berikutnya, sehingga sistem perlu nilai bawaan atau jalur online untuk mereka."),
        CC(X3, "Kode melatih regresi logistik pada tiga ribu butir. Pada sepuluh ribu permintaan, sebagian pengguna baru dan hanya mendapat nilai bawaan berupa laju positif rata rata, sedangkan sisanya memakai skor batch. AUC dibandingkan dengan menghitung semua skor online, untuk porsi pengguna baru nol, sepuluh, dan tiga puluh persen, rata rata sepuluh ulangan.", "cakupan_batch.py"),
        tb("Membaca cakupan batch", "Tanpa pengguna baru AUC batch dan online sama, sekitar nol koma delapan nol enam. Dengan sepuluh persen pengguna baru AUC batch sekitar nol koma tujuh delapan sembilan. Dengan tiga puluh persen sekitar nol koma tujuh empat delapan, sedangkan AUC online tetap sekitar nol koma delapan nol enam."),
        tb("Arti cakupan batch", "Sepuluh persen pengguna baru yang hanya mendapat nilai bawaan mengurangi AUC sekitar satu koma tujuh poin, dan tiga puluh persen mengurangi sekitar lima koma delapan poin pada contoh ini. Perbaikan yang umum adalah jalur online khusus untuk pengguna yang tidak ada di tabel batch, sehingga kedua pola dipakai bersama."),
        tb("Cache", "Cache menyimpan hasil prediksi sementara agar permintaan berulang tidak menghitung ulang. Masa berlaku atau umur maksimum mengatur kompromi antara hit rate dan keusangan: masa berlaku panjang menaikkan hit rate tetapi hasilnya makin tua."),
        CC(X4, "Kode mensimulasikan lima ribu kunci dengan popularitas miring dan lima puluh ribu permintaan pada waktu acak dalam seribu satuan waktu. Cache menyimpan hasil dengan masa berlaku satu, sepuluh, enam puluh, dan tiga ratus satuan waktu. Dihitung hit rate dan umur data saat dilayani dari cache.", "cache_prediksi.py"),
        tb("Membaca cache prediksi", "Dengan masa berlaku satu satuan hit rate sekitar nol koma tiga lima tiga dan umur rata rata sekitar nol koma lima. Dengan sepuluh hit rate sekitar nol koma lima sembilan tujuh dan umur sekitar empat koma sembilan delapan. Dengan enam puluh sekitar nol koma tujuh lima enam dan umur sekitar dua puluh sembilan koma delapan tiga. Dengan tiga ratus sekitar nol koma delapan enam empat dan umur sekitar seratus empat puluh koma delapan."),
        tb("Arti cache prediksi", "Umur rata rata hasil yang dilayani sekitar separuh masa berlaku. Hit rate naik makin pelan sementara umur naik hampir sebanding: dari enam puluh ke tiga ratus satuan, hit rate hanya naik sekitar sebelas poin tetapi umur naik sekitar lima kali lipat. Karena popularitas kunci miring, sebagian kecil kunci menghasilkan sebagian besar permintaan, dan cache sangat efektif untuk kunci itu. Pilih masa berlaku dari toleransi keusangan, bukan dari hit rate saja."),
        tb("Pilihan campuran", "Banyak sistem memakai keduanya. Batch menghitung bagian yang mahal dan lambat berubah, dan online menghitung bagian murah yang cepat berubah, seperti dibahas pada pelajaran berikutnya. Bahkan untuk satu model, pilihan dapat berbeda antar penggunaan: layar beranda memakai rekomendasi batch yang disimpan, sedangkan halaman hasil pencarian memakai skor online. Mulailah dengan bertanya apa akibat bila jawaban berumur satu jam, satu hari, atau satu minggu."),
        tb("Pertanyaan untuk memilih", "Empat pertanyaan membantu memilih pola: seberapa cepat kebenaran berubah, apakah semua masukan dikenal sebelumnya, berapa porsi butir yang benar benar diminta, dan apa batas waktu respons. Jawaban yang saling bertentangan, misalnya data cepat berubah tetapi batas waktu longgar, menunjukkan perlunya pola campuran dan pengukuran, bukan tebakan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan laju perubahan dan popularitas yang saya pilih. Biaya tambahan per permintaan online adalah asumsi, bukan pengukuran. Pengukuran waktu nyata tidak dilakukan, sehingga biaya dihitung sebagai jumlah simpul pohon, yang hanya salah satu komponen. Contoh cache memakai satu pembangkitan data dan aliran permintaan yang tidak bergantung pada perubahan nilai."),
        E("H6-01-1-ex1", "mudah", "Tulis fungsi `umur_prediksi(waktu_hitung, waktu_pakai)` yang mengembalikan umur prediksi saat dipakai, yaitu `waktu_pakai - waktu_hitung`, dengan batas bawah nol.", ST("umur_prediksi", "waktu_hitung, waktu_pakai"), PX("""
assert umur_prediksi(2, 10) == 8
assert umur_prediksi(10, 10) == 0
assert umur_prediksi(10, 4) == 0
assert umur_prediksi(0, 0.5) == 0.5
"""), "Gunakan `max` dengan nol.", X(A1)),
        E("H6-01-1-ex2", "sedang", "Tulis fungsi `titik_impas(biaya_batch, biaya_online, permintaan_per_aktif=1)` yang mengembalikan porsi pengguna aktif di mana biaya batch per pengguna sama dengan biaya online total, yaitu `biaya_batch / (permintaan_per_aktif * biaya_online)`, dibatasi paling besar satu dan dibulatkan tiga desimal. Kembalikan `None` bila `biaya_online` atau `permintaan_per_aktif` nol atau kurang.", ST("titik_impas", "biaya_batch, biaya_online, permintaan_per_aktif=1"), PX("""
assert titik_impas(1, 1) == 1.0
assert titik_impas(1, 1, 3) == 0.333
assert titik_impas(2, 1) == 1.0
assert titik_impas(1, 0) is None
assert titik_impas(1, 4, 2) == 0.125
"""), "Batasi hasil dengan `min` terhadap satu.", X(A2)),
        E("H6-01-1-ex3", "sedang", "Tulis fungsi `hit_rate(permintaan, ttl)` yang menerima daftar pasangan `(waktu, kunci)` terurut menurut waktu. Sebuah permintaan adalah hit bila kuncinya sudah tersimpan dan `waktu - waktu_simpan < ttl`. Pada miss, waktu simpan kunci diganti dengan waktu permintaan. Kembalikan porsi hit dibulatkan tiga desimal, dan `0.0` bila kosong.", ST("hit_rate", "permintaan, ttl"), PX("""
assert hit_rate([(0, "a"), (1, "a"), (5, "a")], 3) == 0.333
assert hit_rate([], 3) == 0.0
assert hit_rate([(0, "a"), (0.5, "b")], 3) == 0.0
assert hit_rate([(0, "a"), (1, "a"), (2, "a")], 10) == 0.667
"""), "Simpan waktu terakhir tiap kunci pada kamus.", X(A3)),
        E("H6-01-1-ex4", "menantang", "Tulis fungsi `umur_hit_rata(permintaan, ttl)` dengan aturan cache yang sama seperti `hit_rate`, tetapi mengembalikan rata rata umur data (`waktu - waktu_simpan`) pada permintaan yang hit, dibulatkan tiga desimal. Kembalikan `None` bila tidak ada hit.", ST("umur_hit_rata", "permintaan, ttl"), PX("""
assert umur_hit_rata([(0, "a"), (1, "a"), (2, "a")], 10) == 1.5
assert umur_hit_rata([(0, "a"), (5, "a")], 3) is None
assert umur_hit_rata([], 3) is None
assert umur_hit_rata([(0, "a"), (1, "a"), (5, "a"), (6, "a")], 3) == 1.0
"""), "Pada hit waktu simpan tidak berubah, jadi umur terus bertambah sampai miss.", X(A4)),
    ],
    [
        M("Memilih batch atau online tanpa mengukur seberapa cepat data berubah.", "Ukur penurunan metrik terhadap umur prediksi sebelum memilih selang."),
        M("Mengabaikan pengguna atau butir yang belum ada pada tabel batch.", "Sediakan nilai bawaan atau jalur online untuk butir baru dan ukur dampaknya."),
        M("Memilih masa berlaku cache hanya dari hit rate.", "Pertimbangkan umur data yang dilayani dan toleransi keusangan."),
    ],
    [
        Q("Kapan prediksi batch cocok?", ["Bila masukan diketahui sebelumnya dan jawaban tidak perlu seketika", "Bila jawaban harus muncul dalam milidetik pada masukan baru", "Bila data berubah tiap detik", "Bila tidak ada penyimpanan"], 0, "Batch dapat dijadwalkan pada jam sepi dan diperiksa sebelum dipakai.", hint="Masukan dan waktu."),
        Q("Pada simulasi keusangan, apa yang terjadi bila batch dihitung ulang tiap dua puluh empat jam dibanding tiap jam?", ["AUC turun sekitar sepuluh poin", "AUC naik", "AUC tidak berubah", "AUC menjadi nol"], 0, "AUC sekitar nol koma delapan enam satu turun ke sekitar nol koma tujuh enam dua.", hint="Bandingkan dua baris."),
        Q("Apa yang menentukan titik impas biaya batch dan online?", ["Porsi pengguna aktif, jumlah permintaan per pengguna, dan biaya tambahan per permintaan", "Hanya ukuran model", "Hanya jumlah fitur", "Jumlah pohon saja"], 0, "Titik impas sekitar nol koma enam enam enam pada biaya tambahan tiga ratus dan satu permintaan per pengguna.", hint="Tiga besaran."),
        Q("Apa pengaruh pengguna baru yang hanya mendapat nilai bawaan?", ["AUC batch turun dibanding menghitung online", "AUC naik", "Tidak ada pengaruh", "Model berhenti"], 0, "AUC batch sekitar nol koma tujuh empat delapan dengan tiga puluh persen pengguna baru lawan sekitar nol koma delapan nol enam online.", hint="Lihat tiga porsi."),
        Q("Apa kompromi masa berlaku cache?", ["Masa berlaku panjang menaikkan hit rate tetapi hasil makin tua", "Masa berlaku panjang menurunkan hit rate", "Tidak ada kompromi", "Hit rate selalu satu"], 0, "Dari enam puluh ke tiga ratus satuan hit rate naik sekitar sebelas poin dan umur naik sekitar lima kali lipat.", hint="Bandingkan hit rate dan umur."),
    ],
    [
        "Batch menghitung lebih dulu dan dapat usang, online menghitung saat diminta dan harus cepat.",
        "Ukur penurunan metrik terhadap umur prediksi untuk memilih selang batch.",
        "Titik impas biaya bergantung pada porsi pengguna aktif dan biaya tambahan per permintaan.",
        "Cache menukar kesegaran dengan hit rate lewat masa berlaku.",
    ],
    [],
)

l2 = lesson(
    "H6-01-2",
    "Hibrida dan aliran: fitur stabil dan segar, pengelompokan mikro, jendela waktu, dan penghitungan ulang berbasis peristiwa",
    35,
    [
        "Menggabungkan fitur batch dan fitur online dalam satu prediksi",
        "Memilih ukuran pengelompokan mikro dari waktu tunggu dan jumlah panggilan",
        "Membedakan jendela geser dan jendela tetap pada fitur aliran",
        "Membandingkan penghitungan ulang periodik dan berbasis peristiwa"
    ],
    [
        tb("Di antara dua kutub", "Sebagian besar sistem nyata bukan batch murni atau online murni. Fitur yang mahal dan lambat berubah dihitung batch, fitur yang murah dan cepat berubah dihitung online, dan model memakai keduanya. Pelajaran ini membahas pola hibrida, cara mengelompokkan permintaan online agar efisien, fitur dari aliran data, dan cara memutuskan kapan prediksi dihitung ulang."),
        tb("Fitur stabil dan fitur segar", "Fitur stabil, misalnya kebiasaan jangka panjang pengguna, membutuhkan riwayat panjang untuk dihitung tetapi jarang berubah. Fitur segar, misalnya aktivitas dalam satu jam terakhir, mudah dihitung tetapi cepat usang. Menghitung fitur stabil saat permintaan berarti membaca banyak riwayat tiap kali, sehingga lebih baik dihitung batch dan disimpan."),
        CC(Y1, "Kode membuat satu fitur stabil dan satu fitur segar yang memengaruhi label sama besar. Fitur segar versi kemarin hanya berkorelasi nol koma tiga dengan nilai hari ini. Dibandingkan AUC tiga cara: semua dari batch kemarin, hibrida dengan fitur stabil dari batch dan fitur segar online, dan semua dihitung online, bersama jumlah baris riwayat yang dibaca per permintaan dengan riwayat seribu baris. Rata rata sepuluh ulangan.", "fitur_hibrida.py"),
        tb("Membaca fitur hibrida", "Semua dari batch kemarin memberi AUC sekitar nol koma tujuh satu delapan. Hibrida memberi sekitar nol koma delapan nol satu. Semua online juga sekitar nol koma delapan nol satu, tetapi membaca seribu baris riwayat per permintaan, sedangkan hibrida nol."),
        tb("Arti fitur hibrida", "Hibrida mendapatkan seluruh kenaikan sekitar delapan koma tiga poin dari fitur segar, dengan biaya baca riwayat yang sama dengan batch. Syaratnya adalah fitur stabil memang stabil: bila ternyata berubah cepat, kedua cara tidak lagi setara. Dan model hibrida harus dilatih dengan fitur yang dihitung seperti yang akan dipakai saat melayani, supaya tidak ada perbedaan antara pelatihan dan pelayanan."),
        tb("Pengelompokan mikro", "Menghitung prediksi satu per satu pada model besar sering tidak efisien, karena perangkat keras lebih efisien pada kumpulan. Pengelompokan mikro menahan permintaan online sebentar lalu menghitungnya bersama. Parameter utamanya adalah ukuran batch maksimum dan batas waktu tunggu. Menaikkannya mengurangi jumlah panggilan, tetapi menambah waktu tunggu tiap permintaan."),
        CC(Y2, "Kode mensimulasikan dua puluh ribu permintaan yang tiba secara Poisson dengan laju seribu per detik. Sebuah batch ditutup bila penuh atau bila dua puluh milidetik sudah lewat sejak permintaan pertama. Untuk ukuran maksimum satu, empat, enam belas, dan enam puluh empat dihitung jumlah panggilan model dan waktu tunggu tambahan.", "pengelompokan_mikro.py"),
        tb("Membaca pengelompokan mikro", "Ukuran satu menghasilkan dua puluh ribu panggilan tanpa tunggu. Ukuran empat menghasilkan sekitar lima ribu panggilan, tunggu rata rata sekitar satu koma empat sembilan milidetik, dan persentil sembilan lima sekitar empat koma tujuh tiga. Ukuran enam belas menghasilkan sekitar seribu dua ratus tujuh puluh panggilan dengan tunggu rata rata sekitar tujuh koma tiga sembilan dan persentil sembilan lima sekitar enam belas koma empat sembilan. Ukuran enam puluh empat menghasilkan sekitar sembilan ratus empat puluh lima panggilan dengan tunggu rata rata sekitar sepuluh koma empat sembilan dan persentil sembilan lima sekitar sembilan belas koma sembilan tiga."),
        tb("Arti pengelompokan mikro", "Dari ukuran enam belas ke enam puluh empat, jumlah panggilan hanya turun sekitar seperempat, sedangkan waktu tunggu rata rata naik lebih dari tiga milidetik dan persentil sembilan lima menempel pada batas dua puluh milidetik. Pada laju ini batas waktu menjadi pembatas, bukan ukuran batch. Ukuran enam belas mengambil sebagian besar keuntungan dengan biaya waktu jauh lebih kecil. Keuntungan sebenarnya bergantung pada seberapa besar model diuntungkan oleh batch pada perangkat keras, yang tidak diukur di sini."),
        tb("Fitur dari aliran", "Banyak fitur segar berasal dari aliran kejadian, misalnya jumlah klik sepuluh menit terakhir. Ada dua cara umum menghitungnya. Jendela geser menghitung kejadian sepuluh menit terakhir dari waktu permintaan. Jendela tetap membagi waktu menjadi kotak sepuluh menit, dan fitur adalah hitungan kotak yang sedang berjalan atau kotak terakhir yang selesai. Jendela tetap lebih murah tetapi tidak sama dengan jendela geser."),
        CC(Y3, "Kode membuat kejadian pengguna yang berlaku sebagai proses Poisson dengan laju berbeda tiap pengguna. Label bergantung pada hitungan kejadian sepuluh menit terakhir menurut jendela geser. AUC dibandingkan untuk fitur jendela geser, jendela tetap yang sedang berjalan dan direset tiap sepuluh menit, dan jendela tetap terakhir yang sudah selesai, dua puluh ribu pengguna, rata rata sepuluh ulangan.", "jendela_aliran.py"),
        tb("Membaca jendela aliran", "Jendela geser memberi AUC sekitar nol koma tujuh tujuh lima. Jendela tetap yang sedang berjalan memberi sekitar nol koma enam tujuh delapan, dan jendela tetap terakhir yang selesai memberi sekitar nol koma tujuh satu empat."),
        tb("Arti jendela aliran", "Karena label saya definisikan lewat jendela geser, tentu fitur geser paling cocok, dan perbandingannya menunjukkan harga pendekatan yang lebih murah: sekitar enam poin AUC untuk jendela tetap terakhir yang selesai dan hampir sepuluh poin untuk yang sedang berjalan. Fitur jendela tetap yang sedang berjalan paling buruk tepat setelah reset, karena hampir kosong. Bila definisi label sendiri memakai jendela tetap, selisihnya akan berbeda. Pelajarannya adalah menyamakan cara menghitung fitur antara pelatihan dan pelayanan, karena perbedaan kecil seperti jenis jendela dapat menurunkan metrik."),
        tb("Kapan prediksi dihitung ulang", "Menghitung ulang semua prediksi pada selang tetap boros bila sebagian besar nilai tidak berubah, dan terlambat bila sebagian lain berubah mendadak. Alternatifnya adalah penghitungan ulang berbasis peristiwa: nilai dihitung ulang hanya bila masukannya telah berubah melebihi ambang sejak penghitungan terakhir."),
        CC(Y4, "Kode membuat dua puluh deret nilai yang berubah perlahan dengan lonjakan sesekali. Dibandingkan dua cara menghitung ulang nilai tersimpan: berdasarkan peristiwa saat perubahan melebihi ambang nol koma dua, nol koma lima, atau satu, dan periodik dengan selang tetap yang menghasilkan jumlah penghitungan ulang sama. Dilaporkan galat mutlak rata rata antara nilai sebenarnya dan nilai tersimpan.", "hitung_ulang_peristiwa.py"),
        tb("Membaca penghitungan ulang", "Pada ambang nol koma dua penghitungan ulang berbasis peristiwa sekitar tiga puluh tiga koma enam kali dengan galat sekitar nol koma nol enam empat, sedangkan periodik dengan jumlah sama memberi galat sekitar nol koma tiga enam enam. Pada ambang nol koma lima, sekitar delapan belas kali dengan galat nol koma satu empat nol lawan nol koma lima tujuh sembilan. Pada ambang satu, sekitar dua belas koma dua lima kali dengan galat nol koma dua empat enam lawan nol koma tujuh enam lima."),
        tb("Arti penghitungan ulang", "Dengan jumlah penghitungan ulang sama, berbasis peristiwa memberi galat sekitar tiga sampai enam kali lebih kecil. Penjelasan yang masuk akal, tetapi tidak diuji, adalah bahwa penghitungan ulang terpusat tepat setelah lonjakan. Konsekuensinya sistem harus tahu kapan masukan berubah, yaitu memantau masukan dan menyimpan nilai terakhir yang dipakai. Itu menambah kompleksitas dan hasil ini bergantung pada ciri deret saya, yang sengaja memiliki lonjakan jarang."),
        tb("Mengapa hibrida sering dipilih", "Dalam praktik, hibrida adalah titik temu antara biaya dan kesegaran. Seluruh pekerjaan mahal dipindahkan ke jalur batch yang berjalan terjadwal, dan jalur online hanya mengerjakan sedikit hal murah. Risikonya berpindah ke sambungan antara dua jalur: nilai fitur stabil yang dibaca saat melayani harus berasal dari versi yang sama dengan yang dipakai saat melatih, dan jalur online harus tetap berfungsi bila tabel batch terlambat diperbarui. Karena itu hibrida membutuhkan pemantauan umur tabel fitur, yang dibahas pada pelajaran berikutnya."),
        tb("Memilih parameter dengan data", "Ukuran batch mikro dan ambang penghitungan ulang tidak punya nilai yang benar secara umum. Keduanya dipilih dari anggaran yang diketahui: batas waktu tunggu yang dapat diterima pengguna, jumlah panggilan yang sanggup ditangani model, dan galat yang masih dapat ditoleransi. Cara yang jujur adalah memetakan beberapa nilai seperti pada tabel di atas, lalu memilih nilai terkecil yang sudah memenuhi anggaran, bukan nilai terbesar yang masih bisa dijalankan."),
        tb("Memeriksa kecocokan pelatihan dan pelayanan", "Cara sederhana untuk mendeteksi perbedaan cara menghitung fitur adalah mencatat nilai fitur yang benar benar dipakai saat melayani, lalu menghitung ulang fitur yang sama dari data mentah dengan kode pelatihan dan membandingkannya. Bila keduanya tidak identik, ada perbedaan definisi, misalnya jenis jendela atau zona waktu, dan perbedaan itu harus dicari sebelum menyalahkan model."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi. Pengelompokan mikro tidak diukur pada perangkat keras nyata, jadi keuntungan waktu per panggilan tidak diketahui. Jendela aliran memakai label yang saya definisikan lewat jendela geser sehingga hasil tidak berlaku untuk label berbeda. Penghitungan ulang berbasis peristiwa diukur pada deret dengan lonjakan jarang dan bergantung pada ciri itu."),
        E("H6-01-2-ex1", "mudah", "Tulis fungsi `jumlah_panggilan(n, ukuran)` yang mengembalikan banyak panggilan model untuk `n` permintaan bila tiap panggilan memuat paling banyak `ukuran` permintaan, yaitu pembulatan ke atas dari `n / ukuran`.", ST("jumlah_panggilan", "n, ukuran"), PX("""
assert jumlah_panggilan(10, 3) == 4
assert jumlah_panggilan(0, 5) == 0
assert jumlah_panggilan(9, 3) == 3
assert jumlah_panggilan(1, 64) == 1
"""), "Pembagian lantai dari bilangan negatif dapat dipakai untuk membulatkan ke atas.", X(B1)),
        E("H6-01-2-ex2", "sedang", "Tulis fungsi `tunggu_rata(ukuran, laju)` yang mengembalikan waktu tunggu rata rata sebuah permintaan pada batch yang menunggu terisi `ukuran` permintaan dengan laju kedatangan `laju` per satuan waktu, yaitu `(ukuran - 1) / (2 * laju)`, dibulatkan empat desimal. Kembalikan `None` bila `laju` nol atau kurang.", ST("tunggu_rata", "ukuran, laju"), PX("""
assert tunggu_rata(1, 100) == 0.0
assert tunggu_rata(5, 100) == 0.02
assert tunggu_rata(11, 10) == 0.5
assert tunggu_rata(4, 0) is None
"""), "Permintaan pertama menunggu paling lama dan yang terakhir tidak menunggu.", X(B2)),
        E("H6-01-2-ex3", "sedang", "Tulis fungsi `jendela_tumbling(waktu, lebar)` yang menerima daftar waktu kejadian dan mengembalikan kamus dari nomor jendela (`int(t // lebar)`) ke banyak kejadian di jendela itu.", ST("jendela_tumbling", "waktu, lebar"), PX("""
assert jendela_tumbling([1, 2, 11, 12, 13, 25], 10) == {0: 2, 1: 3, 2: 1}
assert jendela_tumbling([], 10) == {}
assert jendela_tumbling([0, 10], 10) == {0: 1, 1: 1}
assert jendela_tumbling([9.99], 10) == {0: 1}
"""), "Gunakan pembagian lantai untuk nomor jendela.", X(B3)),
        E("H6-01-2-ex4", "menantang", "Tulis fungsi `refresh_event(nilai, ambang)` yang mengembalikan daftar indeks tempat prediksi dihitung ulang: indeks nol selalu dihitung, dan setelah itu sebuah indeks dihitung ulang bila selisih mutlak nilainya terhadap nilai pada penghitungan ulang terakhir lebih besar dari `ambang`. Kembalikan daftar kosong bila `nilai` kosong.", ST("refresh_event", "nilai, ambang"), PX("""
assert refresh_event([0, 0.1, 0.5, 0.6, 1.5], 0.4) == [0, 2, 4]
assert refresh_event([], 1) == []
assert refresh_event([1, 1, 1], 0.5) == [0]
assert refresh_event([0, 1, 0], 0.5) == [0, 1, 2]
"""), "Simpan nilai terakhir yang dipakai dan perbarui hanya saat menghitung ulang.", X(B4)),
    ],
    [
        M("Menghitung fitur yang mahal tiap permintaan.", "Hitung fitur stabil secara batch dan simpan, lalu hitung hanya fitur segar online."),
        M("Menaikkan ukuran batch tanpa memperhatikan waktu tunggu.", "Ukur jumlah panggilan dan persentil waktu tunggu bersama."),
        M("Menghitung fitur jendela dengan cara berbeda antara pelatihan dan pelayanan.", "Pakai definisi jendela yang sama pada kedua jalur dan uji kecocokannya."),
    ],
    [
        Q("Apa pola hibrida pada fitur?", ["Fitur stabil dari batch, fitur segar dihitung online", "Semua dari batch", "Semua dari cache", "Tidak ada fitur"], 0, "Hibrida memberi AUC sekitar nol koma delapan nol satu, sama dengan semua online, tanpa membaca riwayat panjang.", hint="Pembagian tugas."),
        Q("Mengapa ukuran batch mikro enam puluh empat tidak banyak lebih baik dari enam belas pada simulasi?", ["Batas dua puluh milidetik menjadi pembatas pada laju itu", "Model terlalu kecil", "Batch tidak boleh besar", "Waktu tunggu nol"], 0, "Jumlah panggilan turun dari sekitar seribu dua ratus tujuh puluh ke sembilan ratus empat puluh lima saja.", hint="Batas waktu."),
        Q("Mengapa jendela tetap yang sedang berjalan memberi AUC lebih rendah pada contoh?", ["Tepat setelah reset hitungannya hampir kosong dan tidak cocok dengan jendela geser", "Jendela geser lebih murah", "Label tidak bergantung pada waktu", "Kejadian hilang"], 0, "AUC sekitar nol koma enam tujuh delapan lawan nol koma tujuh tujuh lima pada jendela geser.", hint="Reset."),
        Q("Apa keuntungan penghitungan ulang berbasis peristiwa pada contoh?", ["Galat jauh lebih kecil dengan jumlah penghitungan ulang yang sama", "Jumlah penghitungan ulang lebih banyak", "Tidak perlu memantau masukan", "Galat sama"], 0, "Pada ambang nol koma dua galat sekitar nol koma nol enam empat lawan nol koma tiga enam enam.", hint="Bandingkan dua cara."),
        Q("Apa syarat penghitungan ulang berbasis peristiwa?", ["Sistem harus memantau masukan dan menyimpan nilai terakhir yang dipakai", "Tidak ada syarat", "Data harus nol", "Model harus linear"], 0, "Itu menambah kompleksitas dibanding jadwal tetap.", hint="Perlu tahu kapan berubah."),
    ],
    [
        "Hibrida menghitung fitur stabil secara batch dan fitur segar saat diminta.",
        "Pengelompokan mikro menukar jumlah panggilan dengan waktu tunggu, ukur keduanya.",
        "Cara menghitung fitur jendela harus sama antara pelatihan dan pelayanan.",
        "Penghitungan ulang berbasis peristiwa menghemat komputasi bila perubahan jarang dan mendadak.",
    ],
    [],
)

l3 = lesson(
    "H6-01-3",
    "Operasi sehari hari: cadangan saat gagal, umur prediksi, pekerjaan yang diulang, dan kebocoran waktu pada pekerjaan batch",
    35,
    [
        "Merancang cadangan saat jalur online gagal dan mengukur harganya",
        "Menghitung umur prediksi dari selang pekerjaan dan keterlambatannya",
        "Menguji apakah pekerjaan batch yang diulang menghasilkan keputusan yang sama",
        "Mencegah kebocoran waktu saat fitur dihitung untuk pekerjaan batch"
    ],
    [
        tb("Setelah desain, operasi", "Memilih batch atau online hanyalah awal. Sistem yang berjalan tiap hari menghadapi layanan yang kadang gagal, pekerjaan yang terlambat, pekerjaan yang diulang setelah kegagalan, dan data yang dipotong pada waktu yang salah. Pelajaran ini mengukur empat hal itu pada simulasi supaya keputusan operasi punya angka, bukan hanya firasat."),
        tb("Cadangan saat jalur online gagal", "Jalur online bergantung pada layanan fitur, jaringan, dan model yang semuanya dapat gagal. Bila gagal, sistem harus tetap menjawab. Pilihan cadangan yang umum adalah skor dari batch semalam bila ada, dan nilai konstan bila tidak ada. Cadangan batch butuh penyimpanan prediksi untuk semua pengguna, yang merupakan biaya tambahan."),
        CC(Z1, "Kode mensimulasikan layanan online yang gagal dengan peluang q pada tiap permintaan. Risiko tiap pengguna berubah perlahan sehingga skor batch semalam masih informatif. Dibandingkan AUC bila cadangannya skor batch semalam dan bila cadangannya nilai konstan, untuk q nol, lima persen, dua puluh persen, dan lima puluh persen, rata rata sepuluh ulangan.", "cadangan_gagal.py"),
        tb("Membaca cadangan", "Pada q nol kedua cara memberi AUC sekitar nol koma delapan enam. Pada lima persen, cadangan batch memberi sekitar nol koma delapan lima delapan dan konstan sekitar nol koma delapan lima. Pada dua puluh persen, sekitar nol koma delapan lima lawan nol koma delapan satu delapan. Pada lima puluh persen, sekitar nol koma delapan tiga delapan lawan nol koma tujuh dua tujuh."),
        tb("Arti cadangan", "Pada lima puluh persen kegagalan cadangan batch kehilangan sekitar dua poin AUC, sedangkan cadangan konstan kehilangan sekitar tiga belas poin. Cadangan batch bukan pengganti sempurna, tetapi pada simulasi ini ia menahan sebagian besar kualitas. Hasil ini bergantung pada anggapan bahwa risiko pengguna berubah perlahan. Bila risiko berubah cepat, skor semalam kurang berguna dan hasilnya akan mendekati cadangan konstan."),
        tb("Umur prediksi", "Prediksi dari pekerjaan batch tidak berumur nol saat dilayani. Pekerjaan yang berjalan tiap H jam memakai data sampai batas tertentu, selesai setelah L jam, dan prediksinya dipakai sampai pekerjaan berikutnya selesai. Umur prediksi diukur dari batas data pekerjaan sampai waktu dilayani, sehingga rata rata sekitar setengah H ditambah L."),
        CC(Z2, "Kode membangkitkan waktu permintaan merata, lalu menghitung umur prediksi yang dilayani untuk pekerjaan tiap dua puluh empat jam dengan keterlambatan dua jam dan enam jam, tiap enam jam dengan keterlambatan dua jam, dan tiap satu jam dengan keterlambatan setengah jam. Dilaporkan umur rata rata, persentil sembilan lima, dan porsi yang lebih tua dari dua puluh empat jam.", "umur_prediksi.py"),
        tb("Membaca umur prediksi", "Tiap dua puluh empat jam dengan keterlambatan dua jam, umur rata rata sekitar tiga belas koma sembilan tiga jam, persentil sembilan lima sekitar dua puluh empat koma delapan tiga, dan sekitar delapan koma lima persen lebih tua dari dua puluh empat jam. Dengan keterlambatan enam jam, rata rata sekitar tujuh belas koma sembilan delapan, persentil sembilan lima sekitar dua puluh delapan koma delapan satu, dan sekitar dua puluh lima koma empat persen lebih tua dari dua puluh empat jam."),
        tb("Arti umur prediksi", "Keterlambatan empat jam tambahan pada pekerjaan harian menaikkan umur rata rata sekitar empat jam, dan menaikkan porsi prediksi yang lebih tua dari satu hari dari sekitar delapan persen menjadi sekitar seperempat. Pekerjaan tiap enam jam dengan keterlambatan dua jam menghasilkan umur rata rata sekitar lima jam dan tidak ada yang melewati satu hari. Jadi janji kesegaran harus dihitung dari selang dan keterlambatan, dan keterlambatan perlu dipantau karena ia menggeser seluruh distribusi umur."),
        tb("Pekerjaan yang diulang", "Pekerjaan batch sering diulang setelah gagal atau saat data dikoreksi. Bila hasil ulangan berbeda dari hasil pertama padahal data sama, pengguna dapat melihat keputusan yang berubah tanpa sebab. Sumber perbedaan yang umum adalah benih acak pada model atau pada pemisahan data."),
        CC(Z3, "Kode melatih dua hutan acak dengan benih sama, dua hutan acak dengan benih berbeda, dan dua regresi logistik pada data yang sama, lalu menilai lima ribu butir dengan masing masing pasangan. Dihitung porsi keputusan pada ambang nol koma lima yang berubah antar dua pekerjaan dan selisih probabilitas rata rata.", "ulang_pekerjaan.py"),
        tb("Membaca pekerjaan ulang", "Hutan acak dengan benih sama dan regresi logistik tidak mengubah keputusan sama sekali dan selisih probabilitas nol. Hutan acak dengan benih berbeda mengubah sekitar sebelas koma lima persen keputusan, dengan selisih probabilitas rata rata sekitar nol koma nol delapan delapan."),
        tb("Arti pekerjaan ulang", "Pada simulasi ini sekitar satu dari sembilan keputusan berubah hanya karena benih berbeda, tanpa perubahan data. Karena itu benih dan versi data dicatat bersama hasil, dan pekerjaan ulang memakai keduanya. Regresi logistik dengan optimasi deterministik tidak mengalami masalah ini, tetapi itu sifat penyelesai yang dipakai di sini, bukan jaminan untuk semua model."),
        tb("Kebocoran waktu pada pekerjaan batch", "Pekerjaan batch menghitung fitur untuk satu tanggal acuan. Bila jendela riwayat tidak dipotong tepat pada tanggal itu, fitur dapat memuat informasi dari sesudah tanggal acuan, yaitu kebocoran. Karena pekerjaan batch sering dijalankan ulang atas data yang sudah lengkap, kebocoran ini mudah lolos: hasil terlihat bagus pada data lama dan buruk saat nyata."),
        CC(Z4, "Kode membuat aktivitas harian dua puluh ribu pengguna. Label adalah apakah aktivitas pada sepuluh hari setelah hari tiga puluh di atas median. Fitur sah memakai sepuluh hari sebelum hari tiga puluh. Fitur bocor memakai sepuluh hari sebelum sampai sepuluh hari sesudah hari tiga puluh, sehingga memuat jendela label. AUC rata rata sepuluh ulangan.", "kebocoran_batch.py"),
        tb("Membaca kebocoran", "Fitur sah memberi AUC sekitar nol koma sembilan empat dua dan fitur bocor sekitar nol koma sembilan delapan lima."),
        tb("Arti kebocoran", "Kebocoran menaikkan AUC sekitar empat poin pada simulasi ini. Kenaikan itu tidak nyata: saat melayani, hari hari sesudah tanggal acuan belum ada. Kenaikan kecil seperti ini justru berbahaya karena tampak masuk akal. Pencegahnya adalah fungsi fitur yang menerima tanggal acuan dan dengan sengaja tidak dapat membaca data sesudahnya, serta uji yang membandingkan fitur dari pekerjaan batch dengan fitur yang tercatat saat pelayanan."),
        tb("Mengapa semua ini perlu diukur", "Cadangan, umur, pengulangan, dan kebocoran sering dianggap urusan teknis di luar model. Padahal masing masing mengubah kualitas yang dialami pengguna. Karena itu keempatnya layak punya angka sendiri dan batas peringatan, seperti metrik model."),
        tb("Memilih batas peringatan", "Batas peringatan dipilih dari angka yang sudah diukur, bukan ditebak. Misalnya, bila janji produk adalah prediksi tidak lebih tua dari satu hari, porsi yang lebih tua dari dua puluh empat jam menjadi metrik yang dipantau, dan peringatan dikirim saat porsi itu melewati nilai yang disepakati. Hal yang sama berlaku untuk jumlah pemakaian cadangan dan perbedaan hasil antara dua pekerjaan."),
        tb("Mencatat apa yang dilayani", "Semua pemeriksaan di atas lebih mudah bila setiap prediksi yang dilayani dicatat bersama versi model, versi data, batas data, dan jalur yang dipakai: online, batch, atau cadangan. Catatan itu memungkinkan menghitung umur prediksi yang sebenarnya, porsi pemakaian cadangan, dan perbedaan antara pekerjaan ulang tanpa menebak. Tanpa catatan, pertanyaan seperti mengapa keputusan kemarin berbeda hanya dapat dijawab dengan dugaan."),
        tb("Latihan berpikir", "Bayangkan layanan yang menjanjikan prediksi tidak lebih tua dari satu hari, memakai pekerjaan tiap dua puluh empat jam, dan kadang terlambat enam jam. Pada simulasi, sekitar seperempat prediksi melewati janji. Pilihan perbaikannya adalah memperpendek selang, mempercepat pekerjaan, atau menambahkan jalur online untuk pengguna yang prediksinya sudah lewat batas. Masing masing punya biaya, dan angka dari pelajaran ini membantu membandingkannya."),
        tb("Urutan kerja yang disarankan", "Mulailah dengan mengukur umur prediksi dan porsi pemakaian cadangan pada sistem yang ada, lalu periksa kestabilan pekerjaan ulang, lalu uji kebocoran waktu dengan membandingkan fitur batch dan fitur pelayanan. Baru setelah itu pertimbangkan perubahan desain, karena banyak masalah ternyata berasal dari operasi dan bukan dari pilihan batch atau online itu sendiri."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan parameter yang saya pilih. Kegagalan layanan dianggap bebas antar permintaan, padahal kegagalan nyata biasanya berkelompok. Perbedaan akibat benih diukur pada satu jenis model dan satu data. Besar kebocoran bergantung pada seberapa kuat aktivitas berkorelasi antar hari pada data yang dibangkitkan."),
        E("H6-01-3-ex1", "mudah", "Tulis fungsi `fallback(online, cache, default)` yang mengembalikan `online` bila tidak `None`, bila tidak `cache` bila tidak `None`, dan bila tidak `default`.", ST("fallback", "online, cache, default"), PX("""
assert fallback(0.7, 0.5, 0.1) == 0.7
assert fallback(None, 0.5, 0.1) == 0.5
assert fallback(None, None, 0.1) == 0.1
assert fallback(0, 0.5, 0.1) == 0
"""), "Nol bukan None, jadi bandingkan dengan None secara eksplisit.", X(C1)),
        E("H6-01-3-ex2", "sedang", "Tulis fungsi `porsi_melanggar(umur, sla)` yang mengembalikan porsi umur yang lebih besar dari `sla` (ketat), dibulatkan empat desimal. Kembalikan nol bila daftar kosong.", ST("porsi_melanggar", "umur, sla"), PX("""
assert porsi_melanggar([1, 30, 5, 25], 24) == 0.5
assert porsi_melanggar([], 24) == 0.0
assert porsi_melanggar([24, 24], 24) == 0.0
assert porsi_melanggar([25, 30], 24) == 1.0
"""), "Nilai yang tepat sama dengan batas belum melanggar.", X(C2)),
        E("H6-01-3-ex3", "sedang", "Tulis fungsi `berubah_antar_run(p1, p2, ambang=0.5)` yang mengembalikan porsi indeks tempat keputusan `p > ambang` berbeda antara dua daftar probabilitas, dibulatkan empat desimal.", ST("berubah_antar_run", "p1, p2, ambang=0.5"), PX("""
assert berubah_antar_run([0.6, 0.4], [0.4, 0.6]) == 1.0
assert berubah_antar_run([0.6, 0.4], [0.7, 0.3]) == 0.0
assert berubah_antar_run([0.6, 0.4, 0.2], [0.7, 0.3, 0.9]) == 0.3333
assert berubah_antar_run([0.5], [0.6]) == 1.0
"""), "Bandingkan dua daftar boolean elemen demi elemen.", X(C3)),
        E("H6-01-3-ex4", "menantang", "Tulis fungsi `gabung_as_of(waktu_label, riwayat)` yang menerima daftar waktu label dan daftar pasangan `(waktu, nilai)` terurut naik, lalu untuk tiap waktu label mengembalikan nilai pada pasangan terakhir dengan `waktu` kurang dari atau sama dengan waktu label, atau `None` bila belum ada.", ST("gabung_as_of", "waktu_label, riwayat"), PX("""
r = [(1, 'a'), (3, 'b')]
assert gabung_as_of([1, 5, 0], r) == ['a', 'b', None]
assert gabung_as_of([], r) == []
assert gabung_as_of([2], []) == [None]
assert gabung_as_of([9], [(1, 'x'), (4, 'y'), (9, 'z')]) == ['z']
"""), "Hanya nilai dengan waktu sampai waktu label yang boleh dipakai, bila tidak terjadi kebocoran.", X(C4)),
    ],
    [
        M("Tidak menyiapkan cadangan saat jalur online gagal.", "Simpan skor batch dan tentukan nilai bawaan, lalu ukur harganya seperti pada simulasi."),
        M("Menyebut prediksi segar tanpa menghitung keterlambatan pekerjaan.", "Hitung umur dari selang dan keterlambatan, lalu pantau porsi yang melewati janji."),
        M("Menjalankan ulang pekerjaan tanpa mencatat benih dan versi data.", "Catat keduanya bersama hasil dan uji bahwa dua pekerjaan identik menghasilkan keputusan yang sama."),
    ],
    [
        Q("Apa yang terjadi pada AUC cadangan batch dan konstan saat lima puluh persen permintaan gagal pada simulasi?", ["Batch sekitar nol koma delapan tiga delapan dan konstan sekitar nol koma tujuh dua tujuh", "Keduanya sama", "Konstan lebih baik", "Keduanya nol"], 0, "Cadangan batch kehilangan sekitar dua poin dan konstan sekitar tiga belas poin dari nol koma delapan enam.", hint="Bandingkan dua kolom terakhir."),
        Q("Berapa perkiraan umur rata rata prediksi untuk pekerjaan tiap H jam dengan keterlambatan L jam?", ["Sekitar setengah H ditambah L", "H dikurangi L", "L saja", "Dua kali H"], 0, "Contoh tiap enam jam dengan keterlambatan dua jam memberi sekitar lima jam.", hint="Rata rata posisi dalam selang ditambah keterlambatan."),
        Q("Apa yang diukur pada pekerjaan ulang dengan benih berbeda?", ["Sekitar sebelas koma lima persen keputusan berubah", "Tidak ada yang berubah", "Semua berubah", "Probabilitas menjadi nol"], 0, "Selisih probabilitas rata rata sekitar nol koma nol delapan delapan.", hint="Hutan acak dengan benih berbeda."),
        Q("Mengapa kebocoran waktu pada pekerjaan batch berbahaya?", ["Metrik tampak lebih baik daripada kualitas nyata saat melayani", "Membuat model lambat", "Menghapus data", "Mengurangi AUC"], 0, "AUC naik sekitar empat poin pada simulasi dengan data yang belum ada saat melayani.", hint="Data sesudah tanggal acuan."),
        Q("Apa pencegah kebocoran yang disarankan?", ["Fungsi fitur menerima tanggal acuan dan tidak membaca data sesudahnya", "Tidak memakai fitur waktu", "Menambah data", "Memperbesar model"], 0, "Ditambah uji perbandingan dengan fitur yang tercatat saat pelayanan.", hint="Potong pada tanggal acuan."),
    ],
    [
        "Cadangan saat gagal punya harga yang dapat diukur, dan skor batch lebih baik daripada nilai konstan bila risiko berubah perlahan.",
        "Umur prediksi sekitar setengah selang ditambah keterlambatan, dan janji kesegaran dihitung dari keduanya.",
        "Catat benih dan versi data supaya pekerjaan ulang menghasilkan keputusan yang sama.",
        "Fitur batch harus dihitung sebagaimana tanggal acuan agar tidak ada kebocoran waktu.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 6"}]
write_module("H6", 1, "Prediksi batch vs online", 105, [
    "Membandingkan prediksi batch dan online dari keusangan, biaya, dan pengguna baru",
    "Merancang pola hibrida, pengelompokan mikro, fitur aliran, dan penghitungan ulang berbasis peristiwa",
    "Mengoperasikan sistem prediksi dengan cadangan, pemantauan umur prediksi, pekerjaan ulang yang stabil, dan pencegahan kebocoran waktu"
], [l1, l2, l3], video, REF)
