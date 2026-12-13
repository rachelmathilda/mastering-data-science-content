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

X1 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(1)\nn = 10000\nkota_asli = ["Jakarta", "Bandung", "Surabaya", "Medan"]\ndef acak_kota():\n    k = kota_asli[int(r.integers(0, 4))]\n    if k == "Jakarta" and r.random() < 0.1:\n        return " jkt "\n    m = r.random()\n    if m < 0.2:\n        return k.upper()\n    if m < 0.35:\n        return " " + k.lower() + "  "\n    return k\ndef acak_jumlah(v):\n    m = r.random()\n    if m < 0.05:\n        return ""\n    if m < 0.07:\n        return "0"\n    if m < 0.65:\n        return str(v)\n    s = "{:,}".format(v).replace(",", ".")\n    return s if m < 0.9 else "Rp " + s\nmentah = []\nfor i in range(n):\n    v = int(r.integers(10, 500)) * 1000\n    u = str(int(r.integers(18, 70))) if r.random() < 0.9 else ("N/A" if r.random() < 0.5 else "")\n    mentah.append({"id": i, "jumlah": acak_jumlah(v), "kota": acak_kota(), "umur": u})\nfor _ in range(300):\n    mentah.append(dict(mentah[int(r.integers(0, n))]))\nprint("mentah", len(mentah), "kota berbeda", len({m["kota"] for m in mentah}))\ndef angka(s):\n    s = s.replace("Rp", "").replace(".", "").strip()\n    return int(s) if s.isdigit() else None\nhasil = []\nhitung = {"id ganda": 0, "jumlah kosong": 0, "jumlah tidak positif": 0}\nlihat = set()\nfor m in mentah:\n    if m["id"] in lihat:\n        hitung["id ganda"] += 1\n        continue\n    lihat.add(m["id"])\n    j = angka(m["jumlah"])\n    if j is None:\n        hitung["jumlah kosong"] += 1\n        continue\n    if j <= 0:\n        hitung["jumlah tidak positif"] += 1\n        continue\n    k = " ".join(m["kota"].lower().split())\n    k = "jakarta" if k == "jkt" else k\n    u = int(m["umur"]) if m["umur"].isdigit() else None\n    hasil.append({"id": m["id"], "jumlah": j, "kota": k.title(), "umur": u})\nprint("dibuang per alasan", hitung)\nprint("bersih", len(hasil), "kota berbeda", len({h["kota"] for h in hasil}))\nprint("umur kosong dipertahankan", sum(1 for h in hasil if h["umur"] is None))\nprint("bagian dibuang", round(1 - len(hasil) / len(mentah), 3))\n'
X2 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nbatch = [(i, i * 10) for i in range(1000)]\ndb = sqlite3.connect(":memory:")\ndb.execute("create table tambah(id integer, nilai integer)")\ndb.execute("create table upsert(id integer primary key, nilai integer)")\ndef muat_tambah():\n    db.executemany("insert into tambah values (?,?)", batch)\ndef muat_upsert():\n    db.executemany("insert or replace into upsert values (?,?)", batch)\ndef n(t):\n    return db.execute("select count(*) from " + t).fetchone()[0]\nfor jalan in (1, 2):\n    muat_tambah()\n    muat_upsert()\n    print("jalan", jalan, "baris tambah", n("tambah"), "baris upsert", n("upsert"))\ndb.execute("create table a(id integer primary key, nilai integer)")\ndb.execute("create table b(id integer primary key, nilai integer)")\ndef muat_gagal(tabel, transaksi):\n    try:\n        if transaksi:\n            db.execute("begin")\n        for i, (k, v) in enumerate(batch):\n            if i == 600:\n                raise RuntimeError("putus")\n            db.execute("insert into " + tabel + " values (?,?)", (k, v))\n        if transaksi:\n            db.execute("commit")\n    except RuntimeError:\n        if transaksi:\n            db.execute("rollback")\ndb.isolation_level = None\nmuat_gagal("a", False)\nmuat_gagal("b", True)\nprint("setelah gagal tengah jalan: tanpa transaksi", n("a"), "dengan transaksi", n("b"))\ndb.execute("insert or replace into a select * from upsert")\nprint("setelah diulang dengan upsert tanpa transaksi", n("a"))\n'
X3 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nhari = 30\nbaru = 1000\ntelat = 30\nrows = []\nnid = 0\nfor d in range(hari):\n    for _ in range(baru):\n        rows.append((nid, d, d))\n        nid += 1\n    if d >= 2:\n        for j in range(telat):\n            rows.append((nid, d - 1 - (j % 2), d))\n            nid += 1\nts = np.array([r_[1] for r_ in rows])\nmasuk = np.array([r_[2] for r_ in rows])\nidn = np.array([r_[0] for r_ in rows])\ndef jalankan(lookback, penuh=False):\n    wm = -1\n    dimuat = set()\n    dibaca = 0\n    for d in range(hari):\n        tampak = masuk <= d\n        if penuh:\n            pilih = tampak\n        else:\n            pilih = tampak & (ts > wm - lookback)\n        dibaca += int(pilih.sum())\n        dimuat.update(idn[pilih].tolist())\n        if pilih.any():\n            wm = max(wm, int(ts[pilih].max()))\n    return len(dimuat), dibaca\ntotal = len(rows)\nprint("baris di sumber", total, "terlambat", total - hari * baru)\nfor nama, kw in [("watermark polos", dict(lookback=0)), ("watermark dengan mundur dua hari", dict(lookback=2)), ("muat ulang penuh tiap hari", dict(lookback=0, penuh=True))]:\n    dm, db_ = jalankan(**kw)\n    print(nama, "| dimuat", dm, "| terlewat", total - dm, "| baris dibaca", db_)\n'
X4 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(4)\ndef hari_data(d):\n    out = []\n    for i in range(1000):\n        rec = {"id": d * 1000 + i, "jumlah": int(r.integers(10, 500)) * 1000}\n        if d >= 2:\n            rec["nilai_baru"] = rec.pop("jumlah")\n        if d >= 3 and r.random() < 0.02:\n            rec["nilai_baru"] = "n/a"\n        out.append(rec)\n    return out\ndef kuat(batch):\n    muat = []\n    for rec in batch:\n        muat.append({"id": rec["id"], "jumlah": int(rec["jumlah"])})\n    return muat\ndef toleran(batch):\n    muat = []\n    karantina = {}\n    dipetakan = 0\n    for rec in batch:\n        if "jumlah" in rec:\n            v = rec["jumlah"]\n        elif "nilai_baru" in rec:\n            v = rec["nilai_baru"]\n            dipetakan += 1\n        else:\n            karantina["kolom hilang"] = karantina.get("kolom hilang", 0) + 1\n            continue\n        if isinstance(v, int):\n            muat.append({"id": rec["id"], "jumlah": v})\n        else:\n            karantina["tipe salah"] = karantina.get("tipe salah", 0) + 1\n    return muat, karantina, dipetakan\nprint("hari | ketat | toleran dimuat | karantina")\nfor d in range(5):\n    b = hari_data(d)\n    try:\n        k = len(kuat(b))\n        kt = "ok " + str(k)\n    except KeyError:\n        kt = "gagal total"\n    m, q, dp = toleran(b)\n    print(d, kt, len(m), "dipetakan dari nama baru", dp, "karantina", q)\n'
Y1 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(5)\nref = [r.lognormal(math.log(100000), 0.6, 2000) for _ in range(30)]\nrm = np.array([b.mean() for b in ref])\nmu, sd = float(rm.mean()), float(rm.std(ddof=1))\nprint("rata rata antar batch rujukan", round(mu), "simpangan", round(sd))\ndef aturan_baris(b):\n    return int(np.sum(~((b > 0) & (b <= 10000000)) | np.isnan(b)))\ndef kasus(nama, b):\n    z = (np.nanmean(b) - mu) / sd\n    ukuran = not (1600 <= len(b) <= 2400)\n    print(nama, "| baris gagal aturan baris", aturan_baris(b), "| jumlah baris", len(b), "| z rata rata batch", round(float(z), 2), "| ditandai batch", abs(z) > 3 or ukuran)\ndasar = r.lognormal(math.log(100000), 0.6, 2000)\nkasus("batch normal", dasar)\nb1 = dasar.copy()\nb1[:40] = np.nan\nb1[40:50] = -5\nkasus("lima puluh baris rusak", b1)\nkasus("satuan salah, semua dibagi seribu", dasar / 1000)\nkasus("satuan salah, semua dikali sepuluh", dasar * 10)\nb4 = np.concatenate([dasar, dasar])\nkasus("seluruh batch digandakan", b4)\nkasus("naik tiga puluh persen", dasar * 1.3)\n'
Y2 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(6)\nn = 5000\ndasar = []\nfor i in range(n):\n    dasar.append({"id": i, "nama": "Pelanggan " + str(i), "surel": "p" + str(i) + "@contoh.id", "kota": ["Jakarta", "Bandung", "Medan"][int(r.integers(0, 3))], "ts": int(r.integers(0, 100))})\ndata = list(dasar)\nfor _ in range(400):\n    data.append(dict(dasar[int(r.integers(0, n))]))\nfor _ in range(250):\n    d = dict(dasar[int(r.integers(0, n))])\n    d["kota"] = "Surabaya"\n    d["ts"] = d["ts"] + 100\n    data.append(d)\nfor _ in range(150):\n    d = dict(dasar[int(r.integers(0, n))])\n    d["id"] = n + int(r.integers(0, 10 ** 6))\n    d["surel"] = d["surel"].upper()\n    d["nama"] = "  " + d["nama"].lower() + " "\n    data.append(d)\nprint("baris total", len(data))\nunik_eksak = {tuple(sorted(d.items())) for d in data}\nprint("setelah buang duplikat eksak", len(unik_eksak))\nterbaru = {}\nfor d in data:\n    if d["id"] not in terbaru or d["ts"] > terbaru[d["id"]]["ts"]:\n        terbaru[d["id"]] = d\nprint("setelah ambil versi terbaru per id", len(terbaru))\nkonflik = {}\nfor d in unik_eksak:\n    dd = dict(d)\n    konflik.setdefault(dd["id"], set()).add(dd["kota"])\nprint("id dengan versi bertentangan setelah buang eksak", sum(1 for v in konflik.values() if len(v) > 1))\nkunci = {}\nfor d in terbaru.values():\n    k = d["surel"].lower()\n    if k not in kunci or d["ts"] > kunci[k]["ts"]:\n        kunci[k] = d\nprint("setelah kunci surel dinormalkan", len(kunci), "benar", n)\nprint("kota terbaru Surabaya pada hasil akhir", sum(1 for d in kunci.values() if d["kota"] == "Surabaya"))\n'
Y3 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(7)\nlatih = r.normal(100, 15, 20000)\nrata, sd = float(latih.mean()), float(latih.std())\nprint("statistik latih rata rata", round(rata, 2), "simpangan", round(sd, 2))\nprint("batch | rata rata asli | z dengan statistik tersimpan | z dengan statistik dihitung ulang | ditandai z lebih dari satu: tersimpan, ulang")\nfor k, geser in enumerate([0, 5, 10, 20, 30]):\n    x = r.normal(100 + geser, 15, 5000)\n    z1 = (x - rata) / sd\n    z2 = (x - x.mean()) / x.std()\n    print(k, round(float(x.mean()), 1), round(float(z1.mean()), 2), round(float(z2.mean()), 2), round(float((z1 > 1).mean()), 3), round(float((z2 > 1).mean()), 3))\n'
Y4 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nfrom sklearn.ensemble import RandomForestClassifier\nr = np.random.default_rng(8)\nn_user = 300\nper = 20\nuid = np.repeat(np.arange(n_user), per)\nefek = r.normal(0, 1, n_user)[uid]\nx = r.normal(0, 1, n_user * per)\ny = (efek + 0.3 * x + r.normal(0, 0.15, n_user * per) > 0).astype(int)\nX = np.column_stack([x, uid])\nacak = r.random(len(y)) < 0.5\nm1 = RandomForestClassifier(n_estimators=50, random_state=0).fit(X[acak], y[acak])\na1 = float((m1.predict(X[~acak]) == y[~acak]).mean())\nbagian = np.isin(uid, np.arange(0, n_user, 2))\nm2 = RandomForestClassifier(n_estimators=50, random_state=0).fit(X[bagian], y[bagian])\na2 = float((m2.predict(X[~bagian]) == y[~bagian]).mean())\nprint("contoh latih acak", int(acak.sum()), "uji", int((~acak).sum()), "bagian uji dengan pengguna yang ada di latih", round(float(np.isin(uid[~acak], uid[acak]).mean()), 3))\nprint("akurasi uji pembagian baris acak", round(a1, 3))\nprint("contoh latih grup", int(bagian.sum()), "uji", int((~bagian).sum()), "bagian uji dengan pengguna yang ada di latih", round(float(np.isin(uid[~bagian], uid[bagian]).mean()), 3))\nprint("akurasi uji pembagian per pengguna", round(a2, 3))\nprint("laju positif", round(float(y.mean()), 3))\n'
Z1 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\ntugas = {\n    "ambil_pelanggan": ([], 4),\n    "ambil_pesanan": ([], 6),\n    "bersih_pelanggan": (["ambil_pelanggan"], 3),\n    "bersih_pesanan": (["ambil_pesanan"], 5),\n    "gabung": (["bersih_pelanggan", "bersih_pesanan"], 8),\n    "fitur_rfm": (["gabung"], 7),\n    "fitur_waktu": (["bersih_pesanan"], 4),\n    "validasi": (["fitur_rfm", "fitur_waktu"], 2),\n    "muat_toko_fitur": (["validasi"], 3),\n}\ndef urutan(dep):\n    indeg = {t: len(set(d)) for t, d in dep.items()}\n    anak = {t: [] for t in dep}\n    for t, d in dep.items():\n        for p in set(d):\n            anak[p].append(t)\n    siap = sorted(t for t, v in indeg.items() if v == 0)\n    out = []\n    while siap:\n        t = siap.pop(0)\n        out.append(t)\n        for c in sorted(anak[t]):\n            indeg[c] -= 1\n            if indeg[c] == 0:\n                siap.append(c)\n        siap.sort()\n    return out if len(out) == len(dep) else None\ndep = {t: d for t, (d, w) in tugas.items()}\ndur = {t: w for t, (d, w) in tugas.items()}\no = urutan(dep)\nprint("urutan eksekusi", o)\nmulai = {}\nfor t in o:\n    mulai[t] = max([mulai[p] + dur[p] for p in dep[t]], default=0)\nprint("total durasi berurutan", sum(dur.values()), "menit, jalur kritis", max(mulai[t] + dur[t] for t in o), "menit")\ndef turunan(gagal):\n    hasil = set()\n    ulang = True\n    while ulang:\n        ulang = False\n        for t, d in dep.items():\n            if t not in hasil and t != gagal and (gagal in d or hasil & set(d)):\n                hasil.add(t)\n                ulang = True\n    return hasil\nfor g in ["ambil_pelanggan", "bersih_pesanan", "validasi"]:\n    print("bila", g, "gagal, tugas yang terlewat", len(turunan(g)))\ndep2 = dict(dep)\ndep2["ambil_pelanggan"] = ["muat_toko_fitur"]\nprint("dengan ketergantungan melingkar", urutan(dep2))\n'
Z2 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(9)\njobs = 20000\nbaris = 100\nprint("tiap percobaan menulis seratus baris lalu gagal dengan peluang p setelah menulis, dua puluh ribu pekerjaan")\nprint("p | maks ulang | sukses | rata rata percobaan | rata rata baris non idempoten | pekerjaan dengan baris ganda | baris idempoten")\nfor p in [0.05, 0.2, 0.5]:\n    for maks in [0, 1, 3]:\n        sukses = 0\n        coba = 0\n        ganda = 0\n        tulis = 0\n        for _ in range(jobs):\n            a = 0\n            ok = False\n            while a <= maks:\n                a += 1\n                if r.random() >= p:\n                    ok = True\n                    break\n            sukses += int(ok)\n            coba += a\n            tulis += a * baris\n            ganda += int(a > 1)\n        print(p, maks, round(sukses / jobs, 4), round(coba / jobs, 3), round(tulis / jobs, 1), round(ganda / jobs, 4), baris)\n'
Z3 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(10)\ndef benar(s):\n    return " ".join(s.lower().split()).title()\ndef cacat(s):\n    s = s.strip().title()\n    return s.replace("  ", " ")\nalfabet = list("abjkt  ")\nkasus = ["".join(r.choice(alfabet, int(r.integers(1, 9)))) for _ in range(5000)]\nprint("lima ribu masukan acak")\nfor nama, f in [("benar", benar), ("cacat", cacat)]:\n    tidak_idem = [k for k in kasus if f(f(k)) != f(k)]\n    spasi = sum(1 for k in kasus if "  " in f(k))\n    print(nama, "| gagal idempoten", len(tidak_idem), "| keluaran masih memuat spasi ganda", spasi, "| jumlah baris sama", len([f(k) for k in kasus]) == len(kasus))\n    if tidak_idem:\n        print("contoh gagal", repr(tidak_idem[0]), repr(f(tidak_idem[0])), repr(f(f(tidak_idem[0]))))\n'
Z4 = '\nimport math\nimport re\nimport sqlite3\nimport statistics\nimport numpy as np\n\nr = np.random.default_rng(11)\nhari = 35\nn = []\nfor d in range(hari):\n    dasar = 10000 if d % 7 < 5 else 7000\n    n.append(int(r.normal(dasar, dasar * 0.03)))\nn[24] = int(n[24] * 0.4)\ndef aturan_naif(i):\n    return n[i] < 0.8 * statistics.median(n[i - 7:i])\ndef aturan_hari(i):\n    s = [n[j] for j in range(i - 28, i, 7) if j >= 0]\n    return n[i] < 0.8 * statistics.median(s)\nnaif = [i for i in range(7, hari) if aturan_naif(i)]\nhr = [i for i in range(14, hari) if aturan_hari(i)]\nprint("hari kerja sekitar sepuluh ribu baris, akhir pekan sekitar tujuh ribu, hari dua puluh empat turun menjadi", n[24])\nprint("aturan median tujuh hari terakhir menandai hari", naif, "dengan hari dalam pekan", [i % 7 for i in naif])\nprint("aturan hari yang sama menandai hari", hr, "dengan hari dalam pekan", [i % 7 for i in hr])\nprint("hari dua puluh empat termasuk akhir pekan", 24 % 7 >= 5)\n'

