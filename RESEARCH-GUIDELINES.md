# Panduan Mutu Riset

## Yang Dicari

Inti setiap arah adalah **hasil matematis yang berlaku umum**: teorema, karakterisasi, batas yang tajam, klasifikasi, kompleksitas, atau algoritma berjaminan. Pemilik menyukai paduan bukti yang ketat dan eksperimen komputasi, serta masalah yang memiliki hubungan jelas dengan dunia nyata. Hubungan itu harus wajar, bukan tempelan.

## Yang Ditolak

- Menghitung satu indeks lagi pada satu keluarga graf lagi, tanpa gagasan yang menyatukan.
- Mengganti data, kota, atau parameter pada metode yang sama.
- Menerapkan metode yang sudah ada untuk menghasilkan satu peringkat atau satu rute.
- Hasil yang langsung mengikuti teorema yang sudah terbit.

Uji cepat: bila kelas graf atau grupnya sudah dikenali sebagai graf standar (misalnya graf multipartit lengkap), apakah hasilnya masih menarik? Bila tidak, naikkan ke kelas yang lebih umum atau tutup arah itu.

## Urutan Kerja Setiap Arah

Berbeda dengan `ide-riset-s1`, arah di sini tidak boleh ditulis langsung dari gagasan. Urutannya tetap:

1. **Tinjauan literatur singkat.** Petakan hasil yang sudah ada, metode yang dipakai, dan pertanyaan yang dibiarkan terbuka.
2. **Celah.** Tarik dari tinjauan itu, bukan dari dugaan.
3. **Kemungkinan kontribusi.** Bedakan kontribusi utama, kontribusi minimum, dan hal yang hanya memperluas hasil lama.
4. **Bukti awal.** Uji dengan komputasi kecil atau kasus yang dapat dihitung manual.
5. **Potensi rencana.** Susun tahap kerja dari langkah pertama sampai naskah, beserta titik keputusan untuk lanjut atau berhenti.
6. **Penilaian.** Tulis arahnya hanya bila langkah 1 sampai 5 mendukung. Bila tidak, catat alasannya di STATUS.md.

## Cek Kebaruan

1. Cari dengan istilah Inggris dan sinonimnya, termasuk nama objek yang isomorfik.
2. Buka halaman artikelnya. Jangan mengutip dari cuplikan pencarian atau dari ingatan.
3. Catat minimal empat artikel terdekat. Usahakan sedikitnya dua terbit dalam lima tahun terakhir; bila tidak ada, sebutkan. Sertakan tautan dan perbedaannya dengan arah ini.
4. Tulis celah sebagai "pada artikel yang diperiksa, ... belum dibahas", bukan "belum pernah diteliti".
5. Isi `checked` dengan tanggal pengecekan.

## Bukti Awal

Uji dugaan dengan komputasi kecil sebelum mencatat arah. Cari contoh penyangkal secara aktif, termasuk kasus batas. Periksa pula rumus pada karya lama bila dijadikan landasan. Bila ditemukan kekeliruan pada karya terbit, **jangan tulis di repo publik**; laporkan kepada pemilik.

## Isi Arah Pengembangan

| Kunci | Isi |
| --- | --- |
| `proposal` | Pertanyaan utama dan bagaimana arah ini melampaui karya asal |
| `literature` | Tinjauan singkat 100 sampai 200 kata yang menyatukan temuan, bukan daftar ringkasan. Setiap klaim harus berasal dari artikel pada `nearest_works` |
| `contributions` | Dua sampai empat butir: utama, minimum, dan tambahan bila ada |
| `plan` | Empat sampai tujuh tahap berurutan. Sebut metode, keluaran, dan titik keputusan. Pada repo publik, tulis jenis metodenya saja tanpa gagasan kunci pembuktian |
| `gap` | Celah menurut literatur yang diperiksa |
| `importance` | Arti hasilnya bagi teori dan, bila wajar, bagi penerapan |
| `target_result` | Bentuk hasil yang membuat artikel layak dikirim |
| `risk` | Alasan arah ini dapat gagal dan hasil minimum yang masih bernilai |
| `nearest_works` | Minimal empat: `title`, `url`, `difference` |
| `venues` | Calon jurnal; cakupan dan status Scopus diperiksa pada tanggal `checked`. Kosongkan bila belum diperiksa |

Satu karya mendapat nol sampai tiga arah. Nol lebih baik daripada arah yang lemah; catat alasannya di STATUS.md.

## Status Ide

- `active`: sedang diteliti pemilik di luar repo ini.
- `draft`: masalah tercatat, cek kebaruan atau bukti awal belum lengkap.
- `ready`: celah, artikel terdekat, bukti awal, target hasil, dan risiko sudah lengkap. Bukan jaminan kebaruan atau penerimaan jurnal.
- `archived`: tidak dilanjutkan, disertai alasan.
