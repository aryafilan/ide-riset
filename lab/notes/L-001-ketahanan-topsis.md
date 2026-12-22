# L-001: Ketahanan Peringkat TOPSIS terhadap Semua Bobot yang Diizinkan

- **Asal:** PB-001
- **Bidang:** optimasi, fuzzy
- **Sesi:** 2026-12-22

## Masalah

Bobot kriteria pada TOPSIS dan Fuzzy TOPSIS jarang diketahui dengan pasti. Yang tersedia biasanya hanya kisaran bobot. Masalahnya ialah memutuskan apakah suatu urutan alternatif berlaku untuk semua bobot dalam kisaran itu, dan apakah suatu alternatif dapat menjadi yang terbaik untuk sedikitnya satu bobot.

## Literatur yang Dibuka

- [Shih, Shyur, dan Hu (2026), Managing critical rank reversals in TOPSIS](https://ord.pwr.edu.pl/assets/papers_archive/ord2026vol36no3_1.pdf): kisaran tiap bobot dicari dengan program nonlinier pada contoh numerik.
- [An integrated TOPSIS framework with Full-Range Weight Sensitivity Analysis](https://www.sciencedirect.com/science/article/pii/S2772662225000980): bobot diperiksa pada kisi diskret.
- [Towards Explainable TOPSIS (2023)](https://arxiv.org/pdf/2306.07706): pengaruh bobot divisualkan untuk beberapa vektor bobot tertentu.
- [Shyur dan Shih (2024), Resolving Rank Reversal in TOPSIS](https://informatica.vu.lt/journal/INFORMATICA/article/1356/text): pembalikan peringkat akibat alternatif baru, dengan bobot tetap sama.
- [Fuzzy TOPSIS method based on alpha level sets](https://www.academia.edu/62209742/Fuzzy_TOPSIS_method_based_on_alpha_level_sets_with_an_application_to_bridge_risk_assessment): selang kedekatan dihitung untuk tiap alternatif secara terpisah.
- [Salo dan Punkka, Ranking Intervals and Dominance Relations for Ratio-Based Efficiency Analysis](https://sal.aalto.fi/publications/pdf-files/tpun13_public.pdf): dominasi untuk semua bobot pada rasio efisiensi, dengan bobot masukan dan keluaran yang terpisah.

Sebagian halaman di atas hanya terbaca sebagian, sehingga perlu dibaca ulang secara penuh.

## Celah

Pada artikel yang diperiksa, perbandingan dua alternatif di bawah bobot yang sama untuk seluruh kisaran bobot belum dibahas dengan jaminan eksak.

## Pertanyaan

1. Seberapa sulit masalah ini secara komputasi, dan apa pengaruh bentuk himpunan bobot?
2. Apakah jawabannya berbeda untuk dua alternatif dan untuk banyak alternatif?
3. Bagaimana pengaruh jarak fuzzy dibandingkan dengan jarak Euclid biasa?

## Langkah Berikutnya

Cari ulang dengan istilah lain, terutama pada literatur bobot tidak lengkap dan optimasi pecahan. Lanjutkan pengujian menurut catatan lengkap pemilik.
