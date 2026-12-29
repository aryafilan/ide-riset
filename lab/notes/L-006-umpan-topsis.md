# L-006: Siapa yang Dapat Dimenangkan dengan Menambah Alternatif Umpan pada TOPSIS

- **Asal:** gagasan baru, berdekatan dengan PB-001 (kestabilan peringkat fuzzy TOPSIS) dan L-001 (ketahanan terhadap bobot).
- **Tahap:** Tampil sebagai RS-0006. Teorema 1 sampai 4, 1', 6 sampai 9, 11, serta Proposisi 5 dan 10 lolos telaah. Teorema 12 (versi fuzzy) lolos telaah dan siap ditambahkan pada kurasi berikutnya. Proposisi 13, Teorema 14, dan Proposisi 15 lolos telaah dengan perbaikan kecil. Teorema 16, 17, dan Proposisi 18 lolos telaah. Teorema 17', 19, dan 20 lolos telaah; Teorema 20 menggantikan Teorema 19 pada RS-0006 sejak kurasi 2026-12-29 pukul 05.32 WIB.
- **Sesi:** 2026-12-27 pukul 14.32 WIB (penyusun); 2026-12-27 pukul 17.32 WIB (penguji Teorema 1 sampai 3, penyusun Teorema 1', Proposisi 5, dan Teorema 4); 2026-12-27 pukul 20.32 WIB (penguji Teorema 1', Proposisi 5, dan Teorema 4; penyusun Teorema 6 dan 7); 2026-12-27 pukul 23.32 WIB (penguji Teorema 6 dan 7; penyusun Teorema 8, 9, dan Proposisi 10); 2026-12-28 pukul 02.32 WIB (penguji Teorema 8, 9, dan Proposisi 10; penyusun Teorema 11 dan uji data terbit); 2026-12-28 pukul 05.32 WIB (penguji Teorema 11, kurasi, penyusun Teorema 12); 2026-12-28 pukul 08.32 WIB (penguji Teorema 12, penyusun Proposisi 13, Teorema 14, dan Proposisi 15); 2026-12-28 pukul 11.32 WIB (penguji Proposisi 13, Teorema 14, dan Proposisi 15; penyusun Teorema 16, 17, dan Proposisi 18); 2026-12-28 pukul 14.32 WIB (penguji Teorema 16, 17, dan Proposisi 18; penyusun Teorema 17' dan 19).

## Masalah

TOPSIS menormalkan setiap kriteria memakai nilai terbesar dan terkecil pada himpunan alternatif. Menambah alternatif *umpan* menggeser kedua nilai itu, sehingga peringkat alternatif asli dapat berbalik (*rank reversal*). Contohnya penawaran pengiring pada tender. Gejala ini sudah lama dikenal, tetapi artikel yang diperiksa hanya memberi contoh, simulasi, atau syarat untuk satu pasangan.

**Pertanyaan.** Untuk data dan bobot tertentu, alternatif mana yang dapat dijadikan pemenang dengan menambah umpan? Seberapa sukar memutuskannya?

## Ketentuan

- Alternatif $x_1,\dots,x_m\in\mathbb R^n$, semua kriteria bertipe manfaat (kriteria biaya dibalik tandanya), bobot $w_j>0$.
- $m_j=\min_i x_{ij}<M_j=\max_i x_{ij}$. Sesudah umpan ditambahkan, rentangnya $[l_j,u_j]$ dengan $l_j\le m_j$ dan $u_j\ge M_j$. Umpan hanya berpengaruh lewat $l$ dan $u$.
- Normalisasi min-maks dan jarak Euclides:
  $$N_i=\sum_j w_j^2\Big(\frac{x_{ij}-l_j}{u_j-l_j}\Big)^2,\qquad M'_i=\sum_j w_j^2\Big(\frac{u_j-x_{ij}}{u_j-l_j}\Big)^2.$$
  Kedekatan relatif naik terhadap $N_i/M'_i$, jadi peringkat ditentukan oleh nisbah itu.
- $p$ *dapat dimenangkan* bila ada umpan sehingga $p$ mengungguli semua alternatif asli lainnya secara tegas. Umpan *kalah* bila berada di bawah semua alternatif asli.

## Literatur yang Dibuka (2026-12-27)

1. [de Farias Aires dan Ferreira (2018), *The rank reversal problem in multi-criteria decision making: a literature review*](https://www.scielo.br/j/pope/a/BPwgsywPZqgctBDcfPXxczg/?lang=en&ilang=en). Hanya 3 dari 130 artikel membahas TOPSIS. Tinjauan ini tidak mencantumkan teorema umum untuk TOPSIS dan menganjurkan kajian tentang faktor yang menyebabkan pembalikan. (Terbaca 100000 dari 124428 karakter.)
2. [Shih, Shyur, dan Hu (2026), *Managing critical rank reversals in TOPSIS*](https://ord.pwr.edu.pl/assets/papers_archive/ord2026vol36no3_1.pdf). Empat skenario untuk satu pasangan ketika nilai terbesar satu kriteria berubah, pada normalisasi linear. Tidak ada aturan tentang siapa yang dapat menjadi pemenang.
3. [*Resolving Rank Reversal in TOPSIS: A Comprehensive Analysis of Distance Metrics and Normalization Methods* (Informatica)](https://www.informatica.vu.lt/journal/INFORMATICA/article/1356/text). Syarat pertidaksamaan per pasangan untuk tiga jarak, tanpa teorema bernama. (Terbaca sebagian besar.)
4. [Costa, *TOPSIS-RAD* (arXiv 2606.07253)](https://arxiv.org/pdf/2606.07253). Menetapkan batas tetap supaya pembalikan tidak terjadi; tanpa teorema.
5. [*Towards Explainable TOPSIS* (arXiv 2306.07706)](https://arxiv.org/pdf/2306.07706). Geometri rerata dan simpangan baku berbobot. Pada bagian yang terbaca, penambahan alternatif tidak dianalisis.
6. [Stilger dkk. (2017), 38 rumus skor tender](https://www.ippa.org/images/JOPP/vol17/issue-1/Article_4_Stilger-et-al.pdf). Rumus relatif membuka peluang persekongkolan lewat penawaran yang tidak berniat menang. Buktinya simulasi.
7. [*Supplier selection with rank reversal in public tenders* (2022)](https://dspace.library.uu.nl/bitstream/1874/423797/1/1_s2.0_S1478409221000832_main.pdf). Kajian empiris dengan proposisi Telgen dan Timmer.
8. [Telgen dan Timmer (2016), *Conditions for rank reversal in supplier selection*](https://research.utwente.nl/en/publications/conditions-for-rank-reversal-in-supplier-selection/). **Hanya abstrak yang terbaca.** Syarat pembalikan yang melibatkan pemenang pada skor relatif terhadap penawaran terbaik. Ini pendahulu paling berbahaya; naskahnya wajib dibaca.

Tidak terbuka: García-Cascales dan Lamata (2012), Yang (2020), artikel 2019 di Computers & Industrial Engineering, dan artikel manipulasi bobot strategis (situsnya menolak akses). Isi keempatnya tidak dipakai di sini.

**Celah.** Pada artikel yang diperiksa, pembalikan ditinjau per pasangan atau lewat simulasi. Karakterisasi alternatif yang dapat dimenangkan dan kompleksitasnya belum dibahas.

## Hasil

### Teorema 1 (karakterisasi tanpa batas domain). Lolos telaah, digantikan oleh Teorema 1'

Misalkan nilai umpan boleh sembarang bilangan real dan $n\ge2$. Untuk setiap $w>0$, pernyataan berikut setara:

1. $p$ dapat dimenangkan dengan umpan.
2. $p$ dapat dimenangkan dengan **dua** umpan yang keduanya kalah dari semua alternatif asli.
3. Ada $\alpha,\beta\in\mathbb R^n_{\ge0}$ sehingga $p$ adalah pemaksimum tunggal, di antara alternatif asli, dari
   $$F(x)=\sum_j\big(\beta_jx_j-\alpha_j(M_j-x_j)^2\big).$$
4. Tidak ada bobot peluang $\lambda$ pada alternatif selain $p$ dengan, untuk setiap $j$,
   $$\sum_i\lambda_ix_{ij}\ge x_{pj}\quad\text{dan}\quad\sum_i\lambda_i(M_j-x_{ij})^2\le(M_j-x_{pj})^2.$$

Butir 3 adalah program linear dengan $2n$ peubah dan $m-1$ kendala.

**Bukti.**

*(1 ke 3)* Misalkan $c=N_p/M'_p$. (Bila $M'_p=0$, maka $p$ bernilai terbesar pada semua kriteria dan butir 3 jelas, dengan $\alpha=0$ dan $\beta>0$.) Fungsi
$$F_c(x)=\sum_j\frac{w_j^2}{(u_j-l_j)^2}\big[(x_j-l_j)^2-c(u_j-x_j)^2\big]$$
memenuhi $F_c(x_p)=0>F_c(x_i)$ untuk $i\ne p$. Setiap sukunya kuadratik dan tidak turun pada $[l_j,u_j]$, sebab turunannya sebanding dengan $(x-l_j)+c(u_j-x)\ge0$. Koefisien kuadratnya bertanda $1-c$ pada semua $j$.
- Bila $c\ge1$, setiap suku cekung. Dengan $\alpha_j=(c-1)w_j^2/(u_j-l_j)^2$ dan $\beta_j$ sama dengan turunan di $M_j$ (tidak negatif), $F_c$ berbentuk seperti butir 3 ditambah konstanta.
- Bila $c<1$, $F_c$ cembung. Ambil $\beta=\nabla F_c(x_p)\ge0$. Dari kecembungan, $\beta\cdot(x_i-x_p)\le F_c(x_i)-F_c(x_p)<0$. Jadi butir 3 berlaku dengan $\alpha=0$.

*(3 ke 2)* Banyak alternatif berhingga dan keunggulan $p$ tegas, jadi $\alpha_j$ boleh ditambah sedikit sehingga semuanya positif. Lengkapkan kuadrat: $F(x)=-\sum_j\alpha_j(u_j-x_j)^2+\text{konstanta}$ dengan $u_j=M_j+\beta_j/(2\alpha_j)\ge M_j$. Ambil $l_j=u_j-Tw_j/\sqrt{\alpha_j}$ dengan $T$ besar. Maka $M'_i=T^{-2}\sum_j\alpha_j(u_j-x_{ij})^2$, sedangkan $N_i\to\sum_jw_j^2$ untuk semua $i$. Jadi untuk $T$ cukup besar, $p$ unggul tegas. Bagi kriteria menjadi dua bagian tak kosong $A$ dan $B$. Umpan pertama bernilai $u$ pada $A$ dan $l$ pada $B$; umpan kedua sebaliknya. Keduanya mewujudkan rentang $[l,u]$. Setiap umpan memiliki $M'\ge\min_jw_j^2$, sehingga nisbahnya terbatas, sedangkan nisbah setiap alternatif asli menuju tak hingga. Jadi kedua umpan kalah.

*(2 ke 1)* Jelas.

*(3 setara 4)* Alternatif teorema (Gordan–Ville) untuk sistem $\sum_j\beta_j(x_{pj}-x_{ij})+\alpha_j[(M_j-x_{ij})^2-(M_j-x_{pj})^2]>0$ dengan $\alpha,\beta\ge0$. $\square$

### Akibat 2. Lolos telaah

1. **Bobot tidak melindungi.** Himpunan alternatif yang dapat dimenangkan sama untuk semua bobot positif.
2. **Setiap pasangan yang tidak saling mendominasi dapat dibalik.** Untuk dua alternatif, butir 3 berlaku begitu ada satu kriteria yang mengunggulkan $p$. Bobot dapat membuatnya sukar terlihat, tetapi tidak mencegahnya.
3. **Umpan lebih kuat daripada manipulasi bobot.** Bila $p$ menang untuk suatu bobot positif tanpa umpan, maka $p$ dapat dimenangkan dengan umpan pada bobot mana pun. Kebalikannya salah: pada $p=(3,3)$, $(0,10)$, $(10,0)$, alternatif $p$ dapat dimenangkan dengan umpan, tetapi tidak dengan bobot. Nisbah $p$ selalu $9/49$, sedangkan salah satu lainnya selalu paling sedikit $1$.
4. **Tidak terdominasi tidak cukup.** Pada contoh yang sama dengan $p=(t,t)$ dan $0<t<5$, $p$ dapat dimenangkan tepat bila $(10-t)^2<50$, yaitu $t>10-\sqrt{50}\approx2.93$. Dengan $\lambda=(\frac12,\frac12)$, rerata kekurangan kuadratnya $50$.
5. **Himpunan $k$ teratas.** Dengan alasan yang sama, $S$ dapat menjadi $k$ teratas tepat bila suatu $F$ pada kerucut cekung di atas, atau pada kerucut cembung $\sum_j(\beta_jx_j+\alpha_j(x_j-m_j)^2)$, memisahkan $S$ dari sisanya. Untuk $k>1$ kerucut cembung tidak dapat dibuang dengan alasan garis singgung.

### Teorema 3 (kesukaran pada domain berbatas). Lolos telaah

Bila nilai umpan pada kriteria $j$ harus berada pada $[L_j,U_j]$, memutuskan apakah $p$ dapat dimenangkan adalah **NP-hard kuat**. Ini berlaku pula bila hanya satu umpan dipakai dan umpan itu harus kalah.

**Bukti.** Reduksi dari himpunan bebas berukuran $k$ pada graf $G$ dengan $n$ titik. Misalkan $\varepsilon=\frac1{1000n}$ dan $\eta=\frac1{100}$.

*Kriteria.* Dua kriteria dasar berbobot $1$ dengan domain $[0,1]$. Untuk setiap titik $v$ ada satu kriteria berbobot $\varepsilon$ dengan nilai asli berentang $[0,1]$ dan domain $[0,2]$. Jadi yang bebas hanya $u_v\in[1,2]$. Tulis $s_v=1/u_v\in[\frac12,1]$.

*Alternatif.* $p$ bernilai $(\frac23,\frac23)$ pada kriteria dasar dan $\frac12$ pada semua kriteria titik. Dua alternatif bantu bernilai $(1,0)$ dan $(0,1)$ pada kriteria dasar, serta $1$ dan $0$ pada semua kriteria titik; nisbahnya sekitar $1$, sedangkan nisbah $p$ sekitar $4$, jadi keduanya selalu kalah. Alternatif kendala $i$ bernilai $(\frac23+\frac{\varepsilon^2r_i}4,\frac23)$ pada kriteria dasar dan $x_{iv}$ pada kriteria titik.

*Linearisasi.* Dengan $N_0=\frac89$, $M_0=\frac29$, dan $\varphi(y)=y^2-4(1-y)^2$, diperoleh
$$\frac{N_pM'_i-N_iM'_p}{M_0\varepsilon^2}=\sum_v\big[\varphi(\tfrac{s_v}2)-\varphi(x_{iv}s_v)\big]-r_i+E,\qquad|E|\le21\,\varepsilon^2n^2<3\cdot10^{-5}.$$
Untuk $x=0$ sukunya $\frac12g_0(s)$ dengan $g_0=8s-\frac32s^2$. Untuk $x=\frac34$ sukunya $-\frac14g_1(s)$ dengan $g_1=8s-\frac{15}4s^2$.

*Kendala.* Misalkan $G_0$ dan $G_1$ nilai $\sum g_0$ dan $\sum g_1$ ketika tepat $k$ titik memiliki $s=1$ dan sisanya $s=\frac12$.
- Alternatif $A$ ($x=0$ pada semua titik): $\frac12\sum g_0(s_v)\ge\frac12G_0-\eta$.
- Alternatif $B$ ($x=\frac34$ pada semua titik): $\frac14\sum g_1(s_v)\le\frac14G_1+\eta$.
- Untuk setiap sisi $ab$ ($x=\frac34$ pada $a$ dan $b$, $\frac12$ pada lainnya): $g_1(s_a)+g_1(s_b)\le g_1(1)+g_1(\frac12)+\frac25$.

*Ya ke ya.* Himpunan bebas $S$ dengan $|S|=k$ memberi $s_v=1$ pada $S$ dan $\frac12$ di luarnya. Semua kendala terpenuhi dengan sela paling sedikit $\eta$ atau $0.1$. Umpan bernilai $0$ pada kriteria dasar dan $u_v$ pada kriteria titik memiliki $N\le n\varepsilon^2$, jadi kalah.

*Menang ke ya.* Dengan $\mu=\frac{2.875}{1.1875}$, bentuk $g_0-\mu g_1$ sama di $s=\frac12$ dan $s=1$, dan koefisien kuadratnya $\frac{15}4\mu-\frac32>7.57$. Maka kendala $A$ dan $B$ memberi
$$7.57\sum_v(s_v-\tfrac12)(1-s_v)\le(2+4\mu)\eta',\qquad\eta'=\eta+3\cdot10^{-5}.$$
Akibatnya jumlah jarak $s_v$ ke $\{\frac12,1\}$ paling besar $0.062$. Karena $|g_1'|\le4.25$ dan $|g_0'|\le6.5$ pada $[\frac12,1]$, sedangkan $g_1(1)-g_1(\frac12)=1.1875$ dan $g_0(1)-g_0(\frac12)=2.875$, banyak titik dengan $s_v$ dekat $1$ tepat $k$. Bila kedua ujung sisi $ab$ dekat $1$, maka $g_1(s_a)+g_1(s_b)\ge8.5-0.27>7.72$, bertentangan dengan kendala sisi. Jadi titik-titik itu himpunan bebas. Semua bilangan berpembilang dan berpenyebut polinomial. $\square$

**Arti.** Kesukaran bukan berasal dari banyak umpan, melainkan dari ikatan antara lebar rentang dan bobot efektif $w_j/(u_j-l_j)$. Tanpa batas domain, ikatan itu lenyap pada limit dan masalahnya menjadi program linear.

## Hasil Uji

| Kode (`lab/code/L-006/`) | Yang diperiksa | Hasil |
| --- | --- | --- |
| `umpan_bebas.py 1` | 150 data acak, $m\le8$, $n\le4$; 680 alternatif tak terdominasi | LP cekung layak pada 644; konstruksi dua umpan berhasil pada semuanya dan umpannya selalu kalah |
| sama | 300000 pasang rentang acak | 0 pemenang yang melanggar butir 3 |
| sama | menang lewat bobot saja (pindai 41 nilai $c$) | 528, semuanya termasuk 644; LP linear 538 |
| `reduksi_domain.py` | semua graf dengan 2 sampai 5 titik dan semua $k$, aritmetika rasional | 130 instance "ya" menang; pada 100 instance "tidak" pencarian lokal tidak menemukan penyangkal (margin terbaik $-0.077$) |
| `peringkat_penuh.py` | peringkat penuh yang tercapai lewat umpan acak | lihat bagian berikut |

## Hal yang Gagal

- **Dugaan awal: setiap peringkat penuh yang dapat dicapai diinduksi oleh satu $F$.** Tidak ada penyangkal pada $m=4$ (untuk $m=3$ benar secara langsung, dengan $c$ milik alternatif tengah), tetapi **gugur** pada $m=6$, $n=2$. Data $(9,1),(0,9),(6,6),(4,10),(0,11),(3,4)$ dengan rentang $[-\frac15,\frac{52}5]\times[-\frac{39}5,\frac{56}5]$ memberi urutan $3,1,4,5,2,6$ (urutannya diperiksa eksak), sedangkan margin LP ternormalkan paling besar $-\frac1{11}$ pada kedua kerucut (numerik). Jadi Akibat 2 butir 5 tidak meluas begitu saja ke peringkat penuh.
- Reduksi pertama dengan $c<1$ tidak berjalan: arah kecembungannya membuat nilai tengah justru disukai. Pilihan $c=4$ membalik arah itu.
- Kerucut cembung semula ditulis sebagai program linear kedua. Uji menunjukkan hasilnya selalu sama dengan LP linear, dan alasan garis singgung menjelaskannya.

## Dugaan dan Pertanyaan Terbuka

- **Q.1 (sedikit alternatif).** Pada domain berbatas dengan $m$ tetap, apakah masalahnya NP-hard lemah dan memiliki skema hampiran penuh? **Dugaan 1:** ya untuk $m=2$. Belum ada bukti maupun uji.
- **Q.2 (domain sepihak; terjawab oleh Proposisi 5 dan Teorema 4, menunggu telaah).** Harga dapat dinaikkan tanpa batas, tetapi mutu terbatas. Teorema 3 memakai domain berhingga. Apakah kesukaran bertahan bila setiap kriteria hanya terbatas pada satu sisi?
- **Q.3 (normalisasi vektor).** Umpan juga mengubah norma kolom. Bila data tak negatif, $l_j\ge0$ membatasi kerucut. Seperti apa karakterisasinya?
- **Q.4 (geseran terkecil; didefinisikan sebagai radius umpan, lihat Teorema 6 sampai 9 dan 11).** Berapa rentang terkecil yang membuat $p$ menang? Ini dapat menjadi ukuran ketahanan terhadap umpan, sejajar dengan radius bobot pada L-001.
- **Q.5 (fuzzy).** Pada fuzzy TOPSIS dengan bilangan segitiga dan jarak titik, setiap kriteria menjadi tiga koordinat dengan rentang bersama. Teorema 1 perlu kerucut dengan $\alpha_j$ dan $\beta_j$ yang dipakai bersama oleh ketiga koordinat. Tampaknya langsung, belum diperiksa.
- **Q.6 (peringkat penuh).** Kompleksitas memutuskan apakah suatu peringkat penuh dapat dicapai.

## Rencana

1. Telaah Teorema 1 sampai 3 oleh sesi lain; baca Telgen dan Timmer (2016). **Titik keputusan:** bila mereka sudah mengarakterisasi pemenang untuk skor tak linear, sisakan Teorema 3 dan Q.4.
2. Selesaikan versi fuzzy (Q.5) dan normalisasi vektor (Q.3).
3. Q.1: algoritma untuk domain berbatas, misalnya pemrograman dinamis pada nilai $(N,M')$ yang dibulatkan. Bandingkan dengan solver taklinear.
4. Q.4: definisikan radius umpan dan hitung pada data terbit, termasuk data tender. **Titik keputusan:** bila hampir semua pemenang mudah digeser dengan rentang wajar, itulah pesan utamanya; bila tidak, laporkan seberapa kebal data nyata.
5. Tulis naskah: karakterisasi, kesukaran, algoritma, ukuran ketahanan, dan data.

**Kontribusi minimum:** Teorema 1 beserta sertifikat campurannya, dan Teorema 3. **Jalan mundur:** bila Q.1 dan Q.3 buntu, naskah memuat keduanya ditambah versi fuzzy dan uji data.

## Risiko

- Bukti Teorema 1 pendek. Bobot ilmiah naskah bergantung pada Teorema 3, algoritma, dan ukuran ketahanan.
- Pembalikan peringkat adalah kritik lama terhadap TOPSIS. Naskah harus menonjolkan siapa yang dapat menang dan seberapa sukar, bukan sekadar bahwa pembalikan ada.
- Umpan pada Teorema 1 dapat bernilai sangat ekstrem sehingga mudah dikenali. Karena itu Q.4 penting bagi arti praktisnya.
- Hasil ini menjelaskan kerentanan. Naskah sebaiknya menyertakan anjuran pencegahan, yaitu menetapkan rentang acuan sebelum alternatif masuk.

## Telaah dan Penguatan (2026-12-27 pukul 17.32 WIB, sesi penguji)

### Teorema 1, Akibat 2, dan Teorema 3 (lolos)

- *Teorema 1, kasus $c<1$ dan $M'_p=0$.* Benar. Bila $M'_p=0$, setiap alternatif lain yang kalah tegas memiliki satu kriteria di bawah $p$, jadi $\beta>0$ memisahkannya. Butir 3 ke 2 benar: selisih $N_i$ berorde $1/T$, sedangkan urutan $M'_i$ tetap.
- *Akibat 2.* Butir 5 benar untuk kedua kerucut.
- *Teorema 3.* Linearisasi, $g_0$, $g_1$, $\mu=2.875/1.1875$, koefisien $7.579$, jumlah jarak $\le0.0619$, dan hitungan $k$ dihitung ulang dan benar. Batas $|E|\le21\varepsilon^2n^2$ longgar; hitungan kasar sesi ini memberi sekitar $11\varepsilon^2n^2$. Kode lama diulang dengan hasil sama.
- *Kelemahan yang ditemukan.* Butir 3 dan 4 Teorema 1 berlebihan. Menurut Jensen, syarat kedua pada butir 4 sudah mengakibatkan syarat pertama: $(M_j-\sum_i\lambda_ix_{ij})^2\le\sum_i\lambda_i(M_j-x_{ij})^2\le(M_j-x_{pj})^2$. Jadi $\beta$ tidak perlu, dan umpan tidak perlu menaikkan nilai terbesar. Ini menghasilkan bentuk yang lebih kuat dan bukti yang lebih pendek di bawah.

### Teorema 1' (satu umpan cukup, semua $q\ge1$). Terbukti, lolos telaah

Ganti pangkat $2$ dengan $q\ge1$: $N_i=\sum_jw_j^q\big(\frac{x_{ij}-l_j}{u_j-l_j}\big)^q$ dan $M'_i=\sum_jw_j^q\big(\frac{u_j-x_{ij}}{u_j-l_j}\big)^q$. Peringkat ditentukan oleh $N_i/M'_i$. Untuk setiap $w>0$ dan $n\ge1$, pernyataan berikut setara:

1. $p$ dapat dimenangkan dengan umpan.
2. $p$ dapat dimenangkan dengan **satu** umpan yang tidak lebih baik daripada alternatif asli mana pun pada semua kriteria.
3. Ada $\alpha\in\mathbb R^n_{\ge0}$ sehingga $p$ peminimum tunggal, di antara alternatif asli, dari $\sum_j\alpha_j(M_j-x_j)^q$.
4. Tidak ada bobot peluang $\lambda$ pada alternatif selain $p$ dengan $\sum_i\lambda_i(M_j-x_{ij})^q\le(M_j-x_{pj})^q$ untuk setiap $j$.

*Bukti.*

*(1 ke 3)* Tulis $z=(M_j-x)^q$, $t=z^{1/q}$, $D=M_j-l_j$, dan $d=u_j-M_j\ge0$. Untuk $c\ge0$, suku ke-$j$ dari $N-cM'$ sebanding dengan
$$G(z)=(D-t)^q-c\,(t+d)^q,\qquad G'(z)=-\Big(\frac Dt-1\Big)^{q-1}-c\Big(1+\frac dt\Big)^{q-1}.$$
$G'$ tidak positif dan tidak turun terhadap $t$, jadi $G$ **cembung dan tidak naik terhadap $z$ untuk setiap $c\ge0$**. Tidak perlu pemisahan kasus. Ambil $c=N_p/M'_p$ dan $\alpha_j$ sama dengan $-G'(z_{pj})$ kali konstanta positif sukunya. Garis singgung memberi $\sum_j\alpha_j(z_{ij}-z_{pj})\ge-\big[(N_i-cM'_i)-(N_p-cM'_p)\big]>0$. Bila $z_{pj}=0$, turunannya dapat tak hingga; karena datanya berhingga dan $G$ tidak naik, ganti dengan $\alpha_j$ yang cukup besar. Bila $M'_p=0$, semua $z_{pj}=0$ dan $\alpha=(1,\dots,1)$ cukup.

*(3 ke 2)* Tambah $\alpha$ sedikit supaya semuanya positif. Ambil $u=M$ dan $l_j=M_j-Tw_j\alpha_j^{-1/q}$. Maka $M'_i=T^{-q}\sum_j\alpha_jz_{ij}$, sedangkan $N_i\to\sum_jw_j^q$. Untuk $T$ besar $p$ unggul tegas. Satu umpan bernilai $l$ mewujudkan rentang itu; $N$-nya $0$, jadi ia di urutan terakhir.

*(3 setara 4)* Alternatif Gordan–Ville. $\square$

**Arti.**

- *Hubungan dengan pemrograman kompromi.* Himpunan yang dapat dimenangkan adalah himpunan alternatif yang terdekat ke titik ideal untuk **suatu** bobot, yaitu solusi kompromi $L_q$ dengan bobot bebas. Umpan jelek menghapus pengaruh titik ideal negatif dan sekaligus mengganti bobot pilihan pengambil keputusan dengan bobot pilihan pembuat umpan.
- *Umpan tak masuk akal sudah cukup.* Umpannya terdominasi oleh semua alternatif asli. Aturan yang melarang umpan terlalu bagus tidak menolong; yang perlu dijaga adalah **nilai terburuk**.
- *Atap tidak berpengaruh.* Lihat Proposisi 5.

### Proposisi 5 (kasus mudah). Terbukti, lolos telaah

1. *Lantai bebas.* Bila $L_j=-\infty$ untuk semua $j$, himpunan yang dapat dimenangkan sama untuk setiap pilihan atap $U_j\ge M_j$, dan keputusannya satu program linear dengan $n$ peubah. (Teorema 1' memakai $u=M$.)
2. *$q=1$.* Pada domain kotak mana pun, keputusannya program linear. Untuk $q=1$ berlaku $N_i+M'_i=\sum_jw_j$, jadi $p$ menang tepat bila $\sum_jw_js_j(x_{pj}-x_{ij})>0$ untuk semua $i\ne p$, dengan $s_j=1/(u_j-l_j)$ yang bebas mengisi selang $\big[\frac1{U_j-L_j},\frac1{M_j-m_j}\big]$ (ujung kiri $0$ dan terbuka bila domainnya tak terbatas).

### Teorema 4 (lantai terikat, atap bebas, $q=2$). Terbukti, lolos telaah

*Bila semua nilai harus tak negatif dan tidak ada batas atas, memutuskan apakah $p$ dapat dimenangkan tetap NP-hard kuat. Ini berlaku pula untuk satu umpan yang harus kalah.*

Jadi yang menentukan kesukaran adalah lantainya. Domain $[0,\infty)$ adalah domain wajar untuk data tak negatif.

*Bukti.* Pakai reduksi Teorema 3 dengan $\varepsilon=10^{-6}n^{-2}$, $\eta=\frac1{100}$, dan domain $[0,\infty)$ pada semua kriteria. Data asli sudah memuat nilai $0$ dan $1$ pada setiap kriteria, jadi $l=0$ dan $s_j=1/u_j\in(0,1]$ bebas, termasuk pada dua kriteria dasar. Tambahkan dua kelompok alternatif.

*Jangkar.* Dengan $\sigma=\varepsilon^2n$, jangkar bernilai $(\frac{38}{39}-\sigma,\frac6{13}-\sigma)$ dan cerminnya pada kriteria dasar, serta $\frac12$ pada semua kriteria titik (sama dengan $p$). Tulis $S_1=s_1+s_2$ dan $S_2=s_1^2+s_2^2$ untuk kriteria dasar, $c=N_p/M'_p$, dan $f=\frac{208}{1521}$. Tanpa $\sigma$, jumlah $N-cM'$ kedua jangkar ialah $f\,[2(1-c)S_2+\frac32cS_1]$ untuk setiap $c$. Tanpa kriteria titik, nilai ini tepat
$$f\cdot\frac{9\,S_2\,(2-S_1)}{9-6S_1+2S_2}\ \ge0,\qquad\text{nol hanya bila }s_1=s_2=1.$$
Penyebutnya $\frac92M'_p>0$. Jadi begitu atap kriteria dasar dinaikkan, salah satu jangkar mengalahkan $p$. Dengan $\sigma$ dan kriteria titik:

- *Bila $S_1\ge\frac12$:* $S_2\ge\frac18$ dan penyebutnya paling besar $9$, jadi jumlah itu paling sedikit $\frac f8(2-S_1)$. Kriteria titik mengubah $c$ paling banyak $19.2\varepsilon^2n$ dan geseran $\sigma$ mengubah jumlah paling banyak $33\varepsilon^2n$. Kemenangan $p$ memaksa $2-S_1<2100\,\varepsilon^2n$.
- *Bila $S_1<\frac12$:* $2S_2<S_1$, jadi jumlahnya paling sedikit $f(2S_2+\frac12cS_1)$, sedangkan pengaruh $\sigma$ paling besar $(4S_2+8cS_1)\sigma$ ditambah suku berorde $\sigma^2(1+c)S_2$. Jadi $p$ kalah.

*Penjaga.* Untuk setiap titik $v$, satu alternatif dengan $x=0$ pada $v$, $\frac12$ pada titik lain, dan syarat $\frac12g_0(s_v)\ge\frac12g_0(\frac12)-\eta_2$ dengan $\eta_2=\frac1{1000n}$. Karena $g_0'\ge6.5$ pada $[0,\frac12]$, ini memaksa $s_v\ge\frac12-\frac{4\cdot10^{-4}}n$.

*Galat.* Bila $2-S_1<2100\varepsilon^2n$, maka $c$ bergeser dari $4$ dan bentuk linear Teorema 3 berubah paling banyak $|E|\le5\cdot10^5\varepsilon^2n^2\le5\cdot10^{-7}n^{-2}$, jauh di bawah $\eta_2$ dan $\eta$.

*Ya ke ya.* Ambil $s=1$ pada kriteria dasar dan solusi Teorema 3. Setiap jangkar kalah karena geseran $\sigma$ menurunkan nilainya paling sedikit $4\sigma$, sedangkan pengaruh kriteria titik paling besar $0.78\sigma$. Penjaga kalah dengan sela paling sedikit $\eta_2$. Umpan bernilai $0$ pada kriteria dasar dan $u_v$ pada kriteria titik tetap di urutan terakhir.

*Menang ke ya.* Jangkar dan penjaga mengembalikan keadaan Teorema 3, kecuali $s_v$ boleh sedikit di bawah $\frac12$. Akibatnya $\sum_v(s_v-\frac12)(1-s_v)$ kehilangan paling banyak $2\cdot10^{-4}$, dan jumlah jarak ke $\{\frac12,1\}$ paling besar $0.0632$. Hitungan $k$ tetap: $1.1875(k'-k)\le0.31$ dan $2.875(k'-k)\ge-0.44$. Sisi yang kedua ujungnya dekat $1$ memberi paling sedikit $8.23>7.72$. $\square$

### Peta kesukaran sesudah sesi ini

| Domain umpan | $q=1$ | $q=2$ |
| --- | --- | --- |
| Lantai bebas, atap apa pun | program linear | program linear, satu umpan (Teorema 1') |
| Lantai terikat, atap bebas | program linear | NP-hard kuat (Teorema 4) |
| Lantai dan atap terikat | program linear | NP-hard kuat (Teorema 3) |

Belum tercakup: campuran kriteria berlantai bebas dan terikat, $1<q\ne2$ pada lantai terikat, dan keanggotaan NP.

### Uji

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `satu_umpan.py 1`, `2`, `3` | $q\in\{1,1.5,2,3\}$, 100 data per $q$ dan per benih; konstruksi satu umpan diperiksa eksak untuk $q$ bulat | konstruksi tidak pernah gagal; 1200000 rentang acak tanpa pelanggaran butir 3 |
| `atap_bebas.py` | identitas jangkar (simbolik); 1380 uji jangkar; semua graf 2 sampai 5 titik dan semua $k$ | identitas benar; $p$ menang hanya bila $2-S_1\le4.97\,\varepsilon^2n$ (bukti: $2100$); 130 instance "ya" menang, 100 instance "tidak" tanpa penyangkal |

Pencarian pada instance "tidak" dilakukan dengan kriteria dasar di $s=1$ saja; rentang dasar lain hanya diuji lewat uji jangkar.

### Pendahulu yang diperiksa

- [Telgen dan Schotanus (2010), *Supplier selection requires full transparency*](https://ris.utwente.nl/ws/files/6160610/supplier.pdf): bila tidak ada penawaran yang didominasi oleh kombinasi konveks, setiap pemasok dapat dimenangkan dengan memilih kemiringan skor, baik mutlak maupun relatif. Contoh penambahan penawar berharga sangat rendah ada, tanpa teorema. Yang dimanipulasi di sana adalah **skor**, bukan daftar alternatif. Ini analog terdekat bagi syarat konveks pada butir 4 dan wajib dikutip. (Tahun terbit belum dicatat dari halaman; periksa sebelum mengutip.)
- [Menton, *Normalized Range Voting Broadly Resists Control*](https://arxiv.org/pdf/1005.5698): pemungutan suara dengan penormalan rentang; menambah calon dari **daftar yang diberikan** NP-hard (reduksi dari himpunan pemukul). Pemilih berperan seperti kriteria dan skornya linear. Di sini umpannya bebas dibuat, dan untuk skor linear ($q=1$) masalahnya justru mudah. Pendahulu penting dari sisi kompleksitas.
- [Opricovic dan Tzeng (2004), perbandingan VIKOR dan TOPSIS](https://ir.lib.nycu.edu.tw/bitstream/11536/26562/1/000220346300012.pdf): pemenang TOPSIS tidak selalu yang terdekat ke titik ideal; metrik $L_p$ berasal dari pemrograman kompromi. Teorema 1' melengkapi pengamatan itu: dengan umpan, pemenang yang mungkin tepat yang terdekat untuk suatu bobot.
- [Gearhart (1979), *Compromise solutions and estimation of the noninferior set*](https://link.springer.com/doi/10.1007/BF00933599) (abstrak): hubungan solusi kompromi dengan himpunan tak terdominasi. Tidak ada umpan.
- [Wang dan Rangaiah, bab tentang metode bertipe acuan](https://arxiv.org/pdf/2508.16087): menyebut bahwa pembalikan dapat terjadi; tanpa teorema.

Lima kelompok istilah dicari: *dominated alternative rank reversal*, *decoy* dan *range normalization*, *relative scoring phantom bid*, *compromise programming*, serta *control by adding candidates*. Pada artikel yang diperiksa, karakterisasi alternatif yang dapat dimenangkan dengan umpan bebas pada TOPSIS dan kompleksitasnya belum dibahas.

**Masih tertutup:** naskah Telgen dan Timmer (2016). Empat jalur dicoba pada sesi ini: dua halaman gagal dibuka, satu mengalihkan ke situs lain yang tidak diikuti, dan halaman universitas hanya memuat abstrak. Artikel Liu dkk. tentang manipulasi bobot strategis kembali menolak akses.

### Penilaian penguji

- Teorema 1' lebih bersih daripada versi lama, tetapi buktinya sangat pendek. Sendirian, ia lebih mirip catatan singkat.
- Bersama Teorema 4, gagasan ini memiliki pesan yang tajam: lantai domain menentukan mudah atau sukarnya manipulasi. Bagian itu tidak mengikuti teorema terbit yang diperiksa.
- Yang kurang: algoritma untuk kasus sukar, ukuran ketahanan (Q.4) beserta data, dan pembacaan Telgen dan Timmer (2016). **Belum Matang.**

### Hal yang gagal

- Dugaan awal bahwa sisi atap dan lantai setangkup gugur: pencerminan menukar $N$ dan $M'$, sehingga pemenang menjadi yang terakhir.
- Uji pertama Teorema 1' untuk $q=3$ melaporkan 75 pelanggaran. Semuanya ternyata akibat toleransi LP: $p$ bernilai terbesar pada satu kriteria sehingga $\alpha$ yang diperlukan sangat timpang. Kode kini memeriksa kasus seperti itu dengan sertifikat rasional, dan ke-75-nya sah.

## Telaah Kedua dan Radius Umpan (2026-12-27 pukul 20.32 WIB)

### Teorema 1', Proposisi 5, dan Teorema 4 (lolos)

Semua langkah dihitung ulang dengan tangan dan kedua kode lama diulang dengan hasil yang sama.

- *Teorema 1'.* Rumus $G'$, kecembungan $G$ terhadap $z$, kasus $z_{pj}=0$, dan kasus $M'_p=0$ benar. Untuk $z_{pj}=0$ cukup diambil $\alpha_j=\max_i\frac{G_j(0)-G_j(z_{ij})}{z_{ij}}$ atas $i$ dengan $z_{ij}>0$.
- *Proposisi 5.* Benar.
- *Teorema 4, jangkar.* Dari $a+b-\frac43=\frac4{39}$ dan $a^2+b^2-\frac89=2f$ diperoleh bentuk pada catatan. Penyebutnya berada di antara $1$ dan $9$. Konstanta $19.2$ benar ($4.25\cdot4.5\approx19.1$). Pada $S_1\ge\frac12$, pengaruh $\sigma$ paling besar sekitar $32\sigma$ dan pengaruh $c$ sekitar $2.7\varepsilon^2n$. Jumlahnya di bawah $35\varepsilon^2n$, sedangkan yang diizinkan $2100\cdot\frac f8\approx35.9$. Jadi angka $33$ sebaiknya dibaca $35$; kesimpulannya tetap.
- *Teorema 4, galat dan penjaga.* Hitungan kasar memberi galat sekitar $4\cdot10^4\varepsilon^2n^2$, di bawah $5\cdot10^5\varepsilon^2n^2$. Penjaga memberi $\frac12-s_v\le3.1\cdot10^{-4}/n$.

### Radius umpan

Kelemahan Teorema 1' ialah umpannya boleh sangat ekstrem. Ukuran berikut membatasinya.

Tulis $t_{ij}=\frac{M_j-x_{ij}}{M_j-m_j}\in[0,1]$ (kekurangan ternormalkan). Umpan yang tidak lebih baik daripada siapa pun menurunkan lantai menjadi $l_j=m_j-\rho_j(M_j-m_j)$. Dengan $s_j=\frac1{1+\rho_j}$,
$$N_i=\sum_jw_j^2(1-s_jt_{ij})^2,\qquad M'_i=\sum_jw_j^2s_j^2t_{ij}^2.$$

**Definisi.** *Radius umpan* $\rho^*(p)$ adalah infimum semua $\rho\ge0$ sehingga $p$ dapat dimenangkan dengan $0\le\rho_j\le\rho$ untuk semua $j$. Jadi $\rho^*=0.5$ berarti cukup satu penawaran yang pada setiap kriteria paling jauh setengah lebar rentang di bawah nilai terburuk. Menurut Teorema 1', $\rho^*(p)<\infty$ dapat diputuskan dengan program linear.

### Teorema 6 (radius umpan sukar). Terbukti untuk $\rho=1$, lolos telaah, diperkuat oleh Teorema 8

*Memutuskan apakah $p$ dapat dimenangkan dengan satu umpan yang melebarkan setiap rentang paling banyak dua kali ($\rho_j\le1$) adalah NP-hard kuat.* Semua kriteria mendapat batas yang sama; tidak ada kriteria yang dikunci.

*Bukti.* Reduksi dari himpunan bebas berukuran $k$ pada graf dengan $n$ titik. Peubahnya $s_j\in[\frac12,1]$. Pakai dua kriteria dasar berbobot $1$ dan $n$ kriteria titik berbobot $\varepsilon=\frac{10^{-6}}n$.

*Alternatif.* $p$ bernilai $t=(0,\frac12)$ pada kriteria dasar dan $\frac12$ pada kriteria titik. Bila $s=(1,1)$ pada kriteria dasar, nisbah $p$ di sana $c=5$. Untuk $i\ne p$, tulis $\kappa=c-1$, $d=t_i-t_p$, dan $e=t_i^2-t_p^2$. Maka
$$(N_i-cM'_i)-(N_p-cM'_p)=-\sum_jw_j^2\big(2s_jd_{ij}+\kappa s_j^2e_{ij}\big),$$
dan $p$ mengungguli $i$ tepat bila nilai ini negatif.

*Jangkar.* Ambil $q=(\frac{52}{12041},\frac{6003}{12041})$, yang memenuhi $q_1+2q_1^2+q_2+2q_2^2=1$. Tanpa kriteria titik $\kappa=4(2-s_2)/s_2^2$, dan selisih untuk $q$ ialah
$$F(s_1,s_2)=-2s_1q_1+2s_2(\tfrac12-q_2)+4(2-s_2)(\tfrac14-q_2^2)-4(2-s_2)\frac{s_1^2}{s_2^2}q_1^2,\qquad F(1,1)=0.$$
$F$ turun terhadap $s_1$ dengan laju paling sedikit $2q_1$. Selain itu
$$\frac{\partial F}{\partial s_2}(1,s_2)=-2q_2(1-2q_2)+\frac{4q_1^2(4-s_2)}{s_2^3}\le-2q_2(1-2q_2)+112q_1^2<-8\cdot10^{-4}.$$
Jadi $F\ge0.0086(1-s_1)+0.0008(1-s_2)$ pada seluruh $[\frac12,1]^2$. Jangkar bernilai $(q_1,q_2+\varepsilon^2n)$ dan $\frac12$ pada kriteria titik. Kriteria titik menggeser $c$ paling banyak $416\varepsilon^2n$, dan $|\sum s^2e|<0.0015$; geseran $\varepsilon^2n$ mengubah nilainya paling banyak $8.1\varepsilon^2n$. Jadi kemenangan $p$ memaksa $2-s_1-s_2\le1.1\cdot10^4\varepsilon^2n$. Sebaliknya, pada $s_1=s_2=1$ jangkar kalah, sebab geserannya menurunkan nilai sekitar $6\varepsilon^2n$, sedangkan pengaruh kriteria titik di bawah $0.04\varepsilon^2n$.

*Kendala.* Alternatif bernilai $(0,\frac12-\frac{\varepsilon^2r}6)$ pada kriteria dasar menambahkan $\varepsilon^2r$. Pada kriteria titik, $t=0$ memberi $h_0$ dan $t=1$ memberi $-h_1$, dengan $h_0(s)=s+s^2$ dan $h_1(s)=s+3s^2$; $t=\frac12$ memberi nol. Misalkan $H_0$ dan $H_1$ nilai $\sum h_0$ dan $\sum h_1$ bila tepat $k$ titik memiliki $s=1$ dan sisanya $\frac12$, serta $\eta=\frac1{1000}$. Kendalanya:
- $A$ ($t=0$ pada semua titik): $\sum h_0(s_v)<H_0+\eta$.
- $B$ ($t=1$ pada semua titik): $\sum h_1(s_v)>H_1-\eta$.
- Sisi $ab$ ($t=0$ pada $a,b$): $h_0(s_a)+h_0(s_b)<3.05$.

Dua alternatif bantu bernilai $(1,0)$ dan $(0,1)$ pada kriteria dasar serta $1$ pada semua kriteria titik; nisbahnya sekitar $1$ bila $s=(1,1)$. Dengan itu setiap kriteria memuat $t=0$ dan $t=1$. Galat linearisasi paling besar $2\cdot10^5\varepsilon^2n^2\le2\cdot10^{-7}$.

*Ya ke ya.* Himpunan bebas berukuran $k$ memberi $s_v=1$ di dalamnya dan $\frac12$ di luarnya. Kendala terpenuhi dengan sela $\eta$ atau $0.3$. Umpan bernilai $t_j=1/s_j$, jadi $N=0$ dan ia terakhir.

*Menang ke ya.* $h_1-2.2h_0=-0.4-0.8(s-\frac12)(1-s)$. Dari $A$ dan $B$, $\sum_v(s_v-\frac12)(1-s_v)\le4\eta'$ dengan $\eta'=\eta+2\cdot10^{-7}$. Jumlah jarak $s_v$ ke $\{\frac12,1\}$ paling besar $16\eta'<0.017$. Karena $h_0'\le3$ dan $h_1'\le7$, sedangkan $h_0(1)-h_0(\frac12)=1.25$ dan $h_1(1)-h_1(\frac12)=2.75$, banyak titik dekat $1$ tepat $k$. Dua ujung sisi yang keduanya dekat $1$ memberi paling sedikit $3.94>3.05$. $\square$

**Catatan tanda.** Pada $t=1$ berlaku $2sd+4s^2e=s+3s^2$; pada $t=0$ nilainya $-(s+s^2)$.

**Setiap $\rho>0$ tetap (sketsa).** Dengan $s_0=\frac1{1+\rho}$, koefisien kuadrat $h_1-\mu h_0$ ialah $\frac2{2+s_0}>0$ dan jangkar yang lebih dekat ke $(0,\frac12)$ tetap bekerja (titik rasional rapat pada lingkaran $(4q_1+1)^2+(4q_2+1)^2=10$). Konstantanya belum ditulis, jadi yang diklaim terbukti hanya $\rho=1$.

**Arti.** Bila umpan bebas, soalnya program linear. Bila umpan harus wajar, soalnya sukar. Jadi radius umpan pun tidak dapat dihitung cepat secara umum, kecuali $\mathrm{P}=\mathrm{NP}$.

### Teorema 7 (relaksasi hampir tepat bila kriterianya banyak). Terbukti, lolos telaah

Untuk $c\ge0$ tetap, ganti $s_j^2$ dengan $y_j$ dan syaratkan $s_j^2\le y_j\le(1+s_0)s_j-s_0$, yaitu lambung cembung kurva $(s,s^2)$ pada $[s_0,1]$. Relaksasi $R(c)$ mencari $(s,y)$ dengan
$$N_p-cM'_p\ge gW,\qquad N_i-cM'_i\le-gW\ (i\ne p),\qquad W=\sum_jw_j^2.$$

1. *Sertifikat.* Bila $R(c)$ dengan sela $g=0$ tak layak untuk setiap $c\ge0$, maka $\rho^*(p)\ge\rho$.
2. *Mutu.* Misalkan $m$ banyak alternatif. Bila $R(c)$ layak dengan
$$g>\frac{m\,|c-1|\,\max_jw_j^2}{4W}\Big(\frac\rho{1+\rho}\Big)^2,$$
maka $p$ benar-benar dapat dimenangkan dengan $\rho_j\le\rho$. Untuk bobot sama, ambangnya $\frac{m|c-1|}{4n}\big(\frac\rho{1+\rho}\big)^2$.

*Bukti.* Butir 1: kemenangan $p$ dengan $c=N_p/M'_p$ memberi titik layak $y_j=s_j^2$. (Bila $M'_p=0$, $p$ sudah terbaik pada semua kriteria.) Butir 2: vektor $\big(N_i-cM'_i\big)_i\in\mathbb R^m$ adalah jumlah $n$ suku, masing-masing pada lambung cembung satu kurva. Menurut lema Shapley–Folkman, jumlah yang sama dapat ditulis dengan paling banyak $m$ suku yang bukan titik kurva. Pada suku itu $y_j$ diganti $s_j^2$. Perubahannya paling besar $|1-c|w_j^2t^2(y_j-s_j^2)\le|1-c|w_j^2\frac{(1-s_0)^2}4$, dan $1-s_0=\frac\rho{1+\rho}$. $\square$

**Arti (kalimat pertama dikoreksi oleh Teorema 9).** Kesukaran memerlukan banyak alternatif dibandingkan banyak kriteria. Pada Teorema 6 memang $m\ge n$. Untuk $m$ tetap, $n$ besar, dan bobot merata, relaksasinya tepat secara asimtotik. Galatnya juga mengecil seperti $\rho^2$. Pada $c=1$ relaksasi selalu tepat.

### Algoritma dan uji

`radius_umpan.py` memakai $\theta=\frac c{1+c}\in[0,1]$ yang dibagi secara cabang dan batas. Pada selang $[\theta_1,\theta_2]$, syarat $p$ dinilai di $\theta_1$ dan syarat lawan di $\theta_2$; ini sah karena $(1-\theta)N-\theta M'$ turun terhadap $\theta$. Batas bawah radius berasal dari relaksasi, sedangkan batas atas berasal dari titik relaksasi yang diperbaiki secara lokal lalu diperiksa langsung. Batas bawahnya numerik (program linear titik mengambang), bukan sertifikat eksak.

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `radius_sukar.py` | identitas jangkar (simbolik), kisi $801^2$, semua graf 2 sampai 4 titik dan sebagian graf 5 titik, galat | 435 instance "ya" menang (eksak); 329 instance "tidak" tanpa penyangkal (pelanggaran terkecil $0.048$, kriteria dasar di $s=1$); galat $\le5.1\cdot10^4\varepsilon^2n^2$ |
| `periksa_radius.py` | 40 data; 8.5 juta titik $s$ di bawah batas bawah | tidak ada yang memenangkan $p$ |
| `radius_umpan.py 1 30` | peringkat kedua pada data acak, 30 data per ukuran (`radius_acak.txt`) | tabel berikut |
| `data_gaona.py` | Tabel 1 Gaona dkk. (2025), bobot sama | A2/O-D pemenang awal; radius UCT $1.75$, A2/O-S $4.05$ sampai $4.07$, BARD $4.68$ sampai $4.72$ |

| $m$ | $n$ | Tak dapat dimenangkan | Median batas bawah | Median batas atas | Celah median | Celah terbesar | Radius $\le1$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 3 | 7 dari 30 | 0.6512 | 0.6520 | 0.12% | 1.6% | 65% |
| 4 | 6 | 1 dari 30 | 0.7219 | 0.7228 | 0.16% | 0.9% | 52% |
| 4 | 12 | 0 dari 30 | 0.3604 | 0.3609 | 0.11% | 33.3% | 77% |
| 8 | 4 | 0 dari 30 | 0.7335 | 0.7344 | 0.15% | 6.0% | 57% |
| 8 | 8 | 0 dari 30 | 0.6315 | 0.6323 | 0.11% | 0.8% | 70% |
| 8 | 16 | 0 dari 30 | 0.3042 | 0.3045 | 0.09% | 0.3% | 87% |
| 15 | 6 | 0 dari 30 | 0.3461 | 0.3470 | 0.11% | 0.5% | 83% |
| 15 | 12 | 0 dari 30 | 0.2088 | 0.2090 | 0.10% | 0.2% | 97% |

Pada data acak, radius median peringkat kedua sekitar $0.2$ sampai $0.7$ (ukuran sampel kecil). Celah terbesar $33\%$ muncul pada satu data; sebabnya belum diperiksa. Pada sebagian besar data, umpan yang paling banyak menggandakan rentang sudah cukup. Data Gaona dkk. jauh lebih kebal; angkanya disalin dari L-001 dan masih perlu dicocokkan dengan PDF.

### Pencarian ulang

- [*Closing a 17-Year Gap* (arXiv 2508.00129)](https://arxiv.org/pdf/2508.00129): alat uji pembalikan peringkat untuk 27 rangkaian metode, termasuk TOPSIS. Gangguannya diacak. Tidak ada karakterisasi pemenang, hasil kesukaran, atau ukuran perubahan terkecil.
- [Artikel tentang celah dualitas soal terpisah (arXiv 2601.19003)](https://arxiv.org/html/2601.19003v2): batas Shapley–Folkman untuk soal tak cembung terpisah dengan sedikit kendala. Teknik Teorema 7 baku dan wajib dirujuk; yang khusus di sini ialah konstanta dan pemakaiannya pada nisbah TOPSIS.
- [Ortner dkk. (2026), *Scoring and Cartel Discipline in Procurement Auctions*](https://people.bu.edu/jortner/static/scoring_cartels.pdf): skornya hanya bergantung pada penawaran sendiri, jadi tidak ada pengaruh umpan. (Terbaca 100000 dari 129905 karakter.)

Arsip arXiv 1712.08559 tidak terbuka karena izin tidak terjawab. Telgen dan Timmer (2016) tetap belum terbaca.

### Hal yang gagal

- Jangkar gaya Teorema 4 (dua cermin di sekitar $p$ yang setangkup) tidak dapat dipakai bila yang bergerak lantainya: kecembungan $t^2$ memberi tanda yang salah. Jalan keluarnya ialah $p$ yang tidak setangkup, $(0,\frac12)$, dengan satu jangkar.
- Versi pertama algoritma berhenti pada lebar selang $\theta$ sebesar $10^{-3}$. Akibatnya batas bawah longgar (celah sampai $46\%$). Dengan lebar $10^{-6}$, celah mediannya sekitar $0.1\%$.

### Penilaian

Dengan Teorema 6 dan 7, gagasan ini memuat karakterisasi, peta kesukaran, ukuran ketahanan, dan algoritma berbatas. Syarat menuju Matang: telaah Teorema 6 dan 7 oleh sesi lain, serta keputusan tentang Telgen dan Timmer (2016).

## Telaah Ketiga, Ketakterhampiran, dan Pembulatan Acak (2026-12-27 pukul 23.32 WIB)

### Teorema 6 dan 7 (lolos)

Semua langkah dihitung ulang dengan tangan, dan `radius_sukar.py` diulang dengan hasil sama.

- *Teorema 6, jangkar.* Rumus $F$, turunannya, dan batas $-8\cdot10^{-4}$ benar. Konstanta $416$ longgar: karena $\delta N$ dan $\delta M'$ bertanda sama, geseran $c$ paling besar $128\varepsilon^2n$. Konstanta $8.1$ benar. Jumlahnya di bawah $8.8\varepsilon^2n$, jadi $2-s_1-s_2\le1.1\cdot10^4\varepsilon^2n$.
- *Teorema 6, galat.* Turunan $\kappa$ di dekat $s_2=1$ ialah $-12$. Kriteria titik memberi sekitar $10^5\varepsilon^2n^2$ dan kriteria dasar sekitar $4.4\cdot10^4\varepsilon^2n^2$, di bawah $2\cdot10^5\varepsilon^2n^2$.
- *Teorema 6, hitungan $k$ dan sisi.* Benar.
- *Batas pernyataan.* Radius didefinisikan untuk umpan yang hanya menurunkan lantai. Pernyataan Teorema 6 harus dibaca begitu. Umpan yang juga menaikkan nilai terbesar secara terbatas belum dibahas (Q.7).
- *Teorema 7.* Arah ketaksamaan dan pemakaian lema Shapley–Folkman benar. Keunggulan $p$ tegas karena $N_p-cM'_p>0>N_i-cM'_i$.

### Teorema 8 (radius umpan tidak dapat dihampiri). Terbukti, lolos telaah, diperkuat oleh Teorema 11

*Untuk setiap bilangan rasional tetap $\rho_0>0$ dan setiap polinomial $R(n)\ge\rho_0$, membedakan $\rho^*(p)\le\rho_0$ dari $\rho^*(p)>R(n)$ adalah NP-hard kuat.* Akibatnya tidak ada algoritma polinomial yang menghampiri $\rho^*$ dalam faktor polinomial apa pun, kecuali $\mathrm P=\mathrm{NP}$. Teorema 6 untuk setiap $\rho>0$ tetap menjadi akibatnya.

*Gagasan kunci.* Kendala titik dan jangkar dapat menahan $s$ dengan sendirinya. Batas $R$ yang sangat longgar pun tidak menolong instance "tidak".

*Bukti.* Reduksi dari himpunan bebas berukuran $k$ pada graf dengan $n\ge2$ titik. Tulis $\sigma=\frac1{1+\rho_0}$, $\tau=\frac1{1+R}\le\sigma$, dan $D=1-\sigma$. Peubahnya $s\in[\tau,1]$. Susunan kriteria, $p$, $h_0$, $h_1$, dan $F$ sama seperti pada Teorema 6. Ambil
$$z=\frac1{\lceil90/\tau^3\rceil},\quad q_1=\frac{z(3-z)}{2(1+z^2)},\quad q_2=\frac12-\frac{z(1+3z)}{2(1+z^2)},\quad \eta=\frac{D^2}{200},\quad \varepsilon=\frac1{\lceil400n^2/(z\tau D)\rceil}.$$
Berlaku $q_1+2q_1^2+q_2+2q_2^2=1$ untuk setiap $z$. (Jangkar lama ialah $z=\frac1{347}$.)

*Jangkar.* $F(1,1)=0$ dan $F$ turun terhadap $s_1$ dengan laju paling sedikit $2q_1\ge2z$. Karena $q_1\le\frac32z$, $1-2q_2\ge z$, dan $2q_2\ge0.9$,
$$\frac{\partial F}{\partial s_2}(1,s_2)\le-0.9z+\frac{16q_1^2}{\tau^3}\le-0.9z+\frac{36z^2}{\tau^3}\le-\frac z2.$$
Jadi $F\ge\frac z2(2-s_1-s_2)$ pada seluruh $[\tau,1]^2$. Jangkarnya $(q_1,q_2+x)$ dengan $x=\varepsilon^2n$, dan $\frac12$ pada kriteria titik. Kriteria titik menggeser $c$ paling banyak $8x/\tau^4$ dan dikalikan $|\sum s^2e|\le2z$, jadi pengaruhnya di bawah $0.2x/\tau$. Geseran $x$ berpengaruh paling banyak $12x$. Bila $p$ menang, maka
$$2-s_1-s_2\le\Lambda:=\frac{26\,\varepsilon^2n}{z\tau}.$$
Pada $s_1=s_2=1$ jangkar kalah: geserannya menurunkan nilai paling sedikit $2x$, sedangkan pengaruh kriteria titik paling besar $5x\cdot2z<0.12x$.

*Kendala.* Seperti pada Teorema 6, alternatif $(0,\frac12-\frac{\varepsilon^2r}6)$ menghasilkan kendala tentang $h_0$ dan $h_1$. Untuk $|r|\le4n$, galat linearisasinya paling besar $E=21\Lambda n<\eta/n$. Kendalanya:
- $A$: $\sum h_0(s_v)<H_0+\eta$, dan $B$: $\sum h_1(s_v)>H_1-\eta$. $H_0$ dan $H_1$ dihitung dengan $k$ titik di $1$ dan sisanya di $\sigma$.
- **$L_v$ untuk setiap titik (baru)**: $t=1$ pada $v$ dan $\frac12$ pada yang lain, yaitu $h_1(s_v)>h_1(\sigma)-\frac\eta n$. Kendala ini menahan $s_v$ dari bawah tanpa bantuan $R$.
- Sisi $ab$: $h_0(s_a)+h_0(s_b)<h_0(1)+h_0(\sigma)+D$.

Dua alternatif bantu sama seperti sebelumnya.

*Ya ke $\rho^*\le\rho_0$.* Himpunan bebas berukuran $k$ memberi $s_v=1$ di dalamnya, $\sigma$ di luarnya, dan $s_1=s_2=1$. Semua kendala terpenuhi dengan sela paling sedikit $\eta/n>E$.

*Menang dengan $\rho\le R$ ke ya.* Dari $L_v$ dan $h_1'\ge1$, $s_v\ge\sigma-2\eta/n$. Dengan $\mu=\frac{4+3\sigma}{2+\sigma}$ berlaku
$$h_1-\mu h_0=\text{konstanta}-\tfrac2{2+\sigma}(s-\sigma)(1-s).$$
Dari $A$ dan $B$, $\sum_v(s_v-\sigma)(1-s_v)\le7.5\eta$. Bagian negatifnya paling besar $2\eta$, jadi jumlah jarak $s_v$ ke $\{\sigma,1\}$ paling besar $\frac{21\eta}D<0.11D$. Karena $h_0'\le3$, $h_1'\le7$, $h_0(1)-h_0(\sigma)\ge2D$, dan $h_1(1)-h_1(\sigma)\ge4D$, banyak titik dekat $1$ tepat $k$. Dua ujung sisi yang keduanya dekat $1$ memberi paling sedikit $4-0.33D$, sedangkan batasnya $4-(1+\sigma)D$; bertentangan. Jadi titik-titik itu himpunan bebas.

Untuk $R$ polinomial semua bilangan berpembilang dan berpenyebut polinomial. Dengan $R=2^{\mathrm{poly}(n)}$ bukti yang sama memberi NP-hard biasa. $\square$

### Teorema 9 (versi bersela dapat diselesaikan). Terbukti, lolos telaah

Untuk $\theta\in[0,1]$ tulis $\Phi_i=(1-\theta)N_i-\theta M'_i$. *Sela* kemenangan $p$ ialah nilai terbesar $g$ sehingga untuk suatu $\theta$ berlaku $\Phi_p\ge gW$ dan $\Phi_i\le-gW$ untuk semua $i\ne p$. Misalkan $\Delta=\frac\rho{1+\rho}$, $k=\min(n,m-1)$, dan $S$ jumlah $k$ nilai terbesar dari $w_j^4$.

*Bila $p$ dapat dimenangkan dengan $\rho_j\le\rho$ dan sela $g$, maka untuk setiap $\zeta>0$ algoritma deterministik berwaktu polinomial dalam $m,n,1/\zeta$ menemukan umpan dengan $\rho_j\le\rho$ dan sela paling sedikit*
$$g-\zeta-\frac{\Delta\sqrt{2S\ln m}}W.$$
Untuk bobot sama, kerugiannya paling besar $\zeta+\Delta\sqrt{2\ln m/n}$.

*Bukti.* Bagi $\theta$ dan $s$ menjadi kisi. Karena $(1-st)^2+s^2t^2\le1$, turunan $\Phi_i$ terhadap $\theta$ paling besar $W$. Suku $f=(1-\theta)(1-st)^2-\theta s^2t^2$ tidak naik terhadap $s$ dan $|f'|\le2$. Jadi kisi berukuran $O(1/\zeta)$ merugikan paling banyak $\zeta W$. Untuk setiap $\theta$ pada kisi, selesaikan program linear yang memilih satu sebaran peluang atas nilai kisi $s_j$ untuk setiap $j$ dan memaksimumkan sela. Penyelesaian dasarnya memiliki paling banyak $n+m$ peubah basis, termasuk sela, jadi paling banyak $k$ kriteria yang sebarannya pecahan. Pilih nilai tiap kriteria secara acak dan saling bebas menurut sebaran itu. Rentang suku ke-$j$ paling besar $2\Delta w_j^2$. Ketaksamaan Hoeffding dan batas gabungan untuk $m$ kendala memberi kerugian $\Delta\sqrt{2S\ln m}$. Harapan bersyarat dengan penaksir Hoeffding menghilangkan keacakannya; sisa pembulatan numeriknya masuk ke $\zeta$. $\square$

**Arti (bagian tentang bobot timpang dikoreksi oleh Teorema 11).** Teorema 8 dan 9 berpasangan. Radius tepat tidak dapat dihampiri sama sekali, tetapi kesukarannya hidup pada sela yang sangat tipis dan bobot yang sangat timpang. Bila bobot merata dan $\ln m=o(n)$, setiap kemenangan bersela tetap dapat ditemukan. Ini mengoreksi tafsir Teorema 7: syaratnya bukan $m\ll n$, melainkan cukup $\ln m\ll n$. Teorema 7 tetap lebih tajam untuk $m$ kecil karena galatnya berorde $\Delta^2m/n$.

### Proposisi 10 (pembanding: skor aditif mudah). Terbukti, lolos telaah

*Pada penjumlahan berbobot dengan normalisasi min-maks, radius umpan dihitung oleh dua program linear.* Selisih skor $p$ dan $i$ ialah $\sum_jw_js_j(t_{ij}-t_{pj})$, linear dalam $s$. Maka $\frac1{1+\rho^*}$ adalah supremum $\sigma$ dengan $\sigma\le s_j\le1$ dan semua selisih positif. Kelayakan tegas diperiksa lebih dahulu dengan satu program linear lain yang memaksimumkan sela; bila layak, supremum itu sama dengan maksimum pada versi tak tegas karena himpunannya cembung. $\square$

Jadi kesukaran pada Teorema 8 berasal dari nisbah jarak TOPSIS, bukan dari normalisasi min-maks saja.

### Uji

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `radius_hampiran.py` (`.txt`) | identitas jangkar (simbolik); $F/(\frac z2(2-s_1-s_2))$ pada kisi untuk $R=1,3,10,100$ | identitas benar; nisbah terkecil $1.76$ (yang diperlukan $1$) |
| sama | semua graf 2 sampai 4 titik, lima pasangan $(\rho_0,R)$ sampai $(1,1000)$ | 185 instance "ya" menang (eksak, rasional); pada 115 instance "tidak" pencarian lokal atas kendala yang dilinearkan tidak menemukan penyangkal (pelanggaran terkecil $0.13D^2$, sedangkan $\eta=0.005D^2$) |
| sama | galat linearisasi terhadap $21\Lambda n$ | paling besar $0.35$ dari batas |
| `pembulatan_acak.py` (`.txt`) | 144 data acak, bobot sama, $m\le60$, $n\le80$, $\rho\in\{\frac14,1\}$ | batas Teorema 9 tidak pernah dilanggar; sela positif bertahan sesudah pembulatan pada 125 dari 131 data; kriteria pecahan paling banyak 8 |

Pada uji Teorema 9, kerugian terbesar per ukuran data tidak melebihi seperempat batasnya.

### Pencarian ulang

- [Telgen dan Schotanus, *Supplier selection requires full transparency*](https://ris.utwente.nl/ws/files/6160610/supplier.pdf). **Pendahulu yang wajib dirujuk.** Teorema 3 mereka: penawar mana pun dapat dimenangkan lewat pilihan *gradien* skor relatif, dengan anggapan tidak ada dominasi cembung. Skornya linear, yang diubah adalah aturan skor, bukan penawaran umpan, dan tidak ada kompleksitas maupun TOPSIS. Akibat 2 butir 1 (bobot tidak melindungi) sejiwa dengan Teorema 1 mereka, jadi kebaruannya jangan dilebihkan. (Rumus pada hasil ekstraksi rusak; yang terbaca hanya pernyataannya.)
- [Menton, *Normalized Range Voting Broadly Resists Control*](https://arxiv.org/pdf/1005.5698). Normalisasi min-maks per pemilih, dan kendali dengan menambah kandidat adalah NP-hard. Kandidat tambahannya **dipilih dari daftar yang diberikan**, bukan dirancang bebas, dan skornya aditif. Proposisi 10 menunjukkan bahwa versi rancang bebasnya mudah. Tidak ada radius maupun ketakterhampiran. Wajib dirujuk.
- Tiga kelompok istilah lain (kompleksitas umpan, margin kemenangan, karakterisasi lewat program linear) tidak memunculkan pendahulu. Halaman CORE untuk Telgen dan Timmer (2016) gagal dibuka, jadi naskah itu tetap belum terbaca.

### Penilaian gerbang

Syarat 1 sampai 6 dinilai terpenuhi untuk Teorema 1', 3, 4, 6, dan 7, jadi gagasan naik ke **Matang**. Telgen dan Timmer (2016) membahas skor relatif terhadap penawaran terbaik; dari abstraknya, naskah itu dapat mendahului sebagian semangat Teorema 1', tetapi tidak menyentuh kesukaran atau radius. Risiko ini harus disebut bila ditampilkan. Teorema 8, 9, dan Proposisi 10 ditelaah sesi lain sebelum ikut ditampilkan.

## Telaah Keempat, Bobot Sama, dan Data Terbit (2026-12-28 pukul 02.32 WIB)

### Teorema 8, 9, dan Proposisi 10 (lolos)

Semua langkah dihitung ulang dengan tangan, dan `radius_hampiran.py` diulang dengan hasil sama.

- *Teorema 8.* Rumus jangkar, batas turunan $-\frac z2$, $\Lambda$, kendala $L_v$, $\mu$, hitungan $k$, dan kendala sisi benar. Galat linearisasinya sekitar $11.1\Lambda n$ ditambah suku kecil, jadi $21\Lambda n$ longgar. Dua perbaikan kecil:
  - Bukti menunjukkan bahwa pada instance "tidak" $p$ tidak menang untuk $\rho\le R$, yang hanya memberi $\rho^*\ge R$. Untuk ketaksamaan tegas, pakai $R+1$ sebagai ganti $R$.
  - "Faktor polinomial" berarti polinomial dalam ukuran masukan. Panjang masukan hanya bergantung pada $\log R$, jadi $R$ dapat dipilih sesudah ukurannya dibatasi.
- *Teorema 9.* Hitungan basis benar: paling banyak $n+m-1$ peluang positif, jadi paling banyak $\min(n,m-1)$ kriteria pecahan. Rentang suku $2\Delta w_j^2$ benar karena $f$ monoton. Batas gabungan memberi jumlah tepat $1$, bukan kurang dari $1$; ini tetap cukup, karena pelanggaran tegas membuat satu suku penaksir lebih dari $1$.
- *Proposisi 10.* Benar. Kelayakan tegas adalah syarat terbuka, jadi $s_j>0$ selalu dapat dipilih.

### Teorema 11 (tetap tak terhampiri walaupun semua bobot sama). Terbukti, lolos telaah

*Teorema 8 tetap berlaku bila semua bobot kriteria sama.* Jadi untuk setiap $\rho_0>0$ rasional tetap dan setiap polinomial $R$, membedakan $\rho^*(p)\le\rho_0$ dari $\rho^*(p)>R$ adalah NP-hard kuat pada bobot sama. Ini menjawab Q.8.

*Gagasan kunci.* Bobot $\varepsilon^2$ pada kriteria titik diganti dengan $K$ salinan dari setiap kriteria dasar. Lebar setiap salinan bebas, tetapi satu jangkar cukup untuk semuanya berkat ketaksamaan Jensen. Kendala $A$ sendiri menahan pengaruh kriteria titik terhadap $c$, sehingga $K$ tidak bergantung pada $R$.

*Bukti.* Lambang $\sigma,D,z,q_1,q_2,\eta,h_0,h_1,H_0,H_1$ seperti pada Teorema 8, dengan $\tau=\frac1{1+R}$. Semua bobot $1$. Ambil
$$K=\lfloor150000\,n^3/D^2\rfloor+1,\qquad x=\frac nK,\qquad\Lambda=30x .$$
Ada $K$ salinan kriteria dasar pertama (lebar $s_{1a}$), $K$ salinan kriteria dasar kedua (lebar $s_{2a}$), dan $n$ kriteria titik (lebar $s_v$). Alternatifnya sama seperti pada Teorema 8 dan bernilai sama pada semua salinan, dengan dua perubahan: jangkar bernilai $(q_1,q_2+xz)$, dan alternatif kendala bernilai $(0,\frac12-\frac r{6K})$.

Tulis $A_1,A_2$ untuk rerata $s_{1a},s_{2a}$, $B_1,B_2$ untuk rerata kuadratnya, $P=\sum_vs_v^2$, dan $\kappa=N_p/M'_p-1$. Karena $(1-\frac s2)^2-\frac{s^2}4=1-s$, berlaku **identitas tepat**
$$\kappa\Big(B_2+\frac PK\Big)=4(2-A_2)+\frac4K\sum_v(1-s_v).\tag{1}$$

*Langkah 1: $\kappa P\le12n$.* Kendala $A$ ialah $\frac{H_0+\eta}6\,[2A_2+\kappa B_2(1+a)]>\sum_v(s_v+\frac\kappa4s_v^2)$ dengan $a=\frac{H_0+\eta}{6K}$. Dari (1), $\kappa B_2\le4(2-A_2)+4x$. Karena $H_0\le2n$, ruas kiri paling besar $2.8n$. Jadi $\kappa P\le11.2n$. Batas ini berlaku untuk semua $s\in[\tau,1]$, juga bila $B_2$ sangat kecil. Akibatnya
$$\kappa B_2=4(2-A_2)+\theta,\qquad|\theta|\le12x.\tag{2}$$

*Langkah 2: jangkar.* Tanpa $\theta$ dan geseran $xz$, selisih untuk jangkar per salinan ialah
$$-2q_1A_1+2A_2(\tfrac12-q_2)+4(2-A_2)(\tfrac14-q_2^2)-4(2-A_2)q_1^2\frac{B_1}{B_2}.$$
Dengan $B_1\le1$ dan $B_2\ge A_2^2$ (Jensen), nilainya paling sedikit $F(1,A_2)+2q_1(1-A_1)\ge\frac z2(2-A_1-A_2)$, dengan $F$ dari Teorema 8 dan $A_2\ge\tau$. Pengaruh $\theta$ paling besar $12x\big(0.52z+\frac{2.25z^2}{\tau^2}\big)\le6.6xz$, karena $z\le\frac{\tau^3}{90}$. Pengaruh geseran paling besar $8.2xz$. Jadi kemenangan $p$ memaksa $2-A_1-A_2<\Lambda$. Sebaliknya, pada $s_{1a}=s_{2a}=1$ jangkar kalah: geserannya menurunkan nilai paling sedikit $5.5xz$, sedangkan pengaruh $\theta$ paling besar $2.3xz$.

*Langkah 3: galat.* Sekarang $A_2\ge1-\Lambda$ dan $1-2\Lambda\le B_2\le1$, jadi $|\kappa-4|\le13\Lambda$. Untuk kendala dengan $|r|\le4n$, kriteria titik menyumbang galat paling besar $9.75\Lambda n$, koefisien $2A_2+\kappa B_2$ bergeser dari $6$ paling banyak $2.4\Lambda$ (sumbangan $1.6\Lambda n$), dan suku kuadrat $\kappa B_2\frac{r^2}{36K}$ paling besar $0.07\Lambda n$. Jumlahnya di bawah $11.5\Lambda n=345\frac{n^2}K\le\frac\eta{2n}$.

*Langkah 4.* Kendala $A,B,L_v$, dan sisi kembali ke bentuk pada Teorema 8 dengan galat di bawah $\frac\eta n$. Kedua arah bukti di sana berlaku tanpa perubahan. Banyak kriteria $n+2K=O(n^3)$, dan semua bilangan berpembilang dan berpenyebut polinomial dalam $n$ dan $R$. $\square$

**Arti.** Tafsir Teorema 9 perlu dikoreksi: kesukaran **bukan** akibat bobot yang timpang. Pada bobot sama pun radius tidak dapat dihampiri. Yang tersisa sebagai sumber kesukaran ialah sela yang sangat tipis, yaitu beberapa alternatif yang nilainya hampir berimpit dengan $p$. Teorema 9 dan 11 karena itu berpasangan langsung pada bobot sama: sela berorde $\sqrt{\ln m/n}$ mudah, sedangkan tanpa jaminan sela masalahnya tak terhampiri.

### Uji Teorema 11 (`bobot_sama.py`, `.txt`)

| Yang diperiksa | Hasil |
| --- | --- |
| Semua graf 2 sampai 4 titik, empat pasangan $(\rho_0,R)$ sampai $(3,10^6)$, aritmetika rasional dari definisi $N$ dan $M'$ | 148 instance "ya" menang; 92 instance "tidak" tanpa penyangkal (sela terbaik $-0.187D^2$). Pencarian "tidak" hanya memakai salinan dasar di $s=1$ |
| Langkah 1 dan 2: 60000 titik dengan salinan tak seragam, $s$ sampai $\tau=\frac1{1001}$, $K$ sampai 7500 kali lebih kecil daripada bukti | 7304 titik lolos dari jangkar dan $A$; $(2-A_1-A_2)/x\le6.51$ (batas $30$); $\kappa P/n\le8.54$ (batas $12$) |
| Langkah 3: 4000 titik | galat paling besar $0.56$ dari batas |

### Radius umpan pada data terbit (`data_terbit_radius.py`, `.txt`)

Peringkat awal dihitung ulang dengan min-maks dan jarak Euclides, jadi dapat berbeda dari peringkat pada artikelnya. Selang radius bersifat numerik; empat umpan pada dua data pertama diperiksa eksak.

| Data | Pemenang awal | Radius alternatif lain | Tidak dapat dimenangkan |
| --- | --- | --- | --- |
| Wang dan Luo, 4 alternatif, 4 kriteria | A3 | A2 $0.426$; A4 $0.495$; A1 $1.06$ | tidak ada |
| Pesawat tempur (disederhanakan dari Hwang dan Yoon), 4 alternatif, 3 kriteria | A2 | A4 $0.316$; A3 $0.445$ | A1 |
| Pemasok, 7 alternatif, 6 kriteria, bobot RECA | A | T $0.868$; D $1.37$; U $3.28$ | F, S, R |
| sama, bobot G2M | A | T $0.556$; D $0.818$; U $2.25$ | F, S, R |
| sama, bobot LOPCOW | A | D $0.074$; T $0.319$; U $1.47$ | F, S, R |

Dua hal menonjol. Pada data Wang dan Luo, **semua** alternatif dapat dimenangkan, bahkan A1 yang semula terakhir, cukup dengan satu penawaran $(24,\,29.3,\,35.51,\,37.9)$ yang terdominasi. Pada data pemasok, himpunan yang dapat dimenangkan sama untuk ketiga bobot, sesuai Teorema 1', tetapi radiusnya sangat peka terhadap bobot. Bobot LOPCOW membuat pemenangnya jatuh dengan pelebaran rentang $7.4\%$ saja, sedangkan dengan bobot RECA diperlukan $87\%$. Radius umpan jadi memberi keterangan yang tidak tampak dari kedekatan relatif.

**Sumber data** (dibuka 2026-12-28; angka dibaca dari hasil ekstraksi halaman dan perlu dicocokkan dengan PDF sebelum masuk naskah):

- [Shih, Shyur, dan Hu (2026), *Managing critical rank reversals in TOPSIS*](https://ord.pwr.edu.pl/assets/papers_archive/ord2026vol36no3_1.pdf), Tabel 1 dan 3.
- [Wang, Setiawansyah, Palupiningsih, dan Susanti (2026), *Comparative Analysis of Objective Weighting Methods and TOPSIS in Multi-Criteria Decision Making*](https://jurnal.radenfatah.ac.id/index.php/jusifo/article/download/34387/10338/119405), Tabel 1.

Dua artikel pemasok lain dibuka tetapi tidak dipakai: satu hanya memuat matriks ternormalkan tanpa jenis kriteria, dan satu tidak memuat matriksnya. Satu tautan jurnal UTHM mengalihkan ke situs lain dan tidak diikuti.

### Pencarian ulang

- [*Almost optimal manipulation of a pair of alternatives* (arXiv 2304.03060)](https://arxiv.org/pdf/2304.03060): perubahan terkecil pada matriks perbandingan berpasangan supaya dua alternatif bernilai sama. Bukan TOPSIS, tanpa umpan, dan tanpa hasil kesukaran. Berguna sebagai pembanding ukuran ketahanan.
- Pencarian tentang kompleksitas manipulasi TOPSIS dengan penambahan alternatif tidak memunculkan pendahulu.
- Telgen dan Timmer (2016): pencarian hanya menemukan halaman katalog. Naskahnya tetap belum terbaca.

### Hal yang gagal

- Versi pertama Teorema 11 membatasi pengaruh kriteria titik terhadap $c$ secara kasar, sehingga $K$ harus tumbuh seperti $n^3R^4$. Akibatnya ketakterhampiran hanya sampai pangkat pecahan dari banyak kriteria. Memakai kendala $A$ (Langkah 1) menghapus ketergantungan pada $R$.

## Telaah Kelima, Kurasi, dan Versi Fuzzy (2026-12-28 pukul 05.32 WIB)

### Teorema 11 (lolos)

Semua langkah dihitung ulang dengan tangan.

- *Identitas (1).* Benar: $N_p-M'_p=K(2-A_2)+\sum_v(1-s_v)$ dan $M'_p=\frac14(KB_2+P)$.
- *Langkah 1.* Ruas kiri paling besar $\frac{2n+\eta}6(8+\text{suku kecil})<2.8n$. Batas $\kappa B_2\le4(2-A_2)+4x$ berlaku tanpa syarat, jadi $B_2$ kecil tidak menimbulkan masalah.
- *Langkah 2.* $B_1\le1$ dan $B_2\ge A_2^2$ dipakai pada suku yang bertanda negatif, jadi arahnya benar, dan $A_2\ge\tau$. Pengaruh $\theta$ paling besar $6.54xz$ dan geseran $8.2xz$, sehingga $2-A_1-A_2<29.6x<\Lambda$. Angka $2.3xz$ pada arah sebaliknya memakai $|\theta|\le4.1x$ yang berlaku pada $s_{1a}=s_{2a}=1$, bukan $12x$. Dengan $12x$ hasilnya $6.6xz$ dan tidak cukup, jadi naskah harus menyebut batas khusus itu.
- *Langkah 3.* Jumlah galat $9.75+1.6+0.07=11.42$, dan $345n^2/K\le0.0023D^2/n<\frac\eta{2n}$.
- *Langkah 4.* Hitungan $k$, jarak ke $\{\sigma,1\}$, dan kendala sisi pada Teorema 8 tetap berlaku.

`telaah_bobot_sama.py` (`.txt`) ditulis terpisah dan mendaki untuk memaksimumkan besaran yang dibatasi, dengan tiga kelompok salinan tak seragam. Nilai terbesar: $(2-A_1-A_2)/x=5.42$ (batas $30$) dan $\kappa P/n=6.90$ (batas $12$). Pada 12 instance "tidak" yang kini juga membebaskan salinan dasar, sela terbaik tetap negatif. Sela yang hampir nol pada $R=1000$ wajar, karena sela jangkar berorde $Kz\approx10^{-4}$. `bobot_sama.py` diulang dengan hasil sama.

### Penilaian gerbang

1. *Tiga sesi, termasuk penguji:* terpenuhi (enam sesi).
2. *Pencarian ulang:* lima pencarian sesi ini tidak memunculkan pendahulu. [*Approximating Electoral Control Problems* (arXiv 2509.19279)](https://arxiv.org/pdf/2509.19279) dibuka: ketakterhampiran untuk kendali pemilihan (pluralitas, Condorcet, persetujuan), tanpa normalisasi rentang, kandidat rancangan bebas, atau TOPSIS. [Madi, Garibaldi, dan Wagner (2015)](https://core.ac.uk/download/42493906.pdf) dibuka: perbandingan dua fuzzy TOPSIS, tanpa pembalikan peringkat.
3. *Tidak langsung mengikuti teorema terbit:* terpenuhi untuk kesukaran dan radius. Karakterisasinya pendek; hal ini ditulis sebagai risiko.
4. *Kontribusi minimum:* ada.
5. *Langkah pertama:* jelas.
6. *Layak menjadi artikel:* ya, dengan bobot pada peta kesukaran, radius, dan data.

Tetap tertutup: naskah Telgen dan Timmer (halaman CORE gagal lagi), satu pracetak tentang TOPSIS yang konsisten (aturan aksesnya tidak terbaca), dan satu tinjauan teori TOPSIS (halaman gagal). Risiko pertama disebut pada RS-0006.

### Teorema 12 (versi fuzzy, menjawab Q.5). Terbukti, lolos telaah

Setiap penilaian ialah vektor $r$ koordinat, $x_{ij}=(x_{ij1},\dots,x_{ijr})$. Untuk bilangan segitiga $r=3$; untuk trapesium $r=4$. Semua koordinat pada kriteria $j$ memakai rentang bersama $[l_j,u_j]$, dan jarak kuadratnya ialah jumlah atas koordinat dan kriteria. Bobotnya tegas. Tulis $M_j,m_j$ untuk nilai terbesar dan terkecil atas semua alternatif dan koordinat, $R_j=M_j-m_j$, serta
$$T_{ij}=\sum_c(M_j-x_{ijc}),\qquad Q_{ij}=\sum_c(M_j-x_{ijc})^2.$$

*Untuk setiap $w>0$ dan umpan bernilai real, $p$ dapat dimenangkan tepat bila ada $a,b\in\mathbb R^n_{\ge0}$ sehingga $p$ peminimum tunggal, di antara alternatif asli, dari salah satu fungsi berikut:*

- **(i)** $\sum_j(b_jT_{ij}+a_jQ_{ij})$; atau
- **(ii)** $\sum_j(b_jT_{ij}-a_jQ_{ij})$ dengan $b_j\ge2R_ja_j$.

Jadi keputusannya dua program linear dengan $2n$ peubah, dan bobot tetap tidak berpengaruh. Satu umpan segitiga $(l,l,u)$ cukup.

*Bukti.* Tulis $D_j=M_j-l_j\ge R_j$, $d_j=u_j-M_j\ge0$, dan $\omega_j=w_j^2/(u_j-l_j)^2$.

*Perlu.* Bila $M'_p=0$, maka $T_p=0$, dan (i) berlaku dengan $b=1$, $a=0$. Bila tidak, ambil $c=N_p/M'_p$. Maka
$$N_i-cM'_i=\text{konstanta}-\sum_j\omega_j\big[2(D_j+cd_j)T_{ij}+(c-1)Q_{ij}\big],$$
dan nilainya $0$ di $p$ serta negatif di alternatif lain. Bila $c\ge1$, diperoleh (i). Bila $c<1$, ambil $a_j=\omega_j(1-c)$ dan $b_j=2\omega_j(D_j+cd_j)\ge2R_j\omega_j\ge2R_ja_j$, sehingga diperoleh (ii).

*Cukup, (i).* Naikkan $a$ sedikit sehingga semuanya positif. Ambil $u_j=M_j+\frac{b_j}{2a_j}$ dan $l_j=u_j-Tw_j/\sqrt{a_j}$. Maka $T^2M'_i=\sum_j(a_jQ_{ij}+b_jT_{ij})+\text{konstanta}$, sedangkan $N_i\to r\sum_jw_j^2$. Untuk $T$ besar $p$ unggul.

*Cukup, (ii).* Naikkan $a_j$ sebesar $\epsilon$ dan $b_j$ sebesar $2R_j\epsilon$. Ambil $l_j=M_j-\frac{b_j}{2a_j}\le m_j$ dan $u_j=l_j+Tw_j/\sqrt{a_j}$. Maka $T^2N_i=\text{konstanta}-\sum_j(b_jT_{ij}-a_jQ_{ij})$, sedangkan $M'_i\to r\sum_jw_j^2$. Untuk $T$ besar $p$ unggul. $\square$

**Arti.**

- *Kasus tegas kembali.* Untuk $r=1$, (ii) mengakibatkan (i) dan $b$ tidak perlu, jadi diperoleh Teorema 1'. Untuk $r\ge2$ keduanya sungguh berbeda karena $T$ dan $Q$ tidak saling menentukan.
- *Arah umpan memihak derajat kekaburan.* Satu kriteria, $p=(5,5,5)$ dan $p'=(0,5,10)$, berpusat sama dan seri tanpa umpan. Umpan jelek (rentang $[-1,10]$) memenangkan yang tegas. Umpan bagus (rentang $[0,11]$) memenangkan yang kabur. Pada kasus tegas satu kriteria, gejala ini mustahil.
- *Akibat pencegahan.* Menjaga nilai terburuk saja tidak lagi cukup. Pada data fuzzy, nilai terbaik juga harus dikunci.
- *Biaya umpan (ii).* Pada konstruksi di atas, umpan yang mewujudkan $u$ mengungguli $p$. Apakah (ii) dapat dicapai dengan umpan yang tetap kalah dari $p$ belum diketahui (Q.10).

**Batasan.** Model ini menjumlahkan kuadrat atas semua kriteria sebelum diakar dan memakai min-maks. Fuzzy TOPSIS yang menjumlahkan jarak per kriteria, bobot fuzzy, dan normalisasi terhadap nilai terbesar saja belum tercakup.

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `umpan_fuzzy.py 1 2 3` (`.txt`) | 2004 alternatif pada data segitiga acak, $m\le7$, $n\le3$ | 1838 konstruksi dari (i) atau (ii) semuanya menang (rasional eksak); 109 alternatif hanya lewat (i) dan 97 hanya lewat (ii) |
| sama | 899371 rentang acak | 0 pemenang yang melanggar (i) dan (ii) sekaligus |

### Hal yang gagal

- Dugaan pada sesi lalu bahwa satu $\alpha_j$ harus dipakai bersama tiga koordinat ternyata bukan halangan, melainkan bentuk yang salah. Kerucut yang tepat memakai jumlah $T$ dan jumlah kuadrat $Q$, dan ada dua kerucut.

## Telaah Keenam dan Fuzzy TOPSIS Baku (2026-12-28 pukul 08.32 WIB)

### Teorema 12 (lolos)

- *Penguraian.* Dengan $y=M_j-x$, setiap koordinat memberi $(D-y)^2-c(y+d)^2=\text{konstanta}-2(D+cd)y+(1-c)y^2$. Tanda dan jumlah atas koordinatnya benar.
- *Perlu, $c<1$.* $b_j=2\omega_j(D_j+cd_j)\ge2R_j\omega_j\ge2R_ja_j$ benar karena $D_j\ge R_j$ dan $0\le c<1$.
- *Perturbasi (ii).* Menambah $\epsilon$ pada $a_j$ dan $2R_j\epsilon$ pada $b_j$ mempertahankan $b_j\ge2R_ja_j$, sehingga $l_j=M_j-\frac{b_j}{2a_j}\le m_j$. Keunggulan tegas bertahan karena alternatifnya berhingga.
- *Kasus batas.* Bila $M'_p=0$, maka $T_p=0$ dan setiap lawan yang kalah tegas memiliki $T_{ij}>0$ pada suatu $j$. Benar.
- *$r=1$.* Fungsi (ii) cekung dan tidak turun terhadap $y$, jadi garis singgung di $p$ memberi (i) dengan $a=0$. Benar. Contoh $(5,5,5)$ melawan $(0,5,10)$ dihitung ulang: pada $[-1,10]$ nisbahnya $\frac{108}{75}>\frac{158}{125}$.
- *Penjelasan.* Kalimat "satu umpan $(l,l,u)$ cukup" berlaku untuk $r\ge2$. Untuk $r=1$ dengan atap naik diperlukan dua umpan.

### Proposisi 13 (umpan yang harus kalah, menjawab sebagian Q.10). Terbukti, lolos telaah

Pakai model Teorema 12 dengan $W=\sum_jw_j^2$ dan misalkan $p$ menang pada rentang $(l,u)$ dengan nisbah $c=N_p/M'_p$. *Kemenangan itu dapat diwujudkan oleh umpan yang semuanya kalah dari $p$ tepat bila*
$$c>\frac{w_j^2}{rW-w_j^2}\quad\text{untuk setiap }j\text{ dengan }u_j>M_j.$$

*Bukti.* Umpan yang mencapai $u_j$ memiliki $N\ge w_j^2$, dan karena satu koordinatnya tepat di $u_j$, $M'\le rW-w_j^2$. Jadi nisbahnya paling sedikit ruas kanan. Kesamaan tercapai oleh umpan yang bernilai $u_j$ pada satu koordinat (koordinat terbesar) dan $l$ pada semua koordinat lain. Satu umpan seperti itu untuk setiap $j$ dengan atap naik, ditambah satu umpan bernilai $l$, mewujudkan $(l,u)$. $\square$

*Akibat.*

- **Larangan umpan unggul sungguh membatasi versi fuzzy.** Satu kriteria, $p=(1,4,10)$ dan $p'=(5,5,8)$. Di sini $M=10$, $R=9$, $(T,Q)=(15,117)$ untuk $p$ dan $(12,54)$ untuk $p'$. Bentuk (i) gagal, sedangkan (ii) menuntut $18a\le b<21a$, jadi $p$ dapat dimenangkan. Kemenangan menuntut $2\frac{D+cd}{1-c}<21$ dengan $D\ge9$, sehingga $c(d+10.5)<1.5$ dan $c<\frac17$. Umpan yang kalah menuntut $c>\frac12$. Jadi $p$ hanya menang bila umpannya mengungguli $p$.
- **Bobot kembali berpengaruh** lewat ambang $\frac{w_j^2}{rW-w_j^2}$. Untuk bobot sama ambangnya $\frac1{rn-1}$, jadi halangan ini melemah bila kriterianya banyak.
- Pada TOPSIS tegas halangan ini tidak pernah aktif, karena umpannya tidak perlu menaikkan atap (Teorema 1').

Yang belum terjawab: kompleksitas memutuskan adanya $(l,u)$ yang memenuhi ambang itu.

### Teorema 14 (fuzzy TOPSIS baku: satu lawan fuzzy sudah membuatnya sukar). Terbukti, lolos telaah

**Model.** Versi baku Chen untuk kriteria manfaat, dengan bobot tegas $1$. Bilangan segitiga tak negatif dibagi dengan $u_j$, yaitu nilai terbesar pada kriteria $j$. Titik idealnya $(1,1,1)$ dan $(0,0,0)$. Dengan $\|x\|=\sqrt{\frac13(x_1^2+x_2^2+x_3^2)}$ dan $s_j=1/u_j$,
$$N_i=\sum_j\|s_jx_{ij}\|,\qquad M_i=\sum_j\|\mathbf 1-s_jx_{ij}\|,\qquad CC_i=\frac{N_i}{N_i+M_i}.$$
Data asli diskalakan sehingga $M_j=1$. Umpan bernilai pada $[0,U]$ dengan $U\ge2$ atau $U=\infty$, jadi $s_j\in[\frac1U,1]$ bebas.

*Bila semua alternatif tegas, keputusannya program linear. Bila tepat satu lawan memuat bilangan fuzzy dan semua alternatif lain (termasuk $p$) tegas, keputusannya NP-hard kuat. Ini berlaku pula bila semua umpan harus kalah.*

**Bukti.**

*Kasus tegas.* $N_i+M_i=n$, jadi $p$ mengungguli $i$ tepat bila $\sum_js_j(x_{pj}-x_{ij})>0$, yaitu linear dan homogen terhadap $s$.

*Lawan fuzzy.* Misalkan $n'$ banyak kriteria, $p$ tegas, dan $E_i(s)=N_i+M_i-n'=\sum_je_{ij}(s_j)$. Setiap $e_{ij}(s)=\|sx\|+\|\mathbf 1-sx\|-1$ cembung, tak negatif, dan $e_{ij}(0)=0$; nilainya nol bila $x$ tegas dan $sx\le1$. Maka $p$ mengungguli $i$ tepat bila
$$N_p(s)\,E_i(s)>n'\,(N_i(s)-N_p(s)).\tag{2}$$
Fungsi cembung harus **cukup besar**, jadi $s$ terdorong ke titik ujung. Inilah sumber kesukarannya.

*Konstruksi.* Reduksi dari himpunan bebas berukuran $k\ge1$ pada graf $G$ dengan $n\ge5$ titik. Ada satu kriteria dasar $0$ dan satu kriteria untuk setiap titik, jadi $n'=n+1$. Tulis $S=\frac{n+k}2$, $A=\frac12$, $g=\frac1{10}$, $\eta=\frac1{1000}$, $\eta'=\frac1{1000n'}$, dan
$$e(s)=\tfrac s{\sqrt3}+\sqrt{1-\tfrac{2s}3+\tfrac{s^2}3}-1,\qquad E^*=n\,e(\tfrac12)+k\,(e(1)-e(\tfrac12)).$$
- $p$ bernilai $A$ pada kriteria dasar dan $x$ pada semua kriteria titik.
- $F$, satu-satunya yang fuzzy, bernilai $A$ pada kriteria dasar dan $(0,0,1)$ pada semua kriteria titik.
- $x$ rasional dipilih sehingga $\Psi^*=(A+xS)E^*-n'(\frac1{\sqrt3}-x)S\in[\eta,2\eta]$. Turunan $\Psi^*$ terhadap $x$ ialah $S(E^*+n')=O(n^2)$, jadi penyebut polinomial cukup. Diperoleh $0.3<x<0.55$.
- Lawan tegas menghasilkan kendala linear homogen berikut, dengan $t_v=s_v/s_0$: $\ t_v>\frac12-\eta'$ dan $t_v<1+\eta'$ untuk setiap $v$; $\ t_a+t_b<\frac32+\eta'$ untuk setiap sisi $ab$; $\ |\sum_vt_v-S|<\eta'$. Contohnya, kendala sisi berasal dari lawan bernilai $A-g(\frac32+\eta')$ pada kriteria dasar, $x+g$ pada $a$ dan $b$, serta $x$ pada titik lain.
- Satu lawan bernilai $1$ pada kriteria dasar dan $0$ pada kriteria titik, supaya $M_0=1$. $F$ sudah memberi $M_v=1$.

*Ya ke ya.* Dari himpunan bebas $I$ dengan $|I|=k$, ambil $s_0=1$, $s_v=1$ pada $I$, dan $s_v=\frac12$ di luarnya. Semua kendala linear dipenuhi dengan sela. Lawan terakhir memiliki $N=1<A+xS$. Pada (2) selisih kedua ruas tepat $\Psi^*\ge\eta$.

*Menang ke ya.* Kendala linear berlaku untuk $t$. Karena $e$ cembung dan $e(0)=0$, berlaku $e(s_0t)\le s_0e(t)\le e(t)$. Sesudah dibagi $s_0$, syarat (2) untuk $F$ mengakibatkan
$$\Psi(t)=\big(A+x\textstyle\sum t_v\big)\sum_ve(t_v)-n'\big(\tfrac1{\sqrt3}-x\big)\sum_vt_v>0,$$
jadi mengecilkan $s_0$ tidak menolong. Misalkan $\ell$ tali busur $e$ dari $\frac12$ ke $1$. Pada $[\frac12,1]$ berlaku $e''=\frac{2/9}{h^3}\in[0.34,0.41]$ dengan $h=\sqrt{1-\frac{2s}3+\frac{s^2}3}$, jadi $\ell(t)-e(t)\ge0.17(t-\frac12)(1-t)$. Di luar selang itu, sejauh paling banyak $\eta'$, $e-\ell\le0.12\eta'$. Karena $\sum\ell(t_v)=E^*+2(\sum t_v-S)(e(1)-e(\frac12))$ dan $|\sum t_v-S|<\eta'$,
$$0<\Psi(t)\le2\eta+n'\eta'+0.1\,n'^2\eta'-0.17\,(A+x\textstyle\sum t_v)\displaystyle\sum_v(t_v-\tfrac12)^+(1-t_v)^+.$$
Dengan $A+x\sum t_v\ge0.15n'$, jumlah terakhir paling besar $\frac{0.003+0.0001n'}{0.17\cdot0.15\,n'}<0.024$. Karena $(t-\frac12)(1-t)$ paling sedikit seperempat jarak $t$ ke $\{\frac12,1\}$, jumlah jarak itu di bawah $0.1$. Bulatkan $t$ dan misalkan $\hat k$ banyak titik yang menjadi $1$. Maka $\frac12|\hat k-k|<0.1+\eta'$, jadi $\hat k=k$. Bila kedua ujung sisi $ab$ menjadi $1$, maka $t_a+t_b>1.9>\frac32+\eta'$, pertentangan. Jadi titik-titik itu himpunan bebas berukuran $k$.

*Umpan kalah.* Untuk setiap $j$ pakai umpan tegas bernilai $u_j$ pada kriteria $j$ dan $0$ pada kriteria lain. Setelah dinormalkan $CC=\frac1{n'}$, sedangkan $CC_p=\frac{A+x\sum s_v}{n'}>\frac1{n'}$ pada solusi "ya". $\square$

**Arti.**

- *Kekaburan, bukan banyaknya kriteria atau bobot, yang membawa kesukaran.* Pada data tegas masalahnya program linear. Satu alternatif lawan yang fuzzy sudah cukup membuatnya sukar.
- *Model baku tercakup.* Teorema 12 memakai jumlah kuadrat dan min-maks; Teorema 14 memakai rumus Chen seperti yang dikutip pada dua sumber di bawah. Bobot fuzzy umum memuat bobot $1$ sebagai kasus khusus, jadi kesukarannya ikut berlaku.
- *Sela.* Pada instance "ya" selanya paling sedikit satu per polinomial. Jadi membedakan "menang dengan sela $\varepsilon$" dari "tidak dapat menang" tidak dapat dilakukan dalam waktu polinomial terhadap ukuran data dan $\frac1\varepsilon$, kecuali P = NP.

### Proposisi 15 (kekaburan pada $p$ sendiri tidak berbahaya). Terbukti, lolos telaah

*Pada model Teorema 14 dengan bobot tegas, misalkan semua lawan tegas dan $p$ boleh fuzzy. Untuk setiap $\varepsilon>0$, $O(1/\varepsilon)$ program kerucut orde dua membedakan "$p$ dapat menang dengan sela $CC$ paling sedikit $\varepsilon$" dari "$p$ tidak dapat menang".*

*Bukti.* $p$ menang tepat bila ada $\theta$ dengan $N_i(s)<\theta n'$ untuk semua $i\ne p$ dan $N_p(s)\ge\theta\,(n'+E_p(s))$. Untuk $\theta$ tetap, syarat pertama linear, sedangkan yang kedua cembung karena $N_p$ linear dan $E_p$ cembung. Bila selanya paling sedikit $\varepsilon$, selang $\theta$ yang sah memiliki panjang paling sedikit $\varepsilon$, jadi kisi berjarak $\frac\varepsilon2$ mengenai bagian dalamnya. $\square$

Bersama Teorema 14, letak kekaburan menentukan kesukaran: pada $p$ mudah, pada satu lawan sukar.

### Uji

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `chen_sukar.py` (`.txt`) | reduksi Teorema 14 pada semua graf 5 titik dan sebagian graf 6 titik; skor dihitung dari definisi, 40 angka | 256 instance "ya" semuanya menang (sela terkecil $3.4\cdot10^{-7}$); 86 instance "tidak" dengan $k=\alpha(G)+1$, sela terbaik pencarian lokal $-2.7\cdot10^{-4}$ |
| `umpan_kalah.py` (`.txt`) | model Teorema 12, satu kriteria, kisi rentang | 5014 alternatif dapat dimenangkan; pada kisi itu 352 di antaranya hanya dengan umpan yang mengungguli $p$ |
| `chen_mudah.py` (`.txt`) | Proposisi 15, 60 data acak, 99 nilai $\theta$ | tidak kalah dari pencarian acak lebih dari $1.1\cdot10^{-4}$ |

Uji instance "tidak" memakai pencarian lokal, jadi bukan bukti. Angka 352 bergantung pada kisi; hanya contoh $(1,4,10)$ yang dibuktikan.

### Literatur

- [*A Simplified Description of Fuzzy TOPSIS* (arXiv 1205.5098)](https://arxiv.org/pdf/1205.5098): normalisasi nilai terbesar, jarak titik, dan jarak yang dijumlahkan atas kriteria. Titik idealnya diambil dari data, jadi berbeda dari Teorema 14. Tidak membahas pembalikan peringkat.
- [Perbandingan fuzzy TOPSIS, repositori Nottingham](https://nottingham-repository.worktribe.com/index.php/OutputFile/763550): memuat rumus Chen dengan titik ideal $(1,1,1)$ dan $(0,0,0)$, sama dengan model Teorema 14. Tanpa pembalikan peringkat maupun kompleksitas.
- [Dong dkk., *Strategic weight manipulation in multiple attribute decision making*](https://core.ac.uk/download/228196676.pdf): bobot yang dimanipulasi dan alternatifnya tetap; memakai program linear 0-1 campuran. Artikel ini sebelumnya tertutup dan kini terbaca. Bukan pendahulu, tetapi wajib dirujuk sebagai pembanding.
- [Luukka (2011)](https://core.ac.uk/download/194604103.pdf): ukuran kemiripan pada fuzzy TOPSIS, tanpa penambahan alternatif.

Lima pencarian dengan istilah *rank reversal*, *dummy alternatives*, *decoy*, dan *irrelevant alternatives* tidak memunculkan pendahulu untuk Teorema 12 atau 14. Naskah asli Chen (2000) dibaca pada 2026-12-29: normalisasi, titik ideal $(1,1,1)$ dan $(0,0,0)$, jarak titik sudut, dan koefisien kedekatannya sama dengan model Teorema 14.

### Hal yang gagal

- Rancangan awal menaruh selisih $F$ pada kriteria dasar. Selisih yang diperlukan berorde $n$, padahal nilainya terbatas pada $[0,1]$. Menyebarkannya ke kriteria titik lewat $x<\frac1{\sqrt3}$ mengatasinya.
- Mengunci $s_0=1$ dengan jangkar seperti pada Teorema 4 ternyata tidak perlu, karena kecembungan $e$ sudah membuat $s_0=1$ pilihan terbaik.

## Telaah Ketujuh dan Peta Sela (2026-12-28 pukul 11.32 WIB)

### Proposisi 13, Teorema 14, dan Proposisi 15 (lolos)

*Teorema 14.* Semua langkah dihitung ulang.

- *Penyusutan $s_0$.* Benar. Kedua ruas (2) homogen terhadap $s_0$ kecuali $E_F$, dan $e(s_0t)\le s_0e(t)\le e(t)$ karena $e$ cembung, $e(0)=0$, dan $e\ge0$.
- *Konstanta.* $h''=\frac{2}{9h^3}\in[0.342,0.408]$. Nisbah terkecil $\frac{\ell-e}{(t-1/2)(1-t)}$ ialah $0.187$ (yang dipakai $0.17$). Untuk $n\ge5$ jumlah akhirnya paling besar $0.0235$.
- *Selang $x$.* Untuk $5\le n<400$ dan semua $k$, $x\in[0.410,0.500]$. Pada $n$ besar $x$ tetap di bawah $\frac{1/\sqrt3}{1+e(1/2)}\approx0.5$ ditambah suku yang menuju nol.
- *Perbaikan 1: skala kendala jumlah.* Contoh pada bukti memakai $g=\frac1{10}$. Untuk kendala jumlah, $g$ harus diganti $\frac gn$, sebab $A-gS$ negatif bila $S>5$. Kode sudah memakai skala ini. Toleransi kendala jumlah boleh berupa tetapan $10^{-4}$.
- *Perbaikan 2: umpan yang harus kalah.* Bila "kalah" berarti berada di bawah **semua** alternatif asli, lawan terakhir bermasalah: $CC$-nya $\frac{1}{n'}$, seri dengan umpan. Ganti nilainya pada kriteria titik dari $0$ menjadi $\frac1{10}$. Pada solusi "ya" $N$-nya $1+\frac S{10}>1$, dan $p$ tetap unggul karena $(x-\frac1{10})S>\frac12$. Arah "menang ke ya" tidak memakai lawan ini.

*Proposisi 13.* Benar. Pada contoh $(1,4,10)$ satu kasus perlu ditambahkan: bila $d=0$ syarat umpannya kosong, tetapi saat itu $N_p\ge90$ dan $M'_p=117$, jadi $c\ge0.76>\frac17$ dan $p$ tidak menang.

*Proposisi 15.* Benar. $N_p$ linear karena $\|s_jx_{pj}\|=s_j\|x_{pj}\|$, dan titik kisi berjarak paling sedikit $\frac\varepsilon4$ dari ujung selang $\theta$.

### Teorema 16 (sela tetap selalu dapat diselesaikan). Terbukti, lolos telaah

**Kerangka.** Kriteria $j$ berbobot $\omega_j>0$ dengan $W=\sum_j\omega_j$. Rentangnya dinyatakan oleh parameter $\pi_j\in\Pi_j$. Skor terpisah per kriteria: $N_i=\sum_jf_{ij}(\pi_j)$ dan $M_i=\sum_jg_{ij}(\pi_j)$ dengan $f_{ij},g_{ij}\in[0,\omega_j]$, $N_i+M_i\ge\kappa W$, dan $CC_i=\frac{N_i}{N_i+M_i}$. Untuk setiap $\delta$ ada kisi $\Gamma_j\subset\Pi_j$ berukuran $K(\delta)$ yang mengubah setiap $f_{ij}$ dan $g_{ij}$ paling banyak $\delta\omega_j$. Sela kemenangan $p$ ialah $CC_p-\max_{i\ne p}CC_i$.

*Bila $p$ dapat menang dengan sela $\varepsilon$, maka untuk setiap $\varsigma\in(0,1)$ algoritma deterministik berwaktu*
$$m^{O(\ln K/\lambda^2)}\cdot\mathrm{poly}(n,K,1/\lambda),\qquad\lambda=\Theta(\varsigma\kappa\varepsilon),$$
*menemukan umpan dengan sela paling sedikit $(1-\varsigma)\varepsilon$. Tidak ada syarat pada bobot, banyak kriteria, atau letak kekaburan.*

*Bukti.* Bagi $\theta\in[0,1]$ menjadi kisi berjarak $\Theta(\varsigma\varepsilon)$. Untuk $\theta$ tetap, syarat $CC_p\ge\theta_+$ dan $CC_i\le\theta_-$ dengan $\theta_\pm=\theta\pm(1-\frac\varsigma2)\frac\varepsilon2$ berbentuk
$$\sum_j\big[(1-\theta_+)f_{pj}-\theta_+g_{pj}\big]\ge0,\qquad\sum_j\big[(1-\theta_-)f_{ij}-\theta_-g_{ij}\big]\le0,$$
yaitu jumlah terpisah yang setiap sukunya berentang paling besar $\omega_j$. Setiap galat $\lambda W$ pada jumlah itu mengubah $CC$ paling banyak $\frac\lambda\kappa$.

*Berat.* Misalkan $\tau=\frac{2\lambda^2}{\ln2m}$ dan $H=\{j:\omega_j>\tau W\}$. Maka $|H|<\frac1\tau$. Cacah semua $K^{|H|}=m^{O(\ln K/\lambda^2)}$ penetapan kisi pada $H$.

*Ringan.* Untuk kriteria lain, program linear memilih satu sebaran peluang atas $\Gamma_j$. Kemenangan bersela $\varepsilon$ memberi penyelesaian layak, yaitu sebaran titik. Pilih nilai setiap kriteria ringan secara acak dan saling bebas menurut sebaran itu. Karena $\sum_{j\notin H}\omega_j^2\le\tau W^2$, ketaksamaan Hoeffding memberi peluang gagal per kendala paling besar $e^{-2\lambda^2/\tau}=\frac1{2m}$, jadi semua $m$ kendala terpenuhi dengan galat $\lambda W$ berpeluang paling sedikit $\frac12$. Harapan bersyarat menghilangkan keacakannya. $\square$

*Akibat.*

- **Fuzzy TOPSIS baku, juga berbobot fuzzy.** Dengan $\pi_j=s_j\in[\frac1U,1]$, fungsinya Lipschitz dengan tetapan $1$, $\kappa=1$ (ketaksamaan segitiga), dan $K=O(\frac1\delta)$. Waktunya $m^{O(\ln(1/\varepsilon)/\varepsilon^2)}\,\mathrm{poly}(n)$ untuk $\varsigma$ tetap. Untuk $U=\infty$, titik kisi terkecil diambil positif.
- **TOPSIS min-maks dengan jarak kuadrat (Teorema 1' sampai 12).** Dengan $\sigma=\frac{R_j}{u_j-l_j}$ dan $\pi=\frac{m_j-l_j}{u_j-l_j}$, nilai ternormalkan ialah $\pi+\sigma\frac{x-m_j}{R_j}$, jadi $K=O(\delta^{-2})$. Di sini $\omega_j=rw_j^2$, $\kappa=\frac12$, dan sela diukur pada $\frac N{N+M'}$. Lantai dan atap boleh dibatasi per kriteria.
- **Radius bersela, termasuk atap yang ikut naik (menjawab versi bersela Q.7).** Untuk $\varepsilon$ tetap, algoritma itu menemukan rentang dengan $\rho_j\le\rho$ dan sela $(1-\varsigma)\varepsilon$ bila $p$ dapat menang pada $\rho$ dengan sela $\varepsilon$. Jadi ketakterhampiran pada Teorema 8 dan 11 seluruhnya berasal dari sela yang menuju nol.
- **Memperkuat Teorema 9:** syarat bobot merata dan $\ln m=o(n)$ hilang bila sela tetap. Untuk bobot sama, $H$ kosong bila $n\ge\frac{\ln2m}{2\lambda^2}$, sehingga waktunya polinomial.

### Teorema 17 (pangkatnya memang harus tumbuh). Terbukti, lolos telaah, diperluas oleh Teorema 17'

*Pakai fuzzy TOPSIS baku dengan bobot sama, domain umpan $[0,2]$, dan satu lawan fuzzy. Membedakan "$p$ dapat menang dengan sela $\varepsilon$" dari "$p$ tidak dapat menang" tidak memiliki algoritma berwaktu $f(\frac1\varepsilon)\,\mathrm{poly}(m,n)$ kecuali FPT = W[1]. Dengan anggapan ETH, waktu $f(\frac1\varepsilon)\,(mn)^{o(1/\varepsilon)}$ juga mustahil. Ini berlaku pula bila semua umpan harus kalah.*

Teknik kode dan gawai pemilihnya mengikuti Cygan, Lokshtanov, Pilipczuk, Pilipczuk, dan Saurabh untuk *Closest String*. Yang baru di sini ialah cara memaksa peubah kontinu menjadi biner dan menyediakan tetapan dengan sela $\Theta(\frac1k)$.

*Bukti.* Reduksi dari klik-$k$ pada graf $G$ dengan $N$ titik.

*Kode.* Pilih kode biner $C(1),\dots,C(N)$ dengan panjang $L=O(\log N)$, setiap kata berbobot $\frac L2$, dan jarak antarkata paling sedikit $\delta L$ dengan $\delta$ tetap. (Kode serakah digabung dengan komplemennya.) Jadi $2^L=N^{O(1)}$.

*Kriteria.* Misalkan $K=kL$ dan $n'=3K$. Kelompok $V$ berisi $k$ blok sepanjang $L$; kelompok $B$ dan $Z$ masing-masing $K$ kriteria. Karena domainnya $[0,2]$ dan semua $M_j=1$, $s_j\in[\frac12,1]$. Tulis $b_v=2s_v-1\in[0,1]$, dan $S_V,S_B,S_Z$ untuk jumlah $s$ per kelompok. Tetapan $c>0$ kecil dan hanya bergantung pada $\delta$.

*Alternatif.* $p$ tegas bernilai $x$ pada semua kriteria. $F$ bernilai $(0,0,1)$ pada $V$ dan $x$ pada $B\cup Z$. Lawan tegas mewujudkan kendala linear. Nilainya $x$ ditambah gangguan berorde tetapan pada blok yang terlibat dan paling besar berorde tetapan pada $B$. Tetapan pada kendala diganti dengan kelipatan $\frac{S_B}K$.

1. $S_B>(2-\frac{2c}k)S_Z$. Karena $S_B\le K$ dan $S_Z\ge\frac K2$, ini memaksa $K-S_B\le\frac{cK}k=cL$ dan $S_Z-\frac K2=O(cL)$. Jadi $\frac{S_B}K$ berlaku sebagai tetapan $1$ dengan galat nisbi $\frac ck$.
2. $|S_V-\frac34K|<cL$.
3. Untuk setiap blok $a$ dan setiap $z\in\{0,1\}^L$ yang berjarak paling sedikit $\frac{\delta L}8$ dari semua kata kode: persetujuan $b^a$ dengan $z$ kurang dari $L-\frac{\delta L}{16}$. Persetujuan ialah $\sum_{z_v=1}b_v+\sum_{z_v=0}(1-b_v)$.
4. Untuk setiap blok $a<a'$ dan setiap $(u,v)$ dengan $u=v$ atau $uv\notin E(G)$: persetujuan $b^a$ dengan $C(u)$ ditambah persetujuan $b^{a'}$ dengan $C(v)$ kurang dari $2L-\frac{\delta L}2$.
5. Empat lawan bernilai $1$ pada separuh $B$ atau separuh $Z$ dan $0$ pada lainnya, supaya $M_j=1$. Kedekatannya paling besar $\frac16$, sedangkan $CC_p\approx0.34$.

Terakhir, $x$ rasional dipilih supaya pada $S_V=\frac34K$ biner, $S_B=K$, $S_Z=\frac K2$ selisih kedua ruas (2) untuk $F$ bernilai $\Psi^*=\Theta(cLn')$. Untuk $c\to0$, $x\to0.453$.

*Ya ke ya.* Klik $u_1,\dots,u_k$ memberi $b^a=C(u_a)$, $s=1$ pada $B$, dan $s=\frac12$ pada $Z$. Semua kendala linear terpenuhi dengan sisa $\Theta(cL)$ atau lebih, dan $F$ kalah dengan $\Psi^*$. Dibagi $n'$ (untuk $F$, dibagi $\Theta(n'^2)$), sela $CC$ paling sedikit $\Theta(\frac{cL}{kL})=\Theta(\frac ck)$.

*Menang ke ya.* Misalkan $Q=\sum_{v\in V}(s_v-\frac12)(1-s_v)$. Kendala 1 dan 2 menggeser $N_p$, $E_F$, dan $S_V$ dari nilai "ya" paling banyak $O(cL)$, sedangkan $\sum e(s_v)\le\sum\ell(s_v)-0.17Q$. Maka syarat (2) untuk $F$ memberi
$$0<\Psi^*+O(cLn')-0.17\,N_pQ,\qquad N_p\ge0.2n',$$
sehingga $Q=O(cL)$. Jadi jumlah jarak semua $b_v$ ke $\{0,1\}$ ialah $O(cL)$, **untuk seluruh $V$ sekaligus**, dan setiap blok berjarak $O(cL)$ dari kata biner $z^a$. Persetujuan $b^a$ dengan $z^a$ paling sedikit $L-O(cL)$. Untuk $c$ kecil, kendala 3 memaksa $z^a$ berjarak kurang dari $\frac{\delta L}8$ dari suatu $C(u_a)$, yang tunggal. Bila $u_a=u_{a'}$ atau $u_au_{a'}\notin E(G)$, jumlah persetujuannya paling sedikit $2L-\frac{\delta L}4-O(cL)>2L-\frac{\delta L}2$, bertentangan dengan kendala 4. Jadi $u_1,\dots,u_k$ klik.

Ukuran instance $k^{O(1)}N^{O(1)}$ dengan pangkat yang tidak bergantung pada $k$, dan $\frac1\varepsilon=\Theta(k)$. Umpan bernilai $u_j$ pada satu kriteria dan $0$ pada lainnya memiliki $CC=\frac1{n'}$, di bawah semua alternatif asli. $\square$

**Peta sela untuk fuzzy TOPSIS baku.**

| Sela $\varepsilon$ | Hasil |
| --- | --- |
| tetap | polinomial, $m^{O(\ln(1/\varepsilon)/\varepsilon^2)}$ (Teorema 16) |
| sebagai parameter | tidak ada $f(\frac1\varepsilon)\mathrm{poly}$; pangkatnya paling sedikit $\Omega(\frac1\varepsilon)$ di bawah ETH, pada domain $[0,2]$ (Teorema 17) |
| satu per polinomial | NP-hard kuat, juga pada domain $[0,\infty)$ (Teorema 14) |

### Proposisi 18 (sedikit kriteria fuzzy, menjawab versi bersela Q.11). Terbukti, lolos telaah

*Pada fuzzy TOPSIS baku, misalkan bilangan fuzzy hanya muncul pada $d$ kriteria, pada alternatif mana pun termasuk $p$, dan bobotnya tegas. Kemenangan bersela $\varepsilon$ ditemukan dengan sela $(1-\varsigma)\varepsilon$ oleh $O\big(\frac1{\varsigma\varepsilon}\big)^{d+1}$ program linear.*

*Bukti.* Untuk $\theta$ dan $s_j$ pada $d$ kriteria itu yang tetap, setiap kriteria lain menyumbang $\omega_js_jx_{ij}$ pada $N_i$ dan tepat $\omega_j$ pada $N_i+M_i$. Jadi semua syarat linear terhadap $s$ lainnya. Kisi berjarak $\Theta(\varsigma\varepsilon)$ cukup karena fungsinya Lipschitz dengan tetapan $\omega_j$. $\square$

Jadi untuk $\varepsilon$ tetap masalahnya FPT terhadap $d$. Pada Teorema 17, $d=\Theta(\frac1\varepsilon\log m)$, sehingga kedua hasil itu tidak bertentangan. Versi eksak untuk $d$ tetap belum terjawab.

### Uji

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `telaah_chen.py` (`.txt`) | konstanta Teorema 14; pencarian mendaki atas $t$ yang lolos kendala per titik, jumlah, dan $F$, untuk 6 nilai $n\le40$ | jumlah jarak ke $\{\frac12,1\}$ paling besar $0.0099$ (batas $0.1$); banyak titik bernilai $1$ tidak pernah berubah |
| `skema_bersela.py` (`.txt`) | Teorema 16 pada 60 data segitiga acak, separuhnya berbobot $j^{-1.5}$, $m\le60$, $n\le40$ | rugi pembulatan (terbaik dari 200 percobaan) tidak pernah melebihi batas Hoeffding; pada 50 data sela LP positif, 33 di antaranya tetap positif sesudah pembulatan tanpa pencacahan |
| `klik_sela.py` (`.txt`) | Teorema 17 pada semua graf 4 titik, $k=2,3,4$, $L=6$ | $c\le0.001$: 15 instance "ya" menang, 18 instance "tidak" tanpa penyangkal; semua 4096 penetapan biner untuk $k=2$ kalah |

Pencacahan kriteria berat mengecilkan rugi terbesar pada bobot timpang, misalnya dari $0.094$ menjadi $0.012$ pada $n=20$, $m=15$. Uji instance "tidak" memakai pencarian lokal, jadi bukan bukti. Pada $c=0.02$ dan $c=0.005$ semua instance "tidak" justru dimenangkan oleh nilai pecahan. Ini sesuai dengan bukti, yang menuntut $c$ kecil, dan menunjukkan bahwa syarat itu bukan formalitas.

### Literatur

- [Cygan, Lokshtanov, Pilipczuk, Pilipczuk, dan Saurabh, *Lower bounds for approximation schemes for Closest String*](https://arxiv.org/pdf/1509.05809). **Pendahulu teknik yang wajib dirujuk.** Tidak ada EPTAS kecuali FPT = W[1], dan pangkat $o(\frac1\varepsilon)$ mustahil di bawah ETH, lewat reduksi klik dengan kode berimbang. Tanpa peubah kontinu, nisbah, atau peringkat. Artikel ini juga menyebut skema $n^{O(\log(1/\varepsilon)/\varepsilon^2)}$ milik Andoni dkk. dan $n^{O(1/\varepsilon^2)}$ milik Ma dan Sun. Bentuk Teorema 16 sejajar dengan yang pertama.
- [Barman, *Approximating Nash Equilibria and Dense Subgraphs via an Approximate Version of Carathéodory's Theorem*](https://arxiv.org/pdf/1406.2296): skema berpangkat $\frac{\log s}{\varepsilon^2}$ untuk program bilinear atas simpleks dengan matriks jarang. Tidak mencakup jumlah terpisah dengan banyak kendala.
- Satu pencarian tentang pembalikan peringkat fuzzy TOPSIS dan kompleksitas hanya memunculkan artikel yang sudah tercatat.

**Penilaian jujur.** Teorema 16 memakai alat baku (cacah yang berat, bulatkan yang ringan), jadi nilainya terletak pada keumumannya, bukan tekniknya. Teorema 17 memakai kerangka reduksi yang sudah dikenal. Yang menarik bagi naskah ialah peta sela yang lengkap: kapan kerentanan terhadap umpan dapat diperiksa dan kapan tidak.

### Hal yang gagal

- Rancangan pertama Teorema 17 memaksa $s_v\ge\frac12$ lewat satu lawan per titik. Sela lawan seperti itu hanya $\Theta(\frac1{n'^2})$, terlalu kecil. Batas domain $[0,2]$ menggantikannya. Karena itu domain $[0,\infty)$ belum tercakup (Q.12; terjawab oleh Teorema 17').
- Versi pertama `klik_sela.py` salah menskalakan lawan pengisi sehingga instance "ya" kalah. Sesudah diperbaiki, semuanya menang.

## Telaah Kedelapan dan Peta Sela yang Lengkap (2026-12-28 pukul 14.32 WIB)

### Teorema 16, Teorema 17, dan Proposisi 18 (lolos)

*Teorema 16.*

- *Rentang suku.* $(1-\theta)f-\theta g\in[-\theta\omega_j,(1-\theta)\omega_j]$, jadi rentangnya tepat $\omega_j$. Dengan $\sum_{j\notin H}\omega_j^2\le\tau W^2$ dan $\tau=\frac{2\lambda^2}{\ln2m}$, peluang gagal per kendala ialah $e^{-2\lambda^2/\tau}=\frac1{2m}$. Benar.
- *$\kappa$.* Pada fuzzy TOPSIS baku $\|x\|+\|\mathbf 1-x\|\ge\|\mathbf 1\|=1$. Pada jarak kuadrat $a^2+(1-a)^2\ge\frac12$. Benar.
- *$\theta_\pm$.* Kisi berjarak $\frac{\varsigma\varepsilon}4$ memberi titik dengan $CC_p\ge\theta_+$ dan $CC_i\le\theta_-$. Kerugian totalnya $\frac{\varsigma\varepsilon}2+\frac{2(\lambda+\delta)}\kappa$, jadi $\lambda+\delta\le\frac{\varsigma\kappa\varepsilon}4$ cukup.
- *Penjelasan 1.* Penyelesaian layak pada kisi hanya memenuhi kendala dengan kelonggaran $\delta W$. Program linearnya harus memakai kelonggaran itu.
- *Penjelasan 2.* Pada domain berbatas, himpunan $(\sigma,\pi)$ yang diizinkan ialah segi banyak, bukan persegi. Kisi diperoleh dengan mengambil satu wakil dari setiap sel yang memotongnya.

*Teorema 17.* Rantai $O(cL)$ dihitung ulang.

- Kendala 1 memberi $K-S_B<cL$ dan $S_Z-\frac K2=O(cL)$. Karena $S_B/K$ meleset paling banyak $\frac ck$, kendala jumlah meleset $O(cL)$ dan kendala per blok hanya $O(\frac{cL}k)$.
- $x\to\frac{1/\sqrt3}{1+(e(1/2)+e(1))/2}=0.453$, dan $N_p\ge0.22n'$. Benar.
- Semua tetapan tidak bergantung pada $k$, dan ukuran instance $k^{O(1)}N^{O(1)}$. Kedua akibat (W[1] dan ETH) sah.

*Proposisi 18.* Benar untuk bobot tegas, termasuk bila bobot dikalikan ke dalam bilangan fuzzy seperti pada rumus Chen, sebab kriteria tegas tetap menyumbang tetapan pada $N_i+M_i$.

### Teorema 17' (setiap batas domain, juga tanpa batas). Terbukti, lolos telaah

*Teorema 17 berlaku untuk domain umpan $[0,U]$ dengan $U>1$ rasional tetap mana pun, dan untuk domain $[0,\infty)$.* Ini menjawab bagian pertama Q.12, dan buktinya lebih pendek karena kelompok $Z$ serta kendala 1 tidak diperlukan.

*Gagasan kunci.* Titik ujung alami $s=\frac1U$ dan $s=1$ sudah cukup. Skala tidak perlu dipaku oleh lawan tersendiri: pada syarat (2) ruas kiri bersifat kuadrat terhadap skala, sedangkan ruas kanan linear.

*Bukti.* Tulis $a=\frac1U\in[0,1)$ ($a=0$ bila $U=\infty$), $b_v=\frac{s_v-a}{1-a}$, $n'=2K$ (hanya kelompok $V$ dan $B$), $S^*=\frac{(1+a)K}2$, dan $E^*=\frac K2(e(a)+e(1))$. Alternatif $p$, $F$, dan kendala 2, 3, 4 seperti semula dengan $\frac34K$ diganti $S^*$. Pengisi hanya dua: bernilai $1$ pada separuh $B$ dan $0$ pada lainnya. Pilih $x$ sehingga
$$\Psi^*=x(S^*+K)E^*-n'(\tfrac1{\sqrt3}-x)S^*=\Theta(cLn').$$

*Ya ke ya.* Seperti semula. Untuk $U=\infty$, $s=0$ diganti nilai positif yang cukup kecil. $CC_p\approx x\frac{3+a}4\ge0.33$, sedangkan $CC$ pengisi paling besar $\frac14$.

*Menang ke ya.* Misalkan $\beta=\frac{S_B}K\le1$. Kendala 2 homogen, jadi $S_V=\beta(S^*+\eta)$ dengan $|\eta|<cL$, dan $N_p=x\beta(S^*+K+\eta)$. Misalkan $\ell(s)=\ell_0+\sigma s$ tali busur $e$ dari $a$ ke $1$. Karena $e$ cembung dan $e(0)=0$, $\ell_0\le0$. Karena $e''\ge\frac29$, dengan $Q=\sum_V(s_v-a)(1-s_v)$ berlaku
$$E_F\le K\ell_0+\sigma S_V-\tfrac19Q\le\beta(E^*+\sigma\eta)-\tfrac19Q .$$
Masukkan ke (2) dan bagi dengan $\beta$:
$$(1-\beta)\,x(S^*+K)E^*+\tfrac19x(S^*+K+\eta)Q<\Psi^*+O(cLn')=O(cLn').$$
Karena $(S^*+K)E^*=\Theta(n'^2)$, diperoleh $1-\beta=O(\frac ck)$ dan $Q=O(cL)$. Sisanya sama dengan Teorema 17. $\square$

### Teorema 19 (TOPSIS tegas, jarak kuadrat, bobot sama). Terbukti dengan bantuan komputer, lolos telaah

*Pakai model radius umpan (min-maks, jarak Euclides, umpan hanya menurunkan lantai), dengan semua data tegas dan semua bobot sama. Untuk $\rho=1$ dan $\rho=\frac14$, membedakan "$p$ dapat menang pada $\rho_j\le\rho$ dengan sela $\varepsilon$" dari "$p$ tidak dapat menang pada $\rho_j\le\rho$" tidak memiliki algoritma berwaktu $f(\frac1\varepsilon)\,\mathrm{poly}(m,n)$ kecuali FPT = W[1]. Di bawah ETH, $f(\frac1\varepsilon)(mn)^{o(1/\varepsilon)}$ juga mustahil. Satu umpan yang kalah dari semua alternatif sudah cukup.*

Jadi pangkat yang tumbuh pada Teorema 16 bukan akibat kekaburan. Ini menjawab bagian kedua Q.12.

**Notasi.** $a=\frac1{1+\rho}$, $s_j\in[a,1]$, $\mu=2CC-1$, dan $\psi_\mu(y)=(1-\mu)y+\mu y^2$. Dari $\frac{1+\mu}2M'_i-\frac{1-\mu}2N_i=\sum_j\psi_\mu(s_jt_{ij})-\frac{n'(1-\mu)}2$ diperoleh: $p$ menang tepat bila, dengan $\mu=\mu_p$,
$$\sum_j\psi_\mu(s_jt_{pj})=\tfrac{n'(1-\mu)}2\quad\text{dan}\quad\sum_j\psi_\mu(s_jt_{ij})>\tfrac{n'(1-\mu)}2\ \text{ untuk semua }i\ne p.\tag{3}$$

**Konstruksi.** Kode dan $V$ seperti Teorema 17, $b_v=\frac{s_v-a}{1-a}$. Kelompok $B_1$ dan $B_2$ masing-masing $10K$ kriteria, jadi $n'=21K$. Titik rancangan $s^*$: separuh $V$ bernilai $1$, separuh $a$, dan $B_1\cup B_2$ bernilai $1$. Nilai $t$ pada $(V,B_1,B_2)$:

| Alternatif | $V$ | $B_1$ | $B_2$ | Peran |
| --- | --- | --- | --- | --- |
| $p$ | $\frac12$ | $0$ | $\frac45$ | |
| $F$ | $1$ | $\frac18$ | $f$ | menahan $\sum s_v$ dari bawah |
| $R$ | $0$ | $0.157$ | $r$ | menahan $\sum s_v$ dari atas |
| $G$ | $\frac12$ | $\frac1{20}$ | $g$ | menyingkirkan $\mu$ yang jauh |
| pengisi | $1$ | $1$ | $1$ atau $0$ | memunculkan $t=0$ dan $t=1$ |

Bilangan rasional $f,r,g$ dipilih supaya $CC$ ketiganya di $s^*$ lebih kecil daripada $CC_p$ sebesar $\Theta(\frac ck)$. Pada limit $\rho=1$: $\mu^*=0.2448$, $f=0.6764$, $r=0.7179$, $g=0.7663$.

*Lawan kendala* sama dengan $p$ kecuali pada blok yang terlibat dan $B_2$. Pada blok, $t=\frac12-g_1$ bila $z_v=1$ dan $t=\frac12+g_0$ bila $z_v=0$. Tulis $\gamma(t)=\psi_{\mu^*}(t)-\psi_{\mu^*}(at)$, yang naik; $g_0,g_1$ dipilih supaya $\gamma(\frac12)-\gamma(\frac12-g_1)=\gamma(\frac12+g_0)-\gamma(\frac12)=D>0$. Maka pada $s$ biner selisih $\sum\psi$ lawan terhadap $p$ ialah tetapan dikurangi $D$ kali persetujuan. Geseran $O(\frac1k)$ pada $B_2$ menempatkan ambangnya di $L-\frac{\delta L}{16}$ (kendala 3) atau $2L-\frac{\delta L}2$ (kendala 4).

**Ya ke ya.** Klik memberi $b^a=C(u_a)$ dan $s=1$ pada $B$. $F,R,G$ kalah dengan sela $\Theta(\frac ck)$, lawan kendala dengan sela $\Theta(\frac{\delta L}{kL})$, dan pengisi dengan sela tetap. Umpan bernilai $t_j=\frac1{s_j}$ memiliki $N=0$, jadi terakhir.

**Menang ke ya.** Untuk $\lambda_F,\lambda_R,\lambda_G\ge0$ misalkan
$$H(s,\mu)=\sum_{i\in\{F,R,G\}}\lambda_i\Big(\sum_j\psi_\mu(s_jt_{ij})-\tfrac{n'(1-\mu)}2\Big)-\Big(\sum_j\psi_\mu(s_jt_{pj})-\tfrac{n'(1-\mu)}2\Big).$$
Menurut (3), kemenangan mengakibatkan $H(s,\mu_p)\ge0$ untuk setiap pilihan $\lambda$, juga bila $\lambda$ bergantung pada $\mu_p$.

*Batas bawah $\mu_p$.* $R$ tidak memakai $V$ dan $CC_R$ turun terhadap $s$, jadi $\mu_p>\mu_R(s)\ge\mu_R(s^*)=\mu^*-O(\frac ck)$.

*Dekat: $\mu_p\le\mu^*+\frac1{10}$.* Ambil $\lambda_G=0$. Tulis $A_i=N_i+M'_i$ di $s^*$. Pilih $\lambda_F,\lambda_R$ dari dua persamaan:
1. kontribusi satu kriteria $V$ pada $H$ sama di $s=a$ dan $s=1$, yaitu $\lambda_F=\dfrac{\frac{1-\mu}2+\frac{(1+a)\mu}4}{(1-\mu)+(1+a)\mu}$;
2. $\lambda_FA_F+\lambda_RA_R=A_p$.

Karena $\sum_j\psi_\mu(s^*_jt_{ij})-\frac{n'(1-\mu)}2=\frac{A_i}2(\mu-\mu_i)$, persamaan kedua menghapus $\mu$:
$$H(s^*,\mu)=\tfrac12\big[\lambda_FA_F(\mu^*-\mu_F)+\lambda_RA_R(\mu^*-\mu_R)\big]=O(cL).$$
Persamaan pertama membuat $H$ tidak bergantung pada banyak $s_v$ yang bernilai $1$. Jadi
$$0\le H(s,\mu_p)\le O(cL)-\mu(\lambda_F-\tfrac14)\sum_V(s_v-a)(1-s_v)-d\sum_{B_1\cup B_2}(1-s_j),$$
dengan $d>0$. Pada $B_1$ hal ini jelas karena $p$ bernilai nol di sana. Pada $B_2$ laju $\frac{h(1)-h(s)}{1-s}$ linear terhadap $s$, jadi cukup diperiksa di $s=a$ dan $s=1$. Akibatnya jumlah jarak $b_v$ ke $\{0,1\}$ dan jumlah kekurangan pada $B$ keduanya $O(cL)$.

*Jauh: $\mu^*+\frac1{10}\le\mu_p\le1$.* Untuk $\lambda$ tetap, $\sup_sH(s,\mu)$ cembung terhadap $\mu$. Selang itu dibagi menjadi 14 bagian, masing-masing dengan $\lambda$ rasional yang membuat $\sup_sH<0$ di kedua ujung. Jadi $p$ tidak dapat menang di sana.

*Menutup.* Pada kasus dekat, nilai $\sum\psi-\frac{n'(1-\mu)}2$ untuk $F$ dan $R$ positif, sedangkan jumlah berbobotnya $O(cL)$ dan $\lambda_F,\lambda_R$ terbatas dari bawah. Jadi keduanya $O(cL)$. Untuk $R$ ini berarti $\mu_p=\mu^*+O(\frac ck)$. Selisih $\sum\psi$ lawan kendala terhadap $p$ hanya melibatkan blok dan $B_2$, dan bergeser $O(cL)$ bila $s$ diganti nilai biner terdekat dan $\mu_p$ diganti $\mu^*$. Untuk $c$ kecil, kendala 3 dan 4 memberi klik seperti pada Teorema 17. $\square$

**Bagian komputer** (`sertifikat_tegas.py`, `.txt`):

| $\rho$ | $\lambda_F-\frac14$ | $\lambda_R$ | laju $B_2$ di $a$ dan $1$ | jauh: $\sup H/K$ terbesar |
| --- | --- | --- | --- | --- |
| $1$ | $\ge0.139$ | $\ge0.798$ | $\ge0.0189$ dan $\ge0.0128$ | $-0.0062$ (14 selang) |
| $\frac14$ | $\ge0.130$ | $\ge0.799$ | $\ge0.0124$ dan $\ge0.0098$ | $-0.0162$ (14 selang) |

Kasus dekat memakai aritmetika selang, kasus jauh memakai bilangan rasional eksak. Nilai $f,r,g$ dibulatkan ke 12 angka. Semua syarat berupa pertidaksamaan tegas, jadi bertahan untuk $c$ kecil.

**Batasan.** Untuk $\rho$ lain belum ada sertifikat. Pencarian titik kambang (`cari_rho.py`, `.txt`) dengan jangkar $G$ yang lebih dekat ke $p$ berhasil pada $\rho=4$ dengan 20K kriteria per kelompok, tetapi belum pada $\rho=9$ dan $\rho=19$ (Q.14).

**Peta sela, versi akhir.**

| Sela $\varepsilon$ | Fuzzy TOPSIS baku | TOPSIS tegas, radius umpan |
| --- | --- | --- |
| tetap | polinomial (Teorema 16) | polinomial (Teorema 16) |
| sebagai parameter | tidak ada $f(\frac1\varepsilon)\mathrm{poly}$, setiap domain (Teorema 17') | tidak ada $f(\frac1\varepsilon)\mathrm{poly}$, $\rho=1$ dan $\frac14$ (Teorema 19) |
| satu per polinomial | NP-hard kuat (Teorema 14) | NP-hard kuat (Teorema 11) |

### Uji (`klik_tegas.py`, `.txt`)

Semua graf 4 titik, $k=2,3,4$, $L=6$: 15 instance "ya" dan 18 instance "tidak" per baris. Skor dihitung dari definisi.

| Model | Instance "ya" | Instance "tidak" (pencarian lokal, 25 awal) |
| --- | --- | --- |
| fuzzy, $U=\infty$ dan $U=3$ | semua menang | tanpa penyangkal pada $c\le10^{-3}$ |
| tegas, $\rho=1$ | semua menang | tanpa penyangkal pada $c\le3\cdot10^{-5}$; pada $c=10^{-4}$ masih 10 yang dimenangkan nilai pecahan |
| tegas, $\rho=\frac14$ | semua menang | tanpa penyangkal pada $c=10^{-6}$; pada $c=10^{-5}$ masih 10 |

Pelanggaran pada $c$ besar sesuai dengan bukti, yang menuntut $c$ kecil. Semua 4096 penetapan biner untuk $k=2$ kalah pada setiap baris. Pencarian lokal bukan bukti.

**Penilaian jujur.** Tetapan $c$ pada versi tegas sangat kecil, jadi Teorema 19 menerangkan batas teoretis dan tidak berarti instance praktis sukar. Kerangka kodenya tetap milik Cygan dkk. Yang baru ialah cara memaksa peubah kontinu menjadi biner dengan sela $\Theta(\frac1k)$ pada data tegas, lewat dua lawan yang saling menahan.

### Literatur

- [*Resolving Rank Reversal in TOPSIS*, Informatica](https://informatica.vu.lt/journal/INFORMATICA/article/1356/text): syarat pertidaksamaan bagi pembalikan satu pasangan oleh satu alternatif baru yang unggul pada satu kriteria, untuk jarak Euclides, Manhattan, dan Chebyshev. Tanpa karakterisasi pemenang atau kompleksitas. Bagian akhir halamannya tidak terbaca.
- [*TOPSIS-RAD: Ranking According to Desires*](https://arxiv.org/pdf/2606.07253): contoh pembalikan oleh alternatif terdominasi dan usul batas normalisasi tetap. Tanpa teorema tentang umpan.
- Pencarian dengan istilah pemilu (*control by adding candidates*, *normalized range voting*) tidak memunculkan pendahulu baru.

### Hal yang gagal

- Rancangan pertama Teorema 19 memakai satu kelompok $B$. Tidak ada parameter yang memenuhi syarat lokal pada pencarian acak, sehingga $B$ dipecah dua.
- Sertifikat tunggal dengan $F$ dan $R$ untuk semua $\mu$ gagal pada $\mu$ besar bila $\rho=1$. Lawan ketiga $G$ menutupnya.

## Telaah Kesembilan, Kurasi, dan Setiap Radius (2026-12-28 pukul 17.32 WIB)

### Teorema 17' dan 19 (lolos)

*Teorema 17'.*

- *$\ell_0\le0$.* Fungsi cembung berada di atas perpanjangan tali busurnya di luar selang, jadi $0=e(0)\ge\ell(0)=\ell_0$. Benar. Karena $\beta\le1$, $K\ell_0\le\beta K\ell_0$, dan $K\ell_0+\sigma S^*=E^*$.
- *Suku kuadrat.* $e''\ge\frac29$ memberi $\ell-e\ge\frac19(s-a)(1-s)$. Benar.
- *Pembagian dengan $\beta$.* $\beta>0$ karena $s>0$. Semua suku yang memuat $\eta$ berorde $cLn'$. Benar.
- *Kendala 3 dan 4* homogen terhadap $\beta$, dan $1-\beta=O(\frac ck)$ menggeser ambang per blok hanya $O(\frac{cL}k)$.
- *Penjelasan.* Tetapan pada $Q=O(cL)$ membesar ketika $U\to1$. Untuk $U=1.25$ pencarian lokal menemukan jumlah jarak $b_v$ sampai sekitar $695\,cL$. Ini tidak melanggar bukti, tetapi $c$ harus jauh lebih kecil.

*Teorema 19.* Identitas $\sum_j\psi_\mu-\frac{n'(1-\mu)}2=\frac{A_i}2(\mu-\mu_i)$, kedua persamaan $\lambda$, laju pada $B_2$, dan langkah penutup dihitung ulang; semuanya benar. Sertifikatnya diulang dengan kode terpisah (`telaah_sela.py`, `.txt`): kasus dekat dengan barisan Sturm atas fungsi rasional eksak, kasus jauh dengan 40 selang dan $\lambda$ lain. Semua syarat bertahan. Pencarian langsung atas $F,R,G$ pada $c=0$ tidak menemukan kemenangan (sela terbaik $-10^{-13}$, di titik rancangan).

### Teorema 20 (setiap radius, tanpa bantuan komputer). Terbukti, lolos telaah

*Pernyataan Teorema 19 berlaku untuk setiap $\rho>0$ rasional tetap.* Ini menjawab Q.14 dan menggantikan sertifikat komputer.

**Gagasan kunci.** Satu lawan $J$ memaku kelompok $B_1$ di $s=1$ dan kelompok $B_2$ di $s=a$ **untuk semua $\mu$ sekaligus**. Caranya: di titik itu nilai $y=st$ milik $J$ pada $B_1$ sama dengan nilai $y$ milik $p$ pada $B_2$, sehingga $\psi_\mu$ keduanya sama untuk $\mu$ berapa pun. Setelah $B$ terpaku, satu sertifikat aljabar dengan $F$ dan $R$ cukup untuk semua $\mu$, jadi pemisahan kasus dekat dan jauh tidak diperlukan.

**Konstruksi.** Notasi seperti Teorema 19, $a=\frac1{1+\rho}\in(0,1)$. Kelompok $V$ berisi $K=kL$ kriteria; $B_1$ dan $B_2$ masing-masing $\beta K$ dengan $\beta$ bilangan bulat yang hanya bergantung pada $\rho$. Jadi $n'=(1+2\beta)K$. Titik rancangan $s^*$: separuh $V$ bernilai $1$ dan separuh $a$, $B_1$ bernilai $1$, dan $B_2$ bernilai $a$.

| Alternatif | $V$ | $B_1$ | $B_2$ | Peran |
| --- | --- | --- | --- | --- |
| $p$ | $\frac12$ | $0$ | $1$ | |
| $J$ | $\frac12$ | $a^+$ | $0$ | memaku $B_1$ dan $B_2$ |
| $F$ | $1$ | $0$ | $f$ | menahan $\sum s_v$ dari bawah |
| $R$ | $0$ | $r$ | $1$ | menahan $\sum s_v$ dari atas dan $\mu$ dari bawah |
| pengisi | $1$ | $1$ | $1$ | memunculkan $t=1$ pada $B_1$ |

Bilangan rasional $a^+=a+\Theta(\frac ck)$, $f$, dan $r$ dipilih supaya $CC$ ketiga lawan di $s^*$ lebih kecil daripada $CC_p$ sebesar $\Theta(\frac ck)$.

*Pilihan itu ada.* Pada $s^*$, $\sum_jy_{pj}=K(\frac{1+a}4+\beta a)<\frac{n'}2$, jadi $\mu^*=\mu_p(s^*)>0$. Nilainya rasional karena persamaannya linear terhadap $\mu$. Ketika $\beta\to\infty$, $\mu^*\to\frac{1-a}{1-a+a^2}\in(0,1)$, sehingga $\psi_{\mu^*}(a)$ menuju tetapan positif. Tulis $\bar\psi(t)$ untuk rerata $\psi_{\mu^*}(st)$ atas $s\in\{a,1\}$. Bilangan $r$ menyelesaikan $\beta\psi_{\mu^*}(r)=\bar\psi(\frac12)$, dan $f$ menyelesaikan $\beta(\psi_{\mu^*}(a)-\psi_{\mu^*}(af))=\bar\psi(1)-\bar\psi(\frac12)$. Untuk $\beta$ cukup besar keduanya berada di $(0,1)$.

*Lawan kendala* seperti pada Teorema 19: sama dengan $p$ kecuali pada blok yang terlibat, dan digeser $O(\frac1k)$ pada $B_1$ (naik) atau $B_2$ (turun).

**Ya ke ya.** Klik memberi $b^a=C(u_a)$, $s=1$ pada $B_1$, dan $s=a$ pada $B_2$. Semua lawan kalah dengan sela $\Theta(\frac1k)$ untuk $c$ tetap. Pengisi memiliki $CC\le\frac{(1-a)^2}{(1-a)^2+1+a^2}<\frac12<CC_p$, jadi selanya tetap. Umpan $t_j=\frac1{s_j}$ memiliki $N=0$ dan terakhir.

**Menang ke ya.** Misalkan $p$ menang dan $\mu=\mu_p$.

1. *$\mu$ terbatas jauh dari $\pm1$.* Pada $B_1$ $p$ memiliki $t=0$, jadi $N_p\ge\beta K$. Pada $B_2$ $M'_p\ge a^2\beta K$. Karena $N_p+M'_p\le n'$, $CC_p$ berada di antara dua tetapan di dalam $(0,1)$.
2. *$B$ terpaku.* Syarat (3) untuk $J$ dikurangi persamaan $p$ ialah
$$\sum_{B_1}\psi_\mu(a^+s_j)-\sum_{B_2}\psi_\mu(s_j)>0.$$
Turunan $\psi'_\mu(y)=(1-\mu)+2\mu y$ di antara dua tetapan positif untuk $y\in[a^2,1]$ dan $\mu$ pada langkah 1. Untuk $a^+$ diganti $a$ dan $s_j=1$ pada $B_1$, $s_j=a$ pada $B_2$, ruas kiri tepat nol **untuk setiap $\mu$**. Karena $s_j\le1$ pada $B_1$ dan $s_j\ge a$ pada $B_2$,
$$\sum_{B_1}(1-s_j)+\sum_{B_2}(s_j-a)=O(cL).$$
3. *$\mu\ge\mu^*-O(\frac ck)$.* $R$ bernilai nol pada $V$, jadi $CC_R$ hanya bergantung pada $B$. Menurut langkah 2, $\mu>\mu_R(s)\ge\mu_R(s^*)-O(\frac ck)$.
4. *Sertifikat.* Ambil $H$ seperti Teorema 19 dengan $\lambda_G=0$ dan
$$\lambda_F=\frac{\frac{1-\mu}2+\frac{(1+a)\mu}4}{(1-\mu)+(1+a)\mu},\qquad\lambda_R=\frac{A_p-\lambda_FA_F}{A_R}.$$
$\lambda_F$ ialah rerata berbobot $\frac12$ dan $\frac14$, jadi $\frac14<\lambda_F<\frac12$, dan jarak ke kedua ujungnya terbatas dari bawah karena $\mu$ terbatas jauh dari $0$ dan $1$. Karena $(1-y)^2+y^2\in[\frac12,1]$, semua $A_i\in[\frac{n'}2,n']$. Akibatnya $\lambda_R\ge\frac12-\lambda_F>0$. **Di sinilah komputer tidak lagi diperlukan.** Seperti pada Teorema 19, $\mu$ terhapus dari $H(s^*,\mu)$, dan $H$ tidak bergantung pada banyak $s_v$ yang bernilai $1$. Pergeseran $B$ menurut langkah 2 mengubah $H$ sebesar $O(cL)$. Jadi
$$0\le H(s,\mu)\le O(cL)-\mu(\lambda_F-\tfrac14)\sum_V(s_v-a)(1-s_v).$$
5. *Menutup.* Jumlah jarak $b_v$ ke $\{0,1\}$ ialah $O(cL)$. Syarat (3) untuk $F$ dan $R$ bernilai $O(cL)$, sehingga $\mu=\mu^*+O(\frac ck)$. Kendala 3 dan 4 lalu memberi klik seperti pada Teorema 19. $\square$

*Pemeriksaan kewajaran.* Untuk $\rho=\infty$ ($a=0$) gawai $J$ kosong, sebab $y=0$ pada $B_2$. Ini sesuai dengan Teorema 1': tanpa batas lantai masalahnya program linear. Tetapan pada bukti memburuk ketika $\rho\to\infty$ maupun $\rho\to0$.

**Yang perlu ditelaah sesi lain:** langkah 2 (berlaku untuk semua $\mu$ pada langkah 1, termasuk $\mu<0$), langkah 4 ($\lambda_R$ dan pengaruh pergeseran $B$), dan keberadaan $f,r$.

### Uji (`klik_setiap_rho.py`, `.txt`)

Pada $c=0$, pencarian lokal dengan tiga nilai $s$ per kelompok atas $F,R,J$ tidak menemukan kemenangan untuk $\rho\in\{0.05,\frac14,1,4,9,19\}$. Calon terbaiknya berada di titik rancangan (jarak per $K$ paling besar $10^{-5}$); pada $\rho=19$ solver tidak mencapai titik itu. Nilai $\beta$ yang dipakai berturut-turut $1,1,2,9,35,148$.

Reduksi klik pada semua graf 4 titik, $k=2,3,4$, $L=6$ (15 instance "ya", 18 instance "tidak", pencarian lokal 12 awal):

| $\rho$ | Instance "ya" | Instance "tidak" tanpa penyangkal | Masih dimenangkan nilai pecahan |
| --- | --- | --- | --- |
| $\frac14$ | semua menang | $c\le10^{-5}$ | $c=10^{-4}$: 10 |
| $1$ | semua menang | $c\le10^{-4}$ | $c=10^{-3}$: 18 |
| $4$ | semua menang | $c\le10^{-5}$ | $c=10^{-4}$: 18 |
| $9$ | semua menang | $c=10^{-6}$ | $c=10^{-5}$: 3 |

Pada $\rho=1$ dan $\frac14$ nilai $c$ yang cukup sudah lebih besar daripada pada Teorema 19. Pencarian lokal bukan bukti.

### Pencarian ulang

Dua pencarian dengan istilah *manipulation*, *phantom alternative*, dan *possible winner* tidak memunculkan pendahulu. Hasil terdekat ialah [kajian kompleksitas berparameter kendali pemilu pada prosedur amandemen dan suksesif (Algorithmica, 2025)](https://link.springer.com/article/10.1007/s00453-025-01304-0): kandidat tambahannya berasal dari daftar tetap, tanpa kriteria berganda. Hanya separuh pertama halamannya terbaca. Abstrak Cygan dkk. dibuka ulang dan sesuai dengan kutipan.

### Kurasi

RS-0006 diperbarui dengan Teorema 12, 14, 16, 17', 19, serta Proposisi 13, 15, dan 18, dan diberi bidang fuzzy. Teorema 20 belum ditampilkan karena belum ditelaah sesi lain.

### Hal yang gagal

- Pada pencarian lokal Teorema 17' untuk $c=10^{-4}$, solver sering tidak bergerak. Angka kecil pada baris itu bukan bukti bahwa jaraknya kecil.
- Dua pembukaan halaman (PDF Cygan dkk. dan repositori Nottingham) gagal karena izin tidak terjawab.

## Telaah Kesepuluh (2026-12-28 pukul 20.32 WIB)

### Teorema 20 (lolos)

- *Langkah 1 dan 2.* $\psi'_\mu(y)=(1-\mu)+2\mu y$ linear terhadap $y$, jadi cukup diperiksa di ujung: $1+\mu$ di $y=1$ dan $1-\mu(1-2a^2)$ di $y=a^2$. Keduanya positif untuk $|\mu|<1$, termasuk $\mu<0$. Penggantian $a$ dengan $a^+$ hanya menambah $O(\beta K\frac ck)=O(cL)$. Benar.
- *Langkah 3.* $R$ bernilai nol pada $V$, sehingga $V$ menyumbang tetapan pada $N_R$. Benar.
- *Langkah 4.* $A_p-\lambda_FA_F\ge n'(\frac12-\lambda_F)$ dan $A_R\le n'$, jadi $\lambda_R\ge\frac12-\lambda_F>0$. Fungsi per kriteria pada $V$ kuadrat dengan koefisien $\mu(\lambda_F-\frac14)>0$, sehingga selisihnya terhadap tali busur tepat $\mu(\lambda_F-\frac14)(s-a)(1-s)$. Benar.
- *Keberadaan $f$ dan $r$.* Syaratnya $\beta>\bar\psi(\frac12)$ dan $\beta\psi_{\mu^*}(a)>\bar\psi(1)-\bar\psi(\frac12)$. Untuk $\beta\to\infty$, $\psi_{\mu^*}(a)\to1-\mu^*>0$, jadi keduanya terpenuhi. Benar.
- *Kedudukan alternatif.* Pada setiap kelompok nilai $t=0$ dan $t=1$ sama-sama muncul, dan umpan $t_j=\frac1{s_j}\le1+\rho$ berada dalam radius. Benar.

Kode terpisah dengan bilangan rasional (`telaah_setiap_rho.py`, `.txt`) memeriksa langkah 2, 4, dan keberadaan $f,r$ pada 1500 pasangan $(\rho,\mu)$ acak dengan $\rho$ dari $\frac1{40}$ sampai $200$. Tidak ada pelanggaran.

## Langkah Berikutnya

1. ~~Telaah Teorema 20.~~ Lolos, 2026-12-28 pukul 20.32 WIB.
2. (Selesai, 2026-12-29.) Kurasi berikutnya: ganti Teorema 19 dengan Teorema 20 pada RS-0006 (butir 10, langkah rencana 4, dan pertanyaan terbuka tentang $\rho$).
3. **Q.13:** dapatkah faktor $\ln\frac1\varepsilon$ pada pangkat Teorema 16 dihapus, seperti pada *Closest String*?
4. **Q.11 (sisa):** versi eksak untuk $d$ tetap, mulai dari $d=1$.
5. **Q.10 (sisa):** kompleksitas bila umpan harus kalah pada model Teorema 12.
6. **Q.7 (sisa):** radius eksak bila atap boleh naik. **Q.9** dan Q.1 seperti semula. Baca Telgen dan Timmer (2016) bila naskahnya tersedia.
7. Teori L-006 sudah cukup untuk satu naskah. Sesudah telaah di atas, sebaiknya eksplorasi beralih ke gagasan lain.
