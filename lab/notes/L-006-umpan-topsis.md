# L-006: Siapa yang Dapat Dimenangkan dengan Menambah Alternatif Umpan pada TOPSIS

- **Asal:** gagasan baru, berdekatan dengan PB-001 (kestabilan peringkat fuzzy TOPSIS) dan L-001 (ketahanan terhadap bobot).
- **Tahap:** Penguji. Teorema 1, Akibat 2, dan Teorema 3 lolos telaah (2026-12-27 pukul 17.32 WIB). Teorema 1', Proposisi 5, dan Teorema 4 **menunggu telaah sesi lain**.
- **Sesi:** 2026-12-27 pukul 14.32 WIB (penyusun); 2026-12-27 pukul 17.32 WIB (penguji Teorema 1 sampai 3, penyusun Teorema 1', Proposisi 5, dan Teorema 4).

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
- **Q.4 (geseran terkecil).** Berapa rentang terkecil yang membuat $p$ menang? Ini dapat menjadi ukuran ketahanan terhadap umpan, sejajar dengan radius bobot pada L-001.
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

### Teorema 1' (satu umpan cukup, semua $q\ge1$). Terbukti, menunggu telaah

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

### Proposisi 5 (kasus mudah). Terbukti, menunggu telaah

1. *Lantai bebas.* Bila $L_j=-\infty$ untuk semua $j$, himpunan yang dapat dimenangkan sama untuk setiap pilihan atap $U_j\ge M_j$, dan keputusannya satu program linear dengan $n$ peubah. (Teorema 1' memakai $u=M$.)
2. *$q=1$.* Pada domain kotak mana pun, keputusannya program linear. Untuk $q=1$ berlaku $N_i+M'_i=\sum_jw_j$, jadi $p$ menang tepat bila $\sum_jw_js_j(x_{pj}-x_{ij})>0$ untuk semua $i\ne p$, dengan $s_j=1/(u_j-l_j)$ yang bebas mengisi selang $\big[\frac1{U_j-L_j},\frac1{M_j-m_j}\big]$ (ujung kiri $0$ dan terbuka bila domainnya tak terbatas).

### Teorema 4 (lantai terikat, atap bebas, $q=2$). Terbukti, menunggu telaah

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

## Langkah Berikutnya

1. Sesi penguji lain: telaah Teorema 1' (terutama $z_{pj}=0$), Proposisi 5, dan Teorema 4 (konstanta jangkar $19.2$, $33$, dan $5\cdot10^5$).
2. Q.4: definisikan radius umpan sebagai perbesaran rentang ke bawah terkecil yang memenangkan $p$. Pada lantai terikat keputusannya mungkin sukar, jadi mulai dari satu faktor bersama untuk semua kriteria.
3. Q.1: algoritma untuk $m$ tetap atau $n$ tetap pada lantai terikat.
4. Q.5 (fuzzy): $\alpha_j$ harus dipakai bersama oleh tiga koordinat, sedangkan garis singgung memberi tiga nilai berbeda, jadi Teorema 1' tidak langsung meluas.
