# L-004: Harga Ketersarangan Pewarnaan pada Potongan-$\alpha$ Graf Fuzzy

- **Asal:** Q.4 pada [L-003](L-003-harga-ketersarangan.md); gagasan baru
- **Bidang:** graf fuzzy, optimasi kombinatorial, algoritma hampiran
- **Tahap:** Penguji (Teorema 1 sampai 5 lolos telaah; Teorema 6, yang menjadi hasil utama baru, menunggu telaah sesi lain)
- **Sesi:** 2026-12-25 pukul 05.32 WIB (penyusun); 2026-12-25 pukul 07.00 WIB (pembacaan Muñoz dkk. dan Lin dkk.); 2026-12-25 pukul 08.32 WIB (penguji); 2026-12-25 pukul 17.32 WIB (kurasi, penyusun Teorema 6)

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

### Teorema 6 (konstanta tepat untuk $m$ taraf). Terbukti pada sesi 2026-12-25 pukul 17.32, menunggu telaah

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

## Kurasi 2026-12-25 pukul 17.32 WIB

**Ditahan.** Syarat 6 dinilai meragukan dengan Teorema 1 lama, karena konstantanya berselisih faktor $m^{m+1}$. Teorema 6 mengatasi kelemahan itu, tetapi belum ditelaah sesi lain (syarat 1 dan 3). Pencarian ulang dengan *refining colorings*, *nested partitions into independent sets*, dan *successive refinement* tidak menemukan pendahulu. Naskah memakai nama **pewarnaan berjenjang** (*refining colorings of a graph chain*) untuk menghindari benturan dengan Cook (2015). Bila Teorema 6 lolos, gagasan layak dinilai ulang pada kurasi berikutnya.

## Dugaan dan Pertanyaan Terbuka

- **Q.1 (konstanta relasi ekuivalensi fuzzy).** Tentukan $c^*$, supremum harga atas semua relasi kesamaan max-min. Yang diketahui: $6/5\le c^*\le2$ (batas bawah berbantuan komputer). **Dugaan 1:** $c^*<2$. Sketsa: aturan pembagian de Bruijn–Erdős ($x_k=\log_2(2k-1)$) memenuhi syarat pasangan pada limit ukuran besar dengan faktor sekitar $1.094$. Perhitungan ini belum ketat, hanya memakai syarat pasangan, dan mengabaikan pembulatan. Nilai kecil jelas melampauinya karena pembulatan.
- **Q.2 (perlukah logaritma?).** Apakah harga pada Akibat 2 atau 3 terbatas oleh konstanta? **Dugaan 2:** untuk bidang Euklides harganya $O(1)$. Belum ada bukti maupun uji.
- **Q.3.** Terjawab secara asimtotik oleh Teorema 6 (menunggu telaah): konstantanya $1/m$. Yang tersisa adalah nilai eksak untuk $N$ berhingga dan $m\ge3$, serta laju bila $m$ tumbuh bersama $N$.
- **Q.4.** Apakah harga dapat dihampiri lebih baik daripada batas umum bila $C_j$ diketahui?

## Rencana

1. ~~Telaah Teorema 1 sampai 5 pada sesi lain.~~ Selesai 2026-12-25 pukul 08.32 WIB; semuanya lolos.
2. Q.1: buktikan $c^*<2$. Jalur: ganti pembagian dua serentak dengan pembagian bertahap, lalu buktikan syarat pasangan cukup untuk semua klaster bertingkat (integralitas aliran). **Titik keputusan:** bila kecukupan gagal pada instance lebih besar, laporkan selang dan nilai kecil.
3. Q.2: cari keluarga selang yang harganya tak terbatas, atau skema konstan. **Titik keputusan:** dua sesi tanpa kemajuan berarti batas $O(\log)$ dipertahankan.
4. ~~Rapatkan konstanta Teorema 1.~~ Teorema 6, 2026-12-25 pukul 17.32 WIB; telaah pada sesi lain adalah langkah berikutnya.
5. Uji pada data jadwal ujian baku berbobot konflik: skema Teorema 1, serakah Teorema 5, dan pewarnaan per taraf.
6. Tulis naskah.

**Kontribusi minimum:** Teorema 6 (bila lolos telaah; bila tidak, Teorema 1), Teorema 2, dan Teorema 5. **Jalan mundur:** bila Q.1 dan Q.2 buntu, naskah memuat dikotomi harga berpangkat dan harga logaritmik, ditambah nilai kecil untuk relasi ekuivalensi fuzzy.

## Risiko

- Bukti-buktinya pendek; penelaah dapat menilai gagasan ini kurang dalam tanpa Q.1 atau Q.2.
- Kemungkinan ada pendahulu dengan nama lain, terutama pada klaster tanpa ketaksamaan segitiga.
- Arah penghalusan harus dijelaskan: taraf padat memecah kelas taraf jarang, bukan sebaliknya.

## Hal yang Gagal

- Dugaan awal bahwa harga relasi ekuivalensi fuzzy selalu 1 gugur: untuk dua taraf tampaknya 1, tetapi $(2,3,6)$ memaksa $7/6$.
- Hitungan tangan yang menyatakan $k=(3,4,8,10)$ layak untuk $(3,4,8,9)$ salah, karena melewatkan klaster $3+3+2$ pada taraf ketiga. Pencarian lengkap memberi $9/8$.
- Untuk titik di bidang, menggabungkan paritas sel dari semua skala menumpuk satu faktor per taraf, sehingga cara itu tidak memberi konstanta.
