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

X1 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(1)\nn = 20000\ndef kappa(a, b):\n    po = float((a == b).mean())\n    pe = 0.0\n    for v in (0, 1):\n        pe += float((a == v).mean()) * float((b == v).mean())\n    return po, pe, (po - pe) / (1 - pe)\ndef simulasi(prev, acc):\n    y = (r.random(n) < prev).astype(int)\n    a = np.where(r.random(n) < acc, y, 1 - y)\n    b = np.where(r.random(n) < acc, y, 1 - y)\n    return a, b\nprint("dua penilai independen, dua puluh ribu butir")\nprint("prevalensi kelas positif | akurasi tiap penilai | kesepakatan | kesepakatan kebetulan | kappa")\nfor prev, acc in [(0.5, 0.9), (0.95, 0.9), (0.5, 0.98), (0.95, 0.98), (0.5, 0.7)]:\n    a, b = simulasi(prev, acc)\n    po, pe, k = kappa(a, b)\n    print(prev, acc, round(po, 3), round(pe, 3), round(k, 3))\n'
X2 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(2)\nn = 40000\ndef maj(p_item, k):\n    suara = (r.random((n, k)) < p_item[:, None]).sum(axis=1)\n    return float((suara > k / 2).mean())\nprint("empat puluh ribu butir, penilai benar dengan peluang rata rata nol koma tujuh")\nprint("jumlah penilai | independen | berkorelasi (dua puluh persen butir ambigu, peluang setengah)")\np_ind = np.full(n, 0.7)\namb = r.random(n) < 0.2\np_cor = np.where(amb, 0.5, 0.75)\nfor k in [1, 3, 5, 7, 9, 15]:\n    print(k, round(maj(p_ind, k), 3), round(maj(p_cor, k), 3))\nprint("peluang rata rata penilai pada skenario berkorelasi", round(float(p_cor.mean()), 3))\n'
X3 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_classification\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import train_test_split\nr = np.random.default_rng(3)\nX, y = make_classification(n_samples=8000, n_features=12, n_informative=6, n_redundant=2, flip_y=0.0, class_sep=1.0, random_state=3)\nXtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.4, random_state=3)\ndef noise(y, p01, p10):\n    u = r.random(len(y))\n    out = y.copy()\n    out[(y == 0) & (u < p01)] = 1\n    out[(y == 1) & (u < p10)] = 0\n    return out\ndef skor(yn):\n    lr = LogisticRegression(max_iter=1000).fit(Xtr, yn)\n    rf = RandomForestClassifier(n_estimators=60, random_state=0).fit(Xtr, yn)\n    return float((lr.predict(Xte) == yte).mean()), float((rf.predict(Xte) == yte).mean())\nprint("delapan ribu contoh, uji pada label bersih")\nprint("noise | akurasi regresi logistik | akurasi hutan acak")\nfor p in [0.0, 0.1, 0.2, 0.3, 0.4]:\n    a, b = skor(noise(ytr, p, p))\n    print("simetris", p, round(a, 3), round(b, 3))\na, b = skor(noise(ytr, 0.05, 0.35))\nprint("asimetris, negatif tertukar 0,05 dan positif tertukar 0,35", round(a, 3), round(b, 3))\n'
X4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.datasets import make_classification\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_predict, train_test_split\nr = np.random.default_rng(4)\nX, y = make_classification(n_samples=8000, n_features=12, n_informative=6, n_redundant=2, flip_y=0.0, class_sep=1.2, random_state=4)\nXtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.4, random_state=4)\nsalah = r.random(len(ytr)) < 0.2\nyn = np.where(salah, 1 - ytr, ytr)\nprob = cross_val_predict(LogisticRegression(max_iter=1000), Xtr, yn, cv=5, method="predict_proba")\np_label = prob[np.arange(len(yn)), yn]\nprint("empat ribu delapan ratus contoh latih, dua puluh persen label ditukar")\nprint("ambang | ditandai | presisi | recall")\nfor t in [0.2, 0.3, 0.4]:\n    tanda = p_label < t\n    pres = float((salah & tanda).sum() / max(tanda.sum(), 1))\n    rec = float((salah & tanda).sum() / salah.sum())\n    print(t, int(tanda.sum()), round(pres, 3), round(rec, 3))\ntanda = p_label < 0.3\ndef akurasi(mask, label):\n    m = LogisticRegression(max_iter=1000).fit(Xtr[mask], label[mask])\n    return float((m.predict(Xte) == yte).mean())\nsem = np.ones(len(yn), dtype=bool)\nprint("akurasi uji: label noise", round(akurasi(sem, yn), 3), "| buang yang ditandai", round(akurasi(~tanda, yn), 3), "| label bersih", round(akurasi(sem, ytr), 3))\n'
Y1 = '\nimport math\nimport random\nimport numpy as np\n\nfrom scipy.stats import spearmanr\nr = np.random.default_rng(5)\nn_item = 50\nrel = r.uniform(0.05, 0.5, n_item)\nlama = rel * 0.5 + r.uniform(0, 0.5, n_item) * 0.5\nprint("korelasi skor model lama dengan relevansi sebenarnya", round(float(spearmanr(lama, rel)[0]), 3))\nurut = np.argsort(-lama)\nrank_lama = np.empty(n_item, dtype=int)\nrank_lama[urut] = np.arange(n_item)\nbobot_tampil = np.exp(-rank_lama / 8.0)\nbobot_tampil = bobot_tampil / bobot_tampil.sum()\nimp = 60000\nklik = np.zeros(n_item)\ntampil = np.zeros(n_item)\neksp = np.zeros(n_item)\nfor _ in range(imp):\n    pilih = r.choice(n_item, 10, replace=False, p=bobot_tampil)\n    pilih = pilih[np.argsort(lama[pilih])[::-1]]\n    for pos, i in enumerate(pilih):\n        e = 1 / (pos + 1) ** 1.0\n        tampil[i] += 1\n        eksp[i] += e\n        if r.random() < e * rel[i]:\n            klik[i] += 1\nctr = klik / np.maximum(tampil, 1)\nipw = klik / np.maximum(eksp, 1e-9)\nprint("korelasi CTR mentah dengan relevansi sebenarnya", round(float(spearmanr(ctr, rel)[0]), 3))\nprint("korelasi taksiran berbobot paparan dengan relevansi sebenarnya", round(float(spearmanr(ipw, rel)[0]), 3))\natas = np.argsort(-rel)[:10]\nprint("sepuluh item teratas sebenarnya yang juga masuk sepuluh teratas: CTR", len(set(atas) & set(np.argsort(-ctr)[:10])), "berbobot", len(set(atas) & set(np.argsort(-ipw)[:10])))\n'
Y2 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(6)\nhari = 60\nper = 5000\nD = 60\np_konv = 0.10\nrata_tunda = 3.0\numur = []\nobs = []\nfor d in range(hari):\n    konv = r.random(per) < p_konv\n    tunda = r.exponential(rata_tunda, per)\n    teramati = konv & (d + tunda <= D)\n    umur.append(np.full(per, D - d))\n    obs.append(teramati)\numur = np.concatenate(umur)\nobs = np.concatenate(obs)\nprint("laju konversi sebenarnya", p_konv, "tunda rata rata", rata_tunda, "hari, diamati pada hari ke", D)\nprint("umur kejadian hari | laju teramati | laju teoretis | bagian konversi yang sudah terlihat")\nfor lo, hi in [(1, 1), (2, 3), (4, 7), (8, 14), (15, 30), (31, 60)]:\n    m = (umur >= lo) & (umur <= hi)\n    teori = p_konv * float(np.mean(1 - np.exp(-umur[m] / rata_tunda)))\n    print(str(lo) + " sampai " + str(hi), round(float(obs[m].mean()), 4), round(teori, 4), round(float(obs[m].mean() / p_konv), 3))\nterbaru = umur <= 7\nprint("laju teramati pada tujuh hari terbaru", round(float(obs[terbaru].mean()), 4), "pada sisanya", round(float(obs[~terbaru].mean()), 4))\n'
Y3 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(7)\nn = 100000\ny = (r.random(n) < 0.5).astype(int)\ndef pekerja(acc, k):\n    return np.where(r.random((n, k)) < acc, y[:, None], 1 - y[:, None])\ndef mayo(l):\n    return (l.sum(axis=1) > l.shape[1] / 2).astype(int)\ncrowd, expert = 0.75, 0.95\nc, e = 1.0, 5.0\nhasil = []\na1 = float((pekerja(crowd, 1)[:, 0] == y).mean())\nhasil.append(("satu pekerja", a1, c))\nfor k in [3, 5]:\n    hasil.append(("mayoritas " + str(k) + " pekerja", float((mayo(pekerja(crowd, k)) == y).mean()), k * c))\nhasil.append(("satu ahli", float((pekerja(expert, 1)[:, 0] == y).mean()), e))\nc3 = pekerja(crowd, 3)\nbulat = (c3.sum(axis=1) == 0) | (c3.sum(axis=1) == 3)\nahli = pekerja(expert, 1)[:, 0]\nakhir = np.where(bulat, c3[:, 0], ahli)\nhasil.append(("tiga pekerja, ahli bila tidak bulat", float((akhir == y).mean()), 3 * c + float((~bulat).mean()) * e))\nprint("pekerja massal akurasi nol koma tujuh lima biaya satu, ahli akurasi nol koma sembilan lima biaya lima, kesalahan independen")\nprint("strategi | akurasi | biaya per butir | salah per seribu | biaya per seribu benar")\nfor nama, a, b in hasil:\n    print(nama, round(a, 4), round(b, 2), round((1 - a) * 1000), round(b * 1000 / (a * 1000), 2) if a else None)\nprint("bagian tidak bulat pada tiga pekerja", round(float((~bulat).mean()), 3))\n'
Y4 = '\nimport math\nimport random\nimport numpy as np\n\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import f1_score\ndef data(r, n, prev=0.03, sep=2.2):\n    y = (r.random(n) < prev).astype(int)\n    X = r.normal(0, 1, (n, 2)) + y[:, None] * np.array([sep, sep * 0.7])\n    return X, y\ndef jalan(strategi, seed):\n    r = np.random.default_rng(seed)\n    X, y = data(r, 30000)\n    Xt, yt = data(r, 30000)\n    lab = list(r.choice(len(y), 60, replace=False))\n    lab += list(np.flatnonzero(y == 1)[:2])\n    lab = list(dict.fromkeys(int(i) for i in lab))\n    out = {}\n    while len(lab) <= 402:\n        m = LogisticRegression(class_weight="balanced", max_iter=500).fit(X[lab], y[lab])\n        if len(lab) in (62, 102, 202, 402):\n            out[len(lab)] = (f1_score(yt, m.predict(Xt)), int(y[lab].sum()))\n        sisa = np.setdiff1d(np.arange(len(y)), lab)\n        if strategi == "acak":\n            baru = r.choice(sisa, 20, replace=False)\n        else:\n            p = m.predict_proba(X[sisa])[:, 1]\n            baru = sisa[np.argsort(np.abs(p - 0.5))[:20]]\n        lab += list(baru)\n    return out\nprint("tiga persen positif, tiga puluh ribu butir kolam, F1 kelas positif pada data uji, rata rata lima kali")\nprint("jumlah label | acak F1 | acak positif ditemukan | ketidakpastian F1 | ketidakpastian positif ditemukan")\nhs = {s: [jalan(s, k) for k in range(5)] for s in ["acak", "ketidakpastian"]}\nfor b in [62, 102, 202, 402]:\n    row = [b]\n    for s in ["acak", "ketidakpastian"]:\n        row.append(round(float(np.mean([h[b][0] for h in hs[s]])), 3))\n        row.append(round(float(np.mean([h[b][1] for h in hs[s]])), 1))\n    print(*row)\n'
Z1 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(8)\nn = 40000\ndef kappa(a, b):\n    po = float((a == b).mean())\n    pe = sum(float((a == v).mean()) * float((b == v).mean()) for v in (0, 1))\n    return (po - pe) / (1 - pe), po\ndef uji(skala):\n    amb = r.beta(1, 3, n) * skala\n    y = (r.random(n) < 0.5).astype(int)\n    pb = 1 - 0.5 * amb\n    a = np.where(r.random(n) < pb, y, 1 - y)\n    b = np.where(r.random(n) < pb, y, 1 - y)\n    return amb, a, b\nprint("dua penilai, ambiguitas tiap butir antara nol dan satu, peluang benar satu dikurangi setengah ambiguitas")\nfor nama, s in [("pedoman lama", 1.0), ("pedoman diperjelas, ambiguitas dikali nol koma enam", 0.6)]:\n    amb, a, b = uji(s)\n    k, po = kappa(a, b)\n    print(nama, "| kesepakatan", round(po, 3), "| kappa", round(k, 3), "| rata rata ambiguitas", round(float(amb.mean()), 3))\namb, a, b = uji(1.0)\nprint("kesepakatan per tingkat ambiguitas, pedoman lama")\nfor lo, hi in [(0, 0.2), (0.2, 0.5), (0.5, 1.01)]:\n    m = (amb >= lo) & (amb < hi)\n    print(lo, "sampai", min(hi, 1.0), "| bagian butir", round(float(m.mean()), 3), "| kesepakatan", round(float((a[m] == b[m]).mean()), 3))\n'
Z2 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(9)\nn = 30000\nacc = np.array([0.85] * 8 + [0.65] * 3 + [0.5])\nm = len(acc)\ny = (r.random(n) < 0.5).astype(int)\ngold = r.random(n) < 0.1\ntiap = 5\npilih = np.array([r.choice(m, tiap, replace=False) for _ in range(n)])\nbenar = r.random((n, tiap)) < acc[pilih]\nlabel = np.where(benar, y[:, None], 1 - y[:, None])\nest = np.zeros(m)\ncnt = np.zeros(m)\nben = np.zeros(m)\nfor i in np.flatnonzero(gold):\n    for j in range(tiap):\n        cnt[pilih[i, j]] += 1\n        ben[pilih[i, j]] += int(label[i, j] == y[i])\nest = (ben + 1) / (cnt + 2)\nw = np.log(est / (1 - est))\nprint("dua belas penilai, delapan baik, tiga sedang, satu acak; tiap butir dinilai lima orang; sepuluh persen butir emas")\nprint("akurasi sebenarnya", acc.tolist())\nprint("akurasi dari butir emas", np.round(est, 2).tolist())\nuji = ~gold\nmayo = np.zeros(n, dtype=int)\nberb = np.zeros(n, dtype=int)\nfor i in np.flatnonzero(uji):\n    s = label[i]\n    mayo[i] = int(s.sum() > tiap / 2)\n    skor = sum((1 if s[j] == 1 else -1) * w[pilih[i, j]] for j in range(tiap))\n    berb[i] = int(skor > 0)\nprint("akurasi suara mayoritas", round(float((mayo[uji] == y[uji]).mean()), 4), "| suara berbobot log odds", round(float((berb[uji] == y[uji]).mean()), 4))\nprint("bobot penilai", np.round(w, 2).tolist())\n'
Z3 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(10)\nz = 1.96\nprint("ukuran audit n sama dengan z kuadrat kali p kali satu kurang p dibagi galat kuadrat, z sama dengan satu koma sembilan enam")\nprint("laju salah dugaan | margin | n audit")\nfor p in [0.05, 0.1, 0.2, 0.5]:\n    for e in [0.05, 0.02]:\n        print(p, e, math.ceil(round(z * z * p * (1 - p) / (e * e), 9)))\nN = 50000\nbenar = 0.12\nsalah = r.random(N) < benar\nprint("simulasi: laju salah sebenarnya", round(float(salah.mean()), 4), "audit acak sebanyak n dan selang normal")\nfor n in [100, 385, 865, 2000]:\n    hit = 0\n    lebar = []\n    for _ in range(2000):\n        idx = r.choice(N, n, replace=False)\n        ph = float(salah[idx].mean())\n        se = math.sqrt(ph * (1 - ph) / n)\n        lo, hi = ph - z * se, ph + z * se\n        hit += lo <= salah.mean() <= hi\n        lebar.append(2 * z * se)\n    print(n, "| cakupan", round(hit / 2000, 3), "| lebar rata rata", round(float(np.mean(lebar)), 3))\n'
Z4 = '\nimport math\nimport random\nimport numpy as np\n\nr = np.random.default_rng(11)\ndasar = np.array([0.6, 0.3, 0.1])\nbaru = np.array([0.5, 0.3, 0.2])\nn = 2000\ndef psi(a, b):\n    a = np.maximum(a, 1e-6)\n    b = np.maximum(b, 1e-6)\n    return float(((a - b) * np.log(a / b)).sum())\nbulan = []\nfor m in range(12):\n    p = dasar if m < 6 else baru\n    c = r.multinomial(n, p) / n\n    bulan.append(c)\nrujuk = np.mean(bulan[:3], axis=0)\nprint("dua belas bulan, dua ribu label per bulan, definisi kelas ketiga diperluas mulai bulan ketujuh")\nprint("rujukan dari tiga bulan pertama", np.round(rujuk, 3).tolist())\nprint("bulan | proporsi kelas | PSI terhadap rujukan | ditandai bila PSI lebih dari 0,1 | ditandai bila lebih dari 0,05")\nfor m, c in enumerate(bulan):\n    v = psi(c, rujuk)\n    print(m + 1, np.round(c, 3).tolist(), round(v, 4), v > 0.1, v > 0.05)\n'

