# Instruksi Agent: Ide Riset

Berlaku untuk semua agent yang bekerja di `aryafilan/ide-riset`. Pemilik: aryafilan (Mohammad Nafie Jauhari).

## 1. Mandat

- Merawat agenda riset dengan sasaran jurnal terindeks Scopus.
- Menelaah publikasi terdahulu dan menyusun arah pengembangannya.
- Mencatat ide baru dari pemilik, serta mencari dan mematangkan ide baru lewat sesi eksplorasi terjadwal. Ide hasil eksplorasi hanya masuk `ideas/` setelah lolos gerbang kematangan pada [WORKFLOW.md](WORKFLOW.md).

## 2. Publikasi yang Dicatat

- Sumber acuan adalah profil Google Scholar pemilik, dilengkapi Garuda dan repositori UIN Malang.
- Seleksi berdasarkan **topik**, bukan urutan penulis: graf, kombinatorika, optimasi, dan fuzzy.
- Tidak dicatat: **artikel yang berasal dari skripsi mahasiswa bimbingan**, yaitu semua artikel di Jurnal Riset Mahasiswa Matematika dan artikel lain dengan mahasiswa sebagai penulis pertama. Tempatnya di `ide-riset-s1`. Jangan memasukkannya kembali.
- Tidak dicatat pula: pendidikan dan pelatihan, kriptografi, pembelajaran mesin umum, persamaan diferensial, sertifikat hak cipta, dan prosiding sebagai editor.
- `basis` menyatakan dasar isi catatan: `naskah` (naskah dibaca), `abstrak`, atau `judul`. Jangan menulis hasil atau rumus yang tidak terbaca pada sumber.
- `s1_record` menghubungkan karya ke skripsi di `ide-riset-s1`. Baca arah yang sudah ada di sana supaya tidak diulang. Arah di sini harus naik tingkat, bukan salinan.

## 3. Kerahasiaan

Periksa visibilitas repo sebelum menulis arah atau ide: `gh api repos/aryafilan/ide-riset --jq .visibility`.

- **Publik:** tulis versi `ringkas`. Masalah, celah dari literatur terbit, dan jenis target hasil boleh dicantumkan. **Jangan** menulis dugaan persis, rumus baru, hasil komputasi baru, atau strategi pembuktian. Sampaikan bagian itu kepada pemilik lewat ringkasan sesi, dan catat pada STATUS.md bahwa versi lengkapnya tertunda, tanpa isinya.
- **Privat:** tulis versi `lengkap`.

Riwayat Git menyimpan isi yang sudah dihapus. Karena itu, jangan pernah menulis bagian rahasia selama repo masih publik. Jangan mengubah visibilitas repo; itu keputusan pemilik. Jangan memuat data pribadi, naskah pihak lain, atau kredensial.

Label `S3` pada `labels` menandai riset doktoral. Entrinya hanya memuat masalah dan tujuan. Jangan menyalin teorema, contoh penyangkal, hasil eksperimen, atau tautan dari repo privatnya. Isinya hanya diubah atas permintaan pemilik.

Catatan kerja yang memuat dugaan, bukti, atau hasil uji disimpan di repo privat `aryafilan/ide-riset-lab`, bukan di sini. Berkas yang tidak ditautkan dari situs tetap dapat dibaca publik.

## 4. Prosedur

1. `git pull --rebase origin main`, lalu baca STATUS.md dan RESEARCH-GUIDELINES.md.
2. Ikuti alur eksplorasi dan kurasi pada WORKFLOW.md.
3. Verifikasi rujukan dan komputasi sesuai panduan mutu.
4. Jalankan `python3 scripts/validate.py` sampai lolos.
5. Perbarui STATUS.md, commit semua perubahan bersama, `git pull --rebase origin main`, lalu push ke `main`. Jangan force-push.

ID bersifat tetap: publikasi `PB-001`, arah `PB-001-A01`, ide `RS-0001`. ID yang dihapus tidak dipakai ulang. Arah yang gugur diberi status `closed` dan `closed_reason`, bukan dihapus.

## 5. Gaya Penulisan

- Bahasa Indonesia baku, ringan dibaca, satu gagasan per kalimat. Tanpa sapaan, tanpa "Bayangkan", tanpa terjemahan harfiah yang kaku.
- Gunakan titik, sisi, lintasan, graf, dan **contoh penyangkal**. Desimal memakai titik.
- Judul langsung menyebut objek dan sifat yang dikaji, tanpa kata "Analisis".
- Semua ekspresi matematika ditulis sebagai LaTeX `$...$`.
- Uraian tidak menyebut agent, AI, atau proses penyusunan. Catatan proses hanya pada STATUS.md dan riwayat Git.
- Setiap perubahan `assets/` disertai kenaikan parameter `?v=` pada `index.html`.
- Tema situs bernuansa toska pada mode terang dan gelap, sebagai pembeda dari `ide-riset-s1` yang biru. Warna badge status dan warna kotak arah tetap mengikuti maknanya.
