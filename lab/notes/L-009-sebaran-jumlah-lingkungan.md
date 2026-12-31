# L-009: Penempatan Bobot pada Titik Graf dengan Jumlah Lingkungan Hampir Sama

- **Asal:** PB-025 (*Magic Labelings of Distance at Most 2*). Pelabelan ajaib menuntut semua jumlah lingkungan tepat sama; di sini penyimpangannya diminimumkan.
- **Tahap:** Tampil (RS-0009). Teorema 1 sampai 3, Akibat 4, Lema 5, Teorema 6, Proposisi 7, Teorema 8, Akibat 9, serta Teorema 10 dan 11 lolos telaah sesi yang tidak menyusunnya. Teorema 12 lolos telaah pada 2027-01-01 pukul 05.32 WIB dan dimuat pada kartu.
- **Sesi:** 2026-12-30 pukul 08.32 WIB (penyusun); 2026-12-30 pukul 11.32 WIB (penguji Teorema 1 sampai 3, penyusun Lema 5 sampai Akibat 9); 2026-12-30 pukul 14.32 WIB (penguji Lema 5 sampai Akibat 9, penyusun Teorema 10 dan 11); 2026-12-30 pukul 17.32 WIB (kurasi, penguji Teorema 10 dan 11, penyusun Teorema 12). 2027-01-01 pukul 05.32 WIB (kurasi, penguji Teorema 12).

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

Dibuka pada sesi 14.32 WIB (lewat ringkasan halaman):

