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

X1 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\npel, pes = buat_data()\ndb = sqlite3.connect(":memory:")\ndb.execute("create table pelanggan(id integer primary key, nama text, kota text, surel text)")\ndb.execute("create table pesanan(id integer primary key, pelanggan_id integer, total integer)")\ndb.executemany("insert into pelanggan values (?,?,?,?)", pel)\ndb.executemany("insert into pesanan values (?,?,?)", pes)\nlebar = db.execute("select p.id, p.pelanggan_id, p.total, c.nama, c.kota, c.surel from pesanan p join pelanggan c on c.id = p.pelanggan_id").fetchall()\ndef ukuran(baris):\n    return sum(len(",".join(str(v) for v in b)) + 1 for b in baris)\nprint("lima ratus pelanggan, lima ribu pesanan")\nprint("bentuk normal: baris pelanggan", len(pel), "baris pesanan", len(pes), "ukuran teks", ukuran(pel) + ukuran(pes))\nprint("bentuk lebar satu tabel: baris", len(lebar), "ukuran teks", ukuran(lebar))\nprint("rasio ukuran lebar terhadap normal", round(ukuran(lebar) / (ukuran(pel) + ukuran(pes)), 3))\nsampel = pes[0][1]\nn_baris = db.execute("select count(*) from pesanan where pelanggan_id = ?", (sampel,)).fetchone()[0]\nprint("pelanggan", sampel, "punya", n_baris, "pesanan")\nprint("mengganti kota satu pelanggan: baris yang diubah di bentuk normal 1, di bentuk lebar", n_baris)\nrata = np.mean([db.execute("select count(*) from pesanan where pelanggan_id = ?", (i,)).fetchone()[0] for i in range(len(pel))])\nprint("rata rata baris yang diubah di bentuk lebar per pelanggan", round(float(rata), 2))\n'
X2 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\npel, pes = buat_data(1000, 20000)\ndef nested(kiri, kanan):\n    op = 0\n    out = []\n    for p in kiri:\n        for c in kanan:\n            op += 1\n            if p[1] == c[0]:\n                out.append((p[0], c[1]))\n    return out, op\ndef hash_join(kiri, kanan):\n    op = 0\n    idx = {}\n    for c in kanan:\n        op += 1\n        idx[c[0]] = c\n    out = []\n    for p in kiri:\n        op += 1\n        c = idx.get(p[1])\n        if c is not None:\n            out.append((p[0], c[1]))\n    return out, op\na, oa = nested(pes[:2000], pel)\nb, ob = hash_join(pes[:2000], pel)\nprint("gabung dua ribu pesanan dengan seribu pelanggan")\nprint("hasil sama", a == b, "baris hasil", len(a))\nprint("operasi perbandingan gelung bersarang", oa, "gabung hash", ob, "rasio", round(oa / ob, 1))\nfor n in (1000, 10000, 100000):\n    m = 1000\n    print("n", n, "m", m, "gelung bersarang", n * m, "gabung hash", n + m)\n'
X3 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\npel, pes = buat_data(100, 1000)\ndef siapkan(fk):\n    db = sqlite3.connect(":memory:")\n    db.execute("pragma foreign_keys = " + ("on" if fk else "off"))\n    db.execute("create table pelanggan(id integer primary key, nama text, kota text, surel text)")\n    db.execute("create table pesanan(id integer primary key, pelanggan_id integer references pelanggan(id), total integer)")\n    db.executemany("insert into pelanggan values (?,?,?,?)", pel)\n    db.executemany("insert into pesanan values (?,?,?)", pes)\n    return db\nfor fk in (False, True):\n    db = siapkan(fk)\n    ditolak = 0\n    for j in range(5):\n        try:\n            db.execute("insert into pesanan values (?,?,?)", (10000 + j, 9000 + j, 1000))\n        except sqlite3.IntegrityError:\n            ditolak += 1\n    yatim = db.execute("select count(*) from pesanan where pelanggan_id not in (select id from pelanggan)").fetchone()[0]\n    print("kunci asing", "aktif" if fk else "mati", "penyisipan ditolak", ditolak, "pesanan yatim", yatim)\ndb = siapkan(False)\ndb.execute("delete from pelanggan where id = 3")\nn_yatim = db.execute("select count(*) from pesanan where pelanggan_id not in (select id from pelanggan)").fetchone()[0]\nprint("menghapus satu pelanggan pada basis tanpa kunci asing menyisakan", n_yatim, "pesanan yatim")\n'
X4 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\ndb = sqlite3.connect(":memory:")\ndb.execute("create table pesanan(id integer primary key, total integer)")\ndb.execute("create table butir(id integer primary key, pesanan_id integer, produk text, harga integer)")\nr = np.random.default_rng(3)\ntot = {}\nfor j in range(1000):\n    k = int(r.integers(1, 6))\n    t = 0\n    for q in range(k):\n        h = int(r.integers(5, 100)) * 1000\n        db.execute("insert into butir(pesanan_id, produk, harga) values (?,?,?)", (j, "p" + str(q), h))\n        t += h\n    db.execute("insert into pesanan values (?,?)", (j, t))\nbenar = db.execute("select sum(total) from pesanan").fetchone()[0]\nsalah = db.execute("select sum(p.total) from pesanan p join butir b on b.pesanan_id = p.id").fetchone()[0]\nbenar_b = db.execute("select sum(harga) from butir").fetchone()[0]\nprint("seribu pesanan dengan satu sampai lima butir")\nprint("jumlah total pesanan yang benar", benar, "jumlah butir", benar_b, "sama", benar == benar_b)\nprint("jumlah total pesanan setelah digabung dengan butir", salah, "lipat", round(salah / benar, 3))\nprint("jumlah baris tergabung", db.execute("select count(*) from pesanan p join butir b on b.pesanan_id = p.id").fetchone()[0])\nbenar2 = db.execute("select sum(t) from (select distinct p.id, p.total as t from pesanan p join butir b on b.pesanan_id = p.id)").fetchone()[0]\nprint("setelah mengambil pesanan unik jumlahnya", benar2)\n'
Y1 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\npel, pes = buat_data(300, 3000)\ndok = {}\nfor p in pel:\n    dok[p[0]] = {"nama": p[1], "kota": p[2], "pesanan": []}\nfor o in pes:\n    dok[o[1]]["pesanan"].append({"id": o[0], "total": o[2]})\nbytes_dok = len(json.dumps(dok).encode())\npesanan_per = [len(v["pesanan"]) for v in dok.values()]\nprint("tiga ratus dokumen pelanggan dengan pesanan tertanam")\nprint("ukuran json", bytes_dok, "rata rata pesanan per pelanggan", round(float(np.mean(pesanan_per)), 2), "maksimum", max(pesanan_per))\nsampel = 17\nd = dok[sampel]\nprint("pelanggan", sampel, "dokumen memuat", len(d["pesanan"]), "pesanan dalam satu bacaan")\nsemua_total = sum(o["total"] for v in dok.values() for o in v["pesanan"])\nprint("total semua pesanan dari dokumen", semua_total, "dari tabel", sum(o[2] for o in pes))\nprint("mencari satu pesanan menurut id tanpa mengetahui pelanggannya: memindai", sum(len(v["pesanan"]) for v in dok.values()), "pesanan dalam dokumen, atau 1 pencarian di tabel berindeks")\npelanggan_baru = max(pesanan_per)\nprint("dokumen terbesar memuat", pelanggan_baru, "pesanan dan membengkak setiap pesanan baru")\n'
Y2 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\nr = np.random.default_rng(5)\nn = 20000\nbaris = []\nfor i in range(n):\n    d = {"id": i, "umur": int(r.integers(18, 70)), "tarif": float(round(r.lognormal(9.5, 0.5), 2))}\n    u = r.random()\n    if u < 0.04:\n        d["umur"] = str(d["umur"])\n    elif u < 0.06:\n        d["umur"] = None\n    elif u < 0.07:\n        d["umur"] = float(d["umur"]) + 0.5\n    if r.random() < 0.03:\n        d["tarif"] = "Rp" + str(int(d["tarif"]))\n    baris.append(d)\nteks = [json.dumps(d) for d in baris]\nprint("dua puluh ribu baris JSON per baris, dibaca tanpa skema")\ndibaca = [json.loads(t) for t in teks]\nfrom collections import Counter\nfor k in ("umur", "tarif"):\n    c = Counter(type(d[k]).__name__ for d in dibaca)\n    print("kolom", k, dict(sorted(c.items())))\ngagal = 0\nfor d in dibaca:\n    try:\n        d["umur"] + 1\n    except TypeError:\n        gagal += 1\nprint("baris yang membuat penjumlahan umur gagal dengan galat", gagal, "porsi", round(gagal / n, 4))\ndiam = sum(1 for d in dibaca if isinstance(d["tarif"], str))\nprint("baris yang tarifnya teks: dikalikan dua tidak memicu galat tetapi menghasilkan teks berulang, jumlah", diam, "contoh", repr(("Rp100" * 2)))\ndef validasi(d):\n    return isinstance(d["umur"], int) and isinstance(d["tarif"], float)\ntolak = sum(1 for d in dibaca if not validasi(d))\nprint("skema saat tulis akan menolak", tolak, "baris di pintu masuk, bukan menemukannya saat membaca")\n'
Y3 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\nr = np.random.default_rng(7)\nn = 2000\nteman = {i: set() for i in range(n)}\nfor i in range(n):\n    for j in r.integers(0, n, 8):\n        j = int(j)\n        if j != i:\n            teman[i].add(j)\n            teman[j].add(i)\ndef dua_langkah(a):\n    op = 0\n    langsung = teman[a]\n    hasil = set()\n    for b in langsung:\n        for c in teman[b]:\n            op += 1\n            if c != a and c not in langsung:\n                hasil.add(c)\n    return hasil, op\ndb = sqlite3.connect(":memory:")\ndb.execute("create table sisi(a integer, b integer)")\ndb.executemany("insert into sisi values (?,?)", [(i, j) for i in teman for j in teman[i]])\ndb.execute("create index ia on sisi(a)")\na = 5\nhasil, op = dua_langkah(a)\nsql = db.execute("select count(distinct s2.b) from sisi s1 join sisi s2 on s2.a = s1.b where s1.a = ? and s2.b != ? and s2.b not in (select b from sisi where a = ?)", (a, a, a)).fetchone()[0]\nprint("dua ribu orang, rata rata teman", round(float(np.mean([len(v) for v in teman.values()])), 2))\nprint("teman langsung orang", a, ":", len(teman[a]), "teman dari teman yang bukan teman langsung", len(hasil), "dari sql", sql, "sama", len(hasil) == sql, "langkah daftar tetangga", op)\nfor a in (5, 50, 500):\n    h, op = dua_langkah(a)\n    print("orang", a, "teman", len(teman[a]), "dua langkah", len(h), "langkah", op)\njangkauan = {5}\nbatas = {5}\nfor langkah in range(1, 6):\n    baru = set()\n    for u in batas:\n        baru |= teman[u]\n    batas = baru - jangkauan\n    jangkauan |= baru\n    print("setelah", langkah, "langkah orang yang terjangkau dari orang 5", len(jangkauan), "dari", n)\n'
Y4 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\nr = np.random.default_rng(9)\ntag_all = ["baru", "diskon", "populer", "terbatas", "hemat", "premium"]\nn = 5000\nitem_tags = {i: sorted(set(tag_all[int(k)] for k in r.integers(0, 6, int(r.integers(1, 4))))) for i in range(n)}\ndb = sqlite3.connect(":memory:")\ndb.execute("create table item_larik(id integer primary key, tags text)")\ndb.execute("create table item_tag(item_id integer, tag text)")\ndb.execute("create index it on item_tag(tag)")\nfor i, t in item_tags.items():\n    db.execute("insert into item_larik values (?,?)", (i, ",".join(t)))\n    for x in t:\n        db.execute("insert into item_tag values (?,?)", (i, x))\na = db.execute("select count(*) from item_larik where tags like \'%diskon%\'").fetchone()[0]\nb = db.execute("select count(distinct item_id) from item_tag where tag = \'diskon\'").fetchone()[0]\nprint("lima ribu butir dengan satu sampai tiga tag dari enam tag")\nprint("butir bertag diskon dari kolom larik", a, "dari tabel penghubung", b, "sama", a == b)\nprint("pola like bisa salah bila nama tag saling memuat: contoh tag hemat dan hemat sekali")\ndb.execute("insert into item_larik values (99999, \'hemat sekali\')")\nprint("butir bertag hemat dari larik setelah menambah tag hemat sekali", db.execute("select count(*) from item_larik where tags like \'%hemat%\'").fetchone()[0], "dari tabel penghubung", db.execute("select count(distinct item_id) from item_tag where tag = \'hemat\'").fetchone()[0])\nprint("baris tabel penghubung", db.execute("select count(*) from item_tag").fetchone()[0], "baris tabel larik", n)\nprint("rata rata tag per butir", round(sum(len(v) for v in item_tags.values()) / n, 2))\n'
Z1 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\nn = 100000\nr = np.random.default_rng(11)\nkunci = r.permutation(n)\nprint("seratus ribu baris, biaya penulisan dan pembacaan menurut jumlah indeks")\nfor k in (0, 1, 3, 6):\n    tulis_per_baris = 1 + k\n    print("indeks", k, "penulisan per baris", tulis_per_baris, "total penulisan untuk sisipan", n * tulis_per_baris)\nprint("pencarian satu baris menurut kunci: tanpa indeks memindai rata rata", n // 2, "baris, dengan indeks sekitar", int(math.log2(n)) + 1, "langkah")\nprint("agregat atas satu kolom memindai", n, "baris di tabel baris, tidak terbantu indeks kecuali indeks mencakup kolom itu")\nprint("rasio pencarian tanpa indeks terhadap dengan indeks", round((n // 2) / (int(math.log2(n)) + 1)))\n'
Z2 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\nr = np.random.default_rng(13)\nn = 10000\nbentuk = []\nfor i in range(n):\n    u = r.random()\n    if u < 0.70:\n        bentuk.append("2026-03-04 10:15:%02d INFO user=%d aksi=beli total=%d" % (i % 60, i, int(r.integers(1, 100)) * 1000))\n    elif u < 0.88:\n        bentuk.append("2026-03-04T10:15:%02dZ [WARN] user %d gagal login" % (i % 60, i))\n    elif u < 0.95:\n        bentuk.append("{\\"waktu\\": \\"2026-03-04\\", \\"user\\": %d, \\"aksi\\": \\"klik\\"}" % i)\n    else:\n        bentuk.append("???" + str(i))\npola = {\n    "format A": re.compile(r"^(\\d{4}-\\d{2}-\\d{2}) (\\d{2}:\\d{2}:\\d{2}) (\\w+) user=(\\d+) aksi=(\\w+) total=(\\d+)$"),\n    "format B": re.compile(r"^(\\S+) \\[(\\w+)\\] user (\\d+) (.+)$"),\n}\ncocok = {k: 0 for k in pola}\ntak = 0\nfor b in bentuk:\n    ok = False\n    for k, p in pola.items():\n        if p.match(b):\n            cocok[k] += 1\n            ok = True\n            break\n    if not ok:\n        tak += 1\nprint("sepuluh ribu baris log tanpa struktur, dua pola dikenali")\nprint("cocok", cocok, "tidak dikenali", tak, "porsi terurai", round(1 - tak / n, 3))\nok_json = 0\nfor b in bentuk:\n    try:\n        json.loads(b)\n        ok_json += 1\n    except ValueError:\n        pass\nprint("baris yang berupa JSON sah", ok_json, "setelah menambah pembaca JSON porsi terurai", round(1 - (tak - ok_json) / n, 3))\n'
Z3 = '\ndef rekomendasi(transaksi, relasi_dalam, skema_berubah):\n    if relasi_dalam:\n        return "graf"\n    if skema_berubah and not transaksi:\n        return "dokumen"\n    return "relasional"\nKASUS = [\n    ("pesanan toko online dengan stok", True, False, False),\n    ("profil pengguna dengan atribut berbeda tiap orang", False, False, True),\n    ("jejaring pertemanan dan rekomendasi", False, True, False),\n    ("katalog produk yang atributnya sering berubah dengan pembayaran", True, False, True),\n    ("catatan sensor dengan format beragam", False, False, True),\n]\nfor nama, t, rd, sb in KASUS:\n    print(nama, "->", rekomendasi(t, rd, sb))\n'
Z4 = '\nimport json\nimport math\nimport re\nimport sqlite3\nimport numpy as np\n\ndef buat_data(n_pel=500, n_pes=5000, benih=1):\n    r = np.random.default_rng(benih)\n    kota = ["Jakarta", "Bandung", "Surabaya", "Medan", "Makassar"]\n    pel = [(i, "Pelanggan " + str(i), kota[int(r.integers(0, 5))], "pelanggan" + str(i) + "@contoh.id") for i in range(n_pel)]\n    pes = [(j, int(r.integers(0, n_pel)), int(r.integers(10, 500)) * 1000) for j in range(n_pes)]\n    return pel, pes\n\npel, pes = buat_data(200, 2000)\ndb = sqlite3.connect(":memory:")\ndb.execute("create table pelanggan(id integer primary key, nama text, kota text, surel text)")\ndb.execute("create table pesanan(id integer primary key, pelanggan_id integer, total integer)")\ndb.executemany("insert into pelanggan values (?,?,?,?)", pel)\ndb.executemany("insert into pesanan values (?,?,?)", pes)\ndb.execute("insert into pesanan values (5000, 9999, 1000)")\ndb.execute("insert into pesanan values (5001, 3, -5000)")\ndb.execute("insert into pesanan values (5002, 4, null)")\ndb.execute("insert into pelanggan values (900, \'Pelanggan 900\', null, \'pelanggan3@contoh.id\')")\ndb.execute("insert into pelanggan values (901, \'Pelanggan 901\', \'Medan\', \'pelanggan3@contoh.id\')")\nINV = {\n    "pesanan yatim": "select count(*) from pesanan where pelanggan_id not in (select id from pelanggan)",\n    "total tidak positif": "select count(*) from pesanan where total <= 0",\n    "total kosong": "select count(*) from pesanan where total is null",\n    "kota kosong": "select count(*) from pelanggan where kota is null",\n    "surel ganda": "select count(*) from (select surel from pelanggan group by surel having count(*) > 1)",\n}\nprint("pemeriksaan invarian pada basis yang sengaja diberi lima cacat")\ntotal = 0\nfor nama, q in INV.items():\n    v = db.execute(q).fetchone()[0]\n    total += v\n    print(nama, v)\nprint("jumlah pelanggaran", total, "dari", len(INV), "aturan")\n'

A1 = """
def baris_berlebih(rows, kunci):
    if not rows:
        return 0
    return len(rows) - len({r[kunci] for r in rows})
"""
A2 = """
def baris_diubah(rows, kunci, nilai):
    return sum(1 for r in rows if r.get(kunci) == nilai)
"""
A3 = """
def join_hash(kiri, kanan, k_kiri, k_kanan):
    idx = {}
    for r in kanan:
        idx.setdefault(r[k_kanan], []).append(r)
    hasil = []
    for a in kiri:
        for b in idx.get(a[k_kiri], []):
            gabung = dict(b)
            gabung.update(a)
            hasil.append(gabung)
    return hasil
"""
A4 = """
def biaya_join(n, m, metode):
    if metode == "bersarang":
        return n * m
    if metode == "hash":
        return n + m
    return None
"""
B1 = """
def jumlah_yatim(anak, induk):
    ada = set(induk)
    return sum(1 for a in anak if a not in ada)
"""
B2 = """
def jumlah_tanpa_fanout(baris):
    terlihat = {}
    for oid, total in baris:
        terlihat[oid] = total
    return sum(terlihat.values())
"""
B3 = """
def teman_dari_teman(graf, a):
    langsung = set(graf.get(a, []))
    hasil = set()
    for b in langsung:
        for c in graf.get(b, []):
            if c != a and c not in langsung:
                hasil.add(c)
    return sorted(hasil)
"""
B4 = """
def konflik_tipe(rows, kolom):
    hasil = {}
    for r in rows:
        v = r.get(kolom)
        if v is not None:
            n = type(v).__name__
            hasil[n] = hasil.get(n, 0) + 1
    return hasil
"""
C1 = """
def tingkat_parse(baris, pola):
    import re
    if not baris:
        return None
    p = re.compile(pola)
    return round(sum(1 for b in baris if p.match(b)) / len(baris), 3)
"""
C2 = """
def biaya_tulis(n_baris, n_indeks):
    return n_baris * (1 + n_indeks)
"""
C3 = """
def rekomendasi_model(transaksi, relasi_dalam, skema_berubah):
    if relasi_dalam:
        return "graf"
    if skema_berubah and not transaksi:
        return "dokumen"
    return "relasional"
"""
C4 = """
def periksa_invarian(rows, aturan):
    hasil = {}
    for nama, fungsi in aturan.items():
        hasil[nama] = sum(1 for r in rows if not fungsi(r))
    return hasil
"""

l1 = lesson(
    "H2-03-1",
    "Model relasional: normalisasi, kunci asing, dan gabungan",
    35,
    [
        "Mengukur duplikasi dan beban pembaruan pada bentuk lebar dibanding bentuk normal",
        "Membandingkan biaya gabungan gelung bersarang dengan gabungan hash",
        "Menunjukkan peran kunci asing dalam mencegah baris yatim",
        "Mengenali penggandaan hitungan saat menggabungkan tabel satu ke banyak"
    ],
    [
        tb("Model data menentukan pertanyaan", "Model data adalah cara kita menata dan menghubungkan data: tabel yang berelasi, dokumen bersarang, atau graf. Pilihan model menentukan pertanyaan mana yang murah dijawab dan kesalahan mana yang mudah terjadi. Model relasional adalah yang paling dikenal: data dipecah ke tabel, tiap baris diidentifikasi kunci, dan tabel dihubungkan lewat kunci asing. Pelajaran ini mengukur apa yang dibeli dan dibayar dengan pilihan itu."),
        tb("Normalisasi", "Normalisasi berarti menyimpan setiap fakta di satu tempat. Data pelanggan disimpan sekali di tabel pelanggan, dan tabel pesanan hanya menyimpan nomor pelanggannya. Lawannya adalah bentuk lebar, yaitu satu tabel yang mengulang data pelanggan di setiap baris pesanan. Bentuk lebar mudah dibaca dan cepat dikueri, tetapi mengulang."),
        CC(X1, "Kode membuat lima ratus pelanggan dan lima ribu pesanan di basis SQLite dalam memori, lalu membandingkan ukuran teks bentuk normal dua tabel dengan bentuk lebar hasil gabungan. Kode juga menghitung berapa baris harus diubah bila kota seorang pelanggan berganti.", "normal_atau_lebar.py"),
        tb("Membaca duplikasi", "Bentuk normal berukuran sekitar seratus satu ribu byte teks, sedangkan bentuk lebar sekitar dua ratus sembilan puluh sembilan ribu, hampir tiga kali lipat, jadi bentuk lebar jelas bukan penghematan ruang. Maknanya: nama, kota, dan surel diulang sepuluh kali rata rata per pelanggan. Mengganti kota satu pelanggan mengubah satu baris pada bentuk normal, tetapi sebelas baris pada bentuk lebar untuk pelanggan nomor tiga puluh satu."),
        tb("Anomali pembaruan", "Pengulangan menimbulkan anomali pembaruan: bila satu dari sebelas baris terlupa, data menjadi tidak konsisten, dan tidak ada yang tahu kota mana yang benar. Pada bentuk normal, anomali itu tidak mungkin terjadi karena faktanya hanya ada di satu tempat. Inilah alasan utama normalisasi, lebih penting dari penghematan ruang."),
        tb("Harga gabungan", "Bentuk normal membayar dengan gabungan: untuk memperoleh nama pelanggan beserta pesanannya, dua tabel harus disambung. Cara menggabungkan menentukan biayanya, dan perbedaannya bisa sangat besar."),
        CC(X2, "Kode menggabungkan dua ribu pesanan dengan seribu pelanggan dengan dua cara, gelung bersarang dan gabung hash, menghitung jumlah perbandingan atau operasi, dan memastikan hasilnya sama. Lalu kode mencetak biaya kedua cara untuk ukuran lebih besar.", "biaya_join.py"),
        tb("Membaca biaya", "Hasil kedua cara sama, dua ribu baris. Gelung bersarang memakai dua juta perbandingan, gabung hash hanya tiga ribu operasi, perbandingan sekitar enam ratus enam puluh tujuh kali. Untuk seratus ribu pesanan dan seribu pelanggan, gelung bersarang membutuhkan seratus juta perbandingan dan gabung hash sekitar seratus satu ribu."),
        tb("Mengapa ini penting", "Gelung bersarang tumbuh sebagai hasil kali ukuran dua tabel, gabung hash sebagai jumlahnya. Basis data modern memilih cara yang tepat dan memakai indeks, tetapi pelajarannya tetap berlaku bagi kita yang menggabungkan data dalam kode: kunci gabungan perlu diindeks atau dihash, dan menggabungkan dengan dua gelung bertingkat pada data besar adalah kesalahan mahal."),
        tb("Kunci asing", "Kunci asing adalah aturan bahwa nilai di satu tabel harus ada di tabel lain. Aturan itu mencegah baris yatim, misalnya pesanan untuk pelanggan yang tidak ada. Di beberapa sistem aturan ini dapat dimatikan demi kecepatan, dan akibatnya baru terasa belakangan."),
        CC(X3, "Kode membuat basis dengan dan tanpa penegakan kunci asing, lalu mencoba menyisipkan lima pesanan untuk pelanggan yang tidak ada. Kode juga menghapus satu pelanggan pada basis tanpa kunci asing dan menghitung pesanan yang tertinggal.", "kunci_asing.py"),
        tb("Membaca penegakan", "Tanpa penegakan kunci asing, kelima penyisipan diterima dan menghasilkan lima pesanan yatim. Dengan penegakan, kelimanya ditolak dan yatimnya nol. Menghapus satu pelanggan pada basis tanpa kunci asing meninggalkan delapan pesanan yatim."),
        tb("Akibat bagi analisis", "Pesanan yatim membuat gabungan dalam menghilangkan baris diam diam, dan gabungan luar menampilkan nilai kosong. Dua hal itu mengubah hitungan tanpa pesan galat. Karena itu, data yang akan dipakai untuk analisis atau pelatihan perlu diperiksa keyatimannya, dan keyatiman yang ditemukan dihitung dan dilaporkan."),
        tb("Penggandaan hitungan", "Jebakan paling umum dalam gabungan satu ke banyak adalah menjumlahkan kolom tabel induk setelah digabung dengan tabel anak. Baris induk muncul sebanyak anaknya, sehingga jumlahnya membengkak."),
        CC(X4, "Kode membuat seribu pesanan dengan satu sampai lima butir, lalu menjumlahkan total pesanan dengan tiga cara: langsung dari tabel pesanan, setelah digabung dengan butir, dan dari pesanan unik hasil gabungan. Jumlah harga butir dipakai sebagai pembanding.", "penggandaan_join.py"),
        tb("Membaca penggandaan", "Jumlah total pesanan yang benar adalah seratus lima puluh satu juta empat ratus lima puluh enam ribu, sama dengan jumlah harga butir. Setelah digabung dengan butir, jumlah total pesanan menjadi sekitar lima ratus empat puluh enam juta, sekitar tiga koma enam kali lipat, dengan dua ribu sembilan ratus tiga puluh delapan baris tergabung. Mengambil pesanan unik mengembalikan jumlah yang benar."),
        tb("Cara menghindarinya", "Hitung agregat pada tingkat yang benar sebelum menggabungkan, atau gabungkan hanya setelah tabel anak diringkas ke satu baris per induk. Periksa juga jumlah baris sebelum dan sesudah gabungan: bila bertambah, ada penggandaan. Kebiasaan sederhana ini mencegah laporan yang angkanya salah tetapi terlihat wajar."),
        tb("Kapan bentuk lebar masuk akal", "Bentuk lebar bukan selalu salah. Untuk data yang hanya dibaca dan tidak pernah diubah, seperti tabel fitur yang dibekukan untuk satu eksperimen, pengulangan tidak menimbulkan anomali pembaruan karena tidak ada pembaruan. Gabungan juga tidak perlu diulang pada setiap pembacaan. Di sini pengulangan adalah pertukaran sadar: ruang dan satu kali pembuatan ditukar dengan kecepatan baca dan kemudahan. Yang berbahaya adalah bentuk lebar pada data yang terus berubah, karena tidak seorang pun akan tahu salinan mana yang benar."),
        tb("Aturan praktis untuk data ML", "Untuk pekerjaan ML, kebiasaan yang sehat adalah menyimpan sumber kebenaran dalam bentuk normal, lalu menurunkan tabel lebar untuk pelatihan dan menandainya sebagai turunan yang dapat dibuat ulang. Bila tabel lebar rusak atau usang, kamu membuatnya lagi dari sumber, bukan memperbaikinya dengan tangan. Dengan cara ini keuntungan kecepatan bentuk lebar didapat tanpa mengorbankan konsistensi sumber datanya."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dengan basis SQLite kecil di memori, biaya gabungan dihitung sebagai jumlah operasi bukan waktu nyata, dan basis produksi memakai indeks serta perencana kueri yang jauh lebih canggih daripada dua cara sederhana di sini."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menyimpan data berulang tanpa mengukur beban pembaruannya; menggabungkan data besar dengan gelung bersarang; mematikan kunci asing tanpa pemeriksaan pengganti; dan menjumlahkan kolom induk setelah gabungan satu ke banyak."),
        tb("Ringkasan pelajaran", "Normalisasi menyimpan fakta di satu tempat dan mencegah anomali pembaruan dengan harga gabungan. Gabungan hash jauh lebih murah dari gelung bersarang. Kunci asing mencegah baris yatim, dan penggandaan hitungan dihindari dengan agregasi pada tingkat yang benar."),
        E("H2-03-1-ex1", "mudah", "Tulis fungsi `baris_berlebih(rows, kunci)` untuk daftar kamus. Kembalikan jumlah baris dikurangi jumlah nilai unik pada `kunci`, dan nol bila daftar kosong.", ST("baris_berlebih", "rows, kunci"), PX("""
assert baris_berlebih([{"a": 1}, {"a": 1}, {"a": 2}], "a") == 1
assert baris_berlebih([], "a") == 0
assert baris_berlebih([{"a": 1}, {"a": 2}], "a") == 0
assert baris_berlebih([{"a": 1}] * 3, "a") == 2
"""), "Ubah nilai kunci menjadi himpunan dan bandingkan ukurannya.", X(A1)),
        E("H2-03-1-ex2", "mudah", "Tulis fungsi `baris_diubah(rows, kunci, nilai)` yang menghitung berapa kamus memiliki `kunci` dengan nilai sama dengan `nilai`. Kamus tanpa kunci itu tidak dihitung.", ST("baris_diubah", "rows, kunci, nilai"), PX("""
assert baris_diubah([{"p": 1}, {"p": 2}, {"p": 1}], "p", 1) == 2
assert baris_diubah([], "p", 1) == 0
assert baris_diubah([{"q": 1}], "p", 1) == 0
assert baris_diubah([{"p": 3}], "p", 3) == 1
"""), "Pakai get supaya kamus tanpa kunci tidak menimbulkan galat.", X(A2)),
        E("H2-03-1-ex3", "sedang", "Tulis fungsi `join_hash(kiri, kanan, k_kiri, k_kanan)` yang menggabungkan dua daftar kamus secara dalam. Bangun kamus indeks dari `kanan` menurut `k_kanan`, lalu untuk tiap baris `kiri` dan tiap pasangan `kanan` yang cocok hasilkan satu kamus gabungan. Nilai dari `kiri` menimpa `kanan` bila kunci sama. Urutan hasil mengikuti `kiri` lalu `kanan`.", ST("join_hash", "kiri, kanan, k_kiri, k_kanan"), PX("""
h = join_hash([{"id": 1, "p": "a"}, {"id": 2, "p": "z"}], [{"k": "a", "n": "A"}, {"k": "a", "n": "AA"}], "p", "k")
assert [x["n"] for x in h] == ["A", "AA"]
assert all(x["id"] == 1 for x in h)
assert join_hash([], [{"k": 1}], "p", "k") == []
assert join_hash([{"p": 1}], [], "p", "k") == []
assert join_hash([{"p": 1, "x": 1}], [{"k": 1, "x": 2}], "p", "k")[0]["x"] == 1
"""), "Kelompokkan baris kanan per kunci dalam daftar, lalu telusuri kiri.", X(A3)),
        E("H2-03-1-ex4", "menantang", "Tulis fungsi `biaya_join(n, m, metode)` yang mengembalikan `n * m` untuk `\"bersarang\"`, `n + m` untuk `\"hash\"`, dan `None` untuk metode lain.", ST("biaya_join", "n, m, metode"), PX("""
assert biaya_join(100, 10, "bersarang") == 1000
assert biaya_join(100, 10, "hash") == 110
assert biaya_join(1, 1, "lain") is None
assert biaya_join(0, 5, "bersarang") == 0
"""), "Periksa nama metode satu per satu.", X(A4)),
    ],
    [
        M("Menyimpan data berulang tanpa mengukur beban pembaruannya.", "Hitung berapa baris berubah untuk satu fakta dan normalisasi bila anomali berbahaya."),
        M("Menggabungkan data besar dengan gelung bersarang.", "Pakai gabung hash atau indeks pada kunci gabungan."),
        M("Menjumlahkan kolom tabel induk setelah gabungan satu ke banyak.", "Agregasi pada tingkat yang benar atau ringkas tabel anak sebelum menggabungkan."),
    ],
    [
        Q("Apa alasan utama normalisasi menurut pelajaran ini?", ["Mencegah anomali pembaruan karena fakta hanya ada di satu tempat", "Memperbesar tabel", "Mempercepat semua kueri", "Menghapus kunci"], 0, "Mengganti kota satu pelanggan mengubah satu baris pada bentuk normal.", hint="Satu tempat."),
        Q("Berapa kali lebih besar perbandingan gelung bersarang dari gabung hash pada contoh dua ribu pesanan dan seribu pelanggan?", ["Sekitar enam ratus enam puluh tujuh kali", "Sama", "Dua kali", "Sepuluh kali"], 0, "Dua juta lawan tiga ribu operasi.", hint="Hasil kali lawan jumlah."),
        Q("Apa yang terjadi bila kunci asing tidak ditegakkan?", ["Penyisipan untuk pelanggan yang tidak ada diterima dan menghasilkan baris yatim", "Semua penyisipan ditolak", "Basis berhenti", "Tidak ada akibat"], 0, "Kelima penyisipan diterima dan lima pesanan yatim muncul.", hint="Yatim."),
        Q("Mengapa jumlah total pesanan setelah gabungan dengan butir menjadi sekitar tiga koma enam kali lipat?", ["Baris pesanan muncul sebanyak jumlah butirnya", "Butir bernilai lebih besar", "Pesanan bertambah", "Ada galat pembulatan"], 0, "Gabungan memiliki dua ribu sembilan ratus tiga puluh delapan baris untuk seribu pesanan.", hint="Satu ke banyak."),
        Q("Pemeriksaan sederhana apa yang menangkap penggandaan hitungan?", ["Membandingkan jumlah baris sebelum dan sesudah gabungan", "Memperbesar memori", "Mengganti pustaka", "Menghapus indeks"], 0, "Bila baris bertambah, ada penggandaan.", hint="Jumlah baris."),
    ],
    [
        "Normalisasi menyimpan fakta di satu tempat dan mencegah anomali pembaruan.",
        "Gabungan hash jauh lebih murah dari gelung bersarang pada data besar.",
        "Kunci asing mencegah baris yatim yang diam diam mengubah hitungan.",
        "Periksa jumlah baris sebelum dan sesudah gabungan untuk menangkap penggandaan.",
    ],
    [],
)

l2 = lesson(
    "H2-03-2",
    "Dokumen, skema saat tulis lawan saat baca, dan graf",
    35,
    [
        "Menunjukkan keuntungan dan batas model dokumen bersarang",
        "Mengukur akibat membaca data tanpa skema saat tulis",
        "Membandingkan penelusuran graf dengan gabungan SQL berulang",
        "Memilih antara kolom larik dan tabel penghubung untuk data berlabel banyak"
    ],
    [
        tb("Model dokumen", "Model dokumen menyimpan satu entitas beserta isinya dalam satu unit bersarang, biasanya JSON. Satu pelanggan dapat membawa semua pesanannya di dalam dokumen yang sama. Keuntungannya terasa saat data selalu dibaca bersama: satu pembacaan mengembalikan semuanya, tanpa gabungan."),
        CC(Y1, "Kode membangun tiga ratus dokumen pelanggan dengan pesanan bersarang, mengukur ukuran JSON, membaca satu pelanggan lengkap dengan pesanannya, dan mencocokkan total dengan tabel relasional. Kode juga membandingkan pencarian pesanan menurut nomor tanpa mengetahui pelanggannya, dan mencari dokumen terbesar.", "model_dokumen.py"),
        tb("Membaca keuntungan", "Rata rata ada sepuluh pesanan per pelanggan dan dokumen terbesar memuat dua puluh satu. Pelanggan nomor tujuh belas, misalnya, memiliki tujuh pesanan yang semuanya didapat dalam satu pembacaan. Total semua pesanan sebesar tujuh ratus lima puluh tujuh juta delapan ratus tujuh puluh delapan ribu sama dengan hitungan dari tabel, jadi bentuk dokumen tidak kehilangan isi."),
        tb("Membaca kelemahan", "Kelemahannya muncul saat pertanyaan memotong arah bersarang. Mencari pesanan menurut nomor tanpa mengetahui pelanggannya memaksa penelusuran tiga ribu pesanan, sedangkan tabel dengan indeks cukup satu pencarian. Dokumen juga tumbuh: tiap pesanan baru memperbesar dokumen pelanggan, dan dokumen terbesar sudah memuat dua puluh satu pesanan."),
        tb("Skema saat tulis lawan saat baca", "Basis relasional memakai skema saat tulis: data yang tidak cocok ditolak sebelum masuk. Sistem dokumen dan berkas log sering memakai skema saat baca: apa saja boleh ditulis, dan tiap pembaca menafsirkan sendiri. Fleksibilitas itu murah di awal dan mahal kemudian."),
        CC(Y2, "Kode membaca dua puluh ribu baris JSON tanpa skema, menghitung ragam tipe pada kolom umur dan tarif, menjalankan penjumlahan pada umur, dan mengalikan tarif yang berupa teks. Lalu kode menghitung berapa baris akan ditolak oleh skema saat tulis.", "skema_saat_baca.py"),
        tb("Membaca ragam tipe", "Kolom umur ternyata campuran: sebagian besar bilangan bulat, ratusan pecahan, ratusan teks, dan ratusan kosong. Kolom tarif memuat enam ratus lima nilai berupa teks di antara hampir sembilan belas ribu angka. Penambahan satu pada umur menimbulkan galat pada seribu dua ratus tiga belas baris, kira kira enam persen."),
        tb("Galat yang diam", "Galat yang keras sebenarnya melegakan, karena langsung terlihat. Yang lebih berbahaya adalah kegagalan yang diam: mengalikan tarif berupa teks dengan dua tidak menimbulkan galat, tetapi mengulang teksnya, sehingga seratus rupiah menjadi dua kali tulisan yang sama alih alih angka. Hasilnya lolos dan merusak agregat tanpa tanda. Skema saat tulis akan menolak sekitar seribu sembilan ratus tujuh puluh dua baris di muka, saat masih murah diperbaiki."),
        tb("Pelajaran bagi ML", "Data tanpa skema yang dipakai untuk pelatihan memindahkan pekerjaan validasi ke tahap rekayasa fitur, tempat galatnya paling sulit ditelusuri. Pilihan yang sehat adalah menaruh pemeriksaan tipe dan rentang sedekat mungkin dengan titik masuk data, dan menghitung berapa baris gagal sebagai metrik kualitas yang dilaporkan."),
        tb("Model graf", "Model graf cocok untuk data yang inti persoalannya adalah hubungan: pertemanan, jaringan transaksi, rujukan. Pertanyaan khasnya menelusuri beberapa langkah dari satu simpul, seperti teman dari teman yang belum menjadi teman."),
        CC(Y3, "Kode membangun jaringan dua ribu orang dengan daftar tetangga, mencari teman dari teman bagi beberapa orang, mencocokkan hasilnya dengan gabungan SQL dua tingkat, dan mengukur jangkauan dari satu orang menurut jumlah langkah.", "model_graf.py"),
        tb("Membaca penelusuran", "Rata rata orang memiliki sekitar lima belas koma sembilan teman. Orang nomor lima memiliki lima belas teman dan dua ratus delapan teman dari teman, jumlah yang sama persis dengan hasil gabungan SQL, dengan hanya dua ratus tiga puluh tiga langkah daftar tetangga. Dua orang lain memberi dua ratus enam dan dua ratus delapan hasil dengan jumlah langkah serupa."),
        tb("Ledakan jangkauan", "Jangkauan tumbuh sangat cepat: enam belas orang setelah satu langkah, dua ratus dua puluh empat setelah dua, seribu enam ratus enam puluh sembilan setelah tiga, dan seluruh dua ribu orang setelah empat langkah. Artinya, tiap tingkat gabungan SQL tambahan mengalikan pekerjaannya, dan pertanyaan beberapa tingkat dalam model graf tetap murah selama kamu hanya menelusuri tetangga yang perlu."),
        tb("Label banyak: larik lawan tabel penghubung", "Satu soal praktis berulang: sebuah butir memiliki banyak label. Ada dua cara umum, yaitu kolom larik di dalam baris dan tabel penghubung terpisah. Larik ringkas dan satu baris cukup untuk membaca butir beserta labelnya. Tabel penghubung lebih panjang tetapi tiap label menjadi baris yang bisa diindeks dan diperiksa."),
        CC(Y4, "Kode menyimpan lima ribu butir dengan satu sampai tiga label dari enam pilihan, sekali sebagai larik dalam satu kolom dan sekali sebagai tabel penghubung. Kode menghitung butir berlabel diskon dengan kedua cara, lalu menambahkan label baru yang mengandung kata diskon sebagian dan membandingkan pencarian teks dengan pencarian tabel penghubung.", "larik_atau_penghubung.py"),
        tb("Membaca perbandingan", "Hitungan butir berlabel diskon sama pada kedua bentuk, seribu empat ratus empat puluh sembilan. Tabel penghubung memuat delapan ribu sembilan ratus dua puluh baris dibanding lima ribu baris larik, sekitar satu koma tujuh delapan label per butir, jadi lebih panjang."),
        tb("Pencarian teks yang licin", "Setelah label baru yang memuat kata hemat ditambahkan, pencarian teks dengan pola kata memberi seribu empat ratus delapan puluh satu hasil, sedangkan tabel penghubung tepat seribu empat ratus delapan puluh. Selisih satu butir itu datang dari kecocokan sebagian pada label baru. Pencarian pada teks gabungan memberi kecocokan yang hampir benar, jenis galat yang paling sulit ditemukan."),
        tb("Memilih", "Pilih larik bila label hanya dibaca bersama butirnya dan tidak pernah dihitung atau dicari. Pilih tabel penghubung bila label dicari, dihitung, atau perlu aturan. Untuk fitur ML yang sering dikelompokkan menurut label, tabel penghubung lebih aman."),
        tb("Dokumen dan konsistensi", "Dokumen bersarang juga mengubah cara kita memikirkan konsistensi. Karena satu dokumen biasanya ditulis utuh, pembaruan atas satu pelanggan bersifat atomik tanpa transaksi lintas tabel. Namun ketika data yang sama perlu muncul di dua dokumen, misalnya nama produk di tiap pesanan, kita kembali menghadapi pengulangan dan anomali pembaruan seperti pada bentuk lebar. Jadi keputusan model dokumen selalu sebuah pertukaran, bukan kemenangan."),
        tb("Memeriksa data tanpa skema", "Bila terpaksa memakai data tanpa skema, buat skema sendiri di sisi baca: daftar kolom yang diharapkan, tipe tiap kolom, dan rentang wajar. Baca satu sampel besar, hitung ragam tipe per kolom seperti pada contoh tadi, lalu putuskan aturan konversi dan penolakan. Jumlah baris yang gagal dicatat setiap kali data dibaca, sehingga kemunduran kualitas terlihat sebelum model dilatih."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi dan ukurannya kecil, graf pertemanan dibuat acak sehingga bentuk jaringan nyata dapat berbeda jauh, dan angka seperti enam persen baris bermasalah hanya berlaku pada campuran tipe yang dipilih untuk percobaan ini."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memasukkan semua ke dokumen padahal pertanyaan memotong arah bersarang; membaca data tanpa skema dan baru memeriksa tipe saat model gagal; memakai gabungan SQL bertingkat untuk pertanyaan graf yang dalam; dan mencari label dengan pencocokan teks."),
        tb("Ringkasan pelajaran", "Dokumen cocok bila data dibaca bersama, tetapi tumbuh dan lemah pada pertanyaan menyilang. Skema saat baca memindahkan galat ke tahap lebih mahal. Graf menelusuri hubungan murah. Tabel penghubung lebih aman untuk label yang dicari dan dihitung."),
        E("H2-03-2-ex1", "mudah", "Tulis fungsi `jumlah_yatim(anak, induk)` yang menghitung berapa nilai pada daftar `anak` tidak ada di daftar `induk`.", ST("jumlah_yatim", "anak, induk"), PX("""
assert jumlah_yatim([1, 2, 9], [1, 2, 3]) == 1
assert jumlah_yatim([], [1]) == 0
assert jumlah_yatim([5, 5], [1]) == 2
assert jumlah_yatim([1], [1]) == 0
"""), "Ubah induk menjadi himpunan agar pencarian cepat.", X(B1)),
        E("H2-03-2-ex2", "mudah", "Tulis fungsi `jumlah_tanpa_fanout(baris)` untuk daftar pasangan `(id_pesanan, total)` hasil gabungan. Jumlahkan `total` satu kali per `id_pesanan`.", ST("jumlah_tanpa_fanout", "baris"), PX("""
assert jumlah_tanpa_fanout([(1, 100), (1, 100), (2, 50)]) == 150
assert jumlah_tanpa_fanout([]) == 0
assert jumlah_tanpa_fanout([(1, 5)]) == 5
assert jumlah_tanpa_fanout([(1, 5), (2, 5), (2, 5), (2, 5)]) == 10
"""), "Simpan total dalam kamus menurut id pesanan lalu jumlahkan nilainya.", X(B2)),
        E("H2-03-2-ex3", "sedang", "Tulis fungsi `teman_dari_teman(graf, a)` untuk graf berupa kamus daftar tetangga. Kembalikan daftar terurut simpul yang berjarak tepat dua langkah dari `a`, tidak termasuk `a` dan teman langsungnya. Simpul yang tidak ada menghasilkan daftar kosong.", ST("teman_dari_teman", "graf, a"), PX("""
G = {1: [2, 3], 2: [1, 4], 3: [1, 4, 5], 4: [2, 3], 5: [3]}
assert teman_dari_teman(G, 1) == [4, 5]
assert teman_dari_teman(G, 5) == [1, 4]
assert teman_dari_teman(G, 9) == []
assert teman_dari_teman({1: [2], 2: [1]}, 1) == []
"""), "Kumpulkan tetangga dari tetangga, lalu kurangi a dan tetangga langsung.", X(B3)),
        E("H2-03-2-ex4", "menantang", "Tulis fungsi `konflik_tipe(rows, kolom)` yang mengembalikan kamus dari nama tipe ke jumlah kemunculannya pada `kolom`, mengabaikan nilai `None` dan baris tanpa kolom itu. Nama tipe diambil dari `type(nilai).__name__`.", ST("konflik_tipe", "rows, kolom"), PX("""
r = [{"a": 1}, {"a": "x"}, {"a": None}, {"a": 2}, {}]
assert konflik_tipe(r, "a") == {"int": 2, "str": 1}
assert konflik_tipe([], "a") == {}
assert konflik_tipe([{"a": 1.5}], "a") == {"float": 1}
assert konflik_tipe([{"a": True}], "a") == {"bool": 1}
"""), "Lewati nilai None lalu hitung nama tipe dengan kamus.", X(B4)),
    ],
    [
        M("Memasukkan semua ke dokumen bersarang padahal pertanyaan memotong arah bersarang.", "Daftar pertanyaan utama dan pilih model yang menjawabnya murah."),
        M("Membaca data tanpa skema dan memeriksa tipe baru saat model gagal.", "Validasi tipe dan rentang di titik masuk dan laporkan jumlah baris gagal."),
        M("Mencari label dengan pencocokan teks pada kolom gabungan.", "Pakai tabel penghubung atau larik asli dengan pencarian anggota."),
    ],
    [
        Q("Kapan model dokumen paling menguntungkan?", ["Saat data selalu dibaca bersama dalam satu unit", "Saat pertanyaan menyilang banyak entitas", "Saat semua kolom dihitung", "Saat skema harus ketat"], 0, "Satu pembacaan mengembalikan pelanggan beserta pesanannya tanpa gabungan.", hint="Dibaca bersama."),
        Q("Mengapa mengalikan tarif teks dengan dua berbahaya?", ["Menghasilkan teks berulang tanpa galat sehingga agregat rusak diam diam", "Selalu menimbulkan galat", "Mengubah tipe kolom", "Menghapus baris"], 0, "Seratus rupiah dalam bentuk teks menjadi dua kali tulisan yang sama.", hint="Tidak ada galat."),
        Q("Apa kelebihan graf pada pertanyaan teman dari teman?", ["Penelusuran tetangga langsung tanpa gabungan bertingkat", "Ukuran data lebih kecil", "Tidak perlu data", "Skema ketat"], 0, "Hasilnya sama dengan SQL, dengan sedikit langkah daftar tetangga.", hint="Tetangga."),
        Q("Mengapa pencarian teks memberi seribu empat ratus delapan puluh satu sedangkan tabel penghubung seribu empat ratus delapan puluh?", ["Pencocokan sebagian pada label baru mengenai satu butir tambahan", "Tabel penghubung salah", "Data berubah", "Pembulatan"], 0, "Pola kata mengenai label yang hanya mirip.", hint="Sebagian."),
        Q("Kapan tabel penghubung lebih baik dari kolom larik?", ["Saat label dicari, dihitung, atau diberi aturan", "Saat label hanya dibaca bersama butir", "Saat data sangat kecil", "Tidak pernah"], 0, "Tiap label menjadi baris yang dapat diindeks dan diperiksa.", hint="Dicari dan dihitung."),
    ],
    [
        "Dokumen bersarang cocok untuk data yang dibaca bersama, tetapi tumbuh dan lemah pada pertanyaan menyilang.",
        "Skema saat baca memindahkan galat ke tahap yang lebih mahal dan mengundang kegagalan diam.",
        "Graf menelusuri hubungan beberapa langkah dengan murah dan sama benarnya dengan SQL.",
        "Pakai tabel penghubung untuk label yang dicari dan dihitung.",
    ],
    [],
)

l3 = lesson(
    "H2-03-3",
    "Indeks, OLTP lawan OLAP, data tak terstruktur, dan memilih model",
    35,
    [
        "Menghitung biaya tulis akibat indeks dan manfaat bacanya",
        "Mengukur seberapa banyak log bercampur format yang berhasil diurai",
        "Memilih model data dari tiga ciri kebutuhan",
        "Menulis pemeriksaan invarian data yang menghitung pelanggaran per aturan"
    ],
    [
        tb("Indeks: membeli baca dengan harga tulis", "Indeks adalah struktur tambahan yang mempercepat pencarian pada kolom tertentu. Tanpa indeks, mencari satu baris berarti memindai seluruh tabel. Dengan indeks, pencarian turun ke belasan langkah. Harganya ada di sisi tulis: setiap indeks harus diperbarui saat baris disisipkan atau diubah."),
        CC(Z1, "Kode memodelkan seratus ribu baris dengan nol, satu, tiga, dan enam indeks, menghitung jumlah penulisan per baris dan total, lalu membandingkan pencarian tanpa indeks dengan pencarian berindeks.", "biaya_indeks.py"),
        tb("Membaca harga indeks", "Penulisan per baris adalah satu tanpa indeks, dua dengan satu indeks, empat dengan tiga indeks, dan tujuh dengan enam indeks. Total penulisan naik dari seratus ribu menjadi tujuh ratus ribu. Di sisi baca, pencarian tanpa indeks memindai sekitar lima puluh ribu baris rata rata, sedangkan dengan indeks hanya sekitar tujuh belas langkah, perbedaan sekitar dua ribu sembilan ratus empat puluh satu kali."),
        tb("Mengapa ini model sederhana", "Angka ini berasal dari model hitung: satu penulisan untuk baris dan satu untuk tiap indeks, serta pencarian biner untuk indeks. Basis nyata punya penyangga, pengurutan massal, dan kompresi yang mengubah angka mutlaknya. Pelajaran yang bertahan adalah arahnya: indeks menukar tulis dengan baca."),
        tb("OLTP lawan OLAP", "Dua beban kerja besar menarik ke arah berlawanan. OLTP melayani banyak transaksi kecil, seperti membuat pesanan, dengan penulisan sering dan pencarian per kunci. OLAP melayani sedikit kueri besar, seperti total penjualan per bulan, yang membaca banyak baris tetapi sedikit kolom. Pertama menyukai penyimpanan per baris dengan indeks yang cermat, kedua menyukai penyimpanan per kolom dan data yang sudah dirangkum."),
        tb("Akibat bagi pipeline ML", "Pelatihan model biasanya beban OLAP: membaca banyak baris dan beberapa kolom fitur. Layanan prediksi daring biasanya beban OLTP: mengambil satu entitas menurut kunci dalam hitungan milidetik. Satu penyimpanan jarang melayani keduanya dengan baik, sehingga sistem ML sering menyimpan salinan data dalam dua bentuk dan menjaga keduanya tetap sinkron."),
        tb("Data tak terstruktur", "Banyak data nyata tiba sebagai teks bebas atau log dengan format beragam. Sebelum dipakai, ia perlu diurai ke bentuk terstruktur, dan bagian yang gagal diurai adalah kehilangan data yang harus dihitung."),
        CC(Z2, "Kode membuat sepuluh ribu baris log dalam beberapa format, mengurai dengan dua pola reguler, menghitung baris yang cocok dengan tiap pola dan yang tidak dikenali. Lalu kode menambahkan pembaca JSON dan menghitung ulang bagian yang berhasil diurai.", "urai_log.py"),
        tb("Membaca laju parse", "Format pertama mengenai tujuh ribu tujuh puluh enam baris, format kedua seribu tujuh ratus dua puluh tiga, dan seribu dua ratus satu baris tidak dikenali, sehingga bagian yang berhasil diurai sekitar delapan puluh delapan persen. Pembaca JSON menyelamatkan tujuh ratus tiga puluh tujuh baris tambahan, menaikkan bagian itu menjadi sekitar sembilan puluh lima koma empat persen."),
        tb("Makna angka itu", "Dua belas persen baris yang hilang bukan angka kecil bila hilangnya tidak acak: bila jenis log tertentu justru yang gagal diurai, model akan belajar dari sampel yang bias. Karena itu, laju parse dihitung dan dipantau sebagai metrik, dan baris yang gagal disimpan untuk diperiksa, bukan dibuang."),
        tb("Memilih model", "Memilih model data dapat dirangkum dalam tiga pertanyaan. Apakah ada transaksi yang membutuhkan konsistensi kuat, apakah hubungan dalam yang bertingkat inti persoalan, dan apakah skema sering berubah. Jawabannya mengarahkan ke relasional, graf, atau dokumen."),
        CC(Z3, "Kode mendefinisikan fungsi pemilih model dari tiga ciri kebutuhan dan menerapkannya pada lima kasus, lalu mencetak tabel keputusan.", "pilih_model.py"),
        tb("Membaca tabel keputusan", "Toko online dengan stok jatuh ke relasional karena transaksi. Profil dengan atribut berbeda jatuh ke dokumen. Jejaring pertemanan jatuh ke graf. Katalog dengan atribut yang berubah tetapi dengan pembayaran tetap relasional, karena kebutuhan transaksi mengalahkan fleksibilitas skema. Catatan sensor berformat beragam jatuh ke dokumen."),
        tb("Aturan hanyalah titik awal", "Fungsi pemilih ini sengaja sederhana. Ia mengajarkan urutan prioritas: konsistensi transaksi mengalahkan fleksibilitas, hubungan dalam mengalahkan keduanya. Keputusan nyata memperhitungkan tim, perkakas, dan beban, tetapi bertanya tiga pertanyaan itu lebih dulu mencegah memilih model karena sedang tren."),
        tb("Memeriksa invarian", "Apa pun modelnya, data perlu diperiksa terhadap aturan yang seharusnya selalu benar, yang disebut invarian: kunci asing ada induknya, total positif, kolom wajib terisi, surel unik. Pemeriksaan ini murah dan menangkap kerusakan yang tidak menimbulkan galat."),
        CC(Z4, "Kode membuat dua ratus pelanggan dan dua ribu pesanan dengan lima cacat yang disuntikkan dengan sengaja, lalu menjalankan lima aturan invarian dan menghitung pelanggaran per aturan.", "periksa_invarian.py"),
        tb("Membaca pelanggaran", "Kelima cacat tertangkap, masing masing oleh aturan yang tepat: satu pesanan yatim, satu total tidak positif, satu total kosong, satu kota kosong, dan satu surel ganda. Totalnya lima pelanggaran dari lima aturan. Hasil laporan per aturan lebih berguna daripada satu angka lulus atau gagal karena menunjuk ke perbaikan yang spesifik."),
        tb("Menjadikannya rutin", "Pemeriksaan invarian ditempatkan di akhir setiap pemuatan data dan hasilnya disimpan. Bila jumlah pelanggaran melonjak dari hari ke hari, ada perubahan di hulu yang perlu dicari sebelum data dipakai melatih model."),
        tb("Indeks dan kolom yang dipilih", "Indeks paling berguna pada kolom yang sering muncul di syarat pencarian atau gabungan dan memiliki banyak nilai berbeda. Indeks pada kolom yang hampir semua barisnya bernilai sama jarang membantu, tetapi tetap membebani setiap penulisan. Kebiasaan yang baik adalah memulai tanpa indeks selain kunci utama, mengamati kueri yang lambat, lalu menambah indeks satu per satu sambil mencatat dampaknya pada waktu tulis."),
        tb("Menyimpan salinan untuk dua beban", "Ketika pelatihan dan layanan membutuhkan bentuk data yang berbeda, salinan kedua menimbulkan risiko baru: kedua salinan bisa berbeda. Cara menjaganya tetap sejalan adalah membuat salinan kedua selalu turunan dari yang pertama lewat proses yang sama dan dapat diulang, bukan ditulis terpisah oleh jalur lain. Bila kedua jalur menghitung fitur dengan kode yang berbeda, model akan belajar dari satu definisi dan dilayani dengan definisi lain."),
        tb("Memantau data tak terstruktur", "Format log berubah ketika aplikasi diperbarui. Karena itu laju parse dicatat per hari dan per sumber, bukan hanya sebagai satu angka rata rata. Penurunan mendadak pada satu sumber menandakan format baru yang belum dikenali, dan itu lebih baik ditemukan dari grafik laju parse daripada dari model yang tiba tiba memburuk."),
        tb("Batas contoh", "Contoh ini terbatas. Cacatnya sengaja disuntikkan dan jumlahnya kecil, log dibuat buatan dengan tiga format, tabel keputusan hanya lima kasus, dan angka biaya indeks adalah model hitung bukan pengukuran pada basis nyata."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menambah indeks pada setiap kolom tanpa menghitung biaya tulis; memakai satu penyimpanan untuk pelatihan dan layanan tanpa menimbang bebannya; membuang baris log yang gagal diurai tanpa menghitungnya; dan tidak memeriksa invarian sampai model gagal."),
        tb("Ringkasan pelajaran", "Indeks menukar tulis dengan baca. OLTP dan OLAP menarik ke arah berlawanan. Laju parse adalah metrik kualitas. Tiga pertanyaan memilih model, dan pemeriksaan invarian per aturan menunjuk perbaikan yang spesifik."),
        E("H2-03-3-ex1", "mudah", "Tulis fungsi `tingkat_parse(baris, pola)` yang mengembalikan bagian baris yang cocok dengan `re.match(pola, baris)`, dibulatkan tiga desimal, dan `None` bila daftar kosong.", ST("tingkat_parse", "baris, pola"), PX("""
assert tingkat_parse(["a=1", "b", "a=2"], r"a=\\d") == 0.667
assert tingkat_parse([], "x") is None
assert tingkat_parse(["xy"], "y") == 0.0
assert tingkat_parse(["ab"], "ab") == 1.0
"""), "Impor re di dalam fungsi dan hitung kecocokan dengan match.", X(C1)),
        E("H2-03-3-ex2", "mudah", "Tulis fungsi `biaya_tulis(n_baris, n_indeks)` yang mengembalikan jumlah penulisan: satu untuk baris ditambah satu per indeks, untuk semua baris.", ST("biaya_tulis", "n_baris, n_indeks"), PX("""
assert biaya_tulis(1000, 0) == 1000
assert biaya_tulis(1000, 3) == 4000
assert biaya_tulis(0, 5) == 0
assert biaya_tulis(10, 1) == 20
"""), "Kalikan jumlah baris dengan satu ditambah jumlah indeks.", X(C2)),
        E("H2-03-3-ex3", "sedang", "Tulis fungsi `rekomendasi_model(transaksi, relasi_dalam, skema_berubah)` yang mengembalikan `\"graf\"` bila `relasi_dalam`, `\"dokumen\"` bila `skema_berubah` dan bukan `transaksi`, dan selain itu `\"relasional\"`. Cek `relasi_dalam` lebih dulu.", ST("rekomendasi_model", "transaksi, relasi_dalam, skema_berubah"), PX("""
assert rekomendasi_model(True, False, False) == "relasional"
assert rekomendasi_model(False, False, True) == "dokumen"
assert rekomendasi_model(True, True, True) == "graf"
assert rekomendasi_model(True, False, True) == "relasional"
assert rekomendasi_model(False, False, False) == "relasional"
"""), "Urutkan pemeriksaan: relasi dalam, lalu skema berubah tanpa transaksi.", X(C3)),
        E("H2-03-3-ex4", "menantang", "Tulis fungsi `periksa_invarian(rows, aturan)` untuk daftar kamus dan kamus `aturan` berisi nama ke fungsi. Kembalikan kamus nama ke jumlah baris yang membuat fungsi aturan bernilai salah. Aturan kosong menghasilkan kamus kosong.", ST("periksa_invarian", "rows, aturan"), PX("""
def umur_ok(r):
    return 0 <= r.get("u", 0) <= 100
def ada_nama(r):
    return bool(r.get("n"))
rows = [{"u": 5, "n": "a"}, {"u": 500, "n": ""}, {"u": -1}]
assert periksa_invarian(rows, {"umur_ok": umur_ok, "ada_nama": ada_nama}) == {"umur_ok": 2, "ada_nama": 2}
assert periksa_invarian([], {"umur_ok": umur_ok}) == {"umur_ok": 0}
assert periksa_invarian(rows, {}) == {}
"""), "Untuk tiap aturan hitung baris dengan hasil salah.", X(C4)),
    ],
    [
        M("Menambah indeks pada setiap kolom tanpa menghitung biaya tulis.", "Hitung penulisan per baris dan pertahankan hanya indeks yang dipakai kueri penting."),
        M("Membuang baris log yang gagal diurai tanpa menghitungnya.", "Hitung laju parse sebagai metrik dan simpan baris yang gagal untuk diperiksa."),
        M("Tidak memeriksa invarian sampai model gagal.", "Jalankan pemeriksaan invarian per aturan di akhir tiap pemuatan data."),
    ],
    [
        Q("Apa harga yang dibayar saat menambah indeks?", ["Setiap penulisan baris harus memperbarui indeks juga", "Pencarian menjadi lebih lambat", "Data berkurang", "Skema berubah"], 0, "Penulisan per baris naik dari satu menjadi tujuh pada enam indeks.", hint="Sisi tulis."),
        Q("Beban kerja mana yang cocok dengan penyimpanan per kolom?", ["OLAP: sedikit kueri besar atas banyak baris", "OLTP: banyak transaksi kecil", "Keduanya sama", "Tidak ada"], 0, "Kueri analitik membaca banyak baris tetapi sedikit kolom.", hint="Analitik."),
        Q("Mengapa laju parse delapan puluh delapan persen perlu dilaporkan?", ["Baris yang hilang bisa tidak acak dan membuat sampel pelatihan bias", "Angkanya selalu cukup", "Mempercepat parse", "Mengurangi ukuran"], 0, "Bila jenis log tertentu gagal diurai, model belajar dari sampel yang bias.", hint="Tidak acak."),
        Q("Dalam tabel keputusan, mengapa katalog atribut berubah dengan pembayaran tetap relasional?", ["Kebutuhan transaksi mengalahkan fleksibilitas skema", "Dokumen tidak mendukung katalog", "Graf lebih murah", "Skema tidak berubah"], 0, "Pembayaran membutuhkan konsistensi kuat.", hint="Transaksi."),
        Q("Mengapa laporan pelanggaran per aturan lebih berguna dari satu angka lulus atau gagal?", ["Menunjuk perbaikan yang spesifik", "Lebih singkat", "Menyembunyikan cacat", "Tidak perlu aturan"], 0, "Tiap cacat tertangkap oleh aturan yang tepat.", hint="Spesifik."),
    ],
    [
        "Indeks menukar biaya tulis dengan kecepatan baca, jadi hitung keduanya.",
        "Pelatihan adalah beban OLAP dan layanan prediksi beban OLTP, sehingga penyimpanannya sering dua bentuk.",
        "Laju parse log adalah metrik kualitas, dan baris yang gagal disimpan, bukan dibuang.",
        "Tiga pertanyaan memilih model, dan invarian per aturan menunjuk perbaikan spesifik.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 2"}]
write_module("H2", 3, "Model data", 105, [
    "Menjelaskan trade-off model relasional, dokumen, dan graf dengan angka",
    "Mengukur akibat skema, indeks, dan format data pada biaya dan kualitas",
    "Memilih model data dan menulis pemeriksaan invarian untuk data ML"
], [l1, l2, l3], video, REF)