A1 = """
def kesepakatan(a, b):
    if not a:
        return None
    return round(sum(1 for x, y in zip(a, b) if x == y) / len(a), 3)
"""
A2 = """
def kappa_cohen(a, b):
    if not a:
        return None
    n = len(a)
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    pe = 0.0
    for v in set(a) | set(b):
        pe += (a.count(v) / n) * (b.count(v) / n)
    if pe == 1:
        return 1.0
    return round((po - pe) / (1 - pe), 3)
"""
A3 = """
def suara_mayoritas(suara):
    if not suara:
        return None
    hitung = {}
    for s in suara:
        hitung[s] = hitung.get(s, 0) + 1
    tertinggi = max(hitung.values())
    return min(k for k, v in hitung.items() if v == tertinggi)
"""
A4 = """
def acak_noise(label, p, benih):
    import random
    rng = random.Random(benih)
    return [1 - x if rng.random() < p else x for x in label]
"""
B1 = """
def bobot_propensitas(posisi, propensitas):
    return [round(1 / propensitas[p], 3) for p in posisi]
"""
B2 = """
def peluang_teramati(umur_hari, rata_tunda):
    import math
    return round(1 - math.exp(-umur_hari / rata_tunda), 4)
"""
B3 = """
def akurasi_per_biaya(akurasi, biaya):
    if biaya <= 0:
        return None
    return round(akurasi / biaya, 4)
"""
B4 = """
def pilih_tidak_pasti(prob, k):
    urut = sorted(range(len(prob)), key=lambda i: (abs(prob[i] - 0.5), i))
    return urut[:k]
"""
C1 = """
def kesepakatan_per_kelompok(a, b, kelompok):
    jumlah = {}
    sama = {}
    for x, y, g in zip(a, b, kelompok):
        jumlah[g] = jumlah.get(g, 0) + 1
        sama[g] = sama.get(g, 0) + (1 if x == y else 0)
    return {g: round(sama[g] / jumlah[g], 3) for g in jumlah}
"""
C2 = """
def bobot_penjawab(benar, total):
    import math
    acc = (benar + 1) / (total + 2)
    return round(math.log(acc / (1 - acc)), 3)
"""
C3 = """
def n_audit(p, galat, z=1.96):
    import math
    return math.ceil(round(z * z * p * (1 - p) / (galat * galat), 9))
"""
C4 = """
def psi(a, b):
    import math
    ta = sum(a.values())
    tb_ = sum(b.values())
    total = 0.0
    for k in set(a) | set(b):
        pa = max(a.get(k, 0) / ta, 1e-6)
        pb = max(b.get(k, 0) / tb_, 1e-6)
        total += (pa - pb) * math.log(pa / pb)
    return round(total, 4)
"""

