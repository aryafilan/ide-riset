# Harga Ketersarangan Selimut Titik pada Semua Potongan-$\alpha$ Graf Fuzzy

| Metadata | Nilai |
| --- | --- |
| ID | RS-0003 |
| Bidang | optimasi, graf, fuzzy |
| Status | ready |
| Literatur dicek | 2026-12-25 |

## Sekilas

- **Masalah:** Berapa kerugian terburuk bila selimut titik pada semua potongan-$\alpha$ graf fuzzy harus saling memuat?
- **Target:** Rasio tepat untuk $m$ taraf, kompleksitas, algoritma, dan nilai versi pecahannya.
- **Pembeda:** Artikel terdekat membahas pohon atau hanya memberi selang $[3/2,2]$. Di sini nilai tepatnya ditentukan untuk graf umum berbobot dan setiap $m$.

## Masalah Penelitian

Misalkan $G$ graf dengan bobot titik $w\ge0$ dan derajat keanggotaan sisi $\mu(e)\in(0,1]$. Nilai keanggotaan yang muncul adalah $\alpha_1>\dots>\alpha_m$. Potongan-$\alpha$ membentuk barisan $G_1\subseteq\dots\subseteq G_m$. Tulis $\tau_j$ untuk bobot minimum selimut titik $G_j$.

Selimut titik fuzzy adalah himpunan fuzzy $\mu_D$ pada titik dengan $\max\{\mu_D(u),\mu_D(v)\}\ge\mu(uv)$ untuk setiap sisi. Ini setara dengan rantai $D_1\subseteq\dots\subseteq D_m$ dengan $D_j$ selimut titik $G_j$. Selimut minimum tiap taraf umumnya tidak saling memuat, sehingga kumpulannya bukan himpunan fuzzy.

Harga ketersarangan didefinisikan sebagai
$$\pi(G)=\min_{D_1\subseteq\dots\subseteq D_m}\ \max_j\frac{w(D_j)}{\tau_j},$$
dengan taraf ber-$\tau_j=0$ diabaikan.

**Contoh.** Ambil bintang berpusat bobot $1$. Pada taraf pertama hadir daun berbobot $0.618$. Pada taraf kedua hadir pula daun berbobot $1$. Maka $\tau_1=0.618$ dan $\tau_2=1$. Memakai pusat sejak awal memberi rasio $1/0.618\approx1.618$ pada taraf pertama. Memakai daun lalu pusat memberi bobot $1.618$ pada taraf kedua. Jadi harganya sekitar $1.618$, yaitu rasio emas.

**Pertanyaan utama.** Berapa nilai terbesar $\pi(G)$ untuk $m$ taraf? Berapa pula nilainya bila selimut boleh pecahan atau rantainya boleh dipilih acak?

## Tinjauan Literatur Singkat

Masalah ini sama dengan selimut titik inkremental ketika urutan kedatangan sisi sudah diketahui. Kerangka umum Lin dkk. memberi rasio $4$ untuk banyak masalah inkremental, dan mereka mencatat bahwa cara primal-dual memberi rasio $2$ untuk selimut titik tak berbobot. McAulay memberi batas bawah $3/2$ pada graf umum. Baligács menentukan rasio $3/2$ yang tepat untuk selimut pecahan pada pohon, sedangkan versi bulat pada hutan dibiarkan terbuka. Bila sisi mendatang tidak diketahui, rasio $2$ tidak dapat diperbaiki, bahkan untuk selimut pecahan pada graf bipartit. Lee dan Singla menunjukkan bahwa rasio itu turun bila sisi datang dalam sejumlah tahap yang terbatas. Rasionya $2-2^{1-m}$ untuk $m$ tahap pada selimut pecahan graf bipartit, tetapi tahap mendatang tetap tidak diketahui. Pada sisi graf fuzzy, kajian selimut titik memakai radius selimut fuzzy dan diselesaikan sebagai program matematika. Abstraknya tidak menyebut jaminan mutu pada setiap potongan-$\alpha$. Kedua kelompok kajian ini belum bertemu. Yang satu mengukur rasio tetapi tidak menentukan nilainya untuk graf umum. Yang lain memakai derajat keanggotaan tanpa ukuran mutu serentak.

## Celah Riset

Pada artikel yang diperiksa, rasio tepat selimut titik tersarang pada graf umum sebagai fungsi banyaknya taraf belum dibahas. Untuk banyak taraf yang tidak dibatasi, yang diketahui hanya bahwa rasionya berada di antara $3/2$ dan $2$. Manfaat mengetahui semua taraf sejak awal juga belum diukur untuk versi pecahan pada graf bipartit umum.

## Artikel Terdekat

