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

X1 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nd = buat_ab(benih=81, n=8000)\nt, y = d["t"], d["y"]\nya, na, yb, nb = int(y[t == 0].sum()), int((t == 0).sum()), int(y[t == 1].sum()), int((t == 1).sum())\ndiff, se = wald(ya, na, yb, nb)\nlo, hi = diff - 1.96 * se, diff + 1.96 * se\nmargin, biaya, impas = 45000, 1500, 1500 / 45000\nnilai = lambda e: e * margin - biaya\nprint("percobaan delapan ribu pelanggan, laju kontrol", round(ya / na, 4), "perlakuan", round(yb / nb, 4))\nprint("selisih", round(diff, 4), "selang", round(lo, 4), round(hi, 4), "titik impas", round(impas, 4))\nprint("nilai per pelanggan", round(nilai(diff)), "selang", round(nilai(lo)), round(nilai(hi)))\nprint("nilai bila diluncurkan ke seratus ribu pelanggan", round(100000 * nilai(diff)), "selang", round(100000 * nilai(lo)), round(100000 * nilai(hi)))\nkeputusan = "luncurkan" if lo > impas else ("hentikan" if hi < impas else "perlu data")\nprint("aturan batas bawah selang melawan impas menghasilkan", keputusan)\n'
X2 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nd = buat_ab(benih=81, n=8000)\nt, y, uang, kanal = d["t"], d["y"], d["uang"], d["kanal"]\ndef z_laju(m):\n    a, b = (m & (t == 0)), (m & (t == 1))\n    diff, se = wald(int(y[a].sum()), int(a.sum()), int(y[b].sum()), int(b.sum()))\n    return diff / se\ndef z_rata(v, m):\n    a, b = v[m & (t == 0)], v[m & (t == 1)]\n    se = math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))\n    return (b.mean() - a.mean()) / se\nsemua = np.ones(len(y), bool)\nmemesan = y == 1\nmetrik = [\n    ("laju pesan ulang", z_laju(semua)),\n    ("pengeluaran log satu tambah", z_rata(np.log1p(uang), semua)),\n    ("pengeluaran mentah", z_rata(uang, semua)),\n    ("laju kanal iklan", z_laju(kanal == 1)),\n    ("laju kanal organik", z_laju(kanal == 0)),\n    ("ukuran pesanan di antara pemesan", z_rata(uang, memesan)),\n]\np = [pval(z) for _, z in metrik]\nurut = np.argsort(p)\nm = len(p)\nholm = [0.0] * m\nmaks = 0.0\nfor rank, i in enumerate(urut):\n    maks = max(maks, min(1.0, (m - rank) * p[i]))\n    holm[i] = maks\nprint("enam metrik pada satu percobaan: nilai z, nilai p, Bonferroni, Holm")\nfor (nama, z), pi, hi in zip(metrik, p, holm):\n    print(nama, "z", round(z, 2), "p", round(pi, 4), "Bonferroni", round(min(1.0, m * pi), 4), "Holm", round(hi, 4))\n'
X3 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nd = buat_ab(benih=81, n=8000)\nt, y = d["t"], d["y"]\nya, na, yb, nb = int(y[t == 0].sum()), int((t == 0).sum()), int(y[t == 1].sum()), int((t == 1).sum())\ndiff, se = wald(ya, na, yb, nb)\nr = np.random.default_rng(5)\nB = 100000\ne = r.normal(diff, se, B)\nmargin = r.uniform(35000, 55000, B)\nbiaya = r.uniform(1000, 2000, B)\nnilai = 100000 * (e * margin - biaya)\nprint("seratus ribu undian: efek dari selisih dan galat baku, margin seragam tiga puluh lima sampai lima puluh lima ribu, biaya seragam seribu sampai dua ribu")\nprint("peluang nilai positif", round(float((nilai > 0).mean()), 3), "median", round(float(np.median(nilai))), "persentil lima", round(float(np.quantile(nilai, 0.05))), "persentil sembilan puluh lima", round(float(np.quantile(nilai, 0.95))))\nprint("kerugian harapan", round(float(np.maximum(-nilai, 0).mean())), "keuntungan harapan", round(float(np.maximum(nilai, 0).mean())))\nfor mg in (35000, 45000, 55000):\n    print("margin", mg, [round(100000 * (diff * mg - bi)) for bi in (1000, 1500, 2000)])\nprint("hanya dari ketidakpastian efek, peluang positif", round(float((100000 * (e * 45000 - 1500) > 0).mean()), 3))\n'
X4 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nd = buat_ab(benih=81, n=8000)\nt, y = d["t"], d["y"]\nya, na, yb, nb = int(y[t == 0].sum()), int((t == 0).sum()), int(y[t == 1].sum()), int((t == 1).sum())\ndiff, se = wald(ya, na, yb, nb)\nmu0, s0 = 0.02, 0.015\nprec = 1 / s0 ** 2 + 1 / se ** 2\nmu1 = (mu0 / s0 ** 2 + diff / se ** 2) / prec\ns1 = math.sqrt(1 / prec)\nnilai = lambda e: 100000 * (e * 45000 - 1500)\nr = np.random.default_rng(9)\nB = 100000\nth = r.normal(mu1, s1, B)\nsekarang = max(float(nilai(th).mean()), 0.0)\nprint("prior efek rata rata dua persen simpangan satu setengah persen, galat baku percobaan", round(se, 4))\nprint("posterior rata rata", round(mu1, 4), "simpangan", round(s1, 4), "peluang efek di atas impas", round(float((th > 1500 / 45000).mean()), 3))\nprint("nilai harapan keputusan sekarang", round(sekarang))\nprint("nilai dengan informasi sempurna", round(float(np.maximum(nilai(th), 0).mean())), "nilai informasi sempurna", round(float(np.maximum(nilai(th), 0).mean()) - sekarang))\nfor tambah in (3000, 8000, 30000):\n    se2 = math.sqrt(0.16 * 0.84 * 2 / tambah)\n    est = r.normal(th, se2)\n    pr = 1 / s1 ** 2 + 1 / se2 ** 2\n    mp = (mu1 / s1 ** 2 + est / se2 ** 2) / pr\n    nilai_d = np.maximum(nilai(mp), 0)\n    nilai_nyata = np.where(nilai(mp) > 0, nilai(th), 0)\n    print("tambahan", tambah, "per kelompok nilai harapan sesudah keputusan", round(float(nilai_nyata.mean())), "nilai informasi dari data tambahan", round(float(nilai_nyata.mean()) - sekarang))\n'
Y1 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\ndef dunia(benih, J=200):\n    r = np.random.default_rng(benih)\n    n = r.integers(1500, 8000, J)\n    benar = r.normal(0.01, 0.012, J)\n    pa = r.uniform(0.10, 0.20, J)\n    ya = r.binomial(n, pa)\n    yb = r.binomial(n, np.clip(pa + benar, 0.001, 0.999))\n    est = yb / n - ya / n\n    se = np.sqrt(ya / n * (1 - ya / n) / n + yb / n * (1 - yb / n) / n)\n    return benar, est, se\nb, e, s = dunia(1)\nmenang = (e / s) > 1.96\nprint("dua ratus percobaan, efek sebenarnya rata rata satu persen simpangan satu koma dua persen")\nprint("pemenang signifikan positif", int(menang.sum()), "efek sebenarnya rata rata pemenang", round(float(b[menang].mean()), 4), "estimasi rata rata pemenang", round(float(e[menang].mean()), 4))\nprint("semua percobaan efek sebenarnya rata rata", round(float(b.mean()), 4), "estimasi rata rata", round(float(e.mean()), 4))\nrasio = []\nfor k in range(100):\n    b, e, s = dunia(100 + k)\n    m = (e / s) > 1.96\n    if m.sum() > 0:\n        rasio.append(e[m].mean() / b[m].mean())\nprint("seratus dunia: estimasi pemenang dibagi efek sebenarnya pemenang rata rata", round(float(np.mean(rasio)), 2), "persentil sepuluh dan sembilan puluh", round(float(np.quantile(rasio, 0.1)), 2), round(float(np.quantile(rasio, 0.9)), 2))\n'
Y2 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\ndef dunia(benih, J=200):\n    r = np.random.default_rng(benih)\n    n = r.integers(1500, 8000, J)\n    benar = r.normal(0.01, 0.012, J)\n    pa = r.uniform(0.10, 0.20, J)\n    ya = r.binomial(n, pa)\n    yb = r.binomial(n, np.clip(pa + benar, 0.001, 0.999))\n    est = yb / n - ya / n\n    se = np.sqrt(ya / n * (1 - ya / n) / n + yb / n * (1 - yb / n) / n)\n    return benar, est, se\ndef shrink(e, s):\n    w = 1 / (s ** 2)\n    mu = (w * e).sum() / w.sum()\n    tau2 = max(float(e.var(ddof=1) - (s ** 2).mean()), 0.0)\n    g = tau2 / (tau2 + s ** 2)\n    return mu + g * (e - mu), mu, tau2, g\nb, e, s = dunia(1)\nsh, mu, tau2, g = shrink(e, s)\nprint("satu dunia: rata rata terbobot", round(float(mu), 4), "tau kuadrat", round(tau2, 6), "tau", round(math.sqrt(tau2), 4), "faktor penyusutan terkecil dan terbesar", round(float(g.min()), 2), round(float(g.max()), 2))\nprint("galat kuadrat rata rata mentah", round(float(((e - b) ** 2).mean()), 6), "setelah penyusutan", round(float(((sh - b) ** 2).mean()), 6))\na1, a2 = [], []\nfor k in range(100):\n    b, e, s = dunia(100 + k)\n    sh = shrink(e, s)[0]\n    a1.append(((e - b) ** 2).mean())\n    a2.append(((sh - b) ** 2).mean())\nprint("seratus dunia: galat kuadrat mentah", round(float(np.mean(a1)), 6), "setelah penyusutan", round(float(np.mean(a2)), 6), "penurunan persen", round(100 * (1 - float(np.mean(a2)) / float(np.mean(a1))), 1))\n'
Y3 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\ndef dunia(benih, J=200):\n    r = np.random.default_rng(benih)\n    n = r.integers(1500, 8000, J)\n    benar = r.normal(0.01, 0.012, J)\n    pa = r.uniform(0.10, 0.20, J)\n    ya = r.binomial(n, pa)\n    yb = r.binomial(n, np.clip(pa + benar, 0.001, 0.999))\n    est = yb / n - ya / n\n    se = np.sqrt(ya / n * (1 - ya / n) / n + yb / n * (1 - yb / n) / n)\n    return benar, est, se\ndef shrink(e, s):\n    w = 1 / (s ** 2)\n    mu = (w * e).sum() / w.sum()\n    tau2 = max(float(e.var(ddof=1) - (s ** 2).mean()), 0.0)\n    g = tau2 / (tau2 + s ** 2)\n    return mu + g * (e - mu), g\nR = []\nfor k in range(200):\n    b, e, s = dunia(300 + k)\n    sh, g = shrink(e, s)\n    top = lambda skor: np.argsort(-skor)[:10]\n    R.append([b[top(e)].mean(), e[top(e)].mean(), b[top(sh)].mean(), sh[top(sh)].mean(), b[top(e - 1.96 * s)].mean(), b[np.argsort(-b)[:10]].mean()])\nR = np.array(R)\nprint("dua ratus dunia, memilih sepuluh teratas dari dua ratus percobaan")\nprint("urut estimasi mentah: efek sebenarnya", round(float(R[:, 0].mean()), 4), "estimasi", round(float(R[:, 1].mean()), 4))\nprint("urut estimasi menyusut: efek sebenarnya", round(float(R[:, 2].mean()), 4), "estimasi menyusut", round(float(R[:, 3].mean()), 4))\nprint("urut batas bawah selang: efek sebenarnya", round(float(R[:, 4].mean()), 4), "pilihan sempurna", round(float(R[:, 5].mean()), 4))\n'
Y4 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nr = np.random.default_rng(11)\nJ = 30\nn = 3000\nbenar = r.normal(0.01, 0.012, J)\npa = r.uniform(0.10, 0.20, J)\nya = r.binomial(n, pa)\nyb = r.binomial(n, np.clip(pa + benar, 0.001, 0.999))\nest = yb / n - ya / n\nse = np.sqrt(ya / n * (1 - ya / n) / n + yb / n * (1 - yb / n) / n)\nkirim = est / se > 1.96\nprint("tiga puluh percobaan, dikirim bila signifikan positif:", int(kirim.sum()), "dikirim")\nprint("jumlah estimasi fitur terkirim", round(float(est[kirim].sum()), 4), "jumlah efek sebenarnya sesaat peluncuran", round(float(benar[kirim].sum()), 4))\nfor peluruhan in (1.0, 0.8, 0.6):\n    nyata = benar[kirim].sum() * peluruhan\n    M = 30000\n    h0 = r.binomial(M, 0.15)\n    h1 = r.binomial(M, 0.15 + nyata)\n    ukur = h1 / M - h0 / M\n    print("peluruhan", peluruhan, "efek gabungan sebenarnya", round(float(nyata), 4), "terukur oleh tahan keluar", round(float(ukur), 4), "rasio jumlah estimasi terhadap sebenarnya", round(float(est[kirim].sum() / nyata), 2))\n'
Z1 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nd = buat_ab(benih=81, n=8000)\nt, y, uang = d["t"], d["y"], d["uang"]\nya, na, yb, nb = int(y[t == 0].sum()), int((t == 0).sum()), int(y[t == 1].sum()), int((t == 1).sum())\ndiff, se = wald(ya, na, yb, nb)\nlo, hi = diff - 1.96 * se, diff + 1.96 * se\nimpas = 1500 / 45000\ndef kalimat(diff, lo, hi, impas):\n    a = f"Laju pesan ulang naik {diff * 100:.1f} poin persen (selang {lo * 100:.1f} sampai {hi * 100:.1f})."\n    if lo > impas:\n        b = "Seluruh selang berada di atas titik impas."\n    elif hi < impas:\n        b = "Seluruh selang berada di bawah titik impas."\n    else:\n        b = f"Titik impas {impas * 100:.1f} poin berada di dalam selang."\n    return a + " " + b\nprint(kalimat(diff, lo, hi, impas))\nprint(kalimat(0.05, 0.04, 0.06, impas))\nprint(kalimat(0.01, 0.0, 0.02, impas))\nprint("perlakuan memiliki", int(nb), "pelanggan dan kontrol", int(na), "laju", round(yb / nb * 100, 1), "persen lawan", round(ya / na * 100, 1), "persen")\nprint("pembulatan konsisten: selisih dari laju bulat", round(round(yb / nb * 100, 1) - round(ya / na * 100, 1), 1), "selisih dari angka tak dibulatkan", round((yb / nb - ya / na) * 100, 1))\n'
Z2 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nimport hashlib\ndef sidik(d):\n    h = hashlib.sha256()\n    for k in ("t", "y"):\n        h.update(np.asarray(d[k]).tobytes())\n    h.update(np.round(d["uang"], 2).tobytes())\n    return h.hexdigest()[:12]\na = buat_ab(benih=81, n=8000)\nb = buat_ab(benih=81, n=8000)\nc = buat_ab(benih=82, n=8000)\nprint("sidik data dengan benih sama", sidik(a), sidik(b), "benih lain", sidik(c))\na2 = buat_ab(benih=81, n=8000)\na2["y"] = a2["y"].copy()\na2["y"][0] = 1 - a2["y"][0]\nprint("sidik setelah satu baris diubah", sidik(a2))\nt, y = a["t"], a["y"]\ndef boot(B, benih):\n    r = np.random.default_rng(benih)\n    ia, ib = np.where(t == 0)[0], np.where(t == 1)[0]\n    s = np.empty(B)\n    for i in range(B):\n        s[i] = y[r.choice(ib, len(ib))].mean() - y[r.choice(ia, len(ia))].mean()\n    return np.quantile(s, 0.025), np.quantile(s, 0.975)\nprint("selang bootstrap dengan benih berbeda: simpangan batas bawah dan batas atas antar benih menurut jumlah ulang")\nfor B in (100, 400, 1600):\n    R = np.array([boot(B, k) for k in range(20)])\n    print("ulang", B, "simpangan batas bawah", round(float(R[:, 0].std()), 5), "batas atas", round(float(R[:, 1].std()), 5), "rata rata selang", round(float(R[:, 0].mean()), 4), round(float(R[:, 1].mean()), 4))\n'
Z3 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\ndef audit(d, benih=0):\n    t, y, uang = d["t"], d["y"], d["uang"]\n    n1, n0 = int(t.sum()), int((1 - t).sum())\n    n = n1 + n0\n    z = (n1 - n / 2) / math.sqrt(n / 4)\n    p_srm = pval(z)\n    smd = []\n    for k in ("pra", "n30"):\n        a, b = d[k][t == 0], d[k][t == 1]\n        smd.append(abs((b.mean() - a.mean()) / math.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)))\n    hilang = np.isnan(d["y"].astype(float))\n    ids = d["id"]\n    dup = 1 - len(set(ids.tolist())) / len(ids)\n    miss1 = float(np.isnan(d["uang"][t == 1]).mean())\n    miss0 = float(np.isnan(d["uang"][t == 0]).mean())\n    v = np.sort(np.nan_to_num(uang))[::-1]\n    top = v[: max(1, len(v) // 100)].sum() / v.sum()\n    return [("rasio sampel SRM p", p_srm, p_srm > 0.001), ("selisih baku terbesar kovariat", max(smd), max(smd) < 0.1), ("porsi id ganda", dup, dup < 0.001), ("selisih porsi hilang antar lengan", abs(miss1 - miss0), abs(miss1 - miss0) < 0.01), ("porsi uang dari satu persen teratas", top, top < 0.4)]\nd = buat_ab(benih=81, n=8000)\nd["id"] = np.arange(8000)\nr = np.random.default_rng(3)\nrusak = {k: v.copy() for k, v in d.items()}\nkeep = np.ones(8000, bool)\nkeep[np.where(rusak["t"] == 1)[0][: 400]] = False\nrusak = {k: v[keep] for k, v in rusak.items()}\nrusak["id"][:60] = rusak["id"][60:120]\nrusak["uang"] = rusak["uang"].astype(float)\nrusak["uang"][np.where(rusak["t"] == 1)[0][:150]] = np.nan\nprint("audit data bersih lalu data dengan masalah sengaja ditanam: empat ratus baris perlakuan hilang, enam puluh id ganda, seratus lima puluh nilai uang hilang di perlakuan")\nfor nama, d_ in (("bersih", d), ("bermasalah", rusak)):\n    for ket, nilai, ok in audit(d_):\n        print(nama, ket, round(float(nilai), 4), "lolos" if ok else "GAGAL")\n'
Z4 = '\nimport math\nimport numpy as np\n\ndef buat_ab(benih=21, n=6000, efek=(0.03, 0.06, 0.0)):\n    r = np.random.default_rng(benih)\n    kanal = r.choice(3, n, p=[0.40, 0.45, 0.15])\n    n30 = r.poisson(np.exp(-1.3 + 0.3 * (kanal == 2)))\n    pra = r.lognormal(np.log(100000), 0.6, n) * (1 + 0.5 * n30)\n    u = r.normal(0, 0.6, n)\n    logit = -1.7 + 0.5 * (kanal == 2) - 0.4 * (kanal == 1) + 0.35 * np.log(pra / 130000) + 0.5 * u + 0.35 * (n30 >= 1)\n    p0 = 1 / (1 + np.exp(-logit))\n    t = np.zeros(n, int)\n    t[r.permutation(n)[: n // 2]] = 1\n    tau = np.array(efek)[kanal]\n    y = (r.random(n) < np.clip(p0 + tau * t, 0, 1)).astype(int)\n    ukuran = r.lognormal(np.log(130000) + 0.3 * u + 0.4 * np.log(pra / 100000), 0.7) * np.where(t == 1, 0.92, 1.0)\n    uang = y * ukuran\n    return {"kanal": kanal, "n30": n30, "pra": pra, "t": t, "y": y, "uang": uang, "p0": p0}\n\ndef wald(ya, na, yb, nb):\n    pa, pb = ya / na, yb / nb\n    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)\n    return pb - pa, se\n\ndef pval(z):\n    return math.erfc(abs(z) / math.sqrt(2))\n\nr = np.random.default_rng(21)\nL = 4000\nn = 3000\nbenar = r.normal(0.01, 0.012, L)\npa = r.uniform(0.10, 0.20, L)\nya = r.binomial(n, pa)\nyb = r.binomial(n, np.clip(pa + benar, 0.001, 0.999))\nest = yb / n - ya / n\nse = np.sqrt(ya / n * (1 - ya / n) / n + yb / n * (1 - yb / n) / n)\nlo, hi = est - 1.96 * se, est + 1.96 * se\nmenang = est / se > 1.96\nM = 20000\nprint("empat ribu percobaan, dua puluh ribu pelanggan per lengan sesudah peluncuran")\nprint("semua percobaan: selang menutup efek sebenarnya", round(float(((lo <= benar) & (benar <= hi)).mean()), 3))\nprint("hanya pemenang signifikan", int(menang.sum()), "selang menutup efek sebenarnya", round(float(((lo <= benar) & (benar <= hi))[menang].mean()), 3))\nfor peluruhan in (1.0, 0.8, 0.6):\n    nyata = benar * peluruhan\n    p1 = np.clip(pa + nyata, 0.001, 0.999)\n    ukur = r.binomial(M, p1) / M - r.binomial(M, pa) / M\n    print("peluruhan", peluruhan, "pemenang: selang percobaan menutup hasil terukur sesudah peluncuran", round(float(((lo <= ukur) & (ukur <= hi))[menang].mean()), 3), "hasil terukur rata rata", round(float(ukur[menang].mean()), 4), "estimasi rata rata", round(float(est[menang].mean()), 4))\n'

A1 = """
def nilai_per_pelanggan(diff, margin, biaya):
    return round(diff * margin - biaya, 1)
"""
A2 = """
def holm(pvals, alpha):
    m = len(pvals)
    urut = sorted(range(m), key=lambda i: pvals[i])
    hasil = [False] * m
    for rank, i in enumerate(urut):
        if pvals[i] <= alpha / (m - rank):
            hasil[i] = True
        else:
            break
    return hasil
"""
A3 = """
def peluang_positif(nilai):
    if not nilai:
        return None
    return round(sum(1 for v in nilai if v > 0) / len(nilai), 3)
"""
A4 = """
def kerugian_harapan(nilai):
    if not nilai:
        return None
    return round(sum(max(-v, 0) for v in nilai) / len(nilai), 3)
"""
B1 = """
def penyusutan(est, se, mu, tau2):
    g = tau2 / (tau2 + se ** 2)
    return round(mu + g * (est - mu), 4)
"""
B2 = """
def estimasi_tau2(ests, ses):
    n = len(ests)
    if n < 2:
        return None
    m = sum(ests) / n
    var = sum((e - m) ** 2 for e in ests) / (n - 1)
    return round(max(var - sum(s * s for s in ses) / n, 0.0), 6)
"""
B3 = """
def pilih_teratas(skor, k):
    urut = sorted(range(len(skor)), key=lambda i: (-skor[i], i))
    return urut[:k]
"""
B4 = """
def rasio_kelebihan(estimasi, benar):
    if not estimasi or not benar:
        return None
    mb = sum(benar) / len(benar)
    if mb == 0:
        return None
    return round(sum(estimasi) / len(estimasi) / mb, 3)
"""
C1 = """
def kalimat_efek(diff, lo, hi, impas):
    a = "naik " + format(diff * 100, ".1f") + " poin (selang " + format(lo * 100, ".1f") + " sampai " + format(hi * 100, ".1f") + ")"
    if lo > impas:
        return a + ", di atas impas"
    if hi < impas:
        return a + ", di bawah impas"
    return a + ", impas di dalam selang"
"""
C2 = """
def sidik(baris):
    import hashlib
    return hashlib.sha256("|".join(baris).encode()).hexdigest()[:8]
"""
C3 = """
def cek_srm(n1, n0, alpha):
    import math
    n = n1 + n0
    if n == 0:
        return None
    z = (n1 - n / 2) / math.sqrt(n / 4)
    p = math.erfc(abs(z) / math.sqrt(2))
    return p < alpha
"""
C4 = """
def cakupan(lo, hi, realisasi):
    if not realisasi:
        return None
    ok = sum(1 for a, b, r in zip(lo, hi, realisasi) if a <= r <= b)
    return round(ok / len(realisasi), 3)
"""

l1 = lesson(
    "G3-04-1",
    "Dari angka ke rekomendasi: nilai rupiah, banyak metrik, dan nilai tambahan data",
    35,
    [
        "Menerjemahkan selisih dan selang menjadi nilai rupiah dan memilih aturan keputusan yang tertulis lebih dahulu",
        "Melaporkan banyak metrik dengan koreksi Holm dan mengenali metrik yang dikondisikan pada hasil",
        "Menghitung peluang nilai positif dan kerugian harapan dengan ketidakpastian efek, margin, dan biaya",
        "Menghitung nilai informasi untuk memutuskan apakah percobaan layak diperpanjang"
    ],
    [
        tb("Laporan sebagai alat keputusan", "Tujuan laporan percobaan bukan menampilkan angka, melainkan membantu seseorang memutuskan. Pembacanya biasanya ingin tahu empat hal: apa yang terjadi, seberapa yakin kita, apa artinya dalam rupiah, dan apa yang sebaiknya dilakukan sekarang. Pelajaran ini membangun laporan itu dari satu percobaan simulasi yang akan kita bawa sampai akhir modul."),
        tb("Satu percobaan, satu keputusan", "Kupon menelan biaya seribu lima ratus rupiah per pelanggan dan satu pesanan tambahan bernilai margin empat puluh lima ribu rupiah. Titik impas efeknya adalah biaya dibagi margin, sekitar nol koma nol tiga tiga tiga. Aturan keputusan ditulis sebelum percobaan: luncurkan bila batas bawah selang di atas impas, hentikan bila batas atas di bawah impas, dan selain itu kumpulkan data lagi."),
        CC(X1, "Kode menganalisis satu percobaan delapan ribu pelanggan. Kode menghitung selisih laju pesan ulang, selang Wald, nilai per pelanggan dan untuk seratus ribu pelanggan dalam rupiah, lalu menerapkan aturan keputusan yang tertulis lebih dahulu.", "ringkasan_keputusan.py"),
        tb("Membaca ringkasan", "Laju pesan ulang kontrol sekitar nol koma satu enam satu dan perlakuan sekitar nol koma satu delapan enam lima. Selisihnya sekitar nol koma nol dua lima lima dengan selang nol koma nol nol delapan sembilan sampai nol koma nol empat dua satu, jadi titik impas nol koma nol tiga tiga tiga berada di dalam selang. Nilai per pelanggan sekitar minus tiga ratus lima puluh tiga rupiah, dengan selang dari minus seribu sembilan puluh sembilan sampai tiga ratus sembilan puluh empat rupiah."),
        tb("Menerjemahkan ke rupiah", "Untuk seratus ribu pelanggan, perkiraan titiknya sekitar minus tiga puluh lima juta rupiah, dengan selang dari sekitar minus seratus sepuluh juta sampai tiga puluh sembilan juta. Aturan tertulis menghasilkan perlu data. Laporan yang jujur tidak berkata kupon berhasil karena laju naik, melainkan berkata efeknya positif tetapi belum jelas menutup biaya."),
        tb("Banyak metrik", "Laporan jarang berhenti pada satu metrik. Ada metrik utama, metrik sekunder, dan metrik pengaman. Semakin banyak yang diuji, semakin besar peluang ada yang tampak signifikan karena kebetulan. Koreksi Holm mengurutkan nilai p dari terkecil dan membandingkan masing masing dengan ambang yang makin longgar. Ia selalu setidaknya sekuat Bonferroni."),
        CC(X2, "Kode menghitung statistik z dan nilai p untuk enam metrik pada percobaan yang sama: laju, dua versi pengeluaran, laju per dua kanal, dan ukuran pesanan di antara pemesan. Kode mencetak nilai p mentah, koreksi Bonferroni, dan koreksi Holm.", "banyak_metrik.py"),
        tb("Membaca enam metrik", "Laju pesan ulang memiliki nilai p sekitar nol koma nol nol dua enam, dengan Holm sekitar nol koma nol satu nol empat. Pengeluaran dalam log memiliki nilai p nol koma nol nol lima lima dan Holm nol koma nol satu enam empat. Pengeluaran mentah tidak signifikan, nilai p nol koma delapan satu tiga dua. Laju kanal iklan sangat signifikan, sedangkan kanal organik tidak, nilai p nol koma tujuh dua delapan satu. Semua yang signifikan sebelum koreksi tetap signifikan sesudahnya."),
        tb("Metrik yang menipu", "Ukuran pesanan di antara pemesan tampak turun dengan nilai p sekitar nol koma nol nol satu. Tetapi metrik ini dihitung hanya pada pelanggan yang memesan, dan kupon mengubah siapa yang memesan. Perbandingan itu bukan lagi perbandingan antar kelompok acak yang setara, jadi turunnya ukuran mencampur diskon dan perubahan komposisi pemesan. Metrik yang dikondisikan pada hasil jangan dibaca sebagai efek."),
        tb("Ketidakpastian yang ikut dihitung", "Selang efek hanya satu sumber ketidakpastian. Margin dan biaya juga diperkirakan. Kita dapat mengundi efek dari sebarannya, margin dan biaya dari rentang yang masuk akal, lalu menghitung sebaran nilai peluncuran. Dari situ kita memperoleh peluang nilai positif dan kerugian harapan, dua angka yang lebih mudah dibaca pengambil keputusan daripada nilai p."),
        CC(X3, "Kode mengundi seratus ribu kali efek dari selisih dan galat baku, margin seragam antara tiga puluh lima ribu dan lima puluh lima ribu rupiah, dan biaya seragam antara seribu dan dua ribu rupiah. Kode mencetak peluang nilai positif, persentil, kerugian dan keuntungan harapan, serta tabel nilai titik menurut margin dan biaya.", "peluang_nilai.py"),
        tb("Membaca sebaran nilai", "Peluang nilai positif hanya sekitar nol koma dua empat, dengan median sekitar minus tiga puluh enam juta rupiah. Persentil lima sekitar minus seratus enam belas juta dan persentil sembilan puluh lima sekitar empat puluh sembilan juta. Kerugian harapan sekitar empat puluh dua juta, jauh di atas keuntungan harapan yang sekitar tujuh juta. Bila hanya efek yang tidak pasti, peluang positifnya nol koma satu tujuh tujuh."),
        tb("Tabel kepekaan", "Tabel nilai titik menunjukkan bahwa tandanya bergantung pada asumsi uang. Dengan margin tiga puluh lima ribu dan biaya seribu, nilainya sekitar minus sepuluh juta. Dengan margin lima puluh lima ribu dan biaya seribu, sekitar empat puluh juta positif. Laporan perlu menyatakan asumsi margin dan biaya serta siapa yang menentukannya, karena keputusan bisa berbalik hanya karena asumsi itu."),
        tb("Nilai informasi", "Bila hasilnya belum tegas, pertanyaan berikutnya adalah apakah menambah data layak. Dengan prior dari percobaan sebelumnya, efek rata rata dua persen dengan simpangan satu setengah persen, kita menggabungkannya dengan percobaan ini. Nilai informasi sempurna adalah batas atas berapa keuntungan yang dapat diperoleh bila efek diketahui pasti. Data tambahan hanya layak bila nilainya melebihi biayanya."),
        CC(X4, "Kode menggabungkan prior normal untuk efek dengan hasil percobaan, menghitung posterior, nilai harapan keputusan sekarang, dan nilai informasi sempurna. Kode lalu mensimulasikan tiga ukuran tambahan data dan mencetak nilai harapan keputusan sesudah data tambahan.", "nilai_informasi.py"),
        tb("Membaca nilai informasi", "Posterior efek rata rata sekitar nol koma nol dua empat dua dengan simpangan nol koma nol nol tujuh empat, peluang di atas impas hanya sekitar nol koma satu nol delapan. Keputusan sekarang bernilai nol karena menolak peluncuran. Nilai informasi sempurna sekitar satu koma tujuh juta rupiah. Tiga ribu pelanggan tambahan per kelompok bernilai sekitar seratus delapan puluh enam ribu, delapan ribu sekitar enam ratus delapan puluh tiga ribu, dan tiga puluh ribu sekitar satu koma tiga juta."),
        tb("Memutuskan memperpanjang", "Angka itu belum memperhitungkan biaya menunggu: tiap minggu tambahan menahan pelanggan dari perlakuan yang mungkin berguna atau tetap membiarkan kupon yang mungkin merugi. Bandingkan nilai informasi dengan biaya pengambilan data dan penundaan. Bila nilai informasinya kecil dibanding biaya, hentikan dan putuskan dengan data yang ada."),
        tb("Struktur ringkasan satu halaman", "Ringkasan satu halaman yang baik dimulai dengan rekomendasi dalam satu kalimat, diikuti angka kunci dengan selangnya, lalu asumsi uang, lalu risiko dan apa yang belum diketahui. Pembaca yang hanya membaca paragraf pertama harus tetap mengambil keputusan yang masuk akal. Rincian metode dan tabel lengkap diletakkan di lampiran supaya dapat diperiksa tanpa mengganggu alur."),
        tb("Menyatakan ketidaktahuan", "Kalimat seperti belum jelas menutup biaya adalah hasil sah, bukan kegagalan analisis. Pemimpin lebih terbantu oleh kejujuran tentang apa yang tidak diketahui dan berapa mahal untuk mengetahuinya daripada oleh kepastian palsu. Sebutkan juga keputusan yang akan diambil bila data tambahan menguatkan atau melemahkan hasil sekarang."),
        tb("Batas contoh", "Contoh ini terbatas. Hasilnya berasal dari satu percobaan simulasi dengan efek yang saya tetapkan di generator. Prior dua persen dengan simpangan satu setengah persen saya pilih sendiri, margin dan biaya berasal dari rentang yang saya tetapkan, dan nilai informasi tidak memasukkan biaya menunggu."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menulis aturan keputusan sesudah melihat hasil; melaporkan nilai p tanpa nilai rupiah; membiarkan banyak metrik tanpa koreksi; membaca metrik yang dikondisikan pada hasil sebagai efek; dan menyembunyikan asumsi margin dan biaya."),
        tb("Ringkasan pelajaran", "Laporan keputusan menerjemahkan selisih menjadi rupiah dengan aturan yang ditulis lebih dahulu, mengoreksi banyak metrik, melaporkan peluang nilai positif dan kerugian harapan dengan semua sumber ketidakpastian, dan membandingkan nilai informasi dengan biaya sebelum memperpanjang percobaan."),
        E("G3-04-1-ex1", "mudah", "Tulis fungsi `nilai_per_pelanggan(diff, margin, biaya)` yang mengembalikan `diff * margin - biaya` dibulatkan satu desimal.", ST("nilai_per_pelanggan", "diff, margin, biaya"), PX("""
assert nilai_per_pelanggan(0.033, 45000, 1500) == -15.0
assert nilai_per_pelanggan(0.05, 40000, 1000) == 1000.0
assert nilai_per_pelanggan(0.0, 100, 5) == -5.0
assert nilai_per_pelanggan(0.1, 0, 0) == 0.0
"""), "Kalikan selisih dengan margin lalu kurangi biaya.", X(A1)),
        E("G3-04-1-ex2", "mudah", "Tulis fungsi `holm(pvals, alpha)` yang mengembalikan daftar boolean menurut urutan asli: urutkan nilai p dari terkecil, tolak yang ke `k` bila `p <= alpha / (m - k)` dengan `k` mulai nol, dan berhenti pada penolakan gagal pertama.", ST("holm", "pvals, alpha"), PX("""
assert holm([0.001, 0.04, 0.03], 0.05) == [True, False, False]
assert holm([0.02, 0.03], 0.05) == [True, True]
assert holm([], 0.05) == []
assert holm([0.2, 0.3], 0.05) == [False, False]
"""), "Telusuri nilai p terurut dan hentikan saat satu gagal.", X(A2)),
        E("G3-04-1-ex3", "sedang", "Tulis fungsi `peluang_positif(nilai)` yang mengembalikan bagian nilai yang lebih besar dari nol, dibulatkan tiga desimal, atau `None` bila daftar kosong.", ST("peluang_positif", "nilai"), PX("""
assert peluang_positif([1, -1, 2, 0]) == 0.5
assert peluang_positif([]) is None
assert peluang_positif([1, 2, 3]) == 1.0
assert peluang_positif([-1, 0]) == 0.0
"""), "Hitung berapa nilai yang positif lalu bagi dengan jumlah semuanya.", X(A3)),
        E("G3-04-1-ex4", "menantang", "Tulis fungsi `kerugian_harapan(nilai)` yang mengembalikan rata rata dari `max(-v, 0)` untuk semua `v`, dibulatkan tiga desimal, atau `None` bila daftar kosong.", ST("kerugian_harapan", "nilai"), PX("""
assert kerugian_harapan([-2, 1, -4, 3]) == 1.5
assert kerugian_harapan([]) is None
assert kerugian_harapan([1, 2]) == 0.0
assert kerugian_harapan([-3]) == 3.0
"""), "Hanya nilai negatif yang menyumbang ke kerugian.", X(A4)),
    ],
    [
        M("Menulis aturan keputusan sesudah melihat hasil.", "Tulis aturan dan titik impas sebelum percobaan dimulai."),
        M("Melaporkan nilai p tanpa terjemahan ke rupiah.", "Sertakan nilai per pelanggan dan total dengan selangnya."),
        M("Membaca metrik yang dihitung hanya pada pemesan sebagai efek kupon.", "Gunakan metrik yang dihitung pada seluruh pelanggan yang diacak."),
    ],
    [
        Q("Mengapa laporan contoh berkesimpulan perlu data?", ["Titik impas berada di dalam selang efek", "Efeknya negatif", "Sampel terlalu besar", "Nilai p terlalu kecil"], 0, "Selang efek sekitar nol koma nol nol delapan sembilan sampai nol koma nol empat dua satu memuat impas nol koma nol tiga tiga tiga.", hint="Impas."),
        Q("Apa kelebihan koreksi Holm dibanding Bonferroni?", ["Selalu setidaknya sekuat, dengan ambang yang makin longgar", "Tidak memerlukan nilai p", "Menghapus semua metrik", "Menaikkan nilai p"], 0, "Pada contoh nilai p yang disesuaikan Holm lebih kecil atau sama dengan Bonferroni.", hint="Urut."),
        Q("Mengapa ukuran pesanan di antara pemesan tidak boleh dibaca sebagai efek kupon?", ["Dihitung pada hasil yang dipengaruhi kupon", "Terlalu besar", "Tidak ada nilai p", "Bukan angka"], 0, "Kupon mengubah siapa yang memesan sehingga kelompok tidak lagi setara.", hint="Dikondisikan."),
        Q("Apa arti peluang nilai positif sekitar nol koma dua empat?", ["Peluang peluncuran menguntungkan kecil dengan semua ketidakpastian", "Kupon pasti rugi", "Kupon pasti untung", "Sampel kecil"], 0, "Peluang itu menggabungkan ketidakpastian efek, margin, dan biaya.", hint="Gabungan."),
        Q("Kapan data tambahan layak dikumpulkan?", ["Bila nilai informasinya melebihi biaya data dan penundaan", "Selalu", "Tidak pernah", "Bila nilai p di bawah lima persen"], 0, "Nilai informasi sempurna adalah batas atas, dan biaya menunggu belum termasuk.", hint="Biaya."),
    ],
    [
        "Aturan keputusan ditulis sebelum data dan dihubungkan dengan titik impas dalam rupiah.",
        "Banyak metrik dikoreksi dengan Holm, dan metrik yang dikondisikan pada hasil tidak dibaca sebagai efek.",
        "Peluang nilai positif dan kerugian harapan memuat ketidakpastian efek, margin, dan biaya.",
        "Nilai informasi dibandingkan dengan biaya sebelum percobaan diperpanjang.",
    ],
    [],
)

l2 = lesson(
    "G3-04-2",
    "Dari banyak percobaan ke program: kutukan pemenang, penyusutan, dan tahan keluar",
    35,
    [
        "Menjelaskan mengapa estimasi percobaan yang dipilih karena menang melebih lebihkan efek sebenarnya",
        "Menaksir sebaran efek antar percobaan dan menyusutkan estimasi dengan metode Bayes empiris sederhana",
        "Membandingkan cara memilih percobaan teratas dan membaca batas dari pemilihan itu",
        "Memakai kelompok tahan keluar untuk mengukur efek gabungan sesudah peluncuran"
    ],
    [
        tb("Percobaan yang berulang", "Tim yang matang menjalankan puluhan percobaan, dan keputusan penting kini menyangkut program, bukan satu percobaan. Pertanyaannya bergeser: dari sekian fitur yang tampak menang, berapa efek sebenarnya, fitur mana yang layak dilanjutkan, dan berapa total manfaat yang bisa dijanjikan. Jawabannya tidak sama dengan menjumlahkan estimasi pemenang."),
        tb("Kutukan pemenang", "Estimasi setiap percobaan adalah efek sebenarnya ditambah galat acak. Bila kita hanya melaporkan yang signifikan, kita memilih percobaan yang galatnya kebetulan positif, sehingga estimasi pemenang cenderung terlalu tinggi. Gejala ini disebut kutukan pemenang. Besarnya bergantung pada seberapa kecil efek sebenarnya dibanding galat bakunya."),
        CC(Y1, "Kode mensimulasikan dua ratus percobaan dengan ukuran sampel berbeda dan efek sebenarnya yang berasal dari satu sebaran. Kode membandingkan efek sebenarnya dan estimasi rata rata pada percobaan yang signifikan positif, lalu mengulangnya pada seratus dunia untuk menghitung rasio kelebihan.", "kutukan_pemenang.py"),
        tb("Membaca kutukan pemenang", "Dari dua ratus percobaan, enam puluh tujuh signifikan positif. Efek sebenarnya rata rata pemenang sekitar nol koma nol satu delapan satu, tetapi estimasi rata ratanya sekitar nol koma nol dua dua tujuh. Pada seluruh percobaan estimasi tidak bias, nol koma nol nol delapan empat lawan nol koma nol nol delapan enam. Pada seratus dunia, estimasi pemenang rata rata sekitar satu koma dua dua kali efek sebenarnya, dari satu koma satu tujuh sampai satu koma dua tujuh."),
        tb("Batas simulasi", "Kelebihan sekitar dua puluh dua persen di sini cukup moderat karena banyak pemenang memang berefek positif. Pada program dengan efek sebenarnya sangat kecil dan galat besar, kelebihan bisa berkali lipat. Besarnya bergantung pada sebaran efek yang saya pilih, sehingga angka ini hanya menunjukkan arah dan urutan besaran."),
        tb("Menyusutkan estimasi", "Cara menanggulanginya adalah menyusutkan estimasi ke rata rata antar percobaan. Bila efek sebenarnya bersebaran dengan ragam tertentu dan galat tiap percobaan diketahui, estimasi terbaik adalah rata rata terbobot antara estimasi sendiri dan rata rata umum. Percobaan dengan galat besar lebih banyak disusutkan, yang berpresisi tinggi lebih sedikit."),
        CC(Y2, "Kode menaksir rata rata terbobot dan ragam efek antar percobaan dengan metode momen, menghitung faktor penyusutan tiap percobaan, dan membandingkan galat kuadrat rata rata estimasi mentah dan estimasi menyusut, pada satu dunia dan pada seratus dunia.", "penyusutan_empiris.py"),
        tb("Membaca penyusutan", "Rata rata terbobot sekitar nol koma nol nol delapan dua dan simpangan efek antar percobaan sekitar nol koma nol satu satu tiga, mendekati nilai yang saya tetapkan, nol koma nol satu dua. Faktor penyusutan berkisar antara sekitar nol koma tiga delapan dan nol koma delapan tiga. Pada seratus dunia, galat kuadrat rata rata turun dari sekitar nol koma nol nol nol nol enam tujuh menjadi nol koma nol nol nol nol empat empat, penurunan sekitar tiga puluh empat persen."),
        tb("Mengapa membantu", "Penyusutan membeli ketepatan dengan sedikit bias pada tiap percobaan, dan pada rata rata bayarannya positif. Ia bekerja baik bila percobaan benar benar berasal dari sebaran yang sama. Bila program memuat jenis fitur yang berbeda jauh, kelompokkan dahulu, karena menyusutkan fitur besar ke rata rata fitur kecil justru merugikan."),
        tb("Memilih yang teratas", "Pada akhir kuartal, tim sering memilih sepuluh fitur teratas untuk dilanjutkan. Ada tiga cara mengurutkan: estimasi mentah, estimasi menyusut, dan batas bawah selang. Yang penting bukan hanya siapa terpilih, tetapi juga seberapa besar efek yang dijanjikan kepada pimpinan."),
        CC(Y3, "Kode mengulang dua ratus dunia berisi dua ratus percobaan. Di tiap dunia kode memilih sepuluh teratas menurut tiga aturan dan mencetak rata rata efek sebenarnya terpilih, rata rata estimasi yang dilaporkan, serta hasil pemilihan sempurna sebagai pembanding.", "memilih_teratas.py"),
        tb("Membaca pemilihan", "Dengan estimasi mentah, efek sebenarnya sepuluh teratas sekitar nol koma nol tiga nol dua tetapi estimasinya sekitar nol koma nol empat, kelebihan sepertiga. Dengan estimasi menyusut, efek sebenarnya sekitar nol koma nol tiga nol enam dan estimasinya sekitar nol koma nol tiga nol satu, hampir tepat. Dengan batas bawah selang, efek sebenarnya sekitar nol koma nol tiga nol lima. Pemilihan sempurna memperoleh sekitar nol koma nol tiga empat tujuh."),
        tb("Pelajaran pemilihan", "Pelajaran utamanya bukan bahwa penyusutan memilih jauh lebih baik, karena efek sebenarnya yang diperoleh nyaris sama untuk ketiga aturan. Pelajarannya ada pada angka yang dilaporkan: estimasi mentah menjanjikan sepertiga lebih banyak daripada yang akan datang. Gunakan estimasi menyusut untuk janji, dan sadari bahwa sebagian celah dengan pilihan sempurna tidak dapat ditutup dengan data sebanyak ini."),
        tb("Kelompok tahan keluar", "Cara paling langsung memeriksa janji adalah mengukurnya. Kelompok tahan keluar adalah sebagian kecil pelanggan yang sengaja tidak menerima fitur baru selama periode tertentu. Perbandingannya dengan pelanggan yang menerima semua fitur memberi efek gabungan yang tidak bergantung pada estimasi tiap percobaan."),
        CC(Y4, "Kode mensimulasikan tiga puluh percobaan, mengirim yang signifikan positif, lalu membandingkan jumlah estimasi fitur terkirim dengan efek gabungan sebenarnya. Kode mengukur efek gabungan dengan kelompok tahan keluar untuk tiga tingkat peluruhan efek sesudah peluncuran.", "tahan_keluar.py"),
        tb("Membaca tahan keluar", "Dari tiga puluh percobaan tujuh dikirim. Jumlah estimasinya sekitar nol koma satu tujuh lima tujuh, sedangkan jumlah efek sebenarnya sesaat peluncuran sekitar nol koma satu dua delapan lima. Bila efek meluruh ke delapan puluh persen, efek gabungan sebenarnya sekitar nol koma satu nol dua delapan dan tahan keluar mengukur sekitar nol koma satu nol empat delapan. Jumlah estimasi kini sekitar satu koma tujuh satu kali terlalu tinggi."),
        tb("Peluruhan efek", "Bila efek meluruh ke enam puluh persen, efek gabungan sebenarnya sekitar nol koma nol tujuh tujuh satu dan tahan keluar mengukur sekitar nol koma nol tujuh tiga delapan, sedangkan jumlah estimasi lebih dari dua kali terlalu tinggi. Tahan keluar tidak memperbaiki estimasi tiap percobaan, tetapi memberi ukuran yang jujur tentang total manfaat. Biayanya, sebagian kecil pelanggan tidak menikmati fitur baru."),
        tb("Apa yang dijanjikan kepada pimpinan", "Janji manfaat program sebaiknya memakai estimasi menyusut dan selang yang menyertainya, bukan jumlah estimasi mentah. Bila pimpinan bertanya berapa total kenaikan laju dari semua fitur kuartal ini, jawaban terbaik adalah rentang dengan catatan bahwa sebagian efek biasanya meluruh. Janji yang kemudian terpenuhi membangun kepercayaan untuk keputusan berikutnya."),
        tb("Membedakan fitur dengan efek kecil", "Fitur dengan efek sebenarnya kecil sering lolos sebagai pemenang hanya karena beruntung, dan ia menarik biaya pemeliharaan. Dalam program, tanyakan juga apakah fitur layak dipertahankan bila efeknya setengah dari estimasi. Bila jawabannya tidak, perlakukan fitur itu sebagai kandidat yang perlu percobaan ulang, bukan keputusan final."),
        tb("Percobaan ulang", "Cara paling kokoh melawan kutukan pemenang adalah mengulang percobaan pada pemenang. Estimasi dari percobaan kedua tidak ikut terpilih karena kebetulan, sehingga tidak berat sebelah ke atas. Ulangan memang mahal, jadi sisihkan untuk fitur yang biayanya tinggi atau yang efeknya mendasari banyak keputusan lain."),
        tb("Batas contoh", "Contoh ini terbatas. Semua percobaan memakai sebaran efek normal yang saya pilih, peluruhan efek adalah faktor tunggal yang sama untuk semua fitur, dan tidak ada interaksi antar fitur. Pada praktiknya fitur saling memengaruhi, sehingga jumlah efek bukan jumlah sederhana."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: menjumlahkan estimasi pemenang sebagai manfaat program; menyusutkan estimasi ke rata rata kelompok yang tidak sebanding; menjanjikan estimasi mentah dari sepuluh teratas; dan tidak mengukur total manfaat dengan kelompok tahan keluar."),
        tb("Ringkasan pelajaran", "Estimasi pemenang melebih lebihkan efek, penyusutan menurunkan galat dan memberi janji yang lebih jujur, pemilihan teratas dinilai dari angka yang dilaporkan, dan kelompok tahan keluar mengukur manfaat gabungan termasuk peluruhan efek."),
        E("G3-04-2-ex1", "mudah", "Tulis fungsi `penyusutan(est, se, mu, tau2)` yang mengembalikan `mu + g * (est - mu)` dengan `g = tau2 / (tau2 + se ** 2)`, dibulatkan empat desimal.", ST("penyusutan", "est, se, mu, tau2"), PX("""
assert penyusutan(0.03, 0.01, 0.01, 0.0001) == 0.02
assert penyusutan(0.03, 0.0, 0.01, 0.0001) == 0.03
assert penyusutan(0.05, 0.1, 0.01, 0.0) == 0.01
assert penyusutan(0.01, 0.01, 0.01, 0.0001) == 0.01
"""), "Hitung faktor penyusutan lalu gabungkan dengan rata rata umum.", X(B1)),
        E("G3-04-2-ex2", "mudah", "Tulis fungsi `estimasi_tau2(ests, ses)` yang mengembalikan `max(var(ests) - mean(ses ** 2), 0)` dengan ragam sampel pembagi `n - 1`, dibulatkan enam desimal, atau `None` bila kurang dari dua estimasi.", ST("estimasi_tau2", "ests, ses"), PX("""
assert estimasi_tau2([0.0, 0.02], [0.01, 0.01]) == 0.0001
assert estimasi_tau2([0.0, 0.01], [0.1, 0.1]) == 0.0
assert estimasi_tau2([0.01], [0.01]) is None
assert estimasi_tau2([0.0, 0.04], [0.0, 0.0]) == 0.0008
"""), "Kurangi ragam estimasi dengan rata rata kuadrat galat baku.", X(B2)),
        E("G3-04-2-ex3", "sedang", "Tulis fungsi `pilih_teratas(skor, k)` yang mengembalikan daftar indeks `k` skor terbesar, urut dari terbesar. Bila skor sama, indeks lebih kecil didahulukan.", ST("pilih_teratas", "skor, k"), PX("""
assert pilih_teratas([1, 3, 3, 2], 2) == [1, 2]
assert pilih_teratas([5, 1], 5) == [0, 1]
assert pilih_teratas([], 3) == []
assert pilih_teratas([2, 2, 2], 2) == [0, 1]
"""), "Urutkan indeks dengan kunci skor menurun lalu indeks menaik.", X(B3)),
        E("G3-04-2-ex4", "menantang", "Tulis fungsi `rasio_kelebihan(estimasi, benar)` yang mengembalikan rata rata `estimasi` dibagi rata rata `benar`, dibulatkan tiga desimal. Hasilnya `None` bila salah satu daftar kosong atau rata rata `benar` nol.", ST("rasio_kelebihan", "estimasi, benar"), PX("""
assert rasio_kelebihan([4, 6], [2, 3]) == 2.0
assert rasio_kelebihan([], [1]) is None
assert rasio_kelebihan([1], [0]) is None
assert rasio_kelebihan([3], [2]) == 1.5
"""), "Bagi dua rata rata dan tangani penyebut nol.", X(B4)),
    ],
    [
        M("Menjumlahkan estimasi percobaan pemenang sebagai manfaat program.", "Susutkan estimasi dan ukur total manfaat dengan kelompok tahan keluar."),
        M("Menyusutkan estimasi ke rata rata kelompok yang tidak sebanding.", "Kelompokkan percobaan sejenis sebelum menaksir sebaran efek."),
        M("Menjanjikan estimasi mentah dari sepuluh teratas.", "Laporkan estimasi menyusut atau selang yang jujur."),
    ],
    [
        Q("Apa penyebab kutukan pemenang?", ["Memilih percobaan yang galat acaknya kebetulan positif", "Sampel terlalu besar", "Efek selalu nol", "Nilai p salah dihitung"], 0, "Pada contoh estimasi rata rata pemenang sekitar nol koma nol dua dua tujuh lawan efek sebenarnya nol koma nol satu delapan satu.", hint="Seleksi."),
        Q("Percobaan mana yang paling banyak disusutkan?", ["Yang galat bakunya besar", "Yang galat bakunya kecil", "Yang efeknya paling besar", "Yang terakhir dijalankan"], 0, "Faktor penyusutan mengecil bila galat baku membesar.", hint="Presisi."),
        Q("Apa pelajaran utama dari pemilihan sepuluh teratas pada contoh?", ["Angka yang dilaporkan dari estimasi mentah terlalu tinggi sepertiga", "Penyusutan memilih jauh lebih baik", "Batas bawah selalu terbaik", "Pilihan sempurna mudah dicapai"], 0, "Efek sebenarnya hampir sama untuk ketiga aturan, tetapi estimasi mentah menjanjikan lebih tinggi.", hint="Janji."),
        Q("Apa fungsi kelompok tahan keluar?", ["Mengukur total manfaat sesudah peluncuran secara langsung", "Memperbaiki estimasi tiap percobaan", "Menambah sampel percobaan", "Menghapus peluruhan efek"], 0, "Ia membandingkan pelanggan tanpa fitur baru dengan pelanggan yang menerima semuanya.", hint="Gabungan."),
        Q("Apa yang terjadi pada jumlah estimasi bila efek meluruh sesudah peluncuran?", ["Semakin melebihi manfaat sebenarnya", "Menjadi tepat", "Menjadi nol", "Tidak berubah rasio"], 0, "Pada peluruhan enam puluh persen jumlah estimasi lebih dari dua kali terlalu tinggi.", hint="Peluruhan."),
    ],
    [
        "Estimasi pemenang melebih lebihkan efek sebenarnya karena seleksi.",
        "Penyusutan Bayes empiris menurunkan galat dan memberi janji yang lebih jujur.",
        "Pemilihan teratas dinilai dari angka yang dilaporkan, bukan hanya siapa yang terpilih.",
        "Kelompok tahan keluar mengukur manfaat gabungan termasuk peluruhan efek.",
    ],
    [],
)

l3 = lesson(
    "G3-04-3",
    "Menulis laporan yang dapat diaudit: kalimat, sidik data, pemeriksaan, dan pemantauan",
    35,
    [
        "Menulis kalimat hasil yang konsisten dengan angka dan jujur terhadap ketidakpastian",
        "Membuat percobaan dapat direproduksi dengan sidik data, benih, dan konfigurasi tertulis",
        "Menjalankan pemeriksaan kualitas data otomatis sebelum membaca efek",
        "Memantau peluncuran dan membaca cakupan selang terhadap hasil sesudah peluncuran"
    ],
    [
        tb("Laporan yang bisa diperiksa", "Laporan yang baik dapat diperiksa orang lain tanpa bertanya kepada penulisnya. Artinya angka di teks cocok dengan angka di tabel, data dan konfigurasi dapat ditelusuri, pemeriksaan kualitas tercatat, dan ada rencana memantau sesudah peluncuran. Pelajaran terakhir ini menutup modul dengan kebiasaan yang membuat semua analisis sebelumnya dapat dipercaya."),
        tb("Kalimat hasil", "Kalimat hasil adalah tempat paling sering terjadi kekeliruan halus: angka dibulatkan berbeda di dua tempat, selang dibaca sebagai kepastian, atau kata naik dipakai padahal selang memuat nol. Cara paling aman adalah membangun kalimat dari angka lewat kode, sehingga pembulatan dan pilihan kata ditentukan satu tempat."),
        CC(Z1, "Kode membangun kalimat hasil dari selisih, selang, dan titik impas, dengan pilihan kalimat tentang posisi impas terhadap selang. Kode memanggil fungsi yang sama untuk tiga kasus dan memeriksa konsistensi pembulatan antara laju per kelompok dan selisih.", "kalimat_hasil.py"),
        tb("Membaca kalimat", "Untuk percobaan kita, kalimatnya menyebut kenaikan sekitar dua koma lima poin persen dengan selang nol koma sembilan sampai empat koma dua, lalu menyatakan titik impas tiga koma tiga poin berada di dalam selang. Dua kasus tambahan memperlihatkan kalimat berbeda ketika selang seluruhnya di atas atau di bawah impas."),
        tb("Konsistensi pembulatan", "Laju kelompok yang dibulatkan, delapan belas koma enam dan enam belas koma satu persen, memberi selisih dua koma lima, sama dengan selisih dari angka tak dibulatkan. Tidak selalu begitu: pembulatan dapat membuat selisih tampak berbeda satu desimal. Hitung selisih dari angka penuh, bulatkan sekali di akhir, dan catat jumlah desimal di semua tempat."),
        tb("Sidik data", "Reproduksi dimulai dengan mengetahui data persis yang dianalisis. Sidik data adalah ringkasan kriptografis dari isi data. Dua orang yang memiliki sidik sama memiliki data sama, dan sidik berbeda berarti ada yang berubah, sekecil apa pun. Simpan sidik di laporan bersama benih, versi kode, dan konfigurasi analisis."),
        CC(Z2, "Kode menghitung sidik sha dua ratus lima puluh enam dari kolom perlakuan, hasil, dan uang pada data simulasi dengan benih yang sama, benih lain, dan satu baris yang diubah. Kode lalu mengulang bootstrap dengan dua puluh benih untuk tiga jumlah ulang dan mencetak simpangan batas selang antar benih.", "sidik_dan_bootstrap.py"),
        tb("Membaca sidik", "Dua kali membuat data dengan benih sama menghasilkan sidik sama, sedangkan benih lain menghasilkan sidik berbeda. Mengubah satu nilai hasil di satu baris dari delapan ribu mengganti sidik sepenuhnya. Itu sifat yang diinginkan: perubahan kecil tidak boleh lolos tanpa terdeteksi."),
        tb("Galat Monte Carlo", "Bootstrap juga memiliki galat dari jumlah ulang. Dengan seratus ulang, simpangan batas selang antar benih sekitar nol koma nol nol dua, dengan empat ratus sekitar nol koma nol nol nol delapan, dan dengan seribu enam ratus sekitar nol koma nol nol nol enam pada batas bawah. Selang itu sendiri sekitar nol koma nol nol sembilan sampai nol koma nol empat dua, jadi seratus ulang menggeser batas sekitar seperlima poin persen. Catat jumlah ulang dan benihnya."),
        tb("Pemeriksaan kualitas data", "Sebelum membaca efek, periksa datanya. Rasio sampel yang menyimpang dari rancangan tanda masalah penugasan. Ketidakseimbangan kovariat awal tanda pengacakan atau pencatatan bermasalah. Id ganda dan nilai hilang yang berbeda antar lengan dapat membiaskan estimasi. Porsi uang dari segelintir pelanggan memberi peringatan tentang hasil berekor panjang."),
        CC(Z3, "Kode menjalankan lima pemeriksaan otomatis pada data percobaan yang bersih dan pada salinan dengan masalah yang ditanam: empat ratus baris perlakuan hilang, enam puluh id ganda, dan seratus lima puluh nilai uang hilang hanya di perlakuan. Kode mencetak nilai tiap pemeriksaan dan status lolos atau gagal.", "pemeriksaan_data.py"),
        tb("Membaca pemeriksaan", "Data bersih lolos semua: nilai p rasio sampel sekitar satu, selisih baku kovariat terbesar sekitar nol koma nol tiga empat delapan, tidak ada id ganda, dan porsi uang satu persen teratas sekitar nol koma dua satu satu lima. Data bermasalah gagal pada tiga pemeriksaan: rasio sampel, id ganda sekitar nol koma nol nol tujuh sembilan, dan selisih porsi hilang antar lengan sekitar nol koma nol empat satu tujuh."),
        tb("Apa yang tidak ditangkap", "Perhatikan bahwa selisih baku kovariat tetap lolos pada data bermasalah, sekitar nol koma nol tiga lima tiga, dan porsi uang teratas juga. Pemeriksaan hanya menangkap masalah yang dirancang untuk ditangkap. Daftar pemeriksaan perlu bertambah setiap kali ada insiden baru, dan lolos semua pemeriksaan bukan jaminan data benar."),
        tb("Memantau sesudah peluncuran", "Laporan tidak berhenti pada keputusan. Selang percobaan adalah prediksi tentang efek sesudah peluncuran, dan prediksi dapat diperiksa. Bila selang percobaan sering gagal menutup hasil terukur sesudah peluncuran, ada sesuatu yang sistematis: efek meluruh, populasi berubah, atau seleksi pemenang."),
        CC(Z4, "Kode mensimulasikan empat ribu percobaan dan menghitung cakupan selang terhadap efek sebenarnya, untuk semua dan untuk pemenang signifikan. Kode lalu mengukur hasil sesudah peluncuran dengan dua puluh ribu pelanggan per lengan untuk tiga tingkat peluruhan efek dan mencetak cakupan selang percobaan terhadap hasil terukur itu.", "pemantauan_peluncuran.py"),
        tb("Membaca cakupan", "Selang percobaan menutup efek sebenarnya pada sekitar nol koma sembilan lima tujuh semua percobaan dan sekitar nol koma sembilan empat satu dari seribu seratus enam puluh enam pemenang, dekat dengan sembilan puluh lima persen. Terhadap hasil terukur sesudah peluncuran, cakupan pemenang turun menjadi sekitar nol koma sembilan dua dua tanpa peluruhan, sekitar nol koma delapan empat delapan dengan peluruhan dua puluh persen, dan sekitar nol koma enam delapan empat dengan peluruhan empat puluh persen."),
        tb("Aturan pemantauan", "Hasil terukur rata rata pemenang sekitar nol koma nol dua nol sembilan, nol koma nol satu enam delapan, dan nol koma nol satu dua empat untuk ketiga tingkat peluruhan, sedangkan estimasi percobaan rata rata sekitar nol koma nol dua tujuh enam. Aturan sederhana: tetapkan sebelum peluncuran batas bawah yang dianggap gagal, ukur secara berkala dengan tahan keluar, dan tulis siapa yang memutuskan bila hasil jatuh di bawah batas itu."),
        tb("Catatan keputusan", "Selain laporan, simpan catatan keputusan: siapa memutuskan, kapan, berdasarkan angka apa, dan apa kondisi yang membuat keputusan ditinjau ulang. Catatan ini membuat pelajaran dari percobaan tidak hilang ketika orang berganti. Enam bulan kemudian tim dapat memeriksa apakah prediksi tercapai tanpa mengandalkan ingatan."),
        tb("Pemeriksaan sebelum rilis laporan", "Sebelum laporan dikirim, mintalah orang lain menjalankan ulang analisis dari data mentah dengan sidik dan benih yang tertulis. Bila angka mereka berbeda, cari tahu penyebabnya sebelum siapa pun membaca hasilnya. Satu pemeriksaan silang seperti ini menangkap lebih banyak kesalahan daripada membaca laporan berulang kali sendirian."),
        tb("Menyimpan yang gagal", "Percobaan yang gagal atau tidak jelas sama berharganya dengan yang menang. Simpan semuanya, termasuk yang dihentikan, karena sebaran efek antar percobaan di pelajaran sebelumnya hanya dapat ditaksir bila yang gagal ikut dihitung. Program yang hanya mengarsipkan pemenang akan selalu tampak lebih berhasil daripada kenyataannya."),
        tb("Batas contoh", "Contoh ini terbatas. Kalimat hasil hanya mencakup satu metrik, pemeriksaan data hanya lima dan masalah yang ditanam sengaja mudah ditangkap, dan peluruhan efek adalah faktor tunggal yang saya pilih. Pada praktiknya laporan perlu disesuaikan dengan organisasi dan datanya."),
        tb("Kesalahan umum", "Kesalahan umum pada pelajaran ini: membulatkan angka berbeda di dua tempat; tidak mencatat benih, jumlah ulang, dan versi kode; membaca efek sebelum memeriksa kualitas data; dan menganggap selang percobaan berlaku abadi tanpa memantau sesudah peluncuran."),
        tb("Ringkasan pelajaran", "Kalimat hasil dibangun dari angka lewat kode, sidik data dan benih membuat analisis dapat direproduksi, pemeriksaan kualitas dijalankan sebelum membaca efek, dan peluncuran dipantau terhadap prediksi percobaan dengan batas gagal yang ditulis di muka."),
        E("G3-04-3-ex1", "mudah", "Tulis fungsi `kalimat_efek(diff, lo, hi, impas)` yang mengembalikan teks `naik A poin (selang B sampai C)` dengan A, B, C adalah `diff * 100`, `lo * 100`, `hi * 100` berformat satu desimal. Tambahkan `, di atas impas` bila `lo > impas`, `, di bawah impas` bila `hi < impas`, dan selain itu `, impas di dalam selang`.", ST("kalimat_efek", "diff, lo, hi, impas"), PX("""
assert kalimat_efek(0.025, 0.009, 0.042, 0.0333) == "naik 2.5 poin (selang 0.9 sampai 4.2), impas di dalam selang"
assert kalimat_efek(0.05, 0.04, 0.06, 0.0333) == "naik 5.0 poin (selang 4.0 sampai 6.0), di atas impas"
assert kalimat_efek(0.01, 0.0, 0.02, 0.0333) == "naik 1.0 poin (selang 0.0 sampai 2.0), di bawah impas"
assert kalimat_efek(0.0, -0.01, 0.01, 0.0) == "naik 0.0 poin (selang -1.0 sampai 1.0), impas di dalam selang"
"""), "Bangun bagian pertama dengan `format` lalu pilih akhiran.", X(C1)),
        E("G3-04-3-ex2", "mudah", "Tulis fungsi `sidik(baris)` yang menggabungkan daftar teks `baris` dengan `|`, menghitung SHA dua ratus lima puluh enam dari bytes UTF delapan, dan mengembalikan delapan karakter heksadesimal pertama. Impor `hashlib` di dalam fungsi.", ST("sidik", "baris"), PX("""
assert sidik(["a", "b"]) == sidik(["a", "b"])
assert sidik(["a", "b"]) != sidik(["b", "a"])
assert len(sidik([])) == 8
assert sidik(["a", "b"]) == "0eab8a0a"
"""), "Pakai `hashlib.sha256(...).hexdigest()`.", X(C2)),
        E("G3-04-3-ex3", "sedang", "Tulis fungsi `cek_srm(n1, n0, alpha)` yang mengembalikan `True` bila rasio sampel menyimpang dari separuh separuh, yaitu nilai p dua sisi `erfc(abs(z) / sqrt(2)) < alpha` dengan `z = (n1 - n / 2) / sqrt(n / 4)`. Hasilnya `None` bila `n` nol.", ST("cek_srm", "n1, n0, alpha"), PX("""
assert cek_srm(500, 500, 0.001) is False
assert cek_srm(600, 400, 0.001) is True
assert cek_srm(0, 0, 0.01) is None
assert cek_srm(510, 490, 0.001) is False
"""), "Hitung z lalu nilai p dengan `math.erfc`.", X(C3)),
        E("G3-04-3-ex4", "menantang", "Tulis fungsi `cakupan(lo, hi, realisasi)` yang mengembalikan bagian realisasi yang berada di dalam selang `lo <= r <= hi` pasangannya, dibulatkan tiga desimal, atau `None` bila `realisasi` kosong.", ST("cakupan", "lo, hi, realisasi"), PX("""
assert cakupan([0, 0], [1, 1], [0.5, 2]) == 0.5
assert cakupan([], [], []) is None
assert cakupan([0], [1], [1]) == 1.0
assert cakupan([0, 0, 0], [1, 1, 1], [2, 3, 0.5]) == 0.333
"""), "Hitung berapa pasangan yang memuat realisasinya.", X(C4)),
    ],
    [
        M("Membulatkan angka berbeda di teks dan tabel.", "Bangun kalimat dari angka lewat kode dan bulatkan sekali."),
        M("Tidak mencatat benih, jumlah ulang, dan versi kode.", "Simpan sidik data, benih, dan konfigurasi di laporan."),
        M("Menganggap selang percobaan berlaku abadi.", "Pantau hasil sesudah peluncuran dan tulis batas gagal sebelumnya."),
    ],
    [
        Q("Mengapa kalimat hasil sebaiknya dibangun lewat kode?", ["Agar pembulatan dan pilihan kata konsisten dengan angka", "Agar laporan lebih panjang", "Agar nilai p lebih kecil", "Agar data berubah"], 0, "Kalimat dari fungsi yang sama menghindari selisih pembulatan antar tempat.", hint="Satu sumber."),
        Q("Apa kegunaan sidik data?", ["Mendeteksi perubahan sekecil apa pun pada data analisis", "Menghitung efek", "Menghapus nilai hilang", "Mempercepat bootstrap"], 0, "Mengubah satu nilai pada satu baris mengganti sidik sepenuhnya.", hint="Hash."),
        Q("Apa tanda masalah penugasan pada pemeriksaan data?", ["Rasio sampel menyimpang jauh dari rancangan", "Rata rata hasil tinggi", "Kovariat berdistribusi normal", "Jumlah kolom bertambah"], 0, "Pada data bermasalah nilai p rasio sampel hampir nol.", hint="SRM."),
        Q("Mengapa lolos semua pemeriksaan bukan jaminan data benar?", ["Pemeriksaan hanya menangkap masalah yang dirancang untuk ditangkap", "Pemeriksaan selalu salah", "Data selalu bias", "Efek pasti nol"], 0, "Selisih baku kovariat tetap lolos pada data bermasalah.", hint="Terbatas."),
        Q("Apa tujuan memantau peluncuran terhadap selang percobaan?", ["Mendeteksi efek meluruh atau seleksi pemenang secara sistematis", "Menambah pelanggan", "Menghapus tahan keluar", "Mengganti metrik utama"], 0, "Cakupan pemenang turun dari sekitar sembilan puluh dua persen ke enam puluh delapan persen pada peluruhan besar.", hint="Cakupan."),
    ],
    [
        "Kalimat hasil dibangun dari angka lewat kode supaya konsisten dan jujur terhadap ketidakpastian.",
        "Sidik data, benih, dan konfigurasi membuat analisis dapat direproduksi.",
        "Pemeriksaan kualitas data dijalankan sebelum membaca efek dan hanya menangkap masalah yang dirancang.",
        "Peluncuran dipantau terhadap prediksi percobaan dengan batas gagal yang ditulis sebelum peluncuran.",
    ],
    [],
)

video = {"needed": False, "kind": "none", "reason": "Isi modul berupa konsep dan kode yang cukup jelas dalam teks.", "brief": []}
REF = []
write_module("G3", 4, "Laporan keputusan", 105, [
    "Menerjemahkan hasil percobaan menjadi keputusan dengan nilai rupiah, koreksi metrik, dan nilai informasi",
    "Mengelola banyak percobaan dengan penyusutan, pemilihan yang jujur, dan kelompok tahan keluar",
    "Menulis laporan yang dapat diaudit dengan sidik data, pemeriksaan kualitas, dan pemantauan peluncuran"
], [l1, l2, l3], video, REF)
