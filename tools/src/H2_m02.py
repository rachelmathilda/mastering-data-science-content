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

X1 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nid_, umur, kota, tarif, aktif, skor = tabel()\nn = len(id_)\nrows = [[int(id_[i]), int(umur[i]), str(kota[i]), float(tarif[i]), bool(aktif[i]), float(skor[i])] for i in range(n)]\nnama = ["id", "umur", "kota", "tarif", "aktif", "skor"]\nbuf = io.StringIO()\nw = csv.writer(buf)\nw.writerow(nama)\nw.writerows(rows)\ncsv_b = len(buf.getvalue().encode())\njson_arr = len(json.dumps([dict(zip(nama, r)) for r in rows]).encode())\njsonl = len("\\n".join(json.dumps(dict(zip(nama, r))) for r in rows).encode())\nkota_kode = {k: i for i, k in enumerate(sorted(set(kota)))}\nbiner = b"".join(struct.pack("<iBBdBf", r[0], r[1], kota_kode[r[2]], r[3], r[4], r[5]) for r in rows)\nprint("lima ribu baris, enam kolom")\nfor nm, b in (("CSV", csv_b), ("JSON larik objek", json_arr), ("JSON per baris", jsonl), ("biner tetap", len(biner))):\n    print(nm, "byte", b, "byte per baris", round(b / n, 1), "rasio terhadap CSV", round(b / csv_b, 3))\n'
X2 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nn, k = 100000, 20\nr = np.random.default_rng(3)\ndata = r.normal(0, 1, (n, k)).astype(np.float64)\nbpn = data.itemsize\nprint("tabel", n, "baris dan", k, "kolom, delapan byte per nilai")\nprint("ukuran seluruh tabel byte", data.nbytes)\nfor dibaca in (1, 2, 5, 10, 20):\n    baris_b = n * k * bpn\n    kolom_b = n * dibaca * bpn\n    print("kolom dibaca", dibaca, "byte dibaca tata letak baris", baris_b, "tata letak kolom", kolom_b, "rasio", round(kolom_b / baris_b, 3))\ntotal_baris = sum(data[i, 0] for i in range(1000))\nprint("membaca satu baris penuh pada tata letak kolom menyentuh", k, "blok terpisah, pada tata letak baris", 1, "blok berurutan")\nprint("rata rata kolom pertama cocok di kedua tata letak", round(float(data[:, 0].mean()), 4), round(float(np.asfortranarray(data)[:, 0].mean()), 4))\n'
X3 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nbaris = [\n    ("00123", "2026-03-04", 0.1 + 0.2, None, True, "a,b"),\n    ("00045", "04/03/2026", 1e-7, "", False, \'ia berkata "ya"\'),\n    ("99999", "2026-12-31", 123456789012345678, None, True, "baris\\nbaru"),\n]\nbuf = io.StringIO()\nw = csv.writer(buf)\nw.writerows(baris)\nteks = buf.getvalue()\nkembali = list(csv.reader(io.StringIO(teks)))\nprint("baris ditulis", len(baris), "dibaca kembali", len(kembali))\nfor a, b in zip(baris, kembali):\n    sama = [str(x) == y for x, y in zip(a, b)]\n    print("kolom yang tepat sama sebagai teks", sum(sama), "dari", len(a))\nprint("kode pos dibaca sebagai bilangan menjadi", int(kembali[0][0]), "dari teks", kembali[0][0])\nprint("tanggal ambigu untuk dua baris awal", kembali[0][1], kembali[1][1])\nprint("None dan string kosong keduanya menjadi", repr(kembali[0][3]), "dan", repr(kembali[1][3]))\nprint("nilai 0.1 + 0.2 tertulis sebagai", kembali[0][2], "dan float dari teks sama dengan aslinya", float(kembali[0][2]) == baris[0][2])\nprint("bilangan besar tertulis", kembali[2][2], "dan sebagai float menjadi", float(kembali[2][2]) == baris[2][2], int(float(kembali[2][2])))\nprint("teks dengan koma, kutip, dan baris baru bertahan", kembali[0][5] == "a,b" and kembali[1][5] == \'ia berkata "ya"\' and kembali[2][5] == "baris\\nbaru")\n'
X4 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nid_, umur, kota, tarif, aktif, skor = tabel(20000)\nn = len(id_)\nnama = ["id", "umur", "kota", "tarif", "aktif", "skor"]\nbaris_teks = "\\n".join(",".join(str(v) for v in (id_[i], umur[i], kota[i], tarif[i], int(aktif[i]), skor[i])) for i in range(n)).encode()\nkolom_teks = "\\n".join(",".join(str(v) for v in k) for k in (id_, umur, kota, tarif, aktif.astype(int), skor)).encode()\nprint("dua puluh ribu baris, enam kolom, ukuran dalam byte")\nprint("teks susunan baris mentah", len(baris_teks), "terkompresi zlib", len(zlib.compress(baris_teks, 6)))\nprint("teks susunan kolom mentah", len(kolom_teks), "terkompresi zlib", len(zlib.compress(kolom_teks, 6)))\nprint("rasio kompresi baris", round(len(zlib.compress(baris_teks, 6)) / len(baris_teks), 3), "kolom", round(len(zlib.compress(kolom_teks, 6)) / len(kolom_teks), 3))\nurut = sorted(set(kota.tolist()))\nkamus_k = {k: i for i, k in enumerate(urut)}\nkota_bin = np.array([kamus_k[k] for k in kota.tolist()], dtype=np.uint8).tobytes()\nprint("kolom kota sebagai teks terkompresi", len(zlib.compress("\\n".join(kota.tolist()).encode(), 6)), "sebagai kode satu byte terkompresi", len(zlib.compress(kota_bin, 6)))\nprint("kolom id berurutan sebagai teks terkompresi", len(zlib.compress("\\n".join(str(v) for v in id_).encode(), 6)))\n'
Y1 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nv1 = [{"id": i, "nama": "u" + str(i)} for i in range(1000)]\nv2 = [{"id": i, "nama": "u" + str(i), "email": "u" + str(i) + "@x.id"} for i in range(1000, 2000)]\nv3 = [{"id": i, "nama": "u" + str(i), "email": "u" + str(i) + "@x.id", "tier": "emas"} for i in range(2000, 3000)]\nsemua = v1 + v2 + v3\nprint("tiga versi skema, seribu catatan tiap versi")\ngagal = 0\nfor r in semua:\n    try:\n        r["email"].lower()\n        r["tier"].lower()\n    except KeyError:\n        gagal += 1\nprint("pembaca skema baru tanpa nilai bawaan gagal pada", gagal, "dari", len(semua))\nbawaan = {"email": "", "tier": "biasa"}\ngagal2 = 0\nfor r in semua:\n    x = dict(bawaan)\n    x.update(r)\n    try:\n        x["email"].lower()\n        x["tier"].lower()\n    except KeyError:\n        gagal2 += 1\nprint("dengan nilai bawaan gagal pada", gagal2)\nkolom = sorted({k for r in semua for k in r})\nprint("kolom gabungan", kolom)\nfor k in kolom:\n    print("porsi catatan yang punya", k, sum(1 for r in semua if k in r) / len(semua))\nprint("catatan versi dua dibaca pembaca versi satu mengabaikan kolom tambahan, jumlah kunci", len(v2[0]), "dipakai", len({k: v2[0][k] for k in ("id", "nama")}))\n'
Y2 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nr = np.random.default_rng(5)\nx = r.lognormal(9.5, 0.5, 100000)\nprint("seratus ribu nilai tarif")\nbenar = float(x.sum())\nfor d in (0, 1, 2, 4, 8):\n    t = ",".join(f"{v:.{d}f}" for v in x)\n    y = np.array(t.split(","), dtype=float)\n    print("desimal", d, "galat jumlah", round(float(y.sum() - benar), 4), "galat maksimum per nilai", round(float(np.abs(y - x).max()), 8), "panjang teks", len(t))\nt = ",".join(repr(float(v)) for v in x)\ny = np.array(t.split(","), dtype=float)\nprint("repr penuh: sama persis", bool((x == y).all()), "panjang teks", len(t))\na = np.float32(16777216.0)\nprint("float32 tidak menyimpan semua bilangan bulat: 16777216 ditambah satu menjadi", int(a + np.float32(1)))\nprint("menambah satu pada sepuluh pangkat enam belas: hasilnya", (1e16 + 1.0) - 1e16, "bukan satu")\nprint("urutan penjumlahan: tiga bilangan 1e16, 1.0, 1.0 maju", (1e16 + 1.0) + 1.0 - 1e16, "dan dengan satu ditambah dahulu", 1e16 + (1.0 + 1.0) - 1e16)\n'
Y3 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nr = np.random.default_rng(7)\ndef catatan(i):\n    d = {"id": i, "pengguna": {"nama": "u" + str(i), "alamat": {"kota": "K" + str(i % 5), "pos": "1" + str(i % 7)}}, "klik": [int(v) for v in r.integers(1, 100, r.integers(0, 6))]}\n    if i % 3 == 0:\n        d["pengguna"]["telepon"] = "08" + str(i)\n    return d\ndata = [catatan(i) for i in range(3000)]\ndef ratakan(d, awalan=""):\n    out = {}\n    for k, v in d.items():\n        nk = awalan + k\n        if isinstance(v, dict):\n            out.update(ratakan(v, nk + "."))\n        else:\n            out[nk] = v\n    return out\nrata = [ratakan(d) for d in data]\nkolom = sorted({k for d in rata for k in d})\nprint("kolom setelah diratakan", kolom)\nfor k in kolom:\n    ada = sum(1 for d in rata if k in d)\n    print(k, "porsi ada", round(ada / len(rata), 3))\npanjang = [len(d["klik"]) for d in rata]\nprint("panjang larik klik minimum", min(panjang), "maksimum", max(panjang), "rata rata", round(float(np.mean(panjang)), 2))\nprint("bila larik dipecah menjadi kolom tetap sebanyak maksimum", max(panjang), "porsi sel kosong", round(1 - sum(panjang) / (max(panjang) * len(panjang)), 3))\nprint("bila larik dipecah menjadi baris, jumlah baris", sum(max(p, 1) for p in panjang), "dari", len(panjang), "catatan")\n'
Y4 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nteks = ["selamat pagi", "café", "Yogyakarta", "日本語", "한국어", "你好 dunia", "naïve résumé"]\nprint("panjang karakter dan byte dalam UTF delapan")\nfor t in teks:\n    b = t.encode("utf-8")\n    salah = b.decode("latin-1")\n    print(repr(t), "karakter", len(t), "byte", len(b), "dibaca sebagai latin satu menjadi", repr(salah))\ngagal = 0\nfor t in teks:\n    try:\n        t.encode("latin-1")\n    except UnicodeEncodeError:\n        gagal += 1\nprint("teks yang tidak dapat ditulis dalam latin satu", gagal, "dari", len(teks))\nbom = "\\ufeff" + "id,nama"\nprint("kolom pertama dengan BOM terbaca sebagai", repr(bom.split(",")[0]), "sama dengan id", bom.split(",")[0] == "id")\nprint("memakai utf-8-sig menghasilkan", repr(bom.encode("utf-8").decode("utf-8-sig").split(",")[0]))\nprint("memotong byte di tengah karakter", repr("café".encode("utf-8")[:4].decode("utf-8", errors="replace")))\n'
Z1 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\ndef biaya(n_baris, n_kolom, dibaca, bpn, tata):\n    if tata == "baris":\n        return n_baris * n_kolom * bpn\n    return n_baris * dibaca * bpn\ndef terbaik(n_baris, n_kolom, dibaca, bpn=8):\n    a = biaya(n_baris, n_kolom, dibaca, bpn, "baris")\n    b = biaya(n_baris, n_kolom, dibaca, bpn, "kolom")\n    return "kolom" if b < a else "baris"\nPOLA = [\n    ("agregat dua kolom dari tabel lebar", 10000000, 100, 2),\n    ("ambil satu catatan lengkap", 1, 100, 100),\n    ("latih model dengan semua kolom", 1000000, 20, 20),\n    ("laporan sepuluh kolom dari tiga puluh", 5000000, 30, 10),\n]\nfor nama, n, k, d in POLA:\n    a = biaya(n, k, d, 8, "baris")\n    b = biaya(n, k, d, 8, "kolom")\n    print(nama, "baris", a, "kolom", b, "pilih", terbaik(n, k, d), "penghematan", round(1 - b / a, 3))\n'
Z2 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nr = np.random.default_rng(9)\nn = 50000\nprint("kolom kategori dengan jumlah nilai berbeda, lima puluh ribu baris")\nfor kard in (5, 50, 1000, 20000):\n    nilai = ["kategori_nomor_" + str(i) for i in range(kard)]\n    kolom = [nilai[i] for i in r.integers(0, kard, n)]\n    teks = "\\n".join(kolom).encode()\n    kamus = {v: i for i, v in enumerate(sorted(set(kolom)))}\n    lebar = 1 if len(kamus) <= 256 else 2 if len(kamus) <= 65536 else 4\n    kode = np.array([kamus[v] for v in kolom], dtype={1: np.uint8, 2: np.uint16, 4: np.uint32}[lebar]).tobytes()\n    kamus_b = len("\\n".join(sorted(kamus)).encode())\n    print("nilai berbeda", len(kamus), "teks", len(teks), "kode", len(kode), "kamus", kamus_b, "total berkode", len(kode) + kamus_b, "terkompresi teks", len(zlib.compress(teks, 6)), "terkompresi kode", len(zlib.compress(kode, 6)) + len(zlib.compress("\\n".join(sorted(kamus)).encode(), 6)))\n'
Z3 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nhari = 365\nbaris_per_hari = 50000\nbpb = 100\ndef biaya(hari_dibaca, ukuran_partisi_hari, overhead_berkas):\n    jumlah_berkas = math.ceil(hari_dibaca / ukuran_partisi_hari)\n    byte = jumlah_berkas * ukuran_partisi_hari * baris_per_hari * bpb\n    return jumlah_berkas, byte, jumlah_berkas * overhead_berkas\nprint("satu tahun data, lima puluh ribu baris per hari, seratus byte per baris")\nfor u in (1, 7, 30, 365):\n    for dib in (1, 7):\n        nb, by, ov = biaya(dib, u, 1000000)\n        print("partisi", u, "hari", "kueri", dib, "hari", "berkas dibuka", nb, "byte dibaca", by, "overhead setara byte", ov, "total", by + ov)\nprint("jumlah berkas total untuk satu tahun")\nfor u in (1, 7, 30, 365):\n    print("partisi", u, "hari", math.ceil(hari / u), "berkas")\n'
Z4 = '\nimport io\nimport csv\nimport math\nimport json\nimport struct\nimport zlib\nimport numpy as np\n\ndef tabel(n=5000, benih=1):\n    r = np.random.default_rng(benih)\n    id_ = np.arange(n)\n    umur = r.integers(18, 70, n)\n    kota = r.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"], n)\n    tarif = np.round(r.lognormal(9.5, 0.5, n), 2)\n    aktif = r.random(n) < 0.7\n    skor = np.round(r.normal(0, 1, n), 4)\n    return id_, umur, kota, tarif, aktif, skor\n\nKASUS = {\n    "bilangan bulat": 42,\n    "bilangan besar": 2 ** 60,\n    "float": 0.1,\n    "negatif": -7,\n    "teks": "halo",\n    "teks unicode": "café 日本",\n    "boolean": True,\n    "kosong": None,\n    "string kosong": "",\n    "daftar": [1, 2, 3],\n    "di luar enam puluh empat bit": 2 ** 70,\n}\ndef csv_tulis(v):\n    b = io.StringIO()\n    csv.writer(b).writerow([v])\n    return b.getvalue()\ndef csv_baca(t):\n    return next(csv.reader(io.StringIO(t)))[0]\ndef json_tulis(v):\n    return json.dumps(v)\ndef json_baca(t):\n    return json.loads(t)\ndef biner_tulis(v):\n    if v is None:\n        return b"N"\n    if isinstance(v, bool):\n        return b"B" + bytes([int(v)])\n    if isinstance(v, int):\n        return b"I" + struct.pack("<q", v)\n    if isinstance(v, float):\n        return b"F" + struct.pack("<d", v)\n    if isinstance(v, str):\n        e = v.encode("utf-8")\n        return b"S" + struct.pack("<I", len(e)) + e\n    raise TypeError("tipe tidak didukung")\ndef biner_baca(b):\n    t = b[:1]\n    if t == b"N":\n        return None\n    if t == b"B":\n        return bool(b[1])\n    if t == b"I":\n        return struct.unpack("<q", b[1:9])[0]\n    if t == b"F":\n        return struct.unpack("<d", b[1:9])[0]\n    n = struct.unpack("<I", b[1:5])[0]\n    return b[5:5 + n].decode("utf-8")\ndef uji(tulis, baca, v):\n    try:\n        return baca(tulis(v)) == v and type(baca(tulis(v))) is type(v)\n    except Exception:\n        return False\nprint("uji bolak balik, benar bila nilai dan tipe sama setelah tulis lalu baca")\ntotal = {"csv": 0, "json": 0, "biner": 0}\nfor nama, v in KASUS.items():\n    a = uji(csv_tulis, csv_baca, v)\n    b = uji(json_tulis, json_baca, v)\n    c = uji(biner_tulis, biner_baca, v)\n    total["csv"] += a\n    total["json"] += b\n    total["biner"] += c\n    print(nama, "csv", a, "json", b, "biner", c)\nprint("jumlah kasus lolos dari", len(KASUS), total)\n'

A1 = """
def ukuran_csv(rows):
    baris = [",".join(str(v) for v in r) for r in rows]
    return len("\\n".join(baris).encode("utf-8"))
"""
A2 = """
def rasio_ukuran(a, b):
    if b == 0:
        return None
    return round(a / b, 3)
"""
A3 = """
def byte_dibaca(n_baris, n_kolom, byte_per_nilai, kolom_dibaca, tata_letak):
    if tata_letak == "baris":
        return n_baris * n_kolom * byte_per_nilai
    return n_baris * kolom_dibaca * byte_per_nilai
"""
A4 = """
def baca_csv_sederhana(teks):
    if not teks:
        return []
    return [baris.split(",") for baris in teks.split("\\n")]
"""
B1 = """
def tambah_default(rec, default):
    hasil = dict(default)
    hasil.update(rec)
    return hasil
"""
B2 = """
def ratakan(d, sep="."):
    hasil = {}
    for k, v in d.items():
        if isinstance(v, dict):
            for k2, v2 in ratakan(v, sep).items():
                hasil[k + sep + k2] = v2
        else:
            hasil[k] = v
    return hasil
"""
B3 = """
def galat_bulat(nilai, desimal):
    if not nilai:
        return None
    return round(max(abs(v - round(v, desimal)) for v in nilai), 6)
"""
B4 = """
def panjang_salah_baca(teks):
    return len(teks.encode("utf-8").decode("latin-1"))
"""
C1 = """
def format_terbaik(n_baris, n_kolom, kolom_dibaca):
    if n_kolom <= 0:
        return None
    return "kolom" if kolom_dibaca / n_kolom <= 0.5 else "baris"
"""
C2 = """
def kode_kategori(nilai):
    kamus = {}
    kode = []
    for v in nilai:
        if v not in kamus:
            kamus[v] = len(kamus)
        kode.append(kamus[v])
    return kamus, kode
"""
C3 = """
def partisi_dibaca(partisi, awal, akhir):
    return sum(1 for p in partisi if awal <= p <= akhir)
"""
C4 = """
def uji_bolak_balik(tulis, baca, nilai):
    try:
        kembali = baca(tulis(nilai))
    except Exception:
        return False
    return kembali == nilai and type(kembali) is type(nilai)
"""

l1 = lesson(
    "H2-02-1",
    "Format teks dan biner, tata letak baris dan kolom",
    35,
    [
        "Membandingkan ukuran CSV, JSON, dan biner tetap untuk tabel yang sama",
        "Menghitung byte yang dibaca pada tata letak baris dan kolom menurut jumlah kolom yang dipakai",
        "Mengenali apa yang hilang saat data melewati CSV",
        "Mengukur pengaruh susunan kolom dan pengodean kategori pada kompresi"
    ],
    [
        tb("Format adalah keputusan", "Data yang sama dapat disimpan dalam banyak format, dan pilihannya memengaruhi ukuran, kecepatan baca, dan apa yang bertahan saat data ditulis lalu dibaca kembali. Pelajaran ini membandingkan format teks seperti CSV dan JSON dengan format biner, dan membandingkan dua cara menata data: per baris dan per kolom. Semua angka diukur pada tabel simulasi agar pilihan tidak bergantung pada kebiasaan."),
        tb("Teks dan biner", "Format teks seperti CSV dan JSON dapat dibaca manusia dan dibuka dengan alat apa saja, tetapi boros: setiap angka ditulis sebagai deretan karakter. Format biner menyimpan angka dalam bentuk yang sama dengan memori, sehingga lebih ringkas dan lebih cepat dibaca mesin, tetapi perlu skema dan alat khusus untuk membukanya."),
        CC(X1, "Kode membuat tabel lima ribu baris dengan enam kolom: bilangan bulat, umur, kota, tarif, boolean, dan skor. Tabel itu ditulis sebagai CSV, JSON larik objek, JSON per baris, dan biner tetap dengan struct, lalu kode mencetak ukuran tiap format dalam byte.", "ukuran_format.py"),
        tb("Membaca ukuran", "CSV memakai sekitar seratus sembilan puluh ribu tiga ratus delapan byte, atau sekitar tiga puluh delapan byte per baris. JSON larik objek memakai sekitar empat ratus tujuh puluh lima ribu byte, sekitar dua koma lima kali CSV, dan JSON per baris sekitar dua koma empat tujuh kali. Biner tetap memakai tepat sembilan puluh lima ribu byte, setengah dari CSV."),
        tb("Mengapa JSON paling besar", "JSON menulis nama kolom di setiap baris. Tabel dengan enam kolom mengulang enam nama sebanyak lima ribu kali, dan pengulangan itu membuat ukurannya lebih dari dua kali CSV. Sebaliknya JSON unggul dalam kelenturan: tiap baris boleh punya kolom berbeda dan nilai bersarang, hal yang tidak mungkin pada CSV."),
        tb("Baris atau kolom", "Selain format, ada cara menata data di penyimpanan. Tata letak baris menyimpan seluruh nilai satu baris berdekatan, cocok untuk membaca atau menulis satu catatan lengkap. Tata letak kolom menyimpan seluruh nilai satu kolom berdekatan, cocok untuk menghitung agregat atas beberapa kolom dari tabel yang lebar."),
        CC(X2, "Kode memodelkan tabel seratus ribu baris dan dua puluh kolom dengan delapan byte per nilai, lalu menghitung berapa byte harus dibaca untuk membaca satu, dua, lima, sepuluh, dan dua puluh kolom pada tiap tata letak. Modelnya menghitung byte, bukan waktu, sehingga hasilnya tetap.", "baca_baris_kolom.py"),
        tb("Membaca byte dibaca", "Seluruh tabel berukuran enam belas juta byte. Pada tata letak baris, membaca satu kolom tetap membaca enam belas juta byte, karena nilai kolom itu tersebar di seluruh berkas. Pada tata letak kolom, membaca satu kolom hanya membaca delapan ratus ribu byte, yaitu nol koma nol lima dari seluruhnya. Untuk sepuluh kolom rasionya nol koma lima, dan untuk semua dua puluh kolom keduanya sama."),
        tb("Apa yang diajarkan model ini", "Keunggulan tata letak kolom sebanding dengan porsi kolom yang tidak dibaca. Pada tabel lebar dengan kueri agregat dua atau tiga kolom, penghematannya sangat besar. Pada kueri yang membaca semua kolom, seperti melatih model dengan semua fitur, atau mengambil satu catatan lengkap, tata letak baris tidak kalah dan sering lebih sederhana. Model ini menghitung byte saja; kecepatan nyata juga bergantung pada cache, kompresi, dan perangkat keras."),
        tb("Apa yang hilang di CSV", "CSV tidak menyimpan tipe. Semuanya teks, dan pembaca menebak tipenya. Penebakan itu menghilangkan informasi: angka nol di depan, perbedaan antara nilai kosong dan teks kosong, dan format tanggal yang ambigu."),
        CC(X3, "Kode menulis tiga baris ke CSV: kode pos dengan nol di depan, tanggal dalam dua format, nilai float dari nol koma satu ditambah nol koma dua, nilai kosong, teks berisi koma, kutip, dan baris baru, serta bilangan bulat sangat besar. Kode membaca kembali dan memeriksa apa yang tetap sama.", "csv_bolak_balik.py"),
        tb("Membaca hasil bolak balik", "Kode pos nol nol satu dua tiga dibaca sebagai bilangan menjadi seratus dua puluh tiga bila tipenya ditebak. Dua baris awal punya tanggal dalam format berbeda sehingga tidak dapat dibaca dengan satu aturan. Nilai kosong dan teks kosong sama sama menjadi teks kosong. Teks dengan koma, kutip, dan baris baru bertahan karena penulis CSV memberi kutip yang benar."),
        tb("Angka besar dan float", "Nilai nol koma satu ditambah nol koma dua tertulis dengan tujuh belas digit dan terbaca kembali tepat sama sebagai float. Bilangan bulat delapan belas digit tertulis lengkap, tetapi bila dibaca sebagai float menjadi tidak sama dengan aslinya, karena float tidak cukup presisi. Pelajarannya: tentukan tipe saat membaca, dan baca bilangan besar sebagai bilangan bulat atau teks."),
        tb("Kompresi dan susunan kolom", "Data yang disimpan juga biasanya dikompresi. Kompresi bekerja lebih baik bila nilai yang mirip berdekatan, sehingga susunan per kolom sering mengompresi lebih baik daripada per baris. Pengodean kategori sebagai angka kecil memperkuat efek itu."),
        CC(X4, "Kode menulis dua puluh ribu baris dalam dua susunan teks, per baris dan per kolom, dengan isi yang sama, lalu mengompresnya dengan zlib. Kode juga membandingkan kolom kota yang ditulis sebagai teks dengan kolom yang dikodekan sebagai satu byte per nilai.", "susunan_kompresi.py"),
        tb("Membaca kompresi", "Kedua susunan berukuran sama, sekitar enam ratus delapan puluh sembilan ribu byte. Susunan baris terkompresi menjadi sekitar dua ratus tiga puluh sembilan ribu, rasio nol koma tiga empat delapan, dan susunan kolom menjadi sekitar dua ratus empat belas ribu, rasio nol koma tiga satu satu. Kolom kota sebagai teks terkompresi sekitar sebelas ribu byte, sedangkan sebagai kode satu byte sekitar tujuh ribu seratus lima puluh."),
        tb("Besarnya keuntungan", "Keuntungan dari susunan kolom di sini sekitar empat poin rasio kompresi, nyata tetapi sederhana. Pengodean kategori memberi keuntungan lebih besar untuk kolom itu sendiri. Kolom id berurutan tetap berat, sekitar empat puluh tiga ribu byte setelah kompresi, karena angka berurutan tidak berulang. Format kolom biner khusus biasanya memakai pengodean yang lebih canggih untuk kolom seperti itu."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, kompresi hanya diukur dengan satu algoritma pada satu tingkat, model byte dibaca mengabaikan cache dan paralelisme, dan ukuran format bergantung pada isi tabel, misalnya panjang nama kolom dan kota."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih CSV untuk data yang tipenya penting; membaca kode pos atau nomor identitas sebagai bilangan; membaca bilangan besar sebagai float; dan memilih tata letak tanpa menghitung kolom yang dibaca kueri."),
        tb("Ringkasan pelajaran", "Format teks mudah dibuka tetapi boros dan tidak menyimpan tipe. JSON mengulang nama kolom dan kelenturannya mahal. Tata letak kolom menghemat sebanding porsi kolom yang tidak dibaca, dan susunan kolom serta pengodean kategori memperbaiki kompresi."),
        E("H2-02-1-ex1", "mudah", "Tulis fungsi `ukuran_csv(rows)` untuk daftar baris berupa daftar nilai. Gabungkan nilai tiap baris dengan koma setelah diubah ke teks, gabungkan baris dengan baris baru tanpa baris baru di akhir, dan kembalikan panjang dalam byte UTF delapan.", ST("ukuran_csv", "rows"), PX("""
assert ukuran_csv([[1, "a"], [22, "bc"]]) == 9
assert ukuran_csv([]) == 0
assert ukuran_csv([["café"]]) == 5
assert ukuran_csv([[1.5, True]]) == 8
"""), "Gabungkan dengan join lalu encode ke utf-8 dan ukur panjangnya.", X(A1)),
        E("H2-02-1-ex2", "mudah", "Tulis fungsi `rasio_ukuran(a, b)` yang mengembalikan `a / b` dibulatkan tiga desimal, atau `None` bila `b` nol.", ST("rasio_ukuran", "a, b"), PX("""
assert rasio_ukuran(50, 100) == 0.5
assert rasio_ukuran(1, 0) is None
assert rasio_ukuran(0, 5) == 0.0
assert rasio_ukuran(2, 3) == 0.667
"""), "Periksa pembagi nol lebih dulu.", X(A2)),
        E("H2-02-1-ex3", "sedang", "Tulis fungsi `byte_dibaca(n_baris, n_kolom, byte_per_nilai, kolom_dibaca, tata_letak)`. Untuk `\"baris\"` kembalikan `n_baris * n_kolom * byte_per_nilai`, dan untuk selain itu kembalikan `n_baris * kolom_dibaca * byte_per_nilai`.", ST("byte_dibaca", "n_baris, n_kolom, byte_per_nilai, kolom_dibaca, tata_letak"), PX("""
assert byte_dibaca(100, 10, 8, 2, "baris") == 8000
assert byte_dibaca(100, 10, 8, 2, "kolom") == 1600
assert byte_dibaca(0, 10, 8, 2, "kolom") == 0
assert byte_dibaca(10, 4, 4, 4, "kolom") == 160
"""), "Tata letak baris selalu membaca semua kolom.", X(A3)),
        E("H2-02-1-ex4", "menantang", "Tulis fungsi `baca_csv_sederhana(teks)` yang memecah teks menjadi baris dengan `\"\\n\"` dan tiap baris menjadi nilai dengan koma, tanpa penanganan kutip. Teks kosong menghasilkan daftar kosong. Semua nilai tetap berupa teks.", ST("baca_csv_sederhana", "teks"), PX("""
assert baca_csv_sederhana("a,b\\n1,2") == [["a", "b"], ["1", "2"]]
assert baca_csv_sederhana("") == []
assert baca_csv_sederhana("x") == [["x"]]
assert baca_csv_sederhana("a,,c") == [["a", "", "c"]]
"""), "Pecah dua kali: baris lalu nilai.", X(A4)),
    ],
    [
        M("Memilih CSV untuk data yang tipenya penting.", "Simpan skema tipe terpisah atau pakai format yang menyimpan tipe."),
        M("Membaca kode pos atau nomor identitas sebagai bilangan.", "Tentukan tipe teks saat membaca kolom pengenal."),
        M("Memilih tata letak tanpa menghitung kolom yang dibaca kueri.", "Hitung byte dibaca untuk pola kueri nyata sebelum memilih."),
    ],
    [
        Q("Mengapa JSON larik objek jauh lebih besar dari CSV pada contoh?", ["Nama kolom diulang di setiap baris", "JSON memakai biner", "CSV dikompresi otomatis", "JSON menghapus nilai"], 0, "Ukurannya sekitar dua koma lima kali CSV.", hint="Nama kolom."),
        Q("Berapa porsi byte dibaca bila satu dari dua puluh kolom dibaca pada tata letak kolom?", ["Sekitar nol koma nol lima dari seluruh tabel", "Seluruh tabel", "Setengah tabel", "Nol"], 0, "Delapan ratus ribu dari enam belas juta byte.", hint="Satu per dua puluh."),
        Q("Apa yang hilang saat kode pos nol nol satu dua tiga melewati CSV dan ditebak tipenya?", ["Angka nol di depan", "Seluruh nilai", "Tanda koma", "Nama kolom"], 0, "Nilai terbaca sebagai seratus dua puluh tiga.", hint="Nol."),
        Q("Mengapa susunan per kolom mengompresi lebih baik?", ["Nilai yang mirip berdekatan", "Ukuran mentah lebih kecil", "Ada lebih banyak kolom", "Tidak ada alasan"], 0, "Rasio kompresi turun dari sekitar nol koma tiga empat delapan ke nol koma tiga satu satu.", hint="Berdekatan."),
        Q("Mengapa bilangan bulat delapan belas digit bermasalah bila dibaca sebagai float?", ["Float tidak cukup presisi sehingga nilainya berubah", "Float terlalu kecil", "CSV melarangnya", "Python tidak mendukung"], 0, "Float yang dihasilkan tidak sama dengan nilai aslinya.", hint="Presisi."),
    ],
    [
        "Format teks mudah dibuka tetapi boros dan tidak menyimpan tipe.",
        "Tata letak kolom menghemat byte sebanding porsi kolom yang tidak dibaca.",
        "Baca kolom pengenal dan bilangan besar sebagai teks atau bilangan bulat.",
        "Susunan kolom dan pengodean kategori memperbaiki kompresi.",
    ],
    [],
)

l2 = lesson(
    "H2-02-2",
    "Skema, evolusi, presisi, bersarang, dan pengodean teks",
    35,
    [
        "Menunjukkan akibat perubahan skema pada pembaca tanpa nilai bawaan",
        "Mengukur galat penjumlahan akibat pembulatan teks dan batas presisi float",
        "Meratakan data bersarang dan mengukur kolom serta sel kosong yang dihasilkan",
        "Mengenali masalah pengodean seperti teks rusak, byte per karakter, dan BOM"
    ],
    [
        tb("Data berubah, pembaca belum", "Format memberi bentuk pada data hari ini, tetapi sistem berumur panjang dan skema berubah: kolom ditambah, nama diganti, tipe diperlebar. Pembaca lama dan pembaca baru hidup berdampingan selama berbulan bulan. Pelajaran ini mengukur empat sumber masalah yang tidak ketahuan sampai data rusak: evolusi skema, presisi angka, struktur bersarang, dan pengodean teks."),
        tb("Evolusi skema", "Bayangkan tiga versi catatan pengguna: versi pertama hanya punya id dan nama, versi kedua menambah surel, dan versi ketiga menambah tingkat keanggotaan. Data lama tidak berubah, jadi berkas yang sama memuat ketiga bentuk."),
        CC(Y1, "Kode membuat tiga ribu catatan dalam tiga versi skema, seribu per versi, lalu membaca semuanya dengan pembaca versi terbaru. Pembaca pertama mengakses kolom surel dan tingkat langsung, pembaca kedua memakai nilai bawaan untuk kolom yang tidak ada.", "evolusi_skema.py"),
        tb("Membaca evolusi", "Pembaca versi terbaru tanpa nilai bawaan gagal pada dua ribu dari tiga ribu catatan, karena kolom yang diminta tidak ada. Dengan nilai bawaan, kegagalannya nol. Porsi catatan yang punya surel hanya nol koma enam enam tujuh, dan yang punya tingkat hanya nol koma tiga tiga tiga, jadi sebagian besar nilai di kolom baru berasal dari bawaan, bukan data nyata."),
        tb("Aturan evolusi", "Aturan umumnya: menambah kolom opsional dengan nilai bawaan aman, sedangkan menghapus kolom atau mengubah tipenya merusak pembaca lama. Pembaca lama sebaiknya mengabaikan kolom yang tidak dikenal, dan nilai bawaan harus ditulis di skema, bukan tersebar di kode tiap pembaca. Nilai bawaan juga membuat angka palsu: fitur yang tampak terisi sebenarnya kosong, dan pelatihan harus tahu bedanya."),
        tb("Presisi angka", "Angka ditulis ke teks dengan jumlah desimal tertentu, dan pembulatan itu menumpuk. Galat per nilai kecil, tetapi galat jumlah bisa berarti bila banyak nilai dijumlahkan, apalagi bila pembulatannya berarah."),
        CC(Y2, "Kode membulatkan seratus ribu nilai tarif ke nol, satu, dua, empat, dan delapan desimal saat menulisnya sebagai teks, membaca kembali, lalu mencetak galat jumlah dan galat maksimum per nilai. Kode juga menunjukkan batas float tiga puluh dua bit dan hilangnya tambahan kecil pada bilangan sangat besar.", "presisi_teks.py"),
        tb("Membaca presisi", "Dengan nol desimal, galat jumlah sekitar minus enam puluh tujuh koma tiga sembilan dan galat per nilai maksimum hampir setengah. Dengan dua desimal, galat jumlah sekitar minus nol koma enam nol enam dua, dan dengan empat desimal sekitar minus nol koma nol nol satu tujuh. Dengan delapan desimal galat jumlah praktis nol. Panjang teks naik dari sekitar lima ratus tujuh puluh satu ribu ke satu juta empat ratus tujuh puluh satu ribu byte."),
        tb("Dua batas lain", "Float tiga puluh dua bit tidak menyimpan semua bilangan bulat: enam belas juta tujuh ratus tujuh puluh tujuh ribu dua ratus enam belas ditambah satu tetap sama. Pada float enam puluh empat bit, menambah satu pada sepuluh pangkat enam belas juga hilang, hasil pengurangannya nol, dan urutan penjumlahan dapat mengubah hasil: menjumlah dua tambahan kecil lebih dulu menghasilkan dua, sedangkan menambahkannya satu per satu menghasilkan nol."),
        tb("Menghadapi presisi", "Untuk uang, simpan satuan terkecil sebagai bilangan bulat, misalnya sen atau rupiah. Untuk agregat besar, jumlahkan dengan cara yang teliti dan simpan float dengan representasi penuh bila pembacaan harus tepat sama. Representasi penuh membutuhkan teks sekitar satu juta delapan ratus empat puluh enam ribu byte pada contoh, lebih dari dua kali ukuran dua desimal, harga yang harus disadari."),
        tb("Data bersarang", "JSON memungkinkan objek di dalam objek dan larik berisi panjang berbeda. Tabel tidak. Menjadikan data bersarang menjadi tabel butuh keputusan: meratakan objek menjadi kolom bernama bertingkat, dan memutuskan nasib larik."),
        CC(Y3, "Kode membuat tiga ribu catatan pengguna bersarang dengan alamat di dalam objek pengguna, nomor telepon yang hanya ada pada sepertiga catatan, dan larik klik berpanjang nol sampai lima. Kode meratakan objek menjadi kolom bertitik, menghitung porsi catatan yang punya tiap kolom, dan membandingkan dua cara menangani larik.", "ratakan_bersarang.py"),
        tb("Membaca perataan", "Setelah diratakan ada enam kolom, termasuk pengguna titik alamat titik kota dan pengguna titik telepon. Kolom telepon hanya ada pada nol koma tiga tiga tiga catatan. Larik klik berpanjang nol sampai lima dengan rata rata sekitar dua koma lima. Bila dipecah menjadi lima kolom tetap, sekitar nol koma empat sembilan sembilan sel kosong. Bila dipecah menjadi baris, tiga ribu catatan menjadi delapan ribu baris."),
        tb("Pilihan untuk larik", "Setiap pilihan punya harga. Kolom tetap menghasilkan banyak sel kosong dan memotong larik yang lebih panjang dari batas. Memecah larik menjadi baris mengubah satuan baris dari catatan menjadi klik, dan agregat per catatan harus dihitung ulang dengan hati hati, atau jumlah catatan terhitung berlebih. Menyimpan larik sebagai kolom bertipe larik dipakai format modern, tetapi tidak semua alat memahaminya."),
        tb("Pengodean teks", "Teks disimpan sebagai byte, dan aturan yang mengubah karakter menjadi byte disebut pengodean. UTF delapan adalah standar yang umum, memakai satu byte untuk huruf Latin dasar dan lebih banyak untuk karakter lain. Membaca teks dengan pengodean yang salah menghasilkan teks rusak yang tampak seperti serangkaian karakter aneh."),
        CC(Y4, "Kode menulis tujuh teks dalam UTF delapan, termasuk huruf beraksen, aksara Jepang dan Korea, dan campuran, lalu mencetak jumlah karakter dan byte, serta hasil membacanya secara keliru sebagai latin satu. Kode juga menunjukkan tanda urutan byte di awal berkas dan pemotongan byte di tengah karakter.", "pengodean_teks.py"),
        tb("Membaca pengodean", "Kata café punya empat karakter tetapi lima byte, dan bila dibaca sebagai latin satu menjadi cafÃ©. Teks Jepang tiga karakter memakai sembilan byte, jadi tiga kali lipat. Tiga dari tujuh teks tidak dapat ditulis dalam latin satu sama sekali. Tanda urutan byte membuat nama kolom pertama menjadi tidak sama dengan id, sampai dibaca dengan pengodean yang membuangnya. Memotong byte di tengah karakter menghasilkan karakter pengganti."),
        tb("Aturan pengodean", "Tetapkan UTF delapan sebagai pengodean standar, tuliskan di dokumentasi, dan nyatakan secara eksplisit saat membuka berkas. Batasan panjang yang dihitung dalam byte dan dalam karakter berbeda, jadi potong teks pada batas karakter. Berkas dari alat tertentu bisa membawa tanda urutan byte, dan pembaca yang tidak menyadarinya akan salah menamai kolom pertama."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, skema berubah hanya dengan menambah kolom, galat pembulatan bergantung pada sebaran tarif, dan contoh pengodean hanya memuat beberapa bahasa. Alat berbeda menangani nilai bawaan, bersarang, dan pengodean dengan cara berbeda."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: membaca data versi lama dengan pembaca versi baru tanpa nilai bawaan; membulatkan angka sebelum menjumlahkan; meratakan larik tanpa memeriksa perubahan satuan baris; dan membuka berkas teks tanpa menyatakan pengodean."),
        tb("Ringkasan pelajaran", "Skema berevolusi sehingga pembaca perlu nilai bawaan, pembulatan teks dan batas float memengaruhi jumlah, data bersarang harus diratakan dengan keputusan sadar, dan pengodean teks perlu dinyatakan eksplisit."),
        E("H2-02-2-ex1", "mudah", "Tulis fungsi `tambah_default(rec, default)` yang mengembalikan kamus baru berisi `default` yang ditimpa oleh `rec`. Jangan ubah kamus asli.", ST("tambah_default", "rec, default"), PX("""
assert tambah_default({"a": 1}, {"a": 0, "b": 2}) == {"a": 1, "b": 2}
assert tambah_default({}, {"b": 2}) == {"b": 2}
assert tambah_default({"c": 3}, {}) == {"c": 3}
d = {"a": 1}
tambah_default(d, {"b": 2})
assert d == {"a": 1}
"""), "Salin default lalu perbarui dengan rec.", X(B1)),
        E("H2-02-2-ex2", "sedang", "Tulis fungsi `ratakan(d, sep=\".\")` yang meratakan kamus bersarang menjadi kamus satu tingkat dengan kunci digabung dengan `sep`. Nilai bukan kamus dibiarkan. Kamus kosong di dalam menghilang.", ST("ratakan", "d, sep=\".\""), PX("""
assert ratakan({"a": {"b": 1, "c": {"d": 2}}, "e": 3}) == {"a.b": 1, "a.c.d": 2, "e": 3}
assert ratakan({}) == {}
assert ratakan({"a": {"b": 1}}, "_") == {"a_b": 1}
assert ratakan({"a": {}}) == {}
"""), "Panggil fungsi itu secara rekursif untuk nilai berupa kamus.", X(B2)),
        E("H2-02-2-ex3", "sedang", "Tulis fungsi `galat_bulat(nilai, desimal)` yang mengembalikan galat mutlak terbesar antara tiap nilai dan hasil `round(nilai, desimal)`, dibulatkan enam desimal. Kembalikan `None` bila daftar kosong.", ST("galat_bulat", "nilai, desimal"), PX("""
assert galat_bulat([1.234, 2.5], 1) == 0.034
assert galat_bulat([], 2) is None
assert galat_bulat([1.0], 2) == 0.0
assert galat_bulat([0.123456], 3) == 0.000456
"""), "Hitung selisih mutlak tiap nilai lalu ambil yang terbesar.", X(B3)),
        E("H2-02-2-ex4", "menantang", "Tulis fungsi `panjang_salah_baca(teks)` yang mengodekan teks ke UTF delapan, mendekode byte itu sebagai `latin-1`, lalu mengembalikan panjang hasilnya.", ST("panjang_salah_baca", "teks"), PX("""
assert panjang_salah_baca("café") == 5
assert panjang_salah_baca("abc") == 3
assert panjang_salah_baca("日本") == 6
assert panjang_salah_baca("") == 0
"""), "Panjang hasil sama dengan jumlah byte UTF delapan.", X(B4)),
    ],
    [
        M("Membaca data versi lama dengan pembaca versi baru tanpa nilai bawaan.", "Tulis nilai bawaan di skema dan abaikan kolom yang tidak dikenal."),
        M("Membulatkan angka sebelum menjumlahkan.", "Jumlahkan dengan presisi penuh dan bulatkan hanya untuk tampilan, atau simpan satuan terkecil sebagai bilangan bulat."),
        M("Membuka berkas teks tanpa menyatakan pengodean.", "Nyatakan UTF delapan dan tangani tanda urutan byte."),
    ],
    [
        Q("Mengapa pembaca versi terbaru gagal pada dua ribu catatan?", ["Kolom yang diminta tidak ada pada versi lama", "Data terlalu besar", "Kolom id rusak", "Nilai bawaan terlalu banyak"], 0, "Dua dari tiga versi tidak memiliki kolom tingkat.", hint="Kolom baru."),
        Q("Apa yang terjadi pada galat jumlah bila nilai dibulatkan ke nol desimal pada contoh?", ["Galat jumlah sekitar minus enam puluh tujuh", "Galat nol", "Galat positif besar", "Tidak terukur"], 0, "Galat per nilai maksimum hampir setengah.", hint="Desimal."),
        Q("Berapa sel kosong bila larik klik dipecah menjadi lima kolom tetap pada contoh?", ["Sekitar nol koma empat sembilan sembilan", "Nol", "Semua", "Sepersepuluh"], 0, "Rata rata panjang larik sekitar dua koma lima dari lima.", hint="Setengah."),
        Q("Mengapa kata café punya lima byte padahal empat karakter?", ["Huruf beraksen memakai dua byte dalam UTF delapan", "Spasi tersembunyi", "Salah ketik", "Pengodean ASCII"], 0, "Karakter beraksen memakai dua byte, huruf Latin dasar satu.", hint="Aksen."),
        Q("Apa akibat tanda urutan byte di awal berkas CSV?", ["Nama kolom pertama tidak sama dengan yang diharapkan", "Berkas tidak bisa dibuka", "Baris hilang", "Tidak ada akibat"], 0, "Kolom pertama terbaca dengan karakter tambahan di depan.", hint="Awal berkas."),
    ],
    [
        "Skema berevolusi, jadi pembaca perlu nilai bawaan dan nilai bawaan harus dibedakan dari data nyata.",
        "Pembulatan teks dan batas float memengaruhi jumlah, jadi simpan uang sebagai bilangan bulat.",
        "Meratakan data bersarang adalah keputusan dengan harga, terutama untuk larik.",
        "Nyatakan UTF delapan secara eksplisit dan waspadai tanda urutan byte.",
    ],
    [],
)

l3 = lesson(
    "H2-02-3",
    "Memilih format menurut pola akses dan menguji bolak balik",
    35,
    [
        "Memilih tata letak dari porsi kolom yang dibaca oleh pola kueri",
        "Mengukur ukuran dan kompresi pengodean kamus pada berbagai jumlah nilai berbeda",
        "Menghitung kompromi ukuran partisi antara byte yang dibaca dan overhead berkas",
        "Menyusun uji bolak balik yang memeriksa nilai dan tipe untuk tiap format"
    ],
    [
        tb("Memilih dari pola akses", "Tidak ada format terbaik secara umum. Pilihan yang masuk akal bergantung pada cara data dibaca: seberapa sering, kolom mana, rentang apa, dan oleh siapa. Pelajaran ini menutup modul dengan empat keputusan praktis: tata letak, pengodean kategori, partisi, dan pengujian bahwa data bertahan melewati format yang dipilih."),
        tb("Tata letak menurut kueri", "Dari pelajaran pertama, tata letak kolom unggul ketika kueri membaca sebagian kecil kolom dari tabel lebar, dan tata letak baris cukup ketika kueri membaca hampir semua kolom atau satu catatan lengkap. Keputusan ini dapat ditulis sebagai fungsi sederhana yang membandingkan byte dibaca."),
        CC(Z1, "Kode menghitung byte dibaca pada kedua tata letak untuk empat pola kueri: agregat dua kolom dari tabel seratus kolom, ambil satu catatan lengkap, latih model dengan semua kolom, dan laporan sepuluh kolom dari tiga puluh.", "pilih_tata_letak.py"),
        tb("Membaca pilihan", "Untuk agregat dua kolom dari seratus kolom pada sepuluh juta baris, tata letak kolom menghemat sekitar nol koma sembilan delapan dari byte dibaca. Untuk laporan sepuluh kolom dari tiga puluh, penghematannya sekitar nol koma enam enam tujuh. Untuk mengambil satu catatan lengkap dan melatih model dengan semua kolom, kedua tata letak membaca byte yang sama sehingga penghematannya nol."),
        tb("Campuran pola", "Sistem nyata biasanya melayani campuran pola, misalnya laporan agregat dan pengambilan satu catatan. Pilihan umum adalah menyimpan salinan analitik dalam tata letak kolom untuk laporan dan pelatihan, serta basis data transaksi dalam tata letak baris untuk pengambilan satu catatan. Dua salinan berarti dua tempat yang harus dijaga konsisten."),
        tb("Pengodean kamus", "Kolom kategori berisi teks berulang. Pengodean kamus menyimpan daftar nilai unik sekali, lalu mengganti tiap nilai dengan nomornya. Keuntungannya bergantung pada jumlah nilai berbeda dan panjang teksnya."),
        CC(Z2, "Kode membuat kolom kategori lima puluh ribu baris dengan jumlah nilai berbeda lima, lima puluh, seribu, dan dua puluh ribu. Untuk tiap kolom, kode membandingkan ukuran teks mentah, ukuran kode ditambah kamus, dan ukuran terkompresi dari teks dan dari kode.", "pengodean_kamus.py"),
        tb("Membaca pengodean", "Untuk lima nilai berbeda, teks berukuran sekitar delapan ratus lima puluh ribu byte, sedangkan kode ditambah kamus hanya sekitar lima puluh ribu. Setelah kompresi, teks menjadi sekitar tiga puluh ribu dan kode sekitar tujuh belas ribu lima ratus. Untuk seribu nilai berbeda, kode menjadi dua byte per nilai, dan hasil terkompresi kode sekitar tujuh puluh enam ribu lawan seratus delapan ribu untuk teks."),
        tb("Ketika keuntungan hilang", "Pada sekitar delapan belas ribu nilai berbeda dari lima puluh ribu baris, kamus sendiri besar. Ukuran kode ditambah kamus sekitar empat ratus tujuh puluh lima ribu, jauh lebih kecil dari teks mentah, tetapi setelah kompresi teks sekitar seratus empat puluh satu ribu dan kode ditambah kamus sekitar seratus empat puluh dua ribu, praktis sama. Kompresi umum sudah mengurus pengulangan, sehingga pengodean kamus yang paling berguna untuk kolom dengan sedikit nilai berbeda dan untuk pemrosesan, karena membandingkan angka lebih cepat daripada teks."),
        tb("Partisi", "Data besar sering dipecah menjadi berkas per tanggal supaya kueri rentang tanggal hanya membuka berkas yang perlu. Ukuran partisi menimbulkan kompromi: partisi kecil menghemat byte yang dibaca tetapi membanyakkan berkas, dan tiap berkas punya biaya tetap untuk dibuka."),
        CC(Z3, "Kode memodelkan satu tahun data dengan lima puluh ribu baris per hari dan seratus byte per baris. Untuk partisi satu, tujuh, tiga puluh, dan tiga ratus enam puluh lima hari, kode menghitung berkas yang dibuka, byte yang dibaca, dan total biaya dengan overhead setara satu juta byte per berkas, untuk kueri satu hari dan tujuh hari.", "ukuran_partisi.py"),
        tb("Membaca partisi", "Untuk kueri satu hari, partisi satu hari membaca lima juta byte ditambah satu juta overhead, total enam juta. Partisi tujuh hari membaca tiga puluh lima juta, partisi tiga puluh hari seratus lima puluh juta, dan satu berkas tahunan satu koma delapan dua lima miliar byte. Untuk kueri tujuh hari, partisi satu hari membuka tujuh berkas dengan total empat puluh dua juta, lebih mahal dari partisi tujuh hari yang total tiga puluh enam juta."),
        tb("Jumlah berkas", "Partisi satu hari menghasilkan tiga ratus enam puluh lima berkas per tahun, partisi tujuh hari lima puluh tiga, partisi tiga puluh hari tiga belas, dan satu berkas untuk partisi tahunan. Partisi harian terbaik untuk kueri satu hari tetapi tidak untuk rentang yang lebih lebar, dan jumlah berkas yang banyak membebani penyimpanan dan metadata. Overhead satu juta byte per berkas adalah angka karangan; nilai nyata bergantung pada sistem."),
        tb("Uji bolak balik", "Apa pun formatnya, ada satu uji yang menangkap banyak masalah: tulis nilai, baca kembali, dan bandingkan nilai serta tipenya. Uji ini dijalankan untuk kasus tepi seperti bilangan besar, teks kosong, nilai kosong, aksara non Latin, dan daftar."),
        CC(Z4, "Kode menguji sepuluh nilai, ditambah satu bilangan di luar enam puluh empat bit, melewati tiga format: CSV yang semuanya teks, JSON, dan biner bertanda tipe sederhana yang hanya mendukung kosong, boolean, bilangan bulat enam puluh empat bit, float, dan teks. Sebuah nilai lolos bila nilai dan tipenya sama setelah tulis lalu baca.", "uji_format.py"),
        tb("Membaca uji", "Dari sebelas kasus, CSV lolos tiga, yaitu hanya teks, teks unicode, dan string kosong, karena semua yang lain kembali sebagai teks. JSON lolos semuanya di Python, termasuk daftar dan bilangan sangat besar. Biner bertanda tipe lolos sembilan, dan gagal pada daftar dan bilangan di luar enam puluh empat bit."),
        tb("Hati hati dengan lolos", "Lolosnya JSON pada bilangan sangat besar hanya berlaku di Python. Pembaca JSON di bahasa lain sering membaca semua angka sebagai float, dan bilangan besar kehilangan presisi di sana. Uji bolak balik harus dijalankan memakai pembaca dan penulis yang sungguh dipakai sistem, bukan yang paling nyaman."),
        tb("Menjadikan uji bagian dari sistem", "Simpan kumpulan kasus tepi bersama kode, jalankan setiap kali format, pustaka, atau skema berubah, dan tambahkan kasus baru setiap kali ada data rusak di produksi. Uji yang tumbuh dari kegagalan nyata menangkap kegagalan yang paling mungkin terulang."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, model byte dan overhead berkas adalah karangan, dan format biner yang diuji adalah rancangan sederhana buatan sendiri, bukan format produksi seperti Parquet atau Avro."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memilih tata letak tanpa melihat pola kueri; mengodekan kategori berkardinalitas tinggi dan mengira pasti menghemat; membuat partisi terlalu kecil sehingga berkas membludak; dan tidak menguji bolak balik pada kasus tepi."),
        tb("Ringkasan pelajaran", "Pilih tata letak dari porsi kolom yang dibaca, pakai pengodean kamus untuk kolom bernilai sedikit, atur ukuran partisi dengan menimbang byte dan jumlah berkas, dan uji bolak balik pada kasus tepi dengan nilai serta tipe."),
        E("H2-02-3-ex1", "mudah", "Tulis fungsi `format_terbaik(n_baris, n_kolom, kolom_dibaca)` yang mengembalikan `\"kolom\"` bila `kolom_dibaca / n_kolom` paling besar nol koma lima, dan `\"baris\"` bila lebih besar. Kembalikan `None` bila `n_kolom` nol atau kurang.", ST("format_terbaik", "n_baris, n_kolom, kolom_dibaca"), PX("""
assert format_terbaik(100, 20, 2) == "kolom"
assert format_terbaik(100, 20, 10) == "kolom"
assert format_terbaik(100, 20, 11) == "baris"
assert format_terbaik(100, 0, 0) is None
"""), "Hitung porsi kolom yang dibaca dan bandingkan dengan setengah.", X(C1)),
        E("H2-02-3-ex2", "sedang", "Tulis fungsi `kode_kategori(nilai)` yang mengembalikan pasangan `(kamus, kode)`. Kamus memetakan tiap nilai unik ke nomor sesuai urutan kemunculan pertama dimulai dari nol, dan kode adalah daftar nomor tiap elemen.", ST("kode_kategori", "nilai"), PX("""
assert kode_kategori(["b", "a", "b", "c"]) == ({"b": 0, "a": 1, "c": 2}, [0, 1, 0, 2])
assert kode_kategori([]) == ({}, [])
assert kode_kategori([1, 1]) == ({1: 0}, [0, 0])
assert kode_kategori(["x"])[1] == [0]
"""), "Tambahkan nilai ke kamus hanya saat belum ada.", X(C2)),
        E("H2-02-3-ex3", "sedang", "Tulis fungsi `partisi_dibaca(partisi, awal, akhir)` yang menghitung berapa elemen `partisi` berada dalam rentang `awal` sampai `akhir` termasuk kedua ujung.", ST("partisi_dibaca", "partisi, awal, akhir"), PX("""
assert partisi_dibaca([1, 2, 3, 4, 5], 2, 4) == 3
assert partisi_dibaca([], 1, 2) == 0
assert partisi_dibaca([1], 2, 3) == 0
assert partisi_dibaca([5], 5, 5) == 1
"""), "Hitung elemen yang memenuhi awal <= p <= akhir.", X(C3)),
        E("H2-02-3-ex4", "menantang", "Tulis fungsi `uji_bolak_balik(tulis, baca, nilai)` yang menjalankan `baca(tulis(nilai))` dan mengembalikan `True` hanya bila hasilnya sama dengan `nilai` dan bertipe sama persis. Bila terjadi galat apa pun kembalikan `False`.", ST("uji_bolak_balik", "tulis, baca, nilai"), PX("""
import json
assert uji_bolak_balik(json.dumps, json.loads, [1, 2]) is True
assert uji_bolak_balik(str, int, 5) is True
assert uji_bolak_balik(str, float, 1.5) is True
assert uji_bolak_balik(lambda v: 1 / 0, int, 1) is False
assert uji_bolak_balik(lambda v: v, lambda v: v, True) is True
assert uji_bolak_balik(str, int, True) is False
"""), "Tangkap galat dan bandingkan nilai serta tipe dengan type.", X(C4)),
    ],
    [
        M("Memilih tata letak tanpa melihat pola kueri.", "Hitung byte dibaca untuk tiap pola kueri sebelum memilih."),
        M("Mengodekan kategori berkardinalitas tinggi dan mengira pasti menghemat.", "Bandingkan ukuran terkompresi dengan dan tanpa pengodean."),
        M("Tidak menguji bolak balik pada kasus tepi.", "Simpan kumpulan kasus tepi dan jalankan setiap kali format atau pustaka berubah."),
    ],
    [
        Q("Berapa penghematan byte dibaca tata letak kolom untuk agregat dua kolom dari seratus kolom?", ["Sekitar nol koma sembilan delapan", "Nol", "Setengah", "Sepersepuluh"], 0, "Dua kolom dari seratus kolom dibaca pada tata letak kolom.", hint="Dua per seratus."),
        Q("Mengapa pengodean kamus tidak lagi menguntungkan pada sekitar delapan belas ribu nilai berbeda setelah kompresi?", ["Kamus besar dan kompresi umum sudah mengurus pengulangan", "Kamus selalu terlalu kecil", "Kode terlalu pendek", "Teks lebih ringkas"], 0, "Teks terkompresi sekitar seratus empat puluh satu ribu lawan seratus empat puluh dua ribu.", hint="Hampir sama."),
        Q("Mengapa partisi harian lebih mahal untuk kueri tujuh hari pada contoh?", ["Tujuh berkas dibuka dan masing masing punya overhead", "Byte dibaca lebih banyak", "Datanya lebih besar", "Kuerinya salah"], 0, "Totalnya empat puluh dua juta lawan tiga puluh enam juta untuk partisi tujuh hari.", hint="Overhead."),
        Q("Mengapa CSV hanya lolos tiga dari sebelas kasus bolak balik?", ["Semua nilai kembali sebagai teks", "CSV tidak bisa ditulis", "Teks kosong rusak", "Unicode tidak didukung"], 0, "Hanya nilai yang memang teks yang bertahan sebagai tipe yang sama.", hint="Tipe."),
        Q("Mengapa lolosnya JSON pada bilangan sangat besar tidak boleh dianggap umum?", ["Pembaca bahasa lain sering membaca angka sebagai float", "JSON melarang bilangan besar", "Python salah", "Angkanya terlalu kecil"], 0, "Uji harus memakai pembaca yang sungguh dipakai sistem.", hint="Pembaca lain."),
    ],
    [
        "Pilih tata letak dari porsi kolom yang dibaca kueri.",
        "Pengodean kamus menguntungkan untuk kolom dengan sedikit nilai berbeda.",
        "Ukuran partisi menimbang byte dibaca dan jumlah berkas.",
        "Uji bolak balik pada kasus tepi dengan nilai dan tipe menangkap banyak masalah format.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 2"}]
write_module("H2", 2, "Format data", 105, [
    "Membandingkan ukuran format teks dan biner serta tata letak baris dan kolom dengan angka",
    "Mengukur akibat evolusi skema, presisi angka, struktur bersarang, dan pengodean teks",
    "Memilih format menurut pola akses dan menguji bolak balik pada kasus tepi"
], [l1, l2, l3], video, REF)
