# L-001: Ketahanan Peringkat TOPSIS terhadap Semua Bobot yang Diizinkan

- **Asal:** PB-001
- **Bidang:** optimasi, fuzzy
- **Sesi:** 2026-12-22 pukul 20.32 WIB, 2026-12-22 pukul 23.32 WIB, 2026-12-23 pukul 02.32 WIB (penguji), 2026-12-23 pukul 05.32 WIB, 2026-12-23 pukul 08.32 WIB, 2026-12-23 pukul 11.32 WIB, 2026-12-23 pukul 14.32 WIB (penguji), 2026-12-23 pukul 17.32 WIB (kurasi)

## Masalah

Bobot kriteria pada TOPSIS dan Fuzzy TOPSIS jarang diketahui dengan pasti. Yang tersedia biasanya hanya kisaran bobot. Masalahnya ialah memutuskan apakah suatu urutan alternatif berlaku untuk semua bobot dalam kisaran itu, dan apakah suatu alternatif dapat menjadi yang terbaik untuk sedikitnya satu bobot.

## Literatur yang Dibuka

- [Shih, Shyur, dan Hu (2026), Managing critical rank reversals in TOPSIS](https://ord.pwr.edu.pl/assets/papers_archive/ord2026vol36no3_1.pdf): kisaran tiap bobot dicari dengan program nonlinier pada contoh numerik.
- [An integrated TOPSIS framework with Full-Range Weight Sensitivity Analysis](https://www.sciencedirect.com/science/article/pii/S2772662225000980): bobot diperiksa pada kisi diskret.
- [Towards Explainable TOPSIS (2023)](https://arxiv.org/pdf/2306.07706): pengaruh bobot divisualkan untuk beberapa vektor bobot tertentu.
- [Shyur dan Shih (2024), Resolving Rank Reversal in TOPSIS](https://informatica.vu.lt/journal/INFORMATICA/article/1356/text): pembalikan peringkat akibat alternatif baru, dengan bobot tetap sama.
- [Fuzzy TOPSIS method based on alpha level sets](https://www.academia.edu/62209742/Fuzzy_TOPSIS_method_based_on_alpha_level_sets_with_an_application_to_bridge_risk_assessment): selang kedekatan dihitung untuk tiap alternatif secara terpisah.
- [Salo dan Punkka, Ranking Intervals and Dominance Relations for Ratio-Based Efficiency Analysis](https://sal.aalto.fi/publications/pdf-files/tpun13_public.pdf): dominasi untuk semua bobot pada rasio efisiensi, dengan bobot masukan dan keluaran yang terpisah.
- [Liern dan Pérez-Gladish (2022), Multiple criteria ranking method based on functional proximity index: un-weighted TOPSIS](https://link.springer.com/article/10.1007/s10479-020-03718-1): bobot menjadi variabel keputusan dengan batas bawah dan atas. Hanya abstraknya yang terbuka.
- [López-García, Liern, dan Pérez-Gladish (2023), Determining the underlying role of corporate sustainability criteria](https://link.springer.com/10.1007/s10479-023-05543-8): selang kedekatan tiap alternatif dan pencarian satu vektor bobot bersama, dengan jarak Manhattan.
- [A multi-criteria decision support system to evaluate the effectiveness of training courses (2024)](https://arxiv.org/pdf/2412.01351): un-weighted TOPSIS dengan jarak Euclid dan batas bobot, diselesaikan secara numerik. Optimalitas global tidak dibahas.
- [Relatively Robust Multicriteria Decisions](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00510): ketahanan terhadap semua bobot untuk fungsi jumlah berbobot. TOPSIS tidak ditemukan pada bagian yang terbaca.
- [Boveroux, Carvalho, Lodi, dan Louveaux (2026), On the Complexity of Linear Programs with Parametric Constraint Matrices](https://arxiv.org/pdf/2610.20422): kompleksitas program linear dengan satu parameter pada matriks kendala.
- [Utility Inspired Generalizations of TOPSIS (2025)](https://arxiv.org/html/2504.08014): perumuman agregasi TOPSIS untuk bobot tertentu.
- [Tarim dkk. (2026), Sensitivity analysis and weight stability intervals for use with Compromise Programming](https://globalresearchspace.com/space?star=W7241638920): kisaran bobot yang mempertahankan peringkat berdasarkan jarak ke titik ideal. Terbit 29 November 2026. Hanya halaman ringkasannya yang terbuka.
- [O'Shea dkk. (2026), Weight stability intervals for multi-criteria decision analysis using the weighted sum model](https://research.ucc.ie/en/publications/weight-stability-intervals-for-multi-criteria-decision-analysis-u/): kisaran kestabilan bobot pada model jumlah berbobot. Hanya abstraknya yang terbuka.
- [Exact and stochastic methods for robustness analysis in the context of Imprecise Data Envelopment Analysis (2023)](https://link.springer.com/article/10.1007/s12351-023-00755-z): dominasi yang pasti dan yang mungkin pada rasio efisiensi. TOPSIS tidak dibahas.
- [The General Stability of Ranking (2026)](https://arxiv.org/html/2607.01546): kestabilan peringkat pada ruang bobot untuk fungsi skor linear. TOPSIS tidak dibahas.
- [Chakraborty, TOPSIS and Modified TOPSIS](https://opus.lib.uts.edu.au/bitstream/10453/147973/2/TOPSIS%20and%20Modified%20TOPSIS.pdf): membandingkan dua cara memasukkan bobot ke dalam jarak pada 126 himpunan bobot. Kompleksitas dan dominasi tidak dibahas.
- [Ranking firms based on their financial and diversity performance using multiple-stage unweighted TOPSIS](https://link.springer.com/article/10.1007/s10479-021-04480-8): selang kedekatan tiap alternatif dengan batas bobot. Optimalitas global dan perbandingan berpasangan tidak dibahas.
- [Bonya, Twum, dan Etwire (2025), A Revised TOPSIS with Weighted Euclidean Distances](https://www.iosrjournals.org/iosr-jm/papers/Vol21-issue3/Ser-3/B2103031428.pdf): cara lain memasukkan bobot ke dalam jarak, diuji pada dua vektor bobot.
- [Bernasconi, Castiglioni, Celli, dan Farina (2026), A Unifying Framework for Quasi-Polynomial Optimization of Fixed-degree Polynomials](https://arxiv.org/pdf/2607.25693): penutup-$\varepsilon$ serentak untuk keluarga polinomial berderajat tetap pada politop dengan $k$ pertidaksamaan, dalam waktu $\mathrm{poly}(k)\,n^{O(\log(n|F|)/\varepsilon^2)}$. Galatnya aditif pada skala jangkauan polinomial di bola $\ell_1$. TOPSIS tidak dibahas.
- [Kadziński, Corrente, Greco, dkk. (2014), Preferential reducts and constructs in robust multiple criteria ranking and sorting](https://link.springer.com/doi/10.1007/s00291-014-0361-z): relasi perlu dan mungkin pada regresi ordinal kokoh, dihitung dengan program linear untuk fungsi nilai aditif. TOPSIS tidak dibahas.
- [Okul, Gencer, dan Aydogan (2014), A Method Based on SMAA-TOPSIS](https://ideas.repec.org/a/wsi/ijitdm/v13y2014i05ns0219622014500175.html): TOPSIS dengan bobot acak lewat simulasi SMAA. Hanya abstraknya yang terbuka.
- [Xu dkk. (2025), TOPSIS model with combination weight for demand assessment of flood emergency material supplies](https://www.aimspress.com/aimspress-data/math/2025/3/PDF/math-10-03-248.pdf): kestabilan peringkat diuji dengan mengubah satu bobot sebanyak 30 langkah.
- [Di Caprio dan Santos-Arteaga (2023), Uncertain interval TOPSIS and potentially regrettable decisions](https://docta.ucm.es/bitstreams/019cf981-99f9-485f-bd34-7f74c8e96836/download): selang pada nilai alternatif dengan bobot tetap.

Sebagian halaman di atas hanya terbaca sebagian, sehingga perlu dibaca ulang secara penuh.

## Celah

Pada artikel yang diperiksa, perbandingan dua alternatif di bawah bobot yang sama untuk seluruh kisaran bobot belum dibahas dengan jaminan eksak. Pencarian ulang dengan istilah un-weighted TOPSIS menemukan model yang mengoptimalkan kedekatan tiap alternatif dalam kisaran bobot. Pada halaman yang terbuka, kompleksitas model itu belum dibahas. Pencarian ulang pada sesi penguji dengan istilah weight stability interval, dominasi rasio, dan ruang bobot tidak menemukan artikel yang mendahului masalah ini. Karya terdekat yang baru ditemukan ialah Tarim dkk. (2026).

Pencarian pada sesi 05.32 WIB dengan istilah kompleksitas, bobot ordinal, dan informasi bobot tak lengkap juga tidak menemukan artikel yang mendahului.

## Pertanyaan

1. Seberapa sulit masalah ini secara komputasi, dan apa pengaruh bentuk himpunan bobot?
2. Apakah jawabannya berbeda untuk dua alternatif dan untuk banyak alternatif?
3. Bagaimana pengaruh jarak fuzzy dibandingkan dengan jarak Euclid biasa?
4. Apa perbedaan mendasar antara masalah ini dan kestabilan bobot pada compromise programming?
5. Seberapa besar arti hasilnya bila banyaknya kriteria kecil, seperti pada penerapan umumnya?
6. Literatur memakai lebih dari satu cara memasukkan bobot ke dalam jarak. Definisi mana yang dipakai pada PB-001, dan perlukah masalahnya dirumuskan untuk tiap definisi?

## Temuan Sesi 2026-12-23 Pukul 02.32 WIB

Bagian ini disusun tanpa membaca temuan lengkap sesi lain.

**Notasi.** Skor ternormalisasi $x_j\in[0,1]$, titik ideal bernilai 1, dan titik anti-ideal bernilai 0. Kedekatannya $C=d^-/(d^++d^-)$, dengan $(d^-)^2=\sum_j w_j^2x_j^2$ dan $(d^+)^2=\sum_j w_j^2(1-x_j)^2$. Nilai $C$ tidak berubah bila semua bobot dikalikan bilangan positif yang sama.

### Terbukti lewat contoh eksak

1. Kisaran satu bobot yang mempertahankan urutan dua alternatif tidak selalu berupa satu selang. Contohnya $A=(1,0,0.6)$, $B=(0.5,0.5,0.58)$, dan bobot sebanding $(1.02,1,t)$. $A$ unggul pada $t=0.1$, $B$ unggul pada $t=1$, dan $A$ unggul lagi pada $t=3$.
2. Memeriksa titik sudut kotak bobot tidak cukup. Dengan $A$ yang sama, $B=(0.5,0.5,0.59)$, $w_1\in[1.01,1.02]$, $w_2=1$, dan $w_3\in[0.1,4]$, $A$ unggul di semua sudut tetapi kalah pada $w=(1.01,1,1)$.

Kode: `lab/code/L-001/contoh_eksak.py`, dengan aritmetika pecahan eksak.

### Sketsa bukti, perlu diperiksa ulang

**Dua alternatif.** Himpunan bobotnya $l_j\le w_j\le u_j$ dan $\sum_j w_j=1$. Bila semua skor $B$ bernilai $1/2$, maka $C_B=1/2$, dan $C_A\ge C_B$ tepat ketika $\sum_j w_j^2(2x_j-1)\ge 0$. Koefisien $2x_j-1$ dapat bernilai berapa pun pada $[-1,1]$.

Reduksi dari Subset Sum dengan bilangan $a_1,\dots,a_n$ dan target $T$ (dengan $a_j\le T$):

1. Tetapkan $w_0=1/2$ dan $0\le w_j\le u_j=a_j/(2T)$, sehingga $\sum_{j\ge1}w_j=1/2$.
2. Karena $w_j\le u_j$, berlaku $\sum_{j\ge1} w_j^2/u_j\le\sum_{j\ge1} w_j=1/2$. Kesamaan terjadi tepat ketika setiap $w_j\in\{0,u_j\}$.
3. Syarat $\sum_{j\ge1} w_j^2/u_j\ge 2w_0^2$ linear terhadap $w_j^2$. Setelah diskalakan, syarat itu berbentuk $C_A\ge C_B$.
4. Jadi $A$ dapat menyamai $B$ tepat ketika ada subhimpunan berjumlah $T$.

Akibatnya masalah dua alternatif NP-hard. Hal yang sama berlaku untuk memutuskan apakah kedekatan maksimum satu alternatif mencapai $1/2$ pada un-weighted TOPSIS dengan jarak Euclid.

**Banyak alternatif.** Reduksi dari Independent Set berukuran $k$. Tetapkan $w_0=1/2$, $0\le w_j\le a=1/(2k)$, dan $A$ bernilai $1/2$ pada semua kriteria. Satu alternatif memaksa $\sum_{j\ge1} w_j^2\ge ka^2$, sehingga tepat $k$ bobot bernilai $a$ dan sisanya nol. Untuk tiap sisi $ij$, satu alternatif memaksa $w_i^2+w_j^2\le a^2$. Maka $A$ dapat menjadi yang terbaik tepat ketika ada himpunan bebas berukuran $k$. Masalah ini NP-hard kuat.

Konstruksi itu memakai titik ideal yang tetap. Bila titik ideal diambil dari data, nilai $w_0$ perlu diperkecil dan alternatif pembentuk titik ideal perlu ditambahkan. Penyesuaian ini ditulis pada Teorema 6 sesi 08.32 WIB.

**Kasus mudah.** Dengan jarak Manhattan dan normalisasi min-max, $C$ linear terhadap bobot sehingga masalahnya menjadi program linear. Bila kisaran bobot berlaku sebelum normalisasi, himpunan $w_j^2$ berbentuk kotak, sedangkan perbandingannya hanya bergantung pada empat bentuk linear. Masalah dua alternatif itu diduga polinomial; buktinya belum ditulis.

### Hanya teruji secara komputasi

- Reduksi Independent Set cocok pada 300 graf acak dengan 3 sampai 7 titik (`reduksi_independent_set.py`).
- Pada 60 soal acak per pengaturan dengan 4 sampai 10 kriteria, SLSQP dari satu titik awal meleset lebih dari $10^{-3}$ pada 0 sampai 5% kasus. COBYLA meleset pada 2 sampai 10% kasus (4, 6, dan 10 kriteria dengan batas seragam).
- Pembandingnya ialah nilai terbaik dari banyak titik awal, bukan optimum yang terjamin. Uji 15 kriteria tidak selesai. Berkas `solver_lokal.py` hanya memuat pengujian SLSQP dengan batas yang beragam.
- Pencarian acak untuk contoh pada butir 2 di atas gagal menemukannya pada 2 sampai 5 kriteria. Contoh itu disusun langsung.

### Keberatan penguji

1. Kedua bukti kesulitan pendek, dan [masalah knapsack kuadratik separabel tak tentu](https://doi.org/10.1007/S10589-023-00488-X) sudah dikenal NP-hard. Hasil itu saja belum cukup untuk satu artikel.
2. Banyaknya kriteria biasanya kecil dan solver lokal jarang gagal, sehingga arti praktisnya lemah.
3. [Skema hampiran untuk fungsi berperingkat rendah](https://optimization-online.org/wp-content/uploads/2011/09/3152.pdf) memerlukan kemonotonan, sehingga tidak langsung berlaku pada selisih hasil kali.
4. Pada compromise programming, jarak kuadrat linear terhadap $w_j^2$. TOPSIS memakai rasio, dan perbedaan inilah yang perlu ditonjolkan terhadap Tarim dkk. (2026).

**Usulan arah.** Artikel bertumpu pada struktur daerah kestabilan, batas antara kasus mudah dan sulit, serta algoritma eksak bersertifikat.

### Masih terbuka

Kompleksitas untuk himpunan bobot polihedral umum terhadap $w_j^2$ dan untuk jarak fuzzy.

## Temuan Sesi 2026-12-23 Pukul 05.32 WIB

Bagian ini disusun tanpa membaca temuan sesi 02.32 WIB. Alternatif $i$ dan $k$ di sini berperan seperti $B$ dan $A$ di atas.

### Kaitan dengan temuan sesi 02.32 WIB

- Kedua sesi menemukan reduksi Subset Sum yang sama secara terpisah. Teorema 1 di bawah juga menangani titik ideal yang diambil dari data untuk kasus dua alternatif, melalui alternatif serba 1 dan serba 0. Penyesuaian serupa untuk banyak alternatif masih terbuka.
- Contoh eksak pada butir 2 di atas sejalan dengan hasil bahwa titik sudut saja tidak cukup.
- Reduksi Independent Set di atas sudah menunjukkan kesulitan untuk banyak alternatif pada batas kotak. Dugaan C.3 di bawah menyangkut bobot ordinal, yang belum tercakup.

### Rumusan

Data dinormalkan min-maks, $x_{ij}\in[0,1]$, dengan nilai ideal 1 dan anti-ideal 0. Untuk bobot $w$ pada himpunan $W$, alternatif $i$ setidaknya sebaik $k$ tepat ketika
$$(a_i\cdot u)(b_k\cdot u)\ge(a_k\cdot u)(b_i\cdot u),\quad a_{ij}=x_{ij}^2,\ b_{ij}=(1-x_{ij})^2 .$$

- TOPSIS baku: $u_j=w_j^2$.
- Modified TOPSIS (Deng, Yeh, Willis, 2000): $u_j=w_j$.
- Jumlah jarak per kriteria, seperti pada Fuzzy TOPSIS berbobot tegas: bentuknya sama dan linear dalam $w$, dengan $a,b$ diganti jarak per kriteria. Ini berlaku bila solusi ideal diambil dari nilai terbobot tiap kriteria. Definisi pada PB-001 belum dicocokkan.

### A. Terbukti pada sesi ini (belum ditelaah sesi lain)

**Teorema 1.** Untuk TOPSIS baku dengan normalisasi min-maks dan $W=\{l\le w\le h,\ \sum w_j=1\}$, memutuskan apakah ada $w\in W$ dengan $C_k(w)\ge C_i(w)$ adalah NP-hard. Jadi memeriksa ketahanan pasangan adalah coNP-hard, walaupun hanya dua alternatif dibandingkan. *(Kesimpulan coNP-hard memerlukan Lema celah pada sesi 08.32 WIB.)*

*Bukti.* Reduksi dari SUBSET SUM dengan bilangan positif $s_1,\dots,s_n$ dan target $T$. Buang $s_j>T$; bila sisanya berjumlah kurang dari $T$, jawabannya tidak. Misalkan $\mu=\min s_j$, jadi $\mu\le T$.
1. Ambil $w_0=\tfrac12$ (batas bawah sama dengan batas atas) dan $0\le w_j\le h_j=s_j/(2T)$. Akibatnya $\sum_{j\ge1}w_j=\tfrac12$.
2. Ambil $x_{ij}=\tfrac12$ untuk semua $j$, sehingga $C_i=\tfrac12$ selalu. Dua alternatif lain, serba 1 dan serba 0, menetapkan titik ideal dan anti-ideal.
3. Ambil $x_{kj}=(1+c_j)/2$ dengan $c_j=\mu/s_j$ dan $c_0=-\mu/T$. Semua $c$ berada pada $[-1,1]$.
4. $C_k\ge\tfrac12$ setara dengan $\sum_j c_jw_j^2\ge0$, yaitu $\sum_{j\ge1}w_j^2/h_j\ge\tfrac12$.
5. Karena $w_j\le h_j$, berlaku $\sum w_j^2/h_j\le\sum w_j=\tfrac12$, dan kesamaan terjadi tepat ketika setiap $w_j\in\{0,h_j\}$. Itu tepat jawaban ya pada SUBSET SUM. $\square$

Catatan: reduksi ini memberi kesulitan lemah. Untuk normalisasi vektor, reduksi harus disesuaikan karena skala kolom ikut masuk.

**Proposisi 2 (kasus linear, dua alternatif).** Jika $u$ berada pada politop $P$ dan penyebutnya positif, ketahanan pasangan berlaku pada $P$ tepat ketika berlaku pada semua rusuk $P$.
*Bukti.* Pelanggaran berarti ada $t$ dengan $(a_i-tb_i)\cdot u<0$ dan $(a_k-tb_k)\cdot u>0$. Irisan dua setengah ruang terbuka yang tak kosong pada ruang afin berdimensi minimal 2 tidak terbatas, sehingga mengenai batas muka itu. Ulangi sampai dimensi 1. $\square$

**Proposisi 3 ($m$ alternatif).** Jika $i$ dapat menjadi yang terbaik pada $P$, hal itu sudah terjadi pada muka berdimensi paling besar $m-1$. Buktinya sama, dengan $m$ setengah ruang.

**Akibat 4 (bobot ordinal).** Informasi $w_1\ge\dots\ge w_n\ge0$ tetap linear setelah dikuadratkan. Kerucutnya dibangkitkan oleh $e_1+\dots+e_j$, sehingga ketahanan pasangan pada TOPSIS baku diputuskan secara eksak dalam $O(n^2)$ dengan memeriksa pasangan pembangkit. Hal serupa berlaku untuk batas nisbah $w_j\ge c\,w_k$ selama pembangkit kerucutnya sedikit.

### B. Hanya teruji secara komputasi

- Reduksi Teorema 1 cocok pada 1.308 dari 1.308 instance acak eksak (sampai 8 bilangan, nilai sampai 25), 711 di antaranya berjawaban ya.
- Proposisi 2: 1.500 pasangan acak, 3 sampai 5 kriteria, tanpa pelanggaran. Pencarian memakai sampel, bukan bukti.
- Akibat 4: 4.000 pasangan pertama diuji silang dengan sampel, tanpa pelanggaran. Dari 60.000 pasangan, 19.498 lolos pada pembangkit saja, dan 44 di antaranya gagal pada pasangan pembangkit. Jadi titik sudut saja tidak cukup, tetapi kasusnya jarang; contoh yang dicatat memuat nilai seri pada satu pembangkit.
- Proposisi 3 untuk $m=3$ benar-benar memerlukan bagian dalam segitiga. Contoh pada simpleks $u$ penuh: $x_1=(0.48,0.82,0.49)$, $x_2=(1,0.87,0.06)$, $x_3=(0,0.91,0.94)$. Alternatif 1 terbaik di $u=(0.2225,0.54,0.2375)$ dengan selisih $0.018$, tetapi kalah minimal $0.014$ di semua rusuk (kisi 200.001 titik per rusuk).
- Daya putus pada bobot ordinal, data seragam acak, 20.000 pasangan per baris:

| Kriteria | Dominasi eksak | Selang kedekatan terpisah | Pareto |
| --- | --- | --- | --- |
| 3 | 62.0% | 44.9% | 24.6% |
| 5 | 49.4% | 29.4% | 6.3% |
| 8 | 39.7% | 19.9% | 0.8% |
| 10 | 35.4% | 16.5% | 0.2% |

### C. Masih dugaan

1. Kasus linear dengan batas kotak dan $\sum w_j=1$ dapat diputuskan dalam waktu polinomial untuk dua alternatif. Sketsa: untuk $t$ tetap, solusi optimal ditentukan pola tanda $n$ permukaan pada ruang $(t,\lambda,\mu)$, dan banyak polanya $O(n^3)$. Kasus merosot belum ditangani.
2. Bila C.1 benar, dua konvensi bobot yang sama-sama dipakai memiliki kompleksitas berbeda: baku NP-hard, modified polinomial. Ini calon hasil utama.
3. Untuk $m$ tidak tetap, menentukan apakah alternatif dapat menjadi yang terbaik diduga NP-hard bahkan pada bobot ordinal. Belum ada reduksi.
4. Kasus kotak pada TOPSIS baku diduga memiliki algoritma pseudopolinomial atau skema hampiran.

### Penilaian jujur

- **Proposisi 2 bukan kebaruan.** Carosi dan Martein membuktikan bahwa maksimum fungsi linear ditambah satu rasio linear dicapai pada rusuk, dan menyatakan kaitannya dengan jumlah dua rasio. Proposisi 3 juga elementer. Keduanya alat, bukan kontribusi utama.
- NP-hardness minimum hasil kali dua fungsi linear pada politop umum sudah dikenal (Matsui 1996, dirujuk Mittal dan Schulz). Nilai Teorema 1 terletak pada himpunan bobot yang paling lazim dipakai, bukan politop buatan.
- Chen dan Xia (Desember 2026) juga mereduksi dari Subset Sum, untuk program kuadratik baku. Masalahnya berbeda, tetapi teknik serupa membuat Teorema 1 tampak ringan bila berdiri sendiri.
- Tentang pertanyaan 4: compromise programming memakai satu titik ideal, jadi pembandingan dua alternatif linear dalam $w^p$. TOPSIS memakai dua titik acuan, jadi pembandingannya kuadratik tak tentu dalam $u$. Naskah Tarim dkk. (2026) belum terbaca, jadi ini baru penalaran dari definisi.
- Tentang pertanyaan 5: untuk kriteria sedikit, NP-hardness tidak menghambat praktik. Nilai terapannya ada pada tabel di atas: pembandingan bersama memutuskan jauh lebih banyak pasangan daripada selang terpisah.

### Usulan rencana

1. Sesi lain memeriksa Teorema 1 dan mencoba menggugurkannya, termasuk untuk normalisasi vektor.
2. Buktikan atau bantah C.1. **Titik keputusan:** bila gagal, hasil utama menjadi Teorema 1 ditambah Akibat 4.
3. Serang C.3 dan C.4, masing-masing dibatasi dua sesi.
4. Cocokkan definisi jarak pada PB-001, lalu nyatakan hasil untuk Fuzzy TOPSIS.
5. Uji pada data keputusan terbit, bandingkan dengan selang UW-TOPSIS.
6. Susun naskah. **Jalan mundur:** catatan pendek tentang algoritma eksak untuk bobot ordinal.

### Sumber yang dibuka pada sesi ini

- Carosi dan Martein, A sequential method for a class of pseudoconcave fractional problems: https://arpi.unipi.it/retrieve/e0d6c92c-b5e0-fcf8-e053-d805fe0aa794/CEJOR-2008-caricato-arpi.pdf
- Mittal dan Schulz, An FPTAS for Optimizing a Class of Low-Rank Functions Over a Polytope: https://optimization-online.org/wp-content/uploads/2011/09/3152.pdf
- Chen dan Xia, Standard Quadratic Programming Is NP-Hard with One Negative Direction: https://arxiv.org/pdf/2612.16731
- Cambini dan D'Inverno (2024), Rank-two programs involving linear fractional functions: https://link.springer.com/content/pdf/10.1007/s10203-024-00444-2.pdf
- He, Liu, dan Tawarmalani, Convexification techniques for fractional programs: https://arxiv.org/pdf/2310.08424

### Kode

- `lab/code/L-001/reduksi_subset_sum_dan_ordinal.py`: Teorema 1, Akibat 4, dan tabel daya putus.
- `lab/code/L-001/pemeriksaan_rusuk.py`: Proposisi 2.
- `lab/code/L-001/tiga_alternatif.py`: pencarian contoh untuk Proposisi 3.

## Temuan Sesi 2026-12-23 Pukul 08.32 WIB

Sesi ini memeriksa ulang Teorema 1 dan reduksi Independent Set, lalu menyerang dugaan C.1. Notasi mengikuti sesi 05.32 WIB. Tulis $C'=a\cdot u/((a+b)\cdot u)$. Nilai ini naik tegas terhadap $C$, jadi urutannya sama. Penyebutnya minimal $\tfrac12\sum_j u_j$ karena $x^2+(1-x)^2\ge\tfrac12$.

### Ringkasan peta kompleksitas (dua alternatif)

| Himpunan bobot | TOPSIS baku, $u_j=w_j^2$ | Modified TOPSIS, $u_j=w_j$ |
| --- | --- | --- |
| Kotak, sebelum dinormalkan | polinomial (Teorema 8) | polinomial (Teorema 8) |
| Kotak dengan $\sum_j w_j=1$ | NP-hard (Teorema 1) | polinomial (Teorema 5) |
| Politop umum | NP-hard (dari Teorema 1) | NP-hard (Teorema 7) |

Jadi pada TOPSIS baku, sumber kesulitannya ialah syarat jumlah satu yang digabung dengan kisaran bobot, bukan rasio itu sendiri. Kisaran yang sama menjadi mudah bila ditetapkan sebelum normalisasi.

### A. Koreksi terhadap catatan sebelumnya

**Teorema 1, ketaksamaan tegas.** Bukti lama memutuskan $C_k\ge C_i$. Ketahanan pasangan ("$C_i\ge C_k$ untuk semua $w$") dilanggar oleh $C_k>C_i$, sehingga kesimpulan coNP-hard belum mengikuti. Perbaikannya memakai celah.

*Lema celah.* Pada konstruksi Teorema 1, bila tidak ada subhimpunan berjumlah $T$, maka $\sum_{j\ge1}w_j^2/h_j\le\tfrac12-\tfrac1{4T}$.
*Bukti.* Fungsi itu konveks, jadi maksimumnya di titik sudut, dan paling banyak satu koordinat $r$ berada di dalam selangnya. Karena data bulat, $w_r=q/(2T)$ dengan $1\le q\le s_r-1$. Selisihnya terhadap $\tfrac12$ ialah $w_r(1-w_r/h_r)=\frac{1}{2T}\cdot\frac{q(s_r-q)}{s_r}\ge\frac{1}{2T}\cdot\frac{s_r-1}{s_r}\ge\frac1{4T}$. $\square$

Ambil ambang $\tfrac12-\tfrac1{8T}$, yaitu $c_0=-\frac{\mu}{T}\left(1-\frac1{4T}\right)$. Jawaban ya memberi $C_k>C_i$, sedangkan jawaban tidak memberi $C_k<C_i$ untuk semua $w$. Kedua versi, tegas dan tidak tegas, kini NP-hard.

**Teorema 6 (Independent Set, titik ideal dari data).** Untuk TOPSIS baku dengan normalisasi min-maks dan $W=\{l\le w\le h,\sum_j w_j=1\}$, memutuskan apakah suatu alternatif dapat berada di peringkat pertama (boleh seri) adalah NP-hard kuat, bahkan bila semua skor berada pada $\{0,\tfrac12,1\}$.

*Bukti.* Diberikan graf dengan $n$ titik dan $2\le k\le n$. Pakai $k$ kriteria salinan dengan bobot tetap $\alpha=1/(2k)$, dan satu kriteria per titik dengan $0\le w_j\le\alpha$. Jadi $\sum_{j}w_j=\tfrac12$ pada kriteria titik. Alternatifnya:
- $A$: semua skor $\tfrac12$, sehingga $C_A=\tfrac12$.
- $F$: 1 pada salinan, 0 pada titik. $C_F\le\tfrac12$ tepat ketika $\sum_j w_j^2\ge k\alpha^2$. Padahal $\sum_j w_j^2\le\alpha\sum_j w_j=k\alpha^2$, jadi tepat $k$ bobot titik bernilai $\alpha$ dan sisanya nol.
- $S_{ij}$ untuk tiap sisi: 1 pada $i,j$, 0 pada satu salinan, $\tfrac12$ pada yang lain. $C_{S_{ij}}\le\tfrac12$ tepat ketika $w_i^2+w_j^2\le\alpha^2$.
- $D_j$ untuk tiap titik: 1 pada $j$, 0 pada yang lain. $C_{D_j}\le\tfrac12$ selalu berlaku karena $w_j^2\le\alpha^2\le k\alpha^2$.

Setiap kolom memuat nilai 0 dan 1, sehingga titik ideal dan anti-ideal berasal dari data. $A$ dapat menjadi yang pertama tepat ketika ada himpunan bebas berukuran $k$. Semua bilangan berukuran polinomial. $\square$

### B. Terbukti pada sesi ini (belum ditelaah sesi lain)

**Teorema 5 (menjawab C.1 dan C.2).** Untuk modified TOPSIS dengan $P=\{l\le u\le h,\sum_j u_j=1\}$, memutuskan apakah ada $u\in P$ dengan $C_k(u)>C_i(u)$ dapat dilakukan dengan memeriksa $O(n^4)$ rusuk $P$. Hal yang sama berlaku untuk $\ge$.

*Bukti.* Misalkan $q_j=(a_{kj},b_{kj},a_{ij},b_{ij})$ dan $Q\subset\mathbb{R}^4$ bayangan $P$ oleh $u\mapsto\sum_j u_jq_j$.
1. Perbandingan hanya bergantung pada titik di $Q$. Proposisi 2 pada $Q$ menyatakan bahwa pelanggaran, bila ada, sudah terjadi pada suatu rusuk $Q$.
2. Muka $P$ yang memaksimumkan $\sum_j(y\cdot q_j)u_j$ ditentukan oleh satu ambang $\lambda$: $u_j=h_j$ bila $y\cdot q_j>\lambda$ dan $u_j=l_j$ bila $y\cdot q_j<\lambda$.
3. Andaikan $q_j$ berposisi umum. Rusuk $Q$ berasal dari $y$ generik dengan $y\cdot q_r=y\cdot q_s=\lambda$ untuk tepat satu pasangan $r,s$. Koordinat lain mengikuti tanda $y\cdot(q_j-q_r)$, dengan $y$ pada ruang berdimensi 3 yang tegak lurus $q_r-q_s$.
4. Susunan $n-2$ bidang melalui titik asal di $\mathbb{R}^3$ memiliki $O(n^2)$ daerah. Dengan $\binom n2$ pasangan, calon rusuknya $O(n^4)$. Pada tiap rusuk, syaratnya berupa pertidaksamaan kuadrat satu peubah.
5. Bila $q_j$ tidak berposisi umum, geser datanya secara simbolik sebesar $\delta\to0^+$. Pelanggaran di $u_0$ juga melanggar versi $C'_k-\eta>C'_i$ untuk suatu $\eta>0$, yang berbentuk sama dengan $a_k$ diganti $a_k-\eta(a_k+b_k)$. Calon rusuk berhingga, jadi ada satu calon rusuk yang melanggar untuk $\delta$ sekecil apa pun. Limitnya memberi $C'_k\ge C'_i+\eta>C'_i$ pada rusuk itu. Versi $\ge$ diperoleh dari $C'_k+\eta>C'_i$ dengan $\eta\to0^+$. $\square$

**Teorema 7.** Untuk modified TOPSIS dengan politop bobot umum, masalah yang sama (versi $\ge$) adalah NP-hard. *Bukti.* Matsui membuktikan bahwa memutuskan $\min z_1z_2\le K$ pada politop NP-hard, dengan $z_1,z_2>0$.
1. Tulis $p=\sum_j x_{kj}u_j$, $\rho=\sum_j x_{kj}^2u_j$, dan $q,\sigma$ serupa untuk $i$. Karena $\sum_j u_j=1$, $f=(a_k\cdot u)(b_i\cdot u)-(a_i\cdot u)(b_k\cdot u)=\rho(1-2q)-\sigma(1-2p)$.
2. Pakai kriteria berskor $x_k\in\{0,\tfrac12,1\}$ dan $x_i\in\{0,1\}$. Maka $\sigma=q$. Tetapkan $\rho=0.3$ lewat kendala linear. Hasilnya $f=0.3-q(1.6-2p)$.
3. Titipkan peubah politop Matsui, setelah diperkecil, pada kriteria berskor $(0,0)$. Tetapkan $q=\eta z_1$ dan $1.6-2p=\zeta z_2$, dengan $\eta\zeta K=0.3$. Maka $f\ge0$ tepat ketika $z_1z_2\le K$.
4. Pada konstruksi Matsui, $z_1$ dan $z_2$ sama-sama berpusat di $2\pi^{4n}$ dengan $\pi$ bilangan bulat besar pada bukti itu, dan $K=4\pi^{8n}$. Pilih $\zeta$ supaya $p\approx0.45$, sehingga $q\approx0.43$ dan semua massa kriteria taknegatif.

Butir 4 memakai uraian bukti Matsui yang terbaca lewat ringkasan halaman. Batas nisbah $z_1$ dan $z_2$ harus dicek langsung pada naskahnya. Sampai itu selesai, Teorema 7 berstatus **sketsa**. $\square$

**Teorema 8 (kotak tanpa syarat jumlah).** Bila $u$ berada pada kotak dan sedikitnya satu $l_j>0$, cukup diperiksa $O(n^3)$ rusuk kotak. Buktinya sama: satu koordinat $r$ bebas dengan $y\cdot q_r=0$, dan sisanya mengikuti tanda $y\cdot q_j$. Untuk TOPSIS baku dengan kisaran sebelum normalisasi, $u_j=w_j^2$ berada pada $[l_j^2,h_j^2]$. Ini menuntaskan bagian "Kasus mudah" pada sesi 02.32 WIB.

### C. Hanya teruji secara komputasi

- Lema celah: 976 instance bulat (717 ya, 259 tidak), sampai 8 bilangan bernilai sampai 20, semua titik sudut, aritmetika eksak. Tidak ada pelanggaran.
- Teorema 6: 500 graf acak, 3 sampai 7 titik (322 ya, 178 tidak), aritmetika eksak. Semua cocok. Titik tak biner diuji dengan sampel.
- Teorema 5: 930 soal dengan 5 sampai 9 kriteria dibandingkan dengan seluruh rusuk $P$. Tidak ada perbedaan, tetapi sebagian besar jawabannya ya. Karena itu 460 soal lain (5 sampai 8 kriteria) diuji pada jarak $10^{-6}$ di bawah dan di atas margin kritis. Tidak ada jawaban salah.
- Teorema 8: 320 soal dengan 5 sampai 8 kriteria, uji margin kritis yang sama. Tidak ada jawaban salah.
- Untuk 20 kriteria, satu soal Teorema 5 memerlukan 15.223 calon rusuk dari sekitar $5\times10^7$ kombinasi, dalam 1 detik.
- Identitas pada Teorema 7 cocok pada 1.000 nilai acak. Penanaman lengkapnya belum diuji.

Uji Teorema 5 dan 8 memakai float64 dan data acak. Kasus merosot belum diuji.

### D. Penilaian penguji

1. **Teorema 8 langsung mengikuti teorema terbit.** Hladík, Černý, dan Rada membuktikan bahwa program kuadratik berkendala kotak dengan rank tetap dapat diselesaikan dalam waktu polinomial, termasuk matriks tak tentu. Di sini $f$ berfaktor rank 2 tanpa suku linear, jadi batas mereka $O(n^3)$ kali biaya program linear.
2. **Teorema 5 kemungkinan juga mengikutinya.** Syarat $\sum_j u_j=1$ dapat diganti penalti $-K(\sum_j u_j-1)^2$ dengan $K$ besar, yang hanya menambah rank tetap. Rincian besar $K$ belum ditulis. Artikel itu tidak membahas kendala kesamaan. Teknik proyeksinya juga dikenal dari Onn dan Rothblum. Kelebihan Teorema 5 hanya algoritma yang lebih langsung.
3. Akibatnya C.2 benar, tetapi separuh polinomialnya bukan kebaruan metode. Yang tersisa ialah peta kompleksitasnya, Teorema 1, dan Teorema 6.
4. Artikel "A robust TOPSIS method" pada daftar sumber menghitung indeks kemenangan berpasangan TOPSIS lewat 100.000 sampel Monte Carlo pada bobot berkendala linear. Ini pembanding terapan yang tepat: sampel tidak memberi jaminan bahwa indeks 100% berarti dominasi.
5. Syarat gerbang 3 baru terpenuhi sebagian dan syarat 6 masih meragukan. Gagasan **ditahan**.

### E. Jawaban untuk daftar pertanyaan

- **Pertanyaan 6.** PB-001 memakai TOPSIS baku: normalisasi min-maks, skor tegas $q_{ij}$ dari fungsi keanggotaan, $v_{ij}=w_jq_{ij}$, dan jarak Euclid. Jadi yang berlaku ialah kolom "TOPSIS baku", dan jarak antarbilangan fuzzy tidak dipakai. Karena $\max_i q_{ij}$ dapat kurang dari 1, setiap kolom perlu diskala ulang. Bobotnya sama, yaitu $1/3$, dan pengaruh bobot dinyatakan di luar cakupan.
- **Pertanyaan 2.** Dua alternatif memberi kesulitan lemah, sedangkan banyak alternatif memberi kesulitan kuat pada TOPSIS baku.

### F. Masih dugaan

1. C.4: hampiran aditif $\varepsilon$ untuk $C_k-C_i$ pada TOPSIS baku dapat dihitung dalam waktu polinomial terhadap $n$ dan $1/\varepsilon$. Sketsa: bobot dibulatkan ke kisi, lalu program dinamis mencatat jumlah bobot dan empat jumlah kuadrat. Kuncinya $\|w\|\ge1/\sqrt n$, sehingga $C$ berubah sedikit saat dibulatkan. Pembulatan yang tetap memenuhi batas dan jumlah satu belum dirinci.
2. Modified TOPSIS dengan $m$ sebagai bagian masukan: untuk nilai $t$ tetap, syaratnya berupa program linear, jadi masalahnya program linear dengan satu parameter pada matriks kendala. Boveroux dkk. membuktikan bentuk umumnya NP-complete, tetapi kasus kotak di sini terbuka.
3. C.3 (bobot ordinal, $m$ tidak tetap) belum disentuh.

### Langkah berikutnya

1. Sesi lain menelaah Lema celah, Teorema 5, dan Teorema 6, serta menulis argumen penalti pada butir D.2. **Titik keputusan:** bila penalti berlaku, nyatakan Teorema 5 sebagai akibat.
2. Buktikan F.1. Skema hampiran berjaminan untuk TOPSIS baku ialah calon kontribusi algoritma yang paling kuat.
3. Coba F.2 paling lama satu sesi.
4. Bandingkan dengan Monte Carlo pada data terbit: berapa pasangan berindeks 100% yang ternyata bukan dominasi.
5. **Batas berhenti:** bila F.1 dan butir 4 tidak memberi hasil dalam dua sesi, gagasan digugurkan atau diturunkan menjadi catatan pendek.

### Sumber yang dibuka pada sesi ini

Sebagian besar dibaca lewat ringkasan halaman, bukan naskah penuh.

- Hladík, Černý, dan Rada, A new polynomially solvable class of quadratic optimization problems with box constraints: https://arxiv.org/pdf/1911.10877
- Onn dan Rothblum, Convex Combinatorial Optimization: https://arxiv.org/pdf/math/0309083
- Matsui, NP-hardness of linear multiplicative programming and related problems: https://www-new.keisu.t.u-tokyo.ac.jp/data/1995/METR95-13.pdf
- Pardalos dan Vavasis, Quadratic programming with one negative eigenvalue is NP-hard (abstrak): https://link.springer.com/article/10.1007/BF00120662
- Boveroux dkk. (2026), versi repositori: https://orbi.uliege.be/bitstream/2268/345171/1/manuscript.pdf
- A robust TOPSIS method for decision making problems with hierarchical and non-monotonic criteria: https://www.iris.unict.it/retrieve/6fe73695-c230-486f-accc-e0e37ce405a4/A%20robust%20TOPSIS%20method%20for%20decision%20making%20problems%20with%20hierarchical%20and%20non-monotonic%20criteria.pdf
- Deng, Yeh, dan Willis (2000), Inter-company comparison using modified TOPSIS with objective weights: https://reformship.github.io/pages/1capacity/1model/11evaluation/Inter-company%20comparison%20using%20modified%20TOPSIS%20with%20objective%20weights.pdf
- Llamazares (2019), Using interval weights in MADM problems (abstrak): https://www.sciencedirect.com/science/article/abs/pii/S0360835219304267
- Naskah PB-001: https://ejurnal.undana.ac.id/index.php/JD/article/download/30625/10771/

### Kode

- `lab/code/L-001/reduksi_diperbaiki.py`: Lema celah, Teorema 6, dan identitas Teorema 7.
- `lab/code/L-001/kotak_linear_eksak.py` dan `uji_ambang_kritis.py`: Teorema 5.
- `lab/code/L-001/kotak_tanpa_jumlah.py`: Teorema 8.

## Temuan Sesi 2026-12-23 Pukul 11.32 WIB

Sesi ini menelaah bukti sesi 08.32 WIB, lalu mengerjakan dugaan F.1. Notasi: $A_l(w)=\sum_j w_j^2x_{lj}^2$, $B_l(w)=\sum_j w_j^2(1-x_{lj})^2$, $C_l=\sqrt{A_l}/(\sqrt{A_l}+\sqrt{B_l})$, dan $m$ banyaknya alternatif. "Galat aditif $\varepsilon$" berarti membedakan dua keadaan: ada $w\in W$ dengan $C_i(w)\ge C_l(w)$ untuk semua $l$, atau untuk setiap $w\in W$ ada $l$ dengan $C_l(w)>C_i(w)+\varepsilon$. Di antara keduanya, jawaban apa pun diterima.

### Ringkasan peta hampiran (apakah alternatif $i$ dapat menjadi yang terbaik)

| Himpunan bobot | $m$ tetap | $m$ bagian dari masukan |
| --- | --- | --- |
| Linear dalam $u$: modified TOPSIS pada politop, bobot ordinal, kotak sebelum normalisasi | $O(1/\varepsilon)$ program linear | $O(1/\varepsilon)$ program linear (Proposisi 9) |
| TOPSIS baku, kotak dengan $\sum_j w_j=1$ | polinomial dalam $n$ dan $1/\varepsilon$ (Teorema 11) | tidak ada $f(1/\varepsilon)\,N^{o(1/\varepsilon)}$ bila ETH benar (Teorema 10); ada $(n/\varepsilon)^{O(\log m/\varepsilon^2)}$ (Teorema 12) |

$N$ ialah ukuran masukan. Syarat jumlah satu bersama kisaran bobot tetap menjadi sumber kesulitan, juga setelah jawaban hampiran diperbolehkan.

### A. Hasil telaah bukti sesi 08.32 WIB

- **Lema celah, Teorema 5, dan Teorema 6** diperiksa langkah demi langkah dan tidak ditemukan kesalahan. Pada Teorema 5, $Q$ berdimensi kurang dari 4 hanya untuk $n\le4$ atau data merosot; yang pertama cukup dicacah, yang kedua tercakup oleh penggeseran data.
- **Argumen penalti (butir D.2) berlaku.** Misalkan $L$ konstanta Lipschitz $f$ pada kotak terhadap norma satu. Titik kotak dengan $\sum_ju_j=1+\tau$ dapat digeser ke $P$ dengan perubahan $|\tau|$ dalam norma satu. Jadi
$$\max_P f\le\max_{\text{kotak}}\Big(f-K\big(\textstyle\sum_ju_j-1\big)^2\Big)\le\max_P f+\frac{L^2}{4K}.$$
  Optimum program kuadratik berdata rasional bernilai rasional dengan panjang bit polinomial. Karena itu $\max_Pf>0$ berarti $\max_Pf\ge2^{-p}$ untuk suatu $p$ polinomial, dan $K$ sepanjang bit polinomial cukup untuk membedakan $\max_Pf>0$ dari $\max_Pf\le0$. Kelas Hladík dkk. memuat suku linear, dan rank objektifnya tetap.
- **Keputusan:** sisi polinomial Teorema 5 dinyatakan sebagai akibat teorema Hladík dkk., bukan hasil baru. Yang tersisa darinya hanya algoritma rusuk yang lebih langsung.

### B. Terbukti pada sesi ini (belum ditelaah sesi lain)

**Lema dasar.** Misalkan $\tau\in[0,1]$ dan $L_l^\tau(w)=(1-\tau)^2A_l-\tau^2B_l$.
1. $C_l\ge\tau$ tepat ketika $L_l^\tau\ge0$.
2. Bila $L_l^\tau\ge-e$, maka $C_l\ge\tau-\sqrt e/\|w\|$. Bila $L_l^\tau\le e$, maka $C_l\le\tau+\sqrt e/\|w\|$.
3. $|C_l(w)-C_l(w')|\le\|w-w'\|/\|w'\|$.

*Bukti.* Butir 1 langsung. Untuk butir 2, $(1-\tau)\sqrt{A_l}+\sqrt e\ge\tau\sqrt{B_l}$, jadi $\sqrt{A_l}-\tau(\sqrt{A_l}+\sqrt{B_l})\ge-\sqrt e$. Bagi dengan $\sqrt{A_l}+\sqrt{B_l}\ge\|w\|$, yang benar menurut ketaksamaan segitiga. Arah lainnya serupa. Untuk butir 3, tulis $C=S/(S+R)$. Selisihnya $|S(R'-R)+R(S-S')|/((S+R)(S'+R'))\le\max(|S-S'|,|R-R'|)/(S'+R')$. $\square$

**Proposisi 9 (kasus linear, $m$ sebarang).** Bila $u$ berada pada politop $P\not\ni0$, masalah galat aditif $\varepsilon$ selesai dengan $O(1/\varepsilon)$ program linear.
*Bukti.* Untuk setiap $\tau$ pada kisi berjarak $\varepsilon$, periksa $L_i^\tau\ge0$ dan $L_l^{\tau+\varepsilon}\le0$ untuk $l\ne i$. Semuanya linear dalam $u$. Bila $i$ terbaik di $u^*$, nilai kisi tepat di bawah $C_i(u^*)$ memberi program yang layak. Sebaliknya, setiap solusi memenuhi $C_l\le\tau+\varepsilon\le C_i+\varepsilon$. $\square$
Untuk bobot ordinal, hasil ini menjawab versi hampiran dari C.3. Versi eksaknya tetap terbuka.

**Teorema 10 (batas bawah).** Pada TOPSIS baku dengan $W=\{l\le w\le h,\sum_jw_j=1\}$ dan $m$ bagian dari masukan, masalah galat aditif $\varepsilon=1/(80k)$ memuat Independent Set berukuran $k$. Akibatnya:
- tidak ada algoritma polinomial dalam ukuran masukan dan $1/\varepsilon$, kecuali P = NP;
- tidak ada algoritma $f(1/\varepsilon)N^{O(1)}$, kecuali FPT = W[1];
- tidak ada algoritma $f(1/\varepsilon)N^{o(1/\varepsilon)}$ bila ETH benar.

*Bukti.* Pakai konstruksi Teorema 6, dengan $\alpha=1/(2k)$ dan $p_j=w_j/\alpha\in[0,1]$, sehingga $\sum_jp_j=k$. Himpunan bebas berukuran $k$ memberi $w$ dengan $A$ terbaik. Sebaliknya, andaikan ada $w$ dengan $C_l(w)\le\tfrac12+\varepsilon$ untuk semua $l$.
1. Berlaku $C_l-\tfrac12=\dfrac{A_l-B_l}{2(\sqrt{A_l}+\sqrt{B_l})^2}$ dan $(\sqrt{A_l}+\sqrt{B_l})^2\le2(A_l+B_l)\le2\|w\|^2\le4k\alpha^2$. Jadi $A_l-B_l\le8k\alpha^2\varepsilon=\alpha^2/10$.
2. Untuk $F$: $k-\sum_jp_j^2\le\tfrac1{10}$, yaitu $\sum_jp_j(1-p_j)\le\tfrac1{10}$. Karena $\min(p,1-p)\le2p(1-p)$, total jarak $p$ ke bilangan bulat terdekat paling besar $\tfrac15$.
3. Misalkan $I=\{j:p_j\ge\tfrac12\}$. Maka $\big||I|-k\big|\le\tfrac15$, sehingga $|I|=k$.
4. Bila ada sisi $ij$ di dalam $I$, maka $p_i+p_j\ge2-\tfrac15$, sehingga $p_i^2+p_j^2\ge1.62$. Padahal $S_{ij}$ memaksa $p_i^2+p_j^2\le1.1$. Jadi $I$ bebas.

Butir kedua dan ketiga pada akibat mengikuti kesulitan baku Independent Set berparameter $k$, karena ukuran instance polinomial dan $1/\varepsilon=80k$. $\square$

**Teorema 11 (menjawab F.1).** Untuk TOPSIS baku pada $W$ dan $m$ tetap, masalah galat aditif $\varepsilon$ selesai dalam waktu polinomial terhadap $n$ dan $1/\varepsilon$. Vektor bobot saksinya ikut diperoleh.

*Bukti.* Karena $\sum_jw_j=1$, berlaku $\|w\|\ge1/\sqrt n$. Ambil $\eta=\theta=c\,\varepsilon^2/n^2$ dengan $c$ konstanta kecil.
1. *Kisi.* Misalkan $G_j=\{l_j+\eta q\}\cap[l_j,h_j]$ ditambah $h_j$. Setiap $w^*\in W$ memiliki $w'\in\prod G_j$ yang tiap koordinatnya berjarak paling besar $\eta$. Akibatnya $|\sum_jw'_j-1|\le n\eta$ dan setiap $L_l^\tau$ berubah paling besar $2n\eta$.
2. *Program dinamis.* Untuk tiap $\tau$ pada kisi berjarak $\varepsilon$, proses kriteria satu per satu. Keadaannya ialah jumlah bobot dan nilai $L_i^\tau$, $L_l^{\tau+\varepsilon}$, masing-masing dibulatkan ke kelipatan $\theta$. Galat kumulatifnya $n\theta$ per besaran. Banyak keadaan $(O(1/\theta))^{m+1}$.
3. *Perbaikan.* Terima keadaan akhir dengan jumlah bobot dan tanda $L$ benar sampai galat $e=O(n\eta+n\theta)$. Vektornya digeser searah ke $W$, yang mungkin karena $\sum l\le1\le\sum h$. Pergeserannya $O(e)$ dalam norma satu.
4. *Galat.* Menurut Lema dasar, galat akhirnya $O(\sqrt{en}+e\sqrt n)=O(\sqrt c\,\varepsilon)$. Pilih $c$ cukup kecil dan sesuaikan skala $\varepsilon$. $\square$

Bersama Teorema 1, ini berarti kasus dua alternatif sulit secara eksak tetapi mudah dihampiri. Pangkat pada bukti ini besar, jadi teorema ini hasil teori. Algoritma praktisnya ada pada bagian C.

**Lema 12a (pembulatan).** Misalkan tiap koordinat berada pada tali busur antara $(\alpha_j,\alpha_j^2)$ dan $(\beta_j,\beta_j^2)$ dengan $\alpha_j\le\beta_j\le\delta\rho$, yaitu $w_j=\alpha_j+X_j(\beta_j-\alpha_j)$ dan $u_j=\alpha_j^2+X_j(\beta_j^2-\alpha_j^2)$. Ada $\hat w$ dengan $\sum_j\hat w_j=\sum_jw_j$ tepat, $\alpha\le\hat w\le\beta$, dan untuk semua $2m$ bentuk $\sum_ja_ju_j$ dengan $a_j\in[0,1]$, selisih akarnya terhadap $\sum_ja_j\hat w_j^2$ paling besar $\delta\rho(\sqrt{3\ln(4m)+3}+1)$.

*Bukti.* Selama ada dua nilai $X_i,X_j$ tak bulat, geser keduanya berlawanan arah sehingga $\sum_jw_j$ tetap, sampai salah satunya bulat. Peluang kedua arah dipilih supaya harapannya tetap. Ini pembulatan bergantung baku untuk satu kendala ransel. Hasil kali pasangan yang digeser tidak naik dalam harapan, sehingga $E\prod_{S}X_j\le\prod_{S}E X_j$, juga untuk $1-X_j$. Jadi batas Chernoff atas dan bawah berlaku untuk suku pada $[0,\delta^2\rho^2]$. Dengan rataan $\mu$ dan $s^2=3\delta^2\rho^2(\ln(4m)+1)$, simpangannya paling besar $s\sqrt\mu+s^2$ ke atas dan $s\sqrt\mu$ ke bawah, sehingga akarnya bergeser paling besar $s$. Paling banyak satu $X_j$ tetap tak bulat. Mengganti $u_j$-nya dengan $\hat w_j^2$ mengubah jumlah paling besar $\delta^2\rho^2$. Peluang gagal totalnya kurang dari 1, jadi $\hat w$ yang baik ada. $\square$

**Teorema 12 (batas atas).** Untuk TOPSIS baku pada $W$ dan $m$ sebarang, masalah galat aditif $\varepsilon$ selesai dengan $(n/\varepsilon)^{O(\log m/\varepsilon^2)}$ program konveks, masing-masing berukuran polinomial.

*Bukti.* Ambil $\delta=\varepsilon/\sqrt{\ln(4m)+1}$.
1. *Tebakan.* Tebak $\tau$ pada kisi $\varepsilon$, $\rho$ berupa pangkat 2 dengan $\rho\le\|w^*\|\le2\rho$, dan himpunan $S=\{j:w^*_j>\delta\rho\}$. Karena $\|w^*\|\le2\rho$, berlaku $|S|\le4/\delta^2$. Untuk $j\in S$, tebak sel selebar $\varepsilon\delta\rho$ yang memuat $w_j^*$; ada $O(1/(\varepsilon\delta))$ sel.
2. *Relaksasi.* Cari $(w,u)$ dengan $\sum_jw_j=1$, $w_j$ pada sel atau pada $[l_j,\min(h_j,\delta\rho)]$, $w_j^2\le u_j\le$ tali busur, $\rho^2\le\sum_ju_j\le4\rho^2$, $L_i^\tau(u)\ge0$, dan $L_l^{\tau+\varepsilon}(u)\le0$. Ini konveks, dan $w^*$ layak untuk tebakan yang benar. Jadi bila semua relaksasi tak layak, $i$ pasti tidak pernah terbaik.
3. *Pembulatan.* Titik $(w_j,u_j)$ di bawah tali busur terletak pada tali busur lain yang berpangkal di $l_j$. Terapkan Lema 12a pada koordinat kecil. Untuk $j\in S$, pakai $\hat w_j=w_j$; galat totalnya paling besar $|S|(\varepsilon\delta\rho)^2/4\le\varepsilon^2\rho^2$.
4. *Galat.* Tiap $\sqrt{A_l}$ dan $\sqrt{B_l}$ berubah $O(\varepsilon\rho)$, sedangkan $\sqrt{A_l}+\sqrt{B_l}\ge\sqrt{\sum_ju_j}\ge\rho$. Jadi tiap $C_l$ berubah $O(\varepsilon)$. Sesuaikan skala $\varepsilon$. $\square$

Kelayakan program konveks dihitung sampai toleransi kecil, yang diserap ke dalam $\varepsilon$.

**Proposisi 13 (kapan masalahnya mudah).** Misalkan $h_j-l_j\le\kappa/n$ untuk semua $j$. Bila relaksasi tali busur tanpa tebakan layak pada suatu $\tau$, ada $w\in W$ yang memenuhi semua syarat $C_i\ge\tau$ dan $C_l\le\tau$ sampai galat $\tfrac{\kappa}{2}\sqrt{(m+1)/n}$.
*Bukti.* Menurut Shapley–Folkman pada $\mathbb R^{m+1}$ (jumlah bobot dan $m$ bentuk $L$), ada solusi dengan paling banyak $m+1$ koordinat yang tidak pada kurva $u=w^2$. Ganti $u_j$ dengan $w_j^2$; tiap penggantian mengubah $L$ paling besar $(h_j-l_j)^2/4$. Lalu pakai Lema dasar dengan $\|w\|\ge1/\sqrt n$. $\square$
Maknanya: bila tidak ada kriteria yang bobotnya dapat mendominasi, kesulitan masalah memudar ketika kriterianya banyak. Untuk $n\le10$ batas ini terlalu longgar untuk dipakai langsung.

### C. Algoritma praktis dan uji komputasi

`sertifikat_pasangan.c` memutuskan satu pasangan lewat cabang-dan-batas. Batasnya berasal dari dual dengan dua pengali $(y,\lambda)$. Pengali apa pun memberi batas yang sah, sehingga penolakan suatu cabang dapat diperiksa ulang dalam $O(n)$. Keluarannya salah satu dari dua: bobot saksi dengan $C_k>C_i$ yang diperiksa langsung, atau sertifikat $C_k\le C_i+10^{-3}$ untuk semua bobot.

Data: skor seragam acak, bobot pada $[(1-r)/n,(1+r)/n]$, 1.000 pasangan per baris, dan pasangan diurutkan supaya $i$ unggul pada bobot sama. "MC lolos palsu" berarti 100.000 langkah *hit-and-run* tidak menemukan pelanggaran padahal ada saksi dengan selisih lebih dari $5\times10^{-4}$.

| $n$ | $r$ | dilanggar | bersertifikat | MC lolos palsu | bagian palsu dari yang lolos MC |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.2 | 390 | 610 | 10 | 1.6% |
| 6 | 0.2 | 443 | 557 | 28 | 4.8% |
| 10 | 0.2 | 621 | 379 | 90 | 19.2% |
| 20 | 0.2 | 830 | 170 | 230 | 57.5% |
| 6 | 0.5 | 776 | 224 | 17 | 7.1% |
| 10 | 0.5 | 927 | 73 | 35 | 32.4% |

- Semua pasangan pada $n\in\{3,4,5,6,8,10,20,40\}$ dan $r\in\{0.2,0.5,1\}$ terputuskan. Simpulnya paling banyak 665, dan mediannya paling besar 3.
- Tidak ada pasangan bersertifikat yang dibantah oleh sampel, kecuali satu pada $n=3$, $r=0.5$ dengan ambang $5\times10^{-4}$. Selisihnya di bawah toleransi $10^{-3}$, jadi sesuai dengan arti sertifikat.
- Teorema 10: 119 graf dengan 3 sampai 7 titik (43 ya, 76 tidak). Celah terkecil yang ditemukan pencarian lokal ialah 5.24 kali $1/(80k)$. Pencarian lokal hanya memberi batas atas bagi celah sebenarnya.
- Lema 12a: $m\in\{2,20,200\}$, $n\in\{50,200,800\}$, 30 ulangan. Jumlah bobot tetap sampai $10^{-15}$. Galat $C$ paling besar $0.16\,\delta\sqrt{\ln(2m)+1}$.

Batas uji: datanya acak, bukan data keputusan terbit. Langkah *hit-and-run* saling bergantung, sehingga sampel efektif pada $n$ besar lebih sedikit dari 100.000. Perhitungan memakai float64 tanpa pembulatan terarah. Instance sulit dari Subset Sum belum diuji. Program dinamis Teorema 11 dan skema Teorema 12 belum diimplementasikan.

### D. Penilaian jujur

1. F.1 terjawab dan hasilnya melebihi dugaan semula. Batas berhenti dari sesi 08.32 WIB tidak tercapai, jadi gagasan **dilanjutkan**.
2. Teknik Teorema 12 tidak baru: menebak koordinat besar, lalu membulatkan koordinat kecil. Deligkas dkk. memberi skema kuasipolinomial untuk sistem polinomial pada selubung konveks. Pada bagian yang terbaca, galatnya mutlak terhadap besar koefisien. Di sini $\|w\|^2$ dapat sekecil $1/n$, dan batas kotak serta jumlah satu harus dipenuhi tepat. Karena itu Teorema 12 tidak langsung mengikuti teorema mereka, tetapi penelaah wajar akan menanyakannya.
3. Teorema 11 memakai program dinamis baku. Nilainya terletak pada pemisahan yang tajam terhadap Teorema 10.
4. Proposisi 13 adalah pemakaian langsung Shapley–Folkman, sejalan dengan batas Udell dan Boyd.
5. Kekuatan artikel kini ada pada tiga hal: peta kesulitan yang lengkap sampai tingkat hampiran, batas bawah $1/\varepsilon$ yang berhadapan dengan batas atas $\log m/\varepsilon^2$, dan algoritma bersertifikat yang memperlihatkan kelemahan sampel Monte Carlo.
6. Syarat gerbang 1, 4, dan 5 terpenuhi. Syarat 2, 3, dan 6 menunggu sesi penguji karena hasil inti baru muncul sekarang. Gagasan **belum Matang**.

### E. Masih terbuka

1. Celah pangkat antara $1/\varepsilon$ dan $\log m/\varepsilon^2$.
2. Versi eksak C.3 dan F.2.
3. Status Teorema 7 masih sketsa.

### Langkah berikutnya

1. **Sesi penguji (wajib sesi lain).** Coba gugurkan Teorema 10, 11, 12, dan Lema 12a. Titik rawan: batas Chernoff ke bawah pada Lema 12a, perbaikan jumlah pada Teorema 11, dan apakah Teorema 12 mengikuti hasil program kuadratik dengan sedikit kendala atau hasil Deligkas dkk.
2. Pencarian ulang dengan istilah lain: *additive approximation*, *resource allocation with nonconvex separable constraints*, *quadratic feasibility, few constraints*, *robust ranking*, *weight space*.
3. Uji algoritma pada minimal tiga data keputusan terbit, termasuk data PB-001, dan pada instance Subset Sum. Bandingkan dengan Monte Carlo dan solver global.
4. **Titik keputusan:** bila butir 1 dan 2 lolos, gagasan dapat dinaikkan menjadi Matang. **Jalan mundur:** Teorema 1, 6, 10, dan 11 dengan algoritma bersertifikat untuk dua alternatif.

### Sumber yang dibuka pada sesi ini

Dibaca lewat ringkasan halaman, bukan naskah penuh.

- Deligkas dkk., Approximating the Existential Theory of the Reals: https://arxiv.org/pdf/1810.01393.pdf
- Dependent randomized rounding for clustering and partition systems with knapsack constraints: https://arxiv.org/pdf/1709.06995
- Hladík, Černý, dan Rada (dibuka ulang, suku linear termuat): https://arxiv.org/pdf/1911.10877
- Udell dan Boyd, batas celah dual untuk masalah separabel: https://www-leland.stanford.edu/~boyd/papers/db.pdf
- An Approximate Shapley-Folkman Theorem: https://arxiv.org/pdf/1712.08559
- Stable Bounds on the Duality Gap of Separable Nonconvex Optimization Problems (abstrak): https://pubsonline.informs.org/doi/10.1287/moor.2022.1291
- Hochbaum, A nonlinear Knapsack problem (skema hampiran hanya untuk objektif konkaf): https://hochbaum.ieor.berkeley.edu/html/pub/nonlin-knapsack.pdf
- Catatan kuliah MIT 6.890, batas bawah Independent Set di bawah ETH: https://ocw.mit.edu/courses/6-890-algorithmic-lower-bounds-fun-with-hardness-proofs-fall-2014/9e33e6db99205dce7216547e44fddde7_MIT6_890F14_Lec14.pdf
- A Survey on Approximation in Parameterized Complexity (kaitan W[1] dan skema hampiran efisien): https://arxiv.org/pdf/2006.04411

Dua pencarian dengan istilah TOPSIS, bobot selang, kompleksitas, dan optimasi global tidak memunculkan artikel yang mendahului. Hasil pencarian ini belum diperiksa satu per satu.

### Kode

- `lab/code/L-001/sertifikat_pasangan.c`: algoritma bersertifikat dan pembanding Monte Carlo.
- `lab/code/L-001/celah_banyak_alternatif.py`: Teorema 10 dan Lema 12a.

## Temuan Sesi 2026-12-23 Pukul 14.32 WIB (Penguji)

Sesi ini berperan sebagai penelaah yang berusaha menggugurkan hasil sesi 11.32 WIB. Penyusun hasil itu berasal dari sesi lain.

### A. Telaah bukti

**Teorema 10.** Diperiksa langkah demi langkah dan lolos.
- Butir 1 memakai $x^2+(1-x)^2\le1$, sehingga $A_l+B_l\le\|w\|^2$. Pada konstruksi Teorema 6, $\|w\|^2=k\alpha^2+\sum_jw_j^2\le k\alpha^2+\alpha\sum_jw_j=2k\alpha^2$. Jadi batas $(\sqrt{A_l}+\sqrt{B_l})^2\le4k\alpha^2$ benar.
- Butir 3: $\big|\sum_jp_j-|I|\big|$ tidak melebihi total jarak ke bilangan bulat terdekat. Nilai $p_j=\tfrac12$ masuk ke $I$ dan berjarak $\tfrac12$, jadi tetap tercakup.
- Butir 4: pada $S_{ij}$, kriteria titik lain dan salinan lain bernilai $\tfrac12$. Sumbangannya sama pada $A$ dan $B$, sehingga $A-B=w_i^2+w_j^2-\alpha^2$.
- Jawaban ya juga diperiksa: $C_F=\tfrac12$, $C_{S_{ij}}\le\tfrac12$ karena paling banyak satu ujung sisi terpilih, dan $C_{D_j}\le\tfrac12$ karena $A-B\le\alpha^2-k\alpha^2\le0$.
- Akibat W[1] dan ETH sah karena $1/\varepsilon=80k$ dan ukuran instance polinomial dalam ukuran graf.

**Lema dasar.** Butir 2 dan 3 benar. Batas $\sqrt{A_l}+\sqrt{B_l}\ge\|w\|$ adalah ketaksamaan segitiga pada vektor $(w_jx_j)$ dan $(w_j(1-x_j))$. Versi berbobot $u$, yaitu $\sqrt{a\cdot u}+\sqrt{b\cdot u}\ge\sqrt{\sum_ju_j}$, mengikuti ketaksamaan Minkowski dan dipakai pada Teorema 12.

**Teorema 11.** Lolos. Titik rawan yang disebut sesi 11.32 WIB, yaitu perbaikan jumlah, aman: menggeser vektor ke $W$ sejauh $e$ dalam norma satu mengubah tiap $w_j^2$ paling besar $2|\Delta w_j|$, jadi setiap $L$ berubah $O(e)$. Kelengkapan juga diperiksa: bila $i$ terbaik di $w^*$, ambil $\tau$ kisi tepat di bawah $C_i(w^*)$; titik kisi terdekat memenuhi semua syarat sampai galat $2n\eta+n\theta$, sehingga ambang penerimaan $e$ harus memuat suku ini. Galat akhirnya $C_l-C_i\le\varepsilon+O(\sqrt{en})=\varepsilon+O(\sqrt c\,\varepsilon)$.

**Lema 12a.** Lolos, termasuk batas Chernoff ke bawah yang ditandai rawan.
1. Pada satu langkah, pasangan bergerak searah $(1/c_i,-1/c_j)$ dengan $c=\beta-\alpha$ dan simpangan acak $t$ berharapan nol. Maka $E[X_i'X_j']=X_iX_j-E[t^2]/(c_ic_j)\le X_iX_j$, dan hal yang sama berlaku untuk $(1-X_i')(1-X_j')$. Jadi sifat silinder negatif berlaku untuk $X$ dan untuk $1-X$.
2. Ekor atas: $e^{\lambda a X}=1+(e^{\lambda a}-1)X$ dengan koefisien positif untuk $\lambda>0$, sehingga $E\prod\le\prod E$ memakai silinder pada $X$. Ekor bawah: $e^{\lambda aX}=e^{\lambda a}+(1-e^{\lambda a})(1-X)$ dengan koefisien positif untuk $\lambda<0$, memakai silinder pada $1-X$.
3. Dengan $M=\delta^2\rho^2$, $L=\ln(4m)+1$, $s^2=3ML$, dan $t=s\sqrt\mu+s^2$, berlaku $t^2/(2M(\mu+t/3))\ge L$. Ekor bawah dengan $t=s\sqrt\mu$ memberi eksponen $3L/2$. Peluang gagal total paling besar $4m\cdot e^{-L}<1$.
4. $\sqrt{\mu+s\sqrt\mu+s^2}\le\sqrt\mu+s$, dan $\sqrt{\mu-s\sqrt\mu}\ge\sqrt\mu-s$ (bila $s>\sqrt\mu$, ruas kanan negatif).

**Teorema 12.** Lolos.
- Langkah 3: untuk $(w_j,u_j)$ dengan $w_j^2\le u_j\le$ tali busur pada $[l_j,c_j]$, $c_j=\min(h_j,\delta\rho)$, tali busur dari $l_j$ ke $\beta_j=(u_j-l_j^2)/(w_j-l_j)-l_j$ melewati titik itu, dan $w_j\le\beta_j\le c_j$. Jadi Lema 12a berlaku dengan $\alpha_j=l_j$. Kriteria dengan $l_j>\delta\rho$ pasti berada di $S$.
- Hasil pembulatan memenuhi $\sum_j\hat w_j=1$ dan batas kotak dengan tepat, jadi $\hat w\in W$.
- Banyak tebakan: $O(1/\varepsilon)$ untuk $\tau$, $O(\log n)$ untuk $\rho$ karena $\|w\|\in[1/\sqrt n,1]$, $n^{4/\delta^2}$ untuk $S$, dan $(1/(\varepsilon\delta))^{4/\delta^2}$ untuk sel. Hasilnya $(n/\varepsilon)^{O(\log m/\varepsilon^2)}$.

**Algoritma bersertifikat.** Batas dual pada `sertifikat_pasangan.c` diperiksa. Untuk tiap $j$, maksimum $c_jw_j^2-\lambda w_j$ pada $[l_j,h_j]$ dihitung dengan benar pada ketiga kasus tanda $c_j$. Jadi $D(\lambda)$ ialah batas atas Lagrange yang sah untuk $\max_W c\cdot u$ dengan $\lambda$ apa pun, dan penolakan simpul saat batasnya negatif sah. Pengetatan kotak $l_j\ge1-\sum_{r\ne j}h_r$ juga sah. Satu-satunya celah ialah aritmetika float64 tanpa pembulatan terarah, dengan toleransi $10^{-13}$.

### B. Pencarian ulang

Pencarian memakai istilah *necessary and possible preference*, *robust ordinal regression*, SMAA-TOPSIS, *potentially optimal*, *weight stability region*, dan skema hampiran untuk kendala kuadratik. Tidak ditemukan artikel yang mendahului perbandingan dua alternatif TOPSIS untuk semua bobot dengan jaminan eksak atau kompleksitasnya. Regresi ordinal kokoh menghitung relasi perlu dan mungkin dengan program linear, tetapi hanya untuk fungsi nilai aditif. SMAA-TOPSIS memakai simulasi. Syarat gerbang 2 dinilai terpenuhi.

**Temuan penting: Bernasconi dkk. (2026).** Kerangka mereka memberi penutup-$\varepsilon$ serentak untuk banyak polinomial pada politop dalam waktu $n^{O(\log(n|F|)/\varepsilon^2)}$, dengan $\log|F|$ pada pangkat seperti Teorema 12. Penerapan langsung pada $A_l,B_l$ tidak cukup:
1. Galat mereka aditif pada skala jangkauan polinomial di bola $\ell_1$, yaitu skala 1.
2. Pada TOPSIS, galat $e$ pada $A_l$ menjadi galat $\sqrt e/\|w\|$ pada $C_l$ (Lema dasar). Karena $\|w\|^2$ dapat sekecil $1/n$, misalnya bila semua bobot terkunci di sekitar $1/n$, diperlukan $e\approx\varepsilon^2/n$, sehingga pangkatnya menjadi $n\log(nm)/\varepsilon^4$.
3. Menskalakan polinomial dengan $1/\rho^2$ memperbesar jangkauannya di bola $\ell_1$ menjadi $1/\rho^2$, jadi masalahnya tetap.

Teorema 12 mengatasi skala ini dengan menebak $\rho$ dan koordinat besar. Jadi Teorema 12 **tidak langsung mengikuti** kerangka itu, tetapi tekniknya dekat. Naskah wajib merujuk Bernasconi dkk. dan Deligkas dkk., lalu menyatakan sumbangan Teorema 12 sebagai pembulatan yang peka skala, bukan teknik baru.

### C. Uji komputasi baru

**Algoritma bersertifikat pada instance Teorema 1.** Kode `sertifikat_subsetsum.c` membangun instance dari Subset Sum acak dengan Lema celah. Instance tidak dibuat dari bilangan genap dengan target ganjil. Setiap baris memuat 10 instance ya dan 10 instance tidak, dengan batas $2\times10^6$ simpul dan 200 detik per baris.

| $\varepsilon$ | $n$, bit | ya: dilanggar / bersertifikat | tidak: median simpul | tidak: simpul maks |
| --- | --- | --- | --- | --- |
| $10^{-3}$ | 8, 3 | 2 / 8 | 23 | 23 |
| $10^{-4}$ | 8, 3 | 10 / 0 | 452 | 567 |
| $10^{-5}$ | 12, 4 | 10 / 0 | 5.502 | 6.677 |
| $10^{-5}$ | 16, 5 | 10 / 0 | 27.438 | 66.331 |
| $10^{-6}$ | 12, 4 | 10 / 0 | 5.660 | 6.677 |
| $10^{-6}$ | 16, 5 | 10 / 0 | 71.419 | 89.815 |
| $10^{-6}$ | 20, 6 | tidak selesai dalam 200 detik | | |

Tafsiran:
- Instance ya diputuskan cepat lewat bobot saksi, paling banyak 413 simpul.
- Bila $\varepsilon$ di atas margin teoretis (sekitar $\mu/(16T^2)$), instance ya dijawab dengan sertifikat. Ini sesuai dengan arti sertifikat dan dengan Teorema 11.
- Bila $\varepsilon$ di bawah celah, banyak simpul pada instance tidak tumbuh kira-kira sepuluh kali untuk setiap tambahan empat bilangan. Ini sesuai dengan Teorema 1 dan menunjukkan bahwa sertifikat eksak memang mahal pada instance buatan.
- Pada data acak (sesi 11.32 WIB) simpulnya paling banyak 665. Jadi kesulitan hanya muncul pada margin yang sangat kecil.

Berkas `sertifikat_pasangan.c` kini menerima `-DEPS` dan `-DNODEMAX` saat kompilasi; perilaku bawaannya tidak berubah.

**Data terbit.** PB-001 memakai data efisiensi energi UCI dengan 768 bangunan dan tiga kriteria. Matriks keputusan per skenario tidak dimuat pada naskah, dan situs UCI tidak dapat dijangkau dari lingkungan kerja. Uji pada data terbit belum dilakukan.

### D. Keberatan penguji yang tersisa

1. **Kedalaman tiap hasil sedang.** Teorema 1 dan 6 adalah reduksi pendek. Teorema 10 menguatkan celah reduksi Teorema 6. Teorema 11 memakai program dinamis baku. Teorema 12 dekat dengan kerangka Bernasconi dkk. Nilai artikel terletak pada peta lengkapnya, bukan pada satu teorema.
2. **Celah pangkat.** Batas bawah $N^{o(1/\varepsilon)}$ berhadapan dengan batas atas $N^{O(\log m/\varepsilon^2)}$. Celah ini wajar dibiarkan terbuka, tetapi penelaah mungkin meminta salah satunya ditajamkan.
3. **Teorema 7** masih sketsa. Usul: keluarkan dari naskah, atau nyatakan sebagai catatan, karena peta kompleksitas tidak bergantung padanya.
4. **Arti terapan** bertumpu pada perbandingan dengan Monte Carlo. Uji pada data terbit tetap diperlukan sebelum naskah, walaupun tidak menjadi syarat gerbang.
5. **Teorema 5 dan 8** mengikuti Hladík dkk. dan harus ditulis sebagai akibat.

### E. Penilaian gerbang

| Syarat | Penilaian |
| --- | --- |
| 1. Minimal tiga sesi, termasuk penguji | terpenuhi: tujuh sesi, dua di antaranya penguji |
| 2. Celah bertahan setelah pencarian ulang | terpenuhi (bagian B) |
| 3. Dugaan utama belum terpatahkan dan tidak langsung mengikuti teorema terbit | terpenuhi untuk Teorema 1, 6, 10, 11, dan 12, dengan catatan kedekatan teknik Teorema 12 |
| 4. Kontribusi minimum | terpenuhi: Teorema 1, 6, 10, 11 dan algoritma bersertifikat untuk dua alternatif |
| 5. Langkah pertama jelas | terpenuhi: uji pada data terbit, lalu susun naskah |
| 6. Layak menjadi artikel | wajar terpenuhi untuk jurnal riset operasi atau optimasi, dengan bingkai "peta kompleksitas dan hampiran" |

**Keputusan:** tahap dinaikkan menjadi **Matang**. Sesi kurasi tetap wajib memeriksa ulang keenam syarat dan boleh menahannya. Bila ditampilkan, uraian harus memuat rujukan Hladík dkk., Bernasconi dkk., dan Deligkas dkk., serta menyebut Teorema 5, 8, dan 12 secara jujur seperti pada bagian D.

### F. Rencana naskah (untuk kurasi)

1. Rumusan dan peta kompleksitas dua alternatif (Teorema 1, Lema celah, Teorema 5 dan 8 sebagai akibat Hladík dkk.). **Titik keputusan:** bila penelaah menganggap Teorema 1 terlalu ringan, gabungkan dengan Teorema 6 dan 10.
2. Banyak alternatif: Teorema 6 dan 10.
3. Hampiran: Teorema 11 dan 12, ditambah Proposisi 9 dan 13.
4. Algoritma bersertifikat dan perbandingannya dengan Monte Carlo pada data acak, instance Subset Sum, dan minimal tiga data terbit.
5. Penerapan pada skor Fuzzy TOPSIS seperti PB-001.
6. **Jalan mundur:** catatan pendek tentang Teorema 1, 6, dan 10 dengan algoritma bersertifikat dua alternatif.

### Sumber yang dibuka pada sesi ini

- Bernasconi dkk. (2026): https://arxiv.org/pdf/2607.25693 (dua kali, lewat ringkasan halaman)
- Kadziński dkk. (2014): https://link.springer.com/doi/10.1007/s00291-014-0361-z
- Okul dkk. (2014), abstrak: https://ideas.repec.org/a/wsi/ijitdm/v13y2014i05ns0219622014500175.html
- Xu dkk. (2025): https://www.aimspress.com/aimspress-data/math/2025/3/PDF/math-10-03-248.pdf
- Hu dkk., A new fuzzy multi-attribute group decision-making method based on TOPSIS and optimization models: https://arxiv.org/html/2311.15933v1 (bobot dicari lewat model maks-min; optimalitas global tidak dibahas)
- Di Caprio dan Santos-Arteaga (2023): https://docta.ucm.es/bitstreams/019cf981-99f9-485f-bd34-7f74c8e96836/download
- Naskah PB-001 (dibuka ulang untuk data): https://ejurnal.undana.ac.id/index.php/JD/article/download/30625/10771/

### Kode

- `lab/code/L-001/sertifikat_subsetsum.c`: algoritma bersertifikat pada instance Teorema 1.

## Temuan Sesi 2026-12-23 Pukul 17.32 WIB (Kurasi)

### A. Pencarian ulang

Istilah yang belum dipakai sebelumnya: *possible/necessary winner uncertain weights*, *certified rank robustness*, *quadratic fractional box*, *separable quadratic knapsack*, dan *TOPSIS NP-hard*. Tidak ditemukan artikel yang mendahului. Yang perlu dicatat:

- **Hezam (2026), Informatica.** Judulnya memuat *certified rank robustness*, tetapi sertifikatnya untuk gangguan data pada agregasi aditif. Artikel itu menyatakan TOPSIS dan VIKOR memerlukan telaah tersendiri. Ini menguatkan celah, dan wajib dirujuk.
- **Baumeister dkk. (2012).** Pemenang yang mungkin dengan bobot pemilih tidak pasti, termasuk kisaran bobot dan batas total bobot. Ini analog terdekat dari sisi kompleksitas, dan wajib dirujuk.
- **Locatelli, Piccialli, dan Sudoso (2026).** Solver global untuk rasio kuadratik pada kotak. Dapat menjadi pembanding komputasi. Syarat jumlah satu tidak termuat.
- **Bernasconi dkk. (2026)** juga menyebut jarak antara $1/\varepsilon^2$ pada batas atas dan $1/\varepsilon$ pada batas bawah sebagai masalah terbuka. Celah pangkat pada L-001 sejenis. Batas bawah kuasipolinomial Braverman dkk. yang dikutip di sana patut dicoba untuk menambah faktor $\log$ pada Teorema 10. **Masih gagasan, belum diperiksa.**

### B. Pembanding solver lokal (hanya teruji secara komputasi)

Keberatan yang belum dijawab: apakah Monte Carlo pembanding yang terlalu lemah? Jawabannya **ya** untuk dua alternatif. SLSQP dimulai dari titik tengah. Kegagalan berarti ada saksi, tetapi SLSQP tidak mencapai selisih $5\times10^{-4}$.

Batas seragam $(1\pm r)/n$, 400 pasangan per baris (`pembanding_lokal.py`):

| $n$ | $r$ | langgar | bersertifikat | dilewatkan MC | dilewatkan SLSQP |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.2 | 121 | 279 | 2 | 0 |
| 6 | 0.2 | 207 | 193 | 9 | 0 |
| 10 | 0.2 | 244 | 156 | 36 | 0 |
| 20 | 0.2 | 315 | 85 | 87 | 0 |
| 6 | 0.5 | 317 | 83 | 3 | 0 |
| 10 | 0.5 | 371 | 29 | 28 | 0 |
| 20 | 0.5 | 397 | 3 | 17 | 0 |
| 6 | 1.0 | 363 | 37 | 3 | 0 |
| 10 | 1.0 | 392 | 8 | 4 | 0 |

Batas beragam, 1.000 pasangan per baris (`pembanding_lokal_beragam.py`):

| $n$ | lebar maks | langgar | bersertifikat | dilewatkan MC | SLSQP, 1 awal | SLSQP, 10 awal |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 1 | 314 | 686 | 3 | 0 | 0 |
| 6 | 1 | 403 | 597 | 11 | 0 | 0 |
| 10 | 1 | 591 | 409 | 33 | 0 | 0 |
| 4 | 3 | 539 | 461 | 2 | 1 | 1 |
| 6 | 3 | 719 | 281 | 10 | 1 | 0 |
| 10 | 3 | 861 | 139 | 27 | 1 | 0 |
| 20 | 3 | 970 | 30 | 25 | 0 | 0 |

Tidak ada sertifikat yang dibantah SLSQP dengan selisih di atas $10^{-3}$.

**Akibat bagi naskah.** Klaim "algoritma bersertifikat memperlihatkan kelemahan Monte Carlo" harus diperlunak. Untuk menemukan pembalikan pada dua alternatif, satu kali SLSQP hampir selalu cukup. Nilai algoritma ini ialah bukti bahwa pembalikan tidak ada.

**Banyak alternatif** (`contoh_sulit_lokal.py`). Pada instance Teorema 6 dari graf acak yang memiliki himpunan bebas berukuran $k$, 40 graf per baris, SLSQP mencari bobot yang membuat $A$ terbaik:

| titik, $k$ | gagal, 1 awal | gagal, 10 awal |
| --- | --- | --- |
| 8, 3 | 36 | 15 |
| 12, 4 | 40 | 36 |
| 16, 5 | 40 | 39 |

Jadi kesulitan untuk banyak alternatif terlihat pada instance buatan yang kecil. Data keputusan nyata belum diuji untuk pertanyaan ini.

### C. Uji pertama pada data terbit

Data: Tabel 1 Gaona, Guisasola, dan Baeza (2025), 4 alternatif dan 10 kriteria, bobot pada $[(1-r)/10,(1+r)/10]$ dengan $r\in\{0.1,0.2,0.3,0.5,0.7,0.9,1\}$, normalisasi min-maks dan vektor (`data_terbit.py`). Angka disalin dari halaman artikel lewat ringkasan dan perlu dicocokkan dengan PDF.

- Dari 84 soal pasangan: 37 pembalikan dan 47 sertifikat ($\varepsilon=10^{-3}$), paling banyak 19 simpul.
- Monte Carlo 100.000 langkah melewatkan 5 dari 37 pembalikan. SLSQP menemukan semuanya.
- A2/O-D di atas BARD bersertifikat untuk semua $r$. A2/O-S di atas UCT sudah dapat dibalik pada $r=0.1$.
- Urutan A2/O-D di atas A2/O-S bertahan sampai $r=0.5$ pada min-maks dan $r=0.7$ pada normalisasi vektor.

Normalisasi vektor setara dengan mengalikan kriteria $j$ dengan $s_j=(\max_i x_{ij}-\min_i x_{ij})/\|x_{\cdot j}\|$. Kompilasi dengan `-DSKALA`; keluaran bawaan `sertifikat_pasangan.c` tetap sama.

### D. Telaah ulang bukti

Teorema 1, Lema celah, Teorema 6, 10, 11, 12, dan Lema dasar dibaca ulang. Tidak ditemukan kesalahan. Bukti ini belum diperiksa oleh pemilik.

### E. Keputusan gerbang

| Syarat | Keputusan |
| --- | --- |
| 1. Tiga sesi, termasuk penguji | terpenuhi |
| 2. Celah bertahan | terpenuhi, diperkuat oleh Hezam (2026) |
| 3. Belum terpatahkan dan tidak langsung mengikuti teorema terbit | terpenuhi untuk Teorema 1, 6, 10, dan 11; Teorema 12 ditulis dengan catatan kedekatannya |
| 4. Kontribusi minimum | terpenuhi |
| 5. Langkah pertama jelas | terpenuhi |
| 6. Layak menjadi artikel | terpenuhi dengan bingkai peta kompleksitas; klaim terapan diperlunak sesuai bagian B |

**Tampil sebagai PB-001-A01.** Teorema 7 tidak dicantumkan karena masih sketsa.

### Sumber yang dibuka pada sesi ini

Dibaca lewat ringkasan halaman.

- Hezam (2026): https://informatica.vu.lt/journal/INFORMATICA/article/1433/file/pdf
- Baumeister dkk. (2012): https://comsoc-community.org/archive/comsoc-2012/proceedings/paper_12.pdf
- Locatelli, Piccialli, dan Sudoso (2026): https://arxiv.org/html/2610.04755
- Shachnai, Shavitt, dan Wiese (2025), pemungutan suara spasial dengan posisi pemilih tidak pasti: https://www.arxiv.org/pdf/2505.12451
- Baumeister dan Rothe (2011), dikotomi Possible Winner; tidak menyangkut bobot: https://arxiv.org/abs/1108.4436
- Dibuka ulang: López-García dkk. (2023), Hladík dkk., Bernasconi dkk., Corrente dan Tasiou (2023), Gaona dkk. (2025), dan artikel kursus pelatihan (2024).

## Belum Terbuka

- Naskah lengkap Liern dan Pérez-Gladish (2022), karena halaman yang terbuka hanya memuat abstrak.
- Bouslah dkk. (2023) di International Transactions in Operational Research, karena situsnya menolak akses.
- Naskah lengkap Salo dan Punkka perlu dibaca ulang.
- Naskah lengkap Tarim dkk. (2026) dan O'Shea dkk. (2026). Halaman ringkasan Tarim dkk. tidak dapat dibuka pada sesi 05.32 WIB.
- Sensitivity analysis on PROMETHEE and TOPSIS weights (2014), karena situsnya menolak akses.

## Langkah Berikutnya

Gagasan ini sudah tampil sebagai PB-001-A01. Pekerjaan yang masih berguna:

1. Cocokkan Tabel 1 Gaona dkk. dengan PDF, lalu tambah minimal dua data terbit lagi. Data UCI untuk PB-001 perlu disediakan pemilik.
2. Uji pertanyaan "dapat menjadi yang terbaik" untuk banyak alternatif pada data nyata.
3. Coba tajamkan Teorema 10 dengan batas bawah Braverman dkk., paling lama satu sesi.
4. Baca naskah lengkap Tarim dkk. (2026) serta Liern dan Pérez-Gladish (2022).