- [Baligács (2026), Online and Incremental Fractional Vertex Cover on Trees](https://arxiv.org/html/2608.24630): rasio tepat $3/2$ untuk selimut pecahan pada pohon tak berbobot. Graf umum, bobot titik, dan ketergantungan pada $m$ tidak ditemukan pada bagian yang terbaca.
- [McAulay (2012), The Incremental Constraint of k-Server](https://core.ac.uk/download/144145742.pdf): batas bawah $3/2$ pada graf umum tak berbobot. Nilai tepat dan banyak taraf tidak dibahas.
- [Lee dan Singla (2017), Maximum Matching in the Online Batch-Arrival Model](https://faculty.cc.gatech.edu/~ssingla7/papers/LS-IPCO17-TwoStageMatching.pdf): selimut pecahan bipartit dengan sisi yang datang bertahap dan tahap mendatang tidak diketahui. Di sini semua taraf diketahui, dan selimut bulat pada graf umum ikut dibahas.
- [A Tight Bound on Online Vertex Cover under Edge Arrivals (2026)](https://arxiv.org/pdf/2608.04994): rasio $2$ tidak dapat diperbaiki bila sisi mendatang tidak diketahui. Versi dengan urutan diketahui tidak dibahas.
- [Lin, Nagarajan, Rajaraman, dan Williamson (2010): A General Approach for Incremental Approximation and Hierarchical Clustering](https://doi.org/10.1137/070698257): kerangka umum berasio $4$ dan catatan tentang rasio $2$ lewat cara primal-dual. Ketergantungan pada banyak taraf dan ketajaman $2$ tidak ditemukan pada bagian yang dibaca.
- [Bhattacharya dkk. (2025), Fuzzy Vertex Covering of Fuzzy Graphs](https://api.crossref.org/works/10.1142%2FS1793005726500390): selimut fuzzy berdasarkan radius, diselesaikan dengan perangkat lunak optimasi. Baru abstraknya yang diperiksa, dan jaminan mutu tidak disebut di sana.

## Kontribusi yang Ditargetkan

- **Utama:** harga terburuk untuk $m$ taraf tepat $\rho_m$, yaitu akar di $[1,2)$ dari $\sum_{k=1}^m\rho^{-k}=1$. Nilainya $\rho_2\approx1.618$, $\rho_3\approx1.839$, $\rho_4\approx1.928$, dan $\rho_m\to2$. Jadi selang $[3/2,2]$ tertutup dengan nilai $2$ bila banyak taraf tidak dibatasi.
- **Utama:** teori versi pecahan pada graf bipartit. Masalahnya direduksi ke program linear dengan $2^m$ tipe titik, dengan nilai tepat untuk $m=2$ dan $m=3$.
- **Tambahan:** kesukaran NP untuk dua taraf walaupun setiap $\tau_j$ mudah dihitung, dan pembanding dengan himpunan dominasi yang harganya mendekati $4$.
- **Minimum:** rasio tepat untuk $m\ge3$, algoritma polinomial pada graf bipartit, dan batas bawah pecahan yang bersertifikat.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Batas atas $\rho_m$.* Himpunan $D$ disebut bersifat $S$ pada $H$ bila $w(A)\le w(N_H(A))$ untuk setiap himpunan bebas $A\subseteq D$. Lema kuncinya: bila $H\subseteq G$, $X$ bersifat $S$ pada $H$, dan $C$ selimut minimum $G$, maka $X\cup C$ bersifat $S$ pada $G$ dan $w(X\cup C)\le\tau(H)+\tau(G)$. Ongkos solusi lama tidak menumpuk. Selalu ada $i$ dengan $\tau_{i-1}+\tau_m\le\rho_m\tau_i$, sebab bila tidak, $\tau_m<\tau_m\sum_{k=1}^m\rho_m^{-k}=\tau_m$. Pada taraf $i$ itulah selimut minimum $G_m$ mulai dipakai.
2. *Ketajaman.* Bintang berpusat bobot $1$ dengan jumlah bobot daun $b_i=\sum_{k\le i}\rho_m^{-k}$ pada taraf $i<m$ dan $b_m\ge\rho_m$ mencapai $\rho_m$. Graf bipartit lengkap tak berbobot mendekatinya.
3. *Kesukaran.* Memutuskan apakah $\pi(G)\le4/3$ bersifat NP-sukar untuk $m=2$ pada gabungan lintasan tiga titik. Reduksinya dari Partition, jadi kesukarannya lemah.
4. *Versi pecahan.* Tulis $f_m$ untuk harga terburuk pada graf bipartit. Berlaku $f_2=4/3$. Nilai $f_3\approx1.42369$ adalah akar terbesar dari $128185f^3-254309f^2+90732f+16384$, dibuktikan dengan bantuan komputer lewat aritmetika eksak. Selain itu $f_9\ge1.5838$ dan $f_{10}\ge1.5988$, keduanya bersertifikat rasional.
5. *Batas atas versi pecahan.* Hasil Lee dan Singla memberi $f_m\le2-2^{1-m}$, dan nilai ini lebih kecil daripada $\rho_m$ untuk setiap $m\ge2$. Jadi pada kasus terburuk graf bipartit, rantai acak lebih baik daripada rantai pasti.

**Yang hanya teruji secara komputasi.** Pada $55$ ribu percobaan graf acak dengan $n\le7$ dan $m\le5$, batas atas, kesahan rantai, dan sifat $S$ tidak pernah dilanggar. Program linear memberi $f_4\ge1.4766$ dan $f_{12}\ge1.621$ secara numerik.

**Dugaan yang gugur.** Bintang bukan kasus terburuk untuk versi pecahan. Pada $m=3$ bintang hanya memberi $1.42105$.

## Rencana Pembuktian dan Komputasi

1. Tulis ulang bukti $\rho_m$ dan ketajamannya. Kasus $m=2$ sudah mengikuti argumen umum yang hanya memakai penggabungan solusi, sehingga kebaruan dinyatakan mulai $m\ge3$. Batas $2$ dirujuk ke cara primal-dual.
2. Tulis penurunan $f_m\le2-2^{1-m}$ dari hasil Lee dan Singla. Bobot titik ditangani dengan menggandakan titik. Jaminan pada setiap taraf diperoleh karena tahap berikutnya boleh kosong.
3. Tentukan $\lim_{m\to\infty}f_m$, yang kini hanya diketahui berada pada $[1.5988,2]$. Jalur batas bawahnya keluarga tipe yang serupa-diri, mengikuti pola dukungan pada $m=5$ dan $m=6$. Titik keputusan: bila dua sesi kerja tidak merapatkan selang ini, laporkan selang dan nilai kecil saja.
4. Perluas ke himpunan pemukul pada hipergraf seragam-$r$. Harganya paling besar $\min\{r,\beta_m\}$, dengan $\beta_m$ nilai permainan tawaran $m$ langkah. Cari nilai tepatnya untuk $r=3$.
5. Susun algoritma eksak untuk graf dengan lebar pohon terbatas dan $m$ tetap.
6. Uji pada jaringan berbobot keyakinan. Bandingkan rantai berjaminan $\rho_m$, pencocokan maksimal, dan selimut minimum per taraf. Laporkan harga nyata, bukan hanya jaminan terburuknya.
7. Susun naskah beserta sertifikat dan kode pemeriksanya.

## Relevansi Penerapan

Titik dapat berarti lokasi sensor, dan sisi berarti hubungan yang perlu diawasi dengan tingkat keyakinan tertentu. Pengawasan dimulai dari hubungan yang paling diyakini, lalu diperluas. Sensor yang sudah dipasang tidak dibongkar. Harga ketersarangan menyatakan berapa mahal rencana bertahap itu dibandingkan dengan rencana terbaik pada setiap tingkat keyakinan. Hasilnya menjamin kerugian di bawah dua kali lipat, dan paling banyak sekitar $1.839$ kali bila hanya ada tiga tingkat.

## Risiko dan Jalan Mundur

- **Bukti $\rho_m$ pendek.** Penelaah dapat menilainya kurang untuk satu artikel. Karena itu versi pecahan dan kesukaran perlu ikut dimuat.
- **Limit $f_m$ mungkin tetap terbuka.** Artikel masih memuat rasio tepat versi bulat, $f_2$, $f_3$, dan batas bawah bersertifikat.
- **Pendahulu dengan nama lain.** Istilah *incremental*, *batch arrival*, dan *multistage* sudah ditelusuri. Pencarian perlu diulang sebelum naskah dikirim.
- **Kaitan fuzzy tampak tempelan.** Naskah harus menekankan bahwa selimut titik fuzzy memang setara dengan rantai tersarang.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Apakah $\lim f_m=2$, atau pengetahuan tentang semua taraf menurunkan konstantanya?
- Apakah kesukaran untuk dua taraf tetap berlaku pada graf bipartit tak berbobot, dan apakah kesukarannya kuat?
- Berapa harga tepat untuk hipergraf seragam-$r$ bila $3\le r<m$?

## Riwayat Revisi

- 2026-12-25: Ide dicatat setelah bukti utama ditelaah ulang dan pencarian literatur diulang.
- 2026-12-27: Batas $f_m\le2-2^{1-m}$ selesai ditelaah ulang.
