# L-008: Indeks Peringkat Fuzzy yang Menjaga Kemudahan Optimasi Kombinatorial

- **Asal:** gagasan baru, pertemuan optimasi pada graf dan pemeringkatan bilangan fuzzy.
- **Tahap:** Tampil (RS-0008). Teorema 1 sampai 3, Proposisi 4 sampai 6, Teorema 7, Akibat 8, Proposisi 9 sampai 14, dan Teorema 15 lolos telaah. Teorema 2 memerlukan syarat naik tegas, dan Teorema 1 serta 7 memerlukan $F\ge F(0)$ untuk Dijkstra. Inti linear Teorema 1 **sudah terbit**. Teorema 16 lolos telaah dengan satu perbaikan kecil (pilihan $\kappa\ge0$). Teorema 17 lolos telaah. Akibat 18 lolos telaah pada 2026-12-30 pukul 08.32 WIB dan masuk kartu pada kurasi pukul 17.32 WIB.
- **Sesi:** 2026-12-29 pukul 11.32 WIB (penyusun); 2026-12-29 pukul 14.32 WIB (penguji, lalu penyusun Proposisi 6 sampai 9); 2026-12-29 pukul 17.32 WIB (penguji Proposisi 6 sampai 9, penyusun Proposisi 10 sampai 13); 2026-12-29 pukul 20.32 WIB (penguji Proposisi 10 sampai 14, penyusun Teorema 15); 2026-12-29 pukul 23.32 WIB (penguji Teorema 15, penyusun Teorema 16); 2026-12-30 pukul 02.32 WIB (penguji Teorema 16, penyusun Teorema 17); 2026-12-30 pukul 05.32 WIB (kurasi, penguji Teorema 17, penyusun Akibat 18); 2026-12-30 pukul 08.32 WIB (penguji Akibat 18).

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

### Teorema 1 (indeks yang aman). Terbukti, lolos telaah; arah (2)$\Rightarrow$(3) sudah dikenal

*Misalkan $F(x+t\mathbf 1)$ naik tegas terhadap $t$ dan $F\ge F(0)$ pada $C$. Pernyataan berikut setara.*

1. *Dijkstra yang membandingkan label fuzzy dengan $F$ benar pada setiap graf berbobot di $C$ (demikian pula Kruskal).*
2. *$F(A)\le F(B)\Rightarrow F(A+D)\le F(B+D)$ untuk semua $A,B,D\in C$.*
3. *$F=\varphi\circ L$ dengan $L$ linear dan $\varphi$ naik tegas.*

*Mendefuzzifikasi setiap sisi lebih dahulu, lalu menjumlahkan nilai tegasnya, benar pada setiap graf jika dan hanya jika $F=\kappa L$ dengan $\kappa>0$.* (Untuk Dijkstra, $L\ge0$ pada $C$ dianggap berlaku.)

*Bukti.* (3)$\Rightarrow$(1) jelas, karena masalahnya setara dengan bobot tegas $L(w_e)$, dan $F\ge F(0)$ memberi $L\ge0$.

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

### Proposisi 6 (syarat naik tegas pada Teorema 2 diperlukan). Terbukti, lolos telaah

*Ambil $F(a,b,c,d)=h(d-a)$ dengan $h(z)=\max\{1-z,\,z-2,\,0\}$. Indeks ini semialjabar, kontinu, tidak turun sepanjang $\mathbf 1$ (bahkan tetap), dan tidak kuasi-cekung. Namun, pada lintasan yang setiap sisinya dirangkap dua, masalahnya dapat diselesaikan dalam waktu polinomial.*

*Bukti.* $h(0)=h(3)=1$ dan $h(\frac32)=0$, jadi $F$ tidak kuasi-cekung. Pasangan ke-$i$ memberi pilihan $x_i\le y_i$ dengan $x_i,y_i\ge0$. Tulis $e_i=y_i-x_i$ dan $\ell=\sum x_i$. Bila $\ell\ge1$, pilihan terkecil optimum. Bila $\ell<1$, naikkan pasangan dengan $e_i\le1$ satu per satu. Setiap langkah paling besar $1$, jadi jumlahnya tidak dapat melompati $[1,2]$. Bila tidak pernah masuk ke sana, jumlah akhirnya $z<1$ ialah yang terbesar di antara pilihan tanpa pasangan besar. Setiap pilihan dengan pasangan besar berjumlah paling sedikit $\ell+e_i>1$, dan yang terkecil ialah $\ell+\min\{e_i:e_i>1\}$. Cukup dibandingkan semua kandidat itu. $\square$

Jadi klaim "bahkan pada lintasan bersisi rangkap" pada versi pertama Teorema 2 gugur tanpa syarat naik tegas. Kesukarannya pada graf umum untuk $F$ ini tidak diketahui.

### Teorema 7 (dikotomi untuk indeks yang setangkup). Terbukti, lolos telaah dengan satu syarat tambahan

Misalkan $R$ pencerminan $x\mapsto-x$ pada bilangan fuzzy, yaitu $R(a,b,c,d)=(-d,-c,-b,-a)$. Untuk $x\in C$ dan $T$ cukup besar, $T\mathbf 1+Rx\in C$. Dua sifat yang diminta:

- **(G) tak berubah oleh pergeseran:** $F(x)\le F(y)\iff F(x+t\mathbf 1)\le F(y+t\mathbf 1)$ untuk $t\ge0$.
- **(S) konsisten terhadap pencerminan:** $F(x)\le F(y)\iff F(T\mathbf 1+Rx)\ge F(T\mathbf 1+Ry)$ bila keduanya di $C$.

*Misalkan $F$ kontinu, naik tegas sepanjang $\mathbf 1$, dan memenuhi (G) serta (S).*

1. *$F$ kuasi-cekung jika dan hanya jika $F=\varphi\circ L$ dengan $L$ linear dan $\varphi$ naik tegas.*
2. *Akibatnya, bila $F$ juga semialjabar dengan koefisien aljabar dan $F\ge F(0)$ pada $C$, hanya ada dua kemungkinan: cara baku (Dijkstra, Kruskal) benar pada setiap graf, atau lintasan terpendek, pohon merentang, dan penugasan NP-hard. Kelas tengah pada Teorema 3 kosong.*

*Bukti.* Arah "jika" jelas. Misalkan $F$ kuasi-cekung.

*Langkah 1: $F$ juga kuasi-cembung.* Ambil $z$ pada ruas $xy$ dengan $F(x)\le F(y)$. Untuk $T$ besar, titik $T\mathbf 1+Rz$ berada pada ruas antara $T\mathbf 1+Rx$ dan $T\mathbf 1+Ry$. Menurut (S), yang nilainya terkecil di antara kedua ujung ialah $T\mathbf 1+Ry$. Kuasi-cekung memberi $F(T\mathbf 1+Rz)\ge F(T\mathbf 1+Ry)$, jadi $F(z)\le F(y)$ menurut (S).

*Langkah 2: himpunan aras berupa hiperbidang.* Ambil $x_0$ di interior $C$ dan $c=F(x_0)$. Himpunan $\{F<c\}$ dan $\{F>c\}$ konveks, saling lepas, dan tidak kosong. Jadi ada $L$ linear tak nol dengan $L\le L(x_0)$ pada yang pertama dan $L\ge L(x_0)$ pada yang kedua; tetapannya $L(x_0)$ karena $x_0\pm t\mathbf 1$ mendekati $x_0$ dari kedua himpunan. Pada interior $C$ kedua himpunan terbuka, jadi ketaksamaannya tegas di sana. Akibatnya $L(\mathbf 1)>0$. Titik interior dengan $F=c$ juga merupakan limit dari kedua sisi, jadi $L=L(x_0)$ di sana. Dengan demikian $\{F=c\}$ dan $\{L=L(x_0)\}$ berimpit pada interior $C$.

*Langkah 3: hiperbidangnya sejajar.* Normalkan $L(\mathbf 1)=1$. Titik $x_1$ yang dekat dengan $x_0$ bernilai sama dengan $x_0+t\mathbf 1$ untuk suatu $t$ kecil. Menurut (G), pergeseran memetakan himpunan aras ke himpunan aras, jadi normal di $x_1$ sama dengan normal di $x_0$. Normalnya konstan secara lokal, dan interior $C$ terhubung, jadi $L$ sama di mana-mana. Maka $F=\varphi\circ L$ di interior, dan di seluruh $C$ karena kontinu.

Butir 2 mengikuti butir 1, Teorema 1, dan Teorema 2. $\square$

**Makna.** Sifat (S) ialah syarat lazim bahwa peringkat bilangan fuzzy dan bayangannya harus berkebalikan. Teorema 7 mengatakan bahwa indeks tak linear yang adil terhadap sisi kiri dan kanan *selalu* membuat masalahnya NP-hard. Kelas tengah hanya dapat berisi indeks yang memihak salah satu sisi, misalnya indeks bersikap risiko.

### Akibat 8 (sentroid dan median luas). Terbukti, lolos telaah

*Sentroid pada trapesium dan median luas (titik yang membagi dua luas di bawah kurva keanggotaan) pada segitiga maupun trapesium membuat ketiga masalah NP-hard.*

*Bukti.* Keduanya semialjabar, kontinu, dan memenuhi $F(x+t\mathbf 1)=F(x)+t$ serta $F(T\mathbf 1+Rx)=T-F(x)$, jadi (G) dan (S) berlaku. Bila $F=\varphi\circ L$ dengan $L(\mathbf 1)=1$, persamaan pertama memaksa $\varphi$ berupa pergeseran, jadi $F$ afin. Median segitiga $(0,b,1)$ untuk $b\ge\frac12$ ialah $\sqrt{b/2}$, dan sentroid trapesium $(0,0,u,1)$ ialah $\frac{u^2+u+1}{3(u+1)}$. Keduanya tidak afin. $\square$

Untuk sentroid, Proposisi 4 tetap lebih baik karena reduksinya eksplisit dan berbilangan bulat. Hasil untuk median luas pada segitiga baru.

### Proposisi 9 (harga linearisasi sentroid). Terbukti, lolos telaah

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

### Proposisi 10 (reduksi bulat untuk median luas pada segitiga). Terbukti, lolos telaah

*Misalkan $m(a,b,c)$ median luas bilangan segitiga, $p=(1,2,10)$, dan $v=(9,-8,0)$. Untuk $|\tau|\le\frac k{17}$ berlaku*
$$m(kp+\tau v)=10k-6\sqrt{k^2-\tau^2}.$$
*Jadi lintasan terpendek, pohon merentang, dan penugasan dengan indeks $m$ NP-hard untuk segitiga bulat positif.*

*Bukti.* Untuk $b\le\frac{a+c}2$ berlaku $m=c-\sqrt{\frac{(c-b)(c-a)}2}$. Pada $kp+\tau v$ nilainya $c=10k$, $c-b=8(k+\tau)$, dan $c-a=9(k-\tau)$. Syarat $a\le b$ setara dengan $17\tau\le k$, dan $b\le\frac{a+c}2$ juga berlaku pada rentang itu. Sisi rangkap ke-$i$ berbobot $Mp\pm a_iv$ dengan $M=17\max a_i$; keduanya segitiga bulat positif. Jumlahnya $kp+\tau v$ dengan $k=nM$ dan $\tau=\sum\pm a_i$. Nilai $\le4k$ tercapai tepat bila $\tau=0$. $\square$

### Proposisi 11 (harga linearisasi median pada segitiga). Terbukti, lolos telaah

