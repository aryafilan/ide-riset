# L-004: Harga Ketersarangan Pewarnaan pada Potongan-$\alpha$ Graf Fuzzy

- **Asal:** Q.4 pada [L-003](L-003-harga-ketersarangan.md); gagasan baru
- **Bidang:** graf fuzzy, optimasi kombinatorial, algoritma hampiran
- **Tahap:** Rencana (Benih sampai Rencana tersusun pada satu sesi; semua bukti **menunggu telaah** sesi lain)
- **Sesi:** 2026-12-25 pukul 05.32 WIB (penyusun)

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

## Hasil (semua menunggu telaah)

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

## Uji Komputasi

Kode di `lab/code/L-004/`; `pip install python-sat` diperlukan untuk dua skrip SAT.

- `dua_taraf_sat.py`: Teorema 2 cocok untuk $(a,n)\in\{(2,3),(2,4),(2,5),(3,4),(3,5)\}$ dan semua $k_1\in[a,n]$; nilai $k_2$ satu di bawah rumus selalu tak layak.
- `harga_dua_taraf.py`: $\max_aP_2(a,n)/\sqrt n=0.58,\ 0.538,\ 0.515,\ 0.508$ untuk $n=100,400,2500,10000$.
- `serakah_bit.py`: 1500 keluarga graf acak (umum dan geometris, $n\le60$, $m\le7$) untuk Teorema 5 dan 3000 relasi ekuivalensi fuzzy acak untuk Teorema 4, tanpa pelanggaran.
- `pohon_label.py`: pencarian lengkap pohon label terhadap syarat perlu Gale–Ryser antara setiap pasangan taraf. Untuk semua barisan ukuran dari $\{2,\dots,10\}$, nilai terbesar $7/6$ pada tiga taraf, di $(2,3,6)$, dan $6/5$ pada empat taraf, di $(2,3,5,10)$.
- `cukup_sat.py`: pohon label yang ditemukan diuji terhadap **semua** susunan klaster. Tidak ada kegagalan untuk $(2,3,6)$ (19 susunan), $(3,4,8,9)$ (2078), $(2,3,5,10)$ (1459), $(1,\dots,6)$ (278), dan $(1,\dots,8)$ (25831). Jadi harga terburuk kelima barisan itu berturut-turut $7/6,\ 9/8,\ 6/5,\ 7/6,\ 7/6$ (berbantuan komputer).
- `acak_batas.py`: 4425 barisan acak dengan 4 sampai 6 taraf dan ukuran sampai 21 tidak memberi nilai di atas $6/5$. Ini pencarian acak, bukan bukti.

## Dugaan dan Pertanyaan Terbuka

- **Q.1 (konstanta relasi ekuivalensi fuzzy).** Tentukan $c^*$, supremum harga atas semua relasi kesamaan max-min. Yang diketahui: $6/5\le c^*\le2$ (batas bawah berbantuan komputer). **Dugaan 1:** $c^*<2$. Sketsa: aturan pembagian de Bruijn–Erdős ($x_k=\log_2(2k-1)$) memenuhi syarat pasangan pada limit ukuran besar dengan faktor sekitar $1.094$. Perhitungan ini belum ketat, hanya memakai syarat pasangan, dan mengabaikan pembulatan. Nilai kecil jelas melampauinya karena pembulatan.
- **Q.2 (perlukah logaritma?).** Apakah harga pada Akibat 2 atau 3 terbatas oleh konstanta? **Dugaan 2:** untuk bidang Euklides harganya $O(1)$. Belum ada bukti maupun uji.
- **Q.3.** Konstanta tepat untuk $m\ge3$ pada Teorema 1; faktor $m^{-(m+1)}$ jelas boros.
- **Q.4.** Apakah harga dapat dihampiri lebih baik daripada batas umum bila $C_j$ diketahui?

## Rencana

1. Telaah Teorema 1 sampai 5 pada sesi lain. Cari pendahulu dengan istilah *consistent*, *refining*, *filtration*, serta *incremental clique cover*.
2. Q.1: buktikan $c^*<2$. Jalur: ganti pembagian dua serentak dengan pembagian bertahap, lalu buktikan syarat pasangan cukup untuk semua klaster bertingkat (integralitas aliran). **Titik keputusan:** bila kecukupan gagal pada instance lebih besar, laporkan selang dan nilai kecil.
3. Q.2: cari keluarga selang yang harganya tak terbatas, atau skema konstan. **Titik keputusan:** dua sesi tanpa kemajuan berarti batas $O(\log)$ dipertahankan.
4. Rapatkan konstanta Teorema 1 untuk $m=3$ dengan menyisipkan $t$ seperti Teorema 2.
5. Uji pada data jadwal ujian baku berbobot konflik: skema Teorema 1, serakah Teorema 5, dan pewarnaan per taraf.
6. Tulis naskah.

**Kontribusi minimum:** Teorema 1, 2, 3, dan 5. **Jalan mundur:** bila Q.1 dan Q.2 buntu, naskah memuat dikotomi harga berpangkat dan harga logaritmik, ditambah nilai kecil untuk relasi ekuivalensi fuzzy.

## Risiko

- Bukti-buktinya pendek; penelaah dapat menilai gagasan ini kurang dalam tanpa Q.1 atau Q.2.
- Kemungkinan ada pendahulu dengan nama lain, terutama pada klaster tanpa ketaksamaan segitiga.
- Arah penghalusan harus dijelaskan: taraf padat memecah kelas taraf jarang, bukan sebaliknya.

## Hal yang Gagal

- Dugaan awal bahwa harga relasi ekuivalensi fuzzy selalu 1 gugur: untuk dua taraf tampaknya 1, tetapi $(2,3,6)$ memaksa $7/6$.
- Hitungan tangan yang menyatakan $k=(3,4,8,10)$ layak untuk $(3,4,8,9)$ salah, karena melewatkan klaster $3+3+2$ pada taraf ketiga. Pencarian lengkap memberi $9/8$.
- Untuk titik di bidang, menggabungkan paritas sel dari semua skala menumpuk satu faktor per taraf, sehingga cara itu tidak memberi konstanta.