l1 = lesson(
    "H3-02-1",
    "Kualitas label: kesepakatan, kappa, suara mayoritas, dan noise",
    35,
    [
        "Menghitung kesepakatan dan kappa antar penilai pada prevalensi berbeda",
        "Mengukur batas manfaat suara mayoritas bila kesalahan penilai berkorelasi",
        "Membandingkan ketahanan model terhadap noise label simetris dan asimetris",
        "Mendeteksi label yang kemungkinan salah lewat prediksi lintas validasi"
    ],
    [
        tb("Label adalah kebenaran yang dibuat", "Model supervised belajar dari label, dan label itu dibuat manusia atau sistem yang bisa salah. Kualitas label membatasi kualitas model, sehingga mengukurnya sama pentingnya dengan mengukur model. Pelajaran ini mulai dari cara mengukur kesepakatan antar penilai, lalu melihat apa yang terjadi pada model bila label noise."),
        tb("Kesepakatan dan kappa", "Dua penilai yang sering memberi label sama belum tentu bagus, karena sebagian kesepakatan terjadi kebetulan. Kappa Cohen mengoreksi kebetulan itu: ia membandingkan kesepakatan teramati dengan kesepakatan yang diharapkan bila kedua penilai memilih sesuai proporsi mereka sendiri secara acak. Nilai satu berarti sepakat penuh dan nol berarti tidak lebih baik dari kebetulan."),
        CC(X1, "Kode mensimulasikan dua penilai independen dengan akurasi yang sama pada dua puluh ribu butir, dengan prevalensi kelas positif lima puluh dan sembilan puluh lima persen. Untuk beberapa pasangan prevalensi dan akurasi, kode menghitung kesepakatan, kesepakatan kebetulan, dan kappa.", "kappa.py"),
        tb("Membaca kappa", "Pada prevalensi setengah dan akurasi sembilan puluh persen, kesepakatan sekitar nol koma delapan dua dua dan kappa sekitar nol koma enam empat tiga. Pada prevalensi sembilan puluh lima persen dengan penilai yang sama, kesepakatan tetap sekitar nol koma delapan satu delapan, tetapi kesepakatan kebetulan melonjak ke sekitar nol koma tujuh lima sembilan dan kappa hanya sekitar nol koma dua empat lima."),
        tb("Mengapa kesepakatan menipu", "Pada kelas yang sangat dominan, hampir semua jawaban acak pun sama, sehingga kesepakatan mentah tinggi walau penilainya tidak lebih baik. Penilai dengan akurasi sembilan puluh delapan persen pada prevalensi tinggi menghasilkan kappa sekitar nol koma enam enam sembilan, lebih rendah dari kappa pada prevalensi setengah yang sekitar nol koma sembilan dua satu. Penilai dengan akurasi tujuh puluh persen hanya mencapai kappa sekitar nol koma satu enam tujuh."),
        tb("Menafsirkan kappa", "Tidak ada ambang universal, tetapi kappa di bawah sekitar nol koma enam biasanya menandakan pedoman atau tugasnya bermasalah. Laporkan kappa bersama prevalensi kelas, karena kappa rendah pada kelas yang sangat timpang bisa berarti penilai baik tetapi ukurannya sensitif, sedangkan kappa rendah pada kelas seimbang hampir selalu menandakan ketidaksepakatan nyata."),
        tb("Suara mayoritas", "Cara umum menaikkan kualitas label adalah meminta beberapa penilai dan mengambil suara mayoritas. Bila kesalahan penilai independen, mayoritas dari penilai yang masing masing benar tujuh puluh persen akan jauh lebih akurat. Namun kesalahan penilai jarang independen."),
        CC(X2, "Kode mensimulasikan empat puluh ribu butir dengan jumlah penilai ganjil dari satu sampai lima belas. Skenario independen memberi tiap penilai peluang benar nol koma tujuh. Skenario berkorelasi menjadikan dua puluh persen butir ambigu, tempat semua penilai hanya benar setengah kali, dan sisanya dengan peluang nol koma tujuh lima sehingga rata ratanya tetap nol koma tujuh.", "mayoritas.py"),
        tb("Membaca mayoritas", "Pada skenario independen, akurasi mayoritas naik dari sekitar nol koma tujuh pada satu penilai menjadi sekitar nol koma delapan tiga lima pada lima, nol koma sembilan pada sembilan, dan nol koma sembilan lima pada lima belas. Pada skenario berkorelasi, angkanya sekitar nol koma delapan satu enam pada lima penilai, nol koma delapan lima sembilan pada sembilan, dan hanya sekitar nol koma delapan delapan tujuh pada lima belas."),
        tb("Batas atas dari ambiguitas", "Butir ambigu tidak membaik dengan tambahan penilai, karena semuanya sama sama ragu. Pada contoh ini seperlima butir terkunci pada peluang setengah, sehingga akurasi tidak bisa melampaui sekitar nol koma sembilan walau penilainya tak terhingga. Menambah penilai ketika masalahnya ada pada pedoman hanya membuang uang, dan memperjelas pedoman lebih efektif."),
        tb("Noise label dan model", "Label tetap akan ada yang salah. Pertanyaannya seberapa peka model terhadapnya. Noise simetris menukar label dengan peluang sama di kedua kelas, sedangkan noise asimetris lebih sering menukar satu kelas, seperti penilai yang cenderung melewatkan kasus positif."),
        CC(X3, "Kode membuat delapan ribu contoh klasifikasi sintetis, melatih regresi logistik dan hutan acak pada label yang ditukar dengan peluang nol sampai empat puluh persen, lalu mengujinya pada label bersih. Satu skenario noise asimetris juga diuji.", "noise_label.py"),
        tb("Membaca ketahanan", "Regresi logistik hampir tidak terpengaruh noise simetris: akurasinya sekitar nol koma tujuh sembilan pada tanpa noise dan sekitar nol koma tujuh tujuh enam pada noise empat puluh persen. Hutan acak lebih akurat pada data bersih, sekitar nol koma sembilan dua lima, tetapi turun menjadi sekitar nol koma delapan empat tujuh pada noise tiga puluh persen dan sekitar nol koma tujuh lima enam pada empat puluh persen."),
        tb("Noise asimetris", "Pada noise asimetris, dengan positif tertukar tiga puluh lima persen dan negatif lima persen, akurasi regresi logistik turun ke sekitar nol koma enam delapan dua dan hutan acak ke sekitar nol koma tujuh sembilan empat. Noise yang timpang menggeser batas keputusan sehingga lebih merusak daripada noise simetris pada tingkat yang sebanding. Model yang lebih fleksibel menghafal noise, jadi ia lebih peka pada noise acak."),
        tb("Menemukan label yang salah", "Karena label yang salah sering tidak cocok dengan pola yang dipelajari model dari sisa data, prediksi lintas validasi dapat menandai kandidatnya. Item yang diberi probabilitas sangat rendah untuk label yang tertulis dicurigai salah label."),
        CC(X4, "Kode membuat empat ribu delapan ratus contoh latih dengan dua puluh persen label ditukar. Prediksi lintas validasi lima lipatan dipakai untuk menandai item yang probabilitas label tertulisnya di bawah ambang dua, tiga, dan empat persepuluh. Kode menghitung presisi dan recall penandaan, lalu membandingkan akurasi model pada label noise, setelah membuang yang ditandai, dan pada label bersih.", "temukan_label_salah.py"),
        tb("Membaca penandaan", "Pada ambang nol koma dua, sekitar dua ratus tujuh puluh lima item ditandai dengan presisi sekitar sembilan puluh delapan persen dan recall sekitar dua puluh tujuh persen. Pada ambang nol koma tiga, sekitar lima ratus sembilan puluh tujuh item dengan presisi sekitar sembilan puluh enam persen dan recall sekitar lima puluh tujuh persen. Pada nol koma empat, sekitar delapan ratus delapan puluh delapan item dengan presisi sekitar sembilan puluh persen dan recall sekitar delapan puluh persen."),
        tb("Hasil pembersihan", "Setelah membuang item yang ditandai pada ambang nol koma tiga, akurasi uji naik dari sekitar nol koma sembilan dua empat menjadi sekitar nol koma sembilan dua delapan, sedangkan label bersih sempurna memberi sekitar nol koma sembilan tiga empat. Perbaikannya kecil karena model linear tahan noise, tetapi daftar kandidat tetap berharga: ia mengarahkan peninjauan manusia ke item yang paling mungkin salah."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, kesalahan penilai dibuat acak atau lewat ambiguitas yang dirancang, noise label ditukar tanpa pola dunia nyata kecuali satu skenario asimetris, dan angka bergantung pada dataset sintetis serta model yang dipilih."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: melaporkan kesepakatan mentah tanpa kappa dan prevalensi; menambah penilai ketika masalahnya ambiguitas pedoman; menganggap semua model sama tahan terhadap noise; dan membuang label yang ditandai tanpa meninjau, sehingga ikut membuang kasus sulit yang sah."),
        tb("Ringkasan pelajaran", "Kappa mengoreksi kebetulan dan harus dibaca bersama prevalensi. Suara mayoritas dibatasi oleh ambiguitas yang dibagi semua penilai. Noise asimetris dan model fleksibel lebih merugikan. Prediksi lintas validasi memberi daftar kandidat label salah untuk ditinjau."),
        E("H3-02-1-ex1", "mudah", "Tulis fungsi `kesepakatan(a, b)` yang mengembalikan bagian posisi tempat `a` dan `b` sama, dibulatkan tiga desimal, dan `None` bila `a` kosong.", ST("kesepakatan", "a, b"), PX("""
assert kesepakatan([1, 0, 1, 1], [1, 1, 1, 0]) == 0.5
assert kesepakatan([], []) is None
assert kesepakatan([1], [1]) == 1.0
assert kesepakatan([0, 0], [1, 1]) == 0.0
"""), "Hitung pasangan sama lalu bagi dengan panjang.", X(A1)),
        E("H3-02-1-ex2", "mudah", "Tulis fungsi `suara_mayoritas(suara)` yang mengembalikan label paling sering muncul. Bila seri, kembalikan label terkecil menurut urutan bawaan Python. Daftar kosong menghasilkan `None`.", ST("suara_mayoritas", "suara"), PX("""
assert suara_mayoritas([1, 1, 0]) == 1
assert suara_mayoritas([]) is None
assert suara_mayoritas(["a", "b"]) == "a"
assert suara_mayoritas([2, 2, 1, 1, 3]) == 1
"""), "Cari hitungan tertinggi lalu ambil minimum dari label yang memilikinya.", X(A3)),
        E("H3-02-1-ex3", "sedang", "Tulis fungsi `kappa_cohen(a, b)` untuk dua daftar label. Hitung kesepakatan teramati `po`, kesepakatan kebetulan `pe` sebagai jumlah hasil kali proporsi tiap label pada `a` dan `b`, lalu `(po - pe) / (1 - pe)` dibulatkan tiga desimal. Kembalikan `1.0` bila `pe` sama dengan satu dan `None` bila kosong.", ST("kappa_cohen", "a, b"), PX("""
assert kappa_cohen([1, 1, 0, 0], [1, 1, 0, 0]) == 1.0
assert kappa_cohen([1, 0, 1, 0], [1, 0, 0, 1]) == 0.0
assert kappa_cohen([], []) is None
assert kappa_cohen([1, 1, 1, 1], [1, 1, 1, 1]) == 1.0
assert kappa_cohen([1, 1, 1, 0], [1, 1, 0, 0]) == 0.5
"""), "Jumlahkan proporsi kebetulan untuk semua label yang muncul di kedua daftar.", X(A2)),
        E("H3-02-1-ex4", "menantang", "Tulis fungsi `acak_noise(label, p, benih)` yang mengembalikan daftar baru dengan label biner ditukar dengan peluang `p`, memakai `random.Random(benih)` dan satu panggilan `rng.random()` per label secara berurutan. Daftar asli tidak boleh berubah. Impor `random` di dalam fungsi.", ST("acak_noise", "label, p, benih"), PX("""
x = [0, 1] * 50
y = acak_noise(x, 0.3, 1)
assert len(y) == 100
assert acak_noise(x, 0, 1) == x
assert acak_noise(x, 1, 1) == [1 - v for v in x]
assert y == acak_noise(x, 0.3, 1)
assert x == [0, 1] * 50
assert 15 < sum(a != b for a, b in zip(x, y)) < 45
"""), "Tukar label dengan satu dikurangi label bila bilangan acak kurang dari p.", X(A4)),
    ],
    [
        M("Melaporkan kesepakatan mentah tanpa kappa dan prevalensi.", "Laporkan kappa, prevalensi kelas, dan kesepakatan per kelas."),
        M("Menambah penilai ketika masalahnya ambiguitas pedoman.", "Perjelas pedoman dan periksa butir yang paling tidak disepakati lebih dulu."),
        M("Membuang semua label yang ditandai tanpa meninjau.", "Tinjau kandidat dan simpan kasus sulit yang sah."),
    ],
    [
        Q("Mengapa kappa pada prevalensi sembilan puluh lima persen rendah walau kesepakatan sekitar nol koma delapan satu?", ["Sebagian besar kesepakatan terjadi kebetulan karena kelas sangat dominan", "Penilai tidak independen", "Datanya kecil", "Kappa salah hitung"], 0, "Kesepakatan kebetulan sekitar nol koma tujuh lima sembilan.", hint="Kebetulan."),
        Q("Mengapa akurasi mayoritas berkorelasi menyentuh batas sekitar nol koma sembilan?", ["Butir ambigu tidak membaik dengan tambahan penilai karena semuanya ragu", "Penilai tidak cukup banyak", "Pedoman terlalu jelas", "Data terlalu besar"], 0, "Seperlima butir terkunci pada peluang setengah.", hint="Ambigu."),
        Q("Model mana yang lebih peka terhadap noise label simetris tiga puluh persen pada contoh?", ["Hutan acak", "Regresi logistik", "Keduanya sama", "Tidak ada"], 0, "Hutan acak turun dari sekitar nol koma sembilan dua lima ke nol koma delapan empat tujuh.", hint="Menghafal."),
        Q("Mengapa noise asimetris lebih merusak pada tingkat yang sebanding?", ["Menggeser batas keputusan ke satu arah", "Menambah data", "Mengurangi fitur", "Memperkecil kelas"], 0, "Akurasi regresi logistik turun ke sekitar nol koma enam delapan dua.", hint="Batas keputusan."),
        Q("Apa kegunaan utama prediksi lintas validasi pada label?", ["Memberi daftar kandidat label salah untuk ditinjau", "Mempercepat pelatihan", "Mengganti penilai", "Menambah kelas"], 0, "Ambang nol koma tiga menandai sekitar lima ratus sembilan puluh tujuh item dengan presisi tinggi.", hint="Kandidat."),
    ],
    [
        "Kappa mengoreksi kesepakatan kebetulan dan dibaca bersama prevalensi kelas.",
        "Suara mayoritas dibatasi oleh ambiguitas yang dibagi semua penilai.",
        "Noise asimetris dan model fleksibel lebih merugikan daripada noise simetris pada model sederhana.",
        "Prediksi lintas validasi mengarahkan peninjauan manusia ke label yang paling mungkin salah.",
    ],
    [],
)

