# L-004: Harga Ketersarangan Pewarnaan pada Potongan-$\alpha$ Graf Fuzzy

- **Asal:** Q.4 pada [L-003](L-003-harga-ketersarangan.md); gagasan baru
- **Bidang:** graf fuzzy, optimasi kombinatorial, algoritma hampiran
- **Tahap:** Tampil sebagai [RS-0004](../../ideas/RS-0004-harga-pewarnaan-berjenjang.md) (Teorema 1 sampai 14 lolos telaah)
- **Sesi:** 2026-12-25 pukul 05.32 WIB (penyusun); 2026-12-25 pukul 07.00 WIB (pembacaan Muñoz dkk. dan Lin dkk.); 2026-12-25 pukul 08.32 WIB (penguji); 2026-12-25 pukul 17.32 WIB (kurasi, penyusun Teorema 6); 2026-12-25 pukul 20.32 WIB (penguji Teorema 6, penyusun Teorema 7 dan 8); 2026-12-25 pukul 23.32 WIB (penguji Teorema 7 dan 8, penyusun Teorema 9); 2026-12-26 pukul 02.32 WIB (penguji Teorema 9, penyusun Teorema 10); 2026-12-26 pukul 05.32 WIB (kurasi, penguji Teorema 10, penyusun Proposisi 11); 2026-12-26 pukul 08.32 WIB (penguji Proposisi 11, penyusun Teorema 12 sampai 14); 2026-12-26 pukul 11.32 WIB (penguji Teorema 12 sampai 14)

## Masalah

Misalkan $\mu$ graf fuzzy dengan taraf $\alpha_1>\dots>\alpha_m$ dan potongan $G_1\subseteq\dots\subseteq G_m$ pada himpunan titik $V$ yang sama. Tulis $\chi_j=\chi(G_j)$. **Pewarnaan tersarang** adalah barisan pewarnaan sah $c_1,\dots,c_m$ dengan $c_j$ mewarnai $G_j$ dan setiap kelas warna $c_{j+1}$ termuat dalam satu kelas warna $c_j$. Tulis $k_j$ untuk banyak warna $c_j$. **Harga** graf fuzzy itu adalah nilai terkecil $\max_j k_j/\chi_j$.

Arti terapannya: jadwal ujian atau alokasi frekuensi yang disusun untuk tingkat konflik longgar dapat diperketat hanya dengan memecah slot, tanpa memindahkan peserta antarslot. Bilangan kromatik fuzzy yang lazim menghitung $\chi_j$ per potongan secara terpisah, sehingga solusi antartarafnya tidak perlu serasi.

Pertanyaan: seberapa besar harga itu, dan kapan harganya kecil?

## Literatur yang Dibuka (2026-12-25)

Semua dibaca lewat alat baca halaman, bukan naskah penuh baris demi baris.

