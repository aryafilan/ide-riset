# Alur Eksplorasi dan Kurasi

Ada dua kegiatan yang dipisahkan. **Eksplorasi** mematangkan gagasan di catatan kerja. **Kurasi** memindahkan gagasan yang matang ke situs. Tidak ada target jumlah. Sesi tanpa hasil adalah hasil yang sah.

## Tempat Catatan

- Catatan kerja berada di `lab/` pada repo ini: `BOARD.md` (papan status), `notes/L-001-slug.md` (satu berkas per gagasan), `LOG.md` (catatan sesi), dan `code/L-001/` (kode uji).
- Catatan ditulis lengkap, termasuk dugaan, rumus, bukti, hasil uji, dan kegagalan.

## Tahap Gagasan

| Tahap | Syarat untuk lanjut |
| --- | --- |
| Benih | Masalah dapat dinyatakan dengan tepat dan bukan pengulangan |
| Literatur | Minimal empat artikel terdekat dibuka; celah ditarik dari tinjauan |
| Dugaan | Pernyataan persis dengan asumsi dan kuantor yang jelas |
| Uji | Kasus kecil diperiksa dan contoh penyangkal dicari secara aktif |
| Rencana | Tahap penyelesaian, titik keputusan, dan jalan mundur tersusun |
| Penguji | Sesi **lain** berperan sebagai penelaah yang mencoba menggugurkan gagasan |
| Matang | Semua syarat gerbang terpenuhi |
| Gugur | Alasan ditulis supaya tidak diulang |

Setiap sesi memilih satu gagasan, paling banyak dua, dan memajukannya setahap demi setahap. Mendalami gagasan yang ada didahulukan daripada menambah benih. Papan memuat paling banyak enam gagasan aktif.

## Arah Minat

Bagian ini mengungguli urutan sumber gagasan di bawah.

**Dikejar:**

1. Optimasi, terutama optimasi pada graf dan optimasi kombinatorial.
2. Algoritma optimasi baru.
3. Fuzzy, misalnya pengambilan keputusan, kestabilan peringkat, dan optimasi fuzzy.
4. Graf fuzzy, terutama yang bertemu dengan optimasi atau algoritma. Hindari tumpang-tindih dengan riset doktoral pemilik, yaitu konektivitas max-product, konektivitas multijalur, dan penguatan sisi beranggaran.

**Dihindari:**

- **Aljabar murni**, termasuk graf dari ring atau grup yang nilainya hanya aljabar.
- **Bilangan radio dan pelabelan radio.**

**Syarat untuk algoritma baru.** Mengganti metafora atau menggabungkan dua metaheuristik tidak cukup. Harus ada gagasan struktural yang menjelaskan mengapa algoritma itu bekerja, ditambah minimal satu dari: jaminan mutu, bukti kebenaran, batas kompleksitas, atau karakterisasi kasus yang menguntungkannya. Pembandingnya harus metode terbaik yang tersedia, dengan anggaran evaluasi yang sama, instance baku, dan uji statistik. Kasus kekalahan ikut dilaporkan.

## Sumber Gagasan

1. Publikasi terdahulu pada antrean STATUS.md.
2. Pertanyaan terbuka pada artikel terbaru di bidang pemilik.
3. Pertemuan dua bidang pemilik, atau masalah nyata yang memerlukan hasil matematis baru.

## Gerbang Kematangan

Gagasan tampil di situs hanya bila semua ini benar:

1. Telah melewati minimal tiga sesi berbeda, termasuk satu sesi penguji.
2. Celahnya bertahan setelah pencarian ulang dengan istilah lain.
3. Dugaan utamanya belum terpatahkan dan tidak langsung mengikuti teorema terbit.
4. Ada kontribusi minimum yang tetap bernilai bila target utama gagal.
5. Rencananya memiliki langkah pertama yang jelas dan dapat dikerjakan.
6. Pembaca ahli wajar menganggapnya layak menjadi artikel, bukan latihan.

Bila ragu, gagasan ditahan.

## Riwayat

Setiap kartu yang tampil di situs memiliki tab Riwayat berisi linimasa gagasannya sendiri, dari `riwayat.json`. Riwayat gagasan yang belum tampil tetap dicatat, lalu muncul bersama kartunya. Setiap sesi eksplorasi atau kurasi yang membawa kemajuan menambah butir di akhir `entries`, satu sampai dua per gagasan yang digarap. Sesi tanpa kemajuan tidak menambah butir.

- `at`: waktu mulai sesi dalam WIB, misalnya `2026-12-29T17:32`, berurutan dari yang terlama.
- `idea`: ID gagasan. Gagasan baru ditambahkan lebih dulu pada `ideas`, dengan `published` bernilai `null`. Isi `published` ketika gagasan tampil.
- Pada `ideas` ada tiga isian yang boleh diperbarui: `problem` (masalah yang dikejar), `limits` (pembatasan), dan `open` (yang belum terjawab). Perbarui bila cakupannya berubah atau suatu pertanyaan terjawab.
- `kind`: `buka`, `temuan`, `telaah`, `koreksi`, `literatur`, `uji`, atau `tampil`. Contoh penyangkal, bukti yang keliru, dan gagasan yang gugur dicatat sebagai `koreksi`.
- `title`: temuan pokoknya dalam satu kalimat pendek, paling banyak 90 karakter.
- `text`: satu sampai tiga kalimat yang dapat dipahami tanpa membuka catatan kerja, paling banyak 420 karakter. Sebut bila hasilnya menunggu telaah, masih dugaan, atau hanya teruji secara komputasi.
- `points`: perjalanan sesi itu selengkap yang tercatat, sebagai daftar `label` dan `text`. Tidak ada jumlah minimum, dan daftar kosong boleh. Label yang tersedia: Asal, Masalah, Definisi, Cara, Temuan, Pendahulu, Batasan, Tidak berhasil, Penyebab, Koreksi, Pelajaran, Uji, Telaah, Keberatan, Dugaan, Sumber, Kurasi, Keputusan, dan Berikutnya. Setiap butir paling banyak 420 karakter.
  - Isinya hanya dari catatan sesi. Jangan mengarang, menduga alasan, atau memanjangkan kalimat. Sesi yang bahannya sedikit cukup ditulis pendek.
  - Utamakan yang menunjukkan perjalanan: hambatan, cara yang gagal, batas berlakunya hasil, cakupan uji, dan keberatan yang belum terjawab. Jangan mengulang isi `text`.
- `stage`: perpindahan tahap, misalnya `Rencana → Penguji`, atau `null`.

Butir lama tidak diubah. Bila isinya ternyata keliru, tambahkan butir `koreksi`.

## Kurasi

Dilakukan pada slot pukul 06.00 dan 18.00 WIB. Paling banyak dua gagasan tampil per slot, dan nol adalah hal biasa. Pengembangan karya lama masuk `extensions` pada `publications/catalog.json`. Gagasan baru masuk `ideas/` dengan status `ready`. Yang ditampilkan adalah versi lengkap sesuai AGENTS.md bagian 3.
