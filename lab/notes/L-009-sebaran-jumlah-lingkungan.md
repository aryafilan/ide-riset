# L-009: Penempatan Bobot pada Titik Graf dengan Jumlah Lingkungan Hampir Sama

- **Asal:** PB-025 (*Magic Labelings of Distance at Most 2*). Pelabelan ajaib menuntut semua jumlah lingkungan tepat sama; di sini penyimpangannya diminimumkan.
- **Tahap:** Penguji. Teorema 1 sampai 3 dan Akibat 4 lolos telaah. Lema 5, Teorema 6, Proposisi 7, Teorema 8, dan Akibat 9 terbukti dan **menunggu telaah** sesi lain.
- **Sesi:** 2026-12-30 pukul 08.32 WIB (penyusun); 2026-12-30 pukul 11.32 WIB (penguji Teorema 1 sampai 3, penyusun Lema 5 sampai Akibat 9).

## Masalah

Diberikan graf $G$ dengan $n$ titik dan bilangan (kekuatan) $a_1\le\dots\le a_n$ dengan rentang $R=a_n-a_1$. Penempatan ialah bijeksi $f:V\to\{a_1,\dots,a_n\}$ (sebagai multihimpunan). Tulis $w_f(v)=\sum_{u\in N(v)}f(u)$ dan
$$s(G,a)=\min_f\Big(\max_vw_f(v)-\min_vw_f(v)\Big).$$
Untuk $a=(1,\dots,n)$ ditulis $s(G)$. Graf $G$ ajaib jarak tepat bila $s(G)=0$.

**Makna.** $G$ adalah rancangan turnamen tak lengkap: titik ialah tempat undian, sisi ialah pertandingan. Penempatan tim menentukan total kekuatan lawan setiap tim. Bila $s=0$ tidak tercapai, seberapa adil undian itu masih dapat dibuat?

**Pertanyaan.** Untuk graf teratur berderajat $r$, berapa $s(G)$ paling buruk? Dapatkah penempatan yang dekat dengan nilai itu ditemukan dalam waktu polinomial?

## Literatur yang Dibuka (2026-12-30)

