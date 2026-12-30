# L-009: Penempatan Bobot pada Titik Graf dengan Jumlah Lingkungan Hampir Sama

- **Asal:** PB-025 (*Magic Labelings of Distance at Most 2*). Pelabelan ajaib menuntut semua jumlah lingkungan tepat sama; di sini penyimpangannya diminimumkan.
- **Tahap:** Rencana. Teorema 1 sampai 3 dan Akibat 4 terbukti dan **menunggu telaah** sesi lain.
- **Sesi:** 2026-12-30 pukul 08.32 WIB (penyusun).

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

## Yang Tidak Berhasil

- **Label $1,\dots,n$ lewat penggandaan titik.** Setiap titik diganti $t$ titik kembar supaya blok label besar meniru $+1$ dan blok kecil meniru $-1$. Cara ini gagal: jumlah label setiap kelompok kembar dapat dibuat sama, sehingga sebarannya selalu dapat dinolkan.
- **Membuat graf Teorema 3 teratur lewat komplemen** $\begin{pmatrix}M&J-M\\J-M&M\end{pmatrix}$. Gagal: pewarnaan $(x,x)$ dengan $\sum x=0$ selalu berjumlah nol.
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

Pencarian lokal hanya memberi batas atas. Rumus Teorema 2 melebihi batas sepele $rR$ untuk $r$ kecil; manfaatnya baru terasa untuk $r$ sekitar ratusan. Karena batasnya tidak pernah dilampaui, uji ini belum memeriksa bagian pengacakan ulang.

## Pertanyaan dan Dugaan

- **Q.1.** Apakah $s(G)=O(n\sqrt r)$ untuk semua $r$, tanpa $\sqrt{\log r}$?
- **Q.2.** Apakah Teorema 3 berlaku untuk graf teratur?
- **Q.3.** Berapa sebaran graf teratur acak? Hitungan kasar momen pertama, $n!\cdot(\Delta/(n\sqrt r))^n\approx1$, menyarankan orde $\sqrt r$, tanpa faktor $n$. Ini heuristik, bukan dugaan yang sudah diuji; pencarian lokal belum mendekati nilai itu.
- **Q.4.** Kesukaran untuk label $1,\dots,n$ (terbuka juga pada sumber nomor 2 untuk sebaran nol).

## Penilaian Jujur

- Teorema 1 berbukti beberapa baris. Nilainya terletak pada ketajaman ordenya bersama Teorema 2.
- Teorema 2 memakai alat baku. Pembagian blok berlangkah yang membuat batasnya bebas dari $n$ mungkin dinilai rutin oleh ahli diskrepansi.
- Teorema 3 cukup dekat dengan hasil yang dikutip. Versi graf teratur akan jauh lebih kuat.
- Agar layak menjadi artikel, sedikitnya satu dari Q.1, Q.2, atau Q.3 perlu terjawab.

## Rencana

1. Telaah Teorema 1 sampai 3 pada sesi lain, dan baca isi sumber nomor 1 bila tersedia.
2. Tulis lengkap batas tanpa logaritma untuk $r=\Theta(n)$, lalu periksa apakah hasil nomor 8 mencakup entri bertanda (Q.1).
3. Buat versi teratur untuk Teorema 3 (Q.2). Gagasan: susun baris dan kolom dari matriks Hadamard supaya derajatnya tetap, bukan menambal graf akhirnya.
4. **Titik keputusan.** Bila Q.1 dan Q.2 sama-sama macet setelah tiga sesi, turunkan target menjadi hasil terburuk sampai faktor $\sqrt{\log r}$ dan pusatkan pada algoritma.
5. Algoritma praktis: pencarian lokal dengan sertifikat spektral, dibandingkan dengan program bilangan bulat pada anggaran yang sama untuk rancangan turnamen nyata.
6. **Jalan mundur:** Teorema 1 dan 2, contoh bidang proyektif, dan sertifikat spektral untuk rancangan turnamen terbit membentuk artikel pendek.

## Risiko

- Isi artikel O'Neal dan Slater belum terbaca; batas umum untuk graf teratur mungkin sudah ada di sana, walaupun kata kuncinya tidak menyebut spektrum.
- Batas spektral lemah bila ada satu nilai eigen dekat nol, seperti pada graf teratur acak.

## Langkah Berikutnya

1. Penguji pada sesi lain: serang ketiga teorema, terutama hitungan ketergantungan pada Teorema 2 dan pemakaian sumber nomor 7.
2. Cari pendahulu dengan istilah *vector balancing with permutations*, *assignment discrepancy*, dan *balanced neighborhoods*.
3. Kerjakan Q.2.