A1 = """
def bagian_dibuang(masuk, keluar):
    if masuk == 0:
        return None
    return round((masuk - keluar) / masuk, 3)
"""
A2 = """
def upsert(tabel, baris, kunci):
    hasil = dict(tabel)
    for b in baris:
        hasil[b[kunci]] = b
    return hasil
"""
A3 = """
def ambil_baru(rows, watermark, lookback):
    return [r for r in rows if r["t"] > watermark - lookback]
"""
A4 = """
def pisah_karantina(rows, kolom_wajib):
    bersih = []
    karantina = []
    for r in rows:
        if all(r.get(k) is not None for k in kolom_wajib):
            bersih.append(r)
        else:
            karantina.append(r)
    return bersih, karantina
"""
B1 = """
def bagian_kosong(rows, kolom):
    if not rows:
        return None
    n = sum(1 for r in rows if r.get(kolom) is None)
    return round(n / len(rows), 3)
"""
B2 = """
def ambil_terbaru(rows, kunci, waktu):
    pilih = {}
    for r in rows:
        k = r[kunci]
        if k not in pilih or r[waktu] > pilih[k][waktu]:
            pilih[k] = r
    return [pilih[k] for k in sorted(pilih)]
"""
B3 = """
def terapkan_statistik(nilai, stat):
    if stat["sd"] == 0:
        return [0.0 for _ in nilai]
    return [round((v - stat["rata"]) / stat["sd"], 3) for v in nilai]
"""
B4 = """
def pisah_grup(rows, kunci_grup, bagian_uji):
    grup = sorted({r[kunci_grup] for r in rows})
    n_uji = int(len(grup) * bagian_uji)
    uji_grup = set(grup[len(grup) - n_uji:]) if n_uji else set()
    latih = [r for r in rows if r[kunci_grup] not in uji_grup]
    uji = [r for r in rows if r[kunci_grup] in uji_grup]
    return latih, uji
"""
C1 = """
def urutan_tugas(dep):
    indeg = {t: len(set(d)) for t, d in dep.items()}
    anak = {t: [] for t in dep}
    for t, d in dep.items():
        for p in set(d):
            anak[p].append(t)
    siap = sorted(t for t, v in indeg.items() if v == 0)
    hasil = []
    while siap:
        t = siap.pop(0)
        hasil.append(t)
        for c in anak[t]:
            indeg[c] -= 1
            if indeg[c] == 0:
                siap.append(c)
        siap.sort()
    if len(hasil) != len(dep):
        return None
    return hasil
"""
C2 = """
def peluang_sukses(p_gagal, n_ulang):
    return round(1 - p_gagal ** (n_ulang + 1), 4)
"""
C3 = """
def lolos_uji_idempoten(fungsi, data):
    sekali = fungsi(data)
    return fungsi(sekali) == sekali
"""
C4 = """
def tanda_hari(hitungan, jendela, rasio_min):
    import statistics
    hasil = []
    for i in range(jendela, len(hitungan)):
        m = statistics.median(hitungan[i - jendela:i])
        if hitungan[i] < rasio_min * m:
            hasil.append(i)
    return hasil
"""