1. [O'Neal dan Slater (2011), *An Introduction to Closed/Open Neighborhood Sums: Minimax, Maximin, and Spread*](https://link.springer.com/doi/10.1007/s11786-011-0075-4) (hanya abstrak dan pengantar): memperkenalkan ukuran sebaran yang sama untuk label $1,\dots,n$ dan himpunan umum. **Pendahulu definisi, wajib dirujuk.** Isi hasilnya belum terbaca.
2. [Gupta dkk. (2021), *Multivariate Analysis of Scheduling Fair Competitions*](https://arxiv.org/pdf/2102.03857): graf diberikan, penempatan dicari, sebaran harus tepat nol. NP-hard pada gabungan $K_{3,3}$ dan pada graf 6-teratur dengan tiga nilai label. Kasus label $1,\dots,n$ dinyatakan terbuka. Tidak ada hampiran.
3. [*Finding Fair Draws for Incomplete Round Robin Tournaments* (2026)](https://arxiv.org/pdf/2607.17901): grafnya **dipilih**, dan selisih rata-rata lawan diminimumkan. Polinomial untuk $k=2$, NP-lengkap untuk $k\ge3$; program bilangan bulat. Tidak ada jaminan hampiran, batas spektral, atau diskrepansi.
4. [*$D$-Magic Strongly Regular Graphs*](https://arxiv.org/pdf/1903.04459): graf teratur yang ajaib jarak memiliki nilai eigen $0$. **Teorema 1 di bawah adalah versi kuantitatifnya.**
5. [*On Structural and Spectral Properties of Distance Magic Graphs*](https://arxiv.org/html/2302.05652v2): syarat spektral yang tepat; tanpa ukuran penyimpangan.
6. [*Distance Magic Index One Graphs*](https://arxiv.org/pdf/1808.00951): ukuran lain, yaitu label terbesar yang diperlukan agar sebarannya nol.
7. [Charikar, Newman, dan Nikolov, *Tight Hardness Results for Minimizing Discrepancy*](https://www.cs.toronto.edu/~anikolov/Files/charikarM.pdf): untuk $O(N)$ himpunan pada $N$ unsur, NP-hard membedakan diskrepansi $0$ dari $\Omega(\sqrt N)$; versi dengan setiap unsur di paling banyak $t$ himpunan memberi $\Omega(\sqrt t)$. Dipakai pada Teorema 3.
8. [Bansal dan Jiang (2025), *Decoupling via Affine Spectral-Independence*](https://arxiv.org/abs/2508.03961v1) (abstrak): batas Beck dan Fiala $O(\sqrt k)$ untuk $k\ge\log^2n$.
9. [*Neighborhood Balanced Colorings*](https://arxiv.org/html/2407.19793v1): pewarnaan dua warna dengan banyak tetangga merah dan biru sama.
10. [*Neighborhood-Aware Graph Labeling Problem* (2026)](https://arxiv.org/abs/2602.08098) (abstrak): memaksimumkan jumlah nilai lokal, bukan sebaran.

Dua halaman lain dibuka dan ternyata tidak relevan (jadwal perjalanan turnamen dan pelabelan XOR).

Dibuka pada sesi 11.32 WIB:

11. [Karingula dan Lovett (2026), *An Elementary Proof of the Komlós Conjecture*](https://arxiv.org/html/2609.20979v2): konjektur Komlós dengan konstanta $36$. Bukti pertama dikreditkan kepada Guo, Fang, dan Lu (arXiv 2609.11189, belum dibuka). **Landasan Teorema 6.**
12. [Guo, Fang, dan Lu (2026), *Vector Balancing in Polynomial Time*](https://arxiv.org/pdf/2609.23540): algoritma deterministik polinomial dengan konstanta $8272$, dan Beck dan Fiala $O(\sqrt t)$.
13. [Akbas dan Sra (2026), *Tighter Bounds on Komlós Discrepancy*](https://arxiv.org/pdf/2609.27172): konstanta di bawah $6.9013$ dan algoritma dengan $37.54$ (sebagian halaman terbaca).
14. [*Hardness Results for Weaver's Discrepancy Problem*](https://arxiv.org/pdf/2205.01482): menyatakan kesukaran 2-2 Set Splitting (Guruswami) dengan kemunculan terbatas; celahnya $\frac1{12}-\varepsilon$. Tidak ada versi teratur.
15. [Niles-Weed, Sadovsky, dan Shkrob (2026), *An Optimal Constant for Vector Balancing with Permutations*](https://arxiv.org/pdf/2610.02127): yang dipermutasi adalah koordinat setiap vektor, bukan penempatan bobot pada titik. Masalahnya berbeda.
16. [*Quasi Neighborhood Balanced Coloring of Graphs*](https://arxiv.org/pdf/2512.24293v1): selisih merah dan biru paling besar satu; NP-lengkap untuk graf umum, tanpa hasil untuk graf teratur.

**Celah.** Pada sumber yang diperiksa, keadilan yang tepat sudah banyak dibahas, tetapi belum ada batas atas atau batas bawah umum untuk sebaran, algoritma berjaminan, atau kesukaran menghampirinya bila grafnya diberikan.

## Hasil

### Teorema 1 (batas spektral). Terbukti, menunggu telaah

*Misalkan $G$ teratur, $A$ matriks ketetanggaannya, dan $\sigma$ nilai mutlak terkecil dari nilai eigen $A$ pada ruang tegak lurus $\mathbf 1$. Maka $s(G,a)\ge2\sigma\,\mathrm{sd}(a)$, dengan $\mathrm{sd}$ simpangan baku populasi. Khususnya*
$$s(G)\ge\sigma\sqrt{\frac{n^2-1}3}.$$

*Bukti.* Tulis $x=f-\bar a\mathbf 1$. Karena $G$ teratur, $Ax=w-\bar w\mathbf 1$. Vektor $x$ tegak lurus $\mathbf 1$, jadi $\|Ax\|\ge\sigma\|x\|$, yaitu $\mathrm{sd}(w)\ge\sigma\,\mathrm{sd}(a)$. Menurut ketaksamaan Popoviciu, $\mathrm{sd}(w)\le\frac12(\max w-\min w)$. Untuk $1,\dots,n$, $\mathrm{sd}=\sqrt{(n^2-1)/12}$. $\square$

**Akibat.** Untuk setiap $r$ dengan $r-1$ pangkat prima, ada graf $r$-teratur berukuran sembarang besar dengan $s(G)\ge\sqrt{r-1}\,\sqrt{(n^2-1)/3}$: gabungan lepas graf insidensi bidang proyektif berorde $r-1$, yang nilai eigennya $\pm r$ dan $\pm\sqrt{r-1}$.

### Teorema 2 (batas atas dan algoritma). Terbukti, menunggu telaah

*Untuk setiap graf $r$-teratur ($r\ge1$) dan setiap $a$, dengan $b=\lceil\sqrt r\rceil$,*
$$s(G,a)\le2R\left(\frac rb+b-1+\sqrt{\frac r2\ln\big(2e(r^2b+1)\big)}\right)=O(R\sqrt{r\log r}).$$
*Penempatannya ditemukan dalam waktu harapan polinomial. Batasnya tidak bergantung pada $n$ kecuali lewat $R$.*

*Bukti.* Ambil $m=\lfloor n/b\rfloor$ blok titik berukuran $b$; paling banyak $b-1$ titik tersisa dan diberi kekuatan terbesar. Blok ke-$i$ menerima $a_i,a_{i+m},\dots,a_{i+(b-1)m}$. Rata-rata blok naik terhadap $i$, dan selisih antara blok terakhir dan pertama adalah $\frac1b\sum_j(a_{(j+1)m}-a_{1+jm})\le\frac Rb$, karena selang-selangnya tidak tumpang-tindih. Tulis $\mu$ untuk rata-rata semua kekuatan di dalam blok. Di setiap blok pilih permutasi acak seragam, saling bebas antarblok.

Untuk titik $v$, nilai harapan $w(v)$ berjarak paling jauh $r\frac Rb+(b-1)R$ dari $r\mu$: suku pertama dari rata-rata blok, suku kedua dari titik tersisa. Bagian acaknya adalah jumlah penarikan tanpa pengembalian dari blok-blok yang saling bebas. Menurut Hoeffding, fungsi pembangkit momennya tidak melebihi versi dengan pengembalian, jadi peluang menyimpang lebih dari $\lambda$ paling besar $2\exp(-2\lambda^2/(rR^2))$. Kejadian untuk $v$ hanya bergantung pada paling banyak $r$ blok. Setiap blok berisi $b$ titik yang masing-masing berada pada $r$ lingkungan, jadi kejadian itu bebas dari semua kejadian lain kecuali kurang dari $r^2b$. Lema lokal Lovász berlaku bila $2e(r^2b+1)\exp(-2\lambda^2/(rR^2))\le1$, dan itulah pilihan $\lambda$ pada rumus. Algoritma Moser dan Tardos mengacak ulang blok yang terlibat. $\square$

**Kedudukan.** Bersama akibat Teorema 1, sebaran terburuk pada graf $r$-teratur berorde $n\sqrt r$ sampai faktor $O(\sqrt{\log r})$. Penempatan acak biasa hanya memberi $O(n\sqrt{r\log n})$.

**Catatan (belum ditulis lengkap).** Untuk label $1,\dots,n$, membagi blok berukuran $2^k\ge\sqrt n$ menjadi pasangan pada setiap tingkat dan memakai batas Spencer pada setiap tingkat memberi $O(n\sqrt n)$. Jadi untuk $r=\Theta(n)$ faktor logaritmanya hilang. Hasil nomor 8 mungkin menghilangkannya untuk $r\ge\log^2n$; syaratnya untuk entri bertanda belum diperiksa.

### Teorema 3 (kesukaran menghampiri). Terbukti dengan mengutip sumber nomor 7, menunggu telaah

*Ada konstanta $c>0$ sehingga, untuk graf dengan $n$ titik dan kekuatan $\pm1$ yang seimbang, NP-hard membedakan $s(G,a)=0$ dari $s(G,a)\ge c\sqrt n$.*

*Bukti.* Ambil matriks himpunan $M$ berukuran $O(N)\times N$ dari sumber nomor 7. Setiap baris dirangkap dua. Buat graf bipartit $H$ antara baris dan kolom, ambil dua salinan $H$, dan tambahkan dua titik terasing.

*Bila ada $x\in\{\pm1\}^N$ dengan $Mx=0$:* beri kolom salinan pertama $x$ dan salinan kedua $-x$; dua rangkapan setiap baris diberi tanda berlawanan; dua titik terasing diberi $+1$ dan $-1$. Banyak $+1$ dan $-1$ sama, dan semua jumlah lingkungan nol.

*Bila $\max|Mx|\ge c'\sqrt N$ untuk setiap $x$:* penempatan apa pun mewarnai kolom salinan pertama dengan suatu $x\in\{\pm1\}^N$, jadi ada baris dengan $|w|\ge c'\sqrt N$. Titik terasing memiliki $w=0$, sehingga sebarannya paling sedikit $c'\sqrt N$. Banyak titiknya $O(N)$. $\square$

**Kedudukan.** Urutannya cocok dengan batas atas $O(\sqrt n)$ untuk kekuatan $\pm1$ (pasangkan titik, lalu batas Spencer yang konstruktif). Graf pada bukti ini **tidak teratur**, dan titik terasing dipakai secara hakiki.

### Akibat 4. Terbukti, menunggu telaah

*Pada konstruksi yang sama, $H$ memiliki pewarnaan dua warna dengan banyak tetangga merah dan biru sama di setiap titik tepat bila $M$ berdiskrepansi nol. Jadi masalah pewarnaan itu NP-lengkap, dengan konstruksi berukuran linear.*

### Lema 5 (pembulatan dengan jumlah kelas tepat). Terbukti, menunggu telaah

Tulis $K$ untuk konstanta Komlós: vektor-vektor bernorma Euclid paling besar $1$ selalu dapat diberi tanda sehingga jumlahnya bernorma maksimum paling besar $K$. Sumber nomor 11 membuktikannya dengan $K=36$; sumber nomor 13 menyatakan $K<6.9013$.

*Misalkan $c_u$ vektor dengan $\|c_u\|_2\le1$, himpunan indeksnya dibagi menjadi kelas-kelas, dan $p_u\in[0,1]$ berjumlah bulat pada setiap kelas. Maka ada $x_u\in\{0,1\}$ dengan jumlah yang sama pada setiap kelas dan $\|\sum_u(x_u-p_u)c_u\|_\infty\le2K$.*

*Bukti.* Mula-mula semua $p_u$ kelipatan $2^{-k}$ dengan $k\ge1$. Pada setiap kelas, banyak $u$ yang $2^kp_u$-nya ganjil adalah genap, karena jumlah kelasnya bulat. Pasangkan indeks itu di dalam kelasnya. Untuk pasangan $(u,u')$ ganti $p_u$ dengan $p_u+\varepsilon2^{-k}$ dan $p_{u'}$ dengan $p_{u'}-\varepsilon2^{-k}$. Jumlah kelas tetap dan nilainya tetap di $[0,1]$. Vektor $c_u-c_{u'}$ bernorma paling besar $2$, jadi tanda yang baik menggeser jumlah paling besar $2K\cdot2^{-k}$. Sekarang semua nilainya kelipatan $2^{-(k-1)}$. Jumlahkan atas $k\ge1$ untuk memperoleh $2K$. Untuk $p$ sembarang, hampiri dengan bilangan diadik berjumlah kelas sama; banyak $x$ berhingga, jadi satu $x$ berlaku pada limitnya. $\square$

### Teorema 6 (batas atas tanpa logaritma; menjawab Q.1). Terbukti dengan mengutip Komlós, menunggu telaah

*Untuk setiap graf berderajat terbesar $\Delta$ dan setiap $a$, ada penempatan dengan $|w_f(v)-\deg(v)\,\bar a|\le4KR\sqrt\Delta$ di setiap titik $v$. Khususnya, untuk setiap graf $r$-teratur, $s(G,a)\le8KR\sqrt r$.*

*Bukti.* Bagi kekuatan bertingkat menurut **nilai**, bukan menurut banyaknya. Pada taraf $\ell$, setiap kelas berisi kekuatan yang berurutan di dalam selang sepanjang $R2^{-\ell}$ dan sekelompok titik yang sama banyaknya. Setiap titik untuk sementara diberi rata-rata kelasnya. Pada taraf $0$ semua titik bernilai $\bar a$, jadi $w(v)=\deg(v)\bar a$.

Untuk turun satu taraf, belah selang setiap kelas $C$ di tengah. Misalkan $m_1$ dari $m$ kekuatannya jatuh di paruh atas, dan $D_C\le R2^{-\ell}$ adalah selisih rata-rata kedua paruh (nol bila salah satunya kosong). Pilih $m_1$ titik $C$ yang naik ke paruh atas. Titik $u\in C$ berubah nilai sebesar $(x_u-\frac{m_1}m)D_C$, jadi $w$ berubah sebesar $\sum_u(x_u-p_u)D_C\mathbf 1_{N(u)}$, dengan $p_u=\frac{m_1}m$. Norm setiap vektor itu paling besar $R2^{-\ell}\sqrt\Delta$. Lema 5, dengan kelas-kelas $C$, memberi perubahan paling besar $2KR2^{-\ell}\sqrt\Delta$ di setiap titik. Jumlah atas $\ell\ge0$ adalah $4KR\sqrt\Delta$. Prosesnya berakhir ketika setiap kelas bernilai tetap. $\square$

**Catatan.** Bila label dibelah menurut banyaknya, deret geometrinya hanya diperoleh untuk $1,\dots,n$. Belahan menurut nilai membuatnya berlaku untuk kekuatan sembarang. Bukti ini juga berlaku untuk hipergraf, dengan $\Delta$ sebagai banyak sisi terbesar yang memuat satu titik. Paling banyak $n-1$ taraf memuat belahan sejati, jadi algoritma Komlós polinomial (sumber nomor 12 dan 13) memberi algoritma polinomial dengan orde yang sama; ketelitian bilangan diadiknya belum ditulis rinci.

**Yang tidak dapat dihindari.** Untuk $a=\pm1$ seimbang dan $G$ graf insidensi hipergraf $r$-teratur $r$-seragam, $s(G,a)$ membatasi diskrepansi hipergraf itu dari atas, karena jumlah semua $w$ nol. Jadi batas $O(R\sqrt r)$ untuk semua $r$ memang setara dengan konjektur Beck dan Fiala pada kelas teratur seragam. Hasil 2026 tentang Komlós benar-benar diperlukan.

### Proposisi 7 (batas bawah untuk semua derajat). Terbukti, menunggu telaah

*Ada konstanta $c>0$ sehingga untuk setiap $r\ge1$ ada graf $r$-teratur dengan $n$ sembarang besar dan $s(G)\ge cn\sqrt r$. Untuk $r\to\infty$ konstantanya dapat dibuat mendekati $\frac1{\sqrt3}$.*

*Bukti.* Untuk $r$ besar ambil bilangan prima $q$ terbesar dengan $q+1\le r$; maka $t=r-q-1=O(r^{0.525})$ menurut Baker, Harman, dan Pintz. Misalkan $D\subset\mathbb Z_v$ himpunan selisih Singer, $v=q^2+q+1$, $|D|=q+1$. Semua koefisien Fourier taktrivialnya bermodulus $\sqrt q$. Pilih $S\subset\mathbb Z_v\setminus D$ acak berukuran $t$. Harapan koefisiennya bermodulus $O(t\sqrt q/q^2)$. Menurut Hoeffding untuk penarikan tanpa pengembalian, dan karena hanya ada $v$ koefisien, ada $S$ yang semua koefisien taktrivialnya $O(\sqrt{t\log v})=o(\sqrt q)$. Graf bipartit $i\sim i+d$, $d\in D\cup S$, teratur berderajat $r$, dan nilai eigennya $\pm r$ serta $\pm|\widehat{1_{D\cup S}}|\ge(1-o(1))\sqrt r$. Gunakan Teorema 1 pada gabungan salinannya. Untuk $r$ yang terbatas pakai gabungan $K_{r+1}$, yang memiliki $\sigma=1$. $\square$

**Kedudukan.** Teorema 6 dan Proposisi 7 menentukan orde kasus terburuk: $\max_Gs(G)=\Theta(n\sqrt r)$ untuk **setiap** $r$ (dengan $n$ sembarang besar). Celah Teorema 2 tertutup, dan kekurangan pada Akibat Teorema 1, yang hanya berlaku bila $r-1$ pangkat prima, juga tertutup.

### Teorema 8 (kesukaran pada graf teratur; menjawab Q.2). Terbukti dengan mengutip sumber nomor 7 dan 14, menunggu telaah

*Ada konstanta $c>0$ dan $T$ sehingga untuk setiap $r=T2^{k-1}$, $k\ge1$, berlaku: pada graf bipartit $r$-teratur dengan kekuatan $\pm1$ yang seimbang, NP-hard membedakan $s(G,a)=0$ dari $s(G,a)\ge c\sqrt r$. Di sini $k$ boleh tetap atau tumbuh sampai $r=\Theta(n)$; pada kasus terakhir celahnya $c'\sqrt n$.*

*Bukti.* **Asal.** Masalah 2-2 Set Splitting: himpunan berukuran $4$, setiap unsur termuat di paling banyak $b$ himpunan. NP-hard membedakan "semua himpunan dapat dibelah 2-2" dari "setiap pewarnaan gagal pada sedikitnya bagian $\varphi$ dari himpunannya".

**Langkah 1, himpunan berukuran $T$.** Warnai himpunan asal dengan $c_1\le4b$ kelas yang anggotanya saling lepas. Pilih $T$ kelipatan $4$ dengan $c_1+\frac T4+1\le T$. Untuk setiap himpunan asal $S$ tambahkan unsur baru $F$ ($T-4$ unsur) dan $E=E_1\cup\dots\cup E_{T/4}$ (masing-masing $4$ unsur). Buat himpunan berukuran $T$: $S\cup F$, $F\cup E_i$ untuk setiap $i$, dan $E$. Bila semuanya seimbang, menjumlahkan $F\cup E_i$ lalu mengurangi $E$ memberi $F$ seimbang, jadi $S$ seimbang. Dengan demikian setiap kegagalan $S$ menghasilkan sedikitnya satu kegagalan pada himpunan milik $S$ sendiri. Himpunan $S\cup F$ memakai $c_1$ kelas tadi, setiap $i$ mendapat satu kelas, dan $E$ satu kelas.

**Langkah 2, partisi penuh.** Ambil dua salinan, $u$ dan $u'$, yang kelak berlawanan warna. Pada setiap kelas, unsur yang belum tertutup dikelompokkan menjadi himpunan boneka yang terdiri dari $\frac T2$ pasangan $\{u,u'\}$. Setelah penambahan unsur terasing secukupnya, setiap kelas dari $T$ kelas itu menjadi partisi seluruh unsur, dan banyak himpunan per kelas kelipatan $q=2^k-1$. Banyak unsur $n_0$ hanya berlipat konstan selama $2^k=O(n_0)$.

**Langkah 3, rancangan setangkup.** Misalkan $N$ matriks insidensi $q\times q$ dengan jumlah baris dan kolom $2^{k-1}$ dan $N^{\mathsf T}N=2^{k-2}(I+J)$ (komplemen rancangan Hadamard; untuk $k=1$, $N=(1)$). Potong setiap kelas menjadi kelompok berisi $q$ himpunan. Setiap baris $N$ memberi satu baris $M$, yaitu gabungan himpunan yang dipilihnya. Matriks $M$ berentri $0/1$, berukuran $n_0\times n_0$, dan semua jumlah baris **dan** kolomnya $r=T2^{k-1}$. Graf $G$ ialah graf bipartit dengan matriks $M$.

**Kelengkapan.** Bila semua himpunan asal terbelah, warnai $F$, setiap $E_i$, dan pasangan boneka secara seimbang; maka $Mx=0$ dan $\sum x=0$. Pada titik baris, beri semua baris dari kelas ke-$j$ warna $(-1)^j$. Setiap kolom bertemu tepat $2^{k-1}$ baris dari setiap kelas, dan $T$ genap, jadi $M^{\mathsf T}y=0$ dan $\sum y=0$. Dengan demikian $s=0$.

**Kesahihan.** Karena $G$ teratur dan kekuatannya berjumlah nol, $\sum_vw(v)=0$, jadi $s\ge\max|w|\ge\max|Mx|$. Untuk satu kelompok dengan jumlah himpunan $z\in\mathbb Z^q$, $\|Nz\|^2\ge2^{k-2}\|z\|^2$. Semua entri $z$ genap, jadi setiap himpunan yang gagal menyumbang sedikitnya $4$, dan $n_0\max|Mx|^2\ge\|Mx\|^2\ge2^kV$, dengan $V$ banyak himpunan-$T$ yang gagal. Pada kasus tidak, $V=\Omega(n_0)$, jadi $\max|Mx|=\Omega(\sqrt{2^k})=\Omega(\sqrt r)$. $\square$

**Kedudukan.** Teorema 6 selalu menjamin $O(\sqrt r)$ untuk kekuatan $\pm1$. Jadi jaminan aditif itu tidak dapat diperbaiki lebih dari konstanta oleh algoritma polinomial, kecuali $\mathrm P=\mathrm{NP}$, bahkan bila sebaran nol dapat dicapai. Teorema 3 kini hanya kasus khusus yang lebih lemah.

### Akibat 9. Terbukti, menunggu telaah

1. *Pewarnaan dua warna dengan banyak tetangga merah dan biru sama di setiap titik tetap NP-lengkap pada graf bipartit $r$-teratur untuk suatu $r$ tetap.* Ini Teorema 8 dengan $k=1$. Bukti sumber nomor 9 memakai graf yang tidak teratur.
2. *Untuk setiap $C$, meminimumkan sebaran pada graf teratur dengan kekuatan bulat positif yang **semuanya berbeda** dan berukuran polinomial tidak dapat dihampiri dalam faktor $n^C$, kecuali $\mathrm P=\mathrm{NP}$.* Pada graf Teorema 8 dengan $2m$ titik pakai $\pm(L+j)$, $1\le j\le m$. Pada kasus ya, sebarannya paling besar $2rm$. Pada kasus tidak, sebarannya paling sedikit $cL\sqrt r-rm$. Ambil $L$ polinomial yang cukup besar, lalu geser semua kekuatan; pada graf teratur geseran tidak mengubah sebaran.

## Telaah Teorema 1 sampai 3 (2026-12-30 pukul 11.32 WIB, sesi penguji)

- **Teorema 1 lolos.** Ruang $\mathbf 1^\perp$ invarian karena $G$ teratur, dan Popoviciu dipakai dengan arah yang benar. Graf tak terhubung aman karena nilai eigen $r$ tambahan tidak lebih kecil dari $\sigma$.
- **Teorema 2 lolos.** Yang diserang: selisih rata-rata blok, sisa titik, banyak suku penarikan ($\le r$), dan hitungan ketergantungan (paling banyak $r\cdot b\cdot r$ kejadian termasuk dirinya). Semuanya benar. Hasilnya kini **digantikan** Teorema 6, tetapi buktinya tetap berguna karena tidak memerlukan Komlós.
- **Teorema 3 dan Akibat 4 lolos.** Sumber nomor 7 dibuka ulang; $M=O(N)$ dan celah $\Omega(\sqrt N)$ sesuai. Hasilnya diperkuat oleh Teorema 8.
- **Koreksi kedudukan.** Kalimat "sebaran terburuk berorde $n\sqrt r$" pada Teorema 2 hanya terbukti bila $r-1$ pangkat prima. Proposisi 7 menutup kekurangan ini.
- **Sumber nomor 11 diperiksa langkah demi langkah** dari ringkasan halamannya: operator belah, sifat tak naik jarak geser, penarikan balik, dan kuadrat densitas segitiga $b(t)=\frac1{12}\max\{6-|t|,0\}$ dengan $\int b^2=1$ dan $\int(b')^2=\frac1{12}$. Tidak ditemukan kesalahan. Naskahnya masih pracetak.

## Yang Tidak Berhasil

- **Label $1,\dots,n$ lewat penggandaan titik.** Setiap titik diganti $t$ titik kembar supaya blok label besar meniru $+1$ dan blok kecil meniru $-1$. Cara ini gagal: jumlah label setiap kelompok kembar dapat dibuat sama, sehingga sebarannya selalu dapat dinolkan.
- **Membuat graf Teorema 3 teratur lewat komplemen** $\begin{pmatrix}M&J-M\\J-M&M\end{pmatrix}$. Gagal: pewarnaan $(x,x)$ dengan $\sum x=0$ selalu berjumlah nol.
- **Batas bawah semua derajat lewat gabungan $\mathbb Z_p\times\mathbb Z_p$** (garis $y=ax+b$ dengan $a$ dan $x$ dibatasi pada $r$ nilai). Gagal: vektor yang tetap pada setiap kelompok menjadi inti, sehingga $\sigma=0$. Himpunan selisih ditambah geseran acak menggantikannya.
- **Kesukaran untuk label $1,\dots,n$ lewat Teorema 8.** Pada kasus ya, membagi label di dalam setiap paruh sudah menimbulkan penyimpangan yang dijamin hanya sampai $O(n\sqrt r)$, seorde dengan celahnya. Karena itu Akibat 9 memerlukan dua gugus label yang berjauhan.
- **Meratakan derajat dengan titik tambahan berkekuatan nol.** Gagal: kekuatan nol boleh dipindahkan ke kolom sehingga semua baris menjadi nol.

## Uji (2026-12-30)

| Berkas | Yang diperiksa | Hasil |
| --- | --- | --- |
| `uji_spektral.py` | $s(G)$ eksak pada 24 graf teratur, $3\le n\le8$, semua permutasi | tidak ada pelanggaran Teorema 1 |
| | gabungan graf insidensi bidang proyektif orde $2,3,5$ (1 dan 2 salinan, $n\le124$), pencarian lokal | $s\le0.557$ sampai $0.606$ kali $n\sqrt r$; batas spektralnya mendekati $0.577\,n\sqrt{r-1}$ |
| | graf teratur acak, $r=3,4,6$, $n\le64$, pencarian lokal | jauh lebih kecil, $0.077$ sampai $0.108$ kali $n\sqrt r$ |
| `uji_atas.py` | algoritma Teorema 2, $r=9$ sampai $300$, $n\le1000$ | batas selalu dipenuhi tanpa pengacakan ulang; sebaran $1.5$ sampai $1.8$ kali $n\sqrt r$ |
| | Teorema 1 untuk kekuatan acak, 60 kasus eksak, $n\le8$ | tidak ada pelanggaran |
| | konstruksi Teorema 3 pada 400 matriks kecil | 130 berdiskrepansi nol dan 270 lainnya, semuanya cocok |

| `uji_teratur.py` | reduksi Teorema 8 pada 120 instans terbelah acak, $k=2,3,4$ | $M$ selalu $0/1$, $r$-teratur, $Mx=0$, dan $M^{\mathsf T}y=0$ |
| | ketaksamaan $\|Mx\|^2\ge2^kV$ pada 4663 pewarnaan dengan $V>0$ | tidak ada pelanggaran |
| | gawai $S,F,E$ untuk $T=8$, semua 65536 pewarnaan | bila semua himpunan-$T$ seimbang, $S$ seimbang |
| `uji_komlos.py` | Proposisi 7, $3\le r\le89$, $200$ geseran acak per $r$ | $\sigma/\sqrt r$ paling kecil $0.352$ ($r=29$), median $0.729$ |
| | pembulatan Teorema 6 dengan penyeimbang heuristik, $r=4,8,14$, $n\le1098$, tiga jenis kekuatan | sebaran $0.30$ sampai $1.67$ kali $R\sqrt r$; geseran per taraf kira-kira berparuh |

Uji Teorema 6 memakai penyeimbang heuristik, bukan algoritma Komlós terbit, jadi yang diperiksa adalah kerangka pembulatannya, bukan konstantanya. Instans kasus tidak yang sebenarnya tidak dibuat; yang diperiksa hanya ketaksamaan energinya.

Pencarian lokal hanya memberi batas atas. Rumus Teorema 2 melebihi batas sepele $rR$ untuk $r$ kecil; manfaatnya baru terasa untuk $r$ sekitar ratusan. Karena batasnya tidak pernah dilampaui, uji ini belum memeriksa bagian pengacakan ulang.

## Pertanyaan dan Dugaan

- **Q.1.** *Terjawab ya* (Teorema 6, menunggu telaah).
- **Q.2.** *Terjawab ya* (Teorema 8, menunggu telaah).
- **Q.3.** Berapa sebaran graf teratur acak? Hitungan kasar momen pertama, $n!\cdot(\Delta/(n\sqrt r))^n\approx1$, menyarankan orde $\sqrt r$, tanpa faktor $n$. Ini heuristik, bukan dugaan yang sudah diuji; pencarian lokal belum mendekati nilai itu.
- **Q.5.** Konstanta terbaik: kini di antara $\frac1{\sqrt3}\approx0.577$ dan $8K\approx55.2$ (dengan $K<6.9013$) untuk $r$ besar.
- **Q.4.** Kesukaran untuk label $1,\dots,n$ (terbuka juga pada sumber nomor 2 untuk sebaran nol).

## Penilaian Jujur

- Teorema 1 berbukti beberapa baris. Nilainya terletak pada ketajaman ordenya bersama Teorema 2.
- Teorema 2 memakai alat baku. Pembagian blok berlangkah yang membuat batasnya bebas dari $n$ mungkin dinilai rutin oleh ahli diskrepansi.
- Teorema 3 cukup dekat dengan hasil yang dikutip. Versi graf teratur akan jauh lebih kuat.
- *(11.32 WIB)* Q.1 dan Q.2 terjawab, menunggu telaah. Gambaran utuhnya: orde terburuk $\Theta(R\sqrt r)$, algoritma polinomial yang mencapainya, dan bukti bahwa jaminan itu tidak dapat diperbaiki lebih dari konstanta.
- Keberatan yang tersisa: Teorema 6 adalah akibat pendek dari hasil Komlós 2026 yang masih pracetak. Belahan menurut nilai dan Lema 5 mungkin dinilai rutin. Sumbangan yang paling mandiri adalah Teorema 8. Nilai $r$ pada Teorema 8 terbatas pada $T2^{k-1}$.

## Rencana

1. *(Selesai)* Telaah Teorema 1 sampai 3.
2. Telaah Lema 5 sampai Akibat 9 pada sesi lain. **Titik keputusan:** bila Teorema 8 runtuh, kembali ke Teorema 3 dan turunkan klaimnya ke graf umum.
3. Tulis versi algoritmis Teorema 6 dengan ketelitian diadik yang jelas dan konstanta dari algoritma terbit.
4. Perluas Teorema 8 ke semua $r$ yang cukup besar, misalnya dengan mengganti $T$ (kelipatan $4$ lain) dan rancangan setangkup lain.
5. Algoritma praktis: pembulatan bertingkat lalu pencarian lokal dengan sertifikat spektral, dibandingkan dengan program bilangan bulat pada anggaran yang sama untuk rancangan turnamen nyata.
6. Q.3 untuk graf teratur acak sebagai bagian tambahan.
7. **Jalan mundur:** Teorema 1, Teorema 2 (tanpa Komlós), Proposisi 7, dan Teorema 8 tetap membentuk artikel walaupun landasan Komlós ditarik.

## Risiko

- Isi artikel O'Neal dan Slater belum terbaca; batas umum untuk graf teratur mungkin sudah ada di sana, walaupun kata kuncinya tidak menyebut spektrum.
- Teorema 6 bergantung pada pracetak 2026; buktinya sudah diperiksa dari halaman sumber, tetapi belum melewati penelaahan jurnal.
- Batas spektral lemah bila ada satu nilai eigen dekat nol, seperti pada graf teratur acak.

## Langkah Berikutnya

1. Penguji pada sesi lain: serang Teorema 8, terutama banyak kelas ($c_1+\frac T4+1\le T$), penambahan unsur supaya banyak himpunan kelipatan $q$, dan $V=\Omega(n_0)$. Pada Lema 5 serang pemasangan bit ganjil dan limit diadik.
2. Cari pendahulu untuk Teorema 6 pada literatur *linear discrepancy* dan rancangan percobaan dengan ukuran kelompok tetap.
3. Kerjakan perluasan $r$ pada Teorema 8, lalu uji pada rancangan turnamen nyata.
