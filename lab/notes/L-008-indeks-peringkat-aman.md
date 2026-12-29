# L-008: Indeks Peringkat Fuzzy yang Menjaga Kemudahan Optimasi Kombinatorial

- **Asal:** gagasan baru, pertemuan optimasi pada graf dan pemeringkatan bilangan fuzzy.
- **Tahap:** Rencana. Semua bukti di bawah **menunggu telaah** sesi lain.
- **Sesi:** 2026-12-29 pukul 11.32 WIB (penyusun).

## Masalah

Banyak artikel menyelesaikan lintasan terpendek atau pohon merentang minimum berbobot fuzzy dengan cara berikut: jumlahkan bobot secara fuzzy, lalu bandingkan hasilnya dengan suatu indeks peringkat $F$. Algoritmanya tetap Dijkstra, Prim, atau Kruskal.

**Pertanyaan.** Untuk indeks $F$ yang mana algoritma itu benar? Bila tidak benar, seberapa sukar masalahnya?

## Ketentuan

- Bilangan fuzzy ditulis sebagai vektor parameter pada kerucut konveks $C\subseteq\mathbb R^d$ yang berinterior. Contoh: trapesium $C=\{0\le a\le b\le c\le d\}$, segitiga $C=\{0\le a\le b\le c\}$. Penjumlahan fuzzy adalah penjumlahan vektor. $\mathbf 1$ ialah bilangan tegas satu, dan $\mathbf 1\in C$.
- Indeks $F:C\to\mathbb R$ *tetap*, kontinu, dan tidak turun bila bilangan digeser ke kanan: $F(x+t\mathbf 1)\ge F(x)$ untuk $t\ge0$.
- Masalah: pilih struktur $S$ (lintasan, pohon merentang, penugasan) yang meminimumkan $F\big(\sum_{e\in S}w_e\big)$, dengan $w_e\in C$ rasional.
- $F$ *kuasi-cekung* bila $F(\text{titik pada ruas }xy)\ge\min\{F(x),F(y)\}$.

## Literatur yang Dibuka (2026-12-29)

