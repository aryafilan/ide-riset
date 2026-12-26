# Harga Pewarnaan Berjenjang pada Semua Potongan-$\alpha$ Graf Fuzzy

| Metadata | Nilai |
| --- | --- |
| ID | RS-0004 |
| Bidang | optimasi, graf, fuzzy, kombinatorika |
| Status | ready |
| Literatur dicek | 2026-12-26 |

## Sekilas

- **Masalah:** Berapa banyak warna tambahan yang terpaksa dipakai bila pewarnaan semua potongan-$\alpha$ graf fuzzy harus saling memperhalus?
- **Target:** Rumus harga terburuk untuk setiap banyak taraf dan setiap barisan bilangan kromatik, beserta kelas graf yang harganya kecil.
- **Pembeda:** Artikel terdekat mewarnai tiap potongan secara terpisah, atau mengkaji hierarki klaster pada ruang metrik. Di sini rantai graf sembarang dibahas dan ongkosnya banyak warna.

## Masalah Penelitian

Misalkan graf fuzzy memiliki taraf keanggotaan $\alpha_1>\dots>\alpha_m$. Potongannya membentuk rantai $G_1\subseteq\dots\subseteq G_m$ pada himpunan titik yang sama. Tulis $\chi_j=\chi(G_j)$ dan $N=\chi_m$. Barisan $(\chi_1,\dots,\chi_m)$ disebut *profil*.

**Pewarnaan berjenjang** adalah barisan pewarnaan sah $c_1,\dots,c_m$, dengan $c_j$ mewarnai $G_j$ dan setiap kelas warna $c_{j+1}$ termuat dalam satu kelas warna $c_j$. Jadi, ketika konflik bertambah, kelas warna hanya boleh dipecah. Bila $c_j$ memakai $k_j$ warna, harga graf fuzzy itu adalah nilai terkecil dari
$$\max_j\frac{k_j}{\chi_j}.$$

**Contoh.** Ambil titik $(x,y)$ dengan $x\in\{1,2\}$ dan $y\in\{1,2,3,4\}$. Pada $G_1$ dua titik bertetangga bila kedua koordinatnya berbeda. Pada $G_2$ dua titik bertetangga bila $y$-nya berbeda. Maka $\chi_1=2$ dan $\chi_2=4$. Pewarnaan terbaik $G_1$ memakai $x$, sedangkan pewarnaan terbaik $G_2$ memakai $y$. Keduanya tidak serasi. Memperhalus $x$ dengan $y$ memerlukan $8$ warna pada taraf kedua, dan memakai $y$ sejak awal memerlukan $4$ warna pada taraf pertama. Keduanya berharga $2$. Harga terbaiknya $7/4$, yaitu dengan $k_1=3$ dan $k_2=7$.

**Pertanyaan utama.** Berapa harga terburuk sebagai fungsi $m$, $N$, dan profilnya? Kapan harganya tetap kecil?

## Tinjauan Literatur Singkat

Muñoz dkk. membentuk bilangan kromatik graf fuzzy dari bilangan kromatik setiap potongan, dan tiap potongan boleh diwarnai secara terpisah. Kajian tahun 2026 tentang graf fuzzy intuisionistik bipolar masih memakai maksimum atas potongan, tanpa syarat keserasian. Pada sisi lain, harga hierarki sudah dikaji untuk klaster. Arutyunova dan Röglin menentukan nilai $3+2\sqrt2$ untuk radius dan diameter, dan $4$ untuk radius diskret. Hasil itu memerlukan ruang metrik, dan yang dilonggarkan ialah ongkosnya, bukan banyak klasternya. Kerangka Lin dkk. memberi harga konstan bila solusi dapat digabungkan dengan ongkos terkendali. Mengelompokkan data menjadi klaster paling sedikit dengan batas diameter setara dengan pewarnaan graf, tetapi hanya untuk satu ambang. Pewarnaan graf dinamis menukar banyak warna dengan banyak perubahan warna, dan titik boleh berpindah kelas. Jadi satu kelompok kajian memiliki rantai graf tanpa syarat keserasian, sedangkan kelompok lain memiliki syarat hierarki tetapi bergantung pada ketaksamaan segitiga. Pewarnaan rantai graf sembarang yang wajib saling memperhalus berada di antara keduanya.