l2 = lesson(
    "H3-02-2",
    "Sumber label: umpan balik alami, label tertunda, biaya, dan active learning",
    35,
    [
        "Menunjukkan bias posisi pada klik sebagai label dan mengoreksinya dengan bobot paparan",
        "Mengukur kekurangan label positif akibat konversi yang tertunda",
        "Membandingkan strategi pelabelan menurut akurasi dan biaya",
        "Membandingkan active learning dengan pelabelan acak pada kelas langka"
    ],
    [
        tb("Dari mana label datang", "Label berasal dari dua sumber besar. Label tangan dibuat penilai manusia dan mahal tetapi dapat dikendalikan. Label alami berasal dari perilaku pengguna atau hasil nyata, seperti klik, pembelian, atau pembayaran tepat waktu. Label alami murah dan melimpah, tetapi dibentuk oleh sistem yang menghasilkannya, sehingga membawa bias."),
        tb("Klik sebagai label", "Mengambil klik sebagai tanda relevansi tampak masuk akal. Namun item di posisi atas dilihat lebih sering, jadi ia lebih sering diklik walau tidak lebih relevan. Selain itu, model lama yang menentukan posisi, sehingga label baru ikut mewarisi pilihannya."),
        CC(Y1, "Kode membuat lima puluh item dengan relevansi sebenarnya dan skor model lama yang berkorelasi sedang dengan relevansi. Sebanyak enam puluh ribu tampilan, sepuluh item dipilih lebih sering bila skor lama tinggi dan diurutkan menurut skor itu. Peluang melihat posisi turun sebagai satu per nomor posisi. Kode membandingkan klik per tampilan dengan klik per paparan.", "bias_posisi.py"),
        tb("Membaca koreksi", "Korelasi skor model lama dengan relevansi sebenarnya sekitar nol koma enam sembilan lima. Klik per tampilan memiliki korelasi sekitar nol koma sembilan empat tiga dengan relevansi, sedangkan klik per paparan, yaitu klik dibagi jumlah peluang dilihat, mencapai sekitar nol koma sembilan delapan satu. Dari sepuluh item paling relevan, hanya tujuh yang masuk sepuluh teratas menurut klik mentah, dan sepuluh menurut taksiran berbobot paparan."),
        tb("Syarat koreksi", "Koreksi ini bekerja karena contohnya mengetahui peluang dilihat tiap posisi. Pada sistem nyata peluang itu harus ditaksir, misalnya dengan mengacak posisi pada sebagian kecil lalu lintas. Tanpa data seperti itu, kita tidak bisa memisahkan relevansi dari posisi, dan melatih model pada klik mentah memperkuat pilihan model lama."),
        tb("Label yang datang terlambat", "Banyak label muncul beberapa hari setelah kejadian: pembelian setelah menambah ke keranjang, gagal bayar setelah pinjaman diberikan, pengembalian barang. Data yang terlalu baru terlihat seolah memiliki sedikit positif, padahal labelnya belum tiba."),
        CC(Y2, "Kode mensimulasikan enam puluh hari dengan laju konversi sebenarnya sepuluh persen dan tunda eksponensial rata rata tiga hari. Pada hari keenam puluh, kode menghitung laju konversi yang teramati menurut umur kejadian dan membandingkannya dengan rumus teori.", "label_tertunda.py"),
        tb("Membaca tunda", "Kejadian berumur satu hari baru menunjukkan laju sekitar nol koma nol dua enam dan hanya sekitar dua puluh enam persen konversinya yang terlihat. Umur dua sampai tiga hari menunjukkan sekitar nol koma nol lima enam sembilan, umur empat sampai tujuh hari sekitar nol koma nol delapan satu lima, dan umur delapan sampai empat belas hari sekitar nol koma nol sembilan lima lima. Setelah lebih dari dua minggu, laju kembali sekitar nol koma satu."),
        tb("Akibat bagi pelatihan", "Pada tujuh hari terbaru laju positif teramati sekitar nol koma nol enam enam lima, sedangkan sisanya sekitar nol koma sembilan sembilan enam. Model yang dilatih pada data terbaru belajar bahwa konversi lebih jarang daripada yang sebenarnya, dan prediksinya terlalu rendah. Teori dan simulasi cocok, jadi bentuk keterlambatan dapat diperkirakan."),
        tb("Menangani label tertunda", "Ada beberapa cara. Tunggu sampai sebagian besar label tiba sebelum melatih, dan catat berapa lama menunggu. Kecualikan data yang terlalu baru dari pelatihan. Atau gunakan model yang memperhitungkan tunda, yang tidak dibahas di sini. Apa pun caranya, jangan mengevaluasi model pada data yang labelnya belum matang."),
        tb("Biaya dan kualitas", "Pelabelan manual selalu berhadapan dengan anggaran. Pekerja massal murah tetapi kurang akurat, ahli mahal tetapi akurat, dan ada strategi gabungan yang meminta ahli hanya pada butir yang diragukan."),
        CC(Y3, "Kode mensimulasikan seratus ribu butir dengan pekerja massal berakurasi nol koma tujuh lima dan biaya satu, serta ahli berakurasi nol koma sembilan lima dan biaya lima. Strategi satu pekerja, mayoritas tiga dan lima pekerja, satu ahli, dan tiga pekerja dengan ahli bila tidak bulat dibandingkan menurut akurasi dan biaya.", "biaya_pelabelan.py"),
        tb("Membaca biaya", "Satu pekerja menghasilkan akurasi sekitar nol koma tujuh lima dengan biaya satu. Mayoritas tiga pekerja sekitar nol koma delapan empat dengan biaya tiga dan mayoritas lima pekerja sekitar nol koma sembilan dengan biaya lima. Satu ahli memberi sekitar nol koma sembilan lima dengan biaya yang sama, lima. Dengan biaya sama, ahli lebih akurat daripada lima pekerja."),
        tb("Strategi gabungan", "Tiga pekerja dengan ahli hanya bila tidak bulat menghasilkan akurasi sekitar nol koma sembilan lima enam dengan biaya rata rata sekitar lima koma delapan satu per butir. Sekitar lima puluh enam persen butir tidak bulat sehingga ahli dipakai pada lebih dari separuh butir. Strategi ini lebih akurat dari ahli saja, tetapi sedikit lebih mahal, dan hasilnya bergantung pada asumsi kesalahan pekerja yang independen."),
        tb("Active learning", "Bila label mahal dan butir tak berlabel melimpah, kita dapat memilih butir yang paling bermanfaat untuk dilabeli. Penarikan ketidakpastian memilih butir yang prediksi modelnya paling dekat dengan batas keputusan. Manfaatnya besar terutama pada kelas langka, tempat pelabelan acak menghabiskan anggaran pada contoh negatif yang mudah."),
        CC(Y4, "Kode membuat kolam tiga puluh ribu butir dengan tiga persen positif. Dimulai dari enam puluh butir acak ditambah dua positif, kode menambah dua puluh label tiap putaran dengan dua strategi, acak dan ketidakpastian, sampai empat ratus dua. Kode mencatat F1 kelas positif pada data uji dan jumlah positif yang sudah dilabeli, rata rata lima ulangan.", "active_learning.py"),
        tb("Membaca strategi", "Pada seratus dua label, acak menemukan sekitar lima koma empat positif dan ketidakpastian sekitar tujuh koma dua. Pada dua ratus dua label, sekitar tujuh koma dua lawan enam belas koma enam. Pada empat ratus dua label, sekitar dua belas koma delapan lawan tiga puluh lima koma dua. F1 pada contoh ini kira kira nol koma lima dua untuk ketidakpastian dan nol koma empat empat untuk acak pada akhir."),
        tb("Arti hasilnya", "Perbedaan terbesar terlihat pada jumlah positif yang ditemukan, hampir tiga kali lipat pada anggaran yang sama. F1 acak tidak naik saat label bertambah, sekitar nol koma empat delapan enam pada awal dan nol koma empat empat pada akhir, sebab sampel acak hampir seluruhnya negatif. Active learning juga punya risiko: butir yang dipilih bukan sampel acak, jadi jangan dipakai untuk menaksir kinerja tanpa pembobotan."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, pekerja dianggap membuat kesalahan independen, tunda konversi mengikuti distribusi eksponensial yang diasumsikan, dan active learning diuji pada dua fitur dengan model linear sederhana."),
        tb("Mengapa posisi mengubah klik", "Peluang klik pada contoh dihitung sebagai peluang dilihat dikalikan relevansi. Karena peluang dilihat turun menurut nomor posisi, dua item dengan relevansi sama dapat memiliki jumlah klik yang sangat berbeda. Taksiran berbobot paparan membagi klik dengan jumlah peluang dilihat yang sudah dikumpulkan, sehingga pengaruh posisi hilang dan yang tersisa adalah relevansi."),
        tb("Mengapa tunda perlu dipantau", "Tunda konversi tidak tetap. Kampanye, hari libur, atau perubahan alur pembayaran dapat memanjangkan rata rata tunda. Bila rata rata tunda berubah, laju yang teramati pada umur tertentu ikut berubah walau perilaku pengguna sama. Karena itu kurva laju menurut umur sebaiknya dihitung ulang secara berkala dan dibandingkan."),
        tb("Memilih strategi biaya", "Pilihan antara pekerja massal, ahli, dan strategi gabungan bergantung pada nilai satu kesalahan. Bila satu label salah hanya merugikan sedikit, pekerja massal dengan mayoritas cukup. Bila kesalahan mahal, ahli atau strategi gabungan lebih masuk akal. Hitung biaya total, yaitu biaya label ditambah biaya kesalahan, sebelum memutuskan."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: memakai klik mentah sebagai relevansi; melatih pada data yang labelnya belum matang; mengira menambah pekerja selalu lebih murah daripada ahli; dan memakai butir hasil active learning untuk menaksir kinerja model."),
        tb("Ringkasan pelajaran", "Klik harus dikoreksi dengan peluang paparan. Label tertunda membuat data terbaru tampak punya sedikit positif. Strategi pelabelan dinilai dari akurasi dan biaya bersama. Active learning memperbanyak positif yang ditemukan pada kelas langka."),
        E("H3-02-2-ex1", "mudah", "Tulis fungsi `bobot_propensitas(posisi, propensitas)` yang mengembalikan daftar `1 / propensitas[p]` dibulatkan tiga desimal untuk tiap `p` pada `posisi`.", ST("bobot_propensitas", "posisi, propensitas"), PX("""
assert bobot_propensitas([0, 1, 2], [1.0, 0.5, 0.25]) == [1.0, 2.0, 4.0]
assert bobot_propensitas([], [1.0]) == []
assert bobot_propensitas([1], [1.0, 0.3]) == [3.333]
"""), "Posisi dipakai sebagai indeks pada daftar propensitas.", X(B1)),
        E("H3-02-2-ex2", "mudah", "Tulis fungsi `peluang_teramati(umur_hari, rata_tunda)` yang mengembalikan peluang konversi sudah teramati, yaitu `1 - exp(-umur_hari / rata_tunda)`, dibulatkan empat desimal. Impor `math` di dalam fungsi.", ST("peluang_teramati", "umur_hari, rata_tunda"), PX("""
assert peluang_teramati(0, 3) == 0.0
assert peluang_teramati(3, 3) == 0.6321
assert peluang_teramati(30, 3) == 1.0
"""), "Pakai math.exp.", X(B2)),
        E("H3-02-2-ex3", "sedang", "Tulis fungsi `akurasi_per_biaya(akurasi, biaya)` yang mengembalikan akurasi dibagi biaya, dibulatkan empat desimal, dan `None` bila biaya tidak positif.", ST("akurasi_per_biaya", "akurasi, biaya"), PX("""
assert akurasi_per_biaya(0.9, 3) == 0.3
assert akurasi_per_biaya(0.9, 0) is None
assert akurasi_per_biaya(0.95, 5) == 0.19
"""), "Periksa biaya sebelum membagi.", X(B3)),
        E("H3-02-2-ex4", "menantang", "Tulis fungsi `pilih_tidak_pasti(prob, k)` yang mengembalikan indeks `k` butir dengan `abs(p - 0.5)` terkecil, diurutkan dari yang paling tidak pasti, dengan indeks lebih kecil lebih dulu bila sama.", ST("pilih_tidak_pasti", "prob, k"), PX("""
assert pilih_tidak_pasti([0.9, 0.5, 0.1, 0.45, 0.55], 2) == [1, 3]
assert pilih_tidak_pasti([], 3) == []
assert pilih_tidak_pasti([0.2, 0.8], 5) == [0, 1]
assert pilih_tidak_pasti([0.4, 0.6], 1) == [0]
"""), "Urutkan indeks dengan kunci pasangan jarak dan indeks.", X(B4)),
    ],
    [
        M("Memakai klik mentah sebagai ukuran relevansi.", "Bagi klik dengan peluang dilihat dan acak sebagian posisi untuk menaksir peluang itu."),
        M("Melatih pada data yang labelnya belum matang.", "Tunggu label tiba atau kecualikan data terbaru, dan catat lama menunggu."),
        M("Memakai butir hasil active learning untuk menaksir kinerja model.", "Taksir kinerja dari sampel terpisah dengan peluang yang diketahui."),
    ],
    [
        Q("Mengapa klik mentah menyesatkan sebagai label relevansi?", ["Item di posisi atas dilihat lebih sering sehingga lebih sering diklik", "Klik selalu acak", "Klik terlalu sedikit", "Relevansi tidak berubah"], 0, "Taksiran berbobot paparan memiliki korelasi lebih tinggi dengan relevansi.", hint="Posisi."),
        Q("Mengapa data tujuh hari terbaru tampak memiliki laju positif yang rendah?", ["Konversi yang tertunda belum tiba", "Pengguna berubah", "Data hilang", "Model salah"], 0, "Laju teramati sekitar nol koma nol enam enam lima dibanding nol koma nol sembilan sembilan enam.", hint="Tunda."),
        Q("Pada biaya lima, mana yang lebih akurat dalam contoh?", ["Satu ahli", "Mayoritas lima pekerja", "Satu pekerja", "Sama"], 0, "Sekitar nol koma sembilan lima dibanding nol koma sembilan.", hint="Biaya sama."),
        Q("Apa keuntungan utama active learning pada kelas langka?", ["Menemukan lebih banyak contoh positif untuk anggaran label yang sama", "Mengurangi fitur", "Menghapus bias", "Mempercepat inferensi"], 0, "Sekitar tiga puluh lima positif lawan dua belas koma delapan pada empat ratus dua label.", hint="Positif."),
        Q("Mengapa butir hasil active learning tidak cocok untuk menaksir kinerja?", ["Butir dipilih menurut ketidakpastian sehingga bukan sampel acak", "Terlalu sedikit", "Tidak berlabel", "Terlalu mudah"], 0, "Butir dipilih karena dekat batas keputusan, bukan diambil acak dari kolam.", hint="Tidak acak."),
    ],
    [
        "Klik sebagai label perlu dibagi peluang paparan agar bias posisi berkurang.",
        "Label tertunda membuat data terbaru tampak punya sedikit positif.",
        "Bandingkan strategi pelabelan menurut akurasi dan biaya bersama, dengan asumsi kesalahan yang jelas.",
        "Active learning memperbanyak positif yang ditemukan tetapi menghasilkan sampel yang tidak acak.",
    ],
    [],
)

l3 = lesson(
    "H3-02-3",
    "Pedoman, kualitas penilai, audit, dan pemantauan label",
    35,
    [
        "Menunjukkan bahwa pedoman yang ambigu menurunkan kesepakatan dan kappa",
        "Menaksir akurasi penilai dari butir emas dan memberi bobot pada suara mereka",
        "Menghitung ukuran sampel audit untuk menaksir laju salah label",
        "Mendeteksi pergeseran distribusi label dengan PSI"
    ],
    [
        tb("Label dimulai dari pedoman", "Kualitas label tidak hanya ditentukan penilai. Pedoman yang menjelaskan batas tiap kelas menentukan seberapa sering dua orang yang teliti tetap berbeda pendapat. Butir yang ambigu membuat penilai terpaksa menebak, sehingga perbaikan pedoman sering lebih murah daripada menambah penilai."),
        CC(Z1, "Kode mensimulasikan empat puluh ribu butir dengan tingkat ambiguitas yang berbeda dan dua penilai independen. Peluang benar tiap penilai turun sebagai satu dikurangi setengah ambiguitas. Kode membandingkan pedoman lama dengan pedoman yang diperjelas sehingga ambiguitas menjadi enam puluh persen dari semula, lalu merinci kesepakatan menurut kelompok ambiguitas.", "pedoman_ambigu.py"),
        tb("Membaca pedoman", "Dengan pedoman lama, kesepakatan sekitar nol koma delapan nol empat dan kappa sekitar nol koma enam nol tujuh, dengan ambiguitas rata rata sekitar nol koma dua lima satu. Setelah pedoman diperjelas, kesepakatan naik ke sekitar nol koma delapan enam enam dan kappa ke sekitar nol koma tujuh tiga dua, dengan ambiguitas rata rata sekitar nol koma satu empat sembilan."),
        tb("Per kelompok ambiguitas", "Butir dengan ambiguitas rendah, sampai nol koma dua, memiliki kesepakatan sekitar nol koma sembilan satu dan mencakup sekitar empat puluh sembilan persen butir. Kelompok menengah memiliki kesepakatan sekitar nol koma tujuh dua tujuh. Kelompok paling ambigu hanya sekitar dua belas persen butir tetapi kesepakatannya sekitar nol koma lima delapan empat. Masalah terkonsentrasi pada butir ambigu, jadi contoh butir sulit sebaiknya masuk ke pedoman."),
        tb("Penilai tidak setara", "Dalam kelompok penilai, kemampuan jarang seragam. Sebagian penilai teliti, sebagian lelah, sebagian asal menjawab. Memberi bobot sama pada semua suara membuang informasi. Bila sebagian butir dilabeli ulang oleh ahli sebagai butir emas, kita dapat menaksir akurasi tiap penilai dan memberi bobot menurut keandalannya."),
        CC(Z2, "Kode membuat dua belas penilai: delapan dengan akurasi nol koma delapan lima, tiga dengan nol koma enam lima, dan satu menjawab acak. Tiap butir dilabeli lima penilai dan sepuluh persen butir adalah butir emas. Kode menaksir akurasi tiap penilai dari butir emas, memberi bobot log odds, lalu membandingkan suara berbobot dengan mayoritas biasa.", "bobot_penilai.py"),
        tb("Membaca bobot", "Taksiran akurasi dari butir emas dekat dengan nilai sebenarnya: sekitar nol koma delapan empat sampai nol koma delapan enam untuk delapan penilai baik, sekitar nol koma enam enam untuk tiga penilai sedang, dan sekitar nol koma empat delapan untuk penilai acak. Bobotnya tinggi, sekitar satu koma enam sampai satu koma delapan, untuk penilai baik, rendah untuk penilai sedang, dan hampir nol atau sedikit negatif untuk penilai acak."),
        tb("Hasil pembobotan", "Mayoritas biasa menghasilkan akurasi label sekitar nol koma sembilan satu sembilan dan suara berbobot sekitar nol koma sembilan tiga sembilan. Selisih hampir dua poin persen itu diperoleh tanpa menambah biaya pelabelan, hanya dengan memanfaatkan butir emas. Ada syarat: butir emas harus mewakili butir biasa dan penilai tidak boleh tahu mana yang emas."),
        tb("Audit sampel", "Setelah label jadi, kita masih perlu tahu seberapa besar laju salahnya. Audit memeriksa sampel acak oleh ahli. Ukuran sampel untuk menaksir proporsi dengan margin tertentu mengikuti rumus z kuadrat kali p kali satu dikurangi p, dibagi kuadrat margin, dengan z sekitar satu koma sembilan enam untuk tingkat kepercayaan sembilan puluh lima persen."),
        CC(Z3, "Kode menghitung ukuran sampel yang dibutuhkan untuk beberapa laju salah dan margin, lalu mensimulasikan dua ribu kali audit pada lima puluh ribu label dengan laju salah sebenarnya sekitar nol koma satu dua untuk memeriksa cakupan interval kepercayaan.", "ukuran_audit.py"),
        tb("Membaca ukuran audit", "Untuk laju salah sekitar sepuluh persen dengan margin lima poin persen diperlukan sekitar seratus tiga puluh sembilan butir, dan dengan margin dua poin sekitar delapan ratus enam puluh lima. Untuk laju salah lima puluh persen, kasus terburuk, margin lima poin memerlukan tiga ratus delapan puluh lima butir dan margin dua poin sekitar dua ribu empat ratus satu."),
        tb("Simulasi cakupan", "Pada simulasi, sampel seratus butir menghasilkan cakupan sekitar nol koma sembilan empat satu dengan lebar interval sekitar nol koma satu dua enam. Sampel tiga ratus delapan puluh lima menghasilkan cakupan sekitar nol koma sembilan empat enam dengan lebar sekitar nol koma nol enam empat. Sampel dua ribu menghasilkan lebar sekitar nol koma nol dua delapan. Cakupan mendekati sembilan puluh lima persen, sedangkan lebar menyempit seiring sampel membesar."),
        tb("Memantau label sepanjang waktu", "Definisi kelas, kebijakan moderasi, dan perilaku penilai dapat berubah. Distribusi label per bulan adalah sinyal sederhana: bila proporsi kelas bergeser tajam, entah dunia berubah atau definisi label berubah. Indeks stabilitas populasi, PSI, merangkum selisih dua distribusi dalam satu angka."),
        CC(Z4, "Kode membuat dua belas bulan dengan dua ribu label per bulan. Mulai bulan ketujuh, definisi kelas ketiga diperluas sehingga proporsinya naik dari sepuluh persen ke dua puluh persen. Distribusi dasar diambil dari tiga bulan pertama, lalu PSI tiap bulan dihitung terhadap dasar itu dengan dua ambang.", "psi_label.py"),
        tb("Membaca PSI", "Pada bulan pertama sampai keenam PSI hanya sekitar nol koma nol nol nol dua sampai nol koma nol nol lima empat. Mulai bulan ketujuh PSI naik ke sekitar nol koma nol sembilan enam satu, dan bulan berikutnya sekitar nol koma satu dua dua, nol koma nol sembilan dua, nol koma nol sembilan sembilan, nol koma nol tujuh tiga lima, dan nol koma nol sembilan enam delapan."),
        tb("Memilih ambang", "Dengan ambang nol koma satu, hanya bulan kedelapan yang ditandai, sehingga ambang itu melewatkan hampir seluruh pergeseran pada contoh ini. Dengan ambang nol koma nol lima, bulan ketujuh sampai kedua belas semuanya ditandai dan tidak ada alarm palsu sebelumnya. Ambang umum hanyalah titik awal dan perlu dikalibrasi dengan data sendiri, dan satu bulan di atas ambang sebaiknya memicu pemeriksaan, bukan keputusan otomatis."),
        tb("Batas contoh", "Contoh ini terbatas. Semua data adalah simulasi, dua penilai dianggap independen, bobot log odds mengandaikan kesalahan penilai independen antarbutir, butir emas dianggap benar sepenuhnya, dan pergeseran definisi pada contoh PSI tegas dan satu kali saja."),
        tb("Mengapa pedoman perlu contoh", "Aturan tertulis jarang cukup untuk butir yang berada di perbatasan antar kelas. Contoh butir sulit beserta alasan labelnya menunjukkan penilai di mana garis ditarik. Tiap kali dua penilai berbeda pada suatu butir, catat butirnya, putuskan labelnya, dan tambahkan ke pedoman. Siklus ini membuat kesepakatan naik dari putaran ke putaran."),
        tb("Menjaga butir emas", "Butir emas perlu diperbarui. Bila pedoman berubah, label emas lama bisa ikut salah. Sebagian butir emas sebaiknya disisipkan acak di antara pekerjaan biasa agar penilai tidak membedakannya, dan penilai yang akurasinya jatuh pada butir emas sebaiknya diberi umpan balik atau ditinjau ulang."),
        tb("Dari PSI ke tindakan", "Bila PSI melewati ambang, langkah pertama adalah memeriksa penyebabnya. Apakah dunia benar benar berubah, apakah definisi kelas diperluas, atau apakah penilai baru bekerja dengan standar lain. Jawabannya menentukan apakah model perlu dilatih ulang, pedoman diperbaiki, atau butir lama dilabeli ulang. Mengganti model tanpa memeriksa label hanya menyembunyikan masalah."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menambah penilai padahal pedomannya ambigu; memberi bobot sama pada penilai yang kualitasnya berbeda; mengaudit sampel yang tidak acak; dan memakai ambang PSI tanpa kalibrasi."),
        tb("Ringkasan pelajaran", "Perbaiki pedoman pada butir ambigu lebih dulu. Taksir akurasi penilai dari butir emas dan beri bobot suara mereka. Hitung ukuran audit dari laju salah dan margin yang diinginkan. Pantau distribusi label tiap periode dengan PSI dan kalibrasi ambangnya."),
        E("H3-02-3-ex1", "mudah", "Tulis fungsi `kesepakatan_per_kelompok(a, b, kelompok)` yang mengembalikan kamus dari tiap kelompok ke proporsi posisi dengan `a` sama dengan `b`, dibulatkan tiga desimal. Daftar kosong menghasilkan kamus kosong.", ST("kesepakatan_per_kelompok", "a, b, kelompok"), PX("""
assert kesepakatan_per_kelompok([1, 1, 0, 0], [1, 0, 0, 0], ['a', 'a', 'b', 'b']) == {'a': 0.5, 'b': 1.0}
assert kesepakatan_per_kelompok([], [], []) == {}
assert kesepakatan_per_kelompok([1], [1], ['x']) == {'x': 1.0}
"""), "Kumpulkan hitungan sama dan total per kelompok.", X(C1)),
        E("H3-02-3-ex2", "sedang", "Tulis fungsi `bobot_penjawab(benar, total)` yang menaksir akurasi `(benar + 1) / (total + 2)` lalu mengembalikan `log(akurasi / (1 - akurasi))` dibulatkan tiga desimal. Impor `math` di dalam fungsi.", ST("bobot_penjawab", "benar, total"), PX("""
assert bobot_penjawab(9, 10) == 1.609
assert bobot_penjawab(0, 0) == 0.0
assert bobot_penjawab(5, 10) == 0.0
assert bobot_penjawab(1, 10) == -1.609
"""), "Pakai math.log.", X(C2)),
        E("H3-02-3-ex3", "sedang", "Tulis fungsi `n_audit(p, galat, z=1.96)` yang mengembalikan `ceil(z * z * p * (1 - p) / galat ** 2)`. Bulatkan hasil bagi ke sembilan desimal sebelum `ceil` agar galat floating point tidak menaikkan hasil. Impor `math` di dalam fungsi.", ST("n_audit", "p, galat, z=1.96"), PX("""
assert n_audit(0.5, 0.05) == 385
assert n_audit(0.1, 0.02) == 865
assert n_audit(0, 0.05) == 0
assert n_audit(0.5, 0.1, 1.0) == 25
"""), "Pakai math.ceil dan round.", X(C3)),
        E("H3-02-3-ex4", "menantang", "Tulis fungsi `psi(a, b)` yang menerima dua kamus hitungan per kelas. Ubah menjadi proporsi dengan nilai minimum `1e-6`, lalu kembalikan jumlah `(pa - pb) * log(pa / pb)` dibulatkan empat desimal. Kelas yang hilang dari salah satu kamus dianggap nol.", ST("psi", "a, b"), PX("""
assert psi({'a': 5, 'b': 5}, {'a': 5, 'b': 5}) == 0.0
assert psi({'a': 60, 'b': 40}, {'a': 50, 'b': 50}) == 0.0405
assert psi({'a': 1}, {'a': 1}) == 0.0
assert psi({'a': 10, 'b': 0}, {'a': 5, 'b': 5}) == 6.9077
"""), "Gabungkan kelas dari kedua kamus dan haluskan sebelum menghitung.", X(C4)),
    ],
    [
        M("Menambah penilai padahal pedoman ambigu.", "Perjelas pedoman dengan contoh butir sulit lebih dulu."),
        M("Memberi bobot sama pada semua penilai.", "Taksir akurasi dari butir emas dan beri bobot log odds."),
        M("Memakai ambang PSI umum tanpa kalibrasi.", "Hitung PSI pada periode stabil dan sesuaikan ambang dengan data sendiri."),
    ],
    [
        Q("Di mana kesepakatan penilai paling rendah pada contoh?", ["Butir dengan ambiguitas tinggi", "Butir mudah", "Butir pendek", "Butir baru"], 0, "Kelompok paling ambigu memiliki kesepakatan sekitar nol koma lima delapan empat.", hint="Ambiguitas."),
        Q("Dari mana akurasi penilai ditaksir pada contoh?", ["Butir emas yang dilabeli ahli", "Jumlah jawaban", "Waktu menjawab", "Panjang teks"], 0, "Butir emas memberi jawaban benar yang dibandingkan dengan jawaban tiap penilai.", hint="Emas."),
        Q("Berapa kira kira butir audit untuk laju salah lima puluh persen dengan margin lima poin?", ["Sekitar tiga ratus delapan puluh lima", "Sekitar seratus", "Sekitar sepuluh ribu", "Sekitar dua puluh lima"], 0, "Rumusnya memberi tiga ratus delapan puluh lima.", hint="Kasus terburuk."),
        Q("Mengapa ambang PSI nol koma satu bermasalah pada contoh?", ["Hanya satu bulan yang ditandai walau pergeseran berlangsung enam bulan", "Terlalu banyak alarm palsu", "PSI selalu nol", "Bulan pertama ditandai"], 0, "Hanya bulan kedelapan yang melewati ambang itu.", hint="Hitung bulan."),
        Q("Apa syarat butir emas agar pembobotan bermanfaat?", ["Mewakili butir biasa dan tidak diketahui penilai", "Sebanyak mungkin", "Selalu mudah", "Dilabeli penilai yang sama"], 0, "Butir emas yang tidak mewakili atau diketahui penilai membuat taksiran bias.", hint="Representatif."),
    ],
    [
        "Pedoman ambigu menurunkan kesepakatan terutama pada butir sulit.",
        "Taksir akurasi penilai dari butir emas dan beri bobot suara.",
        "Ukuran audit mengikuti laju salah dan margin yang diinginkan.",
        "PSI memantau pergeseran label tetapi ambangnya perlu dikalibrasi.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = [{"book": "Designing Machine Learning Systems (Chip Huyen)", "chapters": "bab 3"}]
write_module("H3", 2, "Labeling", 105, [
    "Menilai kualitas label dengan kesepakatan, kappa, dan suara mayoritas",
    "Memilih sumber label dengan memperhitungkan bias, tunda, biaya, dan active learning",
    "Mengelola pedoman, kualitas penilai, audit, dan pemantauan label"
], [l1, l2, l3], video, REF)