1. [Yang dkk., *Approximation Algorithms for Route Planning with Nonlinear Objectives*](https://arxiv.org/pdf/1511.07412): FPTAS untuk tujuan taklinear yang mulus. Kesukaran hanya untuk kelas tertentu (rasio, atau fungsi satu peubah yang minimumnya di dalam). Tidak memuat pembagian kelas.
2. [Mittal dan Schulz, *An FPTAS for Optimizing a Class of Low-Rank Functions Over a Polytope*](https://optimization-online.org/wp-content/uploads/2011/09/3152.pdf): FPTAS bila $g$ monoton per komponen dan $g(\lambda y)\le\lambda^cg(y)$. Kesukaran hanya untuk contoh khusus.
3. [Berstein dkk., *Nonlinear Matroid Optimization and Experimental Design*](https://arxiv.org/pdf/0707.4618): minimisasi fungsi cekung atas sejumlah tetap bobot pada matroid polinomial (dikutip dari Hassin dan Tamir, serta Onn). $f(y)=(y-u)^2$ NP-lengkap. Norma minimum pada lintasan bersisi rangkap juga sukar. **Ini pendahulu terdekat untuk Teorema 2.**
4. [Barth, Funke, dan Proissl (ESA 2022)](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2022.14): banyak lintasan terpendek ekstrem dengan $d$ jenis biaya ialah $n^{O(\log^{d-1}n)}$.
5. [Kelner dan Nikolova, *On the Hardness and Smoothed Complexity of Quasi-Concave Minimization*](https://users.ece.utexas.edu/~nikolova/papers/QuasiConcave.pdf): kesukaran untuk pangkat tak tetap; tidak memuat pembagian kelas.
6. [Chen dan Nie, *Bicriterion Shortest Path Problem with a General Nonadditive Cost*](https://www.sciencedirect.com/science/article/abs/pii/S0191261513000908) (hanya halaman abstrak dan pengantar): mengutip Henig (1985), bahwa lintasan optimal efisien secara konveks bila tujuannya kuasi-cekung.
7. [Akdemir dan Moran (2026), *Shortest Path Problem with Subnormal Gaussian Fuzzy Costs*](https://arxiv.org/pdf/2605.27317.pdf): membuktikan indeksnya aditif, tetapi tidak menandai indeks mana yang aman.
8. [*Prim's Algorithm for Solving Minimum Spanning Tree Problem in Fuzzy Environment*](https://www.academia.edu/29632163/Prims_algorithm_for_solving_minimum_spanning_tree_problem_in_fuzzy_environment): Prim dengan indeks rata-rata bertingkat, tanpa bukti keoptimalan. Menurut Teorema 1 caranya sah, karena indeksnya linear.
9. [*Admissible Orders on Fuzzy Numbers*](https://arxiv.org/pdf/2003.01530): urutan total dan hubungannya dengan operasi hitung; tidak membahas optimasi.
10. [Nguyen (2017), *Methods in Ranking Fuzzy Numbers: A Unified Index and Comparative Reviews*](https://core.ac.uk/download/195026246.pdf): indeks sentroid dikali luas kiri dan kanan.

**Celah.** Pada artikel yang diperiksa, belum ada pembagian kelas indeks menurut kesukaran masalah kombinatorialnya, dan belum ada peringatan bahwa indeks sentroid pada trapesium membuat masalahnya NP-hard.

**Gagal dibuka:** Tsaggouris dan Zaroliagis (*Non-additive Shortest Paths*), artikel algoritma genetika untuk lintasan fuzzy (2020), *Fuzzy Shortest Path Problem Based on Index Ranking* (ResearchGate), dan laporan ECCC 2026/142. **Belum dicoba:** Hassin dan Tamir (1989) serta Henig (1985), yang baru dikenal lewat kutipan.

## Hasil

### Teorema 1 (indeks yang aman). Terbukti, menunggu telaah

*Misalkan $F(x+t\mathbf 1)$ naik tegas terhadap $t$. Pernyataan berikut setara.*

1. *Dijkstra yang membandingkan label fuzzy dengan $F$ benar pada setiap graf berbobot di $C$ (demikian pula Kruskal).*
2. *$F(A)\le F(B)\Rightarrow F(A+D)\le F(B+D)$ untuk semua $A,B,D\in C$.*
3. *$F=\varphi\circ L$ dengan $L$ linear dan $\varphi$ naik tegas.*

*Mendefuzzifikasi setiap sisi lebih dahulu, lalu menjumlahkan nilai tegasnya, benar pada setiap graf jika dan hanya jika $F=\kappa L$ dengan $\kappa>0$.* (Untuk Dijkstra, $L\ge0$ pada $C$ dianggap berlaku.)

*Bukti.* (3)$\Rightarrow$(1) jelas, karena masalahnya setara dengan bobot tegas $L(w_e)$.

(1)$\Rightarrow$(2). Andaikan $F(A)\le F(B)$ dan $F(A+D)>F(B+D)$. Ganti $B$ dengan $B+\epsilon\mathbf 1$ dengan $\epsilon$ kecil, sehingga $F(A)<F(B)$ tegas dan ketaksamaan kedua bertahan. Ambil dua sisi rangkap $A,B$ yang disusul satu sisi $D$. Kedua algoritma memilih $A$, padahal $B$ lebih baik.

(2)$\Rightarrow$(3). Kebalikan (2) juga berlaku: bila $F(A+D)\le F(B+D)$ tetapi $F(A)>F(B)$, maka $F(B+\epsilon\mathbf 1)\le F(A)$ untuk suatu $\epsilon>0$. Akibatnya $F(B+D)<F(B+D+\epsilon\mathbf 1)\le F(A+D)$, mustahil. Jadi relasi "$A-B\succeq0$ bila $F(A)\ge F(B)$" terdefinisi baik pada $C-C=\mathbb R^d$. Relasi ini praurutan total yang tertutup dan tak berubah oleh pergeseran. Himpunan $P=\{x\succeq0\}$ tertutup, $P+P\subseteq P$, dan $P\cup(-P)=\mathbb R^d$. Bila $kx\in P$ dan $x\notin P$, maka $-x\succ0$ dan $-kx\succ0$, mustahil. Jadi $P$ tertutup terhadap skala rasional, sehingga $P$ kerucut konveks tertutup. Karena $-\mathbf 1\notin P$, $P$ setengah ruang $\{L\ge0\}$.

*Bagian kedua.* Dua sisi rangkap disusul satu sisi memberi (2), jadi $F=\varphi\circ L$. Bandingkan lintasan dua sisi $A_1,A_2$ dengan satu sisi $B$ yang $L(B)$-nya sedikit di atas atau di bawah $L(A_1)+L(A_2)$. Kebenaran memaksa $\varphi(s+t)=\varphi(s)+\varphi(t)$, dan karena kontinu $\varphi$ linear. $\square$

### Teorema 2 (kesukaran). Terbukti, menunggu telaah

*Misalkan $F$ semialjabar dengan koefisien aljabar, kontinu, dan tidak turun sepanjang $\mathbf 1$. Bila $F$ tidak kuasi-cekung pada $C$, maka meminimumkan $F(\sum w_e)$ NP-hard untuk lintasan terpendek, pohon merentang, dan penugasan. Ini berlaku bahkan pada lintasan $n$ sisi yang setiap sisinya dirangkap dua.*

*Bukti.* *Langkah 1 (titik sentuh).* Ada $x,y$ di interior $C$ dan $z$ pada ruas $xy$ dengan $F(z)<c<\min\{F(x),F(y)\}$. Semua syaratnya terbuka, jadi $x,y$ dapat dipilih rasional. Arah $y-x$ tidak sejajar $\mathbf 1$, karena $F$ monoton di sana. Pada bidang $x+s(y-x)+t\mathbf 1$ tulis $\phi(s)=\sup\{t:F\le c\}$ (boleh $-\infty$). Karena monoton, $F\le c$ tepat bila $t\le\phi(s)$. Fungsi $\phi$ semikontinu atas, $\phi(0)<0$, $\phi(1)<0$, dan $\phi(s_z)>0$.

Untuk $\mu$ mendekati $0$, maksimum $\phi(s)-\mu s$ pada $[0,1]$ tercapai di interior dan nilainya positif. Karena $\phi$ semialjabar, titik maksimumnya tunggal kecuali untuk berhingga banyak $\mu$. Pilih $\mu$ rasional yang tidak dikecualikan. Titik sentuh $p$ yang diperoleh berada di atas ruas $xy$ (searah $\mathbf 1$), jadi masih di interior $C$. Dengan arah rasional $v=(y-x)+\mu\mathbf 1$ diperoleh
$$F(p)=c,\qquad F(p+\tau v)>c\quad(0<|\tau|\le\epsilon).$$

*Langkah 2 (sela).* Karena semialjabar, $F(p+\tau v)-c\ge K|\tau|^k$ (Łojasiewicz) dan $F$ bersifat Hölder di sekitar $p$. Titik $p$ aljabar dan tetap, jadi hampiran rasional $\tilde p$ dengan galat $\eta$ dihitung dalam waktu polinomial terhadap $\log\frac1\eta$. Dengan $\eta$ sebesar suatu pangkat tetap dari $\frac1{nA}$, berlaku $F(\tilde p)<F(\tilde p+\tau v)$ untuk semua $\frac\epsilon{nA}\le|\tau|\le\epsilon$.

*Langkah 3 (reduksi dari Partition).* Untuk bilangan bulat positif $a_1,\dots,a_n$ dengan jumlah $A$, sisi rangkap ke-$i$ berbobot $\frac1n\tilde p\pm\frac{\epsilon a_i}{nA}v$. Keduanya di $C$ bila $\epsilon$ cukup kecil. Pilihan tanda memberi jumlah $\tilde p+\tau v$ dengan $\tau=\frac{\epsilon}{nA}\sum\pm a_i$. Nilai $\tau$ nol atau $|\tau|\ge\frac{\epsilon}{nA}$. Jadi solusi optimum memiliki $\tau=0$ tepat bila Partition berjawaban ya. Lintasan dan pohon merentang pada graf ini sama-sama memilih satu sisi dari setiap pasangan. Untuk penugasan, ganti setiap pasangan dengan siklus empat sisi. $\square$

### Teorema 3 (kelas yang tersisa). Terbukti dengan mengutip hasil terbit, menunggu telaah

*Misalkan $F$ kuasi-cekung dan dapat dibandingkan dalam waktu polinomial, dengan $d$ tetap.*

1. *Basis matroid optimum ditemukan dalam waktu polinomial.*
2. *Bila $F$ juga monoton per komponen pada $C$, lintasan terpendek diselesaikan dalam waktu $n^{O(\log^{d-1}n)}$.*

*Bukti.* Minimum $F$ pada $\mathrm{conv}\{\sum_{e\in S}w_e\}$ tercapai di titik ekstrem. Untuk matroid, titik ekstrem ditentukan oleh urutan bobot $\lambda\cdot w_e$, dan susunan hiperbidang $\lambda\cdot(w_e-w_f)=0$ memberi polinomial banyak urutan. Untuk lintasan, setiap jumlah mendominasi suatu kombinasi konveks titik ekstrem berarah $\lambda\ge0$; kombinasi itu masih di $C$, jadi cukup titik ekstrem tersebut. Banyaknya dibatasi sumber nomor 4, dan pencacahannya memakai Dijkstra berbobot $\lambda$ pada dimensi tetap. $\square$

**Trikotomi.** Untuk indeks semialjabar yang naik tegas sepanjang $\mathbf 1$ dan monoton per komponen: setara linear (cara baku benar), kuasi-cekung (matroid polinomial, lintasan kuasi-polinomial), dan selain itu (NP-hard, tetapi memiliki FPTAS menurut kerangka sumber nomor 2 bila $F>0$ dan $F(\lambda x)\le\lambda^cF(x)$).

### Proposisi 4 (sentroid pada trapesium). Terbukti, menunggu telaah

Titik berat bilangan trapesium ialah
$$\bar x(a,b,c,d)=\frac{c^2+cd+d^2-a^2-ab-b^2}{3(c+d-a-b)}.$$

1. *Untuk $\bar x$ pada trapesium, lintasan terpendek, pohon merentang minimum, dan penugasan NP-hard, bahkan untuk data bulat. Pada segitiga dan pada trapesium setangkup $\bar x$ linear, jadi cara baku benar.*
2. *Dengan $p=(2,3,4,7)$ dan $v=(-1,-1,-7,5)$ berlaku $\bar x(kp+\tau v)=k\,\bar x(p)+\frac{2\tau^2}k$.*

*Bukti.* Butir 2 identitas aljabar: penyebutnya $18k$, dan suku lintas pada pembilang nol. Untuk butir 1, sisi rangkap ke-$i$ berbobot $Mp\pm a_iv$ dengan $M=6\max a_i$; keduanya trapesium tak negatif. Jumlahnya $nMp+\tau v$ dengan $\tau=\sum\pm a_i$, jadi nilai $\le nM\bar x(p)$ tercapai tepat bila Partition berjawaban ya. Untuk segitiga $\bar x=\frac{a+b+c}3$; untuk trapesium setangkup $\bar x=\frac{a+d}2$. $\square$

### Proposisi 5 (wakil linear untuk sentroid). Batas kasar terbukti; tetapannya dihitung pada kisi

Tulis $\delta_1=\frac{b-a}2$, $\delta_2=\frac{d-c}2$, dan $D=c+d-a-b$. Maka
$$\bar x=\frac{a+b+c+d}4+\frac{(\delta_2-\delta_1)(\delta_2+\delta_1)}{3D},\qquad D\ge2(\delta_1+\delta_2).$$
Jadi $\bar x$ selalu berada di antara dua indeks linear $L_1=\frac{a+b+c+d}4$ dan $L_2=\frac{2a+b+c+2d}6$. Kruskal atau Dijkstra dengan $L_2$ karena itu memberi hampiran berasio konstan, yaitu $\sup\frac{\bar x}{L_2}\big/\inf\frac{\bar x}{L_2}$. Pada kisi $\frac1{40}$ rasionya $1.1291$. Bila $a=b=0$, infimumnya tepat $4\sqrt3-6\approx0.9282$.

## Letak Beberapa Indeks

| Indeks | Segitiga | Trapesium |
| --- | --- | --- |
| rata-rata bertingkat, dan indeks linear lain | aman | aman |
| sentroid $\bar x$ | aman | NP-hard (Proposisi 4) |
| jarak Cheng $\sqrt{\bar x^2+\bar y^2}$ | label fuzzy aman; menjumlahkan nilai tegas keliru | melanggar kuasi-cekung |
| luas Chu dan Tsao $\bar x\bar y$ | aman ($\bar y=\frac13$) | melanggar kuasi-cekung |
| sentroid ditambah simpangan baku | melanggar kuasi-cekung | melanggar kuasi-cekung |
| sentroid dikali luas kiri-kanan (Nguyen, 2017) | kuasi-cekung, tidak linear | belum diperiksa |

Catatan: $\bar y$ melompat pada bilangan tegas ($\frac12$, bukan $\frac13$), jadi baris Cheng serta Chu dan Tsao hanya berlaku di luar bilangan tegas. Monotonnya sepanjang $\mathbf 1$ jelas bila $\bar x\ge0$, karena $\bar y$ tetap. Rumus indeks Cheng serta Chu dan Tsao ditulis dari pengetahuan umum; sumber aslinya belum dibuka. Baris Nguyen memakai luas trapesium sisi kiri dan kanan yang linear dan positif, dan perlu dicocokkan lagi dengan naskahnya.

## Uji (2026-12-29)

`lab/code/L-008/uji_peringkat.py`, dengan bilangan rasional eksak kecuali indeks bersimpangan baku:

- Identitas Proposisi 4 terverifikasi secara simbolik. Reduksinya cocok pada 400 instance (214 ya, 186 tidak, $n\le8$).
- Pencarian saksi pada 60000 ruas acak per indeks. Indeks linear: nol. Sentroid trapesium: 415 ruas melanggar kuasi-cekung dan 411 melanggar kuasi-cembung. Pada segitiga, Chu dan Tsao melanggar pada 24 ruas; dugaan sebabnya lompatan $\bar y$ di bilangan tegas, belum dipisahkan.
- Pada 300 graf $K_5$ acak berbobot trapesium, Kruskal yang membandingkan sentroid meleset pada 23 graf, dengan rasio terbesar $1.0091$. Kruskal dengan $L_2$ meleset pada 42 graf, dengan rasio terbesar $1.0206$. Jadi kesalahannya nyata tetapi kecil pada data acak.

## Penilaian Jujur

- Bagian linear pada Teorema 1 mengikuti alat baku (praurutan tertutup yang tak berubah oleh pergeseran). Teorema 3 merangkai hasil terbit. Kebaruannya terletak pada Teorema 2, pembagian kelasnya, dan penempatan indeks yang lazim.
- Kasus kuadrat pada Teorema 2 sudah dikenal (sumber nomor 3). Yang ditambahkan: *setiap* indeks yang tidak kuasi-cekung, tanpa memilih fungsinya.
- Penelaah dapat bertanya apakah pembagian kelas ini sudah dikenal pada optimasi dwikriteria. Pencarian sesi ini tidak menemukannya, tetapi pencariannya baru sekali.

## Rencana

1. Telaah Teorema 1 sampai 3 dan Proposisi 4 dan 5 pada sesi lain, terutama langkah 1 pada Teorema 2.
2. Cari pendahulu dengan istilah lain: *nonlinear scalarization*, *utility shortest path*, *parametric matroid*, Henig (1985), Hassin dan Tamir (1989).
3. **Titik keputusan.** Bila dikotomi kuasi-cekung sudah terbit untuk $d=2$, artikel bergeser ke versi fuzzy: letak indeks dan rasio wakil linear.
4. Buka sumber asli paling sedikit enam indeks peringkat, lalu tentukan kelasnya dengan bukti, bukan hanya saksi acak.
5. Tentukan wakil linear terbaik bagi sentroid dan tetapan tepatnya, serta batas bawahnya.
6. Ulangi contoh dari artikel lintasan fuzzy yang memakai indeks taklinear, dan laporkan apakah jawabannya berubah.
7. **Jalan mundur:** Teorema 1, Proposisi 4, dan Proposisi 5 membentuk catatan pendek tentang indeks sentroid.

## Risiko

- Indeks yang bergantung pada seluruh himpunan alternatif (misalnya himpunan maksimum dan minimum) berada di luar kerangka ini.
- Kelas tengah mungkin hanya berisi sedikit indeks terbit.
- Kesukaran memakai bobot biner; untuk bobot kecil pemrograman dinamis cukup.

## Langkah Berikutnya

1. Penguji: serang Teorema 2 (ketunggalan titik sentuh, kontinuitas pada tepi $C$) dan cari pendahulunya.
2. Buktikan tetapan $1.1291$ dan optimumkan campuran $L_1$ dan $L_2$.