- [Gong dan Zhang, Chromatic Number of Fuzzy Graphs](https://pdfs.semanticscholar.org/9b00/f3a47fe9556a1526066a97dedf0d737656a6.pdf): bilangan kromatik fuzzy sebagai maksimum $\chi$ atas potongan-$\alpha$; pewarnaan tiap potongan terpisah.
- [Coloring picture fuzzy graphs through their cuts and its computation (2021)](https://ijain.org/index.php/IJAIN/article/view/612) (hanya abstrak): pewarnaan lewat potongan; keserasian antarpotongan tidak disebut.
- [Arutyunova dan Röglin, The Price of Hierarchical Clustering (2022)](https://arxiv.org/pdf/2205.01417): harga hierarki untuk radius dan diameter di ruang metrik, dengan banyak klaster tetap dan ongkos yang dilonggarkan. Di sini ambangnya tetap dan banyak kelas yang dilonggarkan, tanpa ketaksamaan segitiga.
- [Clustering to the Fewest Clusters Under Intra-Cluster Dissimilarity Constraints (2021)](https://arxiv.org/pdf/2109.13644): klaster paling sedikit dengan diameter paling besar $T$ setara dengan pewarnaan graf komplemen; hanya satu ambang.
- [Trade-offs in Dynamic Coloring for Bipartite and General Graphs (2019)](https://arxiv.org/pdf/1909.07854): pertukaran banyak warna dan pewarnaan ulang. Pewarnaan baru tidak wajib memperhalus yang lama.
- [Backbone colorings (2007)](https://folk.uib.no/nmiff/articles/2007/2007c.pdf): pasangan graf $H\subseteq G$, tetapi hanya satu pewarnaan dengan jarak warna pada $H$.
- [Hierarchical and Modularly-Minimal Vertex Colorings (2020)](https://arxiv.org/pdf/2004.06340): "hierarkis" menurut dekomposisi modular satu graf, bukan barisan graf.
- [Coloring Chains for Compression with Uncertain Priors (2017)](https://arxiv.org/pdf/1707.03132): rantai himpunan sebagai titik graf; objeknya lain.
- [A Resolution of the de Bruijn–Erdős Consecutive-Gap Problem (2026)](https://arxiv.org/pdf/2609.07196): pembagian lingkaran bertahap; kemungkinan alat untuk Q.1, bukan pendahulu.

- [Muñoz, Ortuño, Ramírez, Yáñez, Coloring Fuzzy Graphs (Omega 33(3), 2005)](https://doi.org/10.1016/j.omega.2004.04.006) (naskah lengkap dari pemilik; Bagian 1, 2, dan 4 dibaca, Bagian 3 sebagian): rujukan dasar. Bilangan kromatik fuzzy dibentuk dari $\chi_\alpha$ setiap potongan, dan setiap potongan boleh diwarnai dengan algoritma apa pun secara terpisah. Keserasian antarpotongan tidak disyaratkan. Pendekatan kedua, pewarnaan-$(d,f)$, memakai satu pewarnaan dengan jarak warna.
- [Lin dkk., A General Approach for Incremental Approximation and Hierarchical Clustering (2010)](https://doi.org/10.1137/070698257) (naskah lengkap dari pemilik; Bagian 1, 2, 3.4, dan 6 dibaca): kerangka rantai solusi pada poset, termasuk urutan penghalusan untuk klaster. Pewarnaan tidak dibahas pada bagian yang dibaca.

**Contoh motivasi dari Muñoz dkk.** Pada Tabel 1 mereka (lampu lalu lintas), pewarnaan taraf $l$ adalah $\{AB,AD\},\{CB,CD\},\{DB\}$, sedangkan taraf $m$ adalah $\{AB,CB,DB\},\{CD\},\{AD\}$. Kelas $\{CB,CD\}$ pada taraf yang lebih padat terbelah pada taraf yang lebih jarang. Jadi pewarnaan pada contoh asalnya sendiri tidak tersarang.

**Kaitan dengan kerangka Lin dkk.** Pewarnaan tersarang adalah rantai pada poset penghalusan, dengan manfaat berupa taraf tertinggi yang terwarnai sah. Bila pewarnaan memiliki augmentasi-$(\gamma,\delta)$ dengan konstanta tetap, harganya paling besar $4\gamma\delta$. Teorema 1 (sudah pada $m=2$) menunjukkan harganya tak terbatas. Jadi sifat augmentasi itu tidak berlaku untuk pewarnaan. Ini cara yang baik untuk menempatkan hasilnya pada literatur.

**Celah.** Pada artikel yang diperiksa, pewarnaan semua potongan yang saling memperhalus, beserta batas rasionya, belum dibahas.

## Hasil (Teorema 1 sampai 5 lolos telaah 2026-12-25 pukul 08.32 WIB)

### Teorema 1 (harga umum untuk $m$ taraf)

Harga setiap graf fuzzy dengan $m$ taraf paling besar $\chi_m^{1-1/m}$. Untuk $m$ tetap orde ini tajam: untuk setiap $a\ge2$ ada graf fuzzy dengan $\chi_j=a^j$ dan harga paling sedikit $a^{m-1}/m^{m+1}=\chi_m^{1-1/m}/m^{m+1}$.

*Bukti batas atas.* Ambil $C_j$ pewarnaan optimum $G_j$ dan $\chi_0=1$. Untuk $0\le j<m$, pakai $C_j$ pada taraf $1,\dots,j$, dan perhalusan bersama $C_j\wedge C_m$ pada taraf $j+1,\dots,m$ ($C_0$ satu kelas). Pewarnaan graf yang lebih padat sah untuk graf yang lebih jarang, jadi barisan ini sah dan tersarang. Rasionya paling besar $\max\{\chi_j/\chi_1,\ \chi_j\chi_m/\chi_{j+1}\}$. Karena $\prod_{j=0}^{m-1}\chi_{j+1}/\chi_j=\chi_m$, ada $j$ dengan $\chi_{j+1}/\chi_j\ge\chi_m^{1/m}$. Suku kedua menjadi paling besar $\chi_m^{1-1/m}$. Suku pertama paling besar $\chi_j\le\chi_{j+1}\chi_m^{-1/m}\le\chi_m^{1-1/m}$. $\square$

*Bukti batas bawah.* Ambil $V=\prod_{i=1}^m[a^i]$. Pada $G_j$, titik $p$ dan $q$ bertetangga bila $p_i\ne q_i$ untuk semua $i\ge j$. Jelas $G_j\subseteq G_{j+1}$. Koordinat $p_j$ mewarnai $G_j$ dengan $a^j$ warna, dan $a^j$ titik yang semua koordinat ke-$i\ge j$-nya berbeda membentuk klik. Jadi $\chi_j=a^j$.

Misalkan ada pewarnaan tersarang dengan $k_j\le ra^j$. Setiap himpunan bebas $F$ pada $G_j$ dapat dipecah menjadi paling banyak $m$ *bintang*: tetapkan $q\in F$; setiap $p\in F$ memenuhi $p_i=q_i$ untuk suatu $i\ge j$. Pecah kelas taraf 1 menjadi bintang. Lalu, taraf demi taraf, iris setiap kelas dengan pecahan kelas induknya dan pecah menjadi bintang. Barisan tetap tersarang, banyak kelas taraf $j$ paling besar $m^jra^j\le m^mra^j$, dan setiap kelas taraf $j$ menetapkan suatu koordinat bertipe $i\in\{j,\dots,m\}$.

Beri $V$ ukuran seragam. Misalkan $B_j$ gabungan kelas taraf $j$ bertipe $m$ yang semua leluhurnya bertipe kurang dari $m$. Kelas pada $B_1$ berukuran paling besar $a^{-m}$. Untuk $j\ge2$, kelas pada $B_j$ juga menetapkan koordinat induknya, yang berindeks antara $j-1$ dan $m-1$, sehingga ukurannya paling besar $a^{-m-(j-1)}$. Dalam kedua kasus ukuran $B_j$ paling besar $m^mra^{j}a^{-m-j+1}=m^mra^{1-m}$. Kelas taraf $m$ semuanya bertipe $m$, jadi $B_1\cup\dots\cup B_m=V$. Maka $1\le m\cdot m^mra^{1-m}$. $\square$

Berbeda dengan selimut titik pada L-003, yang harganya di bawah 2 untuk setiap $m$, harga pewarnaan tumbuh seperti pangkat dari $\chi_m$.

### Teorema 2 (dua taraf, eksak)

Misalkan $\chi_1=a$ dan $\chi_2=n$ dengan $2\le a\le n$. Untuk setiap $0\le t<n-a$ selalu ada pewarnaan tersarang dengan $k_1\le a+t$ dan $k_2\le t+a(n-t)$; pilihan $k_1=k_2=n$ juga selalu ada. Ada graf fuzzy yang untuknya daftar ini tepat: bila $k_1=a+t<n$ maka $k_2\ge t+a(n-t)$.

Akibatnya harga terburuk untuk $(a,n)$ adalah
$$P_2(a,n)=\min\Big\{\frac na,\ \min_{0\le t<n-a}\max\Big(1+\frac ta,\ a-\frac{t(a-1)}n\Big)\Big\},$$
dan $\max_aP_2(a,n)=(\tfrac12+o(1))\sqrt n$.

*Bukti batas atas.* Pilih $t$ kelas $C_2$ dan jadikan masing-masing satu kelas pada kedua taraf. Titik lain memakai $C_1$ pada taraf 1 dan $C_1\wedge C_2$ pada taraf 2.

*Bukti ketajaman.* Ambil $V=[a]\times[n]$, $G_1$ menghubungkan titik yang kedua koordinatnya berbeda, dan $G_2$ menghubungkan titik yang koordinat keduanya berbeda. Himpunan bebas $G_1$ termuat dalam satu baris atau satu kolom, sedangkan himpunan bebas $G_2$ termuat dalam satu kolom. Misalkan $k_1<n$. Ada kolom tanpa kelas kolom. Setiap selnya berada pada kelas baris, jadi setiap baris memiliki kelas baris. Maka kelas kolom paling banyak $k_1-a=t$, dan sedikitnya $n-t$ kolom tidak memilikinya. Pada kolom seperti itu, $a$ selnya berada pada $a$ kelas taraf 1 yang berbeda, sehingga memerlukan $a$ kelas taraf 2. Kolom lain memerlukan sedikitnya satu. $\square$

*Asimtotik.* Kedua suku di dalam maksimum bertemu pada $t=\frac{an(a-1)}{n+a(a-1)}$. Dengan $a=c\sqrt n$, nilainya mendekati $\sqrt n\,c/(1+c^2)$, selalu di bawah $n/a=\sqrt n/c$, dan maksimumnya pada $c=1$.

### Teorema 3 (kesukaran)

Diberikan $G_1\subseteq G_2$ dengan $G_1$ sebuah pencocokan dan $G_2$ graf multipartit lengkap. Memutuskan apakah ada pewarnaan tersarang dengan $k_2=\chi_2$ dan $k_1\le3$ adalah NP-lengkap. Meminimumkan $k_1$ dengan syarat $k_2=\chi_2$ sesukar pewarnaan graf umum.

*Bukti.* Dari graf $H$ tanpa titik terasing, ganti setiap titik $v$ dengan bagian $P_v$ berukuran $\deg v$, dan setiap sisi $uv$ dengan satu sisi antara titik baru di $P_u$ dan $P_v$. Ini memberi pencocokan $G_1$. Ambil $G_2$ multipartit lengkap dengan bagian $P_v$. Bila $k_2=\chi_2=|V(H)|$, kelas taraf 2 haruslah bagian-bagian itu. Pewarnaan taraf 1 yang diperkasar darinya sah tepat bila ia pewarnaan sah $H$. $\square$

Kedua graf mudah diwarnai sendiri-sendiri, jadi kesukaran berasal dari syarat ketersarangan. Pada contoh ini $k_1=2$ dan $k_2\le2\chi_2$ selalu tercapai. Jadi teorema ini **tidak** menunjukkan bahwa harganya sukar dihampiri.

### Teorema 4 (relasi ekuivalensi fuzzy)

Bila $\mu$ relasi kesamaan max-min (setiap $G_j$ gabungan klik lepas), harganya kurang dari 2 untuk setiap $m$.

*Bukti.* Klaster antartaraf membentuk pohon. Beri titik nomor $\lambda(v)$ menurut urutan penelusuran pohon, sehingga setiap klaster pada setiap taraf berisi nomor berurutan. Ukuran klaster terbesar taraf $j$ adalah $\chi_j$. Ambil $N_j$ pangkat dua terkecil yang tidak kurang dari $\chi_j$ dan $c_j(v)=\lambda(v)\bmod N_j$. Pewarnaan ini sah, tersarang karena $N_j\mid N_{j+1}$, dan $N_j<2\chi_j$. $\square$

Bukti yang sama berlaku bila ada satu urutan titik sehingga setiap sisi $G_j$ menghubungkan titik berjarak urutan kurang dari $\chi_j$, misalnya titik pada garis dengan ambang jarak.

*Batas bawah.* Barisan ukuran $(2,3,6)$ memberi harga paling sedikit $7/6$. Bila tidak, $k=(2,3,6)$. Satu dari dua label taraf 1 terpecah menjadi $a,b$, dan yang lain tetap $c$. Klaster $3+3$ memaksa $a,b,c$ masing-masing pecah menjadi tepat dua, jadi $c$ hanya punya dua turunan. Klaster $2+2+2$ meminta $c$ dipakai tiga kali, padahal hanya dua yang tersedia.

### Teorema 5 (urutan bersama berderajat mundur kecil)

Misalkan ada satu urutan titik sehingga setiap titik memiliki paling banyak $d_j$ tetangga yang lebih awal pada $G_j$. Misalkan $s$ banyak nilai berbeda dari $\lfloor\log_2(d_j+1)\rfloor$. Maka ada pewarnaan tersarang dengan $k_j<4s(d_j+1)$ untuk semua $j$, dan pewarnaan itu diperoleh secara serakah.

*Bukti.* Tulis $e_j=\lfloor\log_2(d_j+1)\rfloor$, dan ambil $N_j$ pangkat dua terkecil yang tidak kurang dari $s2^{e_j+1}$. Maka $N_j\mid N_{j+1}$ dan $N_j<s2^{e_j+2}\le4s(d_j+1)$. Pilih label $\lambda(v)\in\mathbb Z_{N_m}$ menurut urutan; syaratnya $\lambda(v)\not\equiv\lambda(u)\pmod{N_j}$ untuk tetangga awal $u$ pada $G_j$. Taraf dengan $e_j$ sama memiliki modulus sama, dan syaratnya tercakup oleh taraf terbesar pada kelompok itu. Setiap kelompok melarang bagian label paling besar $d_j/N_j<2^{e_j+1}/(s2^{e_j+1})=1/s$. Ada $s$ kelompok, jadi selalu ada label yang tersisa. $\square$

**Akibat.** Karena $s\le\min\{m,1+\log_2(d_m+1)\}$:

1. Untuk setiap graf fuzzy, $k_j<4s(\Delta(G_j)+1)$ pada semua taraf sekaligus.
2. Bila semua $G_j$ kordal dengan urutan eliminasi sempurna yang sama, misalnya graf selang yang ujung kirinya tetap dan ujung kanannya memanjang, maka $d_j=\chi_j-1$ dan harganya $O(\min\{m,\log\chi_m\})$.
3. Untuk titik di ruang metrik berdimensi pengganda terbatas dengan sisi pada jarak paling besar $r_j$, harganya $O(\min\{m,\log\chi_m\})$. Bola berjari-jari $r_j$ tertutup oleh $O(1)$ himpunan berdiameter paling besar $r_j$, dan masing-masing berupa klik.

Jadi ada jurang antara harga berpangkat pada kasus umum dan harga logaritmik atau konstan pada kasus terstruktur.

### Teorema 6 (konstanta tepat untuk $m$ taraf). Lolos telaah 2026-12-25 pukul 20.32 WIB

*Tulis $P_m(N)$ untuk harga terbesar di antara graf fuzzy dengan $m$ taraf dan $\chi_m=N$. Untuk $m\ge2$ tetap dan $N\to\infty$,*
$$P_m(N)=\Big(\frac1m+o(1)\Big)N^{1-1/m}.$$

Ini menggantikan Teorema 1, yang batas atas dan bawahnya berselisih faktor $m^{m+1}$. Untuk $m=2$ hasilnya $\frac12\sqrt N$, sama dengan Teorema 2. Jadi Q.3 terjawab secara asimtotik.

**Batas bawah eksplisit.** *Konstruksi Teorema 1 ($V=\prod_{i=1}^m[a^i]$, $\chi_j=a^j$) memiliki harga paling sedikit*
$$\frac{a^{m-1}}{1+\sum_{j=2}^m\prod_{i=1}^{j-2}(1+a^{-i})}.$$

*Bukti.* Misalkan $k_j\le ra^j$ pada suatu pewarnaan tersarang. Beri setiap titik $v$ sebuah tipe $t_j(v)\in\{j,\dots,m\}$ pada setiap taraf dan riwayat $H_j(v)$, yaitu himpunan tipe yang pernah dimilikinya sampai taraf $j$.

- *Taraf 1.* Pada setiap kelas $X$ pilih $q\in X$. Setiap $p\in X$ memenuhi $p_i=q_i$ untuk suatu $i$; pilih satu sebagai $t_1(p)$.
- *Taraf $j\ge2$.* Bila $t_{j-1}(v)\ge j$, tipenya dipertahankan. Bila $t_{j-1}(v)=j-1$, tinjau irisan sel $v$ pada taraf $j-1$ dengan kelas taraf $j$-nya. Pilih $q$ di irisan itu, lalu beri setiap $p$ di sana tipe $i\ge j$ dengan $p_i=q_i$.

*Sel* taraf $j$ adalah himpunan titik dengan kelas taraf $j$ dan riwayat yang sama. Kelas taraf $j$ menentukan semua kelas leluhurnya, jadi untuk setiap kelas dan setiap riwayat ada paling banyak satu sel. Dengan induksi, semua koordinat yang tercantum pada riwayat bernilai tetap di dalam sel. Jadi ukuran sel berriwayat $H$ paling besar $a^{-\sum_{i\in H}i}$ dalam ukuran seragam pada $V$.

Pada taraf $m$ semua tipe sama dengan $m$. Misalkan $B_j$ himpunan titik yang pertama kali bertipe $m$ pada taraf $j$. Untuk $j=1$, ada paling banyak $k_1$ sel berukuran paling besar $a^{-m}$, jadi $\mu(B_1)\le ra^{1-m}$. Untuk $j\ge2$, tipe berganti pada taraf $j$ hanya bila tipe sebelumnya $j-1$, sehingga riwayatnya $I\cup\{j-1,m\}$ dengan $I\subseteq\{1,\dots,j-2\}$. Maka
$$\mu(B_j)\le ra^j\sum_{I}a^{-(j-1)-m-\sum_{i\in I}i}=ra^{1-m}\prod_{i=1}^{j-2}(1+a^{-i}).$$
Jumlah semua $\mu(B_j)$ sama dengan $1$, dan batas pada $r$ menyusul. $\square$

Hasil kali itu paling besar $e^{1/(a-1)}$, sehingga penyebutnya menuju $m$ bila $a\to\infty$. Untuk $N$ sembarang ambil $a=\lfloor N^{1/m}\rfloor$ dan tambahkan klik lepas $K_N$ yang hanya hadir pada taraf $m$. Karena $\chi_m$ berubah dari $a^m$ menjadi $N$ dengan $N/a^m\to1$, batas bawahnya hanya berubah dengan faktor $1+o(1)$.

**Batas atas (skema $m$ kelompok).** Misalkan $C_j$ pewarnaan optimum $G_j$ dan $C_0$ satu kelas. Bagi kelas-kelas $C_m$ menjadi kelompok berukuran $s_1,\dots,s_m$ dengan $\sum s_i=N$. Titik pada kelompok $i$ memakai $C_{i-1}$ pada taraf kurang dari $i$, dan $C_{i-1}\wedge C_m$ pada taraf $i$ ke atas. Warna antarkelompok dibedakan. Barisan ini sah karena $C_{i-1}$ mewarnai $G_l$ untuk $l\le i-1$, dan tersarang karena kelompok tidak berubah. Rasio pada taraf $l$ paling besar
$$\sum_{i\le l}\frac{s_i\chi_{i-1}}{\chi_l}+\sum_{i>l,\ s_i>0}\frac{\chi_{i-1}}{\chi_l}.$$

Tulis $x_i=\chi_i/\chi_{i-1}\ge1$ dengan $\chi_0=1$, sehingga $\prod x_i=N$. Ambil $L=N^{1/(4m)}$ dan $T=N^{1/m}/L$.

- *Semua $x_i\ge T$.* Ambil $R=N/\sum x_i$ dan $s_i\le Rx_i+1$. Ketaksamaan rata-rata memberi $R\le N^{1-1/m}/m$. Jumlah pertama paling besar $R\sum_{i\le l}\chi_i/\chi_l+m\le R(1+m/T)+m$. Pada jumlah kedua, $\chi_{i-1}/\chi_l=N/(x_1\cdots x_l\,x_i\cdots x_m)\le N/T^2=N^{1-3/(2m)}$. Jadi totalnya $(\frac1m+o(1))N^{1-1/m}$.
- *Ada $x_i<T$.* Hasil kali yang lain melebihi $N/T$, sehingga nilai terbesar $x_h\ge(N/T)^{1/(m-1)}=N^{1/m}L^{1/(m-1)}$. Pakai satu kelompok saja, $s_h=N$. Rasionya paling besar $\max\{\chi_{h-1},\,N/x_h\}$, dan $\chi_{h-1}\le N/x_h$. Jadi rasionya $o(N^{1-1/m})$. $\square$

**Uji (`harga_tajam_1_per_m.py`).** Nilai eksak kedua batas pada $\chi_j=a^j$, dibagi $a^{m-1}/m$: untuk $a=1000$ berada di antara $0.9994$ dan $1.005$ pada $m\le5$. Skema dibangun sungguhan pada $(a,m)\in\{(2,2),(3,2),(4,2),(2,3),(3,3)\}$; kesahan, ketersarangan, dan banyak kelasnya cocok. Argumen sel dijalankan pada 4300 pewarnaan tersarang acak tanpa pelanggaran batas $\mu(B_j)$. Pada barisan $\chi$ acak dengan $N=10^{18}$, rasio skema terhadap $N^{1-1/m}/m$ paling besar $1.0000$, $0.9998$, dan $0.9995$ untuk $m=2,3,4$. Untuk $(2,3)$ batas bawahnya $8/7$ dan skemanya memberi $3$, sejalan dengan hasil SAT $9/4\le P\le3$.

**Yang perlu diperiksa penguji.** (i) Klaim satu sel per pasangan kelas dan riwayat. (ii) Pergantian tipe hanya terjadi tepat setelah tipe $j-1$. (iii) Kasus $\chi_1=1$, yaitu $G_1$ tanpa sisi, pada batas atas. (iv) Klik tambahan untuk $N$ sembarang.

### Teorema 7 (batas profil). Lolos telaah 2026-12-25 pukul 23.32 WIB

*Misalkan $2\le n_1\le\dots\le n_m$ bilangan bulat dan $V=\prod_{i=1}^m[n_i]$. Pada $G_j$, titik $p$ dan $q$ bertetangga bila $p_i\ne q_i$ untuk semua $i\ge j$. Maka $\chi_j=n_j$. Misalkan pula untuk setiap $2\le j\le m$*
$$\textbf{(S)}\qquad\sum_{\substack{i\ne i'\\ j-1\le i,i'\le m-1}}\frac1{n_in_{i'}}\le\frac1{n_{j-1}}.$$
*Maka setiap pewarnaan berjenjang memenuhi*
$$n_m\le k_1+\sum_{j=2}^m\frac{k_j-k_{j-1}}{n_{j-1}},$$
*sehingga harganya paling sedikit $\displaystyle\frac{n_m}{n_1+\sum_{j=2}^m\big(\frac{n_j}{n_{j-1}}-1\big)}$.*

Syarat (S) selalu benar untuk $m=2$ (jumlahnya kosong) dan $m=3$ (karena $n_2\ge2$). Untuk $n_i=a^i$ dengan $a\ge3$ syarat ini juga benar untuk setiap $m$: ruas kirinya paling besar $\frac{2a^2}{(a-1)^2(a+1)}\,n_{j-1}^{-2}\le\frac98\,n_{j-1}^{-2}\le n_{j-1}^{-1}$.

*Bukti.* Nilai $\chi_j=n_j$: koordinat $p_j$ mewarnai $G_j$, dan $n_j$ titik yang semua koordinat ke-$i\ge j$-nya berbeda membentuk klik. Beri $V$ ukuran seragam $\mu$.

*Bagian utama.* Untuk kelas $Y$ dan $c\in[n_m]$ tulis $Y_c=\{p\in Y:p_m=c\}$. Pilih $c^*(Y)$ yang memaksimumkan $\mu(Y_c)$. Sebut $Y_{c^*(Y)}$ bagian utama $Y$.

*Lema.* *Untuk kelas $Y$ pada taraf $l\le m-1$ dan $c\ne c^*(Y)$ berlaku $\mu(Y_c)\le1/(n_mn_l)$.* Anggap $Y_c$ tak kosong.

- Bila ada $i\in[l,m-1]$ sehingga semua titik $Y_c$ sama pada koordinat $i$, dua koordinat tetap, jadi $\mu(Y_c)\le1/(n_mn_i)\le1/(n_mn_l)$.
- Bila tidak ada, tetapkan $z\in Y_c$, dan untuk setiap $i\in[l,m-1]$ pilih $z^{(i)}\in Y_c$ dengan $z^{(i)}_i\ne z_i$. Ambil $p$ pada bagian utama. Himpunan $Y$ bebas pada $G_l$ dan $p_m\ne c$, jadi $p_i=z_i$ untuk suatu $i\in[l,m-1]$. Demikian pula $p_{i'}=z^{(i)}_{i'}$ untuk suatu $i'\in[l,m-1]$, dan $i'\ne i$ karena $p_i=z_i\ne z^{(i)}_i$. Jadi bagian utama tertutup oleh himpunan yang menetapkan tiga koordinat $m,i,i'$, dan $\mu(Y_{c^*})\le\frac1{n_m}\sum_{i\ne i'}\frac1{n_in_{i'}}\le\frac1{n_mn_l}$ menurut (S). Karena $c^*$ memaksimumkan, $\mu(Y_c)$ juga demikian.

*Waktu lahir.* Tulis $X_l(v)$ untuk kelas taraf $l$ yang memuat $v$. Misalkan $b(v)$ taraf terkecil $j$ sehingga $v_m=c^*(X_l(v))$ untuk semua $l\ge j$. Nilai ini ada, karena kelas taraf $m$ hanya memiliki satu nilai koordinat ke-$m$. Misalkan $\mathcal N_j$ himpunan kelas taraf $j$ yang memuat titik dengan $b(v)=j$, dan $N_j=|\mathcal N_j|$.

*Massa.* Titik di $Z\in\mathcal N_j$ dengan $b=j$ semuanya memiliki $v_m=c^*(Z)$. Untuk $j=1$ massanya paling besar $1/n_m$. Untuk $j\ge2$ titik-titik itu berada pada bagian bukan utama dari induk $Z$, jadi menurut Lema massanya paling besar $1/(n_mn_{j-1})$.

*Banyaknya.* $\sum_{i\le l}N_i\le k_l$ untuk setiap $l$. Untuk setiap $Z\in\mathcal N_i$ dengan $i\le l$ pilih $v_Z\in Z$ dengan $b(v_Z)=i$, dan petakan $Z$ ke $X_l(v_Z)$. Pemetaan ini satu-satu. Misalkan $Z\in\mathcal N_i$ dan $Z'\in\mathcal N_{i'}$ dengan $i\le i'$ dipetakan ke kelas $W$ yang sama. Keduanya berwarna utama sama, $c=c^*(W)$. Bila $i=i'$, keduanya leluhur $W$ pada taraf $i$, jadi $Z=Z'$. Bila $i<i'$, leluhur $W$ pada taraf $i'-1\ge i$ berwarna utama $c$ karena $b(v_Z)=i$. Tetapi $b(v_{Z'})=i'$ menuntut warna utamanya bukan $c$. Kontradiksi.

*Penutup.* Dengan $w_1=1$ dan $w_j=1/n_{j-1}$, yang tidak naik, $n_m\le\sum_jN_jw_j$. Penjumlahan Abel dengan $\sum_{i\le l}N_i\le k_l$ memberi $\sum_jN_jw_j\le k_1+\sum_{j\ge2}(k_j-k_{j-1})w_j$. Ini batas pertama. Penjumlahan Abel yang sama dengan $\sum_{i\le l}N_i\le rn_l$ memberi batas pada harga $r$. $\square$

**Kecocokan dengan skema.** Skema $m$ kelompok pada Teorema 6 dengan $s_1=Rn_1$ dan $s_i=R(\frac{n_i}{n_{i-1}}-1)$ membuat jumlah pertamanya tepat $R$ pada setiap taraf, dengan $R=n_m/\big(n_1+\sum_{j\ge2}(\frac{n_j}{n_{j-1}}-1)\big)$. Ini **sama** dengan batas bawah di atas. Selisihnya hanya jumlah kedua dan pembulatan. Untuk $m=2$ batas bawahnya $n/(a+n/a-1)$, sejalan dengan Teorema 2. Batas bawah Teorema 6 juga mengikuti Teorema 7 dengan bukti yang lebih pendek.

### Teorema 8 (harga terburuk tanpa batas banyak taraf). Lolos telaah 2026-12-25 pukul 23.32 WIB

*Misalkan $P(N)$ supremum harga atas semua graf fuzzy dengan $\chi_m=N$ dan banyak taraf sembarang. Maka*
$$P(N)=(1+o(1))\frac N{\ln N}.$$

*Bukti batas atas.* Tetapkan $\delta\in(0,1]$.

1. *Pengelompokan taraf.* Dari taraf terendah, gabungkan taraf berurutan selama $\chi$-nya paling besar $1+\delta$ kali $\chi$ awal kelompok. Setiap taraf memakai pewarnaan taraf teratas kelompoknya. Ini hanya menambah faktor $1+\delta$. Misalkan $\chi_1<\dots<\chi_m=N$ nilai pada taraf teratas. Maka $\chi_{j+2}>(1+\delta)\chi_j$, sehingga jumlah semua $\chi_i$ yang tidak melebihi $x$ paling besar $K_\delta x$ dengan $K_\delta=2(1+\delta)/\delta$.
2. *Memotong kelompok atas.* Dengan $\chi_0=1$, misalkan $q$ indeks terbesar dengan $\chi_{q-1}\le N/\ln^2N$. Pakai hanya kelompok $1,\dots,q$ pada skema. Karena $q=m$ atau $\chi_q>N/\ln^2N$, dan karena $x-1\ge\ln x$,
$$R=\frac N{\chi_1+\sum_{i=2}^q(\chi_i/\chi_{i-1}-1)}\le\frac N{1+\ln\chi_q}\le\frac N{1+\ln N-2\ln\ln N}.$$
3. *Rasio pada taraf $l$.* Ambil $s_1\le R\chi_1+1$ dan $s_i\le R(\chi_i/\chi_{i-1}-1)+1$ dengan jumlah $N$. Jumlah pertama paling besar $R+1+K_\delta$. Jumlah kedua paling besar $\sum_{i\le q}\chi_{i-1}\le(1+K_\delta)N/\ln^2N$.

Jadi harganya paling besar $(1+\delta)(1+o_\delta(1))N/\ln N$. Ambil $N\to\infty$, lalu $\delta\to0$.

*Bukti batas bawah.* Tetapkan $\delta\in(0,1]$ dan $B\ge4\big(\frac{1+\delta}\delta\big)^2$. Ambil $n_{m-t}=\lceil N(1+\delta)^{-t}\rceil$ selama nilainya paling sedikit $B$. Karena $\sum_{i\ge l}1/n_i\le\frac{2(1+\delta)}{\delta}\cdot\frac1{n_l}$, ruas kiri (S) paling besar $\frac{4(1+\delta)^2}{\delta^2n_l^2}\le\frac1{n_l}$, jadi (S) berlaku. Penyebut pada Teorema 7 paling besar $n_1+\delta m+O_\delta(1)$ dengan $m\le1+\ln N/\ln(1+\delta)$ dan $n_1=O(B)$. Jadi $P(N)\ge(1-o_\delta(1))\frac{\ln(1+\delta)}\delta\cdot\frac N{\ln N}$. Ambil $N\to\infty$, lalu $\delta\to0$. $\square$

**Arti.** Batas sepele untuk harga ialah $N/\chi_1$, yaitu memakai $C_m$ pada semua taraf. Teorema 8 menunjukkan bahwa skema $m$ kelompok selalu menghemat faktor $\ln N$, berapa pun banyak tarafnya, dan penghematan itu tidak dapat diperbaiki pada kasus terburuk, termasuk konstantanya.

**Uji (`batas_profil.py`).**

- *Mode `sat`:* konstruksi profil $(2,3,3)$, $(2,2,3)$, $(2,3,4)$, $(2,2,4)$, $(2,3,5)$, $(3,3,4)$, serta $(2,2,2,3)$ dan $(2,2,2,2)$ yang tidak memenuhi (S). Semua vektor $k$ minimal yang layak dalam rentang $n_j\le k_j\le2n_m$ memenuhi ketaksamaan Teorema 7. Harga eksaknya berturut-turut $\frac32,\frac32,2,\frac74,\frac52,\frac43,\frac32,1$, sedangkan batas bawahnya $\frac65,\frac65,\frac{24}{17},\frac43,\frac{30}{19},\frac65,\frac65,1$. Jadi untuk ukuran kecil batas ini tidak tepat.
- *Mode `acak`:* 4010 rantai acak pada tujuh profil, termasuk yang sengaja dimulai dari bentuk Hilton–Milner (satu titik di luar bintang). Lema dan ketaksamaan Teorema 7 tidak dilanggar.
- *Mode `asimtotik`:* batas bawah dikali $\ln N/N$ ialah $0.562,\ 0.637,\ 0.692,\ 0.725$ untuk $N=10^6,10^{12},10^{24},10^{48}$. Skema pada profil acak terburuk memberi $1.695,\ 1.428,\ 1.142,\ 1.097$ (40 profil per $N$). Kekonvergenannya lambat, tetapi arahnya sesuai.
- Untuk $(a,m)=(2,3)$ batas bawahnya naik dari $8/7$ menjadi $2$, tetap sejalan dengan hasil SAT $9/4\le P\le3$.

**Yang perlu diperiksa penguji.** (i) Kasus kedua pada Lema, terutama $i'\ne i$ dan penggunaan (S). (ii) Pemetaan satu-satu pada bagian "Banyaknya". (iii) Penjumlahan Abel memerlukan $w_j$ tidak naik dan $k_j$ tidak turun; bila $k_j<k_{j-1}$, barisan itu bukan penghalusan. (iv) Pengelompokan taraf pada batas atas dan jumlah kedua untuk taraf $l\ge q$.

### Teorema 9 (rumus seragam untuk semua $m$; Dugaan 3). Lolos telaah 2026-12-26 pukul 02.32 WIB

*Tulis $T_m(N)=\dfrac N{1+m(N^{1/m}-1)}$. Bila $N\to\infty$, maka $P_m(N)=(1+o(1))\,T_m(N)$ seragam untuk **semua** $m\ge1$.*

Teorema 6 adalah kasus $m$ tetap, dan Teorema 8 adalah limit $m/\ln N\to\infty$. Di antaranya ada peralihan pada $m\asymp\ln N$: bila $m/\ln N\to c>0$, harga terburuknya $\sim\dfrac{1}{c(e^{1/c}-1)}\cdot\dfrac N{\ln N}$.

**Fakta awal.** (a) $p\mapsto p(y^{1/p}-1)$ tidak naik untuk $y>0$ dan limitnya $\ln y$. Jadi $T_m$ tidak turun terhadap $m$, $T_m\ge1$, dan $T_m\le N/(1+\ln N)$. (b) $P_m$ tidak turun terhadap $m$, karena taraf boleh diulang.

*Bukti batas atas.* Tetapkan $\delta\in(0,1]$ dan kelompokkan taraf seperti pada Teorema 8 dengan ongkos faktor $1+\delta$. Sisanya $\chi_1<\dots<\chi_\mu=N$ dengan $\mu\le m$, $\chi_{j+2}>(1+\delta)\chi_j$, dan $K=K_\delta$. Bila $\mu=1$, harganya paling besar $1+\delta$. Misalkan $\mu\ge2$, $a=N^{1/\mu}$, $D=1+\mu(a-1)$, $T=N/D\le T_m(N)$, dan $\varepsilon=1/\ln N$. Karena $\mu=O_\delta(\ln N)$, ada $c_\delta>0$ dengan $a\ge1+c_\delta$. Selain itu $T\ge T_2(N)\ge\frac12\sqrt N$, jadi $\varepsilon T\to\infty$.

1. *Pemotongan.* Misalkan $q\ge2$ indeks terbesar dengan $\chi_{q-1}/\chi_1\le\varepsilon T$. Pakai kelompok $1,\dots,q$ dengan $s_1\le R_q\chi_1+1$, $s_i\le R_q(x_i-1)+1$, $x_i=\chi_i/\chi_{i-1}$, dan $R_q=N/D_q$, $D_q=\chi_1+\sum_{i=2}^q(x_i-1)$. Jumlah pertama paling besar $R_q+1+K$. Jumlah kedua pada taraf $l\ge1$ paling besar $K\chi_{q-1}/\chi_l\le K\varepsilon T$. Keduanya $R_q+o_\delta(T)$. Syarat pemotongan memakai $\chi_{q-1}/\chi_1$, bukan $\chi_{q-1}$ seperti pada Teorema 8. Tanpa pembagian itu, kasus $\mu=2$ gagal.
2. *Bila $q=\mu$.* Rata-rata aritmetika dan geometri memberi $D_q=1+\sum_{i\le\mu}(x_i-1)\ge D$ dengan $x_1=\chi_1$, jadi $R_q\le T$.
3. *Bila $q<\mu$.* Maka $\mu\ge3$ dan $\prod_{i=2}^qx_i=\chi_q/\chi_1>\varepsilon T\ge\varepsilon a^{\mu-1}/\mu$, karena $D\le\mu a$. Banyak faktornya paling besar $\mu-2$. Menurut (a),
$$D_q\ge(\mu-2)(az-1),\qquad z=\Big(\frac{\varepsilon a}\mu\Big)^{1/(\mu-2)}.$$
   - $\mu\le\sqrt{\ln N}$: di sini $a\ge e^{\sqrt{\ln N}}$, jadi $\varepsilon a/\mu\to\infty$ dan $z\ge1$. Nisbah $D_q/D$ paling sedikit $(1-\frac2\mu)z-o(1)$. Untuk $\mu$ terbatas $z\to\infty$; untuk $\mu$ besar $1-\frac2\mu\to1$. Jadi $D_q\ge(1-o(1))D$.
   - $\mu>\sqrt{\ln N}$: di sini $\ln z\ge-\frac{\ln\mu+\ln\ln N}{\mu-2}\to0$. Karena $a\ge1+c_\delta$, $\frac{az-1}{a-1}\ge1-o_\delta(1)$. Selain itu $D\sim\mu(a-1)$, karena $D\ge1+\ln N$. Jadi $D_q\ge(1-o_\delta(1))D$.

Dengan demikian harganya paling besar $(1+\delta)(1+o_\delta(1))T_m(N)$, seragam terhadap $m$. Ambil $N\to\infty$, lalu $\delta\to0$. $\square$

*Bukti batas bawah.* Untuk $m=1$ kedua ruas sama dengan $1$. Tetapkan $C\ge2$, tulis $e^{1/C}=1+\delta$ dan $B=4\big(\frac{1+\delta}\delta\big)^2$. Misalkan $2\le m\le C\ln N$, sehingga $a=N^{1/m}\ge1+\delta$. Misalkan $i_0$ indeks terkecil dengan $a^{i_0}\ge B$; untuk $N$ besar $i_0\le m$. Pakai Teorema 7 dengan $n_i=\lceil a^i\rceil$ untuk $i_0\le i\le m$. Syarat (S) berlaku seperti pada Teorema 8. Karena $n_i/n_{i-1}\le a+a^{-(i-1)}$, penyebutnya paling besar $1+m(a-1)+O_C(1)$: bila $i_0=1$ suku pertamanya paling besar $a+1$, dan bila $i_0>1$ maka $a<B$ sehingga suku pertamanya $O_C(1)$. Karena $1+m(a-1)\ge1+\ln N$, diperoleh $P_m(N)\ge(1-o_C(1))T_m(N)$. Untuk $m>C\ln N$ pakai (b) dengan $m'=\lfloor C\ln N\rfloor$. Hasilnya paling sedikit $(1-o_C(1))\frac{1}{C(e^{1/C}-1)}\cdot\frac N{\ln N}$, sedangkan $T_m\le N/(1+\ln N)$. Ambil $N\to\infty$, lalu $C\to\infty$. $\square$

**Uji (`seragam_m.py seragam`).** Batas bawah Teorema 7 dibagi $T_m$ paling sedikit $0.999$ untuk semua $m\le\ln N$ yang dicoba pada $N=10^{12},10^{24},10^{48},10^{96}$. Skema terpotong pada 300 profil acak per pasangan $(N,m)$ memberi nisbah terhadap $T_m$ paling besar $1.31,\ 1.17,\ 1.10,\ 1.06$ untuk keempat $N$ itu; yang terburuk selalu pada $m$ sekitar $\ln N$. Nisbah turun menuju $1$ sesuai teorema, tetapi lambat. Pencuplikan ini bukan bukti batas atas.

**Yang perlu diperiksa penguji.** (i) Pemakaian (a) dengan banyak faktor $q-1\le\mu-2$. (ii) Keseragaman pada batas kedua kasus $\mu$. (iii) Jumlah kedua untuk $l<q$ dan pembulatan $s_i$. (iv) Pemilihan $i_0$ bila $a$ sedikit di bawah $B$.

### Teorema 10 (harga per profil; Dugaan 4). Lolos telaah 2026-12-26 pukul 05.32 WIB

*Untuk profil $2\le\chi_1\le\dots\le\chi_m=N$ tulis $P(\chi)$ untuk harga terburuk di antara graf fuzzy dengan profil itu, dan*
$$D(\chi)=\chi_1+\sum_{j=2}^m\Big(\frac{\chi_j}{\chi_{j-1}}-1\Big),\qquad \Phi(\chi)=\frac N{D(\chi)}.$$

1. *$P(\chi)\le25\,\Phi(\chi)$ untuk setiap profil.*
2. *$P(\chi)\ge(1-o(1))\,\Phi(\chi)$ bila $N\to\infty$, seragam untuk semua profil dan semua $m$.*
3. *$P(\chi)\le\big(1+\frac1{\chi_1}+o(1)\big)\Phi(\chi)$ bila $\Phi(\chi)\to\infty$, seragam untuk semua profil dan semua $m$.*

Jadi harga terburuk setiap profil diketahui sampai faktor $\frac32+o(1)$ bila $\Phi\to\infty$, dan faktor itu menuju $1$ bila $\chi_1\to\infty$. Dugaan 4 mengikuti dari butir 1 dan 2. Syarat (S) pada Teorema 7 tidak lagi diperlukan secara asimtotik.

**Fakta pendukung.** Semua $x_i\ge1$.

- (a) $\sum(x_i-1)\le\prod x_i-1$.
- (b) Membuang taraf selain taraf teratas tidak menurunkan $D$. Untuk taraf tengah pakai (a). Untuk taraf pertama, $\chi_2-\chi_1-\frac{\chi_2}{\chi_1}+1=(\chi_1-1)(\frac{\chi_2}{\chi_1}-1)\ge0$. Akibatnya $D\le N$ dan $\Phi\ge1$.
- (c) $D\ge1+\ln N$, karena $x-1\ge\ln x$.
- (d) *Pengelompokan.* Untuk $\delta\in(0,1]$, kelompokkan taraf seperti pada Teorema 8 dan ambil nilai teratasnya $n_1<\dots<n_\mu=N$. Maka $n_{i+2}>(1+\delta)n_i$, jumlah semua $n_i\le x$ paling besar $Kx$ dengan $K=2(1+\delta)/\delta$, dan $D(\chi)\le D(n)\le(1+\delta)D(\chi)$. Ketaksamaan kiri adalah (b). Untuk yang kanan, tulis nisbah dua nilai teratas berurutan sebagai $\rho w$, dengan $\rho$ lompatan ke awal kelompok berikutnya dan $w\le1+\delta$ nisbah di dalam kelompok. Maka $\rho w-1=(\rho-1)w+(w-1)\le(1+\delta)(\rho-1)+(1+\delta)\ln w$, dan $\ln w$ tidak melebihi jumlah $x-1$ di dalam kelompok itu. Suku pertama memenuhi $n_1\le(1+\delta)\chi_1$.

*Bukti butir 1.* Ambil $\delta=1$, jadi $K=4$. Tulis $x_i=n_i/n_{i-1}$, $D_q=n_1+\sum_{i=2}^q(x_i-1)$, dan $R_q=N/D_q$. Skema dengan kelompok $1,\dots,q$ memberi rasio paling besar $R_q+1+K+K\,n_{q-1}/n_1$ untuk $q\ge2$ (lihat Teorema 9), dan $R_1+1+K$ untuk $q=1$. Misalkan $q$ indeks terbesar dengan $q=1$ atau $n_{q-1}/n_1\le R_q$.

- Bila $q=\mu$, tulis $U=R_\mu=\Phi(n)$.
- Bila $q<\mu$, maka $n_q/n_1>R_{q+1}$. Tulis $U=\min\{R_q,\,n_q/n_1\}$. Kelompok $1,\dots,q$ atau $1,\dots,q+1$ memberi rasio paling besar $(1+K)(U+1)$. Dari (a), $\sum_{i>q}(x_i-1)\le N/n_q$. Jadi
$$D(n)\,U\le D_qR_q+\frac N{n_q}\cdot\frac{n_q}{n_1}=N\Big(1+\frac1{n_1}\Big).$$

Dalam kedua kasus $U\le\frac32\Phi(n)$. Pengelompokan menambah faktor $2$, sehingga $P(\chi)\le10(\frac32\Phi(n)+1)\le25\,\Phi(n)\le25\,\Phi(\chi)$. $\square$

*Bukti butir 2.* Tetapkan $\delta$ dan $B=K^2+2K$. Dari $n_1<\dots<n_\mu$ pada (d), buang semua nilai di bawah $B$ kecuali yang terbesar, sebut $v$ bila ada. Pembuangan ini menaikkan $D$ paling besar $B$. Sisanya memenuhi (S):

- untuk $n_l\ge B$, ruas kirinya paling besar $K^2/n_l^2\le1/n_l$;
- untuk $n_l=v$, ruas kirinya paling besar $\frac2v\cdot\frac K{n'}+\frac{K^2}{n'^2}\le\frac1v\cdot\frac{2K+K^2}B=\frac1v$, dengan $n'\ge B>v$ nilai berikutnya.

Teorema 7 memberi graf dengan subprofil itu dan harga paling sedikit $N/\big((1+\delta)D(\chi)+B\big)$. Taraf $l$ yang dibuang dilengkapi: $G_l$ adalah graf taraf terpilih terdekat di bawahnya (atau graf tanpa sisi) ditambah klik $K_{\chi_l}$ yang lepas, dengan klik-klik ini bersarang pada satu himpunan titik tambahan. Pembatasan pewarnaan ke taraf terpilih dan titik asal menunjukkan harganya tidak turun. Karena $D\ge1+\ln N$, diperoleh $P(\chi)\ge(1-o_\delta(1))\Phi(\chi)/(1+\delta)$. Ambil $N\to\infty$, lalu $\delta\to0$. $\square$

*Bukti butir 3.* Tetapkan $\delta$, pakai $n_1<\dots<n_\mu$ dari (d), dan tulis $D=D(n)$. Bila $\mu=1$ harganya paling besar $1+\delta$. Misalkan $\mu\ge2$, $U^*=(1+\frac1{n_1})\frac ND$, $\omega=\sqrt{\ln N}$, dan $\varepsilon=1/\omega$.

- *Kelompok murah:* $J=\{1\}\cup\{i\ge2:n_{i-1}\le\varepsilon n_1U^*\}=\{1,\dots,p\}$.
- *Satu kelompok mahal:* $i^*$ indeks terbesar dengan $n_{i^*-1}\le n_1U^*$. Pakai $I=J\cup\{i^*\}$ bila $i^*>p$ dan $x_{i^*}\ge\omega$; selain itu $I=J$. Tulis $h=n_{i^*-1}$ pada kasus pertama dan $h=0$ pada kasus kedua.

*Yang hilang.* Tulis $D_I=n_1+\sum_{i\in I,\,i\ge2}(x_i-1)$.

- Kelompok $i>i^*$: bila ada, $n_{i^*}>n_1U^*$, jadi menurut (a) jumlahnya kurang dari $\frac N{n_1U^*}=\frac D{n_1+1}$.
- Kelompok $p<i<i^*$: hasil kali $x_i$-nya $n_{i^*-1}/n_p<1/\varepsilon=\omega$, karena $n_p>\varepsilon n_1U^*$. Jumlahnya kurang dari $\omega$.
- Kelompok $i^*$ sendiri, bila dibuang: kurang dari $\omega$.

Jadi $D_I\ge\frac{n_1}{n_1+1}D-2\omega=(1-o(1))\frac{n_1}{n_1+1}D$, dan $N/D_I\le(1+o(1))U^*$.

*Ukuran kelompok.* Ambil $U=\max\{U^*,(N+h)/D_I\}$, $s_1\le Un_1-h+1$, dan $s_i\le U(x_i-1)+1$ untuk $i\in I$, $i\ge2$, dengan jumlah $N$. Ini mungkin karena $UD_I-h\ge N$ dan $h\le n_1U^*\le n_1U$. Bila $h>0$, maka $h\le N/x_{i^*}\le N/\omega$. Jadi $U\le(1+o(1))U^*$.

*Rasio pada taraf $l$.* Jumlah pertama paling besar $U-\frac h{n_l}+1+K$. Jumlah kedua paling besar $\frac h{n_l}+K\varepsilon U^*$ bila $l<i^*$, dan tanpa suku $h$ bila $l\ge i^*$. Suku $h$ saling menghapus. Jadi harganya paling besar $(1+\delta)\big[(1+o(1))U^*+1+K+K\varepsilon U^*\big]$. Karena $\Phi(n)\le\Phi(\chi)$ dan $n_1\ge\chi_1$, $U^*\le(1+\frac1{\chi_1})\Phi(\chi)$. Ambil $\Phi\to\infty$, lalu $\delta\to0$. $\square$

**Arti.** Teorema 6, 8, dan 9 hanya menyangkut profil terburuk. Teorema 10 memberi rumus tertutup untuk setiap profil. Skema kelompok yang hanya melihat $\chi_1,\dots,\chi_m$ optimal sampai faktor $1+1/\chi_1$ di antara semua cara yang jaminannya hanya bergantung pada profil. Bila pewarnaan optimum $C_j$ diketahui, skemanya berjalan dalam waktu polinomial. Harga satu graf tertentu tetap dapat jauh lebih kecil daripada $\Phi$ (Teorema 4 dan 5).

**Uji (`profil_terarah.py`).**

- *Mode `cari`:* pencarian mendaki memaksimumkan nisbah skema bulat terbaik (semua himpunan kelompok) terhadap $\Phi$, untuk $m=3,4,5$. Nisbah terbesar $1.501$ pada $N=10^4$, $1.499$ pada $10^8$, dan $1.4997$ pada $10^{16}$. Pada $N\le10^{16}$ hampir semua yang terburuk memiliki $\chi_1=2$ dan satu nilai dekat $3\Phi$, sesuai rumus $1+1/\chi_1$. Pada $N=10^{32}$ pencarian tidak menemukan daerah itu (nisbah terbesar $1.036$), jadi angka tersebut tidak menunjukkan apa-apa tentang maksimumnya.
- *Mode `banyak`:* 25 profil acak per pasangan untuk $m=8,15,30$ dan $N=10^{12},10^{24},10^{48}$; nisbah terbesar $1.369$.
- *Mode `bawah`:* ketaksamaan (d), jarak antarnilai, kenaikan $D$ paling besar $B$, dan syarat (S) setelah pembuangan diperiksa dengan bilangan pecahan eksak pada 4000 profil acak untuk setiap $\delta\in\{1,\frac12,\frac15\}$, tanpa pelanggaran. Kode memakai $B=K^2+2K$ seperti pada bukti. Ketaksamaan $U\le(1+\frac1{n_1})\Phi(n)$ pada butir 1 juga diperiksa pada 20000 profil acak.

**Yang perlu diperiksa penguji.** (i) Fakta (d), terutama ketaksamaan kanan. (ii) Pelengkapan taraf yang dibuang dengan klik bersarang, termasuk taraf dengan $\chi$ sama. (iii) Pada butir 3, kasus $i^*\le p$ dan penghapusan suku $h$. (iv) Urutan limit $\Phi\to\infty$ lalu $\delta\to0$, karena $K$ bergantung pada $\delta$.

### Proposisi 11 (skema bertingkat untuk $m=3$; Dugaan 5 gugur). Lolos telaah 2026-12-26 pukul 08.32 WIB

*Misalkan profilnya $(a,n,N)$, $0\le s<N$, dan $0\le t<n$. Selalu ada pewarnaan berjenjang dengan*
$$k_1\le a+t,\qquad k_2\le as+t+a(n-t),\qquad k_3\le as+(N-s)\big(t+a(n-t)\big).$$

*Bukti.* Pilih $s$ kelas $C_3$, sebut cepat, dan $t$ kelas $C_2$, sebut terbuka. Titik memakai kelas berikut pada taraf $1$, $2$, dan $3$.

| Titik | Taraf 1 | Taraf 2 | Taraf 3 |
| --- | --- | --- | --- |
| pada kelas $C_3$ cepat | $C_1$ | $C_1\wedge C_3$ | $C_1\wedge C_3$ |
| lainnya, pada kelas $C_2$ terbuka | $C_2$ | $C_2$ | $C_2\wedge C_3$ |
| lainnya | $C_1$ | $C_1\wedge C_2$ | $C_1\wedge C_2\wedge C_3$ |

Kelas $C_1$ pada taraf 1 dipakai bersama oleh baris pertama dan ketiga. Setiap kelas taraf $j$ termuat dalam satu kelas $C_i$ dengan $i\ge j$, jadi pewarnaannya sah. Setiap baris hanya memperhalus, dan baris-baris itu terpisah mulai taraf 2, jadi barisannya tersarang. Banyak kelasnya langsung terbaca. $\square$

**Akibat (penyangkal Dugaan 5).** Ambil profil $(2,2q,q^2)$, $N=q^2$, dan $c=\frac{7-\sqrt{17}}4\approx0.71922$. Dengan $t\approx2cq$ dan $s\approx cq^2$, rasio ketiga taraf dibagi $q$ berturut-turut menuju $c$, $c$, dan $(1-c)(4-2c)=c$. Jadi $P\le(c+o(1))\sqrt N$. Skema kelompok terbaik memberi $(1+o(1))\sqrt N$: bila kelompok 3 dipakai, taraf 1 sudah berasio paling sedikit $q$; bila tidak, titik hanya pada kelompok 1 dan 2 dan taraf 2 berasio paling sedikit $q-O(1)$ setelah kelompok 1 dibatasi oleh $O(q)$ kelas. Batas bawah Teorema 10 adalah $\frac23\sqrt N$. Dugaan 5 menyatakan $P$ sama dengan nilai skema kelompok, jadi dugaan itu **gugur**.

*Letak kesalahan pada alasan Dugaan 5.* Skema kelompok hanya memperhalus satu kali. Titik yang memakai $C_1$ lalu $C_1\wedge C_2$ menunda ongkos $C_2$ dari taraf 1, tempat ongkos itu mahal, ke taraf 2.

**Rumus asimtotik skema ini.** Untuk $n=y\sqrt N$, $a$ tetap, dan harga $c\sqrt N$ dengan $c<y/a$, keseimbangan ketiga taraf memberi $(a-cy)(y-(a-1)c)=c$. Bila $\frac{ay}{y^2+a}\ge\frac ya$, skema kelompok sudah mencapai $\Phi$. Nisbah terbesar terhadap $\Phi$ menurut pencarian pada kisi $y$: $1.0858,\ 1.0893,\ 1.0833,\ 1.0764$ untuk $a=2,3,4,5$ (numerik). Sebelumnya faktornya $1+1/a$. Teorema 10 butir 3 tetap benar, tetapi untuk $m=3$ tampaknya tidak tajam.

**Uji (`skema_bertingkat_m3.py`).** Skema dibangun sungguhan pada 400 kasus acak dengan $a\le3$, $n\le5$, $N\le7$; kesahan, ketersarangan, dan banyak kelasnya cocok. Untuk 11 profil kecil dengan $N\le25$, skema ini **tidak** lebih baik daripada skema kelompok. Keunggulannya baru tampak pada $N$ besar: rasio dibagi $\sqrt N$ ialah $0.7360$ pada $N=10^4$ dan $0.71938$ pada $N=10^8$.

**Yang perlu diperiksa penguji.** (i) Kelas $C_1$ yang dipakai bersama pada taraf 1. (ii) Pernyataan tentang skema kelompok terbaik pada profil $(2,2q,q^2)$. (iii) Bentuk umum untuk $m\ge4$ belum ditulis.

### Teorema 12 (graf hasil kali adalah kasus terburuk). Lolos telaah 2026-12-26 pukul 11.32 WIB

*Untuk profil $\chi=(\chi_1\le\dots\le\chi_m)$ misalkan $H_1\subseteq\dots\subseteq H_m$ rantai pada $\prod_i[\chi_i]$ dengan $p$ dan $q$ bertetangga di $H_j$ bila $p_i\ne q_i$ untuk semua $i\ge j$. Vektor $(k_1,\dots,k_m)$ yang tercapai pada rantai $H$ tercapai pula pada setiap rantai graf berprofil $\chi$. Jadi $P(\chi)$ sama dengan harga rantai $H$, dan supremumnya tercapai.*

*Bukti.* Misalkan $G_1\subseteq\dots\subseteq G_m$ berprofil $\chi$ dan $C_j$ pewarnaan optimum $G_j$. Petakan $\varphi(v)=(C_1(v),\dots,C_m(v))$. Bila $uv\in G_j$, maka $uv\in G_i$ untuk semua $i\ge j$, jadi $C_i(u)\ne C_i(v)$ dan $\varphi(u)\varphi(v)\in H_j$. Tarikan balik pewarnaan berjenjang $H$ lewat $\varphi$ sah, tersarang, dan tidak menambah kelas. Sebaliknya $\chi(H_j)=\chi_j$ menurut Teorema 7, jadi $H$ sendiri berprofil $\chi$. Bila $\chi_j=\chi_{j+1}$, taraf tetap dibedakan dengan sisi lepas seperti pada Teorema 9. $\square$

**Arti.** Harga terburuk per profil menjadi masalah pada **satu graf berhingga**. Teorema 2 adalah kasus $m=2$ yang diselesaikan tepat. Pemilihan konstruksi pada Teorema 1, 6, dan 7 kini beralasan: tidak ada konstruksi lain yang lebih buruk.

### Teorema 13 (batas bawah tiga taraf). Lolos telaah 2026-12-26 pukul 11.32 WIB

*Misalkan $2\le a\le n\le N$. Setiap pewarnaan berjenjang rantai $H$ berprofil $(a,n,N)$ memenuhi*
$$k_3\ \ge\ \Big(N-\frac{k_2}a\Big)_{+}\big(an-(a-1)\min\{k_1,n\}\big)-2ank_1-ak_2.$$

Skema Proposisi 11 memberi $k_3\le as+(N-s)(an-(a-1)t)$ dengan $k_1\le a+t$. Bentuk utamanya sama.

*Bukti.* Tulis titik $(x,y,z)\in[a]\times[n]\times[N]$.

1. *Kelas taraf 1.* Kelas $X$ yang tidak termuat dalam satu nilai $x$ termuat dalam satu nilai $z$, atau termuat dalam $\{y=y_0\}$ kecuali paling banyak $2an$ titik. Memang, bila ada $p,q\in X$ dengan $x$ berbeda dan $y$ sama, tulis $p=(x_1,y_0,z_0)$ dan $q=(x_2,y_0,z_1)$. Titik dengan $x\ne x_1$ cocok dengan $p$ pada $y$ atau $z$. Titik dengan $x=x_1$ cocok dengan $q$ pada $y$ atau $z$. Jadi $X\subseteq\{y=y_0\}\cup\{z\in\{z_0,z_1\}\}$. Bila tidak ada pasangan seperti itu, setiap dua titik dengan $x$ berbeda memiliki $z$ sama, sehingga seluruh $X$ memiliki satu $z$. Sebut kelas itu bertipe $x$, $z$, atau $y$. Titik pada kelas bertipe $z$ dan titik di luar $\{y=y_0\}$ pada kelas bertipe $y$ membentuk $E_1$, dengan $|E_1|\le2ank_1$. Misalkan $T$ himpunan nilai $y_0$ dari kelas bertipe $y$, jadi $|T|\le\min\{k_1,n\}$.
2. *Kelas taraf 2.* Dua titiknya selalu cocok pada $y$ atau $z$, jadi kelas itu termuat dalam satu nilai $y$ atau satu nilai $z$. Kelas bernilai $z$ tunggal dengan induk bertipe $x$ termuat dalam garis $(x,\cdot,z)$. Tulis $\sigma(x,z)=1$ bila garis itu memuat kelas demikian, jadi $\sum\sigma\le k_2$. Kelas bernilai $z$ tunggal dengan induk bertipe $y$ memuat paling banyak $a$ titik di luar $E_1$; titik-titik itu membentuk $E_2$ dengan $|E_2|\le ak_2$.
3. *Kelas taraf 3.* Tetapkan $(y,z)$ dan tinjau titik $(x,y,z)\notin E_1\cup E_2$ dengan $\sigma(x,z)=0$. Kelas taraf 2-nya bernilai $y$ tunggal, jadi kelas taraf 3-nya termuat dalam garis $(\cdot,y,z)$. Kelas untuk pasangan $(y,z)$ yang berlainan pasti berlainan. Bila $y\notin T$, induk taraf 1-nya bertipe $x$, sehingga $x$ yang berbeda memerlukan kelas berbeda.
4. *Hitungan.* Misalkan $i_z$ banyak $x$ dengan $\sigma(x,z)=1$. Maka
$$k_3\ge\sum_z\big(|T|\,[i_z<a]+(n-|T|)(a-i_z)\big)-|E_1|-|E_2|.$$
Karena $[i_z<a]\ge1-i_z/a$, jumlahnya paling sedikit $\sum_z(1-\frac{i_z}a)(an-(a-1)|T|)\ge(N-\frac{k_2}a)(an-(a-1)|T|)$. Bila $k_2>aN$, jumlah itu tetap tidak negatif. $\square$

Gagasan kuncinya: kelas bukan bintang hanya memuat bagian titik yang terabaikan, dan membayar kelas $(x,\cdot,z)$ untuk sebagian $x$ saja tidak pernah lebih murah daripada untuk semua $x$ atau tidak sama sekali.

### Teorema 14 (nilai asimtotik semua profil tiga taraf; Dugaan 6). Lolos telaah 2026-12-26 pukul 11.32 WIB

*Untuk $a\ge2$ tetap dan $n/\sqrt N\to y\in(0,\infty)$ berlaku $P(a,n,N)=(c_a(y)+o(1))\sqrt N$ dengan*
$$c_a(y)=\begin{cases}\dfrac{ay}{y^2+a},&y^2\le a(a-1),\\[2mm]\dfrac{y^2+a^2-a+1-\sqrt{(y^2+a^2-a+1)^2-4a(a-1)y^2}}{2(a-1)y},&y^2>a(a-1).\end{cases}$$
*Pada kasus pertama $P\sim\Phi$. Pada kasus kedua nisbah $P/\Phi$ lebih dari $1$, dan nilai terbesarnya atas $y$ tepat*
$$R_a=1+\frac{\sqrt a-1}{a(\sqrt a+1)}.$$
*Akibatnya, untuk semua profil tiga taraf dengan $\Phi\to\infty$,*
$$(1-o(1))\,\Phi\le P\le(R_3+o(1))\,\Phi,\qquad R_3=1+\frac{\sqrt3-1}{3(\sqrt3+1)}\approx1.08932,$$
*dan kedua konstanta tidak dapat diperbaiki.*

Khususnya $P(2,2\sqrt N,N)\sim\frac{7-\sqrt{17}}4\sqrt N$, jadi Dugaan 6 **terbukti**.

*Bukti rumus.* Harganya $O(\sqrt N)$. Dengan $k_1\le ra$, $k_2\le rn$, $k_3\le rN$, dan $r=c\sqrt N$, suku galat Teorema 13 adalah $O(N)$, sedangkan suku utamanya berorde $N^{3/2}$. Pada limitnya
$$c\ge g(c),\qquad g(c)=\Big(1-\frac{yc}a\Big)_+\big(ay-(a-1)\min\{ac,y\}\big).$$
Fungsi $g$ tidak naik, jadi $c$ paling sedikit titik tetap tunggal $c_a(y)$ dari $g$. Proposisi 11 dengan $t=\min\{\lfloor ac\sqrt N\rfloor,n\}$ dan $s=\lfloor ycN/a\rfloor$ mencapainya (bila $t=n$, baris ketiga kosong). Bila $c\ge y/a$, persamaannya $(1-\frac{yc}a)y=c$, yang memberi kasus pertama dan sah tepat bila $y^2\le a(a-1)$. Selain itu persamaannya $(a-yc)(y-(a-1)c)=c$.

*Bukti $R_a$.* Tulis $c=Ray/(y^2+a)$, $\sigma=y^2+a$, dan $d=R-1$. Persamaan kasus kedua menjadi kuadrat dalam $\sigma$:
$$-d\,\sigma^2+R(a-1)(1+ad)\,\sigma-a^2(a-1)R^2=0.$$
Akar real menuntut $(a-1)(1+ad)^2\ge4a^2d$. Akar-akar persamaan batasnya adalah $d_\mp=\frac{\sqrt a\mp1}{a(\sqrt a\pm1)}$. Teorema 10 memberi $d\le\frac1a<d_+$, jadi $d\le d_-$. Pada $d=d_-$ akar kembarnya $\sigma=\frac{R(a-1)(1+ad)}{2d}$. Karena $ad<1$, berlaku $\sigma>a^2$ (jadi $y^2>a(a-1)$) dan $c<y/a$, sehingga nilai itu tercapai. Untuk $a=2,3,4,5$ nilainya $\frac52-\sqrt2$, $1.08932$, $\frac{13}{12}$, dan $1.07639$; dengan $u=\sqrt a$, fungsi $\frac{u-1}{u^2(u+1)}$ turun bila $u^2-1>u$, yaitu untuk semua $a\ge3$, sehingga maksimumnya pada $a=3$.

*Bukti untuk semua profil.* Ambil barisan profil dengan $\Phi\to\infty$ dan pilih subbarisan.

- $a\to\infty$: Teorema 10 memberi $P\sim\Phi$.
- $a$ tetap dan $n/\sqrt N\to y\in(0,\infty)$: bagian di atas.
- $a$ tetap dan $n/\sqrt N\to0$: memakai $C_2$ pada taraf 1 dan 2 lalu $C_2\wedge C_3$ memberi harga paling besar $n$. Karena $\Phi\le n$ dan $\Phi\to\infty$, $n\to\infty$, sehingga $\Phi=N/(\frac Nn+O(n))\sim n$.
- $a$ tetap dan $n/\sqrt N\to\infty$: memakai $C_1$ lalu $C_1\wedge C_3$ memberi harga paling besar $\max\{a,\frac{aN}n\}$, dan $\Phi=N/(\frac na+\frac Nn+a-2)\sim\frac{aN}n\to\infty$.

Batas bawahnya butir 2 Teorema 10. $\square$

**Uji (`dugaan6_tiga_taraf.py`).**

- *Mode `struktur`:* 1500 pewarnaan berjenjang acak pada $a\le3$, $n\le5$, $N\le8$, dengan 3302 kelas taraf 1 yang memuat titik di luar bintangnya. Langkah 1 sampai 4 tidak dilanggar dengan $|E_1\cup E_2|$ yang sebenarnya; pada 936 pewarnaan suku utamanya melebihi galat, jadi ujinya tidak kosong. Pada ukuran ini batas dengan galat $2ank_1+ak_2$ sendiri terlalu lemah untuk diuji.
- *Mode `universal`:* penelusuran lengkap pada profil $(2,3)$, $(2,4)$, $(2,2,3)$, $(2,3,3)$ memberi harga rantai $H$ sebesar $\frac32,\frac74,\frac32,\frac32$. Setiap vektor $k$ minimalnya tercapai pada 60 rantai acak per profil (540 pemeriksaan).
- *Mode `konstanta`:* rumus $c_a(y)$ cocok dengan titik tetap $g$ pada kisi $y$ untuk $2\le a\le8$, dan nilai terbesar nisbahnya cocok dengan $R_a$.

**Yang perlu diperiksa penguji.** (i) Langkah 1 Teorema 13 bila kelas memuat titik dari satu atau lebih dari dua nilai $x$. (ii) Kelas taraf 3 pada langkah 3 yang juga memuat titik di $E_1\cup E_2$. (iii) Akar $d_\mp$ dan syarat ketercapaiannya. (iv) Argumen subbarisan, terutama saat $a$ terbatas tetapi tidak tetap.

**Pencarian pendahulu.** Dua pencarian (*successive refinement of proper colorings*, *nested color classes multiple thresholds*) tidak menemukan pendahulu. Dibuka: [Cook, Nested colourings (AJC 62, 2015)](https://ajc-new.maths.uq.edu.au/pdf/62/ajc_v62_p100.pdf), yang tidak membahas rantai graf, dan [New stronger bounds for online coloring (2026)](https://arxiv.org/pdf/2611.39505) (sebagian), yang membahas satu graf daring tanpa pemecahan kelas. Pencarian ini singkat dan perlu diulang sebelum teoremanya ditampilkan.

## Uji Komputasi

Kode di `lab/code/L-004/`; `pip install python-sat` diperlukan untuk dua skrip SAT.

- `dua_taraf_sat.py`: Teorema 2 cocok untuk $(a,n)\in\{(2,3),(2,4),(2,5),(3,4),(3,5)\}$ dan semua $k_1\in[a,n]$; nilai $k_2$ satu di bawah rumus selalu tak layak.
- `harga_dua_taraf.py`: $\max_aP_2(a,n)/\sqrt n=0.58,\ 0.538,\ 0.515,\ 0.508$ untuk $n=100,400,2500,10000$.
- `serakah_bit.py`: 1500 keluarga graf acak (umum dan geometris, $n\le60$, $m\le7$) untuk Teorema 5 dan 3000 relasi ekuivalensi fuzzy acak untuk Teorema 4, tanpa pelanggaran.
- `pohon_label.py`: pencarian lengkap pohon label terhadap syarat perlu Gale–Ryser antara setiap pasangan taraf. Untuk semua barisan ukuran dari $\{2,\dots,10\}$, nilai terbesar $7/6$ pada tiga taraf, di $(2,3,6)$, dan $6/5$ pada empat taraf, di $(2,3,5,10)$.
- `cukup_sat.py`: pohon label yang ditemukan diuji terhadap **semua** susunan klaster. Tidak ada kegagalan untuk $(2,3,6)$ (19 susunan), $(3,4,8,9)$ (2078), $(2,3,5,10)$ (1459), $(1,\dots,6)$ (278), dan $(1,\dots,8)$ (25831). Jadi harga terburuk kelima barisan itu berturut-turut $7/6,\ 9/8,\ 6/5,\ 7/6,\ 7/6$ (berbantuan komputer).
- `acak_batas.py`: 4425 barisan acak dengan 4 sampai 6 taraf dan ukuran sampai 21 tidak memberi nilai di atas $6/5$. Ini pencarian acak, bukan bukti.

## Telaah Penguji (2026-12-25, 08.32 WIB)

Sesi ini tidak menyusun hasil di atas. Setiap bukti diperiksa ulang langkah demi langkah dengan tujuan menggugurkannya.

**Teorema 1, batas atas: lolos.** Barisan $C_j$ pada taraf $1,\dots,j$ dan $C_j\wedge C_m$ pada taraf $j+1,\dots,m$ sah, karena pewarnaan graf yang lebih padat sah untuk graf yang lebih jarang, dan tersarang, karena $C_j\wedge C_m$ memperhalus $C_j$. Hasil kali $m$ rasio $\chi_{j+1}/\chi_j$ untuk $j=0,\dots,m-1$ sama dengan $\chi_m$, jadi indeks yang dipilih ada. Untuk $j=0$ suku pertama tidak muncul.

**Teorema 1, batas bawah: lolos, dengan satu penjelasan tambahan.** Hitungan "paling banyak $m^j$ potongan" harus dibaca per kelas asli, bukan per pasangan kelas. Kelas asli $X$ pada taraf $j$ termuat dalam satu kelas asli $Y$ taraf $j-1$. Menurut induksi, $Y$ terpecah menjadi paling banyak $m^{j-1}$ potongan. Jadi $X$ bertemu paling banyak $m^{j-1}$ potongan, dan setiap irisan terpecah menjadi paling banyak $m$ bintang. Maka $X$ terpecah menjadi paling banyak $m^j$ potongan dan totalnya paling banyak $m^jk_j$. Kalimat ini perlu ditulis eksplisit di naskah. Pada $B_j$ dengan $j\ge2$, koordinat induk berindeks antara $j-1$ dan $m-1$ dan berbeda dari $m$, jadi dua koordinat yang berbeda ditetapkan. Setiap titik masuk ke $B_j$ untuk taraf pertama $j$ yang leluhurnya bertipe $m$; taraf seperti itu ada karena kelas taraf $m$ hanya dapat bertipe $m$.

**Teorema 2: lolos.** Himpunan yang setiap pasangannya sekoordinat termuat dalam satu baris atau satu kolom; ini diperiksa dengan tiga titik. Kelas tunggal dihitung sebagai kelas kolom. Fungsi $t'\mapsto a(n-t')+t'$ turun untuk $a\ge2$, sehingga $k_1\le a+t$ memberi $k_2\ge t+a(n-t)$. Nilai $t$ optimum pada asimtotik, sekitar $c^2n/(1+c^2)$, memang kurang dari $n-a$. Skrip `harga_dua_taraf.py` diulang dengan keluaran yang sama.

**Teorema 3: lolos, tetapi lemah.** Pada graf multipartit lengkap, $k_2=\chi_2$ memaksa setiap kelas sama dengan satu bagian. Reduksinya benar. Teorema ini hanya menyangkut varian berkendala ($k_2=\chi_2$), tidak menyangkut kesukaran harga itu sendiri. Di naskah teorema ini sebaiknya menjadi proposisi pendukung.

**Teorema 4: lolos.** Potongan relasi kesamaan max-min adalah relasi ekuivalensi yang tersarang, sehingga klasternya laminar dan penomoran penelusuran pohon membuat setiap klaster berupa selang. Dua titik sekelas pada taraf $j$ berselisih nomor kurang dari $\chi_j\le N_j$. Perluasan ke titik pada garis dengan ambang jarak juga benar: bila $u<v$ berjarak paling besar $r_j$, semua titik di antaranya membentuk klik bersama $u$ dan $v$. Batas bawah $7/6$ untuk $(2,3,6)$ diperiksa ulang. Komponen $3+3$ memaksa setiap label taraf 2 memiliki tepat dua turunan secara global. Komponen $2+2+2$ memakai label $c$ tiga kali. Keduanya hidup dalam satu relasi sebagai komponen terpisah, dan label bersifat global, jadi kontradiksinya sah.

**Teorema 5 dan akibatnya: lolos.** Nilai $d_j$ diambil sebagai derajat mundur maksimum, yang tidak turun terhadap $j$, sehingga $N_j\mid N_{j+1}$. Dari $e_j=\lfloor\log_2(d_j+1)\rfloor$ diperoleh $d_j<2^{e_j+1}$, jadi bagian yang terlarang per kelompok kurang dari $1/s$. Pada Akibat 2, tetangga mundur pada urutan eliminasi sempurna membentuk klik, jadi $d_j\le\chi_j-1$. Contoh selang berujung kiri tetap benar dengan urutan ujung kiri. Pada Akibat 3, konstanta $O(1)$ bergantung pada dimensi pengganda dan memerlukan sisi pada jarak paling besar $r_j$ (tertutup). Skrip `serakah_bit.py` diulang tanpa pelanggaran.

**Uji baru: harga eksak konstruksi Teorema 1 untuk $(a,m)=(2,3)$.** Skrip `telaah_konstruksi_t1.py` memakai model SAT umum untuk $m$ taraf, dengan pemecah simetri berupa induk yang tidak turun. Di sini $|V|=64$ dan $\chi=(2,4,8)$.

- Tak layak (UNSAT): semua kandidat $r<9/4$, yaitu $k=(2,4,8)$, $(2,4,9)$, $(2,5,10)$, $(2,5,11)$, $(3,6,12)$, $(3,6,13)$, $(3,7,14)$, $(3,7,15)$, $(4,8,16)$, dan $(4,8,17)$. Kasus $(3,7,15)$ selesai dalam 357 detik setelah upaya interupsi gagal; penyelesai tetap menjawab UNSAT, bukan "terhenti".
- Layak (SAT): $k=(6,12,24)$, dalam 1 detik.
- Tidak selesai dalam 25 menit: $k=(5,10,20)$, $(4,9,18)$, dan $(4,9,19)$.

Karena harga selalu berbentuk $k_j/\chi_j$ dan semua kandidat di bawah $9/4$ tak layak, harga konstruksi ini memenuhi $9/4\le P\le3$ (berbantuan komputer). Untuk perbandingan, versi dua taraf dengan $(a,n)=(2,4)$ memiliki harga $7/4$.

Batas bawah Teorema 1 untuk ukuran ini hanya $4/81$, dan skema batas atasnya memberi 4. Jadi konstruksi itu sudah memaksa harga yang jelas di atas 2 pada ukuran sangat kecil. Ini mendukung Q.3: konstanta $m^{-(m+1)}$ boros, sedangkan skema batas atas juga dapat diperbaiki dengan menyisipkan $t$ seperti Teorema 2.

**Pencarian pendahulu (istilah lain).** Dibuka:

- [Cook, Nested colorings of graphs (Australas. J. Combin. 62, 2015)](https://ajc-new.maths.uq.edu.au/pdf/62/ajc_v62_p100.pdf) dan [versi arXiv-nya](https://arxiv.org/pdf/1306.0140): "nested colouring" di sana berarti setiap kelas warna dapat diurutkan sehingga lingkungan terbukanya bersarang, pada **satu** graf. Bukan pendahulu, tetapi namanya bertabrakan. Di naskah gunakan nama lain, misalnya *refining colorings of a graph chain* atau *pewarnaan berjenjang*.
- [Szyfelbein dan Dereniowski, Hierarchical $\mathcal F$-Clustering (2026)](https://arxiv.org/pdf/2607.13217): hierarki klaster dengan ongkos potong gaya Dasgupta dan taraf menurut bobot; tidak ada barisan graf dan tidak ada perbandingan banyak kelas dengan optimum per taraf.
- [Golowich, Coloring Chains for Compression with Uncertain Priors](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v25i4p46/7749): objeknya rantai himpunan sebagai titik; bukan pendahulu.
- Pencarian dengan *hierarchical coloring*, *sequence of graphs refinement*, *exam timetabling multiple conflict thresholds*, dan *hierarchical clique partition non-metric* tidak memunculkan artikel yang membahas pewarnaan barisan graf yang saling memperhalus beserta rasionya.

Celah bertahan: pada artikel yang diperiksa, pewarnaan semua potongan yang saling memperhalus dan batas rasionya belum dibahas.

**Penilaian kelayakan.** Teorema 1 (harga berpangkat yang ordenya tajam untuk $m$ tetap), Teorema 2 (nilai eksak dua taraf), dan Teorema 5 (harga logaritmik untuk kelas terstruktur) membentuk dikotomi yang wajar untuk satu artikel di jurnal matematika diskret terapan atau himpunan fuzzy. Kelemahannya: buktinya pendek, Teorema 3 hanya menyangkut varian berkendala, dan konstanta Teorema 1 longgar. Hasil Q.1 atau Q.3 akan memperkuat naskah secara nyata. Gagasan dinaikkan ke Matang dengan catatan agar kurasi menilai syarat 6 secara ketat.

## Telaah Penguji Teorema 6 (2026-12-25, 20.32 WIB)

Sesi ini tidak menyusun Teorema 6. Keempat butir yang diminta diperiksa, dan teoremanya **lolos**.

1. *Satu sel per pasangan kelas dan riwayat: benar, dengan satu kalimat tambahan.* Tipe tidak pernah turun, dan tipe pada taraf $l$ sama dengan $\min\{h\in H:h\ge l\}$. Jadi himpunan riwayat menentukan seluruh urutan tipe, termasuk sel induknya. Dengan induksi, titik acuan $q$ pada setiap irisan tunggal, sehingga semua titik satu sel sama pada setiap koordinat di $H$. Kalimat ini perlu ada di naskah.
2. *Pergantian tipe.* Tipe pada taraf $j-1$ selalu paling sedikit $j-1$, jadi hanya tipe $j-1$ yang diganti. Riwayat titik yang baru bertipe $m$ pada taraf $j$ memang $I\cup\{j-1,m\}$ dengan $I\subseteq\{1,\dots,j-2\}$.
3. *Kasus $\chi_1=1$.* Di sini $x_1=1<T$, jadi masuk kasus kedua pada batas atas. Rasionya paling besar $\max\{\chi_{h-1},N/x_h\}$ dan $\chi_{h-1}x_h=\chi_h\le N$. Benar.
4. *Klik tambahan.* Titiknya terasing pada taraf di bawah $m$, sehingga $\chi_j=a^j$ tetap untuk $j<m$ (karena $a\ge2$). Pembatasan pewarnaan ke $V$ memenuhi $k_m\le rN$, sehingga batasnya hanya berubah dengan faktor $N/a^m\to1$. Benar.

Hitungan pada kasus semua $x_i\ge T$ juga diperiksa: jumlah kedua paling besar $mN/T^2=mN^{1-3/(2m)}$, yang memang $o(N^{1-1/m})$. Skrip `harga_tajam_1_per_m.py` diulang dengan hasil yang sama.

**Pencarian ulang pendahulu** dengan *chain of graphs*, *price of refinement*, *splitting color classes*, *hierarchical clustering non-metric thresholds*, dan *intersecting families of integer sequences*. Dibuka:

- [Dasgupta, Performance guarantees for hierarchical clustering](https://cseweb.ucsd.edu/~dasgupta/papers/hier.pdf): faktor 8 untuk setiap $k$ pada ruang metrik; buktinya memakai ketaksamaan segitiga. Banyak klaster pada ambang tetap dan pewarnaan graf tidak dibahas.
- [Intersection problems and a correlation inequality for integer sequences](https://arxiv.org/html/2408.08221v1): memuat batas Deza–Frankl untuk keluarga berpotongan dengan ukuran alfabet berbeda, yaitu batas untuk satu kelas warna pada $G_1$. Partisi dan rantai penghalusan tidak dibahas.
- [Batch Coloring of Graphs](https://arxiv.org/pdf/1610.02997): titik datang per kelompok dan warnanya tidak boleh diubah; yang dibandingkan hanya banyak warna akhir. Bukan pendahulu.
Celah bertahan pada artikel yang diperiksa. Bukti Teorema 7 berkerabat dengan kestabilan keluarga berpotongan (Hilton–Milner), sehingga naskah perlu menyebut kaitan itu.

## Telaah Penguji Teorema 7 dan 8 (2026-12-25, 23.32 WIB)

Sesi ini tidak menyusun kedua teorema. Keempat butir yang diminta diperiksa, dan keduanya **lolos**.

1. *Lema, kasus kedua.* Titik $p$ pada bagian utama berbeda dari $z$ pada koordinat $m$, jadi kesamaannya memang pada suatu $i\in[l,m-1]$. Dari $p_i=z_i\ne z^{(i)}_i$ diperoleh $i'\ne i$. Jumlah pada (S) dibaca atas pasangan **terurut** $(i,i')$; naskah perlu menyebutnya. Untuk $l=m-1$ jumlah itu kosong. Itu berarti kasus kedua mustahil, karena bagian utama tak kosong.
2. *Pemetaan satu-satu.* Benar. Leluhur $W$ pada taraf $i'-1$ sama untuk $v_Z$ dan $v_{Z'}$, sehingga warna utamanya tidak mungkin sekaligus $c$ dan bukan $c$.
3. *Penjumlahan Abel.* Bobot $1,1/n_1,\dots,1/n_{m-1}$ tidak naik. Batasnya hanya memakai $\sum_{i\le l}N_i\le k_l$, jadi kemonotonan $k_j$ tidak diperlukan.
4. *Pengelompokan taraf.* Awal kelompok berikutnya melebihi $1+\delta$ kali awal kelompok kini dan tidak kurang dari $\chi$ teratas kelompok kini. Jadi $\chi_{j+2}>(1+\delta)\chi_j$ benar untuk nilai teratas. Untuk $l\ge q$ jumlah kedua kosong, dan jumlah pertama paling besar $R\chi_q/\chi_l+1+K_\delta$.
5. *Batas bawah Teorema 8.* $n_l\le2N(1+\delta)^{-(m-l)}$ memberi konstanta $\frac{2(1+\delta)}\delta$, dan syarat $B\ge4(\frac{1+\delta}\delta)^2$ tepat cukup untuk (S). Pembulatan ke atas hanya menambah $O_\delta(1)$ pada penyebut.

**Uji mandiri (`seragam_m.py mandiri`).** Kode baru yang ditulis langsung dari definisi memeriksa Lema, $\sum_{i\le l}N_i\le k_l$, ketaksamaan massa, dan kesimpulan Teorema 7 pada 3010 rantai acak dari tujuh profil. Tidak ada pelanggaran. Mode `acak` lama juga diulang tanpa pelanggaran.

**Pencarian ulang pendahulu** dengan *refinement price*, *threshold graphs complete linkage non-metric*, dan *simultaneous coloring of nested graphs*. Dibuka:

- [Hierarchical Colorings of Cographs](https://arxiv.org/pdf/1906.10031): pewarnaan hierarkis pada satu kograf menurut kopohonnya, selalu dengan $\chi(G)$ warna. Bukan rantai graf.
- [Arutyunova dan Röglin, The Price of Hierarchical Clustering (Algorithmica, 2025)](https://link.springer.com/article/10.1007/s00453-025-01327-7): versi jurnal dari artikel yang sudah dirujuk. Ruangnya metrik dan buktinya memakai ketaksamaan segitiga. Naskah sebaiknya merujuk versi ini.

Celah bertahan pada artikel yang diperiksa.

## Telaah Penguji Teorema 9 (2026-12-26, 02.32 WIB)

Sesi ini tidak menyusun Teorema 9. Keempat butir yang diminta diperiksa, dan teoremanya **lolos**.

1. *Pemakaian (a) dengan $q-1\le\mu-2$ faktor.* Rata-rata memberi $\sum_{i=2}^q(x_i-1)\ge(q-1)(y^{1/(q-1)}-1)$ dengan $y=\chi_q/\chi_1$. Fungsi itu tidak naik terhadap banyak faktor dan tidak turun terhadap $y$, jadi penggantian $q-1$ dengan $\mu-2$ dan $y$ dengan $\varepsilon a^{\mu-1}/\mu$ sah. Pangkatnya cocok: $a^{(\mu-1)/(\mu-2)}=a\cdot a^{1/(\mu-2)}$.
2. *Keseragaman.* Pada $\mu\le\sqrt{\ln N}$, untuk setiap $M$ kasus $\mu\le M$ memberi nisbah yang menuju tak hingga secara seragam, sedangkan $\mu>M$ memberi paling sedikit $1-\frac2M-o(1)$. Pada $\mu>\sqrt{\ln N}$, dari $a\ge1+c_\delta$ diperoleh $\frac{a(1-z)}{a-1}\le(1+\frac1{c_\delta})(1-z)\to0$ bila $z<1$.
3. *Jumlah kedua dan pembulatan.* Indeks $i>l\ge1$ membuat $\chi_{i-1}\ge\chi_1$, jadi $\chi_0$ tidak pernah muncul. Pembulatan $s_i$ menambah paling besar $1+K$. Suku itu $o(T)$ karena $T\ge\frac12\sqrt N$.
4. *Pemilihan $i_0$.* Bila $i_0>1$ maka $a<B$, sehingga $a^{i_0}<B^2$ dan suku pertama penyebut $O_C(1)$. Bila $i_0=1$, penyebutnya paling besar $2+m(a-1)+O_C(1)$. Banyak taraf yang dipakai $m-i_0+1\le m$, dan selisihnya ditutup fakta (b).

*Penjelasan tambahan untuk naskah.* Fakta (b) mengulang taraf, sedangkan taraf graf fuzzy menurut definisi berbeda. Tambahkan sisi lepas pada titik baru di taraf yang diulang. Bila $\chi_j\ge2$, bilangan kromatiknya tidak berubah, dan harganya tidak turun.

**Pencarian ulang pendahulu** dengan *simultaneous chromatic numbers of nested graphs*, *hierarchical clique cover*, dan *price of hierarchy non-metric*. Dibuka:

- [Dasgupta's Hierarchical Clustering Objective: Geometry and the Price of the Cardinality Constraint (2026)](https://arxiv.org/pdf/2609.07205): membandingkan dua ongkos Dasgupta pada satu graf. Rantai graf, banyak klaster per ambang, dan pewarnaan tidak dibahas.
- [Arutyunova dan Röglin, The Price of Hierarchical Clustering (Algorithmica, 2025), salinan repositori](https://docserv.uni-duesseldorf.de/servlets/DerivateServlet/Derivate-77190): banyak klaster tetap dan ongkos dilonggarkan pada ruang metrik, sama seperti catatan sebelumnya.

Celah bertahan pada artikel yang diperiksa.

## Telaah Penguji Teorema 10 (2026-12-26, 05.32 WIB)

Sesi ini tidak menyusun Teorema 10. Keempat butir yang diminta diperiksa, dan teoremanya **lolos**.

1. *Fakta (d).* Fungsi $(1+\delta)\ln w-(w-1)$ bernilai $0$ di $w=1$ dan tidak turun pada $[1,1+\delta]$, jadi $w-1\le(1+\delta)\ln w$. Setiap faktor $x$ masuk tepat sekali, sebagai lompatan atau di dalam kelompok. Bagian di dalam kelompok pertama hanya menambah ruas kanan. Nilai teratas dua kelompok berurutan selalu berbeda.
2. *Pelengkapan taraf.* $\chi(G_l)=\max\{n_{\text{terpilih}},\chi_l\}=\chi_l$. Klik bersarang harus hadir juga pada taraf terpilih; bilangan kromatiknya tetap karena $\chi$ tidak turun. Taraf ber-$\chi$ sama dapat menghasilkan graf yang sama, jadi diperlukan sisi lepas seperti pada penjelasan Teorema 9.
3. *Butir 3.* Selalu $i^*\ge2$ karena $U^*\ge1$, dan $i^*\ge p$ bila $p\ge2$. Pada $i^*=p$ tidak ada kelompok mahal dan yang hilang hanya kelompok $i>i^*$. Suku $h$ pada jumlah kedua hanya muncul untuk $l<i^*$, dan pengurangan $h/n_l$ dari $s_1$ berlaku pada semua taraf, jadi penghapusannya sah. Himpunan $I$ tidak harus berurutan; melompati kelompok hanya mengurangi jumlah pertama.
4. *Urutan limit.* Dari $\Phi\le N$, $\Phi\to\infty$ memaksa $N\to\infty$. Untuk $\delta$ tetap, $K$ tetap dan $U^*\ge\Phi(\chi)/(1+\delta)\to\infty$, jadi suku $1+K$ dan $K\varepsilon U^*$ adalah $o_\delta(U^*)$.

Butir 1 dan 2 juga diperiksa: $q\ge2$ selalu mungkin karena $R_2\ge1$, dan $15\Phi+10\le25\Phi$ karena $\Phi\ge1$.

**Uji mandiri (`telaah_teorema10.py`).** Kode baru membangun skema butir 3 dengan ukuran bulat pada 11974 kasus acak ($N\le10^{64}$, $m\le60$, $\delta\in\{1,\frac12,\frac15\}$), 3729 di antaranya memakai kelompok mahal. Fakta (d), batas "yang hilang", $h\le n_1U^*$, dan batas rasio tidak pernah dilanggar. Pada butir 1 nilai terbesar $4.45$ dari batas $25$. Mode `lengkap` membangun graf pelengkapan pada 34 pasangan profil dan taraf terpilih; sarang dan bilangan kromatiknya cocok.

**Pencarian ulang pendahulu** dengan *colorings each refining the previous*, *consistent nested colorings alpha-cuts*, *split color classes incremental coloring*, dan *all thresholds conflict graphs*. Dibuka:

- [Tesgera Tolasa dkk., Chromatic Number of Bipolar Intuitionistic Fuzzy Graphs (2026)](https://f1000research.com/articles/15-1437/v3) (sebagian): maksimum atas graf taraf; tanpa syarat penghalusan.
- [A Study on the Chromatic Numbers of Fuzzy Graphs (2026)](https://www.sciencepg.com/article/10.11648/j.acm.20261505.12) (sebagian): pewarnaan menurut sisi kuat dan lemah; potongan tidak disebut pada bagian yang dibaca.
- [Barba dkk., Dynamic Graph Coloring](https://arxiv.org/pdf/1708.09080.pdf): pertukaran banyak warna dan pewarnaan ulang; titik boleh pindah kelas.
- [Double-Partition Coloring (2026)](https://arxiv.org/pdf/2610.09154): dua partisi sebagai kendala pada satu graf; bukan rantai graf.
- [Chrobak, Jeż, dan Sgall, Incremental Frequency Allocation](https://arxiv.org/pdf/1102.3393): graf tetap, permintaan bertambah.
- [Pewarnaan dinamis dengan heuristik acak (Algorithmica, 2021)](https://link.springer.com/article/10.1007/s00453-021-00838-3): waktu pemulihan pewarnaan setelah penambahan sisi.
- [Arutyunova dan Röglin (2025)](https://link.springer.com/article/10.1007/s00453-025-01327-7), dibuka ulang: nilai tepat $3+2\sqrt2$ dan $4$ pada ruang metrik.

Halaman DOI Muñoz dkk. dan artikel klaster paling sedikit (2109.13644) tidak dapat dibuka ulang pada sesi ini; keduanya sudah dibaca pada 2026-12-25. Celah bertahan pada artikel yang diperiksa.

## Telaah Penguji Teorema 12 sampai 14 (2026-12-26, 11.32 WIB)

Sesi ini tidak menyusun ketiganya. Semuanya **lolos**, dengan tiga penjelasan kecil.

1. *Teorema 12.* Pemetaan $\varphi$ dan tarikan baliknya benar. Kalimat tentang sisi lepas tidak diperlukan: $H_j\ne H_{j+1}$ selalu berlaku karena $\chi_j\ge2$, juga bila $\chi_j=\chi_{j+1}$.
2. *Teorema 13, langkah 1.* Kelas dengan tiga nilai $x$ atau lebih tercakup, karena setiap titik berbeda nilai $x$ dengan $p$ atau dengan $q$. Bila tidak ada pasangan dengan $y$ sama, setiap titik berbeda nilai $x$ dengan salah satu dari dua titik acuan, sehingga $z$-nya sama.
3. *Teorema 13, langkah 3 dan 4.* Kelas taraf 3 yang juga memuat titik di $E_1\cup E_2$ tidak mengganggu. Yang dihitung hanya kelas yang memuat titik bersih, dan setiap titik kotor mengurangi hitungan paling besar satu.
4. *Teorema 14, ketercapaian.* Selain $c<y/a$, perlu $c<a/y$ supaya suku $(1-\frac{yc}a)_+$ positif. Syarat ini setara dengan $d\sigma<Ra$, dan berlaku karena $d\sigma=\frac{R(a-1)(1+ad)}2<Ra$. Kalimat ini perlu masuk ke naskah. Pada $d=d_-$ diperoleh $\sigma=aR\sqrt a(\sqrt a+1)$, jadi $\sigma>a^2R$, sehingga $\sigma>a^2$ dan $c<y/a$ langsung terbaca.
5. *Argumen subbarisan.* Bila $a$ terbatas, ada subbarisan dengan $a$ konstan karena $a$ bulat. Kasus $n/\sqrt N\to0$ dan $\to\infty$ diperiksa ulang dan benar.

**Uji mandiri (`telaah_teorema14.py`).** Aljabar kuadrat dalam $\sigma$, diskriminan pada $d_-$, dan nilai $\sigma$ diperiksa secara simbolik. Minimum skema Proposisi 11 yang dihitung langsung pada $N=10^{12}$, tanpa rumus $c_a(y)$, memberi nisbah terbesar $1.0859,\ 1.0894,\ 1.0835,\ 1.0766$ untuk $a=2,3,4,5$; rumusnya $1.0858,\ 1.0893,\ 1.0833,\ 1.0764$. Mode `struktur` dan `konstanta` pada kode lama diulang tanpa pelanggaran.

**Catatan untuk naskah.** Pencarian pendahulu tidak diulang pada sesi ini.

## Telaah Penguji Proposisi 11 (2026-12-26, 08.32 WIB)

Sesi ini tidak menyusun Proposisi 11. Hasilnya **lolos**.

1. *Kelas bersama.* Baris pertama dan ketiga sama-sama memakai $C_1$ pada taraf 1. Kelasnya termuat dalam kelas $C_1$, jadi sah, dan pada taraf 2 terpecah menurut $C_3$ atau $C_2$. Ketersarangan tidak terganggu.
2. *Skema kelompok terbaik pada $(2,2q,q^2)$.* Bila $s_3>0$, taraf 1 memuat $2q$ kelas $C_2$ dan rasionya paling sedikit $q$. Bila $s_3=0$ dan rasionya di bawah $q$, maka $s_1<2q$ dan $k_2\ge s_1+2s_2=2q^2-s_1>2q^2-2q$, jadi rasio taraf 2 lebih dari $q-1$. Pernyataannya benar.
3. *Nilai $c$.* Dari $(1-c)(4-2c)=c$ diperoleh $2c^2-7c+4=0$, jadi $c=\frac{7-\sqrt{17}}4$.

**Uji mandiri (`dugaan6_tiga_taraf.py prop11`).** Kode baru membangun tabelnya pada 600 rantai graf acak berukuran 40 titik, bukan pada graf hasil kali. Kesahan, ketersarangan, dan ketiga batas $k_j$ tidak pernah dilanggar.

## Kurasi 2026-12-26 pukul 17.32 WIB

**Proposisi 11 dan Teorema 12 sampai 14 ditambahkan pada RS-0004.** Semuanya lolos telaah pada sesi yang berbeda dari penyusunnya. Pencarian pendahulu diulang dengan dua kelompok istilah lain (*hierarchical graph coloring chain refining partitions*, *nested colorings increasing sequence of graphs refines*). Yang terbuka: [Valdivia dkk., *Hierarchical and Modularly-Minimal Vertex Colorings* (2020)](https://ar5iv.labs.arxiv.org/html/2004.06340), yang membahas pewarnaan satu kograf menurut pohon kografnya, bukan rantai graf. Hasil lain adalah Cook (2015), pewarnaan dinamis, dan pewarnaan daring yang sudah tercatat. Tidak ditemukan pendahulu. Q.8 ($m\ge4$) dicatat sebagai pertanyaan terbuka.

## Kurasi 2026-12-26 pukul 05.32 WIB

**Ditampilkan sebagai RS-0004.** Penilaian keenam syarat: (1) delapan sesi, lima di antaranya memuat telaah; (2) celah bertahan setelah beberapa putaran pencarian dengan istilah berbeda; (3) rumus utama terbukti dan tidak mengikuti kerangka Lin dkk. atau harga hierarki metrik; (4) rumus $m$ taraf dan nilai dua taraf tetap bernilai bila konstanta per profil gagal; (5) langkah pertamanya menulis bukti yang sudah ada; (6) keberatan lama tentang konstanta yang longgar sudah teratasi oleh Teorema 6 sampai 10. Dugaan 5 tidak ikut ditampilkan karena gugur pada sesi ini; Proposisi 11 ditandai belum ditelaah ulang.

## Kurasi 2026-12-25 pukul 17.32 WIB

**Ditahan.** Syarat 6 dinilai meragukan dengan Teorema 1 lama, karena konstantanya berselisih faktor $m^{m+1}$. Teorema 6 mengatasi kelemahan itu, tetapi belum ditelaah sesi lain (syarat 1 dan 3). Pencarian ulang dengan *refining colorings*, *nested partitions into independent sets*, dan *successive refinement* tidak menemukan pendahulu. Naskah memakai nama **pewarnaan berjenjang** (*refining colorings of a graph chain*) untuk menghindari benturan dengan Cook (2015). Bila Teorema 6 lolos, gagasan layak dinilai ulang pada kurasi berikutnya.

## Dugaan dan Pertanyaan Terbuka

- **Q.1 (konstanta relasi ekuivalensi fuzzy).** Tentukan $c^*$, supremum harga atas semua relasi kesamaan max-min. Yang diketahui: $6/5\le c^*\le2$ (batas bawah berbantuan komputer). **Dugaan 1:** $c^*<2$. Sketsa: aturan pembagian de Bruijn–Erdős ($x_k=\log_2(2k-1)$) memenuhi syarat pasangan pada limit ukuran besar dengan faktor sekitar $1.094$. Perhitungan ini belum ketat, hanya memakai syarat pasangan, dan mengabaikan pembulatan. Nilai kecil jelas melampauinya karena pembulatan.
- **Q.2 (perlukah logaritma?).** Apakah harga pada Akibat 2 atau 3 terbatas oleh konstanta? **Dugaan 2:** untuk bidang Euklides harganya $O(1)$. Belum ada bukti maupun uji.
- **Q.3.** Terjawab secara asimtotik oleh Teorema 6 ($m$ tetap), Teorema 8 (tanpa batas $m$), dan Teorema 9 (seragam untuk semua $m$; lolos telaah). Dugaan 3 dengan demikian terbukti. Nilai eksak untuk $N$ berhingga dan $m\ge3$ masih terbuka.
- **Q.4.** Apakah harga dapat dihampiri lebih baik daripada batas umum bila $C_j$ diketahui?
- **Q.5 (harga per profil).** Misalkan profil $(\chi_1,\dots,\chi_m)$ ditetapkan. Apakah skema $m$ kelompok terbaik selalu berada dalam faktor konstan mutlak dari harga terburuk profil itu? **Dugaan 4:** ya; terbukti oleh Teorema 10 (lolos telaah). Catatan awalnya: batas bawahnya memakai Teorema 7 pada subbarisan taraf; taraf lain dilengkapi klik lepas supaya $\chi_j$-nya sesuai. Uji awal (`seragam_m.py profil`, 250 profil acak per $m\le4$ dan 120 untuk $m=5$, $N\le10^{12}$) memberi nisbah batas atas terhadap batas bawah paling besar $1.007,\ 1.478,\ 1.441,\ 1.311$ untuk $m=2,3,4,5$. Kasus terburuknya berbentuk $(2,\approx2\sqrt N,N)$. Ini hanya pencuplikan acak. Pencarian terarah dilakukan pada 2026-12-26 dan nisbahnya mendekati $\frac32$.
- **Q.6 (faktor $1+1/\chi_1$).** Untuk profil $(2,2\sqrt N,N)$ batas bawahnya $\frac23\sqrt N$ dan skemanya $\sqrt N$. **Dugaan 5 (gugur, lihat Proposisi 11):** nilai skema yang benar, yaitu $P(\chi)$ sama dengan nilai skema kelompok terbaik sampai faktor $1+o(1)$. Alasannya, sebuah kelas taraf 1 yang menetapkan koordinat ke-2 baru berguna bila hampir semua $\chi_2$ nilai koordinat itu dipakai, sedangkan Teorema 7 tidak menghitung ongkos bulat ini.
- **Q.7 (pengganti Q.6).** Tentukan $P(2,2\sqrt N,N)/\sqrt N$, yang kini berada pada $[0.6667,0.7193]$ secara asimtotik. **Dugaan 6:** untuk $m=3$ dan $a$ tetap, skema bertingkat pada Proposisi 11 optimal secara asimtotik, sehingga nilainya $\frac{7-\sqrt{17}}4$. Alasannya hanya hitungan kasar pada konstruksi hasil kali yang menganggap setiap kelas berbentuk bintang. **Terbukti** oleh Teorema 13 dan 14 (lolos telaah).
- **Q.8 (empat taraf atau lebih).** Menurut Teorema 12 cukup ditinjau satu graf hasil kali. Bagaimana bentuk skema bertingkat yang optimal untuk $m\ge4$, dan berapa supremum $P/\Phi$ atas semua $m$? Yang diketahui: supremum itu paling besar $\frac32$ (Teorema 10) dan paling sedikit $R_3\approx1.0893$ (Teorema 14). Belum ada dugaan. Jalur: buktikan bahwa kelas bukan bintang terabaikan pada setiap taraf, lalu selesaikan program linear atas riwayat tipe.

## Rencana

1. ~~Telaah Teorema 1 sampai 5 pada sesi lain.~~ Selesai 2026-12-25 pukul 08.32 WIB; semuanya lolos.
2. Q.1: buktikan $c^*<2$. Jalur: ganti pembagian dua serentak dengan pembagian bertahap, lalu buktikan syarat pasangan cukup untuk semua klaster bertingkat (integralitas aliran). **Titik keputusan:** bila kecukupan gagal pada instance lebih besar, laporkan selang dan nilai kecil.
3. Q.2: cari keluarga selang yang harganya tak terbatas, atau skema konstan. **Titik keputusan:** dua sesi tanpa kemajuan berarti batas $O(\log)$ dipertahankan.
4. ~~Rapatkan konstanta Teorema 1.~~ Teorema 6, 2026-12-25 pukul 17.32 WIB; lolos telaah pukul 20.32 WIB. Teorema 7 dan 8 lolos telaah pukul 23.32 WIB. Teorema 9 lolos telaah 2026-12-26. Teorema 10 lolos telaah 2026-12-26 pukul 05.32 WIB dan Dugaan 5 gugur. Proposisi 11 lolos telaah pukul 08.32 WIB dan Dugaan 6 terbukti lewat Teorema 13 dan 14. Teorema 12 sampai 14 lolos telaah pukul 11.32 WIB. Langkah berikutnya: nilai penambahannya pada RS-0004 saat kurasi, lalu Q.8.
5. Uji pada data jadwal ujian baku berbobot konflik: skema Teorema 1, serakah Teorema 5, dan pewarnaan per taraf.
6. Tulis naskah.

**Kontribusi minimum:** Teorema 6, Teorema 2, dan Teorema 5; ditambah Teorema 7 sampai 10 (semuanya lolos telaah). **Jalan mundur:** bila Q.1 dan Q.2 buntu, naskah memuat dikotomi harga berpangkat dan harga logaritmik, ditambah nilai kecil untuk relasi ekuivalensi fuzzy.

## Risiko

- Bukti-buktinya pendek; penelaah dapat menilai gagasan ini kurang dalam tanpa Q.1 atau Q.2.
- Kemungkinan ada pendahulu dengan nama lain, terutama pada klaster tanpa ketaksamaan segitiga.
- Arah penghalusan harus dijelaskan: taraf padat memecah kelas taraf jarang, bukan sebaliknya.

## Hal yang Gagal

- Dugaan awal bahwa harga relasi ekuivalensi fuzzy selalu 1 gugur: untuk dua taraf tampaknya 1, tetapi $(2,3,6)$ memaksa $7/6$.
- Hitungan tangan yang menyatakan $k=(3,4,8,10)$ layak untuk $(3,4,8,9)$ salah, karena melewatkan klaster $3+3+2$ pada taraf ketiga. Pencarian lengkap memberi $9/8$.
- Untuk titik di bidang, menggabungkan paritas sel dari semua skala menumpuk satu faktor per taraf, sehingga cara itu tidak memberi konstanta.
- Upaya pertama membuktikan konstanta $1$ pada Teorema 8 memakai aturan "kelas menjadi bintang-$m$ untuk pertama kali". Cara itu hanya memberi penyebut $n_1+\sum_{i<m}(n_{i+1}-n_1)/n_i$, sehingga konstantanya $1/e$. Penyebab kerugiannya ialah kelas Hilton–Milner, yang menunda status bintang hanya dengan satu titik asing. Pemakaian bagian utama mengatasi hal itu.
- Dugaan 5 (skema kelompok optimal per profil sampai $1+o(1)$) gugur oleh Proposisi 11 pada profil $(2,2\sqrt N,N)$. Skema dengan satu kali perhalusan tidak cukup umum.