17. [Bansal dan Nagarajan, *Approximation-Friendly Discrepancy Rounding*](https://arxiv.org/pdf/1512.02254): pembulatan yang menjaga satu matroid, termasuk matroid partisi, dengan galat $O(\sqrt\Delta\log n)$. **Pendahulu Lema 5, wajib dirujuk.** Bijeksi tidak dibahas.
18. [*Weighted Equitability and Matroid-Constrained Discrepancy* (2026)](https://arxiv.org/pdf/2608.13983): basis matroid dengan galat baris $2\Delta$ kali entri terbesar. Tidak ada galat berorde akar, penempatan bobot, atau kesukaran.
19. [*The Komlós Problem in Matrix-Multiplication Time* (2026)](https://arxiv.org/pdf/2610.20995): algoritma acak dengan konstanta $99$ (sebagian halaman terbaca).
20. [*Discrepancy Theory: An Algorithmic and Geometric Perspective* (2026)](https://arxiv.org/pdf/2608.00140): hanya seperempat pertama terbaca; di sana tidak ada penempatan bobot secara bijektif.

Sumber nomor 7, 9, dan 14 dibuka ulang. Nomor 14 menyatakan kesukaran 2-2 Set Splitting dengan kemunculan paling banyak $B$, sesuai pemakaian pada Teorema 8. Graf pada bukti nomor 9 tidak dinyatakan teratur atau bipartit.

**Celah.** Pada sumber yang diperiksa, keadilan yang tepat sudah banyak dibahas, tetapi belum ada batas atas atau batas bawah umum untuk sebaran, algoritma berjaminan, atau kesukaran menghampirinya bila grafnya diberikan.

## Hasil

### Teorema 1 (batas spektral). Terbukti, lolos telaah

*Misalkan $G$ teratur, $A$ matriks ketetanggaannya, dan $\sigma$ nilai mutlak terkecil dari nilai eigen $A$ pada ruang tegak lurus $\mathbf 1$. Maka $s(G,a)\ge2\sigma\,\mathrm{sd}(a)$, dengan $\mathrm{sd}$ simpangan baku populasi. Khususnya*
$$s(G)\ge\sigma\sqrt{\frac{n^2-1}3}.$$

*Bukti.* Tulis $x=f-\bar a\mathbf 1$. Karena $G$ teratur, $Ax=w-\bar w\mathbf 1$. Vektor $x$ tegak lurus $\mathbf 1$, jadi $\|Ax\|\ge\sigma\|x\|$, yaitu $\mathrm{sd}(w)\ge\sigma\,\mathrm{sd}(a)$. Menurut ketaksamaan Popoviciu, $\mathrm{sd}(w)\le\frac12(\max w-\min w)$. Untuk $1,\dots,n$, $\mathrm{sd}=\sqrt{(n^2-1)/12}$. $\square$

**Akibat.** Untuk setiap $r$ dengan $r-1$ pangkat prima, ada graf $r$-teratur berukuran sembarang besar dengan $s(G)\ge\sqrt{r-1}\,\sqrt{(n^2-1)/3}$: gabungan lepas graf insidensi bidang proyektif berorde $r-1$, yang nilai eigennya $\pm r$ dan $\pm\sqrt{r-1}$.

### Teorema 2 (batas atas dan algoritma). Terbukti, lolos telaah

*Untuk setiap graf $r$-teratur ($r\ge1$) dan setiap $a$, dengan $b=\lceil\sqrt r\rceil$,*
$$s(G,a)\le2R\left(\frac rb+b-1+\sqrt{\frac r2\ln\big(2e(r^2b+1)\big)}\right)=O(R\sqrt{r\log r}).$$
*Penempatannya ditemukan dalam waktu harapan polinomial. Batasnya tidak bergantung pada $n$ kecuali lewat $R$.*

*Bukti.* Ambil $m=\lfloor n/b\rfloor$ blok titik berukuran $b$; paling banyak $b-1$ titik tersisa dan diberi kekuatan terbesar. Blok ke-$i$ menerima $a_i,a_{i+m},\dots,a_{i+(b-1)m}$. Rata-rata blok naik terhadap $i$, dan selisih antara blok terakhir dan pertama adalah $\frac1b\sum_j(a_{(j+1)m}-a_{1+jm})\le\frac Rb$, karena selang-selangnya tidak tumpang-tindih. Tulis $\mu$ untuk rata-rata semua kekuatan di dalam blok. Di setiap blok pilih permutasi acak seragam, saling bebas antarblok.

Untuk titik $v$, nilai harapan $w(v)$ berjarak paling jauh $r\frac Rb+(b-1)R$ dari $r\mu$: suku pertama dari rata-rata blok, suku kedua dari titik tersisa. Bagian acaknya adalah jumlah penarikan tanpa pengembalian dari blok-blok yang saling bebas. Menurut Hoeffding, fungsi pembangkit momennya tidak melebihi versi dengan pengembalian, jadi peluang menyimpang lebih dari $\lambda$ paling besar $2\exp(-2\lambda^2/(rR^2))$. Kejadian untuk $v$ hanya bergantung pada paling banyak $r$ blok. Setiap blok berisi $b$ titik yang masing-masing berada pada $r$ lingkungan, jadi kejadian itu bebas dari semua kejadian lain kecuali kurang dari $r^2b$. Lema lokal Lovász berlaku bila $2e(r^2b+1)\exp(-2\lambda^2/(rR^2))\le1$, dan itulah pilihan $\lambda$ pada rumus. Algoritma Moser dan Tardos mengacak ulang blok yang terlibat. $\square$

**Kedudukan.** Bersama akibat Teorema 1, sebaran terburuk pada graf $r$-teratur berorde $n\sqrt r$ sampai faktor $O(\sqrt{\log r})$. Penempatan acak biasa hanya memberi $O(n\sqrt{r\log n})$.

**Catatan (belum ditulis lengkap).** Untuk label $1,\dots,n$, membagi blok berukuran $2^k\ge\sqrt n$ menjadi pasangan pada setiap tingkat dan memakai batas Spencer pada setiap tingkat memberi $O(n\sqrt n)$. Jadi untuk $r=\Theta(n)$ faktor logaritmanya hilang. Hasil nomor 8 mungkin menghilangkannya untuk $r\ge\log^2n$; syaratnya untuk entri bertanda belum diperiksa.

### Teorema 3 (kesukaran menghampiri). Terbukti dengan mengutip sumber nomor 7, lolos telaah

*Ada konstanta $c>0$ sehingga, untuk graf dengan $n$ titik dan kekuatan $\pm1$ yang seimbang, NP-hard membedakan $s(G,a)=0$ dari $s(G,a)\ge c\sqrt n$.*

*Bukti.* Ambil matriks himpunan $M$ berukuran $O(N)\times N$ dari sumber nomor 7. Setiap baris dirangkap dua. Buat graf bipartit $H$ antara baris dan kolom, ambil dua salinan $H$, dan tambahkan dua titik terasing.

*Bila ada $x\in\{\pm1\}^N$ dengan $Mx=0$:* beri kolom salinan pertama $x$ dan salinan kedua $-x$; dua rangkapan setiap baris diberi tanda berlawanan; dua titik terasing diberi $+1$ dan $-1$. Banyak $+1$ dan $-1$ sama, dan semua jumlah lingkungan nol.

*Bila $\max|Mx|\ge c'\sqrt N$ untuk setiap $x$:* penempatan apa pun mewarnai kolom salinan pertama dengan suatu $x\in\{\pm1\}^N$, jadi ada baris dengan $|w|\ge c'\sqrt N$. Titik terasing memiliki $w=0$, sehingga sebarannya paling sedikit $c'\sqrt N$. Banyak titiknya $O(N)$. $\square$

**Kedudukan.** Urutannya cocok dengan batas atas $O(\sqrt n)$ untuk kekuatan $\pm1$ (pasangkan titik, lalu batas Spencer yang konstruktif). Graf pada bukti ini **tidak teratur**, dan titik terasing dipakai secara hakiki.

### Akibat 4. Terbukti, lolos telaah

*Pada konstruksi yang sama, $H$ memiliki pewarnaan dua warna dengan banyak tetangga merah dan biru sama di setiap titik tepat bila $M$ berdiskrepansi nol. Jadi masalah pewarnaan itu NP-lengkap, dengan konstruksi berukuran linear.*

### Lema 5 (pembulatan dengan jumlah kelas tepat). Terbukti, lolos telaah

Tulis $K$ untuk konstanta Komlós: vektor-vektor bernorma Euclid paling besar $1$ selalu dapat diberi tanda sehingga jumlahnya bernorma maksimum paling besar $K$. Sumber nomor 11 membuktikannya dengan $K=36$; sumber nomor 13 menyatakan $K<6.9013$.

*Misalkan $c_u$ vektor dengan $\|c_u\|_2\le1$, himpunan indeksnya dibagi menjadi kelas-kelas, dan $p_u\in[0,1]$ berjumlah bulat pada setiap kelas. Maka ada $x_u\in\{0,1\}$ dengan jumlah yang sama pada setiap kelas dan $\|\sum_u(x_u-p_u)c_u\|_\infty\le2K$.*

*Bukti.* Mula-mula semua $p_u$ kelipatan $2^{-k}$ dengan $k\ge1$. Pada setiap kelas, banyak $u$ yang $2^kp_u$-nya ganjil adalah genap, karena jumlah kelasnya bulat. Pasangkan indeks itu di dalam kelasnya. Untuk pasangan $(u,u')$ ganti $p_u$ dengan $p_u+\varepsilon2^{-k}$ dan $p_{u'}$ dengan $p_{u'}-\varepsilon2^{-k}$. Jumlah kelas tetap dan nilainya tetap di $[0,1]$. Vektor $c_u-c_{u'}$ bernorma paling besar $2$, jadi tanda yang baik menggeser jumlah paling besar $2K\cdot2^{-k}$. Sekarang semua nilainya kelipatan $2^{-(k-1)}$. Jumlahkan atas $k\ge1$ untuk memperoleh $2K$. Untuk $p$ sembarang, hampiri dengan bilangan diadik berjumlah kelas sama; banyak $x$ berhingga, jadi satu $x$ berlaku pada limitnya. $\square$

### Teorema 6 (batas atas tanpa logaritma; menjawab Q.1). Terbukti dengan mengutip Komlós, lolos telaah

*Untuk setiap graf berderajat terbesar $\Delta$ dan setiap $a$, ada penempatan dengan $|w_f(v)-\deg(v)\,\bar a|\le4KR\sqrt\Delta$ di setiap titik $v$. Khususnya, untuk setiap graf $r$-teratur, $s(G,a)\le8KR\sqrt r$.*

*Bukti.* Bagi kekuatan bertingkat menurut **nilai**, bukan menurut banyaknya. Pada taraf $\ell$, setiap kelas berisi kekuatan yang berurutan di dalam selang sepanjang $R2^{-\ell}$ dan sekelompok titik yang sama banyaknya. Setiap titik untuk sementara diberi rata-rata kelasnya. Pada taraf $0$ semua titik bernilai $\bar a$, jadi $w(v)=\deg(v)\bar a$.

Untuk turun satu taraf, belah selang setiap kelas $C$ di tengah. Misalkan $m_1$ dari $m$ kekuatannya jatuh di paruh atas, dan $D_C\le R2^{-\ell}$ adalah selisih rata-rata kedua paruh (nol bila salah satunya kosong). Pilih $m_1$ titik $C$ yang naik ke paruh atas. Titik $u\in C$ berubah nilai sebesar $(x_u-\frac{m_1}m)D_C$, jadi $w$ berubah sebesar $\sum_u(x_u-p_u)D_C\mathbf 1_{N(u)}$, dengan $p_u=\frac{m_1}m$. Norm setiap vektor itu paling besar $R2^{-\ell}\sqrt\Delta$. Lema 5, dengan kelas-kelas $C$, memberi perubahan paling besar $2KR2^{-\ell}\sqrt\Delta$ di setiap titik. Jumlah atas $\ell\ge0$ adalah $4KR\sqrt\Delta$. Prosesnya berakhir ketika setiap kelas bernilai tetap. $\square$

**Catatan.** Bila label dibelah menurut banyaknya, deret geometrinya hanya diperoleh untuk $1,\dots,n$. Belahan menurut nilai membuatnya berlaku untuk kekuatan sembarang. Bukti ini juga berlaku untuk hipergraf, dengan $\Delta$ sebagai banyak sisi terbesar yang memuat satu titik. Paling banyak $n-1$ taraf memuat belahan sejati, jadi algoritma Komlós polinomial (sumber nomor 12 dan 13) memberi algoritma polinomial dengan orde yang sama; ketelitian bilangan diadiknya belum ditulis rinci.

**Yang tidak dapat dihindari.** Untuk $a=\pm1$ seimbang dan $G$ graf insidensi hipergraf $r$-teratur $r$-seragam, $s(G,a)$ membatasi diskrepansi hipergraf itu dari atas, karena jumlah semua $w$ nol. Jadi batas $O(R\sqrt r)$ untuk semua $r$ memang setara dengan konjektur Beck dan Fiala pada kelas teratur seragam. Hasil 2026 tentang Komlós benar-benar diperlukan.

### Proposisi 7 (batas bawah untuk semua derajat). Terbukti, lolos telaah

*Ada konstanta $c>0$ sehingga untuk setiap $r\ge1$ ada graf $r$-teratur dengan $n$ sembarang besar dan $s(G)\ge cn\sqrt r$. Untuk $r\to\infty$ konstantanya dapat dibuat mendekati $\frac1{\sqrt3}$.*

*Bukti.* Untuk $r$ besar ambil bilangan prima $q$ terbesar dengan $q+1\le r$; maka $t=r-q-1=O(r^{0.525})$ menurut Baker, Harman, dan Pintz. Misalkan $D\subset\mathbb Z_v$ himpunan selisih Singer, $v=q^2+q+1$, $|D|=q+1$. Semua koefisien Fourier taktrivialnya bermodulus $\sqrt q$. Pilih $S\subset\mathbb Z_v\setminus D$ acak berukuran $t$. Harapan koefisiennya bermodulus $O(t\sqrt q/q^2)$. Menurut Hoeffding untuk penarikan tanpa pengembalian, dan karena hanya ada $v$ koefisien, ada $S$ yang semua koefisien taktrivialnya $O(\sqrt{t\log v})=o(\sqrt q)$. Graf bipartit $i\sim i+d$, $d\in D\cup S$, teratur berderajat $r$, dan nilai eigennya $\pm r$ serta $\pm|\widehat{1_{D\cup S}}|\ge(1-o(1))\sqrt r$. Gunakan Teorema 1 pada gabungan salinannya. Untuk $r$ yang terbatas pakai gabungan $K_{r+1}$, yang memiliki $\sigma=1$. $\square$

**Kedudukan.** Teorema 6 dan Proposisi 7 menentukan orde kasus terburuk: $\max_Gs(G)=\Theta(n\sqrt r)$ untuk **setiap** $r$ (dengan $n$ sembarang besar). Celah Teorema 2 tertutup, dan kekurangan pada Akibat Teorema 1, yang hanya berlaku bila $r-1$ pangkat prima, juga tertutup.

### Teorema 8 (kesukaran pada graf teratur; menjawab Q.2). Terbukti dengan mengutip sumber nomor 7 dan 14, lolos telaah

*Ada konstanta $c>0$ dan $T$ sehingga untuk setiap $r=T2^{k-1}$, $k\ge1$, berlaku: pada graf bipartit $r$-teratur dengan kekuatan $\pm1$ yang seimbang, NP-hard membedakan $s(G,a)=0$ dari $s(G,a)\ge c\sqrt r$. Di sini $k$ boleh tetap atau tumbuh sampai $r=\Theta(n)$; pada kasus terakhir celahnya $c'\sqrt n$.*

*Bukti.* **Asal.** Masalah 2-2 Set Splitting: himpunan berukuran $4$, setiap unsur termuat di paling banyak $b$ himpunan. NP-hard membedakan "semua himpunan dapat dibelah 2-2" dari "setiap pewarnaan gagal pada sedikitnya bagian $\varphi$ dari himpunannya".

**Langkah 1, himpunan berukuran $T$.** Warnai himpunan asal dengan $c_1\le4b$ kelas yang anggotanya saling lepas. Pilih $T$ kelipatan $4$ dengan $c_1+\frac T4+1\le T$. Untuk setiap himpunan asal $S$ tambahkan unsur baru $F$ ($T-4$ unsur) dan $E=E_1\cup\dots\cup E_{T/4}$ (masing-masing $4$ unsur). Buat himpunan berukuran $T$: $S\cup F$, $F\cup E_i$ untuk setiap $i$, dan $E$. Bila semuanya seimbang, menjumlahkan $F\cup E_i$ lalu mengurangi $E$ memberi $F$ seimbang, jadi $S$ seimbang. Dengan demikian setiap kegagalan $S$ menghasilkan sedikitnya satu kegagalan pada himpunan milik $S$ sendiri. Himpunan $S\cup F$ memakai $c_1$ kelas tadi, setiap $i$ mendapat satu kelas, dan $E$ satu kelas.

**Langkah 2, partisi penuh.** Ambil dua salinan, $u$ dan $u'$, yang kelak berlawanan warna. Pada setiap kelas, unsur yang belum tertutup dikelompokkan menjadi himpunan boneka yang terdiri dari $\frac T2$ pasangan $\{u,u'\}$. Setelah penambahan unsur terasing secukupnya, setiap kelas dari $T$ kelas itu menjadi partisi seluruh unsur, dan banyak himpunan per kelas kelipatan $q=2^k-1$. Banyak unsur $n_0$ hanya berlipat konstan selama $2^k=O(n_0)$.

**Langkah 3, rancangan setangkup.** Misalkan $N$ matriks insidensi $q\times q$ dengan jumlah baris dan kolom $2^{k-1}$ dan $N^{\mathsf T}N=2^{k-2}(I+J)$ (komplemen rancangan Hadamard; untuk $k=1$, $N=(1)$). Potong setiap kelas menjadi kelompok berisi $q$ himpunan. Setiap baris $N$ memberi satu baris $M$, yaitu gabungan himpunan yang dipilihnya. Matriks $M$ berentri $0/1$, berukuran $n_0\times n_0$, dan semua jumlah baris **dan** kolomnya $r=T2^{k-1}$. Graf $G$ ialah graf bipartit dengan matriks $M$.

**Kelengkapan.** Bila semua himpunan asal terbelah, warnai $F$, setiap $E_i$, dan pasangan boneka secara seimbang; maka $Mx=0$ dan $\sum x=0$. Pada titik baris, beri semua baris dari kelas ke-$j$ warna $(-1)^j$. Setiap kolom bertemu tepat $2^{k-1}$ baris dari setiap kelas, dan $T$ genap, jadi $M^{\mathsf T}y=0$ dan $\sum y=0$. Dengan demikian $s=0$.

**Kesahihan.** Karena $G$ teratur dan kekuatannya berjumlah nol, $\sum_vw(v)=0$, jadi $s\ge\max|w|\ge\max|Mx|$. Untuk satu kelompok dengan jumlah himpunan $z\in\mathbb Z^q$, $\|Nz\|^2\ge2^{k-2}\|z\|^2$. Semua entri $z$ genap, jadi setiap himpunan yang gagal menyumbang sedikitnya $4$, dan $n_0\max|Mx|^2\ge\|Mx\|^2\ge2^kV$, dengan $V$ banyak himpunan-$T$ yang gagal. Pada kasus tidak, $V=\Omega(n_0)$, jadi $\max|Mx|=\Omega(\sqrt{2^k})=\Omega(\sqrt r)$. $\square$

**Kedudukan.** Teorema 6 selalu menjamin $O(\sqrt r)$ untuk kekuatan $\pm1$. Jadi jaminan aditif itu tidak dapat diperbaiki lebih dari konstanta oleh algoritma polinomial, kecuali $\mathrm P=\mathrm{NP}$, bahkan bila sebaran nol dapat dicapai. Teorema 3 kini hanya kasus khusus yang lebih lemah.

### Akibat 9. Terbukti, lolos telaah

1. *Pewarnaan dua warna dengan banyak tetangga merah dan biru sama di setiap titik tetap NP-lengkap pada graf bipartit $r$-teratur untuk suatu $r$ tetap.* Ini Teorema 8 dengan $k=1$. Bukti sumber nomor 9 memakai graf yang tidak teratur.
2. *Untuk setiap $C$, meminimumkan sebaran pada graf teratur dengan kekuatan bulat positif yang **semuanya berbeda** dan berukuran polinomial tidak dapat dihampiri dalam faktor $n^C$, kecuali $\mathrm P=\mathrm{NP}$.* Pada graf Teorema 8 dengan $2m$ titik pakai $\pm(L+j)$, $1\le j\le m$. Pada kasus ya, sebarannya paling besar $2rm$. Pada kasus tidak, sebarannya paling sedikit $cL\sqrt r-rm$. Ambil $L$ polinomial yang cukup besar, lalu geser semua kekuatan; pada graf teratur geseran tidak mengubah sebaran.

### Teorema 10 (kesukaran untuk semua derajat yang besar). Terbukti, lolos telaah

*Ada konstanta $c>0$, $r_0$, dan $\gamma>0$ sehingga untuk setiap $r\ge r_0$, tetap ataupun tumbuh sampai $\gamma n$, berlaku pada graf bipartit $r$-teratur dengan kekuatan $\pm1$ yang seimbang:*

- *bila $r$ genap, NP-hard membedakan $s(G,a)=0$ dari $s(G,a)\ge c\sqrt r$;*
- *bila $r$ ganjil, NP-hard membedakan $s(G,a)=2$ dari $s(G,a)\ge c\sqrt r$. Nilai $2$ adalah yang terkecil yang mungkin, karena semua $w$ ganjil dan berjumlah nol.*

*Bukti.* Tulis $r=T\ell+t$ dengan $T$ dari Teorema 8 dan $0\le t<T$.

**Langkah 1, pengganti rancangan Hadamard.** Untuk setiap $\ell$ yang cukup besar dibuat matriks sirkulan $0/1$ $N$ berukuran $q\times q$, $q\le2\ell+1$, dengan jumlah baris dan kolom $\ell$ dan nilai singular terkecil sedikitnya $c_1\sqrt\ell$. Ambil bilangan prima terbesar $q\le2\ell+1$ dan $D$ himpunan residu kuadratik taknol. Koefisien Fourier taktrivial $D$ bermodulus sedikitnya $\frac{\sqrt q-1}2$. Kekurangannya, $\tau=\ell-\frac{q-1}2=O(\ell^{0.525})$, diisi himpunan $S$ di luar $D$ yang dipilih satu per satu. Setiap kali, pilih $s$ yang meminimumkan $\Phi=\sum_{a\ne0}\sum_{\omega\in\{\pm1,\pm i\}}\exp(\lambda\,\mathrm{Re}\,\omega X(a))$, dengan $X$ jumlah karakter sementara. Rata-rata $e(as/q)$ atas calon yang tersisa bermodulus $\delta=O((\sqrt q+\tau)/q)$, jadi menurut lema Hoeffding ada pilihan yang memperbesar $\Phi$ paling banyak dengan faktor $\exp(\lambda\delta+\lambda^2/2)$. Dengan $\lambda=\sqrt{2\ln(4q)/\tau}$ diperoleh $|\hat S(a)|=O(\sqrt{\tau\log q}+\tau\delta)=o(\sqrt q)$. Pemilihannya deterministik dan polinomial.

**Langkah 2, bagian utama.** Ulangi Teorema 8 dengan $N$ ini. Hasilnya matriks $0/1$ $M$ berukuran $n_0\times n_0$ yang $T\ell$-teratur, dengan $n_0=O(m+r)$ dan $m$ banyak himpunan asal. Pada kasus tidak, $n_0\max|Mx|^2\ge c_1^2\ell\cdot4V$ dan $V=\Omega(n_0)$, jadi $\max|Mx|\ge c_2\sqrt r$.

**Langkah 3, bagian sisa.** Kolom sudah berpasangan $\{u,u'\}$ yang berlawanan warna pada kasus ya. Pasangkan pula baris ke-$i$ kelas $2j-1$ dengan baris ke-$i$ kelas $2j$, yang juga berlawanan warna. Tambahkan $\lfloor t/2\rfloor$ pencocokan sempurna antara pasangan baris dan pasangan kolom; setiap pasangan yang cocok mengisi blok $2\times2$ dengan satu. Setiap pasangan baris bertabrakan dengan paling banyak $2r$ pasangan kolom, dan sebaliknya, jadi pencocokannya ada menurut syarat Hall bila $n_0\ge8r+2t$. Bila $t$ ganjil, tambahkan satu pencocokan sempurna biasa di tempat kosong. Hasilnya matriks $0/1$ $M+M'$ yang $r$-teratur.

**Kelengkapan.** Setiap blok $2\times2$ menyumbang nol pada kedua sisi. Jadi semua $w=0$ bila $r$ genap, dan semua $|w|=1$ bila $r$ ganjil.

**Kesahihan.** Setiap entri $M'x$ bermodulus paling besar $t<T$, suatu **konstanta**. Jadi $\max|(M+M')x|\ge c_2\sqrt r-T\ge\frac{c_2}2\sqrt r$ bila $r\ge r_0$, dan $s\ge\max|w|$ seperti pada Teorema 8. $\square$

**Kedudukan.** Pertanyaan tentang derajat pada Teorema 8 terjawab. Akibatnya, pewarnaan dengan banyak tetangga merah dan biru sama NP-lengkap pada graf bipartit $r$-teratur untuk **setiap** $r$ genap yang cukup besar, dan mustahil untuk $r$ ganjil. Akibat 9 bagian 2 juga berlaku untuk setiap $r$ genap seperti itu.

### Teorema 11 (konstanta yang jauh lebih kecil). Terbukti dengan mengutip Komlós, lolos telaah

1. *Untuk setiap graf $r$-teratur dengan label $1,\dots,n$, $s(G)\le\sqrt2\,K\sqrt r\,(n+\frac12\log_2n)$. Dengan $K<6.9013$ konstantanya paling besar $9.77$, bukan lagi $55.2$. Penempatannya memerlukan paling banyak $\log_2n$ kali algoritma Komlós.*
2. *Untuk kekuatan sembarang, $s(G,a)\le4\sqrt2\,KR\sqrt r$, dengan konstanta paling besar $39.1$.*

*Bukti.* Dua titik $u,v$ yang dipasangkan selalu berada di kelas yang sama, jadi vektornya $\mathbf 1_{N(u)}-\mathbf 1_{N(v)}$. Entrinya $0,\pm1$ dengan paling banyak $2r$ entri taknol, sehingga normnya paling besar $\sqrt{2r}$, bukan $2\sqrt r$. Ini langsung memberi butir 2 dari bukti Teorema 6.

Untuk butir 1 pembulatan pecahan tidak diperlukan. Semua kelas pada satu taraf berisi $m$ label berurutan dengan $m$ yang sama. Bila $m$ ganjil, satu titik langsung menerima label tengah, yang sama dengan rata-rata kelas, jadi nilainya tidak berubah. Titik yang tersisa dipasangkan; satu anggota setiap pasangan naik ke paruh atas dan yang lain turun. Nilainya berubah sebesar $\pm\frac12\lceil\frac m2\rceil\le\frac{m+1}4$. Kelas berikutnya berisi $\lfloor\frac m2\rfloor$ label. Jumlah perubahan atas semua taraf paling besar $\frac n2+\frac14\log_2n$, jadi $|w(v)-r\frac{n+1}2|\le K\sqrt{2r}(\frac n2+\frac14\log_2n)$. $\square$

**Kedudukan.** Butir 1 sekaligus menghapus soal ketelitian bilangan diadik untuk label $1,\dots,n$: setiap taraf hanya satu pemanggilan algoritma penanda.

### Teorema 12 (kesukaran untuk label $1,\dots,n$ pada graf umum). Terbukti dengan mengutip RN3DM, lolos telaah

*Menentukan apakah suatu graf memiliki pelabelan ajaib jarak, yaitu $s(G)=0$ untuk label $1,\dots,n$, NP-lengkap. Ini tetap benar untuk graf bipartit terhubung. Akibatnya, pada graf umum $s(G)$ tidak dapat dihampiri dalam faktor berhingga apa pun, kecuali $\mathrm P=\mathrm{NP}$.*

Sumber nomor 2 mencantumkan kompleksitas untuk himpunan label $\{1,\dots,n\}$ sebagai pertanyaan terbuka nomor (3) pada bagian penutupnya. Teorema ini menjawabnya bila buktinya bertahan.

**Asal.** RN3DM (Yu, Hoogeveen, dan Lenstra, 2004; sumber nomor 21 dan 22), dalam bentuk setara: diberikan $\tau_1,\dots,\tau_n\in[2,2n]$ berjumlah $n(n+1)$, adakah dua permutasi $\lambda,\mu$ dengan $\lambda(j)+\mu(j)=\tau_j$? Masalah ini NP-lengkap kuat.

**Ukuran.** Tulis $T(m)=\frac{m(m+1)}2$. Pilih $D$ dan $N$ dengan $T(N)=2T(4D)$. Persamaan ini berbentuk Pell, $x^2-2y^2=-1$ dengan $x=2N+1$ dan $y=8D+1$. Penyelesaiannya tak hingga banyak dan perbandingan dua $D$ berurutan terbatas (misalnya $D=21,123$), jadi $D$ dapat dipilih sebesar polinomial yang diperlukan. Tulis $W=D(4D+1)$. Berlaku $N<2\cdot4D$.

**Graf.** Sisi kolom $C$ berisi $N-4D$ titik. Ambil $D$ himpunan $A_1,\dots,A_D\subset C$. Untuk setiap $i$ buat empat titik baris: dua bertetangga dengan $A_i$ dan dua dengan $C\setminus A_i$. Sisi baris $B$ berisi $4D$ titik, dan seluruhnya ada $N$ titik.

**Langkah 1, label baris terpaksa.** Misalkan $f$ bijeksi ke $\{1,\dots,N\}$ dengan semua jumlah lingkungan sama dengan $w$. Jumlahkan $f(u)f(v)$ atas semua sisi menurut kedua sisinya: $w\,f(C)=w\,f(B)$. Jadi $f(C)=f(B)=\frac12T(N)=T(4D)$. Karena $|B|=4D$, label $B$ tepat $\{1,\dots,4D\}$ dan label $C$ tepat $\{4D+1,\dots,N\}$. Selain itu $2w=f(A_i)+f(C\setminus A_i)=f(C)$, jadi $w=W$.

**Langkah 2, isi $C$.** Label yang dimaksud, berurutan mulai $4D+1$: $n$ label $X_0$, lalu $g$ label $F$, lalu $n$ label $Y_0$, lalu sisanya $Z$. Titik $F$ dan $Z$ dinamai menurut label yang dimaksud. Selain itu ada titik $x_j,y_j$ untuk $1\le j\le n$. Tulis $f_0$ untuk label yang dimaksud, $k=\lfloor\sqrt{4D+n}\rfloor$, dan $g=\max\{2k+4,2n\}$.

*Relasi.* Bila $P,Q\subset F$ saling lepas dan $f_0(P)=f_0(Q)$, pilih $T\subset Z$ dengan $f_0(T)=W-f_0(P)$ dan ambil $P\cup T$ serta $Q\cup T$ sebagai dua himpunan $A_i$. Pelabelan sah mana pun memenuhi $f(P)=f(Q)$. Himpunan $T$ ada karena $Z$ berisi label berurutan yang jumlahnya jauh di atas $W$, jadi semua jumlah di sekitar $W$ tercapai.

Tulis $F=\{b+1,\dots,b+g\}$, $b=4D+n$. Himpunan yang dipakai:

1. $\{b+i,b+i+3\}$ dan $\{b+i+1,b+i+2\}$ untuk $1\le i\le g-3$, serta $\{b+1,b+5\}$ dan $\{b+2,b+4\}$. Polinomial ciri relasi pertama ialah $(1-x)^2(1+x)$, dan relasi terakhir membuang $(-1)^i$. Jadi $f$ afin pada $F$: $f(i)=\alpha i+\beta$.
2. $Q=\{b+1,\dots,b+k+1\}$ dan $P\subset\{b+k+2,\dots,b+g\}$ berukuran $k$ dengan $f_0(P)=f_0(Q)$. Himpunan $P$ ada: selisih $f_0(P)-f_0(Q)$ berawal dari $k^2-1-b\le0$ dan dapat dinaikkan satu demi satu sampai paling sedikit $k^2-1-b+3k\ge0$. Karena $|Q|=|P|+1$, diperoleh $\beta=0$.

   Dua label berurutan pada $F$ berselisih $\alpha$, jadi $\alpha$ bulat dan positif. Bila $\alpha\ge2$, labelnya melebihi $2\cdot4D>N$. Jadi $\alpha=1$ dan $f=f_0$ pada $F$.
3. $Z_1\cup F$ dan $Z_2\cup B_2$. Di sini $Z_1\subset Z$ dengan $f_0(Z_1)=W-f_0(F)$, $Z_2=Z\setminus Z_1$, dan $B_2$ berisi $n$ label terkecil dan $n$ label terbesar $F$. Karena $X_0\cup Y_0$ dan $B_2$ setangkup terhadap pusat yang sama, $f_0(B_2)=f_0(X_0)+f_0(Y_0)$, sehingga jumlah himpunan kedua juga $W$. Akibatnya $f(Z)=f(Z_1)+f(Z_2)=f_0(Z)$. Nilai itu ialah jumlah $|Z|$ label terbesar, jadi himpunan label $Z$ terpaksa tepat label teratas. Label yang tersisa bagi semua $x_j,y_j$ ialah $X_0\cup Y_0$.
4. Untuk setiap $j$: $Z_1\cup(F\setminus\{p_j,p_j'\})\cup\{x_j,y_j\}$, dengan $p_j,p_j'\in F$ berbeda dan $p_j+p_j'=8D+n+g+\tau_j$. Dibandingkan dengan $Z_1\cup F$, ini memaksa $f(x_j)+f(y_j)=8D+n+g+\tau_j$.

**Langkah 3, kesetaraan.** Dua label dari $X_0$ berjumlah kurang dari $8D+2n<8D+n+g+2$, dan dua label dari $Y_0$ berjumlah lebih dari $8D+2n+2g>8D+3n+g$ karena $g\ge2n$. Jadi setiap pasangan $x_j,y_j$ mengambil satu label dari masing-masing, yaitu $4D+\lambda$ dan $4D+n+g+\mu$ dengan $\lambda+\mu=\tau_j$. Itulah penyelesaian RN3DM. Sebaliknya, penyelesaian RN3DM memberi $f_0$ pada $C$ dengan semua jumlah baris $W$. Pada $B$, beri setiap dua titik kembar label $h$ dan $4D+1-h$. Setiap kolom bertetangga dengan tepat $D$ pasangan kembar, jadi jumlahnya $D(4D+1)=W$.

**Langkah 4, banyak himpunan.** Yang dipakai $2(g-3)+2+2+2+n$ himpunan, yaitu $O(\sqrt D+n)$. Untuk $D$ berorde $n^2$ yang cukup besar banyaknya tidak melebihi $D$. Kekurangannya diisi dengan mengulang satu himpunan. $\square$

**Kedudukan.** Graf ini jauh dari teratur, dan Langkah 1 memakai banyak titik yang berbeda pada kedua sisi. Pada graf teratur $n+1-f$ selalu ikut menjadi penyelesaian, sehingga label tidak dapat dipaksa dengan cara ini. Q.4 untuk graf teratur, yang bermakna bagi turnamen, tetap terbuka.

## Telaah Teorema 12 (2027-01-01 pukul 05.32 WIB, sesi penguji)

Sesi ini tidak menyusun Teorema 12. Setiap langkah diserang, dan pemecah kendala dijalankan pada model yang tidak mengandaikan pemaksaan apa pun di $C$.

- **Langkah 1 lolos.** $\sum_{uv\in E}f(u)f(v)$ dihitung dari sisi $B$ memberi $w\,f(B)$ dan dari sisi $C$ memberi $w\,f(C)$; $w>0$. Jadi $f(B)=\frac12T(N)=T(4D)$, dan $4D$ label berbeda berjumlah $T(4D)$ hanya bila labelnya $\{1,\dots,4D\}$. Persamaan Pell benar: $x^2-2y^2=-1$ dengan $x=2N+1$, $y=8D+1$ setara dengan $N(N+1)=2\cdot4D(4D+1)$. Syarat jumlah kolom tidak dipakai pada arah "sah $\Rightarrow$ RN3DM", jadi hanya membatasi lebih jauh.
- **Langkah 2 butir 1 lolos.** Rekurens $a_{i+3}=a_{i+2}+a_{i+1}-a_i$ berpolinomial ciri $(x-1)^2(x+1)$, jadi $a_i=\alpha i+\beta+\gamma(-1)^i$. Relasi $\{b+1,b+5\}$ lawan $\{b+2,b+4\}$ memberi $-2\gamma=2\gamma$, jadi $\gamma=0$.
- **Butir 2 lolos.** Parameter $f(x)=\alpha x+\beta$ memakai nilai label $x$, bukan indeks; dengan itu $f_0(P)=f_0(Q)$ dan $|Q|=|P|+1$ memang memberi $\beta=0$. Keberadaan $P$: selisih awal $k^2-1-b\le-1$ karena $k=\lfloor\sqrt b\rfloor$, dan rentang kenaikannya $k(g-2k-1)\ge3k$, sedangkan $b<(k+1)^2\le k^2+3k-1$ untuk $k\ge2$. $\alpha$ bulat karena label bulat, positif karena label positif, dan $\alpha\ge2$ memberi label $>2\cdot4D>N$.
- **Butir 3 lolos.** $X_0\cup Y_0$ dan $B_2$ berpusat sama di $\frac{8D+2n+g+1}2$; $B_2$ terdiri atas dua blok saling lepas karena $g\ge2n$.
- **Butir 4 dan Langkah 3 lolos.** $p+p'=2b+s$ dengan $s=g-n+\tau_j\in[g-n+2,g+n]$, dan $s\le2g-1$ karena $n<g$, jadi pasangan berbeda di $F$ ada. Ketaksamaan pemisah $X_0$ dan $Y_0$ diperiksa ulang: $8D+2n-1<8D+n+g+2$ dan $8D+2n+2g+3>8D+3n+g$.
- **Langkah 4 lolos, dengan catatan.** Banyak himpunan $2g+n$; cukup $D=\Theta(n)$, jadi syarat "$D$ berorde $n^2$" tidak perlu. $D$ yang memenuhi $y\equiv1\pmod 8$ muncul pada pola berperiode empat ($y=169,985,\dots$), jadi perbandingan dua $D$ yang dapat dipakai terbatas.
- **Dua rincian yang wajib ditulis di naskah.** (i) Keberadaan $T\subset Z$ dan $Z_1$ memerlukan lema jumlah bagian dari selang bilangan berurutan: untuk ukuran $s$ jumlahnya mengisi $[s\ell+\binom s2,\,sh-\binom s2]$ tanpa lubang, dan rentang ukuran berurutan bertumpang bila $s(h-\ell-s+1)\ge\ell$. Untuk ukuran kecil ada lubang, tetapi sasaran di sekitar $W\approx4D^2$ memerlukan $s\approx0.8D$, jauh di daerah yang bertumpang. (ii) Keterhubungan: setiap himpunan $A_i$ dan komplemennya tidak kosong karena jumlahnya $W=\frac12f(C)$; baris $Z_1\cup F$, $Z_2\cup B_2$, dan komplemen $Z_1\cup F$ menghubungkan semua kolom.
- **Bentuk RN3DM.** Bentuknya sama dengan definisi pada sumber nomor 22; $\tau_j\in[2,2n]$ tanpa kehilangan keumuman, jadi angka berukuran polinomial dan kesukaran kuat cukup.
- **Pemecah kendala.** Model kolom (Langkah 1 diandaikan karena terbukti dua baris): 204 titik kolom, label bijektif $\{4D+1,\dots,N\}$, dan 100 himpunan berbeda dengan jumlah $W$, untuk $n=4$, $D=123$. Kedua sasaran tanpa penyelesaian RN3DM terbukti tidak layak (14 sampai 26 detik). Dua sasaran yang layak memberi pelabelan yang bentuknya sesuai Langkah 2 dan 3. Dengan larangan bentuk (ada titik $F$ berlabel bukan $f_0$ atau titik $Z$ berlabel di luar $f_0(Z)$), model tidak layak. Model penuh 696 titik tanpa pengandaian apa pun tidak selesai dalam 600 detik.
- **Kontrol kepekaan tidak berhasil.** Membuang relasi $\{b+1,b+5\}$ atau relasi $Q=P$ lalu mencari pelabelan lain berakhir UNKNOWN dalam 200 detik. Jadi uji ini tidak menunjukkan bahwa kedua relasi itu diperlukan; keperluannya hanya dari argumen.
- **Pendahulu.** Pencarian ulang tidak menemukan bukti kesukaran untuk label $1,\dots,n$. Kenyataan bahwa soal ini terbuka didukung dua sumber baru: Ebrahem, Hoory, dan Kotlar menulis bahwa masalah partisi ekuitabel "mungkin NP-lengkap" tanpa bukti, dan sumber nomor 4 hanya menyimpulkan kesukaran untuk multihimpunan serta mencantumkan kompleksitas $p$-ajaib jarak sebagai Masalah 6. Slater (2016) tetap belum terbaca; risikonya kecil karena Gupta dkk. (2021) mengutipnya dan tetap mencantumkan label $1,\dots,n$ sebagai terbuka.
- **Keputusan.** Teorema 12 lolos. Akibat tak terhampirinya juga lolos: $s(G)$ bulat, jadi hampiran berfaktor berhingga mana pun memutuskan $s(G)=0$.

Sumber yang dibuka pada sesi ini:

26. [Ebrahem, Hoory, dan Kotlar, *An Infinite Family of Counterexamples to a Conjecture on Distance Magic Labeling*](https://arxiv.org/html/2401.00807v2): masalah partisi ekuitabel dari $\{1,\dots,n\}$ disebut mungkin NP-lengkap, tanpa bukti (Pertanyaan 7.3).
27. [Rozman dan Šparl, *Tetravalent Distance Magic Graphs of Small Order and an Infinite Family of Examples*](https://arxiv.org/html/2310.09033v2): pencarian komputer graf 4-teratur sampai orde 16; tidak membahas kompleksitas.
- Sumber nomor 4 dibuka ulang dua kali: kalimat kesukaran di pengantarnya hanya untuk multihimpunan (mengutip Slater dan Gupta dkk.), dan Masalah 6 menanyakan kompleksitas $p$-ajaib jarak.
- *Enumerating the Distance Magic Labelings of a Distance Magic Graph* (arXiv 2607.09393) gagal dibuka dua kali karena batas layanan pengambil halaman.

## Telaah Teorema 10 dan 11 (2026-12-30 pukul 17.32 WIB, sesi penguji)

- **Teorema 10, Langkah 1 lolos.** Calon yang tersisa ialah komplemen $D\cup S$, dan jumlah karakternya $-\hat D-\hat S$. Modulusnya paling besar $\frac{\sqrt q+1}2+\tau$, dibagi sekitar $\frac q2$ calon, sesuai $\delta$. Lema Hoeffding dipakai untuk peubah pada $[-1,1]$, jadi faktornya $\exp(\lambda\delta+\lambda^2/2)$. Dari keempat arah $\omega$ diperoleh modulus dengan tambahan faktor $\sqrt2$. Matriks sirkulan bersifat normal, jadi nilai singularnya modulus koefisien Fourier.
- **Langkah 2 lolos.** Banyak baris per kelas $n_0/T$, dan ada $T$ kelas. Kolom bertemu $\ell$ baris per kelas, jadi tanda $(-1)^j$ saling menghapus karena $T$ genap. Syarat $V=\Omega(n_0)$ memerlukan $r=O(m)$; itulah asal $\gamma$.
- **Langkah 3 lolos.** Dengan derajat paling besar $r$, setiap pasangan baris bertabrakan dengan paling banyak $2r$ pasangan kolom, dan sebaliknya. Setelah pencocokan sebelumnya dihitung, derajat minimum graf yang tersisa paling sedikit separuh, jadi pencocokan sempurna ada. Untuk $r$ ganjil semua $w$ ganjil dan berjumlah nol, jadi sebaran nol mustahil.
- **Teorema 11 lolos.** Untuk $m$ genap pergeserannya $\frac m4$, untuk $m$ ganjil $\frac{m+1}4$. Ukuran kelas pada taraf ke-$i$ paling besar $n2^{-i}$, jadi jumlahnya paling besar $\frac n2+\frac14\log_2n$. Butir 2: $K\sqrt{2r}\cdot2R$ per titik, lalu dua kali untuk sebaran.
- **Penjelasan yang wajib ditulis.** Konstanta $9.77$ hanya keberadaan. Algoritma deterministik polinomial pada sumber nomor 13 berkonstanta $37.54$, jadi konstanta algoritmisnya sekitar $53.1$.
- **Landasan Komlós.** Ada uraian mandiri baru oleh Hollom (sumber nomor 23) dengan konstanta $18\sqrt3$. Penulisnya menyebut bukti-bukti awal dibantu AI, jadi terbitan jurnal tetap perlu ditunggu.

## Gerbang (2026-12-30 pukul 17.32 WIB)

1. Empat sesi, dua di antaranya sesi penguji sebelum kurasi: terpenuhi.
2. Pencarian ulang dengan istilah lain (kesukaran pelabelan ajaib jarak, sigma labeling, turnamen handicap, diskrepansi dengan bijeksi, dan *nearly distance magic*) tidak menemukan pendahulu: terpenuhi, dengan catatan O'Neal dan Slater belum terbaca lengkap.
3. Hasil utama terbukti dan tidak langsung mengikuti teorema terbit. Batas atas paling dekat dengan akibat langsung; kesukaran teratur tidak: terpenuhi.
4. Kontribusi minimum tanpa Komlós: terpenuhi.
5. Langkah pertama jelas: terpenuhi.
6. Kelayakan artikel: terpenuhi, terutama lewat orde yang tepat bersama kesukarannya.

Tampil sebagai RS-0009. Teorema 12 tidak dimuat karena menunggu telaah.

**Kurasi 2027-01-01 pukul 05.32 WIB.** Teorema 12 ditelaah sesi yang berbeda dari penyusunnya (syarat 1), pendahulu dicari ulang dengan istilah lain tanpa hasil (syarat 2), buktinya tidak mengikuti langsung dari Gupta dkk. atau Slater untuk multihimpunan (syarat 3), dan menjawab pertanyaan terbuka yang tercatat (syarat 6). Teorema 12 dimuat pada RS-0009. Catatan risiko: Slater (2016) belum terbaca.

Sumber tambahan yang dibuka pada sesi 17.32 WIB (lewat ringkasan halaman):

21. [Yu, Hoogeveen, dan Lenstra (2004), *Minimizing Makespan in a Two-Machine Flow Shop with Delays and Unit-Time Operations is NP-Hard*](https://research-portal.uu.nl/en/publications/minimizing-makespan-in-a-two-machine-flow-shop-with-delays-and-un/) (abstrak): sumber kesukaran RN3DM.
22. [*Finite Pinwheel Scheduling: the k-Visits Problem*](https://arxiv.org/pdf/2507.11681): definisi RN3DM dan pernyataan NP-lengkap kuat, mengutip nomor 21.
23. [Hollom (2026), *Proving the Komlós Conjecture Slowly*](https://arxiv.org/pdf/2611.03427).
24. [*A Survey of Distance Magic Graphs*](https://digitalcommons.mtu.edu/cgi/viewcontent.cgi?article=1834&context=etds): masalah terbuka pada Bab 6 tidak menyebut kompleksitas menentukan pelabelan ajaib jarak.
25. [*Symmetric Numerical Three-Dimensional Matching* (2026)](https://arxiv.org/pdf/2608.01256) (sebagian) dan [*On the Complexity of Open Shop Scheduling with Time Lags*](https://arxiv.org/pdf/2107.08102): varian masalah asal, tidak dipakai.

Sumber nomor 2 dibuka ulang dua kali; pertanyaan terbuka nomor (3) dikutip dari sana. Sumber nomor 2 juga mengutip Slater, *It Is All Labeling* (2016), untuk kesukaran dengan himpunan label umum; buku itu belum dibaca.

## Telaah Lema 5 sampai Akibat 9 (2026-12-30 pukul 14.32 WIB, sesi penguji)

- **Lema 5 lolos.** Banyak entri ganjil per kelas genap karena $2^k$ kali jumlah kelas genap untuk $k\ge1$. Entri ganjil berada di dalam $(0,1)$, jadi tidak keluar selang. Limitnya sah karena hampiran diadik dengan jumlah kelas sama selalu ada dan banyak $x$ berhingga. **Pendahulu:** sumber nomor 17 sudah memberi pembulatan serupa untuk matroid dengan galat $O(\sqrt\Delta\log n)$; yang baru hanya hilangnya logaritma.
- **Teorema 6 lolos.** Selisih rata-rata kedua paruh paling besar panjang selang, dan pusat setiap kelas terjaga. Normnya ternyata dapat dirapatkan (Teorema 11).
- **Proposisi 7 lolos.** Harapan koefisien $S$ adalah $-t\hat D/|{\mathbb Z_v\setminus D}|$, sesuai catatan.
- **Teorema 8 lolos.** Yang diserang: (a) banyak kelas, $c_1\le4(b-1)+1$ dan $\frac{3T}4\ge c_1+1$ dapat dipenuhi; (b) pengisian, cukup $n_0$ kelipatan $Tq$; (c) $V=\Omega(n_0)$, benar setelah unsur yang tidak termuat di himpunan mana pun dibuang, sehingga banyak unsur asal paling besar $4m$. Butir (c) perlu ditulis pada naskah.
- **Akibat 9 lolos.** Pada butir 2, $s\ge\max|w|$ berlaku untuk kekuatan sebelum digeser karena jumlahnya nol.
- **Kedudukan Teorema 8 diperjelas.** Teorema 4.1 pada sumber nomor 7 sudah memuat celah $0$ lawan $\Omega(\sqrt t)$ untuk setiap $t$ di antara konstanta dan $O(N)$, bila setiap unsur berada di paling banyak $t$ himpunan. Yang baru pada Teorema 8 dan 10 adalah **keteraturan penuh pada kedua sisi**, kedua sisi yang seimbang sekaligus, dan semua derajat besar. Naskah tidak boleh mengaku menemukan celah akarnya.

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

- **Kesukaran untuk label $1,\dots,n$ lewat kerangka kaku (14.32 WIB).** Gagasannya: sebagian besar titik menjadi kerangka berindeks $i$, dan setiap himpunan kerangka berjumlah indeks nol. Bila hanya fungsi linear yang memenuhi semua himpunan itu secara hampiran, labelnya terpaksa mendekati $\pm i$. Label yang tersisa lalu berkumpul di dua jendela, di sekitar $w$ dan $-w$, dan meniru kekuatan $\pm1$. Hambatannya: pada graf teratur banyak persamaan sama dengan banyak titik. Himpunan acak memberi matriks persegi dengan banyak nilai singular kecil, dan hitungan kasar pada Q.3 menunjukkan bahwa penempatan lain yang hampir seimbang tetap ada. Himpunan geseran juga gagal karena fungsi ganjil yang mulus, misalnya $i^3$, hampir memenuhi semua persamaan. Yang diperlukan ialah matriks $0/1$ persegi yang teratur, yang intinya hanya fungsi linear dan nilai singular lainnya sedikitnya $c\sqrt r$. Keberadaannya belum diketahui. Uraian ini rancangan, bukan bukti.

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

| `uji_semua_derajat.py` | matriks $N$ pada Teorema 10, setiap $3\le\ell\le600$ | nilai singular terkecil dibagi $\sqrt\ell$: paling kecil $0.155$ ($\ell=7$), untuk $\ell\ge100$ paling kecil $0.339$, median $0.616$ |
| | reduksi Teorema 10 pada 24 instans terbelah acak, $T=4,8$, semua sisa $t$, $r$ dari $12$ sampai $39$ | matriks $0/1$ dan $r$-teratur; sebaran $0$ untuk $r$ genap dan $2$ untuk $r$ ganjil |
| | ketaksamaan energi dan batas $M'$ pada 1440 pewarnaan | tidak ada pelanggaran |
| | belahan Teorema 11, enam graf teratur acak, $64\le n\le512$, $4\le r\le20$, penyeimbang heuristik | penempatan selalu bijektif; sebaran $0.84$ sampai $0.96$ kali $n\sqrt r$ |
| | jumlah koefisien Teorema 11 untuk $n<20000$ | tidak melebihi $\frac12(n+\log_2n+1)$; batas teorema, $\frac n2+\frac14\log_2n$, sedikit lebih rapat dan hanya dibuktikan |

| `uji_label_berurutan.py` | reduksi Teorema 12, $n=2,3,4,5,8$, $D=123$, $N=696$ | graf bipartit terhubung; penyelesaian RN3DM memberi pelabelan bijektif dengan semua jumlah lingkungan $60639$ |
| | rank relasi pada $F$ | tepat $\lvert F\rvert-1=47$ (modulo bilangan prima) |
| | semua sasaran $\tau$ untuk $n=2,3,4$, atas semua penempatan label sisa | 23 terpenuhi dan 2 tidak, semuanya cocok dengan RN3DM |
| `uji_cpsat_kolom.py` | model kolom CP-SAT Teorema 12, $n=4$, $D=123$, 204 titik kolom, 100 himpunan | 2 sasaran tanpa penyelesaian: tidak layak; 2 sasaran layak: bentuk sesuai; larangan bentuk: tidak layak |
| `uji_cpsat_kontrol.py` | dua relasi pada $F$ dibuang | UNKNOWN dalam 200 detik; kepekaan tidak terbukti |

Pada Teorema 12 pemaksaan label $B$, $F$, dan $Z$ hanya dibuktikan; pelabelan lain pada graf 696 titik tidak dicari dengan pemecah kendala.

Uji Teorema 6 memakai penyeimbang heuristik, bukan algoritma Komlós terbit, jadi yang diperiksa adalah kerangka pembulatannya, bukan konstantanya. Instans kasus tidak yang sebenarnya tidak dibuat; yang diperiksa hanya ketaksamaan energinya.

Pencarian lokal hanya memberi batas atas. Rumus Teorema 2 melebihi batas sepele $rR$ untuk $r$ kecil; manfaatnya baru terasa untuk $r$ sekitar ratusan. Karena batasnya tidak pernah dilampaui, uji ini belum memeriksa bagian pengacakan ulang.

## Pertanyaan dan Dugaan

- **Q.1.** *Terjawab ya* (Teorema 6, lolos telaah).
- **Q.2.** *Terjawab ya* (Teorema 8, lolos telaah; semua derajat besar pada Teorema 10, lolos telaah).
- **Q.3.** Berapa sebaran graf teratur acak? Hitungan kasar momen pertama, $n!\cdot(\Delta/(n\sqrt r))^n\approx1$, menyarankan orde $\sqrt r$, tanpa faktor $n$. Ini heuristik, bukan dugaan yang sudah diuji; pencarian lokal belum mendekati nilai itu.
- **Q.5.** Konstanta terbaik: kini di antara $\frac1{\sqrt3}\approx0.577$ dan $\sqrt2K\approx9.76$ (dengan $K<6.9013$, Teorema 11) untuk $r$ besar.
- **Q.4.** Kesukaran untuk label $1,\dots,n$ (terbuka juga pada sumber nomor 2 untuk sebaran nol). *Untuk graf umum terjawab lewat Teorema 12 (lolos telaah 2027-01-01; sebelumnya menunggu telaah). Untuk graf teratur tetap terbuka.*

## Penilaian Jujur

- Teorema 1 berbukti beberapa baris. Nilainya terletak pada ketajaman ordenya bersama Teorema 2.
- Teorema 2 memakai alat baku. Pembagian blok berlangkah yang membuat batasnya bebas dari $n$ mungkin dinilai rutin oleh ahli diskrepansi.
- Teorema 3 cukup dekat dengan hasil yang dikutip. Versi graf teratur akan jauh lebih kuat.
- *(11.32 WIB)* Q.1 dan Q.2 terjawab, menunggu telaah. Gambaran utuhnya: orde terburuk $\Theta(R\sqrt r)$, algoritma polinomial yang mencapainya, dan bukti bahwa jaminan itu tidak dapat diperbaiki lebih dari konstanta.
- Keberatan yang tersisa: Teorema 6 adalah akibat pendek dari hasil Komlós 2026 yang masih pracetak. Belahan menurut nilai dan Lema 5 mungkin dinilai rutin. Sumbangan yang paling mandiri adalah Teorema 8. Nilai $r$ pada Teorema 8 terbatas pada $T2^{k-1}$.
- *(14.32 WIB)* Keterbatasan derajat itu hilang lewat Teorema 10. Celah akarnya sendiri sudah ada pada sumber nomor 7, jadi sumbangan Teorema 8 dan 10 adalah keteraturan. Hal terkuat yang masih kurang adalah kesukaran untuk label $1,\dots,n$.

## Rencana

1. *(Selesai)* Telaah Teorema 1 sampai 3.
2. *(Selesai, semuanya lolos)* Telaah Lema 5 sampai Akibat 9 pada sesi lain. **Titik keputusan:** bila Teorema 8 runtuh, kembali ke Teorema 3 dan turunkan klaimnya ke graf umum.
3. *(Selesai untuk label $1,\dots,n$ lewat Teorema 11)* Tulis versi algoritmis Teorema 6 dengan ketelitian diadik yang jelas dan konstanta dari algoritma terbit.
4. *(Selesai lewat Teorema 10, menunggu telaah)* Perluas Teorema 8 ke semua $r$ yang cukup besar, misalnya dengan mengganti $T$ (kelipatan $4$ lain) dan rancangan setangkup lain.
5. Algoritma praktis: pembulatan bertingkat lalu pencarian lokal dengan sertifikat spektral, dibandingkan dengan program bilangan bulat pada anggaran yang sama untuk rancangan turnamen nyata.
6. Q.3 untuk graf teratur acak sebagai bagian tambahan.
7. **Jalan mundur:** Teorema 1, Teorema 2 (tanpa Komlós), Proposisi 7, dan Teorema 8 tetap membentuk artikel walaupun landasan Komlós ditarik.

## Risiko

- Isi artikel O'Neal dan Slater belum terbaca; batas umum untuk graf teratur mungkin sudah ada di sana, walaupun kata kuncinya tidak menyebut spektrum.
- Teorema 6 bergantung pada pracetak 2026; buktinya sudah diperiksa dari halaman sumber, tetapi belum melewati penelaahan jurnal.
- Batas spektral lemah bila ada satu nilai eigen dekat nol, seperti pada graf teratur acak.

## Langkah Berikutnya

1. *(Selesai 2027-01-01, lolos)* Telaah Teorema 12. Teorema 12 dimuat pada RS-0009.
2. Cari celah hampiran yang lebih kuat atau versi yang mendekati teratur untuk Teorema 12.
3. Uji algoritma Teorema 11 pada rancangan turnamen nyata, dibandingkan dengan pencarian lokal dan program bilangan bulat.
4. Q.4 pada graf teratur: cari matriks teratur yang intinya hanya fungsi linear (lihat bagian Yang Tidak Berhasil).