l1 = lesson(
    "H2-05-1",
    "Dasar ETL: transformasi, idempotensi, dan muat inkremental",
    35,
    [
        "Menghitung berapa baris dibuang pada tiap langkah transformasi dan alasannya",
        "Menunjukkan beda muat tambah dengan upsert dan peran transaksi",
        "Mengukur baris yang terlewat oleh watermark polos dan biaya baca tiap strategi",
        "Mengarantina baris yang tidak cocok skema tanpa menghentikan seluruh batch"
    ],
    [
        tb("Apa itu ETL", "ETL singkatan dari extract, transform, load: mengambil data dari sumber, mengubahnya ke bentuk yang berguna, dan memuatnya ke tujuan. Bagi ML, tujuannya biasanya tabel fitur atau data latih. Tiga langkah itu tampak sederhana, tetapi hampir semua kerusakan data diam diam terjadi di sini, karena pipeline yang gagal pelan pelan lebih berbahaya daripada yang gagal keras."),
        tb("Transformasi yang dapat diaudit", "Transformasi yang baik tidak hanya menghasilkan data bersih, tetapi juga mencatat berapa baris hilang di tiap langkah dan mengapa. Catatan itu membuat kita bisa membedakan data yang memang rusak dari pipeline yang salah membuang. Kita mulai dengan contoh data transaksi mentah yang berantakan."),
        CC(X1, "Kode membuat sepuluh ribu catatan transaksi mentah dengan format jumlah yang bercampur, nama kota berbeda tulisan, umur kosong, dan tiga ratus id ganda. Pipeline mengurai jumlah, membuang id ganda, jumlah kosong, dan jumlah tidak positif, menormalkan kota, lalu mencatat jumlah baris yang dibuang per alasan.", "transformasi_audit.py"),
        tb("Membaca audit", "Data mentah berisi sepuluh ribu tiga ratus baris dengan tiga belas tulisan kota yang berbeda. Setelah dibersihkan tersisa sembilan ribu tiga ratus tiga puluh empat baris dengan empat kota. Alasan pembuangan tercatat: tiga ratus id ganda, empat ratus delapan puluh sembilan jumlah kosong, dan seratus tujuh puluh tujuh jumlah tidak positif. Totalnya sekitar sembilan koma empat persen baris."),
        tb("Keputusan yang tersembunyi", "Setiap pembuangan adalah keputusan. Umur yang kosong dipertahankan pada sembilan ratus lima puluh enam baris karena umur bukan syarat, sedangkan jumlah yang kosong dibuang. Bila keputusannya salah, misalnya jumlah nol sebenarnya sah, model akan belajar dari data yang bias. Karena itu aturan pembuangan ditulis eksplisit dan jumlahnya dilaporkan, bukan disembunyikan dalam satu kueri."),
        tb("Idempotensi pada muat", "Pipeline pasti dijalankan ulang: karena gagal, karena jadwal bertabrakan, atau karena seseorang menekan tombol dua kali. Muat yang idempoten memberi hasil yang sama untuk satu kali maupun banyak kali jalan. Tanpa itu, setiap jalan ulang menggandakan data."),
        CC(X2, "Kode memuat seribu baris dua kali ke tabel tanpa kunci dan ke tabel dengan kunci utama memakai sisip atau ganti. Lalu kode mensimulasikan pemutusan di tengah muat, dengan dan tanpa transaksi, dan menjalankan ulang dengan upsert.", "muat_idempoten.py"),
        tb("Membaca muat berulang", "Pada jalan pertama kedua tabel berisi seribu baris. Pada jalan kedua tabel tanpa kunci berisi dua ribu baris, sedangkan tabel upsert tetap seribu. Muat tambah menggandakan data setiap kali dijalankan, upsert tidak."),
        tb("Membaca pemutusan", "Saat muat terputus pada baris keenam ratus, tabel tanpa transaksi menyisakan enam ratus baris setengah jadi, sedangkan transaksi membatalkan semuanya dan menyisakan nol baris. Menjalankan ulang dengan upsert melengkapi tabel pertama menjadi seribu baris tepat. Transaksi dan upsert saling melengkapi: yang satu mencegah keadaan setengah jadi, yang lain membuat pengulangan aman."),
        tb("Muat inkremental", "Memuat ulang seluruh sumber setiap kali menyia nyiakan pekerjaan. Muat inkremental hanya membaca baris yang baru atau berubah sejak jalan terakhir, biasanya memakai watermark: nilai waktu terbesar yang sudah dimuat. Cara ini efisien, tetapi menyimpan asumsi bahwa baris baru selalu bertanda waktu lebih besar."),
        CC(X3, "Kode mensimulasikan tiga puluh hari. Tiap hari tiba seribu baris baru, dan mulai hari ketiga tiba tiga puluh baris terlambat yang bertanda waktu satu atau dua hari lalu. Tiga strategi dibandingkan: watermark polos, watermark dengan mundur dua hari ditambah upsert, dan muat ulang penuh tiap hari.", "watermark.py"),
        tb("Membaca strategi", "Sumber akhirnya berisi tiga puluh ribu delapan ratus empat puluh baris, delapan ratus empat puluh di antaranya terlambat. Watermark polos hanya memuat tiga puluh ribu dan melewatkan semua delapan ratus empat puluh baris terlambat tanpa pesan galat. Watermark dengan mundur dua hari memuat semuanya dengan sekitar delapan puluh delapan ribu baris dibaca. Muat ulang penuh juga lengkap tetapi membaca sekitar empat ratus tujuh puluh tujuh ribu baris."),
        tb("Pelajaran dari watermark", "Mundur beberapa hari dan memakai upsert murah: biaya bacanya sekitar lima koma empat kali lebih kecil dari muat ulang penuh dan tidak ada baris terlewat. Lebar mundur dipilih dari keterlambatan terukur, seperti persentil tinggi jeda kedatangan, bukan tebakan. Karena upsert idempoten, membaca baris yang sama dua kali tidak menimbulkan duplikat."),
        tb("Perubahan skema sumber", "Sumber data berubah tanpa memberi tahu: kolom diganti nama, tipe berubah, nilai baru muncul. Pipeline yang ketat berhenti seluruhnya pada kesalahan pertama. Pipeline yang toleran mengarantina baris bermasalah dan memuat sisanya, dengan hitungan yang dilaporkan."),
        CC(X4, "Kode mensimulasikan lima hari dengan seribu catatan per hari. Pada hari ketiga kolom jumlah berganti nama menjadi nilai baru, dan mulai hari keempat sekitar dua persen nilai berisi teks. Pipeline ketat dibandingkan dengan pipeline toleran yang memetakan nama baru dan mengarantina tipe salah.", "karantina.py"),
        tb("Membaca karantina", "Pipeline ketat berhasil pada dua hari pertama, lalu gagal total mulai hari ketiga karena kolom hilang. Pipeline toleran memetakan nama baru pada seribu catatan hari ketiga dan memuat semuanya. Pada hari keempat ia memuat sembilan ratus tujuh puluh tujuh catatan dan mengarantina dua puluh tiga karena tipe salah, lalu sembilan ratus tujuh puluh enam dan dua puluh empat pada hari kelima."),
        tb("Toleran tidak berarti diam", "Pemetaan nama baru terjadi diam diam bila tidak dilaporkan, dan itu berbahaya karena kolom baru mungkin memiliki arti atau satuan berbeda. Pipeline toleran yang baik mencatat jumlah pemetaan dan karantina, menyimpan baris karantina untuk diperiksa, dan memberi peringatan bila bagian karantina melewati batas."),
        tb("Urutan yang aman", "Dalam satu pekerjaan muat, urutan langkahnya penting. Baca sumber, tulis hasil ke tabel sementara, validasi tabel sementara itu, baru tukar ke tabel tujuan dalam satu transaksi. Dengan begitu pembaca tidak pernah melihat hasil setengah jadi, dan validasi yang gagal tidak merusak tabel yang sedang dipakai model. Pola ini sering disebut penulisan bertahap dan murah diterapkan."),
        tb("Memilih lebar mundur", "Lebar mundur pada watermark adalah angka yang bisa diukur. Catat selisih antara waktu baris bertanda dan waktu baris benar benar tiba di sumber, lihat persentil tinggi selisih itu, lalu pilih lebar mundur sedikit di atasnya. Terlalu sempit melewatkan baris, terlalu lebar menambah biaya baca. Karena upsert aman diulang, kesalahan ke arah terlalu lebar lebih murah daripada kesalahan ke arah terlalu sempit."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, aturan pembuangan dan jumlah kesalahan dipilih untuk contoh, simulasi muat memakai basis dalam memori dengan satu penulis, dan keterlambatan pada simulasi watermark dibuat dengan rentang yang diketahui."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: membuang baris tanpa mencatat alasannya; memuat dengan penambahan polos yang tidak aman diulang; memakai watermark polos pada sumber dengan data terlambat; dan memetakan perubahan skema diam diam tanpa laporan."),
        tb("Ringkasan pelajaran", "Transformasi diaudit per alasan pembuangan. Muat dibuat idempoten dengan upsert dan transaksi. Watermark diberi mundur agar baris terlambat tidak lolos. Baris yang tidak cocok skema dikarantina dan dilaporkan."),
        E("H2-05-1-ex1", "mudah", "Tulis fungsi `bagian_dibuang(masuk, keluar)` yang mengembalikan bagian baris yang dibuang, dibulatkan tiga desimal, dan `None` bila `masuk` nol.", ST("bagian_dibuang", "masuk, keluar"), PX("""
assert bagian_dibuang(100, 90) == 0.1
assert bagian_dibuang(0, 0) is None
assert bagian_dibuang(10, 10) == 0.0
assert bagian_dibuang(4, 1) == 0.75
"""), "Bagi selisih masuk dan keluar dengan masuk.", X(A1)),
        E("H2-05-1-ex2", "mudah", "Tulis fungsi `upsert(tabel, baris, kunci)` yang mengembalikan kamus baru berisi isi `tabel` ditambah tiap kamus pada `baris` berdasarkan nilai `kunci`. Baris dengan kunci yang sama menimpa. `tabel` asli tidak boleh berubah.", ST("upsert", "tabel, baris, kunci"), PX("""
t = upsert({}, [{"id": 1, "v": 1}], "id")
assert t == {1: {"id": 1, "v": 1}}
assert upsert(t, [{"id": 1, "v": 1}], "id") == t
assert upsert(t, [{"id": 1, "v": 2}, {"id": 2, "v": 3}], "id") == {1: {"id": 1, "v": 2}, 2: {"id": 2, "v": 3}}
assert t == {1: {"id": 1, "v": 1}}
"""), "Salin kamus dulu lalu isi dengan baris.", X(A2)),
        E("H2-05-1-ex3", "sedang", "Tulis fungsi `ambil_baru(rows, watermark, lookback)` yang mengembalikan baris dengan `r[\"t\"]` lebih besar dari `watermark - lookback`, dengan urutan asli.", ST("ambil_baru", "rows, watermark, lookback"), PX("""
rows = [{"t": 1}, {"t": 5}, {"t": 9}]
assert ambil_baru(rows, 5, 0) == [{"t": 9}]
assert ambil_baru(rows, 5, 4) == [{"t": 5}, {"t": 9}]
assert ambil_baru([], 5, 2) == []
assert ambil_baru(rows, 9, 0) == []
"""), "Pakai perbandingan lebih besar tegas terhadap watermark dikurangi lookback.", X(A3)),
        E("H2-05-1-ex4", "menantang", "Tulis fungsi `pisah_karantina(rows, kolom_wajib)` yang mengembalikan pasangan `(bersih, karantina)`. Baris masuk karantina bila ada kolom wajib yang tidak ada atau bernilai `None`. Nilai nol dan teks kosong tetap dianggap ada. Urutan asli dipertahankan.", ST("pisah_karantina", "rows, kolom_wajib"), PX("""
b, k = pisah_karantina([{"a": 1, "b": 2}, {"a": None, "b": 2}, {"b": 3}], ["a", "b"])
assert b == [{"a": 1, "b": 2}]
assert k == [{"a": None, "b": 2}, {"b": 3}]
assert pisah_karantina([], ["a"]) == ([], [])
assert pisah_karantina([{"a": 0}], ["a"]) == ([{"a": 0}], [])
"""), "Pakai get supaya kolom yang hilang sama dengan None.", X(A4)),
    ],
    [
        M("Membuang baris tanpa mencatat alasan dan jumlahnya.", "Hitung dan laporkan pembuangan per alasan di setiap langkah."),
        M("Memuat dengan penambahan polos yang tidak aman diulang.", "Pakai upsert pada kunci dan bungkus muat dalam transaksi."),
        M("Memakai watermark polos pada sumber yang menerima data terlambat.", "Mundur sesuai keterlambatan terukur dan muat dengan upsert."),
    ],
    [
        Q("Apa yang terjadi bila muat dengan penambahan polos dijalankan dua kali?", ["Data tergandakan menjadi dua kali lipat", "Data tetap sama", "Muat gagal", "Data hilang"], 0, "Tabel tanpa kunci berisi dua ribu baris setelah jalan kedua.", hint="Dua kali jalan."),
        Q("Apa gunanya transaksi pada muat?", ["Mencegah keadaan setengah jadi saat muat terputus", "Mempercepat muat", "Menghapus duplikat", "Mengubah skema"], 0, "Tanpa transaksi tersisa enam ratus baris, dengan transaksi nol.", hint="Setengah jadi."),
        Q("Mengapa watermark polos melewatkan delapan ratus empat puluh baris?", ["Baris terlambat bertanda waktu di bawah watermark", "Baris itu rusak", "Basis menolaknya", "Jadwal salah"], 0, "Pembacaan hanya mengambil baris dengan waktu lebih besar dari watermark.", hint="Terlambat."),
        Q("Berapa kali lebih murah muat dengan mundur dua hari dibanding muat ulang penuh pada contoh?", ["Sekitar lima koma empat kali", "Sama", "Dua kali", "Seratus kali"], 0, "Sekitar delapan puluh delapan ribu lawan empat ratus tujuh puluh tujuh ribu baris dibaca.", hint="Perbandingan baris dibaca."),
        Q("Apa yang harus menyertai pipeline toleran?", ["Laporan jumlah pemetaan dan karantina", "Penghapusan baris karantina", "Pengabaian skema", "Tidak ada"], 0, "Pemetaan diam diam bisa menyembunyikan perubahan arti kolom.", hint="Jangan diam."),
    ],
    [
        "Catat pembuangan baris per alasan di setiap langkah transformasi.",
        "Upsert dan transaksi membuat muat aman diulang dan tidak setengah jadi.",
        "Watermark diberi mundur dan dipasangkan dengan upsert agar baris terlambat tidak terlewat.",
        "Karantina dan laporkan baris yang tidak cocok skema alih alih menghentikan seluruh batch.",
    ],
    [],
)

