# L-005: Revisi Paling Sedikit agar Perbandingan Fuzzy Lengkap Konsisten dalam Toleransi

- **Asal:** gagasan baru; masalah perbaikan matriks perbandingan berpasangan pada AHP dan relasi preferensi fuzzy
- **Bidang:** pengambilan keputusan fuzzy, optimasi kombinatorial pada graf lengkap, algoritma hampiran
- **Tahap:** Tampil sebagai RS-0005 (Teorema 1 sampai 3 dan Proposisi 4 sampai 8 lolos telaah; Proposisi 9, 10, dan batas $\alpha$ lolos telaah 2026-12-27 pukul 11.32 WIB)
- **Sesi:** 2026-12-26 pukul 11.32 WIB (penyusun); 2026-12-26 pukul 14.32 WIB (penguji Teorema 1 sampai 3, penyusun Proposisi 4); 2026-12-26 pukul 17.32 WIB (penguji Proposisi 4, kurasi); 2026-12-26 pukul 20.32 WIB (penyusun Proposisi 5 sampai 7, pembacaan sumber kesukaran selimut titik); 2026-12-26 pukul 23.32 WIB (penguji Proposisi 5 sampai 7, percobaan AHP buatan); 2026-12-27 pukul 02.32 WIB (pemeriksaan pendahulu *dense CSP*, uji cara gabungan); 2026-12-27 pukul 05.32 WIB (kurasi, penyusun Proposisi 8); 2026-12-27 pukul 08.32 WIB (penguji Proposisi 8, penyusun Proposisi 9 dan 10); 2026-12-27 pukul 11.32 WIB (penguji Proposisi 9, 10, dan batas $\alpha$; uji ketajaman faktor $6$)

## Masalah

Ada $n$ alternatif. Setiap pasangan $i<j$ dibandingkan dan menghasilkan bilangan $a_{ij}$ (logaritma nisbah pada AHP, atau selisih pada relasi preferensi aditif), dengan $a_{ji}=-a_{ij}$. Setiap perbandingan memiliki toleransi. Pada perbandingan fuzzy segitiga simetris, potongan-$\alpha$ memberi selang $[a_{ij}-r,a_{ij}+r]$; skala dapat dipilih sehingga $r=1$.

Bobot $w\in\mathbb R^n$ **memenuhi** pasangan $ij$ pada toleransi $t$ bila $|a_{ij}-(w_j-w_i)|\le t$. Tulis $\mathrm{OPT}$ untuk banyak pasangan paling sedikit yang dilanggar pada toleransi $1$. Inilah banyak perbandingan paling sedikit yang harus ditanyakan ulang supaya ada satu bobot yang serasi dengan semua perbandingan.

Memeriksa apakah $\mathrm{OPT}=0$ mudah (sistem kendala selisih). Pertanyaannya: seberapa baik $\mathrm{OPT}$ dapat dihampiri, dan apa yang diperoleh bila toleransi dilonggarkan sedikit menjadi $1+\delta$?

Algoritma disebut **hampiran-$(C,1+\delta)$** bila keluarannya melanggar paling banyak $C\cdot\mathrm{OPT}$ pasangan pada toleransi $1+\delta$. $\mathrm{OPT}$ tetap diukur pada toleransi $1$.

## Literatur yang Dibuka (2026-12-26)

Semua dibaca lewat alat baca halaman, bukan naskah penuh baris demi baris.

