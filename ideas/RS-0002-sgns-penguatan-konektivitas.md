# Structure-Guided Neighborhood Search untuk Penguatan Konektivitas Max-Product

| Metadata | Nilai |
| --- | --- |
| ID | RS-0002 |
| Label | S3 |
| Bidang | graf, fuzzy, optimasi |
| Status | active |

## Sekilas

- **Masalah:** Mencari sisi yang perlu diperkuat ketika kombinasinya terlalu banyak.
- **Target:** Metode pencarian yang memanfaatkan struktur graf dan evaluasi yang adil.
- **Pembeda:** Informasi struktur dipakai untuk menuntun pencarian, bukan sekadar menyusun peringkat sisi.

## Masalah Penelitian

Suatu jaringan dimodelkan sebagai graf fuzzy. Setiap sisi memiliki derajat keanggotaan yang menyatakan kekuatan hubungannya. Kekuatan suatu lintasan adalah hasil kali derajat keanggotaan sisi-sisinya, dan konektivitas dua titik ditentukan oleh lintasan terkuat di antara keduanya.

Sejumlah sisi dapat diperkuat, tetapi banyaknya sisi dan total penguatannya dibatasi. Ketika batas banyaknya sisi membesar, pemeriksaan semua kombinasi tidak lagi praktis. Structure-Guided Neighborhood Search (SGNS) memakai informasi struktur graf untuk mengarahkan pencarian.

## Celah Riset

Pada artikel yang diperiksa, masalah yang berkaitan diselesaikan dengan model keputusan atau metode yang berbeda. Kebaruan metode masih diperiksa dan belum diklaim.

## Artikel Terdekat

- [Koca dan Paç (2025), Exploring the Discrete and Continuous Edge Improvement Problems](https://doi.org/10.1016/j.ejor.2024.12.051): membahas perbaikan sisi untuk memperkecil waktu tempuh yang dijumlahkan sepanjang lintasan, bukan kekuatan lintasan berupa hasil kali.
- [Hamonic dkk. (2023)](https://doi.org/10.1002/net.22131): mengoptimalkan indeks konektivitas yang berkaitan, dengan pilihan perbaikan diskret yang besarnya sudah ditentukan.

## Kontribusi yang Ditargetkan

- **Utama:** bukti yang adil tentang kapan panduan struktur memperbaiki pencarian.
- **Minimum:** penjelasan kasus ketika panduan struktur tidak membantu.

## Bukti Awal

Penelitian sedang berjalan. Hasil teoretis dan komputasi belum ditampilkan karena naskahnya belum terbit.

## Rencana Pembuktian dan Komputasi

1. Merumuskan pencarian berbasis struktur.
2. Membandingkannya dengan metode lain pada anggaran evaluasi yang sama.
3. Mengulang eksperimen secara independen, termasuk melaporkan hasil negatif.

## Relevansi Penerapan

Penerapannya sama dengan masalah penguatan jaringan pada umumnya, terutama untuk jaringan yang terlalu besar bagi metode eksak.

## Risiko dan Jalan Mundur

- Keunggulan metode dapat bergantung pada jenis graf. Dalam hal itu, hasil diarahkan pada penjelasan syarat keberhasilannya.

## Calon Jurnal

Belum ditetapkan.

## Pertanyaan Terbuka

- Ciri graf apa yang membuat panduan struktur bermanfaat?

## Riwayat Revisi

- 2026-12-22: Dicatat dalam versi ringkas.