l2 = lesson(
    "H2-05-2",
    "Kualitas data dalam pipeline: validasi, duplikat, statistik tersimpan, dan pembagian",
    35,
    [
        "Membedakan aturan tingkat baris dari aturan tingkat batch pada validasi",
        "Menghapus duplikat dengan kunci dan waktu, bukan hanya baris identik",
        "Menjelaskan mengapa statistik normalisasi disimpan dari data latih",
        "Menunjukkan kebocoran akibat pembagian baris acak pada data berkelompok"
    ],
    [
        tb("Validasi dua tingkat", "Validasi data di pipeline bekerja di dua tingkat. Aturan tingkat baris memeriksa tiap baris sendirian: nilai tidak kosong, berada dalam rentang, tipenya benar. Aturan tingkat batch memeriksa sifat kelompok: jumlah baris, rata rata, bagian nilai kosong. Keduanya diperlukan karena kerusakan yang paling mahal sering lolos dari aturan baris."),
        CC(Y1, "Kode membuat tiga puluh batch rujukan berisi dua ribu nilai transaksi untuk mengukur rata rata dan simpangan rata rata antar batch. Lalu enam batch uji diperiksa dengan aturan baris dan aturan batch: baris rusak, satuan salah ke dua arah, batch digandakan, dan kenaikan tiga puluh persen.", "validasi_dua_tingkat.py"),
        tb("Membaca validasi", "Batch normal lolos dengan skor z sekitar minus satu. Lima puluh baris rusak tertangkap aturan baris, tetapi tidak mengubah rata rata batch cukup banyak untuk ditandai oleh aturan batch. Sebaliknya, satuan yang salah, entah dibagi seribu atau dikali sepuluh, tidak menggagalkan satu baris pun tetapi menghasilkan skor z yang sangat jauh dari wajar."),
        tb("Aturan batch lain", "Batch yang digandakan memiliki rata rata yang sama persis dan lolos pemeriksaan rata rata, tetapi aturan jumlah baris menandainya karena isinya empat ribu baris, bukan sekitar dua ribu. Kenaikan tiga puluh persen yang tidak dijelaskan menghasilkan skor z sekitar tujuh belas. Aturan yang berbeda menangkap kegagalan yang berbeda, jadi satu aturan tidak cukup."),
        tb("Memilih ambang", "Ambang tiga simpangan pada contoh adalah pilihan yang sangat longgar untuk batch yang stabil. Pada data nyata, simpangan antar batch dihitung dari riwayat, termasuk musim mingguan, dan ambang disesuaikan sampai alarm palsu jarang tetapi kegagalan sungguhan terlihat. Ambang yang dipilih dari riwayat juga perlu ditinjau ulang saat data berubah wajar."),
        tb("Duplikat", "Duplikat datang dalam beberapa jenis. Ada salinan identik, ada baris dengan id sama tetapi isi berbeda karena versi berbeda, dan ada orang atau entitas sama dengan id berbeda dan tulisan sedikit berbeda. Satu cara hanya menangkap satu jenis."),
        CC(Y2, "Kode membuat lima ribu pelanggan, lalu menambahkan empat ratus salinan identik, dua ratus lima puluh versi lebih baru dengan kota berbeda, dan seratus lima puluh duplikat dengan id baru serta surel dan nama yang tulisannya berbeda. Tiga strategi dibandingkan: buang baris identik, ambil versi terbaru per id, dan kunci surel yang dinormalkan.", "strategi_duplikat.py"),
        tb("Membaca strategi", "Dari lima ribu delapan ratus baris, membuang baris identik menyisakan lima ribu tiga ratus sembilan puluh tujuh, tetapi dua ratus empat puluh tujuh id masih memiliki versi yang bertentangan. Mengambil versi terbaru per id menyisakan lima ribu seratus lima puluh. Baru dengan kunci surel yang dinormalkan, hasilnya tepat lima ribu, sama dengan jumlah pelanggan sebenarnya."),
        tb("Mengapa versi terbaru", "Versi terbaru dipilih berdasarkan waktu, bukan urutan baris dalam berkas, karena urutan berkas tidak menjamin apa pun. Pada hasil akhir, dua ratus empat puluh tujuh pelanggan membawa kota terbaru yang benar. Membuang baris identik saja akan membiarkan model belajar dari dua versi berbeda untuk orang yang sama."),
        tb("Statistik yang disimpan", "Banyak transformasi punya parameter yang dipelajari dari data, seperti rata rata dan simpangan untuk standarisasi. Parameter itu dihitung dari data latih lalu disimpan sebagai bagian dari model. Saat melayani, parameter yang sama dipakai ulang, bukan dihitung ulang dari data yang sedang masuk."),
        CC(Y3, "Kode menghitung rata rata dan simpangan dari dua puluh ribu nilai latih, lalu memeriksa lima batch layanan dengan rata rata yang bergeser nol sampai tiga puluh. Tiap batch distandarkan dua cara: dengan statistik latih tersimpan dan dengan statistik batch itu sendiri. Kode mencatat rata rata skor z dan bagian nilai dengan z lebih dari satu.", "statistik_tersimpan.py"),
        tb("Membaca standarisasi", "Statistik latih memberi rata rata sekitar sembilan puluh sembilan koma sembilan dan simpangan sekitar empat belas koma delapan sembilan. Dengan statistik tersimpan, rata rata z naik sesuai pergeseran: sekitar nol koma tiga enam, nol koma enam empat, satu koma tiga empat, lalu dua koma nol satu. Bagian nilai dengan z lebih dari satu naik dari sekitar enam belas persen menjadi sekitar delapan puluh empat persen."),
        tb("Bahaya menghitung ulang", "Dengan statistik yang dihitung ulang per batch, rata rata z selalu nol dan bagian z lebih dari satu tetap sekitar enam belas persen, apa pun yang terjadi pada data. Pergeseran nyata menjadi tidak terlihat, padahal model dilatih untuk memahami skala yang lain. Statistik tersimpan membuat pergeseran terlihat dan menjaga arti fitur sama dengan saat pelatihan."),
        tb("Pembagian data", "Pembagian data latih dan uji adalah bagian dari pipeline, dan kesalahan di sini membuat evaluasi terlalu optimis. Bila banyak baris berasal dari entitas yang sama, seperti satu pengguna dengan banyak transaksi, pembagian baris acak menaruh entitas yang sama di kedua sisi, sehingga model dapat mengingat entitas alih alih belajar pola."),
        CC(Y4, "Kode membuat tiga ratus pengguna dengan dua puluh baris masing masing. Label ditentukan terutama oleh efek pengguna yang tetap, dan id pengguna dipakai sebagai salah satu fitur. Dua pembagian dibandingkan: baris acak dan pembagian per pengguna. Model hutan acak dilatih pada masing masing, lalu akurasi uji dibandingkan.", "pembagian_grup.py"),
        tb("Membaca pembagian", "Pada pembagian baris acak, semua pengguna di data uji juga ada di data latih, dan akurasi sekitar nol koma enam sembilan. Pada pembagian per pengguna, tidak ada pengguna uji di data latih, dan akurasi turun ke sekitar nol koma lima nol, hampir sama dengan tebakan acak karena laju positif sekitar nol koma empat sembilan."),
        tb("Arti selisih itu", "Selisih sekitar sembilan belas poin bukan kemajuan model, tetapi kebocoran evaluasi. Nilai uji yang tinggi pada pembagian baris acak menyesatkan bila produksi akan melihat pengguna baru. Aturan sederhananya: pisahkan menurut unit yang akan berbeda saat model dipakai, seperti pengguna, perangkat, atau waktu."),
        tb("Hasil validasi harus bertindak", "Validasi yang hanya mencetak peringatan mudah diabaikan. Tentukan lebih dulu apa yang terjadi saat aturan gagal: batch dihentikan, batch dimuat dengan tanda, atau baris dikarantina. Aturan yang menyangkut kebenaran dasar, seperti satuan atau jumlah baris yang jauh melenceng, sebaiknya menghentikan pemuatan, karena data yang salah dan terlihat wajar lebih berbahaya daripada data yang terlambat."),
        tb("Menyimpan statistik sebagai artefak", "Statistik yang dipelajari dari data latih disimpan bersama versi model dan versi kode transformasi. Bila model dilatih ulang, statistik baru dihitung dan disimpan sebagai satu paket dengannya. Dengan cara ini tidak mungkin sebuah model dilayani dengan statistik dari model yang lain, kesalahan yang terdengar mustahil tetapi cukup sering terjadi di sistem yang berkembang."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, efek pengguna dibuat dominan agar kebocoran terlihat jelas, model hutan acak dengan id numerik hanyalah satu cara mengingat entitas, dan besar selisih pada data nyata bergantung pada seberapa kuat entitas membawa label."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: hanya memakai aturan tingkat baris; menganggap duplikat selesai setelah membuang baris identik; menghitung ulang statistik standarisasi pada data layanan; dan membagi baris acak pada data yang berkelompok."),
        tb("Ringkasan pelajaran", "Aturan baris dan aturan batch menangkap kegagalan berbeda. Duplikat ditangani dengan kunci, waktu, dan normalisasi. Statistik latih disimpan dan dipakai ulang. Pembagian mengikuti unit yang akan berbeda di produksi."),
        E("H2-05-2-ex1", "mudah", "Tulis fungsi `bagian_kosong(rows, kolom)` yang mengembalikan bagian kamus yang tidak memiliki `kolom` atau bernilai `None`, dibulatkan tiga desimal, dan `None` bila `rows` kosong.", ST("bagian_kosong", "rows, kolom"), PX("""
assert bagian_kosong([{"a": 1}, {"a": None}, {}], "a") == 0.667
assert bagian_kosong([], "a") is None
assert bagian_kosong([{"a": 0}], "a") == 0.0
assert bagian_kosong([{}, {}], "a") == 1.0
"""), "Nilai nol bukan kosong.", X(B1)),
        E("H2-05-2-ex2", "mudah", "Tulis fungsi `ambil_terbaru(rows, kunci, waktu)` yang mengembalikan satu kamus per nilai `kunci`, yaitu yang `waktu`-nya terbesar. Bila waktu sama, baris yang muncul lebih dulu dipertahankan. Hasil diurutkan menurut nilai `kunci`.", ST("ambil_terbaru", "rows, kunci, waktu"), PX("""
r = [{"k": 2, "w": 1, "v": "a"}, {"k": 1, "w": 1, "v": "b"}, {"k": 2, "w": 3, "v": "c"}, {"k": 2, "w": 3, "v": "d"}]
assert ambil_terbaru(r, "k", "w") == [{"k": 1, "w": 1, "v": "b"}, {"k": 2, "w": 3, "v": "c"}]
assert ambil_terbaru([], "k", "w") == []
assert ambil_terbaru([{"k": 1, "w": 5}], "k", "w") == [{"k": 1, "w": 5}]
"""), "Ganti simpanan hanya bila waktu baru lebih besar tegas.", X(B2)),
        E("H2-05-2-ex3", "sedang", "Tulis fungsi `terapkan_statistik(nilai, stat)` dengan `stat` berupa kamus berisi `rata` dan `sd`. Kembalikan daftar skor z `(v - rata) / sd` dibulatkan tiga desimal, dan nol untuk semua nilai bila `sd` nol.", ST("terapkan_statistik", "nilai, stat"), PX("""
assert terapkan_statistik([10, 20, 30], {"rata": 20, "sd": 10}) == [-1.0, 0.0, 1.0]
assert terapkan_statistik([5, 5], {"rata": 5, "sd": 0}) == [0.0, 0.0]
assert terapkan_statistik([], {"rata": 1, "sd": 1}) == []
assert terapkan_statistik([1], {"rata": 0, "sd": 3}) == [0.333]
"""), "Periksa simpangan nol lebih dulu.", X(B3)),
        E("H2-05-2-ex4", "menantang", "Tulis fungsi `pisah_grup(rows, kunci_grup, bagian_uji)` yang mengembalikan pasangan `(latih, uji)`. Urutkan nilai grup unik, ambil `int(jumlah_grup * bagian_uji)` grup terakhir sebagai grup uji, dan baris mengikuti grupnya. Tidak ada grup boleh muncul di kedua sisi.", ST("pisah_grup", "rows, kunci_grup, bagian_uji"), PX("""
R = [{"g": i // 2 + 1, "v": i} for i in range(8)]
latih, uji = pisah_grup(R, "g", 0.5)
assert [r["g"] for r in latih] == [1, 1, 2, 2]
assert [r["g"] for r in uji] == [3, 3, 4, 4]
assert len(pisah_grup(R, "g", 0)[1]) == 0
assert len(pisah_grup(R, "g", 1)[0]) == 0
assert pisah_grup([], "g", 0.5) == ([], [])
"""), "Kumpulkan grup uji dalam himpunan lalu pisahkan baris.", X(B4)),
    ],
    [
        M("Hanya memakai aturan tingkat baris pada validasi.", "Tambahkan aturan batch untuk jumlah baris, rata rata, dan bagian kosong."),
        M("Menganggap duplikat selesai setelah membuang baris identik.", "Ambil versi terbaru per kunci dan normalkan kunci untuk menangkap duplikat bertulisan berbeda."),
        M("Membagi baris acak pada data yang berkelompok.", "Pisahkan menurut unit yang akan berbeda di produksi, seperti pengguna atau waktu."),
    ],
    [
        Q("Mengapa batch dengan satuan salah lolos aturan tingkat baris?", ["Setiap nilai masih dalam rentang wajar sehingga tidak ada baris yang gagal", "Aturan baris rusak", "Jumlah baris berubah", "Data kosong"], 0, "Nol baris gagal, tetapi skor z menjadi sangat jauh dari wajar.", hint="Rentang."),
        Q("Aturan mana yang menangkap batch yang digandakan penuh?", ["Aturan jumlah baris tingkat batch", "Aturan rentang tingkat baris", "Aturan rata rata", "Tidak ada"], 0, "Rata rata batch sama, tetapi jumlah barisnya sekitar dua kali lipat.", hint="Jumlah."),
        Q("Mengapa membuang baris identik tidak cukup?", ["Masih ada id dengan versi bertentangan dan entitas sama dengan id berbeda", "Baris identik tidak pernah ada", "Menghapus data baru", "Terlalu lambat"], 0, "Dua ratus empat puluh tujuh id masih punya versi bertentangan.", hint="Versi."),
        Q("Mengapa statistik standarisasi dihitung dari data latih dan disimpan?", ["Menjaga arti fitur sama dan membuat pergeseran data layanan terlihat", "Menghemat memori", "Mempercepat prediksi", "Menghapus pencilan"], 0, "Dihitung ulang per batch, rata rata z selalu nol dan pergeseran tersembunyi.", hint="Arti fitur."),
        Q("Apa tanda bahwa selisih akurasi dua pembagian adalah kebocoran?", ["Pembagian acak menaruh pengguna yang sama di latih dan uji", "Data terlalu sedikit", "Model terlalu kecil", "Label salah"], 0, "Pada pembagian per pengguna akurasi turun ke sekitar tebakan acak.", hint="Pengguna yang sama."),
    ],
    [
        "Validasi dua tingkat: aturan baris menangkap baris rusak, aturan batch menangkap satuan salah dan penggandaan.",
        "Duplikat ditangani dengan kunci, waktu terbaru, dan kunci yang dinormalkan.",
        "Simpan statistik dari data latih dan pakai ulang saat melayani.",
        "Bagi data menurut unit yang berbeda di produksi agar evaluasi tidak bocor.",
    ],
    [],
)

