# L-008: Indeks Peringkat Fuzzy yang Menjaga Kemudahan Optimasi Kombinatorial

- **Asal:** gagasan baru, pertemuan optimasi pada graf dan pemeringkatan bilangan fuzzy.
- **Tahap:** Penguji. Teorema 1, 3, Proposisi 4, dan 5 lolos telaah. Teorema 2 lolos **setelah syaratnya diperbaiki**. Proposisi 6, Teorema 7, Akibat 8, dan Proposisi 9 baru dan **menunggu telaah** sesi lain.
- **Sesi:** 2026-12-29 pukul 11.32 WIB (penyusun); 2026-12-29 pukul 14.32 WIB (penguji, lalu penyusun Proposisi 6 sampai 9).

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

### Teorema 1 (indeks yang aman). Terbukti, lolos telaah dengan satu penjelasan

*Misalkan $F(x+t\mathbf 1)$ naik tegas terhadap $t$. Pernyataan berikut setara.*

1. *Dijkstra yang membandingkan label fuzzy dengan $F$ benar pada setiap graf berbobot di $C$ (demikian pula Kruskal).*
2. *$F(A)\le F(B)\Rightarrow F(A+D)\le F(B+D)$ untuk semua $A,B,D\in C$.*
3. *$F=\varphi\circ L$ dengan $L$ linear dan $\varphi$ naik tegas.*

*Mendefuzzifikasi setiap sisi lebih dahulu, lalu menjumlahkan nilai tegasnya, benar pada setiap graf jika dan hanya jika $F=\kappa L$ dengan $\kappa>0$.* (Untuk Dijkstra, $L\ge0$ pada $C$ dianggap berlaku.)

*Bukti.* (3)$\Rightarrow$(1) jelas, karena masalahnya setara dengan bobot tegas $L(w_e)$.

(1)$\Rightarrow$(2). Andaikan $F(A)\le F(B)$ dan $F(A+D)>F(B+D)$. Ganti $B$ dengan $B+\epsilon\mathbf 1$ dengan $\epsilon$ kecil, sehingga $F(A)<F(B)$ tegas dan ketaksamaan kedua bertahan. Ambil dua sisi rangkap $A,B$ yang disusul satu sisi $D$. Kedua algoritma memilih $A$, padahal $B$ lebih baik.

(2)$\Rightarrow$(3). Kebalikan (2) juga berlaku: bila $F(A+D)\le F(B+D)$ tetapi $F(A)>F(B)$, maka $F(B+\epsilon\mathbf 1)\le F(A)$ untuk suatu $\epsilon>0$. Akibatnya $F(B+D)<F(B+D+\epsilon\mathbf 1)\le F(A+D)$, mustahil. Jadi relasi "$A-B\succeq0$ bila $F(A)\ge F(B)$" terdefinisi baik pada $C-C=\mathbb R^d$. Relasi ini praurutan total yang tertutup dan tak berubah oleh pergeseran. Himpunan $P=\{x\succeq0\}$ tertutup, $P+P\subseteq P$, dan $P\cup(-P)=\mathbb R^d$. Bila $kx\in P$ dan $x\notin P$, maka $-x\succ0$ dan $-kx\succ0$, mustahil. Jadi $P$ tertutup terhadap skala rasional, sehingga $P$ kerucut konveks tertutup. Karena $-\mathbf 1\notin P$, $P$ setengah ruang $\{L\ge0\}$.

*Bagian kedua.* Dua sisi rangkap disusul satu sisi memberi (2), jadi $F=\varphi\circ L$. Bandingkan lintasan dua sisi $A_1,A_2$ dengan satu sisi $B$ yang $L(B)$-nya sedikit di atas atau di bawah $L(A_1)+L(A_2)$. Kebenaran memaksa $\varphi(s+t)=\varphi(s)+\varphi(t)$, dan karena kontinu $\varphi$ linear. $\square$

### Teorema 2 (kesukaran). Terbukti, lolos telaah setelah diperbaiki

