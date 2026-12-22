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

## Belum Terbuka

- Naskah lengkap Liern dan Pérez-Gladish (2022), karena halaman yang terbuka hanya memuat abstrak.
- Bouslah dkk. (2023) di International Transactions in Operational Research, karena situsnya menolak akses.
- Naskah lengkap Salo dan Punkka perlu dibaca ulang.
- Naskah lengkap Tarim dkk. (2026) dan O'Shea dkk. (2026). Halaman ringkasan Tarim dkk. tidak dapat dibuka pada sesi 05.32 WIB.
- Sensitivity analysis on PROMETHEE and TOPSIS weights (2014), karena situsnya menolak akses.

## Langkah Berikutnya

Gagasan ini belum gugur dan tetap ditahan pada tahap Penguji. Versi lengkap sesi 05.32 WIB ada pada pemilik dan perlu ditelaah oleh sesi lain. Baca naskah lengkap Tarim dkk. (2026) serta Liern dan Pérez-Gladish (2022), lalu jawab pertanyaan 6.