*Tulis $h=1-\frac1{\sqrt2}$, $q=\frac1{8h}=\frac{2+\sqrt2}8$, dan*
$$\kappa=\frac{4\bigl(1+\sqrt{4\sqrt2-\frac{11}2}\bigr)}{10-3\sqrt2}\approx0.969922,\qquad\beta=q\kappa,\quad\gamma=h\kappa,\quad\alpha=1-\beta-\gamma.$$
*Indeks $L=\alpha a+\beta b+\gamma c\approx0.30198a+0.41394b+0.28408c$ memenuhi $L\le m\le\frac1\kappa L$ pada semua segitiga tak negatif. Rasio $\frac1\kappa\approx1.031010$ terbaik di antara semua indeks linear, bahkan pada dua sisi rangkap.*

*Bukti.* Jumlah koefisien $L$ ialah $1$, jadi seperti pada Proposisi 9 cukup $a=0$, $c=1$. Di sana $m=1-\sqrt{\frac{1-b}2}$ (cembung) untuk $b\le\frac12$ dan $m=\sqrt{\frac b2}$ (cekung) untuk $b\ge\frac12$.

*Batas atas $m\le qb+h$.* Karena $4qh=\frac12$, garis $qb+h$ menyinggung $\sqrt{b/2}$, yaitu di $b_r=12-8\sqrt2\approx0.6863$. Pada bagian cembung cukup diperiksa ujungnya: sama di $b=0$, dan berlaku di $b=\frac12$ menurut bagian cekung.

*Batas bawah $\beta b+\gamma\le m$.* Dengan $u=\sqrt{1-b}$, garis itu menyinggung bagian cembung bila $4\beta(1-\beta-\gamma)=\frac12$, yaitu $(h+q)\kappa^2-\kappa+h=0$. Nilai $\kappa$ di atas ialah akar besarnya, dan titik singgungnya $b_l=1-\frac1{8\beta^2}\approx0.2705$. Pada bagian cekung cukup ujungnya: $b=\frac12$ menurut bagian cembung, dan di $b=1$ berlaku $\beta+\gamma\approx0.698<\frac1{\sqrt2}$.

*Tidak dapat diperbaiki.* Dengan $\theta=b_l/b_r$ berlaku $(0,b_l,1)=(1-\theta)(0,0,1)+\theta(0,b_r,1)$. Indeks linear $L'$ dengan $L'\le m\le rL'$ memenuhi $r\ge\frac{(1-\theta)m(0,0,1)+\theta m(0,b_r,1)}{m(0,b_l,1)}$. Untuk $L$ ketiga ketaksamaan berlaku sama dengan, jadi nilai batas itu $\frac1\kappa$. $\square$

Pada trapesium, program linear pada kisi $\frac1{80}$ memberi $1.09307$. Karena kisi hanya memuat sebagian bilangan, angka itu batas bawah; nilai tepatnya belum ditentukan.

### Proposisi 12 (indeks yang ikut bergeser). Terbukti, lolos telaah

*Misalkan $F$ kontinu dan $F(x+t\mathbf 1)=F(x)+t$. Maka $F$ kuasi-cekung jika dan hanya jika $F$ cekung. Akibatnya, setiap indeks semialjabar seperti itu (berkoefisien aljabar) yang cembung tetapi tidak afin membuat ketiga masalah NP-hard.*

*Bukti.* Misalkan $F$ kuasi-cekung, $s=F(x)-F(y)\ge0$, dan $z=\lambda x+(1-\lambda)y$. Titik $y+s\mathbf 1$ bernilai $F(x)$, jadi $F(z)+(1-\lambda)s=F(\lambda x+(1-\lambda)(y+s\mathbf 1))\ge F(x)$. Inilah kecekungan. Bila $F$ cembung dan juga kuasi-cekung, maka $F$ afin. Sisanya Teorema 2. $\square$

**Contoh dan titik keputusan pada rencana.** Misalkan $\mu$ rata-rata dan $\sigma$ simpangan baku nilai potongan-$\alpha$ (tingkat dan sisi dipilih seragam). Nilai itu linear terhadap parameter, jadi $\sigma$ norma suatu bentuk linear dan cembung. Untuk $k>0$ yang kecil:

- $\mu+k\sigma$ (menghukum ketidakpastian) selalu NP-hard;
- $\mu-k\sigma$ (menyukai ketidakpastian) cekung, tidak linear, dan masuk kelas tengah.

Jadi syarat (S) pada Teorema 7 tidak dapat dibuang begitu saja: $\mu-k\sigma$ memenuhi (G) dan naik tegas, tetapi tidak memenuhi dikotominya.

### Proposisi 13 (indeks Chu dan Tsao versi asli). Terbukti, lolos telaah

Versi asli memakai $\bar y$ dari fungsi invers, bukan titik berat luas: $\bar y=\frac{a+2b+2c+d}{3(a+b+c+d)}$. Untuk segitiga $P=\bar x\bar y=\frac{(a+b+c)(a+4b+c)}{9(a+2b+c)}$, sama dengan yang dikutip monografi pada sumber nomor 11.

1. *Pada segitiga, $P$ cekung, naik per komponen, dan bukan fungsi dari satu indeks linear. Jadi $P$ berada di kelas tengah: membandingkan label dengan $P$ dapat salah, tetapi matroid polinomial dan lintasan $n^{O(\log n)}$.*
2. *Pada trapesium, $P$ membuat ketiga masalah NP-hard.*

*Bukti.* Butir 1: tulis $u=a+c$. Maka $9P=u+3b-\frac{2b^2}{u+2b}$. Suku terakhir (tanpa tanda) cembung karena berbentuk kuadrat dibagi linear positif, jadi $P$ cekung. Turunannya terhadap $u$ ialah $1+\frac{2b^2}{(u+2b)^2}>0$, dan terhadap $b$ ialah $3-\frac{4b(u+b)}{(u+2b)^2}\ge2$ karena $4b(u+b)\le(u+2b)^2$. Perbandingan kedua turunan berubah, jadi himpunan arasnya bukan garis sejajar. $P$ hanya bergantung pada $(u,b)$, jadi $d=2$ pada Teorema 3.

Butir 2: tulis $e=a+d$ dan $w=b+c$. Turunan $3P$ sepanjang $\mathbf 1$ bertanda sama dengan $(e+2w)(e+w)+2\bar x(e-w)$. Karena $\bar x\le d\le e$, nilainya positif di luar nol. Saksi eksak: untuk $x=(4,5,5,7)$, $y=(2,5,6,8)$, dan $z=\frac23x+\frac13y$ berlaku $P(z)<\min\{P(x),P(y)\}$. Pakai Teorema 2. $\square$

Ini contoh pertama indeks terbit yang masuk kelas tengah. Untuk jarak Cheng dengan $\bar y$ yang sama, nilainya dapat **turun** bila bilangan kecil digeser ke kanan (uji di bawah). Indeks itu di luar kerangka ini, dan sifat itu sendiri sudah merugikan.

### Proposisi 14 (indeks homogen). Terbukti, lolos telaah

*Misalkan $F$ kontinu, $F(\lambda x)=\lambda F(x)$ untuk $\lambda\ge0$, dan $F>0$ di luar nol. Bila $F$ kuasi-cekung, maka $F$ cekung. Akibatnya, bila $F$ juga semialjabar dengan koefisien aljabar, naik tegas sepanjang $\mathbf 1$, cembung, dan tidak linear, ketiga masalah NP-hard.*

*Bukti.* Untuk $x,y\ne0$ tulis $p=F(x)$ dan $q=F(y)$. Titik $\frac xp$ dan $\frac yq$ bernilai $1$, dan $\frac{x+y}{p+q}$ kombinasi konveks keduanya. Kuasi-cekung memberi $F(x+y)\ge p+q$, jadi $F$ cekung. Bila $F$ juga cembung, $F$ linear. Sisanya Teorema 2. $\square$

**Dua indeks terbit pada segitiga** (keduanya dari sumber nomor 18):

1. *Jarak Tran dan Duckstein ke nol:* $D=\frac16\sqrt{4a^2+12b^2+4c^2+4ac+6ab+6bc}$. Bentuk kuadratnya definit positif, jadi $D$ norma: cembung dan tidak linear. Naik per komponen dibuktikan pada sumbernya.
2. *Sentroid diperumum dengan bobot $f(x)=x$:* $G_1=\lambda T(c,b)+(1-\lambda)T(a,b)$ dengan $T(a,b)=\frac{a^2+2ab+3b^2}{2(a+2b)}$. Dengan $S=a+2b$ berlaku $T=\frac{3b^2}{2S}-b+\frac S2$, jadi $T$ cembung dan tidak linear. Naik per komponen ialah Proposisi 4.1 pada sumbernya.

Jadi keduanya membuat lintasan terpendek, pohon merentang, dan penugasan NP-hard, bahkan untuk bilangan segitiga.

### Teorema 15 (harga linearisasi semua indeks yang setangkup). Terbukti, lolos telaah; batas trapesium dirapatkan oleh Teorema 16

**Kelas indeks.** $C_d=\{0\le x_1\le\dots\le x_d\}$, dengan $d=3$ segitiga dan $d=4$ trapesium. Indeks $F$ *wajar* bila naik per komponen, $F(\lambda x)=\lambda F(x)$ untuk $\lambda\ge0$, dan $F(x+t\mathbf 1)=F(x)+t$. Tulis $\bar R x=T\mathbf 1+Rx$. Untuk indeks wajar, syarat (S) setara dengan $F(T\mathbf 1+Rx)=T-F(x)$: setiap $x$ senilai dengan bilangan tegas $F(x)\mathbf 1$, dan (S) memindahkan kesamaan itu ke bayangannya. Sentroid dan median luas memenuhi semuanya.

**Harga.** $\pi(F)$ ialah $r$ terkecil sehingga ada $L$ linear dengan $L\le F\le rL$ pada $C_d$. Algoritma baku berbobot $L$ memberi solusi berasio paling besar $r$, karena $F(S)\le rL(S)\le rL(S^*)\le rF(S^*)$. Bila $F>0$ di luar nol, tidak ada bobot linear yang menjamin rasio lebih kecil dari $\pi(F)$, bahkan pada dua sisi rangkap.

*Tulis $f=F(0,\dots,0,1)$.*

1. *Bila $F$ kontinu, homogen, dan positif di luar nol, maka $\pi(F)=\sup\dfrac{\sum_iF(x_i)}{\sum_jF(y_j)}$ atas semua keluarga berhingga dengan $\sum_ix_i=\sum_jy_j\ne0$.*
2. *(Segitiga.) Untuk setiap indeks wajar yang memenuhi (S), wakil $\hat L=a+(1-f)b+fc$ memenuhi $\frac12\hat L\le F\le\hat L$. Jadi $\pi(F)\le2$, dan tetapan $2$ tidak dapat diperkecil.*
3. *(Trapesium.) Untuk setiap indeks wajar yang memenuhi (S), wakil $\hat L=(1-f)c+fd$ memenuhi $F\le\hat L\le(3-2f)F$. Jadi $\pi(F)\le3$. Harga terburuknya paling sedikit $2$.*
4. *(Lima parameter atau lebih.) Tidak ada batas: untuk setiap $d\ge5$ dan setiap $K$ ada indeks wajar yang semialjabar dan memenuhi (S) dengan $\pi(F)>K$.*
5. *(Tanpa (S).) Pada segitiga pun tidak ada batas.*

