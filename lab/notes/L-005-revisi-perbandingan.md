# L-005: Revisi Paling Sedikit agar Perbandingan Fuzzy Lengkap Konsisten dalam Toleransi

- **Asal:** gagasan baru; masalah perbaikan matriks perbandingan berpasangan pada AHP dan relasi preferensi fuzzy
- **Bidang:** pengambilan keputusan fuzzy, optimasi kombinatorial pada graf lengkap, algoritma hampiran
- **Tahap:** Rencana (semua bukti menunggu telaah sesi lain)
- **Sesi:** 2026-12-26 pukul 11.32 WIB (penyusun)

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

## Hasil (terbukti 2026-12-26 pukul 11.32 WIB, menunggu telaah)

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

## Pertanyaan Terbuka

- **Q.1 (konstanta).** Tentukan $\lim_{\delta\to0}\delta\,C^*(\delta)$, yang berada pada $[\frac13,12]$ di bawah UGC. Faktor $3$ dari poros mungkin dapat dihilangkan dengan memakai beberapa poros. Belum ada dugaan.
- **Q.2 (rezim longgar).** Pada $\delta=2$ faktornya $3$. Adakah skema hampiran ($1+\varepsilon$) untuk $\delta$ tetap yang cukup besar? Teorema 3 tidak berkata apa-apa untuk $\delta\ge\frac13$.
- **Q.3 (toleransi beragam).** Apakah kebergantungan pada $\kappa$ perlu?
- **Q.4 (instance nyata).** Bila sebagian besar pasangan tepat secara acak dan hanya sedikit yang salah, apakah program linear menemukan pasangan yang salah dengan tepat?

## Rencana

1. Telaah Teorema 1 sampai 3 pada sesi lain, dengan membaca naskah Svensson langsung. **Titik keputusan:** bila Teorema 3 gagal, gagasan turun menjadi algoritma berjaminan dengan batas bawah yang lebih lemah.
2. Cari ulang pendahulu dengan istilah *minimum disagreement*, *approximate synchronization*, *outliers*, dan *min-CSP complete instances*.
3. Rapatkan konstanta (Q.1): rerata atas poros, atau pembulatan acak ambang.
4. Rancang penyelesai aliran berongkos minimum dan bandingkan dengan program bulat Bozóki dkk. pada matriks AHP terbit serta instance buatan sampai $n$ beberapa ratus. Laporkan juga kasus kekalahan.
5. Kaitkan dengan perbandingan fuzzy segitiga: toleransi berubah menurut $\alpha$, dan $\mathrm{OPT}$ menjadi fungsi tangga terhadap $\alpha$.
6. Tulis naskah.

**Kontribusi utama:** pertukaran $\Theta(1/\delta)$ antara banyak revisi dan toleransi. **Kontribusi minimum:** Teorema 2 dengan percobaan, ditambah kesukaran pada toleransi tepat.

## Risiko

- Bukti Teorema 2 pendek; nilainya bergantung pada batas bawah yang setara.
- Batas bawah bersyarat pada UGC.
- Mungkin ada pendahulu pada literatur sinkronisasi dengan istilah lain. Pencarian sesi ini belum mendalam.
- Pada AHP, indeks inkonsistensi Saaty lebih lazim daripada toleransi per pasangan. Naskah harus menjelaskan alasan memakai toleransi per pasangan.

## Hal yang Gagal

- Mengandalkan poros sederhana untuk $\delta$ kecil tidak cukup: jaminannya hanya pada toleransi $3$, dan pada uji kecil nisbahnya sudah mencapai $7$ pada $\delta=0.1$.
- Harapan awal akan faktor polilogaritmik terhadap $1/\delta$ gugur di bawah UGC oleh Teorema 3.
