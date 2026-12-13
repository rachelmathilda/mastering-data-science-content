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

X1 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(1)\nn, k = 100000, 20\nm = np.empty((n, k), dtype=np.int32)\nm[:, 0] = np.arange(n)\nm[:, 1] = r.integers(0, 5, n)\nm[:, 2] = r.integers(0, 3, n)\nfor j in range(3, k):\n    m[:, j] = r.integers(0, 1000, n)\nbaris = m.tobytes()\nkolom = np.ascontiguousarray(m.T).tobytes()\nprint("tabel", n, "baris,", k, "kolom bilangan bulat empat byte, ukuran mentah", len(baris), "byte")\nprint("kolom dibaca | byte dibaca tata baris | byte dibaca tata kolom")\nfor dipakai in [1, 3, 10, 20]:\n    print(dipakai, len(baris), len(kolom) * dipakai // k)\nzb = len(zlib.compress(baris, 6))\nzk = len(zlib.compress(kolom, 6))\nprint("ukuran terkompresi tata baris", zb, "tata kolom", zk, "rasio", round(zb / zk, 3))\nprint("ukuran terkompresi hanya kolom kota", len(zlib.compress(np.ascontiguousarray(m[:, 1]).tobytes(), 6)))\nprint("jumlah sama setelah dibaca ulang", int(np.frombuffer(kolom, dtype=np.int32).reshape(k, n)[3].sum()) == int(m[:, 3].sum()))\n'
X2 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(2)\nn = 100000\nkota = r.integers(0, 5, n).astype(np.int32)\nurut = np.sort(kota)\ndef rle(a):\n    ganti = np.flatnonzero(np.diff(a)) + 1\n    return len(ganti) + 1\nprint("kolom kota lima nilai berbeda,", n, "baris")\nprint("mentah", kota.nbytes, "byte")\nprint("zlib mentah", len(zlib.compress(kota.tobytes(), 6)))\nprint("zlib setelah diurutkan", len(zlib.compress(urut.tobytes(), 6)))\nprint("kode satu byte (kamus)", n, "byte, zlib", len(zlib.compress(kota.astype(np.uint8).tobytes(), 6)))\nprint("run length setelah diurutkan: jumlah run", rle(urut), "ukuran", rle(urut) * 8, "byte")\nprint("run length tanpa diurutkan: jumlah run", rle(kota), "ukuran", rle(kota) * 8, "byte")\n'
X3 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nhari = 365\nper_hari = 1000\nbuka = 5.0\nper_baris = 0.001\ndef biaya(file, baris):\n    return file * buka + baris * per_baris\nprint("sebanyak", hari * per_hari, "baris, kueri membaca tujuh hari terakhir; buka berkas lima milidetik, nol koma nol nol satu milidetik per baris")\nprint("tata letak | berkas dibuka | baris dibaca | perkiraan milidetik")\ntotal = hari * per_hari\nrows = [\n    ("satu berkas besar", 1, total),\n    ("partisi per hari", 7, 7 * per_hari),\n    ("partisi per jam", 7 * 24, 7 * per_hari),\n    ("partisi per pengguna sepuluh ribu", 10000, total),\n]\nfor nama, f, b in rows:\n    print(nama, f, b, round(biaya(f, b), 1))\nprint("berkas per partisi harian", per_hari, "baris; per jam", round(per_hari / 24, 1), "baris; per pengguna", round(total / 10000, 1), "baris")\n'
X4 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(4)\nn = 200000\nblok = 1000\na = r.integers(0, 10 ** 6, n)\nacak = a.reshape(-1, blok)\nurut = np.sort(a).reshape(-1, blok)\nmn1, mx1 = acak.min(axis=1), acak.max(axis=1)\nmn2, mx2 = urut.min(axis=1), urut.max(axis=1)\nprint("dua ratus ribu nilai,", n // blok, "blok seribu baris, kueri rentang sepanjang sepuluh ribu dari satu juta")\ndibaca1, dibaca2, hasil1, hasil2 = [], [], [], []\nfor _ in range(20):\n    lo = int(r.integers(0, 10 ** 6 - 10000))\n    hi = lo + 10000\n    p1 = (mn1 <= hi) & (mx1 >= lo)\n    p2 = (mn2 <= hi) & (mx2 >= lo)\n    dibaca1.append(int(p1.sum()))\n    dibaca2.append(int(p2.sum()))\n    hasil1.append(int(((a >= lo) & (a < hi)).sum()))\n    hasil2.append(int(((urut[p2] >= lo) & (urut[p2] < hi)).sum()))\nprint("rata rata blok dibaca tanpa urut", round(float(np.mean(dibaca1)), 1), "dengan urut", round(float(np.mean(dibaca2)), 1))\nprint("hasil sama pada kedua tata letak", hasil1 == hasil2)\nprint("rata rata baris hasil per kueri", round(float(np.mean(hasil1)), 1))\n'
Y1 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(5)\nn_key = 10000\nn_req = 200000\nrank = np.arange(1, n_key + 1)\np = 1 / rank\np = p / p.sum()\nzipf = r.choice(n_key, n_req, p=p)\nseragam = r.integers(0, n_key, n_req)\ndef lru(akses, ukuran):\n    c = collections.OrderedDict()\n    hit = 0\n    for k in akses:\n        k = int(k)\n        if k in c:\n            hit += 1\n            c.move_to_end(k)\n        else:\n            c[k] = 1\n            if len(c) > ukuran:\n                c.popitem(last=False)\n    return hit / len(akses)\nprint("sepuluh ribu kunci, dua ratus ribu permintaan, latensi hit satu ms dan miss lima puluh ms")\nprint("ukuran cache | hit seragam | hit zipf | latensi rata rata zipf ms")\nfor frac in [0.01, 0.05, 0.1, 0.2]:\n    u = int(n_key * frac)\n    hs = lru(seragam, u)\n    hz = lru(zipf, u)\n    print(frac, round(hs, 3), round(hz, 3), round(hz * 1 + (1 - hz) * 50, 2))\n'
Y2 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nbulan = 36\ngb = 100\nharga = {"panas": 0.20, "hangat": 0.08, "dingin": 0.02}\nbaca = {"panas": 0.0, "hangat": 0.5, "dingin": 5.0}\ndef tier_umur(a):\n    if a <= 1:\n        return "panas"\n    if a <= 6:\n        return "hangat"\n    return "dingin"\ndef pembacaan(a):\n    return 500 / (a + 1) ** 2\nprint("tiga puluh enam partisi bulanan seratus GB, harga fiktif per GB per bulan panas 0,20 hangat 0,08 dingin 0,02")\nsemua_panas = bulan * gb * harga["panas"]\nbertingkat = sum(gb * harga[tier_umur(a)] for a in range(bulan))\nsemua_dingin = bulan * gb * harga["dingin"]\nprint("simpan: semua panas", round(semua_panas, 1), "bertingkat", round(bertingkat, 1), "semua dingin", round(semua_dingin, 1))\ntot = sum(pembacaan(a) for a in range(bulan))\ndingin_baca = sum(pembacaan(a) * baca["dingin"] for a in range(bulan))\ntier_baca = sum(pembacaan(a) * baca[tier_umur(a)] for a in range(bulan))\nprint("pembacaan per bulan total", round(tot, 1), "bagian pada dua bulan terbaru", round((pembacaan(0) + pembacaan(1)) / tot, 3))\nprint("biaya baca: bertingkat", round(tier_baca, 1), "semua dingin", round(dingin_baca, 1))\nprint("total bulanan: bertingkat", round(bertingkat + tier_baca, 1), "semua panas", round(semua_panas, 1), "semua dingin", round(semua_dingin + dingin_baca, 1))\n'
Y3 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(6)\nn = 20000\nchunk = 500\nn_chunk = n // chunk\ndata = [{"id": i, "nilai": int(r.integers(0, 1000))} for i in range(n)]\ndef hash_chunk(rows):\n    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()[:12]\ndef versi(d):\n    hs = [hash_chunk(d[i:i + chunk]) for i in range(0, n, chunk)]\n    return hs, hashlib.sha256("".join(hs).encode()).hexdigest()[:12]\ndef simpan(pola):\n    d = [dict(x) for x in data]\n    toko = set()\n    ids = []\n    hs, vid = versi(d)\n    toko.update(hs)\n    ids.append(vid)\n    for v in range(9):\n        if pola == "tersebar":\n            pilih = r.choice(n, 200, replace=False)\n        else:\n            pilih = r.choice(np.arange(n - 1000, n), 200, replace=False)\n        for i in pilih:\n            d[int(i)]["nilai"] += 1\n        hs, vid = versi(d)\n        toko.update(hs)\n        ids.append(vid)\n    return len(toko), ids\nprint("dua puluh ribu baris, empat puluh potongan, sepuluh versi, tiap versi mengubah satu persen baris")\nprint("salinan penuh", 10 * n_chunk, "potongan")\nfor pola in ["tersebar", "terkumpul"]:\n    s, ids = simpan(pola)\n    print(pola, "potongan unik", s, "id versi unik", len(set(ids)))\nh1, i1 = versi(data)\nh2, i2 = versi([dict(x) for x in data])\nprint("id versi sama untuk isi sama", i1 == i2)\n'
Y4 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(7)\nn_ent = 20000\nhari = 30\nrata_update = 8.0\ntanya = hari * 24 - 24 + r.uniform(0, 24, n_ent)\numur = np.empty(n_ent)\nfor i in range(n_ent):\n    t = 0.0\n    last = 0.0\n    while True:\n        t += r.exponential(rata_update)\n        if t > tanya[i]:\n            break\n        last = t\n    umur[i] = tanya[i] - last\nprint("dua puluh ribu entitas, pembaruan tiap delapan jam rata rata, umur nilai saat ditanya")\nprint("TTL jam | bagian kadaluarsa | umur rata rata nilai yang dilayani jam")\nfor ttl in [1, 6, 24, 72]:\n    kad = umur > ttl\n    print(ttl, round(float(kad.mean()), 3), round(float(umur[~kad].mean()), 2))\nprint("teori bagian kadaluarsa untuk exp: ttl 6", round(math.exp(-6 / 8), 3), "ttl 24", round(math.exp(-24 / 8), 3))\n'
Z1 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(8)\nruang = 10 ** 6\nn = 5000\nnomor = r.choice(ruang, n, replace=False)\nrahasia = "garam-rahasia-9f3"\ndef polos(v):\n    return hashlib.sha256(str(int(v)).encode()).hexdigest()\ndef bergaram(v, g):\n    return hashlib.sha256((g + str(int(v))).encode()).hexdigest()\nkolom_polos = [polos(v) for v in nomor]\nkolom_garam = [bergaram(v, rahasia) for v in nomor]\ntabel_polos = {polos(v): v for v in range(ruang)}\npulih_polos = sum(1 for h in kolom_polos if h in tabel_polos)\npulih_garam = sum(1 for h in kolom_garam if h in tabel_polos)\ntabel_bocor = {bergaram(v, rahasia): v for v in range(ruang)}\npulih_bocor = sum(1 for h in kolom_garam if h in tabel_bocor)\nprint("lima ribu nomor dari ruang satu juta, penyerang menghitung hash semua satu juta kemungkinan")\nprint("hash polos terpulihkan", pulih_polos, "dari", n)\nprint("hash dengan garam rahasia terpulihkan oleh penyerang tanpa garam", pulih_garam, "dari", n)\nprint("hash dengan garam bila garam bocor", pulih_bocor, "dari", n)\nprint("kolom sama untuk nomor sama", polos(nomor[0]) == polos(nomor[0]), "panjang", len(kolom_garam[0]))\n'
Z2 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(9)\nn = 20000\numur = r.integers(18, 81, n)\npos = r.choice(np.arange(10000, 10200) * 5, n)\njk = r.integers(0, 2, n)\ndef ringkas(lebar_umur, digit_pos):\n    kunci = {}\n    for u, p, g in zip(umur, pos, jk):\n        k = (int(u) // lebar_umur, str(int(p))[:digit_pos], int(g))\n        kunci[k] = kunci.get(k, 0) + 1\n    ukuran = np.array(list(kunci.values()))\n    kecil = sum(v for v in ukuran if v < 5)\n    return len(kunci), int(ukuran.min()), kecil / n\nprint("dua puluh ribu rekaman, atribut umur, kode pos lima digit, jenis kelamin; k sama dengan lima")\nprint("lebar umur | digit kode pos | jumlah grup | grup terkecil | bagian rekaman di grup kurang dari lima")\nfor lu, dp in [(1, 5), (5, 5), (10, 4), (10, 3), (20, 3), (20, 2)]:\n    g, mn, f = ringkas(lu, dp)\n    print(lu, dp, g, mn, round(f, 3))\n'
Z3 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(10)\nkolom = ["kol" + str(i) for i in range(20)]\nperan = {\n    "analis": kolom,\n    "ilmuwan_data": kolom,\n    "insinyur": kolom[:12],\n    "dasbor": kolom[:8],\n    "audit": kolom[:20],\n    "layanan_prediksi": kolom[:10],\n}\ndipakai_nyata = {\n    "analis": kolom[:6],\n    "ilmuwan_data": kolom[:14],\n    "insinyur": kolom[:9],\n    "dasbor": kolom[:5],\n    "audit": kolom[:3],\n    "layanan_prediksi": kolom[:7],\n}\nlog = []\nfor _ in range(5000):\n    p = list(peran)[int(r.integers(0, len(peran)))]\n    c = dipakai_nyata[p][int(r.integers(0, len(dipakai_nyata[p])))]\n    log.append((p, c))\ndipakai = {}\nfor p, c in log:\n    dipakai.setdefault(p, set()).add(c)\nprint("lima ribu permintaan terlog, enam peran, dua puluh kolom")\nprint("peran | diberikan | dipakai | tak terpakai")\ntg = tt = 0\nfor p in peran:\n    g = len(peran[p])\n    u = len(dipakai.get(p, set()))\n    tg += g\n    tt += g - u\n    print(p, g, u, g - u)\nprint("total diberikan", tg, "tak terpakai", tt, "bagian", round(tt / tg, 3))\n'
Z4 = '\nimport math\nimport json\nimport hashlib\nimport zlib\nimport collections\nimport numpy as np\n\nr = np.random.default_rng(11)\nn_user = 1000\ntoko = ["mentah", "bersih", "fitur_offline", "fitur_online", "cache", "snapshot_latih"]\nada = {t: set() for t in toko}\nfor u in range(n_user):\n    ada["mentah"].add(u)\n    ada["bersih"].add(u)\n    ada["fitur_offline"].add(u)\n    if r.random() < 0.5:\n        ada["fitur_online"].add(u)\n    if r.random() < 0.1:\n        ada["cache"].add(u)\n    if r.random() < 0.6:\n        ada["snapshot_latih"].add(u)\nhapus = set(int(x) for x in r.choice(n_user, 100, replace=False))\ndef sisa(dibersihkan):\n    out = {}\n    for t in toko:\n        out[t] = len(ada[t] & hapus) if t not in dibersihkan else 0\n    return out\nprint("seribu pengguna, seratus permintaan hapus")\nprint("salinan per toko untuk pengguna yang diminta hapus", {t: len(ada[t] & hapus) for t in toko})\na = sisa({"mentah"})\nprint("hapus hanya di mentah, sisa", a, "total", sum(a.values()))\nb = sisa({"mentah", "bersih", "fitur_offline", "fitur_online", "cache"})\nprint("hapus di semua toko yang dapat diubah, sisa", b, "total", sum(b.values()))\n'

A1 = """
def byte_dibaca(n_baris, n_kolom, kolom_dipakai, lebar, tata):
    if tata == "baris":
        return n_baris * n_kolom * lebar
    if tata == "kolom":
        return n_baris * kolom_dipakai * lebar
    return None
"""
A2 = """
def partisi_dibaca(awal, akhir, partisi):
    return sum(1 for p in partisi if awal <= p <= akhir)
"""
A3 = """
def rle(nilai):
    hasil = []
    for v in nilai:
        if hasil and hasil[-1][0] == v:
            hasil[-1] = (v, hasil[-1][1] + 1)
        else:
            hasil.append((v, 1))
    return hasil
"""
A4 = """
def blok_dibaca(blok, lo, hi):
    return sum(1 for mn, mx in blok if mn <= hi and mx >= lo)
"""
B1 = """
def tingkat_hit(akses, ukuran):
    from collections import OrderedDict
    if not akses:
        return None
    if ukuran <= 0:
        return 0.0
    c = OrderedDict()
    hit = 0
    for k in akses:
        if k in c:
            hit += 1
            c.move_to_end(k)
        else:
            c[k] = 1
            if len(c) > ukuran:
                c.popitem(last=False)
    return round(hit / len(akses), 3)
"""
B2 = """
def biaya_tier(gb, harga):
    return round(sum(gb[t] * harga[t] for t in gb), 4)
"""
B3 = """
def hash_konten(rows):
    import json
    import hashlib
    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()[:12]
"""
B4 = """
def persen_kadaluarsa(umur, ttl):
    if not umur:
        return None
    return round(sum(1 for u in umur if u > ttl) / len(umur), 3)
"""
C1 = """
def samarkan(nilai, garam):
    import hashlib
    return hashlib.sha256((garam + str(nilai)).encode()).hexdigest()[:12]
"""
C2 = """
def ukuran_grup_min(rows, kolom):
    if not rows:
        return 0
    hitung = {}
    for r in rows:
        k = tuple(r[c] for c in kolom)
        hitung[k] = hitung.get(k, 0) + 1
    return min(hitung.values())
"""
C3 = """
def izin_tak_terpakai(diberikan, dipakai):
    return sorted(set(diberikan) - set(dipakai))
"""
C4 = """
def sisa_salinan(lokasi, user, dibersihkan):
    return sum(1 for t, u in lokasi.items() if user in u and t not in dibersihkan)
"""

l1 = lesson(
    "H2-06-1",
    "Tata letak data: baris lawan kolom, kompresi, partisi, dan pelewatan blok",
    35,
    [
        "Menghitung byte yang dibaca pada tata letak baris dan tata letak kolom",
        "Mengukur pengaruh pengurutan dan pengodean terhadap ukuran kolom",
        "Membandingkan biaya partisi per hari, per jam, dan per pengguna",
        "Menunjukkan bagaimana pengurutan membuat pelewatan blok efektif"
    ],
    [
        tb("Mengapa tata letak penting", "Data yang sama dapat disimpan dengan tata letak berbeda di disk, dan perbedaannya menentukan berapa byte harus dibaca untuk menjawab sebuah pertanyaan. Untuk ML, pertanyaan khasnya membaca banyak baris tetapi sedikit kolom, misalnya merata ratakan satu fitur untuk jutaan pengguna. Pelajaran ini mengukur apa yang berubah ketika tata letaknya diubah."),
        CC(X1, "Kode membuat tabel seratus ribu baris dengan dua puluh kolom bilangan bulat, lalu menyimpannya sebagai deretan byte dua cara: per baris dan per kolom. Kode menghitung byte yang harus dibaca untuk kueri yang memakai satu, tiga, sepuluh, dan semua kolom, serta membandingkan ukuran setelah kompresi zlib.", "baris_atau_kolom.py"),
        tb("Membaca byte dibaca", "Ukuran mentah tabel delapan juta byte. Pada tata letak baris, kueri harus membaca delapan juta byte tidak peduli berapa kolom yang dipakai. Pada tata letak kolom, kueri satu kolom membaca empat ratus ribu byte, kueri tiga kolom satu koma dua juta, dan kueri sepuluh kolom empat juta. Kueri yang memakai semua kolom membaca sama banyak pada keduanya."),
        tb("Membaca kompresi", "Setelah kompresi, tata letak baris berukuran sekitar tiga koma dua juta byte dan tata letak kolom sekitar tiga koma satu juta, selisih hanya sekitar empat persen. Alasannya, tujuh belas dari dua puluh kolom di contoh ini berisi angka acak yang hampir tidak bisa dimampatkan. Kolom kota saja, yang hanya memiliki lima nilai, menyusut dari empat ratus ribu menjadi sekitar empat puluh tujuh ribu byte."),
        tb("Pelajaran dari kompresi", "Keuntungan kolom sebagian besar datang dari membaca lebih sedikit, bukan dari kompresi, pada data yang kolomnya acak. Keuntungan kompresi besar hanya pada kolom yang bernilai berulang atau terurut. Karena itu, jangan mengharapkan perbaikan ukuran yang sama pada semua tabel, dan ukur pada data milikmu."),
        tb("Pengodean kolom", "Kolom dengan sedikit nilai berbeda dapat disimpan jauh lebih kecil dengan pengodean. Pengodean kamus mengganti nilai dengan kode pendek. Pengodean run length menyimpan pasangan nilai dan panjang deretan berurutan. Hasil pengodean run length sangat bergantung pada urutan baris."),
        CC(X2, "Kode membuat kolom kota dengan lima nilai berbeda pada seratus ribu baris, lalu membandingkan ukuran mentah, hasil zlib, hasil zlib setelah diurutkan, kode satu byte, dan jumlah run pada urutan asli dan urutan terurut.", "pengodean_kolom.py"),
        tb("Membaca ukuran", "Kolom mentah empat ratus ribu byte, dan zlib mengecilkannya menjadi sekitar empat puluh tujuh ribu. Setelah diurutkan, zlib menghasilkan hanya empat ratus dua puluh satu byte. Kode satu byte memberi seratus ribu byte, atau sekitar tiga puluh empat ribu setelah zlib. Pada urutan terurut, hanya ada lima run, sekitar empat puluh byte."),
        tb("Run length bisa merugikan", "Tanpa diurutkan, kolom yang sama punya hampir delapan puluh ribu run, dan menyimpan pasangan nilai dan panjang memakan sekitar enam ratus empat puluh ribu byte, lebih besar dari kolom mentah. Pengodean yang tepat bergantung pada sebaran data: run length hebat untuk kolom terurut dan buruk untuk kolom yang nilainya berganti terus."),
        tb("Partisi", "Partisi membagi data ke banyak berkas menurut nilai sebuah kolom, misalnya tanggal. Kueri yang menyaring pada kolom itu hanya membuka partisi yang relevan. Namun partisi terlalu halus menghasilkan banyak berkas kecil, dan setiap berkas punya biaya pembukaan."),
        CC(X3, "Kode memakai model biaya sederhana: lima milidetik untuk membuka satu berkas dan nol koma nol nol satu milidetik per baris dibaca. Data berisi tiga ratus enam puluh lima hari dengan seribu baris per hari. Kueri membaca tujuh hari terakhir, dan empat tata letak dibandingkan.", "biaya_partisi.py"),
        tb("Membaca biaya partisi", "Satu berkas besar harus membaca seluruh tiga ratus enam puluh lima ribu baris, sekitar tiga ratus tujuh puluh milidetik. Partisi per hari membuka tujuh berkas dan membaca tujuh ribu baris, sekitar empat puluh dua milidetik. Partisi per jam membaca baris yang sama tetapi membuka seratus enam puluh delapan berkas, sekitar delapan ratus empat puluh tujuh milidetik. Partisi per pengguna, sepuluh ribu berkas berisi sekitar tiga puluh enam baris, harus membuka semua berkas dan memakan sekitar lima puluh ribu milidetik."),
        tb("Memilih granularitas", "Partisi harus selaras dengan cara data disaring dan cukup besar agar biaya buka berkas tidak mendominasi. Partisi per hari menang pada contoh ini, sedangkan partisi per jam dan per pengguna sama sama lebih lambat, dengan alasan berbeda. Aturan praktis yang sering dipakai adalah menjaga berkas cukup besar, dan model biaya seperti ini membantu menyatakannya dengan angka."),
        tb("Pelewatan blok", "Cara lain menghindari pembacaan adalah menyimpan nilai minimum dan maksimum untuk tiap blok baris. Kueri rentang dapat melewati blok yang rentangnya tidak beririsan dengan kueri. Efektivitasnya bergantung pada apakah nilai yang berdekatan berada di blok yang sama."),
        CC(X4, "Kode membuat dua ratus ribu nilai acak, membaginya menjadi dua ratus blok seribu baris, lalu menjalankan dua puluh kueri rentang yang memilih sekitar satu persen nilai. Kode menghitung blok yang harus dibaca bila data tidak diurutkan dan bila diurutkan.", "pelewatan_blok.py"),
        tb("Membaca pelewatan", "Tanpa diurutkan, setiap kueri harus membaca semua dua ratus blok, karena tiap blok berisi nilai dari seluruh rentang. Setelah diurutkan, rata rata hanya tiga blok yang dibaca. Hasil kueri sama pada kedua tata letak, rata rata sekitar dua ribu baris per kueri."),
        tb("Mengurutkan untuk kueri", "Mengurutkan data menurut kolom yang paling sering disaring adalah salah satu cara termurah mempercepat kueri. Harganya adalah pengurutan saat menulis dan hanya satu kolom yang bisa menjadi urutan utama. Untuk pelatihan ML, data sering diurutkan menurut waktu karena kueri membaca jendela waktu."),
        tb("Kolom apa yang dibaca model", "Pelatihan model biasanya membaca puluhan kolom fitur dari ratusan yang tersedia, dan tiap eksperimen memilih himpunan yang berbeda. Penyimpanan kolom membuat eksperimen itu murah karena kolom yang tidak dipakai tidak pernah dibaca. Sebaliknya, layanan prediksi yang mengambil semua fitur satu pengguna lebih cocok dengan tata letak baris, karena semua nilai satu entitas berada berdekatan. Dua beban ini sering dilayani oleh dua penyimpanan berbeda."),
        tb("Mengukur sebelum memilih", "Tata letak terbaik bergantung pada kueri nyata. Catat kolom yang dipakai, filter yang paling sering muncul, dan ukuran hasil. Dengan catatan itu, model biaya sederhana seperti pada contoh sudah cukup untuk membandingkan pilihan sebelum memindahkan data. Mengubah tata letak data besar mahal, jadi menghitungnya di muka lebih murah daripada mengoreksinya kemudian."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, ukuran byte dihitung dari deretan bilangan bulat dan bukan dari format berkas nyata, biaya partisi memakai model dengan parameter yang dipilih, dan kompresi zlib hanyalah satu algoritma dari banyak pilihan."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: mengharapkan kompresi kolom menyusutkan data acak; memakai run length pada kolom yang tidak diurutkan; membuat partisi terlalu halus sehingga berkas kecil membengkak; dan menyaring pada kolom yang tidak menjadi dasar partisi atau urutan."),
        tb("Ringkasan pelajaran", "Tata letak kolom membaca byte sebanding dengan kolom yang dipakai. Pengodean dan pengurutan menentukan ukuran kolom. Partisi harus selaras dengan penyaringan dan tidak terlalu halus. Pengurutan membuat pelewatan blok efektif."),
        E("H2-06-1-ex1", "mudah", "Tulis fungsi `byte_dibaca(n_baris, n_kolom, kolom_dipakai, lebar, tata)` yang mengembalikan `n_baris * n_kolom * lebar` untuk `\"baris\"`, `n_baris * kolom_dipakai * lebar` untuk `\"kolom\"`, dan `None` untuk tata letak lain.", ST("byte_dibaca", "n_baris, n_kolom, kolom_dipakai, lebar, tata"), PX("""
assert byte_dibaca(1000, 20, 1, 4, "baris") == 80000
assert byte_dibaca(1000, 20, 1, 4, "kolom") == 4000
assert byte_dibaca(1000, 20, 20, 4, "kolom") == 80000
assert byte_dibaca(1, 1, 1, 1, "lain") is None
"""), "Periksa nama tata letak satu per satu.", X(A1)),
        E("H2-06-1-ex2", "mudah", "Tulis fungsi `partisi_dibaca(awal, akhir, partisi)` yang menghitung berapa nilai pada daftar `partisi` berada di antara `awal` dan `akhir`, keduanya termasuk.", ST("partisi_dibaca", "awal, akhir, partisi"), PX("""
assert partisi_dibaca(3, 5, [1, 2, 3, 4, 5, 6]) == 3
assert partisi_dibaca(3, 5, []) == 0
assert partisi_dibaca(7, 9, [1, 2]) == 0
assert partisi_dibaca(4, 4, [4]) == 1
"""), "Hitung yang memenuhi awal <= p <= akhir.", X(A2)),
        E("H2-06-1-ex3", "sedang", "Tulis fungsi `rle(nilai)` yang mengembalikan daftar tuple `(nilai, panjang)` untuk deretan nilai berurutan yang sama. Daftar kosong menghasilkan daftar kosong.", ST("rle", "nilai"), PX("""
assert rle([1, 1, 2, 2, 2, 1]) == [(1, 2), (2, 3), (1, 1)]
assert rle([]) == []
assert rle(["a"]) == [("a", 1)]
assert rle([5, 5, 5]) == [(5, 3)]
"""), "Bandingkan dengan nilai terakhir pada hasil dan tambahkan panjangnya.", X(A3)),
        E("H2-06-1-ex4", "menantang", "Tulis fungsi `blok_dibaca(blok, lo, hi)` untuk daftar pasangan `(minimum, maksimum)` per blok. Hitung blok yang harus dibaca untuk kueri rentang `lo` sampai `hi`, yaitu blok dengan `minimum <= hi` dan `maksimum >= lo`.", ST("blok_dibaca", "blok, lo, hi"), PX("""
assert blok_dibaca([(0, 9), (10, 19), (20, 29)], 5, 12) == 2
assert blok_dibaca([], 1, 2) == 0
assert blok_dibaca([(0, 9)], 10, 12) == 0
assert blok_dibaca([(0, 9)], 9, 12) == 1
"""), "Dua rentang beririsan bila masing masing awal tidak melewati akhir yang lain.", X(A4)),
    ],
    [
        M("Mengharapkan kompresi kolom menyusutkan data yang nilainya acak.", "Ukur ukuran terkompresi pada data nyata dan fokus pada kolom yang berulang atau terurut."),
        M("Memakai run length pada kolom yang tidak diurutkan.", "Urutkan lebih dulu atau pilih pengodean kamus."),
        M("Membuat partisi terlalu halus.", "Hitung biaya buka berkas dan pilih granularitas yang selaras dengan penyaringan."),
    ],
    [
        Q("Berapa byte dibaca kueri satu kolom pada tata letak kolom dalam contoh?", ["Empat ratus ribu byte", "Delapan juta byte", "Satu koma dua juta byte", "Empat juta byte"], 0, "Satu dari dua puluh kolom dari delapan juta byte.", hint="Satu per dua puluh."),
        Q("Mengapa selisih kompresi baris dan kolom hanya sekitar empat persen?", ["Sebagian besar kolom berisi angka acak yang sulit dimampatkan", "Kompresi tidak bekerja", "Kolom terlalu sedikit", "Data terlalu kecil"], 0, "Hanya kolom berulang yang menyusut tajam.", hint="Acak."),
        Q("Mengapa run length pada kolom yang tidak diurutkan lebih besar dari kolom mentah?", ["Terlalu banyak run pendek sehingga pasangan nilai dan panjang memakan lebih banyak byte", "Run length selalu lebih besar", "Zlib rusak", "Kolom terlalu kecil"], 0, "Hampir delapan puluh ribu run menghasilkan sekitar enam ratus empat puluh ribu byte.", hint="Run pendek."),
        Q("Mengapa partisi per jam lebih lambat dari partisi per hari pada contoh?", ["Membuka seratus enam puluh delapan berkas menambah biaya buka tanpa mengurangi baris dibaca", "Membaca lebih banyak baris", "Berkas terlalu besar", "Data hilang"], 0, "Baris dibaca sama, tujuh ribu, tetapi berkas dibuka jauh lebih banyak.", hint="Biaya buka."),
        Q("Mengapa pengurutan membuat pelewatan blok efektif?", ["Nilai berdekatan berada di blok yang sama sehingga banyak blok tidak beririsan dengan kueri", "Pengurutan menghapus blok", "Kueri jadi lebih pendek", "Nilai berubah"], 0, "Rata rata hanya tiga blok dibaca dari dua ratus.", hint="Berdekatan."),
    ],
    [
        "Tata letak kolom membaca byte sebanding dengan jumlah kolom yang dipakai.",
        "Kompresi dan pengodean paling berguna pada kolom berulang dan terurut.",
        "Partisi harus selaras dengan penyaringan dan cukup besar agar biaya buka berkas tidak mendominasi.",
        "Pengurutan menurut kolom yang disaring membuat pelewatan blok efektif.",
    ],
    [],
)

l2 = lesson(
    "H2-06-2",
    "Akses data: cache, tingkat penyimpanan, versi data, dan toko fitur",
    35,
    [
        "Mengukur tingkat hit cache LRU pada akses merata dan akses timpang",
        "Membandingkan biaya penyimpanan satu tingkat dengan penyimpanan bertingkat",
        "Menunjukkan batas pembagian potongan untuk versi data",
        "Mengukur bagian nilai kadaluarsa pada toko fitur online dengan TTL"
    ],
    [
        tb("Cache", "Cache menyimpan sebagian kecil data di tempat cepat supaya permintaan berikutnya tidak perlu ke penyimpanan lambat. Cache hanya berguna bila akses berulang pada kunci yang sama. Seberapa besar cache harus bergantung pada sebaran akses, bukan pada ukuran data."),
        CC(Y1, "Kode mensimulasikan dua ratus ribu permintaan pada sepuluh ribu kunci dengan dua pola akses: merata, dan timpang dengan peluang berbanding terbalik dengan peringkat kunci. Cache LRU berukuran satu, lima, sepuluh, dan dua puluh persen kunci diuji. Latensi hit satu milidetik dan miss lima puluh milidetik.", "cache_lru.py"),
        tb("Membaca hit", "Pada akses merata, tingkat hit hampir sama dengan ukuran cache: cache satu persen memberi sekitar satu persen hit. Pada akses timpang, cache satu persen sudah memberi sekitar tiga puluh sembilan persen hit, lima persen memberi sekitar lima puluh sembilan persen, dan dua puluh persen sekitar tujuh puluh tujuh persen."),
        tb("Membaca latensi", "Pada akses timpang, latensi rata rata turun dari sekitar tiga puluh satu milidetik untuk cache satu persen menjadi sekitar dua belas koma lima milidetik untuk cache dua puluh persen. Tambahan ukuran cache memberi manfaat yang makin kecil: dari sepuluh ke dua puluh persen hit naik sekitar sembilan poin, sedangkan dari satu ke lima persen naik sekitar dua puluh poin."),
        tb("Pelajaran dari cache", "Sebelum menambah cache, ukur sebaran akses. Bila akses merata, cache hampir tidak membantu. Bila timpang, cache kecil sudah sangat berguna. Satu hal lain yang perlu dijaga adalah kesegaran: nilai di cache dapat usang, sehingga cache fitur biasanya memiliki umur maksimum."),
        tb("Penyimpanan bertingkat", "Data lama jarang dibaca, jadi menyimpannya di tempat yang sama dengan data baru memboroskan biaya. Penyimpanan bertingkat menaruh data panas di tempat cepat dan mahal, dan data dingin di tempat lambat dan murah. Harga baca dari tingkat dingin biasanya jauh lebih tinggi."),
        CC(Y2, "Kode memakai model fiktif: tiga puluh enam partisi bulanan seratus GB, harga simpan per GB per bulan dua puluh sen untuk panas, delapan sen untuk hangat, dan dua sen untuk dingin, ditambah biaya baca per pembacaan partisi nol, setengah, dan lima. Pembacaan per bulan turun dengan umur partisi. Tiga strategi dibandingkan.", "penyimpanan_bertingkat.py"),
        tb("Membaca biaya simpan", "Biaya simpan semua panas adalah tujuh ratus dua puluh per bulan, bertingkat seratus tiga puluh delapan, dan semua dingin tujuh puluh dua. Bila hanya melihat biaya simpan, semua dingin tampak paling murah."),
        tb("Membaca biaya total", "Sekitar tujuh puluh tujuh persen pembacaan jatuh pada dua bulan terbaru. Bila semua data dingin, biaya baca melonjak menjadi sekitar empat ribu empat puluh tiga, sehingga total semua dingin sekitar empat ribu seratus enam belas. Penyimpanan bertingkat berbiaya total sekitar empat ratus enam puluh delapan, lebih murah dari semua panas yang sekitar tujuh ratus dua puluh."),
        tb("Pelajaran dari tingkat", "Biaya simpan saja menyesatkan. Keputusan tingkat harus memasukkan biaya baca dan pola akses. Semua angka di sini fiktif dan hanya mengajarkan cara berpikir: ganti dengan harga dan pembacaan sistem nyata sebelum menyimpulkan apa pun."),
        tb("Versi data", "Model ML bergantung pada data latih, sehingga mengulang hasil membutuhkan data yang sama. Cara umum adalah menyimpan snapshot yang tidak berubah dan memberi id dari isi data. Dua snapshot dengan isi sama punya id sama, dan perubahan sekecil apa pun menghasilkan id baru."),
        CC(Y3, "Kode membuat dua puluh ribu baris yang dibagi menjadi empat puluh potongan lima ratus baris, tiap potongan di hash. Sepuluh versi dibuat dengan mengubah dua ratus baris tiap versi, sekali dengan baris tersebar acak dan sekali dengan baris terkumpul di dua potongan terakhir. Kode menghitung potongan unik yang harus disimpan.", "versi_data.py"),
        tb("Membaca penyimpanan versi", "Sepuluh salinan penuh membutuhkan empat ratus potongan. Bila perubahan tersebar, potongan unik hampir sama, tiga ratus sembilan puluh delapan, karena dua ratus baris acak menyentuh hampir semua potongan. Bila perubahan terkumpul, hanya lima puluh delapan potongan unik. Id versi tetap sepuluh yang berbeda pada kedua pola, dan isi yang sama menghasilkan id yang sama."),
        tb("Arti hasilnya", "Pembagian potongan hanya menghemat ruang bila perubahan lokal, seperti data baru yang ditambahkan di akhir. Perubahan tersebar membuat hampir semua potongan berbeda. Namun manfaat id berbasis isi tidak bergantung pada hal itu: kita selalu bisa memeriksa apakah dua data latih identik."),
        tb("Toko fitur online", "Toko fitur online menyimpan nilai fitur terbaru tiap entitas untuk layanan prediksi, biasanya dengan umur maksimum yang disebut TTL. Bila nilai lebih tua dari TTL, ia dianggap kadaluarsa dan tidak disajikan. TTL yang pendek menjaga kesegaran, tetapi memperbesar kemungkinan tidak ada nilai."),
        CC(Y4, "Kode mensimulasikan dua puluh ribu entitas yang diperbarui rata rata tiap delapan jam secara acak. Pada saat bertanya, kode menghitung umur nilai terakhir, lalu bagian yang kadaluarsa dan umur rata rata nilai yang masih dilayani untuk TTL satu, enam, dua puluh empat, dan tujuh puluh dua jam.", "ttl_fitur.py"),
        tb("Membaca TTL", "Dengan TTL satu jam, sekitar delapan puluh delapan persen permintaan menemukan nilai kadaluarsa. Dengan TTL enam jam sekitar empat puluh tujuh persen, dengan dua puluh empat jam sekitar lima persen, dan dengan tujuh puluh dua jam hampir nol. Angka ini sesuai dengan perkiraan teori untuk pembaruan acak, yaitu eksponensial negatif dari TTL dibagi rata rata selang."),
        tb("Pertukaran TTL", "Umur rata rata nilai yang dilayani naik dari sekitar nol koma lima jam pada TTL satu jam menjadi sekitar enam koma delapan jam pada TTL dua puluh empat jam dan sekitar delapan jam pada TTL tujuh puluh dua jam. TTL panjang hampir tidak pernah kosong tetapi menyajikan nilai lebih tua. Pilihannya bergantung pada seberapa cepat fitur menjadi tidak berguna."),
        tb("Cache dan konsistensi", "Cache menambah satu sumber kebenaran lagi. Bila nilai di penyimpanan utama berubah dan cache belum diperbarui, pembaca bisa melihat nilai lama. Ada tiga cara umum menanganinya: umur maksimum pendek, penghapusan entri saat data berubah, atau pembaruan serentak. Untuk fitur ML, umur maksimum biasanya cukup karena fitur memang diperbarui berkala, tetapi nilainya perlu dipilih dari angka seperti yang diukur pada contoh TTL."),
        tb("Menjaga reproduksi", "Kemampuan membangun ulang data latih dari id versi sangat berguna ketika hasil model tiba tiba berubah. Simpan id versi data, versi kode transformasi, dan benih acak bersama model. Dengan tiga hal itu, perbedaan hasil dapat ditelusuri ke salah satunya, bukan menjadi misteri yang memakan berhari hari."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, harga dan pembacaan pada penyimpanan bertingkat sepenuhnya fiktif, pola akses timpang dibuat dengan rumus sederhana, dan pembaruan fitur diasumsikan acak padahal pada sistem nyata sering mengikuti jadwal."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menambah cache tanpa mengukur sebaran akses; memilih tingkat dingin hanya dari biaya simpan; menganggap potongan membuat semua versi hemat; dan memilih TTL tanpa mengukur selang pembaruan."),
        tb("Ringkasan pelajaran", "Cache berguna pada akses timpang. Tingkat penyimpanan dipilih dari biaya simpan dan biaya baca bersama. Id versi berbasis isi memastikan data latih dapat diperiksa. TTL menukar kesegaran dengan ketersediaan."),
        E("H2-06-2-ex1", "mudah", "Tulis fungsi `tingkat_hit(akses, ukuran)` untuk cache LRU. Kembalikan bagian akses yang hit, dibulatkan tiga desimal, `None` bila `akses` kosong, dan nol bila `ukuran` tidak positif. Impor `OrderedDict` di dalam fungsi.", ST("tingkat_hit", "akses, ukuran"), PX("""
assert tingkat_hit([1, 2, 1, 2], 2) == 0.5
assert tingkat_hit([1, 2, 1, 2], 1) == 0.0
assert tingkat_hit([], 2) is None
assert tingkat_hit([1, 1, 1], 1) == 0.667
assert tingkat_hit([1, 1], 0) == 0.0
"""), "Pindahkan kunci yang kena ke akhir dan buang yang paling depan bila penuh.", X(B1)),
        E("H2-06-2-ex2", "mudah", "Tulis fungsi `biaya_tier(gb, harga)` untuk dua kamus dengan kunci nama tingkat. Kembalikan jumlah `gb[t] * harga[t]` untuk semua tingkat di `gb`, dibulatkan empat desimal.", ST("biaya_tier", "gb, harga"), PX("""
assert biaya_tier({"panas": 10, "dingin": 100}, {"panas": 0.2, "dingin": 0.01}) == 3.0
assert biaya_tier({}, {}) == 0
assert biaya_tier({"a": 3}, {"a": 0.5}) == 1.5
"""), "Jumlahkan hasil kali per tingkat.", X(B2)),
        E("H2-06-2-ex3", "sedang", "Tulis fungsi `hash_konten(rows)` yang mengembalikan dua belas karakter pertama dari `sha256` heksadesimal atas `json.dumps(rows, sort_keys=True)`. Impor `json` dan `hashlib` di dalam fungsi.", ST("hash_konten", "rows"), PX("""
a = [{"x": 1, "y": 2}]
b = [{"y": 2, "x": 1}]
c = [{"x": 1, "y": 3}]
assert hash_konten(a) == hash_konten(b)
assert hash_konten(a) != hash_konten(c)
assert len(hash_konten(a)) == 12
"""), "Pengurutan kunci membuat urutan kunci tidak memengaruhi hasil.", X(B3)),
        E("H2-06-2-ex4", "menantang", "Tulis fungsi `persen_kadaluarsa(umur, ttl)` yang mengembalikan bagian nilai pada `umur` yang lebih besar dari `ttl`, dibulatkan tiga desimal, dan `None` bila daftar kosong.", ST("persen_kadaluarsa", "umur, ttl"), PX("""
assert persen_kadaluarsa([1, 5, 10], 4) == 0.667
assert persen_kadaluarsa([], 4) is None
assert persen_kadaluarsa([4], 4) == 0.0
assert persen_kadaluarsa([5, 6], 4) == 1.0
"""), "Umur tepat sama dengan TTL belum kadaluarsa.", X(B4)),
    ],
    [
        M("Menambah cache tanpa mengukur sebaran akses.", "Ukur kemiringan akses dan uji ukuran cache pada log permintaan."),
        M("Memilih tingkat dingin hanya dari biaya simpan.", "Hitung biaya simpan dan biaya baca bersama dengan pola akses nyata."),
        M("Memilih TTL tanpa mengukur selang pembaruan.", "Ukur bagian kadaluarsa dan umur nilai yang dilayani untuk beberapa TTL."),
    ],
    [
        Q("Mengapa cache sangat membantu pada akses timpang?", ["Sebagian kecil kunci menerima sebagian besar permintaan sehingga mudah tersimpan", "Cache menambah memori", "Akses jadi merata", "Data jadi lebih kecil"], 0, "Cache satu persen sudah memberi sekitar tiga puluh sembilan persen hit.", hint="Timpang."),
        Q("Mengapa semua dingin tampak murah tetapi mahal pada total?", ["Biaya baca dari tingkat dingin sangat tinggi dan banyak pembacaan terjadi pada data baru", "Penyimpanan dingin mahal", "Data hilang", "Harga berubah"], 0, "Biaya baca sekitar empat ribu empat puluh tiga melampaui penghematan simpan.", hint="Biaya baca."),
        Q("Kapan pembagian potongan menghemat ruang versi data?", ["Saat perubahan lokal dan hanya sedikit potongan berubah", "Saat perubahan tersebar acak", "Selalu", "Tidak pernah"], 0, "Perubahan terkumpul menyisakan lima puluh delapan potongan unik dari empat ratus.", hint="Lokal."),
        Q("Mengapa id berbasis isi berguna meski penghematan ruang kecil?", ["Dapat memeriksa apakah dua data latih identik", "Mengurangi ukuran data", "Mempercepat pelatihan", "Menghapus duplikat"], 0, "Isi sama menghasilkan id sama dan perubahan kecil menghasilkan id baru.", hint="Reproduksi."),
        Q("Apa akibat TTL yang sangat pendek pada toko fitur online?", ["Banyak permintaan menemukan nilai kadaluarsa", "Nilai lebih tua", "Memori bertambah", "Pembaruan lebih jarang"], 0, "Dengan TTL satu jam sekitar delapan puluh delapan persen kadaluarsa.", hint="Kosong."),
    ],
    [
        "Cache sangat berguna pada akses timpang dan hampir tidak berguna pada akses merata.",
        "Pilih tingkat penyimpanan dari biaya simpan dan biaya baca bersama.",
        "Id berbasis isi memungkinkan memeriksa bahwa data latih identik.",
        "TTL menukar kesegaran dengan ketersediaan nilai, dan dipilih dari selang pembaruan terukur.",
    ],
    [],
)

l3 = lesson(
    "H2-06-3",
    "Kontrol akses, privasi, dan penghapusan data",
    35,
    [
        "Menunjukkan bahwa hash polos atas ruang nilai kecil dapat dipulihkan",
        "Mengukur k-anonimitas pada beberapa tingkat generalisasi",
        "Menghitung izin akses yang tidak terpakai pada prinsip hak minimum",
        "Menelusuri salinan data pengguna lintas penyimpanan untuk penghapusan"
    ],
    [
        tb("Akses dan tanggung jawab", "Setelah data disimpan dan bisa diakses, pertanyaan berikutnya adalah siapa boleh melihat apa. Data untuk ML sering memuat informasi pribadi, dan kebocorannya merugikan orang nyata. Pelajaran ini tidak membahas hukum, tetapi tiga praktik teknis yang bisa diukur: pseudonimisasi, generalisasi, dan hak akses minimum, ditambah penghapusan data lintas penyimpanan."),
        tb("Pseudonimisasi", "Pseudonimisasi mengganti pengenal asli, seperti nomor telepon, dengan kode yang tetap sama untuk orang yang sama, sehingga data masih bisa digabung tanpa menampilkan pengenal. Cara yang sering dipakai adalah hash. Namun hash polos hanya aman bila ruang nilai yang mungkin sangat besar."),
        CC(Z1, "Kode mengambil lima ribu nomor dari ruang satu juta kemungkinan, lalu menyimpan hash polos dan hash dengan garam rahasia. Penyerang menghitung hash semua satu juta kemungkinan dan mencocokkannya dengan kolom yang bocor, pertama dengan hash polos, lalu dengan hash bergaram yang garamnya tidak diketahui, dan terakhir bila garamnya bocor.", "serangan_hash.py"),
        tb("Membaca serangan", "Semua lima ribu nomor pada kolom hash polos dipulihkan, karena penyerang cukup menghitung hash semua kemungkinan. Pada kolom bergaram dengan garam rahasia, tidak satu pun dipulihkan oleh penyerang tanpa garam. Bila garam bocor, semua lima ribu kembali terpulihkan. Panjang hash sama, enam puluh empat karakter, sehingga bentuknya tidak membedakan keamanannya."),
        tb("Pelajaran dari serangan", "Ruang nilai satu juta kecil bagi komputer. Pengenal seperti nomor telepon, tanggal lahir, dan nomor keanggotaan hampir selalu berada di ruang sekecil itu. Hash polos bukan perlindungan bagi mereka. Garam rahasia membantu, tetapi keamanannya sama dengan keamanan garam itu sendiri, dan pseudonim tetap data pribadi karena dapat dikaitkan kembali oleh pihak yang memegang kuncinya."),
        tb("Generalisasi dan k-anonimitas", "Cara lain mengurangi risiko adalah membuat rekaman sulit dibedakan dengan menggeneralisasi atribut: umur menjadi rentang, kode pos menjadi awalan. Sebuah tabel memenuhi k-anonimitas bila setiap kombinasi atribut pengenal tak langsung dimiliki sedikitnya k rekaman."),
        CC(Z2, "Kode membuat dua puluh ribu rekaman dengan umur, kode pos lima digit, dan jenis kelamin. Untuk enam tingkat generalisasi, dari umur dan kode pos penuh sampai rentang umur dua puluh tahun dan dua digit kode pos, kode menghitung jumlah grup, grup terkecil, dan bagian rekaman yang berada di grup kurang dari lima.", "k_anonimitas.py"),
        tb("Membaca k-anonimitas", "Pada umur dan kode pos penuh, ada tiga belas ribu delapan ratus enam puluh grup dan hampir semua rekaman, sekitar sembilan puluh sembilan persen, berada di grup kurang dari lima. Dengan umur per lima tahun, sekitar empat puluh enam persen masih berada di grup kecil. Dengan rentang sepuluh tahun dan tiga digit kode pos, tidak ada rekaman di grup kecil, dan grup terkecil berisi delapan rekaman."),
        tb("Harga generalisasi", "Kode pos dua digit dan rentang umur dua puluh tahun menghasilkan hanya sepuluh grup dengan grup terkecil seratus empat puluh enam. Privasinya sangat baik, tetapi informasi yang tersisa sangat kasar. Model yang dilatih pada data seperti itu kehilangan banyak sinyal. Memilih tingkat berarti menukar risiko dengan kegunaan, dan keputusannya perlu dibuat dengan angka seperti ini."),
        tb("Batas k-anonimitas", "Contoh ini hanya memeriksa satu ukuran sederhana. Grup yang berukuran besar masih bisa membocorkan bila semua anggotanya memiliki nilai sensitif yang sama, dan penyerang yang punya data tambahan dapat mempersempit grup. K-anonimitas adalah pemeriksaan awal yang berguna, bukan jaminan."),
        tb("Hak akses minimum", "Prinsip hak minimum berarti tiap peran hanya mendapat akses ke kolom yang benar benar dipakainya. Praktiknya, izin cenderung diberikan lebar karena lebih mudah, dan jarang ditinjau. Catatan akses menunjukkan seberapa lebar jarak antara yang diberikan dan yang dipakai."),
        CC(Z3, "Kode mendefinisikan enam peran dengan izin kolom dari dua puluh kolom, membuat lima ribu permintaan terlog yang hanya memakai himpunan kolom nyata tiap peran, lalu menghitung izin yang diberikan, dipakai, dan tak terpakai per peran.", "izin_tak_terpakai.py"),
        tb("Membaca izin", "Dari sembilan puluh izin yang diberikan, empat puluh enam tidak pernah dipakai, sekitar lima puluh satu persen. Peran audit memiliki dua puluh izin tetapi hanya memakai tiga kolom. Peran analis memakai enam dari dua puluh. Peran ilmuwan data memakai empat belas dari dua puluh, sehingga ruang pengurangannya paling kecil."),
        tb("Menggunakan temuan", "Izin yang tak terpakai bukan otomatis salah: peran audit mungkin memang perlu bisa membaca semua kolom pada saat tertentu. Namun daftar ini adalah titik awal tinjauan, dan alternatifnya adalah akses sementara dengan persetujuan, yang dicatat. Catatan akses juga harus dilindungi, karena ia memuat siapa melihat apa."),
        tb("Menghapus data pengguna", "Permintaan penghapusan data pengguna harus berlaku di semua tempat salinannya berada, bukan hanya di tabel utama. Data pengguna mengalir ke tabel bersih, fitur offline dan online, cache, dan snapshot latih. Tanpa peta aliran, penghapusan hanya sebagian."),
        CC(Z4, "Kode membuat seribu pengguna dengan salinan di enam penyimpanan dan seratus permintaan hapus. Dua strategi dibandingkan: menghapus hanya dari penyimpanan mentah, dan menghapus dari semua penyimpanan yang dapat diubah. Kode menghitung salinan yang tersisa per penyimpanan.", "penghapusan_data.py"),
        tb("Membaca sisa salinan", "Untuk seratus pengguna yang meminta hapus, salinan tersebar: seratus di mentah, bersih, dan fitur offline, empat puluh empat di fitur online, lima belas di cache, dan lima puluh sembilan di snapshot latih. Menghapus hanya dari mentah menyisakan tiga ratus delapan belas salinan. Menghapus di semua penyimpanan yang dapat diubah menyisakan lima puluh sembilan, semuanya di snapshot latih."),
        tb("Snapshot yang tidak berubah", "Snapshot latih sengaja tidak berubah demi reproduksi, sehingga penghapusan tidak bisa dilakukan di tempat. Pilihannya adalah membangun ulang snapshot tanpa pengguna itu, atau menandai pengguna sebagai dikecualikan dan menjadwalkan penghapusan snapshot lama. Apa pun pilihannya, kebijakannya harus tertulis, dan peta aliran data yang menunjukkan di mana saja salinan berada adalah syarat dasarnya."),
        tb("Data untuk pelatihan model", "Model yang dilatih pada data pribadi dapat mengingat sebagian isinya. Karena itu pengenal langsung sebaiknya dihapus dari data latih bila tidak dibutuhkan, dan atribut yang tersisa diperiksa dengan ukuran seperti grup terkecil sebelum data dibagikan ke tim lain. Aturan sederhana yang efektif: pisahkan tabel pengenal dari tabel fitur, dan beri akses ke tabel pengenal hanya pada sedikit peran."),
        tb("Mengaudit lalu memperbaiki", "Audit akses dan peta aliran data bukan pekerjaan sekali jalan. Jadwalkan tinjauan berkala, simpan hasilnya, dan lacak berapa izin tak terpakai yang dicabut tiap periode. Angka seperti separuh izin yang tak terpakai pada contoh adalah titik awal yang wajar untuk perbaikan, dan penurunannya dari waktu ke waktu menunjukkan apakah praktik ini benar benar berjalan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, serangan hash memakai ruang satu juta yang kecil, k-anonimitas hanya satu ukuran privasi, log izin dibuat dari himpunan kolom yang ditentukan, dan pembahasan penghapusan ini bukan nasihat hukum."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menganggap hash polos melindungi pengenal kecil; memilih generalisasi tanpa mengukur grup terkecil; memberi izin lebar tanpa tinjauan; dan menghapus pengguna hanya dari tabel utama."),
        tb("Ringkasan pelajaran", "Hash polos pada ruang kecil bisa dipulihkan. K-anonimitas diukur dengan grup terkecil dan bagian rekaman di grup kecil. Hak minimum ditinjau dengan membandingkan izin dan pemakaian. Penghapusan membutuhkan peta aliran data lintas penyimpanan."),
        E("H2-06-3-ex1", "mudah", "Tulis fungsi `samarkan(nilai, garam)` yang mengembalikan dua belas karakter pertama dari `sha256` heksadesimal atas `garam + str(nilai)`. Impor `hashlib` di dalam fungsi.", ST("samarkan", "nilai, garam"), PX("""
assert samarkan("081", "g") == samarkan("081", "g")
assert samarkan("081", "g") != samarkan("081", "h")
assert len(samarkan(1, "g")) == 12
assert samarkan(81, "g") == samarkan("81", "g")
"""), "Ubah nilai ke teks sebelum digabung dengan garam.", X(C1)),
        E("H2-06-3-ex2", "mudah", "Tulis fungsi `ukuran_grup_min(rows, kolom)` untuk daftar kamus dan daftar nama kolom. Kembalikan jumlah baris pada kombinasi nilai kolom yang paling jarang, dan nol bila `rows` kosong.", ST("ukuran_grup_min", "rows, kolom"), PX("""
R = [{"a": 1, "b": "x"}, {"a": 1, "b": "x"}, {"a": 2, "b": "x"}]
assert ukuran_grup_min(R, ["a", "b"]) == 1
assert ukuran_grup_min(R, ["b"]) == 3
assert ukuran_grup_min([], ["a"]) == 0
"""), "Kunci grup adalah tuple nilai kolom.", X(C2)),
        E("H2-06-3-ex3", "sedang", "Tulis fungsi `izin_tak_terpakai(diberikan, dipakai)` untuk dua daftar pasangan `(peran, kolom)`. Kembalikan daftar terurut pasangan yang diberikan tetapi tidak dipakai.", ST("izin_tak_terpakai", "diberikan, dipakai"), PX("""
assert izin_tak_terpakai([("a", "x"), ("a", "y"), ("b", "x")], [("a", "x")]) == [("a", "y"), ("b", "x")]
assert izin_tak_terpakai([], []) == []
assert izin_tak_terpakai([("a", "x")], [("a", "x")]) == []
"""), "Kurangi dua himpunan lalu urutkan.", X(C3)),
        E("H2-06-3-ex4", "menantang", "Tulis fungsi `sisa_salinan(lokasi, user, dibersihkan)` untuk kamus nama penyimpanan ke himpunan id pengguna. Hitung penyimpanan yang memuat `user` dan namanya tidak ada di himpunan `dibersihkan`.", ST("sisa_salinan", "lokasi, user, dibersihkan"), PX("""
L = {"mentah": {1, 2}, "cache": {1}, "fitur": {2}}
assert sisa_salinan(L, 1, set()) == 2
assert sisa_salinan(L, 1, {"cache"}) == 1
assert sisa_salinan(L, 3, set()) == 0
assert sisa_salinan(L, 2, {"mentah", "fitur"}) == 0
"""), "Hitung penyimpanan yang memuat pengguna dan belum dibersihkan.", X(C4)),
    ],
    [
        M("Menganggap hash polos melindungi pengenal yang ruang nilainya kecil.", "Pakai garam rahasia atau pengganti acak yang disimpan terpisah, dan perlakukan pseudonim sebagai data pribadi."),
        M("Memberi izin lebar tanpa tinjauan dengan catatan akses.", "Tinjau izin tak terpakai berkala dan beri akses sementara bila perlu."),
        M("Menghapus pengguna hanya dari tabel utama.", "Simpan peta aliran data dan hapus di semua penyimpanan, termasuk cache dan snapshot."),
    ],
    [
        Q("Mengapa hash polos nomor telepon dari ruang satu juta mudah dipulihkan?", ["Penyerang cukup menghitung hash semua kemungkinan dan mencocokkannya", "Hash terlalu pendek", "Hash tidak deterministik", "Kolom terlalu besar"], 0, "Semua lima ribu nomor terpulihkan.", hint="Ruang kecil."),
        Q("Apa yang ditunjukkan grup terkecil pada k-anonimitas?", ["Rekaman paling mudah dibedakan pada kombinasi atribut itu", "Jumlah kolom", "Ukuran tabel", "Akurasi model"], 0, "Grup terkecil kurang dari lima berarti belum memenuhi k sama dengan lima.", hint="Paling jarang."),
        Q("Apa harga generalisasi yang sangat kasar?", ["Informasi yang tersisa untuk model sangat kasar", "Data bertambah besar", "Risiko naik", "Hash gagal"], 0, "Sepuluh grup dengan grup terkecil seratus empat puluh enam menjaga privasi tetapi membuang sinyal.", hint="Kegunaan."),
        Q("Berapa bagian izin yang tak terpakai pada contoh?", ["Sekitar lima puluh satu persen", "Sepuluh persen", "Nol", "Sembilan puluh persen"], 0, "Empat puluh enam dari sembilan puluh izin.", hint="Hampir separuh."),
        Q("Mengapa snapshot latih menyulitkan penghapusan?", ["Ia dibuat tidak berubah demi reproduksi sehingga tidak bisa dihapus di tempat", "Ia terlalu kecil", "Ia di cache", "Ia terenkripsi"], 0, "Lima puluh sembilan salinan tersisa di snapshot setelah penghapusan lain.", hint="Tidak berubah."),
    ],
    [
        "Hash polos atas ruang nilai kecil dapat dipulihkan dengan menghitung semua kemungkinan.",
        "K-anonimitas diukur dengan grup terkecil, dan generalisasi menukar privasi dengan kegunaan.",
        "Bandingkan izin yang diberikan dengan yang dipakai untuk menerapkan hak minimum.",
        "Penghapusan data butuh peta aliran lintas penyimpanan, termasuk cache dan snapshot.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 2"}]
write_module("H2", 6, "Penyimpanan dan akses", 105, [
    "Mengukur akibat tata letak, partisi, dan pengurutan pada byte yang dibaca",
    "Menimbang cache, penyimpanan bertingkat, versi data, dan TTL dengan angka",
    "Menerapkan pseudonimisasi, pemeriksaan k-anonimitas, hak minimum, dan penghapusan lintas penyimpanan"
], [l1, l2, l3], video, REF)
