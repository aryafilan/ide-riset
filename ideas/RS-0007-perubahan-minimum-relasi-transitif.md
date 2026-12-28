# Perubahan Paling Sedikit agar Relasi Menjadi Transitif

| Metadata | Nilai |
| --- | --- |
| ID | RS-0007 |
| Bidang | optimasi, graf, fuzzy |
| Status | ready |
| Literatur dicek | 2026-12-29 |

## Sekilas

- **Masalah:** Berapa busur atau nilai paling sedikit yang harus diubah supaya digraf atau relasi fuzzy menjadi transitif, dan seberapa baik jumlah itu dapat dihampiri?
- **Target:** Algoritma berasio konstan untuk digraf, serta penjelasan tentang peran t-norm terhadap rasio pada relasi fuzzy.
- **Pembeda:** Artikel terdekat membahas versi tak berarah, atau versi berarah tanpa jaminan hampiran untuk banyak perubahan.

## Masalah Penelitian

**Digraf.** Diberikan digraf $D=(V,A)$ tanpa gelung. Digraf disebut transitif bila $ij\in A$ dan $jk\in A$ dengan $i\ne k$ memaksa $ik\in A$. Ada dua masalah.

- *Transitivity Deletion:* hapus busur paling sedikit supaya sisanya transitif.
- *Transitivity Editing:* hapus atau tambahkan busur dengan jumlah perubahan paling sedikit supaya hasilnya transitif.

**Relasi fuzzy.** Misalkan $T$ t-norm kontinu kiri dan tulis $a*b=T(a,b)$. Relasi refleksif $x$ disebut $T$-transitif bila $x_{jl}*x_{lk}\le x_{jk}$ untuk semua $j,l,k$. Tulis $\mathrm{OPT}$ untuk banyak nilai paling sedikit yang harus diubah supaya $x$ menjadi $T$-transitif. Bila nilainya hanya $0$ dan $1$, masalah ini sama dengan penyuntingan digraf untuk $T$ apa pun.

**Contoh.** Lintasan $1\to2\to3$ tidak transitif. Satu perubahan cukup: tambahkan $1\to3$ atau hapus salah satu busurnya. Penutup transitif selalu memilih cara pertama. Pada relasi besar cara itu dapat mengubah sangat banyak nilai walaupun hanya satu nilai yang keliru.

**Pertanyaan utama.** Adakah algoritma polinomial berasio konstan untuk kedua masalah digraf? Untuk relasi fuzzy, sifat apa dari $T$ yang menentukan rasionya?

## Tinjauan Literatur Singkat

Weller dkk. membuktikan bahwa penyuntingan dan penghapusan bersifat NP-lengkap, juga pada digraf berderajat tiga, lalu memberi algoritma berparameter. Keberadaan algoritma hampiran polinomial mereka tinggalkan sebagai pertanyaan terbuka. Kajian tentang prapeurutan sesudahnya menghampiri versi maksimisasi, atau memakai heuristik dan syarat optimum sebagian. Kedua hal itu tidak membatasi banyak perubahan. Pada graf tak berarah keadaannya lebih maju. Veldt, Gleich, dan Wirth memperoleh rasio $2$ untuk *cluster deletion* dengan program linear dan pivot. Cohen-Addad dkk. memperoleh rasio $O(\log n)$ untuk metrik dan rasio konstan untuk ultrametrik, dan rasio untuk ultrametrik kemudian turun menjadi $5$. Untuk metrik umum, keberadaan rasio konstan masih terbuka. Literatur relasi fuzzy bergerak terpisah. Garmendia dkk. menyusun penutup, bukaan, dan hampiran min-transitif, sedangkan kajian yang lebih baru mengukur derajat $T$-transitif. Keduanya tidak menghitung banyak nilai yang diubah. Jadi alat untuk kasus simetris sudah tersedia, tetapi versi berarah dan peran t-norm belum tersentuh.

## Celah Riset

Pada artikel yang diperiksa, versi berarah belum memiliki jaminan hampiran untuk banyak perubahan, bahkan pada digraf biasa. Hubungan antara $T$-transitif dan perbaikan metrik, serta pengaruh struktur $T$ terhadap rasio, juga belum dibahas.

## Artikel Terdekat