l3 = lesson(
    "H2-05-3",
    "Orkestrasi, percobaan ulang, pengujian transformasi, dan pemantauan pipeline",
    35,
    [
        "Mengurutkan tugas pipeline dari ketergantungan dan menghitung jalur kritis",
        "Menghitung peluang sukses dan harga percobaan ulang pada muat tidak idempoten",
        "Menguji transformasi dengan sifat seperti idempotensi pada masukan acak",
        "Memantau jumlah baris harian dengan aturan yang memperhatikan hari dalam pekan"
    ],
    [
        tb("Pipeline adalah graf tugas", "Pipeline ML nyata terdiri atas banyak tugas yang saling bergantung: ambil data, bersihkan, gabungkan, hitung fitur, validasi, muat. Ketergantungan itu membentuk graf berarah tanpa siklus. Alat orkestrasi membaca graf ini untuk menentukan urutan, menjalankan tugas yang tidak saling bergantung bersamaan, dan menghentikan yang tidak boleh jalan bila prasyaratnya gagal."),
        CC(Z1, "Kode mendefinisikan sembilan tugas dengan ketergantungan dan durasi dalam menit, menghitung urutan eksekusi dengan metode Kahn, menghitung jalur kritis, menghitung tugas yang terlewat bila satu tugas gagal, dan memeriksa apa yang terjadi bila ada ketergantungan melingkar.", "graf_tugas.py"),
        tb("Membaca graf", "Urutan eksekusi dimulai dari dua tugas pengambilan, lalu pembersihan, fitur waktu, gabungan, fitur RFM, validasi, dan muat ke toko fitur. Bila dijalankan satu per satu, total durasinya empat puluh dua menit. Karena beberapa tugas dapat berjalan bersamaan, jalur kritis hanya tiga puluh satu menit: itulah batas terendah yang tidak bisa dikurangi tanpa mempercepat tugas pada jalur itu."),
        tb("Dampak kegagalan", "Bila pengambilan pelanggan gagal, lima tugas hilir ikut terlewat. Bila pembersihan pesanan gagal, juga lima. Bila validasi gagal, hanya satu tugas hilir yang terlewat, yaitu muat. Angka ini memberi gambaran tugas mana yang paling kritis dan layak dijaga dengan pemantauan serta percobaan ulang lebih ketat."),
        tb("Siklus", "Bila ada ketergantungan melingkar, tidak ada urutan yang valid, dan fungsi mengembalikan kosong. Pengorkestrasi yang baik menolak graf seperti itu sebelum menjalankan apa pun, karena siklus hanya bisa diselesaikan dengan mengubah desain, bukan dengan mencoba lagi."),
        tb("Percobaan ulang", "Tugas gagal karena hal sementara: jaringan putus, basis sibuk, mesin dimatikan. Percobaan ulang menaikkan peluang sukses, tetapi punya harga, terutama bila tugas tidak idempoten dan sempat menulis sebagian hasil sebelum gagal."),
        CC(Z2, "Kode mensimulasikan dua puluh ribu pekerjaan. Tiap percobaan menulis seratus baris lalu gagal dengan peluang p setelah menulis. Untuk tiga nilai p dan tiga batas ulang, kode menghitung bagian pekerjaan yang akhirnya sukses, rata rata percobaan, rata rata baris tertulis bila muat bersifat penambahan, dan bagian pekerjaan yang menulis lebih dari sekali.", "percobaan_ulang.py"),
        tb("Membaca peluang sukses", "Dengan peluang gagal dua puluh persen, tanpa ulang hanya sekitar delapan puluh persen pekerjaan sukses. Satu kali ulang menaikkannya menjadi sekitar sembilan puluh enam persen, dan tiga kali ulang menjadi sekitar sembilan puluh sembilan koma sembilan persen. Dengan peluang gagal setengah, tiga kali ulang baru memberi sekitar sembilan puluh empat persen."),
        tb("Membaca harga ulang", "Pada peluang gagal dua puluh persen dengan tiga kali ulang, rata rata baris tertulis pada muat penambahan adalah sekitar seratus dua puluh lima, dan sekitar dua puluh persen pekerjaan menulis lebih dari sekali. Pada peluang gagal setengah, rata rata mencapai sekitar seratus delapan puluh delapan. Muat idempoten selalu menghasilkan seratus baris."),
        tb("Kesimpulan tentang ulang", "Percobaan ulang tanpa idempotensi menukar kegagalan dengan duplikasi, dan duplikasi sering lebih sulit ditemukan. Karena itu urutannya: buat muat idempoten lebih dulu, baru nyalakan percobaan ulang otomatis. Batas ulang yang kecil, dengan jeda yang makin panjang, cukup untuk kegagalan sementara, dan kegagalan yang bertahan perlu perhatian manusia."),
        tb("Menguji transformasi", "Transformasi adalah kode, dan kode diuji. Selain contoh tetap, ada pengujian berbasis sifat: sifat yang harus berlaku untuk semua masukan, seperti idempotensi, tidak mengubah jumlah baris pada langkah pemetaan, atau tidak menghasilkan nilai kosong. Sifat diperiksa pada banyak masukan acak."),
        CC(Z3, "Kode membandingkan dua versi fungsi normalisasi nama kota, yang benar dan yang cacat karena hanya mengganti dua spasi berurutan satu kali. Lima ribu masukan acak dari huruf dan spasi dipakai untuk menguji idempotensi, sisa spasi ganda, dan keutuhan jumlah baris.", "uji_sifat.py"),
        tb("Membaca pengujian", "Versi yang benar lolos semua lima ribu masukan. Versi yang cacat gagal idempotensi pada seratus empat belas masukan, tepat sama dengan jumlah keluaran yang masih memuat spasi ganda. Keutuhan jumlah baris lolos pada kedua versi, jadi sifat itu saja tidak menangkap cacatnya. Contoh yang gagal memperlihatkan lintasan: empat spasi berturut turut menjadi dua, lalu pada pemanggilan kedua menjadi satu."),
        tb("Pelajaran dari sifat", "Contoh tetap yang ditulis manusia biasanya memakai satu atau dua spasi dan tidak menyentuh kasus ini. Masukan acak menemukannya dalam hitungan detik. Idempotensi juga berguna secara operasional: transformasi idempoten aman dijalankan ulang pada data yang sudah dibersihkan, sehingga pengulangan pipeline tidak merusak apa pun."),
        tb("Memantau jumlah baris", "Pemantauan paling murah dan sering paling berguna adalah jumlah baris per jalan. Penurunan mendadak biasanya menandakan sumber yang rusak atau filter yang salah. Namun jumlah baris punya pola mingguan, sehingga aturan yang membandingkan dengan hari kemarin atau pekan lalu secara umum akan memicu alarm palsu."),
        CC(Z4, "Kode membuat tiga puluh lima hari jumlah baris dengan sekitar sepuluh ribu pada hari kerja dan sekitar tujuh ribu pada akhir pekan. Pada hari kedua puluh empat jumlahnya dijatuhkan menjadi empat puluh persen. Dua aturan dibandingkan: median tujuh hari terakhir dan median hari yang sama dalam pekan pada pekan pekan sebelumnya, keduanya dengan ambang delapan puluh persen.", "pantau_baris.py"),
        tb("Membaca aturan", "Aturan median tujuh hari terakhir menandai sembilan hari, delapan di antaranya akhir pekan biasa dan hanya satu yang benar benar insiden pada hari kedua puluh empat. Aturan hari yang sama menandai tepat satu hari, yaitu hari kedua puluh empat. Jumlah barisnya turun menjadi sekitar tiga ribu tujuh ratus enam puluh sembilan."),
        tb("Mengapa ini penting", "Alarm palsu yang berulang membuat tim berhenti membaca alarm, sehingga insiden sungguhan lewat. Membandingkan hal yang sebanding, yaitu hari kerja dengan hari kerja, menghilangkan sumber alarm palsu terbesar. Untuk pola yang lebih rumit, seperti hari libur, baseline perlu memperhitungkannya atau mengecualikannya."),
        tb("Orkestrasi dan data", "Orkestrasi tidak hanya soal urutan tugas, tetapi juga soal data yang mengalir di antaranya. Tiap tugas sebaiknya membaca masukan dari lokasi yang dinamai dan menulis keluaran ke lokasi lain, sehingga satu tugas dapat dijalankan ulang tanpa mengulang semua tugas sebelumnya. Parameter seperti tanggal proses dilewatkan eksplisit, bukan dibaca dari jam sistem, agar isi ulang data lama menghasilkan hasil yang dapat diulang."),
        tb("Isi ulang", "Cepat atau lambat kamu perlu mengisi ulang data lama, misalnya setelah memperbaiki bug transformasi. Isi ulang yang sehat memakai tugas yang sama dengan jalan harian, hanya dengan tanggal yang berbeda, dan muat idempoten menimpa hasil lama. Bila isi ulang membutuhkan kode terpisah, ada dua definisi fitur yang bisa berbeda, dan kita kembali ke masalah skew pada pelajaran sebelumnya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, graf tugas hanya sembilan simpul dengan durasi yang dipilih, percobaan ulang diasumsikan gagal bebas satu sama lain padahal gangguan nyata sering berkelompok, dan jumlah baris dibuat dengan musim mingguan yang rapi."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menyalakan percobaan ulang otomatis pada muat yang tidak idempoten; menguji transformasi hanya dengan beberapa contoh tetap; memantau jumlah baris tanpa memperhatikan hari dalam pekan; dan membiarkan graf tugas memiliki siklus tersembunyi."),
        tb("Ringkasan pelajaran", "Graf tugas menentukan urutan, jalur kritis, dan dampak kegagalan. Percobaan ulang butuh muat idempoten. Pengujian berbasis sifat menangkap cacat yang lolos dari contoh tetap. Pemantauan jumlah baris harus membandingkan hari yang sebanding."),
        E("H2-05-3-ex1", "mudah", "Tulis fungsi `peluang_sukses(p_gagal, n_ulang)` yang mengembalikan peluang sukses setelah paling banyak `n_ulang` ulang, yaitu satu dikurangi `p_gagal` pangkat `n_ulang + 1`, dibulatkan empat desimal.", ST("peluang_sukses", "p_gagal, n_ulang"), PX("""
assert peluang_sukses(0.5, 0) == 0.5
assert peluang_sukses(0.5, 2) == 0.875
assert peluang_sukses(0, 3) == 1.0
assert peluang_sukses(1, 5) == 0.0
assert peluang_sukses(0.1, 1) == 0.99
"""), "Percobaan pertama dihitung sebagai satu dari ulang tambah satu.", X(C2)),
        E("H2-05-3-ex2", "mudah", "Tulis fungsi `lolos_uji_idempoten(fungsi, data)` yang mengembalikan `True` bila menerapkan `fungsi` dua kali pada `data` menghasilkan hasil yang sama dengan sekali.", ST("lolos_uji_idempoten", "fungsi, data"), PX("""
assert lolos_uji_idempoten(sorted, [3, 1, 2]) is True
assert lolos_uji_idempoten(lambda d: [x + 1 for x in d], [1, 2]) is False
assert lolos_uji_idempoten(lambda d: sorted(set(d)), [1, 1, 2]) is True
assert lolos_uji_idempoten(lambda d: d, []) is True
"""), "Bandingkan fungsi(fungsi(data)) dengan fungsi(data).", X(C3)),
        E("H2-05-3-ex3", "sedang", "Tulis fungsi `urutan_tugas(dep)` untuk kamus nama tugas ke daftar prasyarat. Kembalikan daftar urutan eksekusi dengan metode Kahn, memilih tugas siap menurut urutan abjad, atau `None` bila ada siklus.", ST("urutan_tugas", "dep"), PX("""
d = {"a": [], "b": ["a"], "c": ["a"], "d": ["b", "c"]}
assert urutan_tugas(d) == ["a", "b", "c", "d"]
assert urutan_tugas({"a": ["b"], "b": ["a"]}) is None
assert urutan_tugas({}) == []
assert urutan_tugas({"x": []}) == ["x"]
"""), "Hitung derajat masuk, ambil yang nol, lalu kurangi derajat anak anaknya.", X(C1)),
        E("H2-05-3-ex4", "menantang", "Tulis fungsi `tanda_hari(hitungan, jendela, rasio_min)` yang mengembalikan daftar indeks `i` dari `jendela` sampai akhir tempat `hitungan[i]` lebih kecil dari `rasio_min` kali median `jendela` nilai sebelumnya. Impor `statistics` di dalam fungsi.", ST("tanda_hari", "hitungan, jendela, rasio_min"), PX("""
assert tanda_hari([100, 100, 100, 100, 50, 100], 3, 0.8) == [4]
assert tanda_hari([1, 2], 3, 0.8) == []
assert tanda_hari([100] * 8, 3, 0.8) == []
assert tanda_hari([0, 0, 0, 0], 3, 0.8) == []
"""), "Pakai potongan hitungan[i - jendela:i] untuk median.", X(C4)),
    ],
    [
        M("Menyalakan percobaan ulang otomatis pada muat yang tidak idempoten.", "Buat muat idempoten lebih dulu, baru atur percobaan ulang dengan batas kecil dan jeda yang membesar."),
        M("Menguji transformasi hanya dengan beberapa contoh tetap.", "Tambahkan pengujian berbasis sifat pada masukan acak, seperti idempotensi."),
        M("Memantau jumlah baris dengan perbandingan yang mengabaikan hari dalam pekan.", "Bandingkan dengan median hari yang sama pada pekan pekan sebelumnya."),
    ],
    [
        Q("Apa yang dihitung oleh jalur kritis?", ["Durasi minimum pipeline bila tugas yang bebas berjalan bersamaan", "Jumlah semua durasi", "Tugas yang paling lama gagal", "Jumlah tugas"], 0, "Pada contoh jalur kritis tiga puluh satu menit dibanding empat puluh dua menit berurutan.", hint="Paling lama berurutan."),
        Q("Mengapa percobaan ulang pada muat penambahan bisa merusak data?", ["Muat yang gagal setelah menulis akan menulis lagi dan menggandakan baris", "Percobaan ulang menghapus data", "Muat jadi lambat", "Basis menolak"], 0, "Pada peluang gagal dua puluh persen sekitar dua puluh persen pekerjaan menulis lebih dari sekali.", hint="Gagal setelah menulis."),
        Q("Apa yang ditunjukkan hasil pengujian sifat pada fungsi cacat?", ["Seratus empat belas masukan melanggar idempotensi walau jumlah baris tetap utuh", "Fungsi benar", "Semua masukan gagal", "Jumlah baris berubah"], 0, "Satu sifat saja tidak cukup, idempotensi menemukan cacat itu.", hint="Idempotensi."),
        Q("Mengapa aturan median tujuh hari terakhir menghasilkan alarm palsu?", ["Akhir pekan memang lebih rendah dari median yang dibentuk hari kerja", "Datanya rusak", "Ambangnya terlalu tinggi", "Ada siklus"], 0, "Delapan dari sembilan tanda adalah akhir pekan biasa.", hint="Pola mingguan."),
        Q("Apa yang dilakukan pengorkestrasi yang baik terhadap graf bersiklus?", ["Menolaknya sebelum menjalankan apa pun", "Menjalankan sebagian", "Mengulang sampai berhasil", "Mengabaikan siklus"], 0, "Siklus tidak punya urutan valid dan hanya bisa diperbaiki lewat desain.", hint="Tidak ada urutan."),
    ],
    [
        "Graf tugas menentukan urutan eksekusi, jalur kritis, dan tugas hilir yang terlewat bila ada yang gagal.",
        "Percobaan ulang aman hanya bila muat idempoten.",
        "Pengujian berbasis sifat menemukan cacat seperti ketidakidempotenan pada masukan acak.",
        "Bandingkan jumlah baris dengan hari yang sebanding agar alarm palsu berkurang.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 2"}]
write_module("H2", 5, "ETL untuk ML", 105, [
    "Membangun transformasi yang diaudit, muat idempoten, dan muat inkremental",
    "Menerapkan validasi dua tingkat, penghapusan duplikat, statistik tersimpan, dan pembagian per grup",
    "Mengorkestrasi tugas, mengatur percobaan ulang, menguji transformasi dengan sifat, dan memantau jumlah baris"
], [l1, l2, l3], video, REF)
