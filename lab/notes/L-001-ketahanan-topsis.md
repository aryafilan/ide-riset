# L-001: Ketahanan Peringkat TOPSIS terhadap Semua Bobot yang Diizinkan

- **Asal:** PB-001
- **Bidang:** optimasi, fuzzy
- **Sesi:** 2026-12-22 pukul 20.32 WIB, 2026-12-22 pukul 23.32 WIB, 2026-12-23 pukul 02.32 WIB (penguji), 2026-12-23 pukul 05.32 WIB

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

Konstruksi itu memakai titik ideal yang tetap. Bila titik ideal diambil dari data, nilai $w_0$ perlu diperkecil dan alternatif pembentuk titik ideal perlu ditambahkan. Penyesuaian ini belum ditulis lengkap.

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

## Belum Terbuka

- Naskah lengkap Liern dan Pérez-Gladish (2022), karena halaman yang terbuka hanya memuat abstrak.
- Bouslah dkk. (2023) di International Transactions in Operational Research, karena situsnya menolak akses.
- Naskah lengkap Salo dan Punkka perlu dibaca ulang.
- Naskah lengkap Tarim dkk. (2026) dan O'Shea dkk. (2026). Halaman ringkasan Tarim dkk. tidak dapat dibuka pada sesi 05.32 WIB.
- Sensitivity analysis on PROMETHEE and TOPSIS weights (2014), karena situsnya menolak akses.

## Langkah Berikutnya

Gagasan ini belum gugur dan tetap ditahan pada tahap Penguji. Periksa ulang kedua sketsa bukti, lengkapi konstruksi dengan titik ideal dari data, lalu baca naskah lengkap Tarim dkk. (2026) serta Liern dan Pérez-Gladish (2022), lalu jawab pertanyaan 6.