*Bukti butir 1.* Bila $L\le F\le rL$, maka $\sum F(x_i)\le rL(\sum x_i)=rL(\sum y_j)\le r\sum F(y_j)$. Sebaliknya, misalkan supremumnya $r<\infty$. Tulis $p(x)=\inf\{\sum F(y_j):\sum y_j=x\}$ dan $q(x)=\sup\{\sum F(x_i):\sum x_i=x\}$. Fungsi $p$ sublinear, $q$ superlinear, dan $q\le rp$ pada kerucut $C$ yang berinterior. Teorema pemisahan memberi $L$ linear dengan $\frac qr\le L\le p$. Maka $L\le p\le F\le q\le rL$. $\square$

*Bukti butir 2.* *Atas.* $(a,b,c)\le(b,b,c)=b\mathbf 1+(c-b)(0,0,1)$, jadi $F\le b+f(c-b)\le\hat L$. *Bawah.* Kedua ruas dari $\hat L\le2F$ dibandingkan setelah $a$ dikurangkan: $\hat L$ berkurang $2a$ dan $2F$ juga berkurang $2a$. Jadi cukup $a=0$. Karena $x\ge c(0,0,1)$ dan $x\ge b(0,1,1)$, berlaku $F\ge fc$ dan $F\ge bF(0,1,1)=(1-f)b$. Jumlahkan keduanya.

*Tidak dapat diperkecil.* Untuk $0<f<\frac12$ ambil $F=\mathrm{median}\{b,\ (1-f)a+fc,\ fa+(1-f)c\}$. Indeks ini wajar, memenuhi (S), dan positif di luar nol. Nilainya $f$ di $(0,0,1)$, $1-f$ di $(0,1,1)$, dan $f$ di $(0,f,1)$. Karena $(0,f,1)=(1-f)(0,0,1)+f(0,1,1)$, butir 1 memberi $\pi(F)\ge\frac{2f(1-f)}f=2(1-f)$. $\square$

*Bukti butir 3.* *Atas.* $x\le c\mathbf 1+(d-c)(0,0,0,1)$. *Bawah.* Menurut (S), $F(0,0,1,1)=\frac12$, jadi $F\ge\frac c2$; juga $F\ge fd$. Maka $\hat L\le2(1-f)F+F$. *Batas bawah harga.* Ganti $b$ dengan $\frac{b+c}2$ dan $c$ dengan $d$ pada contoh butir 2, lalu batasi pada $b=c$. $\square$

*Bukti butir 4.* Untuk $0<g<\frac12$ ambil $f=g^2$ dan
$$H(x)=\min\{(1-f)x_{d-1}+fx_d,\ (1-g)x_{d-2}+gx_d\},\qquad F(x)=\tfrac12\bigl(H(x)-H(Rx)\bigr).$$
$H$ wajar, dan rata-ratanya dengan bayangannya wajar serta memenuhi (S). Suku $-H(Rx)$ hanya memuat $x_1,x_2,x_3$, jadi nol pada titik-titik berikut bila $d\ge5$. Titik $e=(0,\dots,0,1)$ bernilai $\frac f2$, $e'=(0,\dots,0,1,1)$ bernilai $\frac g2$, dan $z=(0,\dots,0,g,1)$ bernilai $\frac12\min\{(1-f)g+f,\,g\}=\frac g2$. Karena $z=(1-g)e+ge'$,
$$\pi(F)\ge\frac g{(1-g)g^2+g^2}\ge\frac1{2g}.\qquad\square$$

*Bukti butir 5.* Ambil $F=\min\{(1-f)b+fc,\ (1-g)a+gc\}$ dengan $f=g^2$ dan titik $(0,0,1)$, $(0,1,1)$, $(0,g,1)$. Hitungannya sama. $\square$

**Makna.** Bersama Teorema 7: indeks wajar yang setangkup, semialjabar, dan tidak linear selalu membuat masalahnya NP-hard. Namun, pada segitiga algoritma baku tetap memberi hampiran berfaktor $2$, dan yang perlu diketahui dari $F$ hanya satu angka, yaitu $f=F(0,0,1)$. Pada trapesium faktornya $3$. Jaminan seragam itu hilang mulai lima parameter, misalnya pada bilangan fuzzy yang linear sepotong-sepotong. Proposisi 9 dan 11 adalah nilai $\pi$ untuk sentroid ($1.0831$ pada trapesium) dan median luas ($1.0310$ pada segitiga).

**Batasan.** Versi berasio $1+\varepsilon$ sudah tersedia lewat FPTAS (sumber nomor 1 dan 2) bila $F$ diketahui penuh. Nilai Teorema 15 ialah jaminan yang seragam untuk semua indeks dan algoritma yang tidak berubah. Teorema pemisahan pada butir 1 baku; yang diklaim ialah tetapannya.

**Yang gagal.** Dugaan pertama ialah harga terburuk $\frac{d+1}2$. Dugaan itu gugur. Rancangannya melewatkan kendala antara $x$ dan bayangannya: $F(x)$ selalu berada di antara titik tengah potongan yang terkecil dan terbesar, $\min_i\frac{x_i+x_{d+1-i}}2\le F(x)\le\max_i\frac{x_i+x_{d+1-i}}2$ (dari $x\le m\mathbf 1+Rx$ diperoleh $F(x)\le m-F(x)$). Untuk $d\ge5$ nilainya bahkan tak terbatas.

**Terbuka saat itu.** Harga terburuk yang tepat untuk trapesium; pencarian LP menemukan $2.1676$. Dijawab oleh Teorema 16.

### Teorema 16 (harga terburuk yang tepat pada trapesium). Terbukti, lolos telaah

*Atas semua indeks wajar pada trapesium yang memenuhi (S), $\sup\pi(F)=r$ dengan $r=5-2\sqrt2\approx2.1716$.*

*Wakilnya: tulis $g(c)=F(0,0,c,1)$ dan $\delta(\kappa)=\max_{0\le p\le1}(g(p)-\kappa p)$. Untuk suatu $\kappa\le1$ yang bergantung pada $g$, indeks $\ell_\kappa=(1-\delta-\kappa)b+\kappa c+\delta d$ memenuhi $F\le\ell_\kappa\le rF$.*

*Bukti batas bawah.* Ambil $\kappa=\frac1{\sqrt2}$, $f$ kecil, dan $F=\mathrm{median}\{m,u,u^*\}$ dengan
$$m=\tfrac{b+c}2,\quad u=\max\{(1-f)a+fd,\ (1-\kappa)a+\kappa c\},\quad u^*=\min\{(1-f)d+fa,\ (1-\kappa)d+\kappa b\}.$$
$F$ wajar dan memenuhi (S), karena $u^*$ bayangan $u$ dan $m$ bayangan dirinya. Dengan $c_0=\sqrt2-1$ berlaku $F(0,0,0,1)=f$, $F(0,0,c_0,1)=1-\kappa$, $F(0,1,1,1)=1-f$, dan $F(0,(2-\sqrt2)f,\sqrt2f,1)=f$. Titik terakhir ialah kombinasi ketiga titik pertama dengan bobot $1-(4-\sqrt2)f$, $2f$, dan $(2-\sqrt2)f$. Teorema 15 butir 1 memberi
$$\pi(F)\ge1-(4-\sqrt2)f+2(1-\kappa)+(2-\sqrt2)(1-f)\longrightarrow5-2\sqrt2\qquad(f\to0).$$

*Bukti batas atas.* Tulis $f=g(0)$. Yang dipakai hanya:

- (i) $g$ tidak turun, $g(c)/c$ tidak naik, dan $g(1)=\frac12$ menurut (S). Jadi $g(c)\ge\frac c2$.
- (ii) $g(c)\le c+f$, dari $(0,0,c,1)\le c\mathbf 1+(1-c)(0,0,0,1)$.
- (iii) $F(0,b,c,1)\ge\max\{g(c),\ \tfrac12\min(1,b+c)\}$, dari $(0,b,c,1)\ge\min(1,b+c)\cdot(0,\beta,1-\beta,1)$ dengan $\beta=\frac b{b+c}$; titik terakhir itu bayangan dirinya sendiri.