## Celah Riset

Pada artikel yang diperiksa, pewarnaan semua potongan yang saling memperhalus belum dibahas, begitu pula perbandingan banyak warnanya dengan optimum tiap potongan. Pengaruh banyak taraf dan profil bilangan kromatik terhadap harganya juga tidak ditemukan.

## Artikel Terdekat

- [Muñoz, Ortuño, Ramírez, dan Yáñez (2005), Coloring Fuzzy Graphs](https://doi.org/10.1016/j.omega.2004.04.006): bilangan kromatik fuzzy dari tiap potongan. Keserasian antarpotongan tidak disyaratkan, dan pewarnaan pada contoh lampu lalu lintasnya memang tidak saling memperhalus.
- [Tesgera Tolasa dkk. (2026), Chromatic Number of Bipolar Intuitionistic Fuzzy Graphs](https://f1000research.com/articles/15-1437/v3): bilangan kromatik sebagai maksimum atas graf taraf. Syarat penghalusan tidak ditemukan pada bagian yang dibaca.
- [Arutyunova dan Röglin (2025), The Price of Hierarchical Clustering](https://link.springer.com/article/10.1007/s00453-025-01327-7): nilai tepat harga hierarki pada ruang metrik. Banyak klaster dibatasi dan ongkosnya dilonggarkan, sedangkan di sini ambangnya tetap dan banyak kelasnya yang dilonggarkan.
- [Lin, Nagarajan, Rajaraman, dan Williamson (2010): A General Approach for Incremental Approximation and Hierarchical Clustering](https://doi.org/10.1137/070698257): kerangka umum berharga konstan. Harga pewarnaan tidak terbatas, jadi syarat kerangka itu tidak dipenuhi oleh pewarnaan.
- [Clustering to the Fewest Clusters Under Intra-Cluster Dissimilarity Constraints (2021)](https://arxiv.org/pdf/2109.13644): kesetaraan dengan pewarnaan graf untuk satu ambang. Beberapa ambang sekaligus tidak dibahas.
- [Barba dkk. (2017), Dynamic Graph Coloring](https://arxiv.org/pdf/1708.09080.pdf): pertukaran banyak warna dan banyak perubahan warna. Titik boleh pindah kelas, dan urutan graf tidak diketahui sejak awal.
- [Cook (2015), Nested Colourings of Graphs](https://ajc-new.maths.uq.edu.au/pdf/62/ajc_v62_p100.pdf): istilahnya mirip, tetapi objeknya satu graf dengan lingkungan titik yang tersarang. Karena itu nama "berjenjang" dipakai di sini.

## Kontribusi yang Ditargetkan

- **Utama:** harga terburuk untuk $m$ taraf dengan $\chi_m=N$ adalah $(1+o(1))\dfrac{N}{1+m(N^{1/m}-1)}$, seragam untuk semua $m$. Untuk $m$ tetap nilainya $(\frac1m+o(1))N^{1-1/m}$. Tanpa batas banyak taraf nilainya $(1+o(1))N/\ln N$.
- **Utama:** rumus untuk setiap profil dengan $\chi_1\ge2$. Harga terburuknya berada di antara $(1-o(1))\Phi$ dan $(1+\frac1{\chi_1}+o(1))\Phi$, dengan $\Phi=N\big/\big(\chi_1+\sum_{j\ge2}(\frac{\chi_j}{\chi_{j-1}}-1)\big)$. Batas atasnya berlaku bila $\Phi\to\infty$.
- **Utama:** nilai asimtotik tepat untuk setiap profil tiga taraf. Untuk $\chi_1=a$ tetap dan $\chi_2/\sqrt N\to y$, harganya $(c_a(y)+o(1))\sqrt N$ dengan rumus tertutup $c_a(y)$. Untuk semua profil tiga taraf berlaku $(1-o(1))\Phi\le P\le(R_3+o(1))\Phi$ dengan $R_3=1+\frac{\sqrt3-1}{3(\sqrt3+1)}\approx1.0893$, dan kedua konstanta tajam.
- **Utama:** satu rantai graf hasil kali adalah kasus terburuk untuk setiap profil, sehingga harga per profil menjadi masalah pada satu graf berhingga.
- **Tambahan:** kelas berharga kecil. Harganya kurang dari $2$ untuk relasi ekuivalensi fuzzy. Harganya $O(\min\{m,\log N\})$ untuk potongan kordal dengan urutan eliminasi bersama dan untuk graf ambang jarak berdimensi pengganda terbatas.
- **Minimum:** rumus untuk $m$ taraf, nilai eksak untuk dua taraf, dan pewarnaan serakah pada kelas terstruktur.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Dua taraf, eksak.* Misalkan $\chi_1=a$ dan $\chi_2=n$. Untuk $0\le t<n-a$ selalu ada pewarnaan berjenjang dengan $k_1\le a+t$ dan $k_2\le t+a(n-t)$, dan ada graf yang membuatnya tidak dapat diperbaiki. Harga terburuk atas semua $a$ adalah $(\frac12+o(1))\sqrt n$.
2. *Batas atas umum.* Misalkan $C_j$ pewarnaan optimum $G_j$. Kelas-kelas $C_m$ dibagi menjadi $m$ kelompok. Titik pada kelompok $i$ memakai $C_{i-1}$ sebelum taraf $i$, lalu perhalusan bersama $C_{i-1}\wedge C_m$ mulai taraf $i$. Ukuran kelompok yang sebanding dengan $\frac{\chi_i}{\chi_{i-1}}-1$ menyeimbangkan harga pada semua taraf.
3. *Batas bawah umum.* Ambil $V=\prod_i[n_i]$. Pada $G_j$ dua titik bertetangga bila koordinat ke-$i$ berbeda untuk semua $i\ge j$, sehingga $\chi_j=n_j$. Gagasan kuncinya adalah *bagian utama* setiap kelas, yaitu nilai koordinat terakhir yang paling banyak muncul. Bagian lain dari kelas taraf $l$ berukuran paling besar $1/(n_mn_l)$. Dengan mencatat kapan suatu titik mulai menetap pada bagian utama, diperoleh
$$n_m\le k_1+\sum_{j=2}^m\frac{k_j-k_{j-1}}{n_{j-1}}.$$
Ketaksamaan ini memerlukan syarat pertumbuhan pada $n_i$, dan syarat itu dapat dipenuhi untuk setiap profil dengan membuang sebagian taraf.
4. *Relasi ekuivalensi fuzzy.* Beri titik nomor menurut pohon klaster, lalu ambil sisa pembagian nomor itu oleh pangkat dua terkecil yang tidak kurang dari $\chi_j$. Hasilnya berjenjang dan memakai kurang dari $2\chi_j$ warna.
5. *Urutan bersama.* Bila setiap titik memiliki paling banyak $d_j$ tetangga lebih awal pada $G_j$, pewarnaan serakah memberi $k_j<4s(d_j+1)$, dengan $s$ banyak nilai berbeda dari $\lfloor\log_2(d_j+1)\rfloor$.

6. *Skema bertingkat.* Skema kelompok pada butir 2 bukan skema terbaik untuk setiap profil. Untuk profil $(a,n,N)$, $0\le s<N$, dan $0\le t<n$ selalu ada pewarnaan berjenjang dengan $k_1\le a+t$, $k_2\le as+t+a(n-t)$, dan $k_3\le as+(N-s)(t+a(n-t))$. Titik pada $s$ kelas $C_3$ memakai $C_1$ lalu $C_1\wedge C_3$; titik lain pada $t$ kelas $C_2$ memakai $C_2$ lalu $C_2\wedge C_3$; sisanya memakai $C_1$, $C_1\wedge C_2$, lalu $C_1\wedge C_2\wedge C_3$. Pada profil $(2,2\sqrt N,N)$ skema kelompok terbaik memberi $(1+o(1))\sqrt N$, sedangkan skema bertingkat memberi $\big(\frac{7-\sqrt{17}}4+o(1)\big)\sqrt N\approx0.7192\sqrt N$.
7. *Graf hasil kali adalah kasus terburuk.* Misalkan $C_j$ pewarnaan optimum $G_j$ dan $\varphi(v)=(C_1(v),\dots,C_m(v))$. Pemetaan ini membawa setiap sisi $G_j$ ke sisi rantai hasil kali $H_j$ pada $\prod_i[\chi_i]$. Tarikan balik pewarnaan berjenjang $H$ lewat $\varphi$ tetap sah, berjenjang, dan tidak menambah kelas.
8. *Batas bawah tiga taraf.* Pada $H$ berprofil $(a,n,N)$ setiap pewarnaan berjenjang memenuhi
$$k_3\ge\Big(N-\frac{k_2}a\Big)_+\big(an-(a-1)\min\{k_1,n\}\big)-2ank_1-ak_2.$$
Gagasan kuncinya: kelas taraf 1 yang tidak termuat dalam satu nilai koordinat pertama hampir seluruhnya termuat dalam satu nilai koordinat lain, sehingga titik di luar bentuk itu terabaikan. Bentuk utamanya sama dengan skema bertingkat. Akibatnya, untuk $a$ tetap dan $n/\sqrt N\to y$, harganya $(c_a(y)+o(1))\sqrt N$ dengan $c_a(y)=\frac{ay}{y^2+a}$ bila $y^2\le a(a-1)$, dan
$$c_a(y)=\frac{y^2+a^2-a+1-\sqrt{(y^2+a^2-a+1)^2-4a(a-1)y^2}}{2(a-1)y}$$
bila $y^2>a(a-1)$. Nisbah terbesar terhadap $\Phi$ adalah $R_a=1+\frac{\sqrt a-1}{a(\sqrt a+1)}$, yang terbesar pada $a=3$. Khususnya $P(2,2\sqrt N,N)\sim\frac{7-\sqrt{17}}4\sqrt N$, sehingga batas bawah lama $\frac23\sqrt N$ tidak tajam.

**Yang berbantuan komputer.** Untuk relasi ekuivalensi fuzzy, ukuran klaster $(2,3,5,10)$ memaksa harga $6/5$. Pada konstruksi butir 3 dengan profil $(2,4,8)$, harganya berada di antara $9/4$ dan $3$.

**Yang hanya teruji secara komputasi.** Ketaksamaan pada butir 3 tidak dilanggar pada $7020$ rantai acak. Skema bertingkat dibangun pada 600 rantai graf acak berukuran 40 titik tanpa pelanggaran. Struktur kelas pada butir 8 diperiksa pada 1500 pewarnaan acak, dan minimum skema yang dihitung langsung pada $N=10^{12}$ cocok dengan $R_a$ sampai tiga desimal untuk $a=2,3,4,5$. Batas atas untuk setiap profil diperiksa dengan aritmetika eksak pada sekitar $12$ ribu kasus dengan $N\le10^{64}$ dan $m\le60$. Kekonvergenan ke rumus asimtotik lambat, sehingga rumus itu belum akurat untuk $N$ kecil.

**Dugaan yang gugur.** Harga relasi ekuivalensi fuzzy tidak selalu $1$. Skema kelompok juga tidak selalu optimal menurut profil.

## Rencana Pembuktian dan Komputasi

1. Tulis ulang bukti untuk dua taraf dan untuk $m$ taraf. Pilih satu alur batas bawah, yaitu bagian utama, karena alur itu mencakup semua hasil asimtotik.
2. Perluas skema bertingkat ke $m\ge4$ sebagai program linear atas riwayat tipe kelas. Keluarannya batas atas di bawah faktor $1+\frac1{\chi_1}$ untuk semua $m$.
3. Perluas batas bawah butir 8 ke $m\ge4$ dengan membuktikan bahwa kelas yang bukan bintang terabaikan pada setiap taraf. Titik keputusan: bila dua sesi kerja tidak memberi bentuk umum, naskah memuat nilai tepat untuk $m\le3$ dan selang $[R_3,\frac32]$ untuk supremum nisbahnya.
4. Tentukan konstanta untuk relasi ekuivalensi fuzzy, yang kini berada pada $[6/5,2]$. Gantilah pemecahan label menjadi dua dengan pemecahan bertahap. Titik keputusan: bila syarat pasangan taraf tidak cukup, laporkan selang dan nilai kecilnya.
5. Selidiki apakah logaritma pada kelas terstruktur memang perlu, dimulai dari graf selang yang ujung kanannya memanjang.
6. Uji pada data jadwal ujian baku berbobot konflik. Bandingkan skema kelompok, pewarnaan serakah bersama, dan pewarnaan terpisah per taraf. Laporkan harga nyata, termasuk kasus yang merugikan.
7. Susun naskah beserta kode pemeriksanya.

## Relevansi Penerapan

Pada penjadwalan ujian, sisi menyatakan konflik antarmata kuliah dan derajatnya menyatakan berat konflik. Jadwal ringkas hanya memisahkan konflik berat. Bila tersedia slot tambahan, konflik yang lebih ringan ikut dipisahkan. Pewarnaan berjenjang memastikan pengetatan itu cukup dilakukan dengan memecah slot, sehingga dua ujian yang sudah dipisahkan tidak pernah digabungkan kembali. Harga pada kasus terburuk menunjukkan bahwa keluwesan ini dapat mahal pada konflik sembarang. Pada data yang terstruktur, misalnya konflik karena jarak, ongkosnya jauh lebih kecil.

## Risiko dan Jalan Mundur

- **Bukti pendek.** Penelaah dapat menilai tiap hasil terlalu singkat. Karena itu rumus untuk setiap profil dan kelas terstruktur dimuat bersama.
- **Rumus asimtotik.** Nilai eksak untuk $m\ge3$ dan $N$ kecil belum diketahui. Naskah dapat memuat tabel nilai kecil.
- **Konstanta per profil untuk $m\ge4$ mungkin tetap terbuka.** Artikel masih memuat rumus kasus terburuk yang tepat secara asimtotik untuk semua $m$ dan nilai tepat semua profil tiga taraf.
- **Pendahulu dengan nama lain.** Istilah *refining colorings*, *price of hierarchy*, *nested partitions*, dan *clique partition* sudah ditelusuri. Pencarian perlu diulang sebelum naskah dikirim.
- **Kaitan fuzzy tampak tempelan.** Hasilnya berlaku untuk setiap rantai graf. Naskah perlu menunjukkan bahwa potongan-$\alpha$ menghasilkan semua rantai seperti itu.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Berapa konstanta tepat untuk setiap profil dengan $m\ge4$? Supremum nisbah $P/\Phi$ atas semua $m$ diketahui berada pada $[R_3,\frac32]$.
- Apakah harga relasi ekuivalensi fuzzy selalu di bawah suatu konstanta yang kurang dari $2$?
- Apakah harga graf ambang jarak di bidang terbatas oleh konstanta?
- Seberapa sukar menghampiri harga satu graf fuzzy bila pewarnaan optimum tiap potongannya sudah diketahui?

## Riwayat Revisi

- 2026-12-26: Ide dicatat setelah bukti utama ditelaah ulang dan pencarian literatur diulang.
- 2026-12-26: Ditambahkan skema bertingkat, kasus terburuk berupa graf hasil kali, dan nilai asimtotik tepat semua profil tiga taraf, setelah ketiganya ditelaah ulang dan pencarian pendahulu diulang.
