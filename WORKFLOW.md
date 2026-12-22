# Alur Eksplorasi dan Kurasi

Ada dua kegiatan yang dipisahkan. **Eksplorasi** mematangkan gagasan di catatan kerja. **Kurasi** memindahkan gagasan yang matang ke situs. Tidak ada target jumlah. Sesi tanpa hasil adalah hasil yang sah.

## Tempat Catatan

- Catatan kerja berada di repo privat `aryafilan/ide-riset-lab`: `BOARD.md` (papan status), `notes/L-001-slug.md` (satu berkas per gagasan), dan `LOG.md` (catatan sesi).
- Bila repo itu belum tersedia atau ternyata tidak privat, catatan sementara ditulis di `lab/` pada repo ini. Isinya hanya masalah, literatur terbit, dan pertanyaan. Dugaan, rumus, bukti, dan hasil uji disampaikan lewat ringkasan sesi.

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

## Kurasi

Dilakukan pada slot pukul 06.00 dan 18.00 WIB. Paling banyak dua gagasan tampil per slot, dan nol adalah hal biasa. Pengembangan karya lama masuk `extensions` pada `publications/catalog.json`. Gagasan baru masuk `ideas/` dengan status `ready`. Selama repo ini publik, yang ditampilkan adalah versi ringkas sesuai AGENTS.md bagian 3.