- [Weller dkk. (2012), On Making Directed Graphs Transitive](https://www.uni-marburg.de/de/fb12/arbeitsgruppen/algorith/paper/transitivity-editing-jcss.pdf): NP-lengkap, algoritma berparameter, dan kernel. Hampiran polinomial untuk kedua masalah dinyatakan sebagai pertanyaan terbuka.
- [Algorithms for the Preordering Problem (2025)](https://arxiv.org/pdf/2502.14536): rasio $4$ untuk versi maksimisasi. Versi minimisasi tidak dibahas.
- [Partial Optimality in the Preordering Problem (2026)](https://arxiv.org/pdf/2602.17346): syarat optimum sebagian dan heuristik, tanpa jaminan rasio.
- [Maximal and Maximum Transitive Relation Contained in a Given Binary Relation](https://arxiv.org/pdf/1805.08953): menghampiri banyak busur yang tersisa, bukan banyak busur yang dihapus. Contohnya dipakai untuk celah program linear di bawah.
- [Veldt, Gleich, dan Wirth, Unifying Sparsest Cut, Cluster Deletion, and Modularity Clustering](https://arxiv.org/pdf/1712.05825): pendahulu utama untuk rasio $2$. Grafnya tak berarah, sehingga titik terbagi ke dalam klaster.
- [Cohen-Addad, Fan, Lee, dan de Mesmay, Fitting Metrics and Ultrametrics with Minimum Disagreements](https://arxiv.org/pdf/2208.13920): sumber algoritma pivot untuk metrik simetris. Versi berarah dan t-norm lain tidak dibahas.
- [Handling LP-Rounding for Hierarchical Clustering and Fitting Distances by Ultrametrics (2025)](https://arxiv.org/pdf/2504.06700): rasio $5$ untuk ultrametrik, dipakai sebagai langkah awal pada butir 5.
- [Bandyapadhyay dkk. (2026), How to Fix a Broken Metric](https://arxiv.org/pdf/2610.07690): rasio $O(\log\mathrm{OPT})$ untuk metrik simetris. Rasio konstan masih terbuka.
- [Garmendia dkk. (2009), An Algorithm to Compute the Transitive Closure ... of a Fuzzy Proximity](https://upcommons.upc.edu/server/api/core/bitstreams/2698b59e-df30-4105-baae-e5dba61bd6f2/content): membangun relasi min-transitif, tanpa ukuran banyak perubahan dan tanpa jaminan.
- [Measuring and Aggregating $\varepsilon$-T-Transitive Fuzzy Relations (2026)](https://arxiv.org/pdf/2605.00045): mengukur derajat pelanggaran terburuk, bukan perbaikan paling sedikit.

## Kontribusi yang Ditargetkan

- **Utama:** rasio $2$ untuk *Transitivity Deletion* dan rasio $4$ untuk *Transitivity Editing*, keduanya deterministik. Ini menjawab pertanyaan terbuka Weller dkk. (2012).
- **Utama:** untuk relasi fuzzy simetris dengan t-norm divisibel pada skala berhingga, rasionya hanya bergantung pada blok terbesar t-norm, bukan pada banyak taraf atau banyak blok.
- **Tambahan:** algoritma pivot untuk setiap t-norm kontinu kiri, juga pada relasi berarah, dan versi yang menuntut hasil berupa urutan parsial.
- **Minimum:** kedua rasio pada digraf, batas bawah untuk versi penghapusan, dan percobaan pembanding.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Algoritma untuk digraf.* Selesaikan program linear dengan peubah $d_{ij}\in[0,1]$ dan kendala $d_{ik}\le d_{ij}+d_{jk}$, dengan $d_{ij}=1$ berarti tidak ada busur. Pada versi penghapusan, $d_{ij}=1$ untuk setiap bukan busur. Pasangan *masuk* bila sudah diputus ada, atau belum diputus dan $d<\frac12$. Pada pivot $p$, misalkan $I$ himpunan $x$ dengan $xp$ masuk dan $O$ himpunan $y$ dengan $py$ masuk.
   - Pasangan yang memuat $p$ diputus menurut status masuknya.
   - Pasangan $xy$ diputus ada bila $x\in I$ dan $y\in O$.
   - Pasangan $xy$ diputus tidak ada bila $x\in O,y\notin O$, atau $y\in I,x\notin I$.

   Titik $p$ dibuang dan langkahnya diulang.
2. *Rasio $2$ dan $4$.* Algoritma itu berasio $2$ untuk penghapusan dan $4$ untuk penyuntingan. Gagasan kuncinya ada dua.
   - *Lema keputusan.* Bila $ij$ dan $jk$ masuk dan salah satunya sudah diputus ada, maka $ik$ juga sudah diputus ada. Karena itu tidak ada keputusan yang bertentangan dan hasilnya transitif. Lema ini menggantikan pembuangan klaster, yang tidak tersedia pada digraf.
   - *Pembebanan per tripel.* Keputusan baru di hadapan pivot hanya terjadi bila ketiga pasangan pada tripelnya belum diputus. Biaya ketiga pivot lalu dibandingkan dengan suku program linearnya. Memilih pivot terbaik pada setiap langkah menghilangkan keacakan.
3. *Urutan parsial.* Bila hasilnya harus antisimetris, tambahkan kendala $d_{ij}+d_{ji}\ge1$. Kedua rasio tetap berlaku.
4. *Batas bawah.*
   - *Transitivity Deletion* bersifat APX-hard, juga pada digraf berderajat terbatas yang graf dasarnya bebas segitiga. Reduksinya dari *Max-Cut* pada graf kubik.
   - Celah program linear penghapusan paling sedikit $\frac32$.
5. *Relasi fuzzy simetris.* T-norm divisibel pada rantai berhingga tersusun dari blok Łukasiewicz. Tulis $\eta(T)$ untuk panjang blok terbesarnya, jadi $\eta(\min)=1$. Ada algoritma acak polinomial berasio harapan paling besar
$$253\bigl(1+6\min\{\eta(T)-1,\;H_n-\tfrac32\}\bigr),$$
   dengan $H_n$ bilangan harmonik ke-$n$. Rasio itu tidak bergantung pada banyak blok. Gagasan kuncinya: nilai batas antarblok membentuk ultrametrik, dan di antara dua batas terdapat metrik. Kelas yang tergabung keliru diperbaiki dengan memisahkan titik yang barisnya menyimpang. Biaya pemisahan pada semua tingkat berteleskop, sehingga banyak blok tidak muncul.
6. *Semua t-norm kontinu.* Rasio konstan untuk t-norm kontinu tertentu ada tepat bila rasio konstan ada pada setiap blok metriknya.
7. *Pivot untuk setiap t-norm.* Geser setiap nilai $x_{jk}$ ke selang yang diizinkan oleh pivot acak. Rasio harapannya paling besar $c\min\{h,H_n-\frac32\}$ untuk skala dengan $h+1$ taraf, dengan $c=3$ pada relasi simetris dan $c=6$ pada relasi berarah. Untuk $T=\min$ rasio cara ini memang dapat sebesar $\frac h3$.

**Yang memiliki bukti pendek tetapi belum ditelaah ulang.** Tetapan algoritma penyuntingan tidak dapat dibuktikan lebih kecil dari $3$. Contohnya digraf bipartit lengkap dua arah dengan $m$ titik per bagian, $d=\frac12-e$ antarbagian, dan $d=1-2e$ di dalam bagian. Biayanya selalu $3m(m-1)$, sedangkan nilai program linearnya mendekati $m^2=\mathrm{OPT}$ ketika $e\to0$. Hitungan ini cocok dengan kode sampai $m=12$.

**Yang hanya teruji secara komputasi.**

- Pada 1780 digraf per versi dengan 4 sampai 12 titik, biaya algoritma paling besar $2\,\mathrm{OPT}$ dan sama dengan $\mathrm{OPT}$ pada sekitar 78 persen kasus. Ukuran kecil ini menutupi rasio $3$ pada contoh bipartit, yang baru tampak pada digraf lebih besar.
- Kode terpisah memeriksa semua urutan pivot pada 25950 titik program linear layak dengan 3 sampai 5 titik. Tidak ada keputusan yang bertentangan, hasil yang tidak transitif, atau rasio yang dilanggar.
- Pencarian pada digraf bersalinan tak hingga dengan 2 sampai 5 kelas tidak menemukan rasio di atas $3$ untuk penyuntingan.
- Batas pada butir 7 diperiksa untuk semua t-norm pada rantai dengan 2 sampai 5 taraf dan 4 titik. Pada butir 5, 4500 relasi kecil tidak melanggar lemanya.

**Yang masih dugaan.** Pada relasi berarah dengan $T=\min$, ada rasio konstan yang tidak bergantung pada banyak taraf. Dugaan ini belum diuji.

## Rencana Pembuktian dan Komputasi

1. Tulis bukti rasio $2$ dan $4$ dalam satu notasi, mulai dari lema keputusan. Hasil ini menjadi inti naskah.
2. Perkecil jarak antara $3$ dan $4$ pada penyuntingan. Pada contoh terburuk, pivot pertama mahal tetapi pivot berikutnya hampir gratis. Karena itu cobalah pembebanan yang menjumlahkan beberapa pivot. Titik keputusan: bila gagal, laporkan selang $[3,4]$.
3. Uji pembulatan lain, misalnya ambang acak, pada digraf bipartit lengkap dan salinannya. Digraf itu sudah menggugurkan ambang tetap di bawah rasio $3$.
4. Rapikan bagian t-norm dan perkecil tetapan $253$. Titik keputusan: bila naskah terlalu panjang, bagian fuzzy menjadi artikel kedua.
5. Uji dugaan berarah untuk $T=\min$ dengan mencari relasi yang celah program linearnya naik terhadap banyak taraf. Bila gugur, contoh itu memisahkan versi simetris dari versi berarah.
6. Bandingkan algoritma dengan penutup transitif, pencarian lokal, dan solusi eksak pada digraf nyata serta matriks kemiripan. Laporkan juga kasus kekalahannya. Program linearnya memiliki $O(n^3)$ kendala, jadi siapkan pembangkitan kendala bertahap.
7. Susun naskah beserta kode penguji.

## Relevansi Penerapan

Relasi seperti "lebih umum daripada", "mendahului", atau "lebih disukai daripada" seharusnya transitif, tetapi data pengamatan atau penilaian pakar sering melanggarnya. Algoritma ini memberi relasi transitif yang tidak jauh dari perubahan paling sedikit, beserta batas bawah dari program linear untuk menilai mutunya. Pada relasi kemiripan fuzzy, hasilnya menjelaskan bagaimana pilihan t-norm memengaruhi jaminan perbaikan.

## Risiko dan Jalan Mundur

- **Teknik yang berdekatan.** Program linear, ambang, dan pembebanan per tripel berasal dari *cluster deletion* dan *correlation clustering*. Naskah harus menonjolkan lema keputusan, yaitu bagian yang tidak tersedia pada versi tak berarah.
- **Pendahulu dengan nama lain.** Pencarian dengan istilah *closest preorder*, *partial order editing*, dan *directed metric violation* tidak menemukannya. Tesis Weller (2009) dan versi jurnal artikel prapeurutan belum terbaca, jadi keduanya wajib diperiksa.
- **Tetapan besar pada bagian fuzzy.** Nilai $253$ jauh dari praktis. Bila tidak dapat diperkecil, bagian itu dinyatakan sebagai hasil struktur.
- **Bidang yang ramai.** Beberapa pracetak tentang perbaikan metrik muncul pada paruh kedua 2026. Bagian digraf sebaiknya ditulis lebih dahulu.
- **Sifat APX-hard mungkin sudah dikenal** untuk kasus umum. Bila demikian, yang tersisa ialah versi berderajat terbatas dan bebas segitiga.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Berapa rasio tepat algoritma di atas pada penyuntingan? Contoh bipartit di atas menunjukkan bahwa jawabannya berada di antara $3$ dan $4$.
- Apakah relasi berarah dengan $T=\min$ memiliki rasio konstan?
- Bila nilai hanya boleh diturunkan, apakah rasio untuk t-norm umum juga ditentukan oleh blok terbesarnya?
- Adakah algoritma berasio konstan tanpa menyelesaikan program linear?

## Riwayat Revisi

- 2026-12-29: Ide dicatat setelah bukti utama ditelaah ulang dan pencarian literatur diulang.