- [Bozóki, Fülöp, Poesz, On pairwise comparison matrices that can be made consistent by the modification of a few elements (2011)](https://core.ac.uk/download/12355367.pdf): revisi paling sedikit menuju konsistensi **tepat**; syarat untuk satu, dua, dan tiga revisi, serta program bulat 0-1.
- [Bozóki, Fülöp, Poesz, On reducing inconsistency of pairwise comparison matrices below an acceptance threshold](https://arxiv.org/pdf/1311.0748): revisi paling sedikit sampai indeks inkonsistensi di bawah ambang, lewat program 0-1 konveks. Tidak ada klaim kompleksitas atau jaminan hampiran.
- [Voting algorithms for unique games on complete graphs (2021)](https://ar5iv.arxiv.org/html/2110.11851) (sebagian): kendala $x_u-x_v=c_{uv}$ pada $\mathbb Z_q$ di graf lengkap; algoritma poros berfaktor $3$ dan algoritma pemungutan suara. Persamaan tepat, tanpa toleransi, pada bagian yang terbaca.
- [Kenkre dkk., On the Approximability of Digraph Ordering (2015)](https://arxiv.org/pdf/1507.00662): penghapusan busur supaya tidak ada lintasan sepanjang $k$; hampiran-$k$ dan kesukaran $\lfloor k/2\rfloor-\varepsilon$. Tidak ada pelonggaran toleransi.
- [Svensson, Hardness of Vertex Deletion and Project Scheduling (2013)](https://arxiv.org/pdf/1206.3408): Teorema 1.1, dipakai pada Teorema 3 di bawah.
- [Cohen-Addad dkk., Fitting Metrics and Ultrametrics with Minimum Disagreements (2022)](https://arxiv.org/pdf/2208.13920) (sebagian): mengubah entri paling sedikit supaya menjadi metrik atau ultrametrik. Targetnya bukan selisih potensial dan tidak bertoleransi.
- [Maximum Satisfiability of Simple Temporal Problems (2026)](https://arxiv.org/pdf/2607.23785): kendala selisih berselang pada graf sembarang, kompleksitas parameter. Graf lengkap, hampiran, dan pelonggaran tidak dibahas.
- [Dabrowski dkk., KR 2026](https://proceedings.kr.org/2026/24/kr2026-0024-dabrowski-et-al.pdf): klasifikasi parameter untuk penghapusan kendala temporal. Tanpa graf lengkap dan pelonggaran.
- [Approximation algorithms for satisfiable and nearly satisfiable ordering CSPs (2026)](https://arxiv.org/pdf/2603.30020) (sebagian): masalah urutan tanpa jarak bilangan real.

Halaman AAAI 2022 *Resolving Inconsistencies in Simple Temporal Problems* menolak akses dan tidak dipakai sebagai sumber.

**Sintesis.** Literatur AHP merumuskan revisi paling sedikit sebagai program bulat tanpa jaminan waktu polinomial. Literatur algoritma memiliki jaminan untuk persamaan tepat pada graf lengkap, dan hasil parameter untuk kendala berselang pada graf sembarang. Keduanya tidak bertemu.

**Celah.** Pada artikel yang diperiksa, revisi paling sedikit pada perbandingan **lengkap dengan toleransi**, beserta pertukaran antara banyak revisi dan pelonggaran toleransi, belum dibahas.

## Hasil (terbukti 2026-12-26 pukul 11.32 WIB; Teorema 1 sampai 3 lolos telaah pukul 14.32 WIB)

### Teorema 1 (poros sederhana)

*Ada poros $i$ sehingga $w_j=a_{ij}$ melanggar paling banyak $3\,\mathrm{OPT}$ pasangan pada toleransi $3$.*

*Bukti.* Misalkan $w^*$ optimum dan $B$ himpunan pasangan yang dilanggarnya. Pilih $i$ dengan derajat $d$ terkecil pada $B$, jadi $d\le2\,\mathrm{OPT}/n$. Tulis $D_{jk}=|a_{ij}+a_{jk}-a_{ik}|$, yaitu galat pasangan $jk$ di bawah $w_j=a_{ij}$. Bila $ij,ik,jk\notin B$, maka $D_{jk}\le3$. Pasangan lain adalah anggota $B$ yang tidak memuat $i$, atau memuat salah satu dari $d$ tetangga buruk $i$. Banyaknya paling besar
$$\mathrm{OPT}-d+d(n-2)\le3\,\mathrm{OPT}.\qquad\square$$

Ini penyesuaian langsung dari algoritma poros untuk persamaan tepat, jadi bukan kontribusi utama.

### Teorema 2 (batas atas untuk setiap $\delta$)

*Untuk setiap $0<\delta\le4$ ada algoritma hampiran-$(12/\delta,\,1+\delta)$ berwaktu polinomial.*

*Algoritma.* Untuk setiap poros $i$, buang pasangan $jk$ dengan $D_{jk}>3$. Lalu selesaikan program linear
$$\min\sum_{jk}y_{jk},\qquad |a_{jk}-(w_k-w_j)|\le1+y_{jk},\quad y\ge0,\quad w_i=0,\quad |w_j-a_{ij}|\le1,$$
atas pasangan yang tersisa. Keluarkan $w$ terbaik di antara semua poros pada toleransi $1+\delta$.

*Bukti.* Pakai poros $i$ dari Teorema 1 dengan $w^*_i=0$. Bentuk $w'$ dari $w^*$ dengan mengganti $w^*_j$ menjadi $a_{ij}$ bagi setiap tetangga buruk $j$. Maka $w'$ layak pada program linear.

- Pasangan yang memuat $i$ selalu terpenuhi, karena jendelanya berjari-jari $1$.
- Pada pasangan tersisa, setiap $w$ dalam jendela memiliki $|a_{jk}-(w_k-w_j)|\le D_{jk}+2\le5$. Jadi $y_{jk}\le4$ sudah cukup.
- Pasangan $jk$ tanpa tetangga buruk $i$ dan di luar $B$ dipenuhi $w'$ dengan $y_{jk}=0$, dan tidak pernah dibuang.

Misalkan $r$ banyak pasangan yang dibuang dan $q$ banyak pasangan tersisa yang dilanggar $w'$. Hitungan Teorema 1 memberi $r+q\le3\,\mathrm{OPT}$, dan nilai program linear paling besar $4q$. Pasangan tersisa yang dilanggar solusi program linear pada toleransi $1+\delta$ memiliki $y_{jk}>\delta$, jadi banyaknya kurang dari $4q/\delta$. Totalnya paling besar $r+4q/\delta\le\frac4\delta(r+q)\le\frac{12}\delta\mathrm{OPT}$. $\square$

**Perluasan.** Bila toleransi pasangan $r_{jk}\in[1,\kappa]$ berbeda-beda, bukti yang sama memberi faktor $12\kappa/\delta$ untuk $0<\delta\le4\kappa$ pada toleransi $(1+\delta)r_{jk}$: jendela poros berjari-jari $r_{ij}$, pasangan dibuang bila $D_{jk}>r_{ij}+r_{ik}+r_{jk}$, dan kelebihannya paling besar $2(r_{ij}+r_{ik})\le4\kappa$.

**Komputasi.** Program linear ini adalah dual masalah aliran berongkos minimum, jadi dapat diselesaikan secara kombinatorial.

### Teorema 3 (batas bawah)

*Misalkan Unique Games Conjecture (UGC) benar dan $P\ne NP$. Untuk setiap $0<\delta<\frac13$ dan $\eta>0$ tidak ada algoritma hampiran-$(\frac1{3\delta}-\eta,\,1+\delta)$ berwaktu polinomial. Pada toleransi tepat ($\delta=0$) tidak ada faktor konstan apa pun.*

*Bahan.* Teorema 1.1 Svensson: untuk $k\ge2$ dan $\varepsilon>0$ tetap, di bawah UGC, sukar membedakan digraf $D=(V,A)$ dengan $n$ titik berikut.

- YA: ada $X\subset V$ dengan $|X|\le(\frac1k+\varepsilon)n$ sehingga $D-X$ tidak memiliki lintasan dengan $k$ titik. (Ukuran ini mengikuti pernyataan aslinya: ada $k$ himpunan lepas berukuran paling sedikit $\frac{1-\varepsilon}kn$, dan $k-1$ di antaranya bersama-sama menginduksi graf tanpa lintasan seperti itu.)
- TIDAK: setiap $\varepsilon n$ titik menginduksi graf yang memiliki lintasan dengan $n^{1-\varepsilon}$ titik.

*Konstruksi.* Ambil $\theta=\frac1{k-1}$ dan $M=H=n$. Unsurnya: $v^-$ dan $v^+$ untuk setiap titik $v$; $M$ unsur antara $p$ untuk setiap busur $uv$; $H$ poros $A$ dan $H$ poros $B$. Tulis $x$ untuk bobot.

| Pasangan | Kendala pada toleransi $1$ | Yang dipakai |
| --- | --- | --- |
| poros $A$ dan unsur bukan poros $s$ | $x_s-x_A\in[-\frac12,\frac32]$ | $x_s\ge x_A-\frac12$ |
| poros $B$ dan unsur bukan poros $s$ | $x_s-x_B\in[-\frac32,\frac12]$ | $x_s\le x_B+\frac12$ |
| poros $A$ dan poros $B$ | $x_B-x_A\in[-2,0]$ | $x_B\le x_A$ |
| $v^-$ dan $v^+$ | $x_{v^+}-x_{v^-}\in[\theta,2+\theta]$ | naik paling sedikit $\theta$ |
| $u^+,p$ dan $p,v^-$ untuk busur $uv$ | selisih dalam $[0,2]$ | $x_{u^+}\le x_p\le x_{v^-}$ |
| lainnya | $a=0$, selisih dalam $[-1,1]$ | tidak mengikat |

Gagasan kuncinya ada pada baris terakhir. Semua unsur bukan poros terkurung dalam jendela sepanjang $1$, sehingga pasangan dengan $a=0$ terpenuhi dengan sendirinya. Dengan begitu graf lengkap dapat meniru graf sembarang.

*Kasus YA.* Letakkan semua poros di $0$. Titik di luar $X$ dibagi menjadi $k-1$ lapis $\ell=0,\dots,k-2$ menurut lintasan terpanjang yang berakhir di titik itu, lalu $x_{v^-}=-\frac12+\ell\theta$ dan $x_{v^+}=x_{v^-}+\theta$. Untuk $v\in X$ ambil $x_{v^-}=\frac12$ dan $x_{v^+}=-\frac12$. Maka $x_{u^+}\le x_{v^-}$ untuk setiap busur, dan unsur antara diletakkan di antaranya. Hanya pasangan $v^-v^+$ dengan $v\in X$ yang dilanggar, jadi $\mathrm{OPT}\le(\frac1k+\varepsilon)n$.

*Kasus TIDAK.* Misalkan $\delta<\theta/3$ dan ada $x$ yang melanggar kurang dari $(1-\varepsilon)n$ pasangan pada toleransi $1+\delta$.

1. Banyak pelanggaran kurang dari $H$. Jadi ada poros $A$ yang semua pasangannya dengan unsur bukan poros dan dengan poros $B$ terpenuhi, dan ada poros $B$ dengan sifat serupa. Semua unsur bukan poros terletak pada selang sepanjang paling besar $1+3\delta$.
2. Banyak pelanggaran kurang dari $M$. Jadi setiap busur $uv$ memiliki unsur antara yang kedua pasangannya terpenuhi, sehingga $x_{v^-}\ge x_{u^+}-2\delta$.
3. Lebih dari $\varepsilon n$ titik $v$ memenuhi $x_{v^+}-x_{v^-}\ge\theta-\delta$. Pada titik-titik itu ada lintasan dengan $P=n^{1-\varepsilon}$ titik. Sepanjang lintasan itu $P(\theta-\delta)-2(P-1)\delta\le1+3\delta$, jadi $P(\theta-3\delta)\le1+\delta$. Ini mustahil untuk $n$ besar.

Jadi setiap $x$ melanggar paling sedikit $(1-\varepsilon)n$ pasangan pada toleransi $1+\delta$. Nisbahnya $\frac{1-\varepsilon}{1/k+\varepsilon}\to k$. Ambil $k$ terbesar dengan $k-1<\frac1{3\delta}$, sehingga $k\ge\frac1{3\delta}$. Untuk $\delta=0$, $k$ boleh sembarang. $\square$

**Kesimpulan.** Di bawah UGC, faktor terbaik $C^*(\delta)$ memenuhi $\frac1{3\delta}\le C^*(\delta)\le\frac{12}\delta$ untuk $0<\delta<\frac13$. Jadi harga ketelitian toleransi tepat berorde $\Theta(1/\delta)$.

**Arti.** Menuntut toleransi persis membuat masalah ini tidak dapat dihampiri dengan faktor konstan. Pelonggaran 10% sudah memberi jaminan, dan ongkosnya berbanding terbalik dengan pelonggaran. Untuk pembuat keputusan, ini membenarkan prosedur "tanyakan ulang pasangan yang ditunjuk, dengan ambang sedikit lebih longgar".

## Uji Komputasi (`lab/code/L-005/revisi_paling_sedikit.py`)

- *Mode `rasio`:* 240 instance dengan $5\le n\le8$ dari empat pembangkit (solusi tersembunyi dengan pencilan, nilai kisi, galat di batas toleransi, nilai dekat $1$). Optimum dihitung dengan program bulat. Hitungan $r+q\le3\,\mathrm{OPT}$ (dalam bentuk $r+\mathrm{LP}/4$), batas $12/\delta$, dan Teorema 1 tidak pernah dilanggar. Nisbah terbesar program linear terhadap $\mathrm{OPT}$ adalah $1.50$ pada $\delta=0.1$ dan $1.00$ pada $\delta\ge0.25$. Poros sederhana memberi $7.00$ pada $\delta=0.1$ dan $2.50$ pada $\delta=1$. Instancenya kecil dan acak, jadi angka ini **tidak** menunjukkan perilaku terburuk.
- *Mode `gadget`:* sembilan digraf dengan 3 sampai 4 titik dan $k\le4$ (16 sampai 40 unsur). $\mathrm{OPT}$ konstruksi sama dengan penghapusan titik minimum pada semuanya, dan semua program bulat selesai optimal. Di sini $M$ dan $H$ diambil satu lebih besar daripada jawabannya, bukan $n$.
- *Mode `jendela`:* untuk $k\in\{2,3,4,6\}$ dan empat panjang lintasan, $\delta$ terkecil yang membuat lintasan $P$ titik layak tidak pernah di bawah batas $P(\theta-3\delta)\le1+\delta$, dan mendekatinya ketika $P$ membesar.

## Yang Perlu Diperiksa Penguji

1. Pembacaan Teorema 1.1 Svensson dari naskah aslinya, termasuk arti "lintasan sepanjang $k$" (banyak titik) dan ukuran $X$.
2. Langkah 1 kasus TIDAK: keberadaan sepasang poros bersih $A$ dan $B$ sekaligus.
3. Teorema 2 bila poros terbaik memiliki $d=0$, dan pasangan buangan yang memuat tetangga buruk.
4. Apakah Teorema 2 atau 3 sudah ada pada literatur *min-CSP* di graf lengkap, *robust synchronization*, atau *correlation clustering* berjarak.
5. Apakah $a_{ij}$ pada konstruksi termasuk skala yang wajar untuk AHP. Nilainya terbatas pada $[-2,2]$ kali toleransi, jadi kesukarannya tidak bergantung pada nilai ekstrem.

## Telaah (2026-12-26 pukul 14.32 WIB, sesi penguji)

**Sumber yang dibuka sesi ini.**

- [Svensson, versi Theory of Computing 9 (2013)](https://zesty2.cs.uchicago.edu/articles/v009a024/v009a024.pdf) dan [versi arXiv](https://arxiv.org/pdf/1206.3408): Teorema 1.1 dibaca langsung. Masukan DVD adalah DAG. Panjang lintasan dihitung dengan **banyak titik** (catatan kaki 1). Kelengkapan: ada $k$ himpunan lepas $V_1,\dots,V_k$ dengan $|V_i|\ge\frac{1-\varepsilon}k|V|$, dan gabungan sembarang $k-1$ di antaranya menginduksi graf tanpa lintasan dengan $k$ titik. Kekokohan: setiap subgraf terinduksi dengan $\varepsilon|V|$ titik memiliki lintasan dengan $|V|^{1-\varepsilon}$ titik. Ini sama dengan pemakaian pada Teorema 3.
- [*A Randomized Rounding Approach for DAG Edge Deletion* (2025)](https://arxiv.org/pdf/2507.07943): ringkasan kesukaran DVD($k$) dan DED($k$). Menurut artikel ini, reduksi dari selimut titik memberi kesukaran NP faktor $\sqrt2$ untuk DVD($k$), $k\ge2$, dengan memakai hasil Khot, Minzer, dan Safra. Tidak ada hasil dwikriteria. (Nama penulis belum dicatat dari halaman; perlu dilengkapi sebelum dikutip.)
- [Khot, Minzer, Safra, Annals of Mathematics 198 (2023)](https://annals.math.princeton.edu/2023/198-1/p01): abstrak menyebut perbaikan kesukaran selimut titik atas Dinur dan Safra, tanpa angka pada halaman itu.
- [*Fitting Euclidean Distances with Minimum Disagreements* (2026)](https://arxiv.org/pdf/2612.07493): skema hampiran $(1+\varepsilon)$ untuk banyak pasangan yang dilanggar pada realisasi jarak Euclides berdimensi tetap (termasuk garis), dengan kesamaan **tepat**. Versi bertoleransi (galat relatif $\gamma$) disebut sebagai pertanyaan terbuka. Perbedaannya: jarak tak bertanda, bukan selisih bertanda, dan tidak ada pertukaran dengan toleransi.
- [*Min-CSPs on Complete Instances* (2024)](https://arxiv.org/abs/2410.19066) dan [bagian III (2026)](https://arxiv.org/pdf/2611.13635): alfabet berhingga; domain tak berhingga, kendala selisih, dan pelonggaran toleransi tidak dibahas.
- [Chubarian dan Sidiropoulos, *Computing Bi-Lipschitz Outlier Embeddings into the Line* (2020)](https://ar5iv.labs.arxiv.org/html/2002.10039): pencilan berupa **titik**, distorsi multiplikatif, jaminan dwikriteria $(O(c^6k\log^{5/2}n),O(c^{13}))$. Bukan pencilan pasangan.
- [Fan dkk., *Learning Lines with Ordinal Constraints* (APPROX 2020)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol176-approx-random2020/LIPIcs.APPROX-RANDOM.2020.45/LIPIcs.APPROX-RANDOM.2020.45.pdf): kendala urutan tripel pada instance rapat, tanpa jarak dan toleransi.
- [Huang dkk., *Translation Synchronization via Truncated Least Squares* (NIPS 2017)](https://people.csail.mit.edu/xrhuang/publications/TranSync.pdf): pemulihan $x$ dari $x_i-x_j$ berderau dengan pencilan; jaminan pemulihan bila tiap titik memiliki sedikit pengukuran salah, tanpa nisbah hampiran terhadap banyak pencilan paling sedikit.
- [Tu dkk., *Optimization Models to Meet the Conditions of Order Preservation in the AHP* (2024)](https://arxiv.org/html/2411.02227v1): program bulat campuran yang meminimumkan banyak entri yang direvisi (dengan bobot besar) ditambah besar perubahan; praktis untuk $3\le n\le9$, tanpa jaminan hampiran.

Halaman PMC untuk Huang dkk. dibatasi oleh layanan pengambil halaman; versi PDF penulis dipakai.

**Pencarian ulang.** Istilah yang dipakai: *min-CSP complete instances*, *minimum disagreements*, *outlier embedding into the line*, *translation synchronization outliers*, *minimum feasible subsystem difference constraints*, dan *AHP minimum number of modified judgments*. Pada artikel yang diperiksa, revisi paling sedikit pada perbandingan lengkap bertoleransi dengan jaminan hampiran dan pelonggaran toleransi belum dibahas. Yang paling dekat adalah artikel jarak Euclides (2026), yang justru menyebut versi bertoleransi sebagai pertanyaan terbuka untuk jarak tak bertanda.

**Teorema 1 (lolos).** Bila $ij,ik,jk\notin B$ dan $w^*_i=0$, maka $D_{jk}\le|a_{ij}-w^*_j|+|a_{ik}-w^*_k|+|a_{jk}-(w^*_k-w^*_j)|\le3$. Pasangan yang memuat tetangga buruk dihitung berlebih (pasangan dengan dua tetangga buruk terhitung dua kali), dan ini hanya melonggarkan batas. Dengan $d\le2\,\mathrm{OPT}/n$ diperoleh $\mathrm{OPT}+d(n-3)<3\,\mathrm{OPT}$.

**Teorema 2 (lolos).** Hal yang diminta diperiksa:

- Bila $d=0$, maka $w'=w^*$ dan $r+q\le\mathrm{OPT}$, jadi batasnya malah lebih baik.
- Pasangan yang dibuang ($D_{jk}>3$) selalu termasuk himpunan hitungan Teorema 1, karena sekurang-kurangnya satu dari $ij,ik,jk$ berada di $B$. Pasangan tersisa yang dilanggar $w'$ juga termasuk himpunan itu, dan keduanya saling lepas. Jadi $r+q\le3\,\mathrm{OPT}$.
- Untuk pasangan tersisa dan $w$ dalam jendela, $|a_{jk}-(w_k-w_j)|\le D_{jk}+|a_{ik}-w_k|+|a_{ij}-w_j|\le5$, jadi $y_{jk}\le4$. Kelayakan $w'$ pada jendela: tetangga baik memenuhi $|a_{ij}-w^*_j|\le1$, tetangga buruk tepat di $a_{ij}$.
- Penormalan $w_i=0$ sah karena masalahnya tak berubah oleh translasi.
- Syarat $\delta\le4$ dipakai pada $r\le\frac4\delta r$.

**Teorema 3 (lolos).** Diperiksa ulang baris demi baris:

- *Kasus YA.* Jendela: $x_{v^+}\le-\frac12+(k-1)\theta=\frac12$. Pasangan $v^-v^+$: $a=1+\theta$ dan selisih $\theta$, jadi galatnya $1$. Busur $uv$ di luar $X$: lapis $v$ paling sedikit lapis $u$ ditambah satu, jadi $x_{v^-}\ge x_{u^-}+\theta=x_{u^+}$. Busur yang menyentuh $X$: $x_{u^+}=-\frac12$ atau $x_{v^-}=\frac12$. Ukuran $|X|\le n-(k-1)\frac{1-\varepsilon}kn\le(\frac1k+\varepsilon)n$.
- *Langkah 1 kasus TIDAK.* Setiap pasangan yang dilanggar menyentuh paling banyak satu poros $A$ (pasangan $A$–$A$ tidak dipakai). Kurang dari $H$ pelanggaran berarti ada poros $A$ yang bersih, dan begitu pula poros $B$. Pasangan $A$–$B$ di antara keduanya termasuk pasangan poros $A$ yang bersih. Dari $a=-1$ diperoleh $x_B\le x_A+\delta$, jadi jendela unsur bukan poros sepanjang paling besar $1+3\delta$.
- *Langkah 2 dan 3.* Benar. Masukan Svensson adalah DAG, jadi pelapisan pada kasus YA terdefinisi.
- *Pemilihan $k$.* $k$ terbesar dengan $k-1<\frac1{3\delta}$ memenuhi $k\ge\frac1{3\delta}$, dan $k\ge2$ untuk $\delta<\frac13$.

Kode `revisi_paling_sedikit.py` (mode `rasio` dan `jendela`) diulang dengan hasil yang sama, dalam sekitar 6 detik.

### Proposisi 4 (baru, terbukti 2026-12-26 pukul 14.32 WIB, menunggu telaah)

*Untuk $0\le\delta<\frac17$ ada reduksi yang mempertahankan hampiran dari selimut titik ke masalah revisi, dengan pelonggaran $1+\delta$. Akibatnya, untuk setiap $\eta>0$, hampiran-$(c-\eta,1+\delta)$ sama sukarnya dengan hampiran selimut titik berfaktor $c-\eta$. Dengan hasil yang dikenal, ini NP-sukar untuk $c=\sqrt2$ tanpa UGC, dan untuk $c=2$ di bawah UGC.*

*Konstruksi.* Pakai gadget Teorema 3 dengan $k=2$ ($\theta=1$) pada graf $G$ dengan $n$ titik yang sisinya diberi arah sembarang, serta $H=M=n$.

*Bukti.* Bila $X$ selimut titik, setiap busur menyentuh $X$. Penempatan kasus YA dengan satu lapis saja melanggar tepat $|X|$ pasangan pada toleransi $1$, jadi $\mathrm{OPT}\le\tau(G)$. Sebaliknya, misalkan $x$ melanggar $V$ pasangan pada toleransi $1+\delta$. Bila $V\ge n$, ambil semua titik sebagai selimut. Bila $V<n$, langkah 1 dan 2 Teorema 3 berlaku. Misalkan $S$ himpunan titik yang pasangan $v^-v^+$-nya dilanggar, jadi $|S|\le V$. Bila ada busur $uv$ dengan $u,v\notin S$, lintasan dua titik itu memberi $2(1-\delta)-2\delta\le1+3\delta$, yaitu $\delta\ge\frac17$, mustahil. Jadi $S$ selimut titik dengan $|S|\le V$, dan $S$ diperoleh dalam waktu polinomial. $\square$

Masukan selimut titik tidak perlu DAG, karena satu lapis saja sudah cukup.

**Arti.** Teorema 3 bersyarat UGC. Proposisi 4 memberi kesukaran tanpa UGC untuk $\delta<\frac17$, walaupun hanya faktor konstan. Sumber angka $\sqrt2$ saat ini adalah ringkasan pada artikel DED (2025); naskah Khot, Minzer, dan Safra harus dibaca sebelum dikutip.

**Uji (`reduksi_selimut_titik.py`).** Sebelas graf dengan 2 sampai 5 titik, arah acak, dan $H=M=\tau(G)+1$. Pada semuanya $\mathrm{OPT}(1)=\tau(G)$, $\mathrm{OPT}(1.14)\ge\tau(G)$, dan himpunan $S$ dari solusi optimum adalah selimut titik. Pada sisi tunggal dan segitiga, nilai optimum mulai turun pada $\delta=0.2$. Jadi ambang $\frac17$ pada bukti longgar, dan ambang yang benar untuk gadget kecil ini sekitar $\frac15$. Ini hanya teruji secara komputasi.

### Penilaian penguji

- Teorema 1 tetap penyesuaian langsung, bukan kontribusi.
- Teorema 2 dan 3 bersama-sama memberi pertukaran $\Theta(1/\delta)$ di bawah UGC. Hasilnya tidak langsung mengikuti teorema terbit: gagasan jendela pada Teorema 3 adalah bagian baru, dan Svensson hanya dipakai sebagai bahan.
- Kelemahan utama: jarak konstanta $\frac13$ dan $12$ masih lebar (faktor 36), dan nilai terapannya bergantung pada percobaan pada matriks AHP nyata (rencana langkah 4).
- Layak menjadi artikel di jurnal optimasi kombinatorial atau riset operasi bila Q.1 dirapatkan sedikit dan percobaan dilakukan. Kontribusi minimum (Teorema 2 dengan Proposisi 4) tetap bernilai tanpa UGC.
- Tidak gugur. Tahap naik dari Rencana ke Penguji. Sebelum Matang diperlukan telaah Proposisi 4 pada sesi lain dan pembacaan pernyataan kesukaran selimut titik dari sumber aslinya.

## Telaah Proposisi 4 (2026-12-26 pukul 17.32 WIB, sesi penguji)

Sesi ini tidak menyusun Proposisi 4. **Reduksinya lolos.** Yang diperiksa ulang:

1. *$\mathrm{OPT}\le\tau(G)$.* Semua poros di $0$. Untuk $v\notin X$: $x_{v^-}=-\frac12$, $x_{v^+}=\frac12$, selisih $1$ dan $a=2$, galat $1$. Untuk $v\in X$: $x_{v^-}=\frac12$, $x_{v^+}=-\frac12$, galat $3$, jadi dilanggar. Busur $uv$ memenuhi $x_{u^+}\le x_{v^-}$ karena $u\in X$ (maka $x_{u^+}=-\frac12$) atau $v\in X$ (maka $x_{v^-}=\frac12$). Unsur antara diletakkan di antaranya, dan semua pasangan lain dengan $a=0$ berada dalam jendela sepanjang $1$. Pasangan poros $A$–$A$ dan $B$–$B$ juga bernilai $a=0$ dan terpenuhi.
2. *Arah balik.* Bila $V<n=H=M$, langkah 1 dan 2 Teorema 3 berlaku tanpa memakai sifat DAG. Untuk busur $uv$ dengan $u,v\notin S$: $x_{v^+}-x_{u^-}\ge(1-\delta)-2\delta+(1-\delta)=2-4\delta$, sedangkan jendela memberi paling besar $1+3\delta$. Jadi $\delta\ge\frac17$. Hitungan benar.
3. *Sifat reduksi.* Keluaran hampiran-$(C,1+\delta)$ memberi selimut berukuran $|S|\le V\le C\,\mathrm{OPT}\le C\,\tau(G)$. Jadi reduksinya ketat (faktor dipertahankan tepat), dan ukurannya $O(n+n|E|)$ unsur. Kasus $V\ge n$ juga benar karena seluruh titik adalah selimut berukuran $n\le V$.
4. *Yang belum.* Angka $\sqrt2$ (NP) dan $2$ (UGC) untuk selimut titik belum dibaca dari sumber aslinya. Pernyataan yang sah saat ini: **setiap** faktor kesukaran selimut titik berpindah ke masalah revisi untuk $\delta<\frac17$. Angka hanya boleh dicantumkan setelah sumbernya dibuka. Pencarian sumber itu tidak dilakukan pada sesi ini.

**Uji.** `reduksi_selimut_titik.py` diulang dengan hasil sama (sebelas graf lolos). Nilai $\delta=0.14$ memang di bawah $\frac17\approx0.142857$.

**Penilaian.** Proposisi 4 memperkuat kontribusi minimum: kesukaran berfaktor konstan pada toleransi hampir tepat tanpa UGC. Tidak ada keberatan baru. Gagasan tetap pada tahap Penguji karena dua hal: angka kesukaran selimut titik belum terverifikasi, dan penguji sebelumnya meminta Q.1 dirapatkan atau percobaan dilakukan sebelum dinilai layak menjadi artikel (syarat 6).

## Kurasi 2026-12-26 pukul 17.32 WIB

**Ditahan.** Syarat 1 terpenuhi (tiga sesi, dua di antaranya memuat telaah). Syarat 2, 3, 4, dan 5 terpenuhi. Syarat 6 meragukan: jarak konstanta $\frac13$ dan $12$ masih berfaktor $36$, dan belum ada percobaan pada matriks AHP. Selain itu rujukan angka kesukaran selimut titik belum dibuka. Langkah berikutnya: rapatkan Q.1 atau jalankan rencana langkah 4, lalu buka naskah asli tentang kesukaran selimut titik.

## Sesi 2026-12-26 pukul 20.32 WIB (penyusun): jarak konstanta dirapatkan dari 36 menjadi 20

Sesi ini menyusun hasil baru, jadi semuanya **menunggu telaah sesi lain**.

### Sumber kesukaran selimut titik (dibuka sesi ini)

- [Khot dan Regev, *Vertex Cover Might be Hard to Approximate to within $2-\varepsilon$*](https://cs.nyu.edu/~khot/papers/vc_hard.pdf): abstrak menyatakan bahwa di bawah UGC selimut titik sukar dihampiri dengan faktor konstan apa pun yang lebih kecil daripada $2$. Data terbitan (JCSS 2008) belum terbaca pada halaman itu dan perlu dilengkapi.
- [Khot, *2-to-2 Games* (catatan kuliah, 2020)](https://cs.nyu.edu/~khot/PCP-Spring-20/2-to-2-Exposition.pdf), bagian 2.9: "Vertex Cover is NP-hard to approximate within a factor strictly less than $\sqrt2$", sebagai akibat teorema 2-ke-2. Teorema itu dibuktikan oleh Khot, Minzer, dan Safra ([Annals of Mathematics 198, 2023](https://annals.math.princeton.edu/2023/198-1/p01)) bersama rangkaian artikel sebelumnya.
- [Komentar Goldreich atas Khot, Minzer, Safra](https://www.wisdom.weizmann.ac.il/~oded/MC/242.html) juga menyebut "the $\sqrt2$-factor NP-hardness for Vertex Cover" sebagai akibatnya.
- Halaman Project Euclid untuk versi Annals menolak akses (pemeriksaan bot), dan halaman ECCC sedang dalam perawatan. Keduanya tidak dipakai.

Jadi angka pada Proposisi 4 kini bersumber: NP-sukar untuk faktor di bawah $\sqrt2$, dan sukar di bawah UGC untuk faktor di bawah $2$. Naskah mengutip artikel asli Khot, Minzer, dan Safra; catatan kuliah hanya dipakai untuk memastikan pernyataannya.

### Proposisi 5 (batas atas $10/\delta$; terbukti, menunggu telaah)

*Untuk setiap $0<\delta\le3$, algoritma Teorema 2 adalah hampiran-$(10/\delta,\,1+\delta)$.*

*Bukti.* Pakai poros $i$ dengan derajat $d$ terkecil pada $B$, dan $w'$ seperti pada Teorema 2. Tulis $N$ untuk himpunan tetangga buruk $i$. Bagi himpunan hitungan Teorema 1 menjadi

- $C_1$: pasangan $jk\in B$ dengan $j,k\notin N\cup\{i\}$, jadi $|C_1|\le\mathrm{OPT}-d$;
- $C_2$: pasangan yang memuat anggota $N$ dan tidak memuat $i$, jadi $|C_2|\le d(n-2)$.

Untuk pasangan tersisa (tidak dibuang, $D_{jk}\le3$):

- Di $C_1$, $w'=w^*$ pada kedua ujung dan kedua ujung berjarak paling besar $1$ dari $a_{i\cdot}$. Galatnya paling besar $D_{jk}+2\le5$, jadi $y_{jk}\le4$.
- Di $C_2$ dengan tepat satu ujung $j\in N$: $w'_j=a_{ij}$ dan $|w'_k-a_{ik}|\le1$. Galatnya paling besar $D_{jk}+1\le4$, jadi $y_{jk}\le3$.
- Di $C_2$ dengan kedua ujung di $N$: galatnya tepat $D_{jk}\le3$, jadi $y_{jk}\le2$.
- Pasangan lain dipenuhi $w'$, jadi $y_{jk}=0$.

Misalkan $r_t$ dan $q_t$ banyak pasangan $C_t$ yang dibuang dan yang tersisa tetapi dilanggar $w'$. Nilai program linear paling besar $4q_1+3q_2$. Keluaran melanggar kurang dari $r_1+r_2+(4q_1+3q_2)/\delta$ pasangan pada toleransi $1+\delta$. Untuk $\delta\le3$ ini paling besar
$$\frac4\delta|C_1|+\frac3\delta|C_2|\le\frac4\delta(\mathrm{OPT}-d)+\frac3\delta\,d(n-2)\le\frac4\delta\mathrm{OPT}+\frac6\delta\mathrm{OPT}=\frac{10}\delta\mathrm{OPT},$$
karena $d\le2\,\mathrm{OPT}/n$. $\square$

Perbaikan dari $12$ ke $10$ datang dari pengamatan bahwa pasangan yang memuat tetangga buruk, yang merupakan bagian terbesar hitungan, hanya berkelebihan paling besar $3$.

### Proposisi 6 (batas bawah $1/(2\delta)$ di bawah UGC; terbukti, menunggu telaah)

*Misalkan UGC benar dan $P\ne NP$. Untuk setiap $0<\delta<\frac12$ dan $\eta>0$ tidak ada algoritma hampiran-$(\frac1{2\delta}-\eta,\,1+\delta)$ berwaktu polinomial.*

*Konstruksi.* Sama dengan Teorema 3, tetapi **tanpa unsur antara**. Setiap busur $uv$ menjadi satu pasangan $(u^+,v^-)$ dengan $a=1$, sehingga pada toleransi $1$ berlaku $x_{v^-}-x_{u^+}\in[0,2]$. Ambil $H=n$.

*Kasus YA.* Penempatan Teorema 3 tetap berlaku. Untuk busur di luar $X$, lapis $v$ paling sedikit lapis $u$ ditambah satu, jadi $x_{v^-}\ge x_{u^+}$. Busur yang menyentuh $X$ memiliki $x_{u^+}=-\frac12$ atau $x_{v^-}=\frac12$. Sisi atas $x_{v^-}-x_{u^+}\le2$ terpenuhi karena semua unsur bukan poros berada pada $[-\frac12,\frac12]$. Jadi $\mathrm{OPT}\le(\frac1k+\varepsilon)n$.

*Kasus TIDAK.* Misalkan $x$ melanggar $V<(1-\varepsilon)n$ pasangan pada toleransi $1+\delta$. Langkah 1 Teorema 3 tetap berlaku ($V<H$), jadi semua unsur bukan poros berada pada selang sepanjang paling besar $1+3\delta$.

1. Misalkan $S$ himpunan titik $v$ yang pasangan $v^-v^+$-nya dilanggar, ditambah ekor setiap busur yang pasangannya dilanggar. Maka $|S|\le V<(1-\varepsilon)n$.
2. Gagasan kuncinya: membuang busur selalu dapat ditiru dengan membuang ekornya. Pada himpunan $R$ titik di luar $S$, yang berukuran lebih dari $\varepsilon n$, semua busur di dalam $R$ terpenuhi, karena busur yang dilanggar memiliki ekor di $S$. Menurut sifat kekokohan Svensson, $D[R]$ memiliki lintasan dengan $P=n^{1-\varepsilon}$ titik.
3. Sepanjang lintasan itu, setiap titik naik paling sedikit $\theta-\delta$ dan setiap busur turun paling banyak $\delta$. Jadi $P(\theta-\delta)-(P-1)\delta\le1+3\delta$, yaitu $P\theta-1\le(2P+2)\delta$. Ini mustahil untuk $n$ besar bila $\delta<\theta/2$.

Jadi setiap $x$ melanggar paling sedikit $(1-\varepsilon)n$ pasangan, dan nisbahnya mendekati $k$. Ambil $k$ terbesar dengan $k-1<\frac1{2\delta}$, sehingga $k\ge\frac1{2\delta}$, dan $k\ge2$ untuk $\delta<\frac12$. $\square$

Pada Teorema 3 setiap titik lintasan kehilangan $3\delta$: $\delta$ pada pasangan $v^-v^+$ dan $2\delta$ pada dua pasangan unsur antara. Unsur antara dipakai supaya busur tidak murah dilanggar. Proposisi 6 menunjukkan bahwa ini tidak perlu, sehingga kehilangannya menjadi $2\delta$.

### Proposisi 7 (Proposisi 4 dengan ambang $\frac16$; terbukti, menunggu telaah)

*Reduksi ketat Proposisi 4 tetap sah untuk $0\le\delta<\frac16$ bila memakai gadget Proposisi 6 dengan $k=2$.* Akibatnya, untuk $\delta<\frac16$, hampiran-$(c,1+\delta)$ dengan $c<\sqrt2$ adalah NP-sukar, dan dengan $c<2$ sukar di bawah UGC.

*Bukti.* Arah $\mathrm{OPT}\le\tau(G)$ seperti pada Proposisi 4. Untuk arah balik dengan $V<n$, ambil $S$ seperti pada Proposisi 6, jadi $|S|\le V$. Bila sisi $uv$ tidak menyentuh $S$, maka $x_{v^+}-x_{u^-}\ge2(1-\delta)-\delta$, padahal jendela memberi paling besar $1+3\delta$. Jadi $\delta\ge\frac16$, mustahil. $\square$

Gadget ini juga lebih kecil: $2n+2H$ unsur, tanpa $M\,|E|$ unsur antara.

### Kesimpulan baru

Di bawah UGC, $\frac1{2\delta}\le C^*(\delta)\le\frac{10}\delta$ untuk $0<\delta<\frac12$. Jarak konstantanya turun dari $36$ menjadi $20$. Q.1 tetap terbuka.

### Uji (`lab/code/L-005/gadget_busur_langsung.py`, sekitar 15 detik)

- *Mode `gadget`:* 27 DAG dengan 3 sampai 6 titik dan $2\le k\le4$. $\mathrm{OPT}$ gadget baru sama dengan penghapusan titik minimum pada semuanya, dan semua program bulat selesai optimal.
- *Mode `jendela`:* untuk $k\in\{2,3,4,6,10\}$ dan lintasan sampai $20k$ titik, $\delta$ terkecil yang membuat lintasan layak tidak pernah di bawah batas bukti $(P\theta-1)/(2P+2)$ dan mendekati $\theta/2$ dari bawah (misalnya $0.05306$ terhadap $0.05556$ pada $k=10$, $P=200$). Jadi kehilangan $2\delta$ per titik tajam untuk gadget ini.
- *Mode `selimut`:* dua belas graf dengan 2 sampai 6 titik dan arah acak, $\delta=0.16<\frac16$. Pada semuanya $\mathrm{OPT}(1)=\tau(G)$, $\mathrm{OPT}(1.16)\ge\tau(G)$, dan $S$ adalah selimut titik. Pada satu sisi, nilai optimum baru turun pada $\delta=0.25$.
- *Mode `atas`:* 300 instance dengan $5\le n\le8$. Untuk poros berderajat terkecil pada solusi optimum, ketaksamaan bukti $\mathrm{LP}+3r\le4(\mathrm{OPT}-d)+3d(n-2)$ tidak pernah dilanggar (nisbah terbesar $0.781$), dan $d\le2\,\mathrm{OPT}/n$ selalu benar. Nisbah keluaran terhadap $\mathrm{OPT}$ paling besar $1.50$, jauh di bawah $10/\delta$. Instance kecil dan acak ini tidak menunjukkan perilaku terburuk.

### Yang perlu diperiksa penguji

1. Proposisi 6 langkah 2: apakah sifat kekokohan Svensson memang menyangkut subgraf **terinduksi** pada himpunan titik mana pun yang berukuran $\varepsilon n$, sehingga membuang ekor busur sah.
2. Proposisi 6: pasangan $(u^+,v^-)$ tidak bertabrakan dengan pasangan lain. Masukan DAG menjamin tidak ada busur $uv$ dan $vu$ sekaligus, dan $u^+\ne v^-$ karena unsurnya berbeda jenis.
3. Proposisi 5: syarat $\delta\le3$ dipakai pada $r_2\le\frac3\delta r_2$, dan pasangan $C_2$ yang dibuang tidak terhitung dua kali.
4. Apakah batas bawah dapat ditingkatkan lagi dengan menghilangkan kehilangan $\delta$ pada pasangan $v^-v^+$, misalnya dengan reduksi dari penghapusan busur (Kenkre dkk.). Perkiraan kasar sesi ini memberi orde $1/(2\delta)$ juga, jadi belum ada perbaikan.

### Hal yang gagal pada sesi ini

- Menurut hitungan kasar (tanpa uji), memperlebar jari-jari jendela poros tidak membantu Proposisi 5: kelebihan pasangan $C_1$ justru ikut membesar.
- Reduksi dari penghapusan busur dengan satu unsur per titik memberi kehilangan $\delta$ per busur, tetapi kesukaran yang dikenal (Kenkre dkk.) hanya $\lfloor k/2\rfloor$, sehingga menurut hitungan kasar ordenya tetap $1/(2\delta)$.

### Langkah berikutnya

1. Telaah Proposisi 5 sampai 7 pada sesi lain.
2. Rencana langkah 4: penyelesai aliran berongkos minimum dan percobaan pada matriks AHP terbit.
3. Q.1: batas atas di bawah $10/\delta$, misalnya dengan pembulatan ambang acak atas $y$.

## Telaah Proposisi 5 sampai 7 dan Percobaan AHP (2026-12-26 pukul 23.32 WIB, sesi penguji)

Sesi ini tidak menyusun Proposisi 5 sampai 7. Tidak ada sumber web yang terbaca pada sesi ini: dua pencarian dijalankan untuk mencari pendahulu pada literatur *dense Min-CSP* (Karpinski dan Schudy 2009; $\ell_0$-*low rank approximation* atas bilangan real, arXiv 2311.00892), tetapi halamannya tidak dibuka, sehingga keduanya **belum** boleh dikutip dan menjadi tugas sesi berikutnya.

### Proposisi 5 (lolos)

Diperiksa butir demi butir.

1. *Pembagian hitungan.* Pasangan $B$ yang memuat $i$ ada $d$ dan selalu dipenuhi jendela, jadi $|C_1|\le\mathrm{OPT}-d$. Setiap $j\in N$ memiliki $n-2$ pasangan yang tidak memuat $i$ dan $j$, jadi $|C_2|\le d(n-2)$; pasangan dengan dua ujung di $N$ terhitung dua kali, yang hanya melonggarkan batas.
2. *Pasangan di luar $C_1\cup C_2$.* Kedua ujungnya bukan tetangga buruk dan pasangannya di luar $B$, jadi $ij,ik,jk\notin B$, $D_{jk}\le3$, tidak dibuang, dan $w'=w^*$ memenuhinya.
3. *Pasangan buangan.* Bila $D_{jk}>3$, salah satu dari $ij,ik,jk$ berada di $B$. Bila $ij$ atau $ik$ di $B$, pasangan itu masuk $C_2$; bila tidak, $jk\in B$ dan masuk $C_1$. Jadi $r_t$ dan $q_t$ saling lepas di dalam $C_t$.
4. *Kelebihan.* Untuk $C_1$: $|a_{jk}-(w'_k-w'_j)|\le D_{jk}+|w^*_j-a_{ij}|+|w^*_k-a_{ik}|\le5$. Untuk satu ujung di $N$: $\le D_{jk}+1\le4$. Untuk dua ujung di $N$: tepat $D_{jk}\le3$. Benar.
5. *Syarat $\delta$.* $r_1+\frac4\delta q_1\le\frac4\delta(r_1+q_1)$ memerlukan $\delta\le4$, dan $r_2+\frac3\delta q_2\le\frac3\delta(r_2+q_2)$ memerlukan $\delta\le3$. Jadi syarat $\delta\le3$ cukup. Hitungan akhirnya sebenarnya sedikit lebih baik: dengan $d=2\,\mathrm{OPT}/n$ diperoleh $\frac1\delta(10-\frac{20}n)\mathrm{OPT}$.

### Proposisi 6 (lolos)

1. *Pembacaan Svensson.* Sesi 14.32 WIB membaca Teorema 1.1 langsung: kekokohan berlaku untuk **setiap** subgraf terinduksi pada $\varepsilon|V|$ titik. Himpunan $R$ berukuran lebih dari $\varepsilon n$; ambil sembarang $\lceil\varepsilon n\rceil$ titiknya, dan lintasannya berada di $D[R]$. Jadi membuang ekor busur sah.
2. *Tabrakan pasangan.* Setiap busur memberi pasangan $(u^+,v^-)$ yang berbeda; $u^+\ne v^-$, dan busur $uv$ serta $vu$ tidak muncul bersamaan pada DAG. Pasangan itu tidak sama dengan pasangan $v^-v^+$ karena $u\ne v$.
3. *Kasus YA.* Diperiksa ulang: untuk busur di luar $X$, $x_{v^-}\ge-\frac12+(\ell_u+1)\theta=x_{u^+}$; busur yang menyentuh $X$ memenuhi $x_{u^+}=-\frac12$ atau $x_{v^-}=\frac12$; batas atas $2$ terpenuhi karena semua unsur pada $[-\frac12,\frac12]$; pasangan poros sama seperti Teorema 3. Jadi $\mathrm{OPT}\le|X|$.
4. *Kasus TIDAK.* $V<(1-\varepsilon)n<H$ memberi poros bersih, dan jendela sepanjang paling besar $1+3\delta$. Hitungan lintasan: $P(\theta-\delta)-(P-1)\delta=P\theta-2P\delta+\delta\le1+3\delta$, yaitu $P\theta-1\le(2P+2)\delta$. Benar.
5. *Pemilihan $k$.* $k-1$ bilangan bulat terbesar di bawah $\frac1{2\delta}$, jadi $k\ge\frac1{2\delta}$ dan $\theta>2\delta$. Faktor $C<k$ membedakan kedua kasus karena $C(\frac1k+\varepsilon)<1-\varepsilon$ untuk $\varepsilon$ kecil.

Uji `gadget_busur_langsung.py` diulang dengan hasil sama (27 gadget, empat mode, sekitar 14 detik).

### Proposisi 7 (lolos, dengan satu catatan)

Hitungan $x_{v^+}-x_{u^-}\ge(1-\delta)-\delta+(1-\delta)=2-3\delta$ terhadap jendela $1+3\delta$ memberi $\delta\ge\frac16$. Benar. Kasus $V\ge n$ dan sifat ketat reduksi sama dengan Proposisi 4.

*Catatan.* Bagian UGC pada Proposisi 7 tidak menambah apa-apa: untuk $\delta<\frac16$, Proposisi 6 sudah memberi $\frac1{2\delta}>3>2$. Yang bernilai dari Proposisi 7 adalah bagian tanpa UGC (faktor di bawah $\sqrt2$ NP-sukar), dan pernyataannya di naskah sebaiknya hanya memuat bagian itu.

### Kesimpulan teori sesudah telaah

- Di bawah UGC: $\frac1{2\delta}\le C^*(\delta)\le\frac{10}\delta$ untuk $0<\delta<\frac12$ (terbukti).
- Tanpa UGC: untuk $0\le\delta<\frac16$, faktor di bawah $\sqrt2$ NP-sukar (terbukti, dengan hasil Khot, Minzer, dan Safra sebagai bahan).
- Pada $\delta=0$ tidak ada faktor konstan di bawah UGC (Teorema 3).

### Percobaan pada matriks AHP buatan (`percobaan_ahp.py`, sekitar 1 menit)

*Rancangan.* Bobot benar acak dengan rentang nisbah sampai $9$. Penilaian adalah nilai skala Saaty terdekat (dipotong pada $9$). Dengan peluang $p$, satu penilaian dirusak: arah ditukar atau diganti nilai Saaty acak; yang dihitung sebagai "rusak" hanya perubahan lebih dari faktor $\rho^2$. Skala log dengan $\rho=1.5$, jadi toleransi $1$ berarti nisbah boleh meleset sampai faktor $1.5$. Pembanding pada toleransi $1+\delta$: algoritma poros (Proposisi 5), program linear L1 global tanpa jendela, kuadrat terkecil log (baku AHP), kuadrat terkecil berulang yang membuang sisa terbesar, dan optimum eksak (program bulat, hanya $n\le9$). Ini data buatan, **bukan** matriks AHP terbit.

*Hasil untuk $n\in\{5,7,9\}$, 30 matriks per sel* (jumlah pelanggaran pada toleransi $1+\delta$):

| $p$ | $\delta$ | $n$ | poros | L1 | kuadrat terkecil | berulang | eksak |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.10 | 0.1 | 9 | 84 | 118 | 190 | 86 | 84 |
| 0.10 | 0.5 | 9 | 77 | 99 | 129 | 89 | 59 |
| 0.25 | 0.1 | 9 | 222 | 297 | 502 | 218 | 204 |
| 0.25 | 0.5 | 9 | 221 | 265 | 383 | 232 | 166 |

Pada $n\le9$ algoritma poros paling dekat ke optimum pada $p=0.10$ dan setara dengan kuadrat terkecil berulang pada $p=0.25$; ia kalah dari kuadrat terkecil berulang pada 7 dari 30 matriks untuk $n=9$, $p=0.25$. Kuadrat terkecil biasa melanggar dua sampai tiga kali lebih banyak. Waktu semua metode di bawah $0.03$ detik.

*Hasil untuk $n$ besar* ($p=0.10$, $\delta=0.25$): pada $n=20$ algoritma poros setara dengan kuadrat terkecil berulang (100 terhadap 101). Pada $n=50$ ia **kalah** (717 terhadap 636), dan pada $n=100$ (hanya 10 poros acak) kalah jauh (2031 terhadap 1292); L1 global memberi 1297. Penyebabnya: jendela berjari-jari $1$ di sekitar baris poros memaksa semua galat baris poros masuk ke solusi. Kuadrat terkecil berulang memerlukan sekitar $9$ detik pada $n=100$, sedangkan L1 $0.3$ detik.

*Kekalahan dilaporkan.* Pada data acak dengan galat yang tersebar, metode tanpa jaminan sering lebih baik daripada algoritma poros untuk $n\ge50$. Jaminan Proposisi 5 tetap bertahan bila keluarannya adalah yang terbaik di antara algoritma poros, L1, dan kuadrat terkecil berulang, karena pemilihan dilakukan menurut banyak pelanggaran yang dapat dihitung. Cara gabungan ini belum diuji.

### Instance yang mengalahkan metode tanpa jaminan (`lawan_lsiter.py`, sekitar 50 detik)

Pencarian mendaki pada kisi $a_{ij}\in\{-4,-3.5,\dots,4\}$ dengan $\delta=0.25$:

- $n=6$: ada matriks dengan $\mathrm{OPT}=0$ (semua penilaian serasi dalam toleransi $1$), tetapi kuadrat terkecil berulang tetap melanggar $2$ pasangan pada toleransi $1.25$. Jadi metode itu **tidak memiliki faktor hampiran apa pun**. Algoritma poros melanggar $0$ pada matriks yang sama.
- $n=6$: L1 global melanggar $8$ pasangan, sedangkan $\mathrm{OPT}=2$ dan algoritma poros melanggar $2$.
- $n=8$: kuadrat terkecil berulang melanggar $9$, sedangkan $\mathrm{OPT}=4$ dan algoritma poros melanggar $4$.
- Nisbah terburuk algoritma poros yang ditemukan: $6$ terhadap $\mathrm{OPT}=3$.

Contoh ini hanya teruji secara komputasi dan berukuran kecil. Keluarga yang membuat kuadrat terkecil berulang gagal dengan nisbah tak terbatas pada $n$ besar belum disusun.

### Penilaian penguji

- Proposisi 5 sampai 7 lolos. Tidak ada keberatan matematis yang tersisa pada hasil L-005.
- Percobaan menunjukkan dua hal yang jujur: algoritma poros unggul pada matriks berukuran AHP biasa ($n\le9$) atau ketika galatnya sedikit, tetapi kalah pada $n$ besar dengan galat tersebar; di sisi lain, metode yang lazim tidak memiliki jaminan dan dapat gagal pada matriks yang sebenarnya serasi.
- Tahap dinaikkan ke **Matang**. Syarat 6 tetap dinilai pada kurasi. Bila ditampilkan, uraiannya harus menyebut kekalahan pada $n$ besar dan memakai cara gabungan sebagai algoritma yang dianjurkan.
- Sebelum naskah: buka halaman Karpinski dan Schudy (2009) dan arXiv 2311.00892 untuk memastikan bahwa skema hampiran pada instance rapat tidak sudah mencakup masalah ini. Ini juga penting untuk Q.2. Kurasi sebaiknya menahan gagasan bila pemeriksaan itu belum dilakukan.

### Langkah berikutnya

1. Buka kedua sumber *dense CSP* di atas dan nilai apakah ada skema $(1+\varepsilon)$ untuk banyak pelanggaran pada graf lengkap dengan domain real (menyangkut syarat 2 dan 3).
2. Uji cara gabungan (terbaik dari poros, L1, dan kuadrat terkecil berulang) pada $n=50$ dan $100$.
3. Cari matriks AHP terbit dengan penilaian lengkap untuk percobaan data nyata.
4. Q.1: rapatkan $[\frac12,10]$.

## Pemeriksaan Pendahulu *Dense CSP* dan Cara Gabungan (2026-12-27 pukul 02.32 WIB)

### Sumber yang dibuka

- [Karpinski dan Schudy, *Linear Time Approximation Schemes for the Gale-Berlekamp Game and Related Minimization Problems* (STOC 2009; arXiv 0811.3244)](https://arxiv.org/pdf/0811.3244): skema $(1+\varepsilon)$ untuk MIN-$k$CSP rapat yang **rapuh** (*fragile*): kendala yang terpenuhi menjadi tak terpenuhi bila satu peubah diubah. Domainnya berhingga dan berukuran tetap; ukuran sampel bergantung pada $|D|$. Domain real dan kendala selisih bertoleransi tidak dibahas. Artikel ini juga menyebut bahwa banyak MIN-CSP rapat yang tidak rapuh tidak memiliki skema kecuali $P=NP$.
- [Cohen-Addad, Fan, Ghoshal, Lee, de Mesmay, Newman, Wang, *A PTAS for $\ell_0$-Low Rank Approximation: Solving Dense CSPs over Reals* (arXiv 2311.00892, SODA 2024 menurut dblp)](https://arxiv.org/pdf/2311.00892), [halaman abstrak](https://arxiv.org/abs/2311.00892v1): skema $(1+\varepsilon)$ untuk banyak entri paling sedikit yang harus diubah supaya matriks berpangkat paling besar $k$, dengan kendala **kesamaan tepat** $\langle u_i,w_j\rangle=A_{ij}$. Domain $\mathbb R^k$ direduksi ke alfabet berhingga lewat lapisan subruang dan sampel. Kendala bertoleransi $|A_{ij}-\langle u_i,w_j\rangle|\le t$ dan pelonggaran dwikriteria tidak dibahas; perluasan ke CSP real lain disebut sebagai arah terbuka.
- [Karpinski dan Schudy, *Approximation Schemes for the Betweenness Problem in Tournaments and Related Ranking Problems* (arXiv 0911.2214)](https://arxiv.org/pdf/0911.2214): skema untuk CSP peringkat yang rapuh atau rapuh lemah pada turnamen. Objeknya urutan, bukan bilangan real bertoleransi.

### Penilaian

1. **Tidak mendahului.** Ketiganya memerlukan kendala yang rapuh atau kesamaan tepat. Kendala bertoleransi $|a_{ij}-(w_j-w_i)|\le1$ justru **tidak rapuh**: peubah dapat digeser sedikit tanpa melanggar kendala. Inilah celah yang dimanfaatkan gadget jendela pada Teorema 3 dan Proposisi 6.
2. **Konsisten dengan hasil L-005.** Kesamaan tepat pada graf lengkap memiliki skema hampiran (kerangka $\ell_0$-LRA, dan untuk selisih tepat juga algoritma poros biasa), sedangkan versi bertoleransi pada $\delta=0$ tidak memiliki faktor konstan di bawah UGC (Teorema 3). Kontras ini menjadi kalimat pembuka yang kuat untuk naskah: kerapatan menolong bila kendala rapuh, tetapi toleransi merusak sifat itu, dan pelonggaran $1+\delta$ memulihkan faktor $\Theta(1/\delta)$.
3. **Q.2.** Karena Proposisi 6 memberi batas bawah $\frac1{2\delta}$ untuk $\delta<\frac12$, skema $(1+\varepsilon)$ hanya mungkin untuk $\delta\ge\frac12$. Kerangka $\ell_0$-LRA tidak langsung berlaku karena memakai kesamaan tepat. Q.2 tetap terbuka.
4. Syarat gerbang 2 dan 3 kini didukung pemeriksaan pada literatur *dense CSP*.

### Uji cara gabungan (`cara_gabungan.py`, sekitar 40 detik)

Pembangkit sama dengan `percobaan_ahp.py` ($p=0.10$, $\delta=0.25$). Gabungan memilih keluaran dengan pelanggaran paling sedikit di antara algoritma poros, L1 global, dan kuadrat terkecil berulang, sehingga jaminan Proposisi 5 tetap berlaku.

| $n$ | matriks | dirusak | poros | L1 | berulang | gabungan | waktu gabungan |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 20 | 10 | 137 | 135 | 156 | 137 | 135 | 0.09 s |
| 50 | 6 | 635 | 788 | 673 | 635 | 635 | 1.15 s |
| 100 | 3 | 1224 | 2155 | 1249 | 1224 | 1224 | 9.80 s |

Pada $n=100$ hanya sepuluh poros acak yang dicoba. Pada $n\ge50$ gabungan selalu sama dengan kuadrat terkecil berulang, yang tepat melanggar penilaian yang dirusak. Pada $n=20$ algoritma poros mencapai nilai gabungan pada kesepuluh matriks. Jadi cara gabungan tidak kehilangan apa pun pada data acak dan tetap berjaminan pada instance lawan (`lawan_lsiter.py`). Ini hanya teruji secara komputasi pada data buatan.

### Hal yang gagal atau belum

- Tidak ada matriks AHP terbit dengan penilaian lengkap yang dicari pada sesi ini.
- Algoritma poros sendiri tetap kalah pada $n$ besar; gabungan hanya menutupi kekalahan itu, tidak memperbaikinya.

### Langkah berikutnya

1. Kurasi: nilai syarat 6. Uraian publik memakai cara gabungan sebagai algoritma yang dianjurkan dan menyebut kekalahan algoritma poros pada $n$ besar.
2. Q.1: rapatkan $[\frac12,10]$.
3. Percobaan pada matriks AHP terbit.

## Kurasi dan Penyusunan Proposisi 8 (2026-12-27 pukul 05.32 WIB)

### Pencarian ulang

Istilah yang dipakai: *violated difference constraints complete graph tolerance bicriteria*, *minimum number of judgments to revise*, dan *robust one-dimensional synchronization outliers*. Tidak ada pendahulu yang ditemukan. Halaman yang dibuka:

- [Bhore, Dey, de Mesmay, Newman, *Fitting Euclidean Distances with Minimum Disagreements* (2026)](https://arxiv.org/html/2612.07493): dibuka ulang untuk melengkapi nama penulis. Skema $(1+\varepsilon)$ untuk dimensi tetap dengan kesamaan tepat; versi dengan galat relatif kecil pada setiap pasangan disebut sebagai pertanyaan terbuka.
- [Méot, de Mesmay, Mühlenthaler, Newman, *Voting Algorithms for Unique Games on Complete Graphs*](https://www.arxiv.org/pdf/2110.11851): faktor $3$ dan skema hampiran untuk alfabet berhingga tetap; versi bertoleransi atas bilangan real tidak ditemukan.
- [Ghoshal dan Louis, *Approximating CSPs with Outliers*](https://arxiv.org/pdf/2205.11328) (sebagian): alfabet berhingga, pencilan berupa titik. Tidak mendahului.

### Penilaian gerbang

(1) Enam sesi sebelumnya, tiga di antaranya memuat telaah: terpenuhi. (2) Celah bertahan setelah tiga kali pencarian ulang. (3) Teorema 3 dan Proposisi 6 memakai Svensson sebagai bahan, tetapi gagasan jendela tidak ada di sana; skema *dense CSP* tidak berlaku karena kendalanya tidak rapuh. (4) Kontribusi minimum tanpa UGC tersedia. (5) Langkah pertama jelas. (6) Batas atas dan bawah berorde sama untuk masalah yang wajar, dengan kontras tajam terhadap versi tepat, ditambah percobaan yang melaporkan kekalahan: layak. **Tampil sebagai RS-0005.** Hasil Proposisi 8 di bawah ditandai belum ditelaah.

### Proposisi 8 (batas atas $6/\delta+5$; terbukti, lolos telaah 2026-12-27 pukul 08.32 WIB)

*Untuk setiap $\delta>0$, algoritma Teorema 2 adalah hampiran-$(\frac6\delta+5,\,1+\delta)$.* Untuk $\delta<0.8$ ini lebih baik daripada $10/\delta$. Algoritmanya tidak berubah; hanya buktinya yang baru.

*Notasi.* $e_{ij}=a_{ij}-(w^*_j-w^*_i)$, jadi $e$ antisimetris dan $B=\{ij:|e_{ij}|>1\}$. Tulis $c_{ij}$ untuk $e_{ij}$ yang dipotong ke $[-1,1]$, $\sigma_{ij}$ untuk tanda $e_{ij}$ bila $ij\in B$ dan $0$ bila tidak, $d_i=\sum_j|\sigma_{ij}|$, dan $t_i=\sum_j\sigma_{ij}$. Untuk poros $i$, $\tilde D_{jk}=a_{ij}+a_{jk}-a_{ik}=e_{jk}+e_{ij}-e_{ik}$, dan pasangan dibuang bila $|\tilde D_{jk}|>3$.

*Langkah 1: potong, jangan ganti.* Untuk poros $i$ (dengan $w^*_i=0$) ambil $w'_j=a_{ij}-c_{ij}$, yaitu $w^*_j$ yang dipotong ke jendela. Bukti lama memakai $w'_j=a_{ij}$ bagi tetangga buruk. Galat pasangan $jk$ di bawah $w'$ adalah
$$E=\tilde D_{jk}+c_{ik}-c_{ij}=e_{jk}+(c_{ik}-e_{ik})-(c_{ij}-e_{ij}).$$

*Langkah 2: kelebihan $y=(|E|-1)^+$ pasangan yang tidak dibuang.*

- Bila $jk\notin B$ dan $ij,ik\notin B$, maka $E=e_{jk}$ dan $y=0$.
- Bila $jk\notin B$ dan $ij\in B$, maka $y\le1+\sigma_{ij}c_{ik}$. Ambil $\sigma_{ij}=1$. Bentuk pertama memberi $E\le3+c_{ik}-1$. Bila $ik\notin B$ atau $\sigma_{ik}=-1$, bentuk kedua memberi $E\ge e_{jk}\ge-1$. Bila $\sigma_{ik}=1$, maka $E=\tilde D_{jk}$, sehingga $y\le2=1+c_{ik}$. Kasus $\sigma_{ij}=-1$ simetris.
- Bila $jk\in B$, maka $y\le2+\sigma_{jk}(c_{ik}-c_{ij})$. Ambil $\sigma_{jk}=1$. Bila $E>0$, bentuk pertama memberi batas itu. Bila $E<-1$, bentuk kedua menunjukkan $e_{ik}>1$ atau $e_{ij}<-1$, jadi $c_{ik}=1$ atau $c_{ij}=-1$. Akibatnya $c_{ik}-c_{ij}\ge0$, dan $y\le2+|c_{ik}-c_{ij}|$ adalah batas yang sama.

Dengan $s_i=\frac1n\sum_kc_{ik}$, jumlah kelebihan untuk poros $i$ paling besar
$$V_i\le n(d_i+t_is_i)+\sum_{jk\in B}\big(2+\sigma_{jk}(c_{ik}-c_{ij})\big).$$
Suku yang memuat $i$ sendiri tidak negatif, jadi boleh ikut dijumlahkan. Banyak pasangan yang dibuang memenuhi $R_i\le n\,d_i+\mathrm{OPT}$.

*Langkah 3: rerata berbobot atas poros.* Ambil bobot $p_i=x_i/n$ dengan $x_i\ge0$ dan $\sum x_i=n$. Tulis $Y_j=\frac1n\sum_ix_ic_{ji}$. Karena $c$ antisimetris, $\sum_ip_ic_{ij}=-Y_j$, dan suku $jk\in B$ menjadi $2\,\mathrm{OPT}+\sum_jt_jY_j$. Karena $|t_i|\le d_i$ dan $\sum d_i=2\,\mathrm{OPT}$,
$$\sum_ip_iV_i\le\sum_id_i\big(1+x_i+|x_is_i+Y_i|\big),\qquad x_is_i+Y_i=\frac1n\sum_jc_{ij}(x_i+x_j)=:m_i(x).$$

*Langkah 4 (lema bobot).* *Untuk setiap matriks antisimetris $c$ dengan $|c_{ij}|\le1$ ada $x\ge0$ dengan $\sum x_i=n$ dan $x_i+|m_i(x)|\le2$ untuk semua $i$.*

Pemetaan $x_i\mapsto\max\{0,2-|m_i(x)|\}$ kontinu dari $[0,2]^n$ ke dirinya sendiri, jadi menurut Brouwer memiliki titik tetap. Bila $x_i=0$, maka $|m_i|\le\frac1n\sum_jx_j\le2$. Jadi titik tetap itu memenuhi $x_i=2-|m_i(x)|$ untuk semua $i$. Misalkan $P=\{i:m_i\ge0\}$ dan $a=|P|$. Karena $c_{ij}(x_i+x_j)$ antisimetris, suku di dalam $P$ saling meniadakan, sehingga
$$F:=\sum_{i\in P}|m_i|=\frac1n\sum_{i\in P,\,j\notin P}c_{ij}(x_i+x_j)=\sum_{j\notin P}|m_j|.$$
Jadi $X_P=2a-F$ dan $X_{P^c}=2(n-a)-F$. Karena $|c|\le1$, $nF\le(n-a)X_P+a\,X_{P^c}=4a(n-a)-nF$, sehingga $F\le\frac{2a(n-a)}n\le\frac n2$. Maka $\sum x_i=2n-2F\ge n$. Penskalaan agar jumlahnya $n$ hanya memperkecil ruas kiri. $\square$

*Langkah 5.* Dengan bobot itu $\sum p_iV_i\le3\sum d_i=6\,\mathrm{OPT}$, dan $\sum p_iR_i\le\sum x_id_i+\mathrm{OPT}\le5\,\mathrm{OPT}$ karena $x_i\le2$. Keluaran untuk poros $i$ melanggar paling banyak $R_i+V_i/\delta$ pasangan pada toleransi $1+\delta$. Jadi ada poros yang melanggar paling banyak $(\frac6\delta+5)\mathrm{OPT}$. $\square$

**Akibat.** Di bawah UGC, $\lim_{\delta\to0}\delta\,C^*(\delta)$ (atau limit atas dan bawahnya) berada pada $[\frac12,6]$. Jaraknya turun dari $20$ menjadi $12$.

**Uji (`batas_enam.py`, beberapa detik).** Bukti berlaku untuk bobot acuan sembarang, jadi galat $e$ dibuat langsung. Pada $2300$ instance ($4\le n\le14$, termasuk pola transitif dan dua kelompok), batas setiap pasangan pada langkah 2 tidak pernah dilanggar. Rerata berbobot $V$ paling besar $5.35\,|B|$ dan $R$ paling besar $3.20\,|B|$. Nilai $\max_i(x_i+|m_i|)$ paling besar $2.0000$, termasuk pada $600$ matriks dengan $20\le n\le79$. Jadi konstanta $2$ pada lema tercapai secara numerik.

**Riwayat.** Versi pertama memilih $x_i\propto1/(1+|s_i|)$ dan hanya memberi $7/\delta$. Program linear atas bobot (`bobot_poros.py`) menunjukkan nilai $2$ yang tidak pernah dilampaui, dan pola itu menuntun ke lema bobot.

**Yang perlu diperiksa penguji.** (a) Kasus $jk\notin B$ dengan $ij$ dan $ik$ sama-sama di $B$. (b) Kasus $E<-1$ pada $jk\in B$. (c) Titik tetap dengan $x_i=0$. (d) Apakah angka $5$ dapat dibuang dengan menghitung pasangan buangan bersama kelebihannya.

### Langkah berikutnya

1. Telaah Proposisi 8 pada sesi lain, lalu perbarui RS-0005.
2. Q.1: konstanta kini di $[\frac12,6]$. Periksa apakah analisis algoritma tajam pada $6$, dan coba pembulatan ambang acak.
3. Percobaan pada matriks AHP terbit.

## Telaah Proposisi 8 dan Pembulatan Acak (2026-12-27 pukul 08.32 WIB, sesi penguji)

### Proposisi 8 (lolos)

Sesi ini tidak menyusun Proposisi 8. Semua langkah dihitung ulang, termasuk empat butir yang diminta.

- *(a) $jk\notin B$ dengan $ij,ik\in B$.* Bila tandanya sama, $E=\tilde D_{jk}$ dan $y\le2=1+\sigma_{ij}c_{ik}$. Bila tandanya berlawanan, ambil $\sigma_{ij}=1,\sigma_{ik}=-1$: $E\le3-1-1=1$ dan $E\ge e_{jk}\ge-1$, jadi $y=0=1+\sigma_{ij}c_{ik}$. Pasangan ini terhitung dua kali (sekali untuk setiap ujung) dengan suku tak negatif, jadi hitungannya hanya longgar.
- *(b) $E<-1$ pada $jk\in B$, $\sigma_{jk}=1$.* Karena $e_{jk}>1$, salah satu dari $c_{ik}-e_{ik}<0$ atau $c_{ij}-e_{ij}>0$ harus berlaku, jadi $c_{ik}-c_{ij}\ge0$. Dari $\tilde D_{jk}\ge-3$ diperoleh $y\le2-(c_{ik}-c_{ij})\le2+(c_{ik}-c_{ij})$.
- *(c) Titik tetap.* Bila $x_i=0$ maka $|m_i|\ge2$, padahal $|m_i|\le\frac{2(n-1)}n<2$. Jadi $x_i=0$ tidak pernah terjadi. Penskalaan sah karena $m$ homogen berderajat satu terhadap $x$.
- *(d) Angka $5$.* Tidak ditemukan cara membuangnya: batas kelebihan $1+\sigma_{ij}c_{ik}$ dapat bernilai $0$ pada pasangan buangan. Angka ini tidak berpengaruh pada limit $\delta\to0$.
- *Rerata.* $\sum_ip_ic_{ik}=-Y_k$, sehingga suku $\sigma_{jk}(c_{ik}-c_{ij})$ berjumlah $\sum_jt_jY_j$. Benar.

### Pendahulu untuk pembulatan acak

[Kalantarzadeh, Klein, Reis, *A Randomized Rounding Approach for DAG Edge Deletion* (APPROX/RANDOM 2025)](https://arxiv.org/html/2507.07943v1) memberi setiap titik label bebas berhukum $\mu$ pada $[0,1]$ untuk membulatkan program linear DED($k$). Hukum seragam memberi $2-\sqrt2$, dan rapat $\frac23+\frac{23}3(1-2x)^{22}$ memberi $0.549$. Mereka mendefinisikan konstanta
$$\alpha=\inf_\mu\sup_{0<s\le2}\frac{\Pr[g-g'>1-s]}s,\qquad g,g'\sim\mu\text{ saling bebas},$$
dan membuktikan $0.539<\alpha<0.549$ (dengan $0.542$ pada catatan). Artikel ini sudah tercatat pada sesi 2026-12-26, tetapi isi pembulatannya baru dibaca sekarang. Jadi **gagasan pembulatan dan masalah ekstremal ini milik mereka** dan wajib dikutip. [*Multiway Cut, Pairwise Realizable Distributions, and Descending Thresholds* (arXiv 1309.2729)](https://arxiv.org/pdf/1309.2729) (nama penulis belum dicatat; lengkapi sebelum mengutip) memuat fakta umum bahwa pasangan yang dapat direalisasikan untuk semua $k$ adalah campuran hukum hasil kali simetris.

### Proposisi 9 (batas atas $6\alpha/\delta+5$; terbukti, menunggu telaah)

*Untuk setiap $\delta>0$ ada algoritma polinomial hampiran-$(\frac{6\alpha'}\delta+5,\,1+\delta)$ untuk setiap $\alpha'>\alpha$. Dengan $\alpha\le0.5439$, faktornya paling besar $\frac{3.264}\delta+5$.*

*Bukti.* Selesaikan program linear seperti pada Proposisi 8, dan misalkan $w$ solusinya. Ganti $w_j$ dengan $\tilde w_j=w_j-\delta g_j$, dengan $g_j\in[0,1]$ saling bebas berhukum $\mu$. Ambil pasangan dengan $|a_{jk}-(w_k-w_j)|=1+s\delta$; menurut simetri, misalkan nilainya positif. Galat barunya $1+s\delta+\delta(g_k-g_j)$.

- Karena $|g_k-g_j|\le1$, galat itu tidak pernah kurang dari $-(1+\delta)$, dan pasangan yang semula terpenuhi pada toleransi $1$ tetap terpenuhi pada toleransi $1+\delta$. Ini mencakup semua pasangan yang memuat poros.
- Pasangan dengan $s>0$ dilanggar tepat bila $g_k-g_j>1-s$, dengan peluang paling besar $\alpha's$ (untuk $s>2$ batas ini lebih besar daripada $1$).

Harapan banyak pelanggaran pada pasangan tersisa paling besar $\alpha'\,\mathrm{LP}/\delta$, padahal pembulatan ambang hanya memberi $\mathrm{LP}/\delta$. Sisanya sama dengan langkah 5 Proposisi 8. Hukum berapat tangga rasional membuat peluang bersyarat dapat dihitung, jadi metode harapan bersyarat menghilangkan keacakan. $\square$

**Akibat.** Di bawah UGC, $\delta\,C^*(\delta)$ berada pada $[\frac12,\,3.264]$ dalam limit $\delta\to0$. Jarak konstanta turun dari $12$ menjadi sekitar $6.5$. Dengan angka terbit $0.549$ saja diperoleh $3.294$.

### Batas $\alpha$ yang lebih rapat (terbukti dengan bantuan komputer, menunggu telaah)

$$0.5429\le\alpha\le0.5439.$$

- *Atas.* Rapat tangga dengan 120 sel (`hukum_pembulatan.json`). Fungsi $T(u)=\Pr[g-g'>u]$ kuadratik per sel. Kedua syarat $T(u)\le\alpha(1-u)$ dan $1-T(u)\le\alpha(1+u)$ diperiksa pada setiap sel dengan bilangan rasional.
- *Bawah.* Untuk $K(u)=\sum_iw_i\cos(t_iu)$ dengan $w_i\ge0$ berlaku $0\le\mathbb E K(g-g')=K(0)+2\int_0^1K'(u)T(u)\,du$. Masukkan $T\le\alpha(1-u)$ bila $K'>0$ dan $T\ge\max(0,1-\alpha(1+u))$ bila $K'<0$. Lima frekuensi memberi $\alpha\ge0.54295$. Kuadratur memakai batas galat Lipschitz, tetapi dihitung dengan titik mengambang, bukan aritmetika selang.

Batas bawah juga berlaku untuk campuran hukum hasil kali, karena syarat Fourier linear. Cara ini menghaluskan bukti Kalantarzadeh dkk., bukan metode baru.

### Proposisi 10 (konstanta $\alpha$ tidak dapat dihindari lewat program linear; terbukti, menunggu telaah)

Tulis $\bar\alpha$ untuk nilai $\alpha$ bila campuran hukum hasil kali diizinkan, jadi $0.5429\le\bar\alpha\le\alpha\le0.5439$.

*Untuk setiap $\varepsilon>0$ dan $\delta>0$ ada instance lengkap dengan nilai program linear global $L=\min_w\sum(|a_{jk}-(w_k-w_j)|-1)^+>0$ sehingga setiap $w$ melanggar paling sedikit $(\bar\alpha-\varepsilon)L/\delta$ pasangan pada toleransi $1+\delta$.*

*Bukti.*

1. *Dualitas.* Himpunan hukum $(g,g')$ berupa campuran hasil kali pada $[0,1]$ konveks dan kompak lemah. Peluang himpunan terbuka semikontinu bawah. Teorema minimaks memberi ukuran peluang $\nu$ berdukungan hingga pada $(0,2]$ dengan $\mathbb E_\nu\Pr[g-g'>1-s]\ge(\bar\alpha-\varepsilon)\,\mathbb E_\nu s$ untuk setiap hukum itu.
2. *Hukum tak terbatas.* Tambahkan massa besar pada $s=0$. Massa ini gratis pada $\mathbb E s$. Bila $\Pr[g-g'>1]\ge\eta$, massa itu sudah membuat ruas kiri cukup besar. Bila kurang dari $\eta$, hukum $g$ setelah digeser hampir seluruhnya berada pada selang sepanjang $2$. Untuk $\eta\to0$ setiap limitnya berada pada selang sepanjang $1$, dan semikontinuitas bawah mengembalikan langkah 1 dengan kerugian $o(1)$.
3. *Instance.* Untuk setiap pasangan, pilih arah secara acak dan $s\sim\nu$, lalu $a_{jk}=\pm(1+s\delta)$. Pada $w=0$ jumlah kelebihannya $\delta\sum s$, jadi $L\le(1+o(1))\delta\binom n2\mathbb E_\nu s$.
4. *Untuk $w$ tetap*, harapan pelanggaran paling sedikit $\binom n2\mathbb E_\nu\Pr[g-g'>1-s]-O(n)$, dengan $g$ berhukum empiris $-w/\delta$. Menurut Hoeffding, peluang menyimpang sebesar $\varepsilon n^2$ paling besar $e^{-c\varepsilon^2n^2}$.
5. *Untuk semua $w$*, pola pelanggaran ditentukan oleh $O(n^2)$ hiperbidang di $\mathbb R^n$, jadi hanya ada $n^{O(n)}$ pola. Batas gabungan menyelesaikan bukti. $L>0$ karena $w$ tanpa kelebihan akan melanggar $0$ pasangan. $\square$

**Arti.** Setiap pembulatan yang hanya dibandingkan dengan nilai program linear berhenti pada $\bar\alpha$. Ini **bukan** batas bawah untuk $C^*(\delta)$, karena $\mathrm{OPT}$ pada instance itu sendiri besar. Perbaikan berikutnya harus datang dari faktor $6$ pada penghitungan poros atau dari relaksasi yang lebih kuat.

### Uji

- `pembulatan_acak.py semua` (sekitar 2 detik): kedua sertifikat lolos. Pada 102 solusi program linear ($6\le n\le12$), rerata 4000 pembulatan tidak melampaui $0.5439\,\mathrm{LP}/\delta$ di luar galat simpangan ($4$ galat baku; nisbah terbesar $0.5457$). Jumlah pelanggaran pembulatan ambang $369$, sedangkan yang terbaik dari 4000 percobaan acak $250$. Pembandingan ini tidak setara dalam jumlah percobaan.
- `celah_pembulatan.py` (sekitar 4 detik): pada instance Proposisi 10, pencarian lokal memberi nisbah pelanggaran terhadap nilai pada $w=0$ sebesar $0.415$, $0.470$, dan $0.489$ untuk $n=100,300,600$. Ketiganya cocok dengan pola $0.54-1.25/\sqrt n$. Nilai ini batas atas bagi minimum, jadi hanya pendukung, bukan bukti.

### Yang perlu diperiksa penguji

1. Proposisi 9: kesahihan untuk $\delta$ besar, dan kelayakan harapan bersyarat dengan rapat tangga.
2. Proposisi 10 langkah 1 dan 2: pemakaian teorema minimaks dan limit $\eta\to0$.
3. Batas bawah $\alpha$: ulangi dengan aritmetika selang.
4. Tanyakan apakah $0.5429\le\alpha\le0.5439$ sudah ada pada versi lebih baru artikel Kalantarzadeh dkk.

### Hal yang gagal

- Pembulatan ke kisi berukuran $\delta$ dengan geseran bersama tidak menolong: posisi $a_{jk}$ terhadap kisi dapat dipilih lawan, sehingga nisbahnya tetap $1$.
- Hukum diskret pada $\{0,\frac12,1\}$ gagal karena $\Pr[g-g'=1]>0$ membuat nisbahnya tak terbatas pada $s\to0$.
- Konstanta $\frac12$ akan tercapai bila $g-g'$ seragam pada $[-1,1]$, tetapi ini mustahil karena fungsi karakteristiknya bernilai negatif.

### Langkah berikutnya

1. Telaah Proposisi 9 dan 10 serta batas $\alpha$ pada sesi lain.
2. Kurasi sore: Proposisi 8 boleh masuk RS-0005. Proposisi 9 dan 10 menyusul setelah ditelaah.
3. Q.1: periksa apakah faktor $6$ pada $\sum p_iV_i$ tajam.

## Telaah Proposisi 9, 10, dan Batas $\alpha$ (2026-12-27 pukul 11.32 WIB, sesi penguji)

Sesi ini tidak menyusun ketiga hasil itu. Semua langkah dihitung ulang dari definisi.

### Proposisi 9 (lolos)

- *Arah galat.* Galat baru adalah $a_{jk}-(w_k-w_j)+\delta(g_k-g_j)$. Untuk galat semula $1+s\delta$, pasangan dilanggar tepat bila $g_k-g_j>1-s$. Sisi bawah tidak pernah dilanggar karena $1+s\delta-\delta>-(1+\delta)$. Benar.
- *Poros ikut digeser.* $\tilde w_i=-\delta g_i$, tetapi pasangan $ij$ semula bergalat paling besar $1$, jadi tetap terpenuhi pada $1+\delta$. Benar.
- *$\delta$ besar.* Tidak ada syarat pada $\delta$: definisi $\alpha$ memakai $0<s\le2$, dan untuk $s>2$ berlaku $\alpha's>1$ karena $2\alpha'>1.08$. Faktornya sah untuk setiap $\delta>0$.
- *Rantai dengan Proposisi 8.* Nilai program linear poros $i$ paling besar $V_i$, karena titik terpotong $w'$ layak. Jadi harapan pelanggaran paling besar $R_i+\alpha'V_i/\delta$, dan rerata berbobot memberi $(5+6\alpha'/\delta)\mathrm{OPT}$. Benar.
- *Harapan bersyarat.* Tetapkan $g_j$ satu per satu. Sebagai fungsi $g_j$, harapan bersyarat adalah jumlah fungsi linear per potong (fungsi sebaran rapat tangga) dan fungsi tangga dari himpunan terbuka. Jadi fungsinya semikontinu bawah, minimumnya tercapai, dan cukup diperiksa pada $O(n\cdot120)$ titik patah serta ujung potongan. Waktunya polinomial dengan bilangan rasional. Benar.

### Proposisi 10 (lolos, dengan dua penjelasan)

- *Langkah 1.* Himpunan campuran $\int\mu\otimes\mu\,d\rho(\mu)$ adalah peta kontinu dari ruang kompak $\rho$, jadi konveks dan kompak lemah. Fungsi $\pi\mapsto\sup_s[\Pr_\pi(g-g'>1-s)-(\bar\alpha-\varepsilon)s]$ semikontinu bawah dan positif di setiap titik, jadi minimumnya $v_0>0$. Teorema minimaks Sion (kompak pada $\pi$, linear pada keduanya, ukuran $\nu$ berdukungan hingga tanpa syarat kompak) memberi $\nu$ dengan $\inf_\pi h(\pi,\nu)\ge v_0/2>0$. **Penjelasan 1:** kepositifan $v_0$ perlu ditulis, karena tanpa itu $\nu$ yang didapat dapat menaruh bobot di dekat $s=0$.
- *Langkah 2.* Untuk hukum hasil kali, $\Pr(|g-g'|>1)\ge\frac12\Pr(g>m+1)$ dengan $m$ median, jadi massa di luar $[m-1,m+1]$ paling besar $8\eta$. Untuk campuran, penggeseran dilakukan **per komponen**, karena hukum $g-g'$ tidak berubah. Limitnya memiliki komponen berdiameter paling besar $1$, dan semikontinuitas bawah menyelesaikan langkah ini. Benar dengan rincian itu.
- *Langkah 5.* **Penjelasan 2:** batas gabungan atas pola memerlukan hiperbidang yang tidak bergantung pada instance acak. Ini terpenuhi karena $\nu$ berdukungan hingga: semua hiperbidang berbentuk $w_k-w_j=\pm(1+s\delta)\pm(1+\delta)$ dengan $s\in\mathrm{supp}\,\nu$. Pilih satu wakil pada setiap sel dan muka susunan tetap itu ($n^{O(n)}$ wakil), lalu pakai Hoeffding pada setiap wakil. Benar dengan rincian itu.
- *Perluasan ke program linear poros.* Bukti sebenarnya membandingkan dengan nilai pada $w=0$. Tambahkan poros $i$ dengan $a_{ij}=0$ untuk semua $j$. Jendela $[-1,1]$ memuat $w=0$ dan tidak ada pasangan yang dibuang (galat $\le3$), jadi nilai program linear poros juga paling besar $\delta\sum s$. Proposisi 10 berlaku pula untuk relaksasi yang dipakai algoritma.

### Batas $\alpha$ (lolos)

- *Atas.* Diulang: `pembulatan_acak.py semua` memberi sertifikat rasional $\alpha\le0.5439$ (benar), dengan $T(0)=\frac12$. Kedua syarat sesuai dengan $\Pr(D>-v)=1-\Pr(D\ge v)$; perbedaan $>$ dan $\ge$ hanya pada himpunan berukuran nol.
- *Bawah dengan aritmetika selang* (`sertifikat_alpha.py`, sekitar 35 detik, baru). Pada 200000 titik tengah, sinus dan hasil kali dihitung dengan selang `mpmath.iv` (presisi 60 bit). Batas galat kuadratur $2(W_1+W_2)/(4n)$ sah karena integran kontinu (kedua cabang bernilai $0$ saat $K'=0$) dan Lipschitz dengan konstanta $W_1+W_2$. Hasilnya, batas atas ruas kanan pada $c=0.5429$ adalah $-2.29\times10^{-5}<0$. Jadi $\alpha\ge\bar\alpha\ge0.5429$ **terbukti dengan bantuan komputer**.
- *Versi terbit.* Versi LIPIcs (APPROX/RANDOM 2025) dibuka. Isinya $0.542<\alpha<0.549$, dengan batas bawah $0.542$ hanya pada catatan (frekuensi $4.4$ dan $8.9$), dan faktor $0.549(k+1)$. Jadi $[0.5429,0.5439]$ lebih rapat daripada versi terbit, terutama di sisi atas. Mereka juga mencatat pembulatan berkorelasi pada graf bipartit dengan $g-g'$ seragam (nisbah $\frac12$) dan menyebut kasus umum sebagai masalah terbuka. Itu sejalan dengan Proposisi 10: campuran hasil kali tidak cukup, sehingga perbaikan memerlukan korelasi yang bergantung pada instance.
- Rujukan Sharma dan Vondrák dilengkapi: *Multiway cut, pairwise realizable distributions, and descending thresholds*, STOC 2014, hlm. 724 sampai 733.

### Uji ketajaman faktor $6$ (`tajam_enam.py`, sekitar 70 detik, baru)

Ukurannya $\kappa=\min_i\mathrm{LP}_i/\mathrm{OPT}$; analisis Proposisi 8 memberi $\kappa\le6$. Pendakian bukit pada kisi $0.25$ dijalankan dengan 250 langkah, untuk $n=5,\dots,8$ dan tiga benih masing-masing. Nilai terbesarnya $\kappa=1.75$ ($n=5$, $\mathrm{OPT}=1$ dan $n=7$, $\mathrm{OPT}=2$). Ini hanya teruji secara komputasi pada ukuran kecil. Ada kemungkinan faktor $6$ jauh dari tajam, tetapi pada $n$ kecil derajat poros terkecil pada $B$ sering $0$, sehingga uji ini lemah. **Dugaan belum dirumuskan.**

### Kesimpulan sesudah telaah

Batas yang sah kini adalah $\frac12\le\liminf\delta C^*(\delta)\le\limsup\delta C^*(\delta)\le6\alpha\le3.264$ di bawah UGC. Batas atasnya tanpa syarat, dan batas bawah tanpa UGC tetap faktor konstan (Proposisi 4 dan 7). Proposisi 9, 10, dan batas $\alpha$ boleh masuk RS-0005 pada kurasi berikutnya, dengan Kalantarzadeh dkk. dikutip sebagai pemilik gagasan pembulatan.

### Hal yang gagal

- Versi HTML arXiv tidak terbuka karena izin tidak terjawab, lalu diganti versi LIPIcs dari hasil pencarian.
- Satu pencarian pendahulu untuk jendela dengan banyak poros tidak memberi sumber baru yang relevan.

### Langkah berikutnya

1. Kurasi petang: tambahkan Proposisi 9 dan 10 serta batas $\alpha$ ke RS-0005.
2. Q.1: uji $\kappa$ pada $n$ 20 sampai 40 dengan instance yang direncanakan (galat terpusat pada beberapa titik), memakai OPT dari konstruksi, bukan program bulat.
3. Coba analisis dengan dua poros: hitungan $\sum_iV_i$ memakai $|t_i|\le d_i$, padahal $t_i$ dapat saling meniadakan.

## Pertanyaan Terbuka

- **Q.1 (konstanta).** Tentukan $\lim_{\delta\to0}\delta\,C^*(\delta)$, yang berada pada $[\frac13,12]$ di bawah UGC (dirapatkan menjadi $[\frac12,10]$ oleh Proposisi 5 dan 6, lolos telaah 2026-12-26 pukul 23.32 WIB; menjadi $[\frac12,6]$ oleh Proposisi 8, lolos telaah; menjadi $[\frac12,3.264]$ oleh Proposisi 9, lolos telaah 2026-12-27 pukul 11.32 WIB). Faktor $3$ dari poros mungkin dapat dihilangkan dengan memakai beberapa poros. Belum ada dugaan.
- **Q.2 (rezim longgar).** Pada $\delta=2$ faktornya $3$. Adakah skema hampiran ($1+\varepsilon$) untuk $\delta$ tetap yang cukup besar? Teorema 3 tidak berkata apa-apa untuk $\delta\ge\frac13$.
- **Q.3 (toleransi beragam).** Apakah kebergantungan pada $\kappa$ perlu?
- **Q.4 (instance nyata).** Bila sebagian besar pasangan tepat secara acak dan hanya sedikit yang salah, apakah program linear menemukan pasangan yang salah dengan tepat?

## Rencana

1. ~~Telaah Teorema 1 sampai 3 pada sesi lain, dengan membaca naskah Svensson langsung.~~ Selesai 2026-12-26 pukul 14.32 WIB; ketiganya lolos. Proposisi 4 lolos telaah pukul 17.32 WIB. Sisa: baca pernyataan kesukaran selimut titik dari naskah aslinya.
2. ~~Cari ulang pendahulu.~~ Selesai sebagian pada 2026-12-26 pukul 14.32 WIB tanpa pendahulu. Sisa: *robust synchronization* pada $\mathbb Z$ atau $\mathbb R$ dan *correlation clustering* berjarak.
3. Rapatkan konstanta (Q.1): rerata atas poros, atau pembulatan acak ambang.
4. Rancang penyelesai aliran berongkos minimum dan bandingkan dengan program bulat Bozóki dkk. pada matriks AHP terbit serta instance buatan sampai $n$ beberapa ratus. Laporkan juga kasus kekalahan.
5. Kaitkan dengan perbandingan fuzzy segitiga: toleransi berubah menurut $\alpha$, dan $\mathrm{OPT}$ menjadi fungsi tangga terhadap $\alpha$.
6. Tulis naskah.

**Kontribusi utama:** pertukaran $\Theta(1/\delta)$ antara banyak revisi dan toleransi. **Kontribusi minimum:** Teorema 2 dengan percobaan, ditambah kesukaran pada toleransi tepat.

## Risiko

- Bukti Teorema 2 pendek; nilainya bergantung pada batas bawah yang setara.
- Batas bawah $\Theta(1/\delta)$ bersyarat pada UGC. Tanpa UGC hanya faktor konstan (Proposisi 4).
- Mungkin ada pendahulu pada literatur sinkronisasi dengan istilah lain. Literatur *dense CSP* sudah diperiksa pada 2026-12-27 dan tidak mendahului.
- Pada AHP, indeks inkonsistensi Saaty lebih lazim daripada toleransi per pasangan. Naskah harus menjelaskan alasan memakai toleransi per pasangan.

## Hal yang Gagal

- Mengandalkan poros sederhana untuk $\delta$ kecil tidak cukup: jaminannya hanya pada toleransi $3$, dan pada uji kecil nisbahnya sudah mencapai $7$ pada $\delta=0.1$.
- Harapan awal akan faktor polilogaritmik terhadap $1/\delta$ gugur di bawah UGC oleh Teorema 3.
