# Penguatan Eksak Dua Sisi untuk Konektivitas Max-Product pada Graf Fuzzy

| Metadata | Nilai |
| --- | --- |
| ID | RS-0001 |
| Label | S3 |
| Bidang | graf, fuzzy, optimasi |
| Status | active |

## Sekilas

- **Masalah:** Memilih paling banyak dua sisi dan besar penguatannya dengan anggaran terbatas.
- **Target:** Algoritma eksak dengan jaminan optimal.
- **Pembeda:** Konektivitas diukur dari hasil kali sepanjang lintasan, dan penguatannya dapat diatur secara kontinu.

## Masalah Penelitian

Suatu jaringan dimodelkan sebagai graf fuzzy. Setiap sisi memiliki derajat keanggotaan yang menyatakan kekuatan hubungannya. Kekuatan suatu lintasan adalah hasil kali derajat keanggotaan sisi-sisinya, dan konektivitas dua titik ditentukan oleh lintasan terkuat di antara keduanya.

Sejumlah sisi dapat diperkuat, tetapi banyaknya sisi dan total penguatannya dibatasi. Penelitian ini membatasi perhatian pada paling banyak dua sisi, lalu menanyakan pilihan sisi dan pembagian anggaran yang terbukti optimal.

## Celah Riset

Pada artikel yang diperiksa, masalah perbaikan jaringan yang serupa memakai ukuran lintasan atau bentuk keputusan yang berbeda. Cek kebaruan masih berlangsung.

## Artikel Terdekat

- [Koca dan Paç (2025), Exploring the Discrete and Continuous Edge Improvement Problems](https://doi.org/10.1016/j.ejor.2024.12.051): membahas perbaikan sisi untuk memperkecil waktu tempuh yang dijumlahkan sepanjang lintasan, bukan kekuatan lintasan berupa hasil kali.
- [Hamonic dkk. (2023)](https://doi.org/10.1002/net.22131): mengoptimalkan indeks konektivitas yang berkaitan, dengan pilihan perbaikan diskret yang besarnya sudah ditentukan.

## Kontribusi yang Ditargetkan

- **Utama:** algoritma eksak dan bukti kebenarannya untuk paling banyak dua sisi.
- **Minimum:** karakterisasi solusi optimal pada kelas graf tertentu.

## Bukti Awal

Penelitian sedang berjalan. Hasil teoretis dan komputasi belum ditampilkan karena naskahnya belum terbit.

## Rencana Pembuktian dan Komputasi

1. Mempelajari struktur solusi optimal.
2. Menyusun algoritma eksak dan membuktikan kebenarannya.
3. Memeriksa hasil dengan implementasi pembanding yang independen.

## Relevansi Penerapan

Model ini sesuai untuk jaringan yang kekuatannya melemah di setiap ruas, misalnya keandalan komunikasi atau keterhubungan habitat. Anggaran terbatas membuat pemilihan ruas menjadi penting.

## Risiko dan Jalan Mundur

- Literatur optimasi jaringan sangat luas, sehingga sebagian hasil mungkin sudah dikenal dengan istilah lain. Pembanding terdekat perlu terus diperbarui.

## Calon Jurnal

Belum ditetapkan.

## Pertanyaan Terbuka

- Bagaimana masalahnya berubah bila sisi yang boleh diperkuat lebih dari dua?

## Riwayat Revisi

- 2026-12-22: Dicatat dalam versi ringkas.