*Langkah 1: $F\le\ell_\kappa$ untuk setiap $\kappa$.* Untuk $a=0$, $(0,b,c,d)\le b\mathbf 1+(d-b)(0,0,c',1)$ dengan $c'=\frac{c-b}{d-b}$. Jadi $F\le b+\delta(d-b)+\kappa(c-b)=\ell_\kappa$. Jumlah koefisien $\ell_\kappa$ ialah $1$, jadi kasus $a>0$ mengikuti dengan pergeseran. Dengan alasan yang sama, $\ell_\kappa\le rF$ cukup dibuktikan untuk $a=0$ dan $d=1$.

*Langkah 2: cukup $b+c\le1$.* Bila berlaku di sana, titik $(0,0,1,1)$ memberi $\delta+\kappa\le\frac r2$. Untuk $b+c>1$ berlaku $F\ge\frac12$ dan $\ell_\kappa\le(\delta+\kappa)(1-b)+b\le\frac r2(1-b)+b\le\frac r2$.

*Langkah 3: syarat yang linear dalam $\kappa$.* Karena $\delta\ge0$, $\ell_\kappa\le\delta+\kappa(c-b)+b$. Jadi cukup dicari satu $\kappa$ sehingga
$$g(p)+b+\kappa(c-b-p)\le rF(0,b,c,1)\qquad\text{untuk semua }p\in[0,1],\ b\le c,\ b+c\le1.\tag{$*$}$$
Bila $c-b=p$, maka $F\ge g(c)\ge g(p)$ dan $F\ge\frac{b+c}2\ge b$, jadi ($*$) benar karena $r\ge2$. Bila $c-b<p$, ($*$) meminta $\kappa\ge\kappa_2$. Bila $c-b>p$, ($*$) meminta $\kappa\le\kappa_1$. Harus ditunjukkan setiap $\kappa_2\le1$ dan setiap $\kappa_2\le$ setiap $\kappa_1$; lalu $\kappa=\max\{0,\sup\kappa_2\}$ memenuhi semuanya. Setiap $\kappa_1\ge0$ karena $F\ge g(p)$ dan $F\ge b$, jadi nilai $0$ tidak melanggar batas atas. Titik $(0,0,0,1)$ dengan $p=1$ menunjukkan bahwa $\kappa_2$ ada. Syarat $\kappa\ge0$ dipakai pada Langkah 2.

*Langkah 4: batas untuk $\kappa_2$.* Ambil $\kappa_2$ dari titik $(b,c)$ dan titik sentuh $p=u$. Bagi semua besaran ($b,c,p,f,g,F$) dengan $g(u)$, sehingga $g(u)=1$. Maka $u\le2$, $f\ge1-u$, dan dengan $\varphi=F$ berlaku $\varphi\ge\max\{f,\min(1,\frac cu),\frac{b+c}2\}$ serta $\kappa_2=\frac{1+b-r\varphi}{u-c+b}$. Bila $\varphi\ge1$, maka $b\le\varphi$ memberi $\kappa_2\le0$. Misalkan $\varphi<1$, jadi $c\le u\varphi$. Menambah $b$ menaikkan pembilang dan penyebut sama besar, jadi menggerakkan pecahan ke arah $1$. Bila nilainya di $b$ terbesar paling besar $1$, nilai itu batas atas.

- *$u\le1$.* Ambil $b=c\le u\varphi$: $\kappa_2\le k(\varphi)=\frac{1-(r-u)\varphi}u$. Fungsi $(1+\varphi)k(\varphi)$ turun dan $\varphi\ge1-u$, jadi
$$(1+f)\kappa_2,\ (2-u)\kappa_2\ \le\ (2-u)\bigl(r+1-u-\tfrac{r-1}u\bigr)\le r-1.$$
  Ketaksamaan terakhir setara dengan $(r+1-u)u(2-u)\le2(r-1)$; maksimum ruas kiri pada $[0,1]$ sekitar $2.2767$, sedangkan ruas kanan $2.3431$. Akibatnya $\kappa_2\le k\le k(1-u)\le1$.
- *$u\ge1$.* Di sini $\kappa_2\le\min\{\frac1u,\frac1{1+f}\}$. Bila $c\le\varphi$, ambil $b=c=\varphi$: nilainya $\frac{1-(r-1)\varphi}u$, dan $(1+\varphi)(1-(r-1)\varphi)\le1$. Bila $\varphi<c\le u\varphi$, ambil $b=2\varphi-c$: nilainya $\frac{1-(r-2)\varphi-c}{u-2c+2\varphi}$, monoton terhadap $c$, jadi cukup ujung $c=\varphi$ (sudah) dan $c=u\varphi$. Di ujung kedua, batas $\frac1u$ setara dengan $u^2+(r-4)u+2\ge0$, yang berdiskriminan negatif. Batas $\frac1{1+\varphi}$ setara dengan $w(1-\varphi+\varphi^2)+(r-1)\varphi(1+\varphi)-\varphi\ge0$ dengan $w=u-1\ge0$, dan ini benar.

*Langkah 5: $\kappa_2\le\kappa_1$.* Tulis $K=\kappa_2$; boleh dianggap $0\le K\le1$. (Bila $K<0$, ruas kiri ($*$) lebih kecil daripada pada $K=0$, karena $c-b-p>0$.) Ambil titik lain $(b,c)$ dengan titik sentuh $p=v$ dan $c-b>v$. Tulis $E=g(v)$ dan $\varphi=F(0,b,c,1)$, dengan skala yang sama. Karena $c>v$, $\varphi\ge E$. Harus ditunjukkan
$$r\varphi-E-b-K(c-b-v)\ge0.$$
Ruas kiri tidak naik terhadap $b$, jadi ambil $b$ terbesar.

- *$c\le\varphi$:* $b=c$ memberi $r\varphi-E-c+Kv\ge(r-1)\varphi-E\ge0$.
- *$c>\varphi$:* $b=2\varphi-c$ memberi syarat $(r-2+2K)\varphi+(1-2K)c-E+Kv\ge0$. Bila $K\le\frac12$, pakai $c\ge\varphi$: ruas kirinya paling sedikit $(r-1)\varphi-E\ge0$. Selanjutnya $K>\frac12$, jadi $c$ diambil sebesar mungkin.
  - *$\varphi\ge1$ dan $E\le1$.* Dengan $c\le2\varphi$ dan $v\ge E-f$ (dari (ii)), ruas kirinya paling sedikit $r-2K-(1-K)E-Kf\ge r-1-K(1+f)\ge0$ menurut Langkah 4.
  - *$\varphi\ge1$ dan $E>1$.* Maka $v>u$ dan $v\ge uE$ (dari (i)). Ruas kirinya paling sedikit $E\,(r-1-K(2-u))\ge0$ menurut Langkah 4; untuk $u\ge1$ pakai $K(2-u)\le\frac{2-u}u\le1$.
  - *$\varphi<1$.* Maka $c\le u\varphi$, jadi $u>1$ dan $K\le\frac1u$. Dengan $E\le\varphi$, cukup $r-3+u\ge2K(u-1)$, dan ini mengikuti dari
$$u^2-(5-r)u+2\ge0,$$
    yang berlaku untuk semua $u$ tepat bila $5-r\le2\sqrt2$. $\square$

**Letak kasus ketat.** Kesamaan terjadi hanya pada $u=\sqrt2$ dan $K=\frac1{\sqrt2}$, yaitu contoh pada batas bawah. Itulah asal tetapan $5-2\sqrt2$.

**Harga informasi.** Bila yang diketahui hanya $f$, Teorema 15 memberi faktor $3-2f$. Teorema 16 memerlukan fungsi satu peubah $g(c)=F(0,0,c,1)$. Faktor terbaik bila hanya $f$ yang diketahui dijawab oleh Teorema 17.

**Yang gagal.** Pencarian pada kisi dengan $f$ tetap berhenti di maksimum setempat paling besar $1.99$. Bentuk contohnya baru terlihat setelah skala $c\sim f$ dan $c\gg f$ dipisahkan.

### Teorema 17 (cukup satu angka pada trapesium). Terbukti, lolos telaah

Misalkan hanya $f=F(0,0,0,1)\in(0,\frac12]$ yang diketahui. Bobot linear $L$ harus dipilih dari $f$ saja. Tulis
$$\rho^*(f)=\inf_L\ \sup_F\ \Bigl(\sup\tfrac FL\Bigr)\Bigl(\sup\tfrac LF\Bigr),$$
dengan $F$ menjelajahi semua indeks wajar yang memenuhi (S) dan bernilai $f$ di $(0,0,0,1)$. Inilah jaminan terbaik algoritma baku berbobot $L$, dan sudah tercapai pada dua sisi rangkap. Tulis pula
$$q=\frac{\sqrt{17-16f+16f^2}-1-4f}4,\qquad\rho(f)=1+2q=\frac{1-4f+\sqrt{17-16f+16f^2}}2,\qquad\ell=(1-f-q)b+qc+fd.$$

1. *Ada $f_0\approx0.08827$ sehingga $\rho^*(f)=\rho(f)$ untuk $0<f\le f_0$, dan $\ell$ mencapainya.*
2. *$\sup_f\rho^*(f)=\frac{1+\sqrt{17}}2\approx2.5616$. Wakil $\ell$ menjamin faktor itu bila $f\le f_1=\frac{5-\sqrt{17}}4\approx0.2192$, dan wakil $\hat L=(1-f)c+fd$ dari Teorema 15 menjaminnya bila $f\ge f_1$.*

Angka $q$ dipilih agar $\rho(f)\,(q+2f)=2-f$. $(\dagger)$

*Bukti batas bawah ($f\le f_0$).* Dua indeks berikut wajar dan memenuhi (S):
$$F_1=\mathrm{median}\{\tfrac{b+c}2,\ \min\{(1-f)b+fd,\tfrac{a+d}2\},\ \max\{(1-f)c+fa,\tfrac{a+d}2\}\},$$
$$F_2=\mathrm{median}\{\tfrac{a+d}2,\ \max\{c,(1-f)a+fd\},\ \min\{b,(1-f)d+fa\}\}.$$
Tulis $c^*=\frac{1-2f}{2(1-f)}$. Maka $F_1(0,0,0,1)=F_1(0,0,2f,1)=f$ dan $F_1(0,c^*,c^*,1)=\frac12$, sedangkan $F_2(0,0,0,1)=F_2(0,f,f,1)=f$ dan $F_2(0,0,\frac12,1)=\frac12$. Misalkan $L$ berkoefisien $\beta,\gamma,\delta$ pada $b,c,d$. Skalakan $\delta=f$ dan tulis $\sigma=\beta+\gamma$. Untuk satu $F$, jaminannya paling sedikit $\frac{F(x)}{L(x)}\cdot\frac{L(y)}{F(y)}$. Jadi faktornya paling sedikit
$$1+2\gamma,\qquad\frac{1+\sigma}{\gamma+2f},\qquad\frac{1+2\gamma}{2f+2\sigma c^*}.$$
Bila $\gamma\ge q$, bilangan pertama cukup. Bila $\gamma<q$ dan $\sigma\ge1-f$, bilangan kedua cukup menurut ($\dagger$). Selanjutnya $\eta=q-\gamma>0$ dan $\varepsilon=1-f-\sigma>0$. Bila bilangan kedua dan ketiga sama-sama di bawah $\rho=\rho(f)$, maka $\varepsilon>\rho\eta$ dan $\eta>c^*\rho\varepsilon$, jadi $c^*\rho^2<1$. Itu mustahil, karena $c^*\rho^2>1.36$ untuk $f\le f_1$. $\square$

*Bukti batas atas ($f\le f_1$).* Tulis $\theta=1-f-q$, $G=g(p)$, dan $\varphi=F(0,b,c,1)$. Pada rentang ini $q\ge\theta\ge0$, $q\ge\frac12-f$, dan $\rho\ge2-f$. Jumlah koefisien $\ell$ ialah $1$, jadi cukup $a=0$, $d=1$. Seperti Langkah 1 pada Teorema 16, $\sup\frac F\ell=\sup_p\frac{g(p)}{f+qp}$. Harus ditunjukkan
$$G\,\ell(0,b,c,1)\le\rho\,(f+qp)\,\varphi.\tag{$**$}$$
Menurut ($\dagger$), $\rho(f+qp)=\rho f(1-2p)+(2-f)p$. Diketahui $G\le\min\{\frac12,f+(1-f)p\}$ dan $\varphi\ge\max\{f,g(c)\}$.

*Kasus A: $b+c\le1$.* Di sini $\varphi\ge\frac{b+c}2$.

- *$c\ge p$.* Maka $\varphi\ge G$ dan $\ell\le f+2q\varphi$. Jadi $\frac{G\ell}\varphi\le f+2qG$, dan ini paling besar $(1+2q)(f+qp)$ karena $G\le f+(1-f)p$ dan $1+2q\ge2(1-f)$.
- *$\varphi<c<p$.* Dari $\varphi\ge\frac{cG}p$ diperoleh $G<p$ dan $\frac{cG}\varphi\le p$. Dari $b\le2\varphi-c$ diperoleh $\frac{G\ell}\varphi\le(1+2\theta)G+(q-\theta)p$. Bila $p\le\frac12$, pakai $G\le p$: nilainya paling besar $(2-f)p$. Bila $p\ge\frac12$, pakai $G\le\frac12$: pada $p=\frac12$ ($**$) berlaku, dan kemiringannya memenuhi $q-\theta\le\rho q$.
- *$c<p$, $c\le\varphi$, dan $G\le p$ atau $p\ge\frac12$.* Dari $b\le c$ diperoleh $\ell\le f+(1-f)\varphi\le(2-f)\varphi$. Cukup pakai $G\le\min\{p,\frac12\}$.
- *$c<p<\frac12$, $c\le\varphi$, dan $G=p+h$ dengan $h>0$.* Tulis $e=\varphi-c$. Dari $(0,0,p,1)\le t\mathbf 1+\lambda(0,b,c,1)$ dengan $\lambda=\frac{1-p}{1-c}$ dan $t=\frac{p-c}{1-c}$ diperoleh $h\le\frac{(1-p)e}{1-c}\le e$. Juga $h\le f(1-p)$. Karena $\ell\le f+(1-f)(\varphi-e)$, berlaku $\frac\ell\varphi\le\max\{1-f,\ 2-f-\frac{(1-f)e}f\}$. Untuk nilai pertama, $(1-f)(f+(1-f)p)\le\rho f(1-2p)+(2-f)p$ karena linear terhadap $p$ dan benar di $p=0$ serta $p=\frac12$. Untuk nilai kedua, ganti $e$ dengan $h$. Cukup ditunjukkan
$$(1-p)\Bigl(2-f-\tfrac{(1-f)p}f\Bigr)\le\rho(1-2p).$$
  Selisih kanan dikurangi kiri cekung terhadap $p$. Di $p=0$ nilainya $\rho-2+f\ge0$. Di $p=\frac12$ syaratnya $2f^2-5f+1\ge0$, yaitu $f\le f_1$.

*Kasus B: $b+c>1$.* Di sini $\varphi\ge\max\{\frac12,(1-f)b\}$ dan $\ell\le f+q+\theta b$. Yang terburuk ialah $b=\frac1{2(1-f)}$. Juga $\frac G{f+qp}\le\frac1{2f+2qc^*}$. Jadi hasil kalinya paling besar
$$\omega(f)=\frac{2(f+q)+\frac\theta{1-f}}{2f+2qc^*}.$$
Nilai $f_0$ ialah akar $\omega(f)=\rho(f)$, dan $\omega\le\rho$ pada $(0,f_0]$. Pada $(0,f_1]$ berlaku $\omega<2.31<\frac{1+\sqrt{17}}2$. Jadi $\ell$ menjamin $\max\{\rho(f),\omega(f)\}\le\frac{1+\sqrt{17}}2$.

*Butir 2.* $\rho(f)$ turun dan limitnya di $f\to0$ ialah $\frac{1+\sqrt{17}}2$. Untuk $f\ge f_1$, Teorema 15 memberi $3-2f\le3-2f_1$, dan $3-2f_1$ tepat sama dengan $\frac{1+\sqrt{17}}2$. $\square$

**Ketaksamaan satu peubah.** Semuanya terbukti eksak. Dari ($\dagger$) diperoleh $2q^2+(1+4f)q+3f-2=0$, jadi $f=\frac{2-q-2q^2}{4q+3}$ rasional dan turun terhadap $q$. Setiap syarat menjadi tanda polinomial berkoefisien rasional pada selang $q\in[0.47488,0.78078]$ yang memuat $(0,f_1]$, dan barisan Sturm menunjukkan tidak ada akar di sana (`telaah_17_eksak.py`). Pembilang $\omega-\rho$ ialah $-16q^5-24q^4-8q^3-4q^2+11q+3$, dengan tepat satu akar $q\approx0.652700$. Akar itu memberi $f_0\approx0.0882697$.

**Makna.** Pada trapesium ada tiga tingkat pengetahuan. Bila fungsi $g$ diketahui, faktornya $5-2\sqrt2\approx2.1716$. Bila hanya $f$ yang diketahui, faktornya $\frac{1+\sqrt{17}}2\approx2.5616$. Bila $f$ pun tidak diketahui, tidak ada jaminan, karena $f$ dapat sekecil apa pun. Pada segitiga, $f$ saja sudah memberi faktor $2$.

**Terbuka.** Rumus $\rho^*(f)$ untuk $f>f_0$. Perhitungan LP memberi nilai yang lebih kecil daripada jaminan $\ell$, misalnya $1.916$ pada $f=0.25$.

### Akibat 18 (rata-rata berbobot terurut dengan banyak skenario tetap). Terbukti, lolos telaah

Untuk $x\in\mathbb R_{\ge0}^K$ tulis $x_{(1)}\ge\dots\ge x_{(K)}$ dan $\mathrm{OWA}_w(x)=\sum_iw_ix_{(i)}$, dengan $w\ge0$ rasional, $\sum w_i=1$, dan $K$ tetap. Setiap sisi memiliki $K$ biaya skenario.

1. *Bila $w_1\le\dots\le w_K$, meminimumkan $\mathrm{OWA}_w$ selesai dengan $K!$ masalah biasa berbobot tak negatif. Jadi masalahnya polinomial setiap kali versi biasanya polinomial.*
2. *Bila $w_i>w_{i+1}$ untuk suatu $i$, lintasan terpendek, pohon merentang, dan penugasan NP-hard, bahkan untuk biaya bulat.*

*Bukti.* Butir 1: menurut ketaksamaan penataan ulang, $\mathrm{OWA}_w(x)=\min_\pi\sum_jw_jx_{\pi(j)}$. Tukarkan kedua minimum.

Butir 2: ambil $p_j=K-j+1$ untuk $j\ne i+1$ dan $p_{i+1}=p_i$, serta $v$ dengan $v_i=1$, $v_{i+1}=-1$, dan nol di tempat lain. Selama $|\tau|\le k$, komponen $i$ dan $i+1$ dari $kp+\tau v$ tetap menempati urutan $i$ dan $i+1$, karena jaraknya ke komponen lain paling sedikit $k$. Jadi
$$\mathrm{OWA}_w(kp+\tau v)=k\,\mathrm{OWA}_w(p)+(w_i-w_{i+1})|\tau|.$$
Pasangan sisi ke-$j$ berbobot $Mp\pm a_jv$ dengan $M=\max a_j$; semuanya tak negatif karena $p\ge1$. Dengan $k=nM$, nilai $k\,\mathrm{OWA}_w(p)$ tercapai tepat bila Partition berjawaban ya. Untuk pohon merentang dan penugasan, pakai graf pada Teorema 2. $\square$

**Kedudukan.** Butir 2 kasus khusus Teorema 2, tetapi buktinya langsung dan bilangannya bulat. Pada sumber nomor 33, $K=2$ sudah dipetakan (batasnya $w_1=\frac12$), dan untuk $K\ge3$ yang dibuktikan sukar ialah Hurwicz serta kuantil ke-$k$ dengan $k<K$. Semuanya cocok dengan Akibat 18. Klasifikasi untuk semua bobot tidak ditemukan pada sumber nomor 27, 33, 34, dan 35. Butir 1 sangat sederhana dan mungkin sudah dikenal.

## Telaah (2026-12-29 pukul 14.32 WIB)

- **Teorema 1.** Lolos. Penjelasan: bagian kedua (menjumlahkan nilai tegas) hanya untuk lintasan. Pada pohon merentang banyak sisinya tetap, jadi $F=\kappa L+\kappa_0$ juga benar.
- **Teorema 2.** Langkah 1 berlubang: bila $F$ hanya tidak turun, $\phi$ dapat bernilai $+\infty$ dan titik sentuhnya tidak ada. Proposisi 6 menunjukkan bahwa pernyataannya memang keliru. Dengan $F$ naik tegas, pilihan $c$ yang lebih kecil menutup lubang itu. Trikotomi sudah memakai syarat naik tegas, jadi tidak berubah. Langkah 2 dan 3 lolos.
- **Teorema 2, graf sederhana.** Untuk pohon merentang, sisi rangkap dapat diganti segitiga berbobot $\frac32w,-\frac12w,-\frac12w$ (ditambah bobot dasar). Ketiga pohonnya bernilai $+w,+w,-w$, jadi graf sederhana cukup.
- **Teorema 3.** Lolos. Butir 1 sejalan dengan abstrak Hassin dan Tamir (1989): memaksimumkan fungsi cembung atas dua bobot pada basis matroid.
- **Proposisi 4 dan 5.** Lolos; identitas dan syarat $M=6\max a_i$ dihitung ulang.
- **Pendahulu.** Pencarian ulang dengan istilah lain tidak menemukan dikotomi kuasi-cekung maupun Teorema 7. Yang paling dekat dengan Teorema 1 ialah [Cominetti dan Torrico, *Additive Consistency of Risk Measures and Its Application to Risk-Averse Routing in Networks*](https://arxiv.org/html/1312.4193). Mereka mencirikan ukuran risiko yang konsisten secara aditif (hanya entropik atau harapan) dan menghubungkannya dengan lintasan terpendek, tetapi tidak memberi hasil kesukaran. **Wajib dirujuk**, dan kebaruan Teorema 1 perlu dinyatakan lebih rendah.

Sumber lain yang dibuka pada sesi ini:

- [Hassin dan Tamir (1989)](https://iaorifors.com/paper/1100), hanya abstrak: tidak menyebut hasil kesukaran (dikoreksi pada bagian Naskah dari Pemilik).
- [Goyal dan Ravi, *An FPTAS for Minimizing a Class of Low-Rank Quasi-Concave Functions over a Convex Set*](https://www.contrib.andrew.cmu.edu/~ravi/quasi-concave-orl13.pdf): FPTAS untuk kelas tengah pada pangkat tetap; tidak memuat dikotomi.
- [Laporan DTU 2009.16](https://backend.orbit.dtu.dk/ws/files/4050584/2009_16.pdf) tentang lintasan dengan biaya tak aditif: aturan dominasi, tanpa pembagian kelas.
- [Nguyen (2017)](https://core.ac.uk/download/195026246.pdf), dibuka ulang: sifat bayangan (S) dibuktikan untuk indeksnya dengan $\lambda$ ditukar $1-\lambda$. Jadi (S) berlaku pada $\lambda=\frac12$ saja, untuk bilangan yang nilainya boleh negatif.
- [*Regular Orders on Triangular Fuzzy Numbers*](https://arxiv.org/pdf/2504.21001): urutan total yang cocok dengan penjumlahan; tanpa optimasi.
- [Kou dan Xie, *A Natural Fuzzy Order on Fuzzy Numbers*](https://arxiv.org/pdf/2609.09811): urutan bernilai fuzzy; tanpa kompleksitas.

Gagal: *A Characterization of a General Class of Ranking Functions on Triangular Fuzzy Numbers* (Bohrium menampilkan halaman tantangan), artikel IJFS 10(4) (robots.txt), dan versi jurnal Mittal dan Schulz (dialihkan). Judul pertama **perlu dibaca** karena dapat bersinggungan dengan Teorema 1.

## Telaah (2026-12-29 pukul 17.32 WIB)

- **Teorema 1 dan Teorema 7 butir 2, satu syarat hilang.** Arah (3)$\Rightarrow$(1) untuk Dijkstra memerlukan $L\ge0$ pada $C$. Tanpa itu bobot dapat negatif. Contohnya $F=3b-a-c$ pada segitiga: naik tegas sepanjang $\mathbf 1$, memenuhi (G) dan (S), tetapi $F(0,0,1)=-1$. Perbaikannya syarat $F\ge F(0)$ pada $C$, yang wajar untuk biaya. Tanpa syarat itu Kruskal dan metode penugasan tetap benar, sedangkan lintasan sederhana terpendek NP-hard (beri semua sisi bobot yang sama dengan $L<0$, lalu masalahnya menjadi lintasan terpanjang).
- **Proposisi 6.** Lolos.
- **Teorema 7.** Lolos dengan syarat di atas. Langkah 2 dan 3 dirunut ulang. Kasus tepi aman: bila $L(x)$ ujung rentang $L$, nilai $\varphi$ di sana ialah limitnya dan tetap naik tegas.
- **Akibat 8.** Lolos; kedua indeks kontinu juga di bilangan tegas karena nilainya di $[a,d]$.
- **Proposisi 9.** Lolos. Persamaan derajat empat, ketiga tepi, dan identitas empat titik dihitung ulang dengan tangan. Koefisien $L^*$ irasional, jadi dalam praktik dipakai hampiran rasional dengan rasio $\rho^*+\varepsilon$.
- **Pendahulu penting ditemukan.** Bab 4 monografi Ban, Coroianu, dan Grzegorzewski (sumber nomor 11) sudah membuktikan bahwa indeks yang nilainya di pendukung bilangan dan cocok dengan penjumlahan bersifat aditif (Teorema 4.2), dan bahwa indeks yang memenuhi semua aksiomanya linear (Teorema 4.4), dengan bentuk tepat untuk segitiga dan trapesium (Teorema 4.9 dan 4.11). Jadi arah (2)$\Rightarrow$(3) pada Teorema 1 **bukan hasil baru**. Yang tersisa pada Teorema 1 hanyalah hubungannya dengan kebenaran algoritma. Bagian monografi yang terbaca tidak membahas optimasi atau kompleksitas. Teorema 2, 7, dan 9 tidak tersentuh.
- **Pemakaian nyata.** Keempat artikel lintasan atau pohon merentang fuzzy yang rumus indeksnya terbaca (sumber nomor 8, 12, 13, dan 14) memakai indeks linear, jadi algoritmanya sah. Artikel yang memakai indeks taklinear pada lintasan atau pohon merentang belum ditemukan. Ini **melemahkan alasan penerapan** dan harus dinyatakan jujur. Fuzzy simpleks dengan indeks sentroid ada (sumber nomor 15), tetapi di sana yang dibandingkan ialah biaya tereduksi.

Sumber yang dibuka pada sesi ini:

11. [Ban, Coroianu, dan Grzegorzewski, *Fuzzy Numbers: Approximations, Ranking and Applications*](https://ipipan.waw.pl/pliki/wydawnictwo/Monografie_cz_9_Grzegorzewski_www.pdf) (terbaca karakter 0 sampai 100000 dan 230000 sampai 330000). **Wajib dirujuk.**
12. [Hunwisai (2022), Dijkstra dengan bilangan trapesium](https://ph02.tci-thaijo.org/index.php/rmutk/article/download/246441/167389): indeks Yager $\frac{a+b+c+d}4$, linear. Memuat data jaringan 15 titik.
13. [Algoritma genetika untuk lintasan fuzzy (2020)](https://link.springer.com/doi/10.1007/s40747-020-00195-8): rata-rata bertingkat, linear. Halaman ini gagal dibuka pada sesi pertama.
14. [Kumar dan Kaur, *A New Method for Solving Fuzzy Shortest Path Problems*](https://koreascience.kr/article/JAKO201222653565369.pdf): indeks linear, tanpa bukti keoptimalan.
15. [*Solving Fuzzy Linear Programming by Using Revised Tsao's Method*](https://www.academia.edu/78541997/Solving_Fuzzy_Linear_Programming_by_Using_Revised_Tsaos_Method): $S=\bar x\bar y$ dengan fungsi invers, lalu versi perbaikan Wang dan Lee yang mendahulukan $\bar x$.
16. [*Analytical Formulations for the Level Based Weighted Average Value*](https://arxiv.org/pdf/1810.05110): keluarga WABL, semuanya linear. Median luas (*bisector of area*) disebut sebagai cara baku tanpa rumus.
17. [Artikel tentang peringkat berisiko tetap dan berubah](https://core.ac.uk/download/197762053.pdf): versi risiko tetap linear, versi risiko berubah tidak.

Hanya metadata: [Facchinetti dan Ghiselli Ricci (2004)](https://portal.mardi4nfdi.de/wiki/Item:Q1885706) serta [Ban dan Coroianu (IPMU)](https://portal.mardi4nfdi.de/wiki/Item:Q5230067). Dibuka tanpa hasil berguna: [Barkhordari Ahmadi (2014)](https://sanad.iau.ir/ar/Journal/DownloadFile/1098484), [Verma (2022)](https://link.springer.com/content/pdf/10.1007/s12351-022-00693-2.pdf), [IntechOpen 86066](https://www.intechopen.com/chapters/86066), dan salinan lain Nguyen (2017). Gagal: artikel AAAI 10398, naskah asli Chu dan Tsao (2002), *Computational and Applied Mathematics* 45:150, ResearchGate, dan perbandingan metode di sapub.org (dialihkan).

## Naskah dari Pemilik (2026-12-29 malam)

18. Facchinetti dan Ghiselli Ricci (2004), *Fuzzy Sets and Systems* 146, 297-312, doi 10.1016/j.fss.2003.10.023. Aksiomanya: nilai berada di pendukung, naik per komponen, dan dua syarat tentang pengaruh sebaran. Aditivitas, kuasi-cekung, pencerminan, optimasi, dan kompleksitas tidak dibahas. **Tidak mendahului** Teorema 2, 7, atau 9. Sumber ini memberi dua contoh pada Proposisi 14.
19. Chu dan Tsao (2002), doi 10.1016/S0898-1221(01)00277-2. Rumus $S=\bar x\bar y$ dengan $\bar y$ dari fungsi invers **sama** dengan yang dipakai pada Proposisi 13.
20. Cheng (1998), doi 10.1016/S0165-0114(96)00272-2. Rumus $R=\sqrt{\bar x^2+\bar y^2}$ **sama** dengan yang diuji. Sifat turun untuk bilangan kecil **sudah dicatat** pada sumber nomor 18: pada segitiga setangkup dengan nilai tengah di bawah $\frac14$, indeksnya turun bila $c$ naik.
21. Henig, *European Journal of Operational Research* 25, 281-291, doi 10.1016/0377-2217(86)90092-5 (kepala halamannya tertulis 1985, hak ciptanya 1986). Pengantarnya menyatakan tanpa bukti bahwa bila fungsi utilitasnya bukan transformasi monoton dari fungsi linear, tidak ada algoritma umum yang efisien, kecuali mungkin pada beberapa kasus. **Ini pendahulu informal Teorema 7 dan wajib dirujuk.** Isinya metode untuk kasus kuasi-cekung dan kuasi-cembung; bukti kesukaran tidak ditemukan.
22. Hassin dan Tamir (1989), doi 10.1287/moor.14.2.362 (dibaca dari pindaian). Memaksimumkan polinomial cembung atas $k$ parameter tetap pada matroid ialah polinomial, dan lintasan pada kasus cekung berwaktu subeksponensial; ini memuat inti Teorema 3 untuk dua parameter. Bagian 4.4 membuktikan bahwa **meminimumkan** fungsi cembung kuadrat pada matroid seragam NP-hard lewat Partition. Catatan lama yang hanya membaca abstraknya ("tidak menyebut hasil kesukaran") dikoreksi. Jadi teknik reduksinya bukan baru; yang baru ialah berlakunya untuk setiap indeks yang tidak kuasi-cekung.

**Penjelasan tentang (S).** Chu dan Tsao menunjukkan lewat contoh bahwa indeksnya konsisten terhadap bayangan $-A$. Syarat (S) pada Teorema 7 memakai bayangan yang digeser, $T\mathbf 1+Rx$. Indeks Chu dan Tsao tidak ikut bergeser, jadi tidak memenuhi (G). Tidak ada pertentangan dengan Proposisi 13, tetapi naskah harus menyebut perbedaan ini.

**Dampak.** Alasan kebaruan bertumpu pada Teorema 2 dalam bentuk umum, Teorema 7, dan harga linearisasi. Contoh indeks terbit kini lebih kuat, tetapi artikel yang memakainya pada masalah kombinatorial tetap belum ditemukan. Uji `uji_homogen.py`: pada 40000 ruas per indeks, $D$ melanggar kuasi-cekung 397 kali dan $G_1$ 440 kali; pelanggaran kuasi-cembung tidak ada.

## Telaah (2026-12-29 pukul 20.32 WIB)

- **Proposisi 10.** Lolos. Rumusnya cocok dengan median yang dihitung langsung dari definisi luas. Syarat $b\le\frac{a+c}2$ berlaku karena $|\tau|\le\frac k{17}<\frac{7k}{25}$.
- **Proposisi 11.** Lolos. Kedua diskriminan, titik singgung, dan ujung-ujungnya dihitung ulang. Penjelasan: $\alpha\approx0.302>0$, jadi bobotnya tak negatif dan Dijkstra sah.
- **Proposisi 12.** Lolos. Penjelasan: $\mu-k\sigma$ masuk Teorema 3 butir 2 karena gradien $\sigma$ terbatas, jadi untuk $k$ kecil indeksnya tetap naik per komponen.
- **Proposisi 13.** Lolos. Identitas, turunan sepanjang $\mathbf 1$, dan saksi eksaknya dihitung ulang. Untuk $e<w$ tandanya positif karena $(e+2w)(e+w)-2e(w-e)=3e^2+ew+2w^2>0$. Nilai $P(z)=\frac{57998}{22113}\approx2.6228$, sedangkan $P(x)\approx2.6243$ dan $P(y)\approx2.6364$.
- **Proposisi 14.** Lolos. Minor utama bentuk kuadrat $D$ ialah $4$, $39$, $108$, dan Hessian $T$ semidefinit positif. Turunan $T$ sepanjang $\mathbf 1$ ialah $\frac12+3\rho-\frac92\rho^2>0$ dengan $\rho=\frac b{a+2b}\in[0,\frac12]$.
- **Syarat $F\ge F(0)$.** Lolos; hanya dipakai pada arah (3)$\Rightarrow$(1) untuk Dijkstra. Bagian NP-hard pada Teorema 7 tidak memerlukannya.
- **Monografi Ban dkk.** Bab 4 kini terbaca seluruhnya. Aksioma A6 di sana memuat pencerminan, dan indeks linear yang memenuhinya sudah dicirikan (Teorema 4.8 sampai 4.11). Kuasi-cekung, optimasi, kompleksitas, dan batas terhadap indeks linear tidak dibahas. Jadi syarat (S) wajib dirujuk ke sana, sedangkan Teorema 2, 7, 9, dan 15 tidak didahului.
- **Pencarian ulang** dengan istilah lain (rasio terburuk terhadap indeks linear, ukuran risiko koheren, fungsi agregasi berskala selang) tidak menemukan pendahulu Teorema 15. Pencariannya baru sekali.
- **Pemakaian nyata.** Sumber nomor 23 membandingkan jumlah fuzzy pada masalah lintasan memakai jarak taklinear $D_{2,1/2}$ ke minimum per komponen. Acuannya bergantung pada pasangan yang dibandingkan, jadi cara itu **di luar kerangka** L-008. Ini menunjukkan bahwa pembandingan taklinear memang dipakai pada lintasan. Artikel yang memakai indeks *tetap* dan taklinear pada jumlah fuzzy tetap belum ditemukan. Sumber nomor 24 memakai peringkat taklinear pada penugasan, tetapi menjumlahkan nilai tegasnya.

Sumber yang dibuka pada sesi ini:

23. [Artikel optimasi lintasan multitujuan fuzzy dengan ripple-spreading algorithm (2022)](https://link.springer.com/article/10.1007/s40747-022-00825-3). Rumus jaraknya tidak terbaca pada halaman, tetapi rumus baku $D_{2,1/2}$ menghasilkan kembali contoh angkanya ($0.82$ dan $1.35$).
24. [Masalah penugasan selang dwitujuan dengan peringkat *in-centre*, F1000Research 15:1683](https://f1000research.com/articles/15-1683) (terbaca karakter 0 sampai 100000).
25. [Pohon merentang dengan bobot trapesium *neutrosophic*](https://zenodo.org/records/1410277/files/MinimumSpanningTreeInTrapezoidal.pdf): skor linear.
26. [Tinjauan *Meaningful Aggregation Functions*](https://orbilu.uni.lu/bitstream/10993/9455/2/MeaningfulAggregationFunctions.pdf): fungsi berskala selang dan swadual; tanpa batas terhadap fungsi linear.

Dibuka ulang: monografi Ban dkk. (karakter 200000 sampai 300000 dan 330000 sampai akhir). Gagal: [zenodo 1087179](https://zenodo.org/records/1087179/files/16413.pdf) (isinya tidak terbaca).

## Telaah (2026-12-29 pukul 23.32 WIB)

- **Teorema 15, awal.** Lolos. Kesetaraan (S) dengan $F(T\mathbf 1+Rx)=T-F(x)$ memakai $0\le F(x)\le x_d\le T$. Klaim "tidak ada bobot linear yang lebih baik" juga aman bila $L$ tidak positif pada suatu titik: penskalaan titik itu membuat rasionya tak terbatas.
- **Butir 1.** Lolos. Perinciannya: $P(z)=\inf\{p(x)-\frac1rq(y):x-y=z\}$ sublinear dan berhingga pada $\mathbb R^d$ karena $P(0)\ge0$ dan $C$ berinterior. Hahn dan Banach memberi $L\le P$, yang memuat kedua ketaksamaan.
- **Butir 2.** Lolos. $f\le\frac12$ mengikuti dari (S). Contoh median positif di luar nol karena kedua suku bukan $b$ paling sedikit $fc$.
- **Butir 3.** Lolos, dan kini dirapatkan menjadi $5-2\sqrt2$.
- **Butir 4.** Lolos. Rasio tepat contohnya $\frac1{g(2-g)}$. Untuk $d=5$, $x_{d-2}=x_3$ memang nol pada ketiga titik.
- **Butir 5.** Lolos.
- **Kalimat pada Makna.** "Semialjabar" harus dibaca "semialjabar dengan koefisien aljabar", sesuai Teorema 2.
- **Pencarian ulang** (lima istilah lain, termasuk OWA dan hampiran linear untuk fungsi sublinear) tidak menemukan pendahulu Teorema 15 atau 16. Yang terdekat ialah sumber nomor 27: rasio untuk satu vektor bobot OWA yang tidak naik, bukan tetapan tajam untuk seluruh kelas indeks.
- **Pemakaian nyata.** Satu pencarian lagi untuk indeks sentroid pada lintasan fuzzy hanya menghasilkan artikel yang sudah diperiksa atau skor linear yang serupa. Keberatan ini tetap terbuka.

Sumber yang dibuka pada sesi ini:

27. [*Approximating Multiobjective Combinatorial Optimization Problems with the OWA Criterion*](https://arxiv.org/pdf/1804.03594): merata-ratakan biaya lalu menyelesaikan masalah yang lebih kecil; rasionya bergantung pada bobot.
28. [Artikel arXiv 2602.13506](https://arxiv.org/pdf/2602.13506) tentang fungsi monoton berkelengkungan lemah: memuat pembatasan oleh fungsi linear, tetapi tidak membahas kehomogenan, pergeseran, atau rasio terbaik.

## Telaah (2026-12-30 pukul 02.32 WIB)

- **Teorema 16, batas bawah.** Lolos. Keempat nilai $F$, bobot kombinasinya, dan limitnya dihitung ulang dengan tangan.
- **Teorema 16, Langkah 2 dan 3.** Lolos setelah satu perbaikan. Langkah 2 memakai $c\le1$, dan itu memerlukan $\kappa\ge0$. Namun $\sup\kappa_2$ dapat negatif: untuk rata-rata aritmetika nilainya $\frac12-\frac r4\approx-0.043$. Pilihan $\kappa=\max\{0,\sup\kappa_2\}$ menutup lubang itu, karena setiap $\kappa_1\ge0$. Pernyataan teoremanya tidak berubah.
- **Teorema 16, Langkah 4.** Lolos. Pecahan $\frac{N+t}{D+t}$ naik terhadap $t$ selama nilainya kurang dari $1$, dan penyebutnya positif karena $c\le u\varphi<u$. Ketaksamaan $k(1-u)\le1$ setara dengan $(1-u)(u-(r-1))\le0$, yang benar karena $u\le1\le r-1$.
- **Teorema 16, Langkah 5.** Lolos. Setiap kasus dirunut ulang, termasuk $\varphi<1$ yang memberi $u^2-(5-r)u+2\ge0$.
- **Pencarian ulang** dengan istilah lain (fungsional swadual, harga linearisasi, ukuran risiko koheren) tidak menemukan pendahulu Teorema 15 sampai 17. Yang terdekat ialah sumber nomor 29.
- **Pemakaian nyata.** Satu artikel terbit yang memakai indeks tetap dan taklinear pada jumlah fuzzy dalam masalah lintasan **sudah ditemukan**. Indeksnya memenuhi syarat Proposisi 14. Identitas dan akibatnya dilaporkan lebih dahulu kepada pemilik, sesuai AGENTS.md bagian 3, dan belum ditulis di sini. Rumus pada halaman yang dibuka rusak saat diekstrak, jadi harus dicocokkan dengan PDF aslinya.

Sumber yang dibuka pada sesi ini:

29. [*Tight Approximations of Dynamic Risk Measures*](https://arxiv.org/pdf/1106.6102): faktor perkalian terkecil antara ukuran risiko koheren dan ukuran yang konsisten terhadap waktu. Tidak membahas syarat setangkup atau tetapan terburuk untuk seluruh kelas terhadap fungsi linear. **Perlu dirujuk** sebagai kerabat harga linearisasi.
30. [Artikel lintasan dengan bilangan fuzzy tipe 2 selang dan algoritma genetika](https://ejournal.um.edu.my/index.php/MJCS/article/download/14240/8751): membandingkan jumlah fuzzy dengan titik berat tipe 2. Di luar kerangka $C_d$ pada catatan ini.
31. [Nayeem dan Pal (2013), *Diameter Constrained Fuzzy Minimum Spanning Tree Problem*](https://www.atlantis-press.com/article/25868438.pdf): nilai pesimistis, linear.
32. [Tesis tentang lintasan fuzzy](https://tudr.thapar.edu/bitstreams/35559ddc-a699-41f1-9739-d01fe4cbd205/download): indeks linear $\frac{a+b+c+d}4$ pada jumlah fuzzy.

## Telaah dan Kurasi (2026-12-30 pukul 05.32 WIB)

- **Teorema 17, batas bawah.** Lolos. Keenam nilai $F_1$ dan $F_2$, ketiga bilangan, dan identitas $2f+2(1-f)c^*=1$ dihitung ulang. Dari sana $1+2\gamma=\rho-2\eta$ dan $c^*\rho^2<1$ memang mustahil.
- **Teorema 17, rumus $\sup\frac F\ell$.** Lolos. Selisihnya tepat $(M-1)b$ dengan $M=\sup_p\frac{g(p)}{f+qp}\ge1$ (ambil $p=0$).
- **Teorema 17, Kasus A.** Keempat butir lolos. Pada butir keempat, $t+\lambda=1$ dan $t+\lambda c=p$ memberi dominasi yang diminta. Suku $h^2$ dibuang ke arah yang aman, dan bila kurungnya negatif ketaksamaannya jelas.
- **Teorema 17, Kasus B.** Lolos. $\varphi\ge\frac12$ mengikuti dari $(0,1-c,c,1)$ yang bayangan dirinya sendiri.
- **Pencarian ulang** (delapan pencarian: indeks taklinear pada lintasan fuzzy, dikotomi kuasi-cekung, ukuran deviasi, kegagalan Dijkstra, optimasi possibilistik, wakil linear fungsi setangkup, dan dua tentang OWA) tidak menemukan pembagian kelas maupun tetapan Teorema 15 sampai 17.
- **Gerbang.** (1) Tujuh sesi, enam di antaranya memuat telaah. (2) Celah bertahan pada pencarian ulang. (3) Teorema utama tidak terpatahkan; bagian yang sudah dikenal dipisahkan. (4) Kontribusi minimum: artikel pendek tentang sentroid dan median. (5) Langkah pertama jelas. (6) Layak menjadi artikel karena Teorema 2, 7, dan 16 bersama-sama; alasan penerapannya lemah dan itu ditulis pada kartu. **Lolos, tampil sebagai RS-0008.**

Sumber yang dibuka pada sesi ini:

33. [Kasperski dan Zieliński, *Combinatorial Optimization Problems with Uncertain Costs and the OWA Criterion*](https://arxiv.org/pdf/1305.5339): kesukaran dan hampiran OWA; hampiran berbobot linear berasio $w_1K$ untuk bobot tidak naik. **Wajib dirujuk.**
34. [*Using the WOWA Operator in Robust Discrete Optimization Problems*](https://arxiv.org/pdf/1504.07863): untuk $K$ tetap hanya pseudopolinomial dan FPTAS.
35. [*Robust Min-Max (Regret) Optimization using Ordered Weighted Averaging*](https://arxiv.org/pdf/2308.08522): masalah kontinu polinomial untuk $K$ tetap; versi kombinatorial NP-hard pada $K=2$ untuk bobot tidak naik.
36. [Kasperski dan Zieliński, *Possibilistic Bottleneck Combinatorial Optimization Problems with Ill-known Weights*](https://cs.pwr.edu.pl/zielinski/publications/papers/ijar.pdf): tidak memakai indeks peringkat pada jumlah fuzzy.

Dibuka ulang: sumber nomor 27. Hanya abstrak: [bab Springer tentang optimasi kombinatorial fuzzy dengan *gradual numbers*](https://rd.springer.com/chapter/10.1007/978-3-540-72950-1_65). Gagal: halaman Bohrium untuk *The Minimum Spanning Tree Problem with Fuzzy Costs* (tantangan) dan ECCC 2010/031 (server tidak tersedia). Judul pertama **perlu dibaca**.

## Telaah (2026-12-30 pukul 08.32 WIB)

Akibat 18 lolos tanpa perbaikan.

- Butir 1: ketaksamaan penataan ulang dipakai pada arah yang benar, dan bobot linearnya tak negatif.
- Butir 2: pada $p$, komponen $i-1$ berjarak $1$ dan komponen $i+2$ berjarak $2$ dari nilai seri, jadi urutannya tetap selama $|\tau|\le k$. Untuk $\tau<0$ kedua komponen bertukar tempat dan rumusnya sama. Bobot sisi tak negatif karena $p\ge1$.
- Pendahulu: sumber nomor 33 dibuka ulang dengan pertanyaan khusus tentang $K$ tetap. Yang tertulis di sana ialah kasus $K=2$, Hurwicz, dan kuantil ke-$k$, serta hampiran untuk semua bobot. Kemudahan untuk bobot tidak turun dengan $K$ tetap yang umum dan klasifikasi semua bobot tidak ditemukan. Istilah *ordered median* belum dicari terpisah.

## Letak Beberapa Indeks

| Indeks | Segitiga | Trapesium |
| --- | --- | --- |
| rata-rata bertingkat, dan indeks linear lain | aman | aman |
| sentroid $\bar x$ | aman | NP-hard (Proposisi 4) |
| median luas | NP-hard (Akibat 8) | NP-hard (Akibat 8) |
| jarak Cheng $\sqrt{\bar x^2+\bar y^2}$ | label fuzzy aman; menjumlahkan nilai tegas keliru | melanggar kuasi-cekung |
| luas Chu dan Tsao $\bar x\bar y$, $\bar y$ titik berat luas | aman ($\bar y=\frac13$) | melanggar kuasi-cekung |
| luas Chu dan Tsao, $\bar y$ versi asli | kelas tengah (Proposisi 13) | NP-hard (Proposisi 13) |
| jarak Cheng, $\bar y$ versi asli | di luar kerangka (dapat turun saat digeser) | di luar kerangka |
| jarak Tran dan Duckstein ke nol | NP-hard (Proposisi 14) | belum diperiksa |
| sentroid diperumum $G_1$ | NP-hard (Proposisi 14) | belum diperiksa |
| $\mu+k\sigma$ potongan-$\alpha$, $k>0$ kecil | NP-hard (Proposisi 12) | NP-hard (Proposisi 12) |
| $\mu-k\sigma$ potongan-$\alpha$, $k>0$ kecil | kelas tengah | kelas tengah |
| sentroid ditambah simpangan baku | melanggar kuasi-cekung | melanggar kuasi-cekung |
| sentroid dikali luas kiri-kanan (Nguyen, 2017) | kuasi-cekung, tidak linear | belum diperiksa |

Catatan: $\bar y$ melompat pada bilangan tegas ($\frac12$, bukan $\frac13$), jadi baris Cheng serta Chu dan Tsao hanya berlaku di luar bilangan tegas. Monotonnya sepanjang $\mathbf 1$ jelas bila $\bar x\ge0$, karena $\bar y$ tetap. Rumus Cheng serta Chu dan Tsao sudah dicocokkan dengan naskah aslinya. Baris Nguyen memakai luas trapesium sisi kiri dan kanan yang linear dan positif, dan perlu dicocokkan lagi dengan naskahnya.

## Uji (2026-12-29)

`lab/code/L-008/uji_peringkat.py`, dengan bilangan rasional eksak kecuali indeks bersimpangan baku:

- Identitas Proposisi 4 terverifikasi secara simbolik. Reduksinya cocok pada 400 instance (214 ya, 186 tidak, $n\le8$).
- Pencarian saksi pada 60000 ruas acak per indeks. Indeks linear: nol. Sentroid trapesium: 415 ruas melanggar kuasi-cekung dan 411 melanggar kuasi-cembung. Pada segitiga, Chu dan Tsao melanggar pada 24 ruas; dugaan sebabnya lompatan $\bar y$ di bilangan tegas, belum dipisahkan.
- Pada 300 graf $K_5$ acak berbobot trapesium, Kruskal yang membandingkan sentroid meleset pada 23 graf, dengan rasio terbesar $1.0091$. Kruskal dengan $L_2$ meleset pada 42 graf, dengan rasio terbesar $1.0206$. Jadi kesalahannya nyata tetapi kecil pada data acak.

Uji sesi 14.32 WIB, `lab/code/L-008/uji_dikotomi.py`:

- Proposisi 6: algoritma polinomial cocok dengan pencarian lengkap pada 20000 instance ($n\le8$).
- Proposisi 9: pada kisi $\frac1{400}$, $\bar x/L^*$ berada pada $[1,\,1.0831339]$. Program linear terpisah pada kisi $\frac1{60}$ memberi rasio terbaik $1.08313$. Batas bawah dari empat titik juga $1.0831339$.
- Akibat 8: median luas melanggar kuasi-cekung pada 376 dari 60000 ruas segitiga dan 125 ruas trapesium. Sifat (S) tidak pernah gagal.

Uji sesi 17.32 WIB:

- `uji_median.py`: reduksi Proposisi 10 cocok pada 600 instance (166 ya, 434 tidak, $n\le9$, hitungan eksak). Pada kisi $\frac1{4000}$, $m/L$ berada pada $[1,\,1.0310101]$, dan program linear terpisah memberi $1.0310100$. Arah cekung dan cembung $\mu\mp0.2\sigma$ cocok pada 60000 ruas per tanda, dan keduanya naik per komponen.
- `uji_indeks_asli.py`: dengan $\bar y$ versi asli, 60000 ruas segitiga tanpa pelanggaran kuasi-cekung untuk Chu dan Tsao; pada trapesium ada 270 pelanggaran. Jarak Cheng turun saat digeser pada 29 dari 60000 bilangan yang diperbesar skalanya ke $[0,1]$.

Uji sesi 20.32 WIB:

- `telaah_10_14.py`: hitungan terpisah untuk Proposisi 10, 11, 13, dan 14; semuanya cocok (400 instance reduksi, 60000 segitiga).
- `uji_harga_umum.py`: pada 3000 indeks wajar acak per $d$ (masing-masing 40 bilangan), $\hat L/F$ berada pada $[1,\,1.9996]$ untuk segitiga dan $[1,\,2.6086]$ untuk trapesium. Pencarian LP atas semua indeks setangkup memberi harga $1.9997$ untuk segitiga dan $2.1676$ untuk trapesium. Untuk $d=5$ dan $g=0.001$ rasionya $500.25$. Pencarian itu heuristik, jadi angkanya batas bawah.

Uji sesi 23.32 WIB:

- `uji_harga_trapesium.py`: contoh batas bawah memberi $2.1684$ pada $f=10^{-3}$ dan $2.17154$ pada $f=10^{-5}$. Pada 1418 indeks setangkup acak, selang $[\kappa_2,\kappa_1]$ tidak pernah kosong (lebar terkecil $0.050$), dan wakil dengan $\kappa$ di dalam selang berasio paling besar $2.052$. Bila $\kappa$ diambil tepat di ujung kiri selang yang dihitung pada kisi, rasionya sempat $2.194$ sampai $2.23$. Itu galat kisi: $\kappa$ pada kisi sedikit terlalu kecil atau $f$ di bawah resolusinya. Nilai terkecil wakil$/F$ sebesar $0.995$ juga berasal dari $\delta$ yang dihitung pada kisi.
- `lawan_lema_kappa.py`: pencarian contoh penyangkal untuk $\kappa_2\le\kappa_1$ dengan empat jangkar $g$ dan dua titik. Pada $r=5-2\sqrt2$ selisih terkecilnya positif, sekitar $2\cdot10^{-6}$. Sebagai kontrol, pada $r-0.01$ pencarian yang sama menemukan pelanggaran.

Uji sesi 2026-12-30 pukul 02.32 WIB:

- `uji_harga_f.py`: $\rho^*(f)$ dihitung sebagai masalah minimaks pada kisi, dengan $\sup_FF(x)/F(y)$ dari selubung yang tepat. Hasilnya $2.56152$ pada $f=10^{-5}$, $2.41494$ pada $f=0.05$, dan $1.916$ pada $f=0.25$. Dua nilai pertama cocok dengan $\rho(f)$. Rumus $\rho(f)$ ditemukan dari hitungan ini, lalu dibuktikan. Untuk $f>f_0$ angkanya pendekatan kisi.
- `uji_teorema_17.py`: pada 12 nilai $f$, jaminan terburuk $\ell$ yang dihitung terpisah sama dengan $\max\{\rho(f),\omega(f)\}$ sampai enam desimal. Nilai $F_1$ dan $F_2$ serta kewajarannya cocok pada 3000 pasangan acak untuk setiap $f$ yang dicoba. Syarat bukti diperiksa pada 200001 titik.

Uji sesi 2026-12-30 pukul 05.32 WIB:

- `telaah_17_eksak.py`: semua ketaksamaan satu peubah pada Teorema 17 dibuktikan dengan barisan Sturm, bukan kisi.
- `uji_owa.py`: reduksi Akibat 18 cocok pada 1185 instance (292 ya, 893 tidak, $2\le K\le5$), dan cara $K!$ masalah linear cocok pada 400 instance ($K\le4$).

## Penilaian Jujur

- Teorema 15 dan 16 memberi sisi positif bagi Teorema 7: sukar diselesaikan tepat, tetapi mudah dihampiri dengan algoritma lama. Tetapannya tajam untuk segitiga ($2$) dan trapesium ($5-2\sqrt2$), dan tidak ada tetapan mulai lima parameter. Bukti Teorema 16 tidak rutin, tetapi panjang dan berisi banyak kasus.
- Teorema 17 melengkapi Teorema 16: cukup satu angka $f$ untuk memperoleh faktor $2.5616$, dan tetapannya tepat. Buktinya elementer dan berisi beberapa kasus; nilainya sebagai pelengkap, bukan hasil utama.
- Teorema 7 kini menjadi hasil utama. Pernyataannya bersih dan syaratnya lazim, tetapi buktinya pendek; nilainya bertumpu pada Teorema 2 dan pada makna bagi indeks yang dipakai orang.
- Bagian linear pada Teorema 1 sudah terbit dalam bentuk aksioma (sumber nomor 11). Teorema 3 merangkai hasil terbit. Kebaruannya terletak pada Teorema 2, pembagian kelasnya, dan penempatan indeks yang lazim.
- Kasus kuadrat pada Teorema 2 sudah dikenal (sumber nomor 3). Yang ditambahkan: *setiap* indeks yang tidak kuasi-cekung, tanpa memilih fungsinya.
- Penelaah dapat bertanya apakah pembagian kelas ini sudah dikenal pada optimasi dwikriteria. Pencarian sesi ini tidak menemukannya, tetapi pencariannya baru sekali.

## Rencana

1. ~~Telaah Proposisi 6 sampai 9.~~ Selesai. Proposisi 10 sampai 14 juga lolos. Teorema 15 dan 16 juga lolos. Teorema 17 juga lolos.
2. Buka sumber asli paling sedikit enam indeks peringkat. Sudah terbaca: Yager, rata-rata bertingkat, WABL, Chu dan Tsao, Cheng, serta tinjauan Facchinetti dan Ghiselli Ricci.
3. ~~Reduksi bulat untuk median luas.~~ Proposisi 10.
4. ~~**Titik keputusan** tentang (S).~~ Syarat (S) tidak dapat dibuang: $\mu-k\sigma$ (Proposisi 12) dan indeks Chu dan Tsao asli (Proposisi 13) mengisi kelas tengah.
5. ~~Harga linearisasi median pada segitiga.~~ Proposisi 11. Versi trapesium belum tepat.
6. Ulangi contoh dari artikel lintasan fuzzy yang memakai indeks taklinear, dan laporkan apakah jawabannya berubah.
7. **Jalan mundur:** Proposisi 4, Teorema 7, dan Proposisi 9 membentuk artikel pendek tentang indeks sentroid.

## Risiko

- Indeks yang bergantung pada seluruh himpunan alternatif (misalnya himpunan maksimum dan minimum) berada di luar kerangka ini.
- Kelas tengah mungkin hanya berisi sedikit indeks terbit; baru satu yang ditemukan (Proposisi 13).
- Hampir semua artikel terapan yang diperiksa memakai indeks linear. Baru satu yang memakai indeks tetap dan taklinear pada jumlah fuzzy, jadi naskah tetap harus bertumpu pada sisi teori.
- Kesukaran memakai bobot biner; untuk bobot kecil pemrograman dinamis cukup.

## Langkah Berikutnya

1. Akibat 18 lolos telaah. Tambahkan ke RS-0008 pada kurasi berikutnya, setelah satu pencarian dengan istilah *ordered median*.
2. Setelah pemilik memutuskan, cocokkan rumus artikel pemakaian nyata dengan PDF aslinya, lalu kerjakan butir 6 pada rencana.
3. Terbuka: $\rho^*(f)$ untuk $f>f_0$, dan harga linearisasi median pada trapesium.
4. Baca *The Minimum Spanning Tree Problem with Fuzzy Costs* bila tersedia.
5. Rujukan wajib: Ban dkk., Henig, Hassin dan Tamir, Cominetti dan Torrico, Berstein dkk., serta Kasperski dan Zieliński.