(Versi pertama hanya meminta $F$ tidak turun sepanjang $\mathbf 1$. Versi itu keliru; lihat Proposisi 6.)

*Misalkan $F$ semialjabar dengan koefisien aljabar, kontinu, dan naik tegas sepanjang $\mathbf 1$. Bila $F$ tidak kuasi-cekung pada $C$, maka meminimumkan $F(\sum w_e)$ NP-hard untuk lintasan terpendek, pohon merentang, dan penugasan. Ini berlaku bahkan pada lintasan $n$ sisi yang setiap sisinya dirangkap dua.*

*Bukti.* *Langkah 1 (titik sentuh).* Ada $x,y$ di interior $C$ dan $z$ pada ruas $xy$ dengan $F(z)<\min\{F(x),F(y)\}$. Syarat ini terbuka, jadi $x,y$ dapat dipilih rasional. Tulis $m$ untuk minimum $F$ pada ruas $xy$, dan $m'$ untuk minimum $F$ pada ruas itu setelah digeser sejauh $\mathbf 1$. Karena $F$ naik tegas dan ruasnya kompak, $m'>m$. Pilih $c$ rasional dengan $m<c<\min\{m',F(x),F(y)\}$. Arah $y-x$ tidak sejajar $\mathbf 1$, karena $F$ monoton di sana. Pada bidang $x+s(y-x)+t\mathbf 1$ tulis $\phi(s)=\sup\{t:F\le c\}$ (boleh $-\infty$). Karena monoton, $F\le c$ tepat bila $t\le\phi(s)$. Fungsi $\phi$ semikontinu atas, $\phi(0)<0$, $\phi(1)<0$, dan $\phi>0$ di titik minimum $F$ pada ruas itu. Karena $c<m'$, berlaku $\phi<1$ di seluruh $[0,1]$, jadi $\phi$ terbatas atas dan maksimumnya tercapai.

Untuk $\mu$ mendekati $0$, maksimum $\phi(s)-\mu s$ pada $[0,1]$ tercapai di interior dan nilainya positif. Karena $\phi$ semialjabar, titik maksimumnya tunggal kecuali untuk berhingga banyak $\mu$. Pilih $\mu$ rasional yang tidak dikecualikan. Titik sentuh $p$ yang diperoleh berada di atas ruas $xy$ (searah $\mathbf 1$), jadi masih di interior $C$. Dengan arah rasional $v=(y-x)+\mu\mathbf 1$ diperoleh
$$F(p)=c,\qquad F(p+\tau v)>c\quad(0<|\tau|\le\epsilon).$$

*Langkah 2 (sela).* Karena semialjabar, $F(p+\tau v)-c\ge K|\tau|^k$ (Łojasiewicz) dan $F$ bersifat Hölder di sekitar $p$. Titik $p$ aljabar dan tetap, jadi hampiran rasional $\tilde p$ dengan galat $\eta$ dihitung dalam waktu polinomial terhadap $\log\frac1\eta$. Dengan $\eta$ sebesar suatu pangkat tetap dari $\frac1{nA}$, berlaku $F(\tilde p)<F(\tilde p+\tau v)$ untuk semua $\frac\epsilon{nA}\le|\tau|\le\epsilon$.

*Langkah 3 (reduksi dari Partition).* Untuk bilangan bulat positif $a_1,\dots,a_n$ dengan jumlah $A$, sisi rangkap ke-$i$ berbobot $\frac1n\tilde p\pm\frac{\epsilon a_i}{nA}v$. Keduanya di $C$ bila $\epsilon$ cukup kecil. Pilihan tanda memberi jumlah $\tilde p+\tau v$ dengan $\tau=\frac{\epsilon}{nA}\sum\pm a_i$. Nilai $\tau$ nol atau $|\tau|\ge\frac{\epsilon}{nA}$. Jadi solusi optimum memiliki $\tau=0$ tepat bila Partition berjawaban ya. Lintasan dan pohon merentang pada graf ini sama-sama memilih satu sisi dari setiap pasangan. Untuk penugasan, ganti setiap pasangan dengan siklus empat sisi. $\square$

### Teorema 3 (kelas yang tersisa). Terbukti dengan mengutip hasil terbit, lolos telaah

*Misalkan $F$ kuasi-cekung dan dapat dibandingkan dalam waktu polinomial, dengan $d$ tetap.*

1. *Basis matroid optimum ditemukan dalam waktu polinomial.*
2. *Bila $F$ juga monoton per komponen pada $C$, lintasan terpendek diselesaikan dalam waktu $n^{O(\log^{d-1}n)}$.*

*Bukti.* Minimum $F$ pada $\mathrm{conv}\{\sum_{e\in S}w_e\}$ tercapai di titik ekstrem. Untuk matroid, titik ekstrem ditentukan oleh urutan bobot $\lambda\cdot w_e$, dan susunan hiperbidang $\lambda\cdot(w_e-w_f)=0$ memberi polinomial banyak urutan. Untuk lintasan, setiap jumlah mendominasi suatu kombinasi konveks titik ekstrem berarah $\lambda\ge0$; kombinasi itu masih di $C$, jadi cukup titik ekstrem tersebut. Banyaknya dibatasi sumber nomor 4, dan pencacahannya memakai Dijkstra berbobot $\lambda$ pada dimensi tetap. $\square$

**Trikotomi.** Untuk indeks semialjabar yang naik tegas sepanjang $\mathbf 1$ dan monoton per komponen: setara linear (cara baku benar), kuasi-cekung (matroid polinomial, lintasan kuasi-polinomial), dan selain itu (NP-hard, tetapi memiliki FPTAS menurut kerangka sumber nomor 2 bila $F>0$ dan $F(\lambda x)\le\lambda^cF(x)$).

### Proposisi 4 (sentroid pada trapesium). Terbukti, lolos telaah

Titik berat bilangan trapesium ialah
$$\bar x(a,b,c,d)=\frac{c^2+cd+d^2-a^2-ab-b^2}{3(c+d-a-b)}.$$

1. *Untuk $\bar x$ pada trapesium, lintasan terpendek, pohon merentang minimum, dan penugasan NP-hard, bahkan untuk data bulat. Pada segitiga dan pada trapesium setangkup $\bar x$ linear, jadi cara baku benar.*
2. *Dengan $p=(2,3,4,7)$ dan $v=(-1,-1,-7,5)$ berlaku $\bar x(kp+\tau v)=k\,\bar x(p)+\frac{2\tau^2}k$.*

*Bukti.* Butir 2 identitas aljabar: penyebutnya $18k$, dan suku lintas pada pembilang nol. Untuk butir 1, sisi rangkap ke-$i$ berbobot $Mp\pm a_iv$ dengan $M=6\max a_i$; keduanya trapesium tak negatif. Jumlahnya $nMp+\tau v$ dengan $\tau=\sum\pm a_i$, jadi nilai $\le nM\bar x(p)$ tercapai tepat bila Partition berjawaban ya. Untuk segitiga $\bar x=\frac{a+b+c}3$; untuk trapesium setangkup $\bar x=\frac{a+d}2$. $\square$

### Proposisi 5 (wakil linear untuk sentroid). Batas kasar terbukti, lolos telaah; digantikan oleh Proposisi 9

Tulis $\delta_1=\frac{b-a}2$, $\delta_2=\frac{d-c}2$, dan $D=c+d-a-b$. Maka
$$\bar x=\frac{a+b+c+d}4+\frac{(\delta_2-\delta_1)(\delta_2+\delta_1)}{3D},\qquad D\ge2(\delta_1+\delta_2).$$
Jadi $\bar x$ selalu berada di antara dua indeks linear $L_1=\frac{a+b+c+d}4$ dan $L_2=\frac{2a+b+c+2d}6$. Kruskal atau Dijkstra dengan $L_2$ karena itu memberi hampiran berasio konstan, yaitu $\sup\frac{\bar x}{L_2}\big/\inf\frac{\bar x}{L_2}$. Pada kisi $\frac1{40}$ rasionya $1.1291$. Bila $a=b=0$, infimumnya tepat $4\sqrt3-6\approx0.9282$.

### Proposisi 6 (syarat naik tegas pada Teorema 2 diperlukan). Terbukti, menunggu telaah

*Ambil $F(a,b,c,d)=h(d-a)$ dengan $h(z)=\max\{1-z,\,z-2,\,0\}$. Indeks ini semialjabar, kontinu, tidak turun sepanjang $\mathbf 1$ (bahkan tetap), dan tidak kuasi-cekung. Namun, pada lintasan yang setiap sisinya dirangkap dua, masalahnya dapat diselesaikan dalam waktu polinomial.*

*Bukti.* $h(0)=h(3)=1$ dan $h(\frac32)=0$, jadi $F$ tidak kuasi-cekung. Pasangan ke-$i$ memberi pilihan $x_i\le y_i$ dengan $x_i,y_i\ge0$. Tulis $e_i=y_i-x_i$ dan $\ell=\sum x_i$. Bila $\ell\ge1$, pilihan terkecil optimum. Bila $\ell<1$, naikkan pasangan dengan $e_i\le1$ satu per satu. Setiap langkah paling besar $1$, jadi jumlahnya tidak dapat melompati $[1,2]$. Bila tidak pernah masuk ke sana, jumlah akhirnya $z<1$ ialah yang terbesar di antara pilihan tanpa pasangan besar. Setiap pilihan dengan pasangan besar berjumlah paling sedikit $\ell+e_i>1$, dan yang terkecil ialah $\ell+\min\{e_i:e_i>1\}$. Cukup dibandingkan semua kandidat itu. $\square$

Jadi klaim "bahkan pada lintasan bersisi rangkap" pada versi pertama Teorema 2 gugur tanpa syarat naik tegas. Kesukarannya pada graf umum untuk $F$ ini tidak diketahui.

### Teorema 7 (dikotomi untuk indeks yang setangkup). Terbukti, menunggu telaah

Misalkan $R$ pencerminan $x\mapsto-x$ pada bilangan fuzzy, yaitu $R(a,b,c,d)=(-d,-c,-b,-a)$. Untuk $x\in C$ dan $T$ cukup besar, $T\mathbf 1+Rx\in C$. Dua sifat yang diminta:

- **(G) tak berubah oleh pergeseran:** $F(x)\le F(y)\iff F(x+t\mathbf 1)\le F(y+t\mathbf 1)$ untuk $t\ge0$.
- **(S) konsisten terhadap pencerminan:** $F(x)\le F(y)\iff F(T\mathbf 1+Rx)\ge F(T\mathbf 1+Ry)$ bila keduanya di $C$.

*Misalkan $F$ kontinu, naik tegas sepanjang $\mathbf 1$, dan memenuhi (G) serta (S).*

1. *$F$ kuasi-cekung jika dan hanya jika $F=\varphi\circ L$ dengan $L$ linear dan $\varphi$ naik tegas.*
2. *Akibatnya, bila $F$ juga semialjabar dengan koefisien aljabar, hanya ada dua kemungkinan: cara baku (Dijkstra, Kruskal) benar pada setiap graf, atau lintasan terpendek, pohon merentang, dan penugasan NP-hard. Kelas tengah pada Teorema 3 kosong.*

*Bukti.* Arah "jika" jelas. Misalkan $F$ kuasi-cekung.

*Langkah 1: $F$ juga kuasi-cembung.* Ambil $z$ pada ruas $xy$ dengan $F(x)\le F(y)$. Untuk $T$ besar, titik $T\mathbf 1+Rz$ berada pada ruas antara $T\mathbf 1+Rx$ dan $T\mathbf 1+Ry$. Menurut (S), yang nilainya terkecil di antara kedua ujung ialah $T\mathbf 1+Ry$. Kuasi-cekung memberi $F(T\mathbf 1+Rz)\ge F(T\mathbf 1+Ry)$, jadi $F(z)\le F(y)$ menurut (S).

*Langkah 2: himpunan aras berupa hiperbidang.* Ambil $x_0$ di interior $C$ dan $c=F(x_0)$. Himpunan $\{F<c\}$ dan $\{F>c\}$ konveks, saling lepas, dan tidak kosong. Jadi ada $L$ linear tak nol dengan $L\le L(x_0)$ pada yang pertama dan $L\ge L(x_0)$ pada yang kedua; tetapannya $L(x_0)$ karena $x_0\pm t\mathbf 1$ mendekati $x_0$ dari kedua himpunan. Pada interior $C$ kedua himpunan terbuka, jadi ketaksamaannya tegas di sana. Akibatnya $L(\mathbf 1)>0$. Titik interior dengan $F=c$ juga merupakan limit dari kedua sisi, jadi $L=L(x_0)$ di sana. Dengan demikian $\{F=c\}$ dan $\{L=L(x_0)\}$ berimpit pada interior $C$.

*Langkah 3: hiperbidangnya sejajar.* Normalkan $L(\mathbf 1)=1$. Titik $x_1$ yang dekat dengan $x_0$ bernilai sama dengan $x_0+t\mathbf 1$ untuk suatu $t$ kecil. Menurut (G), pergeseran memetakan himpunan aras ke himpunan aras, jadi normal di $x_1$ sama dengan normal di $x_0$. Normalnya konstan secara lokal, dan interior $C$ terhubung, jadi $L$ sama di mana-mana. Maka $F=\varphi\circ L$ di interior, dan di seluruh $C$ karena kontinu.

Butir 2 mengikuti butir 1, Teorema 1, dan Teorema 2. $\square$

**Makna.** Sifat (S) ialah syarat lazim bahwa peringkat bilangan fuzzy dan bayangannya harus berkebalikan. Teorema 7 mengatakan bahwa indeks tak linear yang adil terhadap sisi kiri dan kanan *selalu* membuat masalahnya NP-hard. Kelas tengah hanya dapat berisi indeks yang memihak salah satu sisi, misalnya indeks bersikap risiko.

### Akibat 8 (sentroid dan median luas). Terbukti, menunggu telaah

*Sentroid pada trapesium dan median luas (titik yang membagi dua luas di bawah kurva keanggotaan) pada segitiga maupun trapesium membuat ketiga masalah NP-hard.*

*Bukti.* Keduanya semialjabar, kontinu, dan memenuhi $F(x+t\mathbf 1)=F(x)+t$ serta $F(T\mathbf 1+Rx)=T-F(x)$, jadi (G) dan (S) berlaku. Bila $F=\varphi\circ L$ dengan $L(\mathbf 1)=1$, persamaan pertama memaksa $\varphi$ berupa pergeseran, jadi $F$ afin. Median segitiga $(0,b,1)$ untuk $b\ge\frac12$ ialah $\sqrt{b/2}$, dan sentroid trapesium $(0,0,u,1)$ ialah $\frac{u^2+u+1}{3(u+1)}$. Keduanya tidak afin. $\square$

Untuk sentroid, Proposisi 4 tetap lebih baik karena reduksinya eksplisit dan berbilangan bulat. Hasil untuk median luas pada segitiga baru.

### Proposisi 9 (harga linearisasi sentroid). Terbukti, menunggu telaah

*Misalkan $s\approx0.722956$ akar $24s^4-80s^3+100s^2-52s+9=0$ di $(\frac12,1)$, dan*
$$\alpha=\tfrac13,\quad\beta=\tfrac{1-2s+2s^2}3,\quad\gamma=\tfrac{1-s^2}3,\quad\delta=\tfrac{2s-s^2}3,\quad\rho^*=\frac1{2s-s^2}\approx1.083134.$$
*Dengan $L^*=\alpha a+\beta b+\gamma c+\delta d$ berlaku $L^*\le\bar x\le\rho^*L^*$ pada semua trapesium tak negatif. Jadi Dijkstra, Kruskal, dan metode penugasan berbobot $L^*$ memberi hampiran berasio $\rho^*$. Tidak ada indeks linear yang menjamin rasio lebih kecil, bahkan pada dua sisi rangkap. Tetapan $\rho^*$ adalah akar $441\rho^4-1976\rho^3+3200\rho^2-2240\rho+576=0$.*

*Bukti.* *Batas atas.* Jumlah koefisien $L^*$ ialah $1$, jadi $\bar x-L^*$ tak berubah oleh pergeseran dan $\rho^*L^*-\bar x$ tidak turun. Cukup $a=0$ dan $d=1$ (homogen; kasus $d=0$ jelas). Kalikan dengan $3(c+1-b)>0$ (kasus $b=c=1$ juga tercakup):
$$Q_1=(c^2+c+1-b^2)-3(c+1-b)(\beta b+\gamma c+\delta),\quad Q_2=3\rho^*(c+1-b)(\beta b+\gamma c+\delta)-(c^2+c+1-b^2).$$
Harus ditunjukkan $Q_1,Q_2\ge0$ pada $0\le b\le c\le1$. Koefisien $b^2$ pada $Q_1$ ialah $3\beta-1<0$, jadi $Q_1$ cekung terhadap $b$ dan cukup diperiksa pada $b=0$ dan $b=c$. Koefisien $c^2$ pada $Q_2$ ialah $3\rho^*\gamma-1<0$, jadi cukup diperiksa pada $c=b$ dan $c=1$.

- Tepi $b=c$: $\bar x=\frac{1+b}3$ dan $L^*$ linear. Di $b=0$, $L^*=\delta$ dan $\bar x=\frac13=\rho^*\delta$. Di $b=1$, $L^*=\frac23=\bar x$. Kedua ketaksamaan berlaku.
- Tepi $b=0$, dengan $w=1+c$: $3(\bar x-L^*)=s^2w+\frac1w-2s\ge0$, sama dengan nol di $w=\frac1s$.
- Tepi $c=1$, dengan $y=2-b$ dan $\kappa=\frac1{\rho^*}=2s-s^2$: $3(L^*-\kappa\bar x)=(\kappa-3\beta)y+\frac\kappa y-(4\kappa-2-3\beta)$. Menurut ketaksamaan rata-rata, ini tak negatif bila $2\sqrt{\kappa(\kappa-3\beta)}\ge4\kappa-2-3\beta$. Persamaan derajat empat untuk $s$ ialah tepat kasus sama dengannya, dan ruas kanannya $10s-6s^2-3>0$.

*Batas bawah.* Misalkan indeks linear $L'$ menjamin rasio $r$ pada dua sisi rangkap. Maka $L'>0$ di luar nol, dan setelah penskalaan $L'\le\bar x\le rL'$. Tulis $u=\frac1s-1$ dan $b$ untuk titik singgung pada tepi $c=1$. Berlaku identitas
$$\tfrac{(1-b)(1-u)}u(0,0,0,1)+(0,b,1,1)=\tfrac{1-b}u(0,0,u,1)+b\,(0,1,1,1).$$
Terapkan $\bar x\le rL'$ pada ruas kiri dan $L'\le\bar x$ pada ruas kanan. Hasilnya batas bawah untuk $r$ yang hanya bergantung pada nilai $\bar x$ di empat titik itu. Untuk $L^*$ keempat ketaksamaan berlaku sama dengan pada $r=\rho^*$, jadi batas itu tepat $\rho^*$. $\square$

Wakil $L_2$ pada Proposisi 5 berasio $1.1292$, jadi $L^*$ lebih baik. Karena $\bar x$ homogen dan monoton per komponen, versi bersela $1+\varepsilon$ juga tersedia lewat FPTAS; nilai Proposisi 9 ialah bahwa algoritma bakunya cukup diberi bobot lain.

## Telaah (2026-12-29 pukul 14.32 WIB)

- **Teorema 1.** Lolos. Penjelasan: bagian kedua (menjumlahkan nilai tegas) hanya untuk lintasan. Pada pohon merentang banyak sisinya tetap, jadi $F=\kappa L+\kappa_0$ juga benar.
- **Teorema 2.** Langkah 1 berlubang: bila $F$ hanya tidak turun, $\phi$ dapat bernilai $+\infty$ dan titik sentuhnya tidak ada. Proposisi 6 menunjukkan bahwa pernyataannya memang keliru. Dengan $F$ naik tegas, pilihan $c$ yang lebih kecil menutup lubang itu. Trikotomi sudah memakai syarat naik tegas, jadi tidak berubah. Langkah 2 dan 3 lolos.
- **Teorema 2, graf sederhana.** Untuk pohon merentang, sisi rangkap dapat diganti segitiga berbobot $\frac32w,-\frac12w,-\frac12w$ (ditambah bobot dasar). Ketiga pohonnya bernilai $+w,+w,-w$, jadi graf sederhana cukup.
- **Teorema 3.** Lolos. Butir 1 sejalan dengan abstrak Hassin dan Tamir (1989): memaksimumkan fungsi cembung atas dua bobot pada basis matroid.
- **Proposisi 4 dan 5.** Lolos; identitas dan syarat $M=6\max a_i$ dihitung ulang.
- **Pendahulu.** Pencarian ulang dengan istilah lain tidak menemukan dikotomi kuasi-cekung maupun Teorema 7. Yang paling dekat dengan Teorema 1 ialah [Cominetti dan Torrico, *Additive Consistency of Risk Measures and Its Application to Risk-Averse Routing in Networks*](https://arxiv.org/html/1312.4193). Mereka mencirikan ukuran risiko yang konsisten secara aditif (hanya entropik atau harapan) dan menghubungkannya dengan lintasan terpendek, tetapi tidak memberi hasil kesukaran. **Wajib dirujuk**, dan kebaruan Teorema 1 perlu dinyatakan lebih rendah.

Sumber lain yang dibuka pada sesi ini:

- [Hassin dan Tamir (1989)](https://iaorifors.com/paper/1100), hanya abstrak: tidak menyebut hasil kesukaran.
- [Goyal dan Ravi, *An FPTAS for Minimizing a Class of Low-Rank Quasi-Concave Functions over a Convex Set*](https://www.contrib.andrew.cmu.edu/~ravi/quasi-concave-orl13.pdf): FPTAS untuk kelas tengah pada pangkat tetap; tidak memuat dikotomi.
- [Laporan DTU 2009.16](https://backend.orbit.dtu.dk/ws/files/4050584/2009_16.pdf) tentang lintasan dengan biaya tak aditif: aturan dominasi, tanpa pembagian kelas.
- [Nguyen (2017)](https://core.ac.uk/download/195026246.pdf), dibuka ulang: sifat bayangan (S) dibuktikan untuk indeksnya dengan $\lambda$ ditukar $1-\lambda$. Jadi (S) berlaku pada $\lambda=\frac12$ saja, untuk bilangan yang nilainya boleh negatif.
- [*Regular Orders on Triangular Fuzzy Numbers*](https://arxiv.org/pdf/2504.21001): urutan total yang cocok dengan penjumlahan; tanpa optimasi.
- [Kou dan Xie, *A Natural Fuzzy Order on Fuzzy Numbers*](https://arxiv.org/pdf/2609.09811): urutan bernilai fuzzy; tanpa kompleksitas.

Gagal: *A Characterization of a General Class of Ranking Functions on Triangular Fuzzy Numbers* (Bohrium menampilkan halaman tantangan), artikel IJFS 10(4) (robots.txt), dan versi jurnal Mittal dan Schulz (dialihkan). Judul pertama **perlu dibaca** karena dapat bersinggungan dengan Teorema 1.

## Letak Beberapa Indeks

| Indeks | Segitiga | Trapesium |
| --- | --- | --- |
| rata-rata bertingkat, dan indeks linear lain | aman | aman |
| sentroid $\bar x$ | aman | NP-hard (Proposisi 4) |
| median luas | NP-hard (Akibat 8) | NP-hard (Akibat 8) |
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

Uji sesi 14.32 WIB, `lab/code/L-008/uji_dikotomi.py`:

- Proposisi 6: algoritma polinomial cocok dengan pencarian lengkap pada 20000 instance ($n\le8$).
- Proposisi 9: pada kisi $\frac1{400}$, $\bar x/L^*$ berada pada $[1,\,1.0831339]$. Program linear terpisah pada kisi $\frac1{60}$ memberi rasio terbaik $1.08313$. Batas bawah dari empat titik juga $1.0831339$.
- Akibat 8: median luas melanggar kuasi-cekung pada 376 dari 60000 ruas segitiga dan 125 ruas trapesium. Sifat (S) tidak pernah gagal.

## Penilaian Jujur

- Teorema 7 kini menjadi hasil utama. Pernyataannya bersih dan syaratnya lazim, tetapi buktinya pendek; nilainya bertumpu pada Teorema 2 dan pada makna bagi indeks yang dipakai orang.
- Bagian linear pada Teorema 1 mengikuti alat baku (praurutan tertutup yang tak berubah oleh pergeseran). Teorema 3 merangkai hasil terbit. Kebaruannya terletak pada Teorema 2, pembagian kelasnya, dan penempatan indeks yang lazim.
- Kasus kuadrat pada Teorema 2 sudah dikenal (sumber nomor 3). Yang ditambahkan: *setiap* indeks yang tidak kuasi-cekung, tanpa memilih fungsinya.
- Penelaah dapat bertanya apakah pembagian kelas ini sudah dikenal pada optimasi dwikriteria. Pencarian sesi ini tidak menemukannya, tetapi pencariannya baru sekali.

## Rencana

1. Telaah Proposisi 6, Teorema 7, Akibat 8, dan Proposisi 9 pada sesi lain.
2. Buka sumber asli paling sedikit enam indeks peringkat. Untuk setiap indeks, periksa (G), (S), dan kelinearan dengan bukti.
3. Beri reduksi bilangan bulat yang eksplisit untuk median luas pada segitiga, setara dengan Proposisi 4.
4. **Titik keputusan.** Bila (S) dapat dilemahkan tanpa memunculkan kelas tengah, nyatakan versi umumnya. Bila tidak, beri contoh indeks kuasi-cekung yang wajar sebagai batas ketajaman.
5. Tentukan harga linearisasi untuk median luas dengan cara Proposisi 9.
6. Ulangi contoh dari artikel lintasan fuzzy yang memakai indeks taklinear, dan laporkan apakah jawabannya berubah.
7. **Jalan mundur:** Proposisi 4, Teorema 7, dan Proposisi 9 membentuk artikel pendek tentang indeks sentroid.

## Risiko

- Indeks yang bergantung pada seluruh himpunan alternatif (misalnya himpunan maksimum dan minimum) berada di luar kerangka ini.
- Kelas tengah mungkin hanya berisi sedikit indeks terbit.
- Kesukaran memakai bobot biner; untuk bobot kecil pemrograman dinamis cukup.

## Langkah Berikutnya

1. Penguji: serang Teorema 7 langkah 2 dan 3 (kasus tepi $C$ dan aras yang terbatas), lalu Proposisi 9.
2. Cari artikel *A Characterization of a General Class of Ranking Functions on Triangular Fuzzy Numbers* pada situs lain.
3. Reduksi eksplisit untuk median luas pada segitiga.
