# L-007: Perubahan Paling Sedikit agar Relasi Fuzzy Transitif terhadap Suatu T-Norm

- **Asal:** gagasan baru, berdekatan dengan L-005 (revisi paling sedikit), tetapi objek dan syaratnya berbeda.
- **Tahap:** Tampil sebagai RS-0007 (2026-12-29 pukul 05.32 WIB). Proposisi 1, Teorema 2, Akibat 3, dan Proposisi 4 **lolos telaah**. Teorema 5 dan Akibat 6 (menjawab Dugaan 1) juga **lolos telaah** pada 2026-12-29. Teorema 7, 8, Proposisi 9, dan Akibat 10 **lolos telaah** pada 2026-12-29 pukul 05.32 WIB. Proposisi 11 **lolos telaah** pada 2026-12-29 pukul 08.32 WIB. Teorema 12 (penyuntingan berasio $3$ dengan ambang acak tertaut) dan Lema 12a **lolos telaah** pada 2026-12-29 pukul 11.32 WIB dan dimuat pada RS-0007 pada kurasi pukul 17.32 WIB.
- **Sesi:** 2026-12-28 pukul 20.32 WIB (penyusun); 2026-12-28 pukul 23.32 WIB (penguji Teorema 2, penyusun Teorema 5); 2026-12-29 pukul 02.32 WIB (penguji Teorema 5, penyusun Teorema 7 dan 8); 2026-12-29 pukul 05.32 WIB (penguji Teorema 7 dan 8, penyusun Proposisi 11, kurasi); 2026-12-29 pukul 08.32 WIB (penguji Proposisi 11, penyusun Teorema 12); 2026-12-29 pukul 11.32 WIB (penguji Teorema 12).

## Masalah

Relasi kemiripan atau pilihan yang diisi pakar jarang transitif. Cara lazim, yaitu penutup transitif, dapat mengubah banyak nilai sekaligus.

**Pertanyaan.** Berapa nilai paling sedikit yang harus diubah agar relasi fuzzy menjadi $T$-transitif, dan bagaimana mutu hampiran yang dapat dijamin bergantung pada t-norm $T$?

## Ketentuan

- $T$ t-norm kontinu kiri pada $[0,1]$ atau pada rantai berhingga $0<1<\dots<h$. Tulis $a*b=T(a,b)$ dan $a\to b=\max\{c:a*c\le b\}$. Maka $a*c\le b\iff c\le a\to b$.
- $R$ relasi refleksif pada $n$ titik, nilainya $x_{jk}$, $x_{jj}=1$ (nilai tertinggi). Versi **berarah** tidak menuntut simetri, dan hasil akhirnya prapeurutan fuzzy. Pada versi **simetris** hasilnya relasi kemiripan.
- Segitiga $(j,l,k)$ *rusak* bila $x_{jk}<x_{jl}*x_{lk}$. $\mathrm{OPT}$ ialah banyak busur (atau pasangan) paling sedikit yang diubah sehingga tidak ada segitiga rusak.

Untuk $T$ Łukasiewicz atau hasil kali, transformasi $d=1-x$ atau $d=-\ln x$ mengubah versi simetris menjadi *metric violation distance* (dengan batas atas $1$ atau dengan jarak $\infty$). Untuk $T=\min$ diperoleh *ultrametric violation distance*. Untuk nilai $\{0,1\}$ diperoleh *correlation clustering* (simetris) dan *transitivity editing* (berarah).

## Literatur yang Dibuka (2026-12-28)

1. [Cohen-Addad, Fan, Lee, dan de Mesmay, *Fitting Metrics and Ultrametrics with Minimum Disagreements*](https://arxiv.org/pdf/2208.13920). Algoritma MVD-PIVOT berasio $O(\log n)$ untuk metrik simetris, dan rasio konstan untuk ultrametrik. **Pendahulu utama**; algoritma di bawah adalah perumumannya. (Terbaca 100000 dari 141687 karakter.)
2. [*Improved Approximations for Ultrametric Violation Distance*](https://arxiv.org/pdf/2311.04533). Rasio $5$ untuk ultrametrik; menyebut bahwa pivot memberi $O(\min\{L,\log n\})$ dengan $L$ banyak nilai jarak. *Correlation clustering* APX-hard. (Terbaca sebagian.)
3. [Bandyapadhyay dkk. (2026), *How to Fix a Broken Metric*](https://arxiv.org/pdf/2610.07690). Kernel $6k$ titik, algoritma $2^{O(k)}n^{O(1)}$, dan rasio $O(\log\mathrm{OPT})$. Rasio konstan untuk metrik masih terbuka. Versi berarah tidak dibahas.
4. [*Metric Violation Distance: Revisited and Extended*](https://arxiv.org/pdf/1807.08078). Himpunan sisi dapat diperbaiki tepat bila mengenai semua siklus rusak. Pada graf umum tidak ada rasio konstan di bawah UGC.
5. [*Metric Testing* (2026)](https://arxiv.org/pdf/2611.01346), Remark 5.18: rasio $\lceil C\rceil$ untuk metrik bernilai pada $[1,C]$. Nilai $0$ tidak tercakup. (Terbaca sebagian.)
6. [Etgar dan Gilbert (2026), *Metric repair is two problems*](https://arxiv.org/pdf/2608.07715). Kajian empiris; versi berarah dan aljabar lain tidak dibahas.
7. [Weller dkk., *On Making Directed Graphs Transitive* (WADS 2009)](https://uni-marburg.de/de/fb12/arbeitsgruppen/algorith/paper/transitivity-editing-wads09.pdf). NP-lengkap, FPT, dan kernel $k(k+2)$ titik. Tidak ada hasil hampiran. [Versi jurnalnya (JCSS 2012)](https://fpt.akt.tu-berlin.de/publications/transitivity-editing-jcss12.pdf) menyatakan keberadaan algoritma hampiran polinomial untuk *Transitivity Editing* dan *Transitivity Deletion* sebagai **pertanyaan terbuka**.
8. [*Algorithms for the preordering problem*](https://arxiv.org/pdf/2502.14536). Rasio $4$ untuk versi **maksimisasi**. Versi minimisasi tidak dibahas. [*Partial Optimality in the Preordering Problem* (2026)](https://arxiv.org/html/2602.17346v1) juga tidak memuat hasil hampiran.
9. [Garmendia dan Recasens (2009), *How to make T-transitive a proximity relation*](https://recercat.cat/handle/2117/19223?show=full). Hampiran terhadap jarak Euclides untuk t-norm Archimedes, dan algoritma tersendiri untuk $\min$. Hanya abstrak yang terbaca; abstrak itu tidak menyebut banyak nilai yang diubah atau kompleksitas.

Dibuka pada sesi 23.32 WIB:

10. [*Handling LP-Rounding for Hierarchical Clustering and Fitting Distances by Ultrametrics* (FOCS 2025)](https://arxiv.org/pdf/2504.06700). Rasio $5$ deterministik untuk *ultrametric violation distance*. Metrik umum dan campuran ultrametrik dengan metrik tidak dibahas. (Terbaca 100000 dari 120833 karakter.)
11. [*Structural Tractability Frontiers for Metric Repair* (2026)](https://arxiv.org/pdf/2607.29649). Kompleksitas eksak pada graf tak berarah; tidak ada hasil hampiran atau versi berarah. (Terbaca sebagian.)
12. [Artikel IJFS tentang operasi asosiatif divisibel pada rantai berhingga](https://ijfs.usb.ac.ir/article_7756_3fd07989aa5b991cbabb5a2a33d7c881.pdf). Teorema 2.6 dan 2.7, dikutip dari Mayor dan Torrens (2005): t-norm divisibel pada rantai berhingga tepat jumlah ordinal blok Łukasiewicz.
13. [*Construction of t-norms*](https://en.wikipedia.org/wiki/Construction_of_t-norms) (Wikipedia). Teorema Mostert dan Shields: t-norm kontinu ialah jumlah ordinal blok Łukasiewicz dan blok hasil kali. Naskah nanti harus merujuk buku Klement, Mesiar, dan Pap.

Dibuka pada sesi 2026-12-29:

14. [*Maximal and maximum transitive relation contained in a given binary relation*](https://arxiv.org/pdf/1805.08953) dan [tesis Jha (2017)](https://libarchive.cmi.ac.in/theses/nitesh_cs2017.pdf) (terbaca 100000 dari 110671 karakter). Versi **maksimisasi** busur tersisa: rasio $\frac14$ umum dan $0.874$ bila graf dasarnya bebas segitiga (setara *Max-Dicut*). Ada digraf bebas segitiga dengan potongan berarah paling besar $\frac m4+cm^{4/5}$. Banyak busur yang dihapus tidak dihampiri.
15. [Veldt, Gleich, dan Wirth, *Unifying Sparsest Cut, Cluster Deletion, and Modularity Clustering*](https://arxiv.org/pdf/1712.05825). Rasio $2$ untuk *cluster deletion* dengan LP, ambang $\frac12$, dan pivot. **Pendahulu utama Teorema 7** untuk kasus simetris; versi berarah tidak dibahas.
16. [*Simple 2-approximations for bad triangle transversals* (2026)](https://arxiv.org/html/2602.04463v1). Hanya graf tak berarah; *cluster deletion* sukar dihampiri di bawah $\frac{2137}{2136}$.
17. [*Evaluating Bivariate Causal Statements Based on Mutual Compatibility* (2026)](https://arxiv.org/pdf/2606.00278). Memakai *acyclic transitivity editing* dengan heuristik serakah tanpa jaminan. Ini contoh penerapan untuk Akibat 10.
18. [*Approximating Transitivity in Directed Networks*](https://arxiv.org/pdf/0809.0188). Masalahnya reduksi transitif, jadi berbeda.

Dibuka pada sesi 2026-12-29 pukul 08.32 WIB:

19. [Chawla dkk., *Near Optimal LP Rounding Algorithm for Correlation Clustering*](https://ar5iv.labs.arxiv.org/html/1412.0681) (terbaca 100000 dari 175734 karakter). Pivot dengan pilihan titik saling bebas, rasio $2.06$ pada graf lengkap; keluarga pembulatannya tidak dapat di bawah $2.025$. Graf berarah tidak dibahas.
20. [*Improved Approximation Algorithms for Chromatic and Pseudometric-Weighted Correlation Clustering* (2025)](https://arxiv.org/html/2505.21939v2). Hanya graf tak berarah; rasio $\frac{10}3$ dan $2.15$.

Tiga pencarian (*transitivity editing* dengan pembulatan LP, *closest partial order*, ambang acak berarah) tidak menemukan rasio $3$ atau pendahulu lain untuk versi minimisasi berarah.

Tesis diploma Weller (2009) gagal dibuka (robots.txt tidak terbaca), juga dari alamat penulisnya pada 2026-12-29.

Versi TMLR (2026) dari pendahulu nomor 8 gagal dibuka (dicoba lagi dua kali pada 2026-12-29), jadi pemeriksaannya masih memakai versi arXiv.

**Celah.** Pada artikel yang diperiksa, (a) versi minimisasi berarah belum memiliki jaminan hampiran, bahkan untuk digraf biasa; (b) literatur $T$-transitif dan literatur perbaikan metrik belum dihubungkan; (c) peran struktur $T$ terhadap rasio belum dibahas.

## Hasil

### Proposisi 1 (batas umum). Terbukti, lolos telaah

1. *$S$ dapat diperbaiki tepat bila tidak ada lintasan di luar $S$ yang melanggar busur di luar $S$; perbaikannya penutup-$T$ dari $R$ di luar $S$.* Penutup itu adalah relasi $T$-transitif terkecil yang memuat nilai di luar $S$.
2. *Untuk setiap $T$, masalahnya memuat correlation clustering (simetris) dan transitivity editing (berarah).* Bila nilai $R$ hanya $0$ dan $1$, penutup pada butir 1 juga bernilai $0$ dan $1$ untuk $T$ apa pun, jadi nilai antara tidak pernah menguntungkan. Akibatnya masalah ini NP-hard untuk setiap t-norm, dan versi simetrisnya APX-hard.
3. *Versi galat terbesar mudah.* Untuk toleransi $\delta$, ada relasi $T$-transitif dalam $[R-\delta,R+\delta]$ tepat bila penutup-$T$ dari batas bawahnya tidak melebihi batas atasnya. Jadi kesukaran berasal dari menghitung banyak perubahan.

### Teorema 2 (PIVOT untuk setiap t-norm, juga berarah). Terbukti, lolos telaah

**Algoritma.** Pilih $i$ acak seragam. Untuk setiap $j,k$ yang tersisa, geser $x_{jk}$ ke titik terdekat pada selang $[\mathrm{lo}_i,\mathrm{hi}_i]$ dengan
$$\mathrm{lo}_i=x_{ji}*x_{ik},\qquad\mathrm{hi}_i=\min\{x_{ij}\to x_{ik},\;x_{ki}\to x_{ji}\}.$$
Buang $i$ dan ulangi. Waktunya $O(n^3)$.

*Misalkan $T$ kontinu kiri mana pun dan nilainya memakai paling banyak $h+1$ taraf ($h=\infty$ boleh). Hasilnya $T$-transitif dan*
$$\mathbb E[\text{biaya}]\le c\cdot\min\{h,\;H_n-\tfrac32\}\cdot\mathrm{OPT},\qquad c=3\text{ (simetris)},\quad c=6\text{ (berarah)}.$$

**Akibat 3.** *Transitivity editing pada digraf memiliki algoritma acak polinomial berasio harapan $6$* ($h=1$). Untuk skala linguistik dengan $h+1$ label rasionya paling besar $6h$, tidak bergantung pada $n$ maupun $T$.

*Bukti.* Misalkan $x'$ nilai sesudah pivot $i$.

(a) *Selang tidak kosong dan $x'$ terkendali.* $x_{ij}*x_{ji}*x_{ik}\le x_{ik}$ memberi $\mathrm{lo}_i\le x_{ij}\to x_{ik}$; bagian lain setangkup. Selain itu
$$\mathrm{hi}_{jl}*\mathrm{hi}_{lk}\le\mathrm{hi}_{jk},\qquad \mathrm{lo}_{jl}*\mathrm{hi}_{lk}\le\mathrm{lo}_{jk},\qquad \mathrm{hi}_{jl}*\mathrm{lo}_{lk}\le\mathrm{lo}_{jk}.\tag{1}$$
Yang pertama memakai $(a\to b)*(b\to c)\le a\to c$. Yang kedua: $x_{ji}*x_{il}*(x_{il}\to x_{ik})\le x_{ji}*x_{ik}$.

(b) *Tidak ada segitiga rusak baru.* Misalkan $(j,l,k)$ tidak rusak sebelum pivot. Bila $x'_{jl}$ atau $x'_{lk}$ dinaikkan, nilainya menjadi $\mathrm{lo}$ dan (1) memberi $x'_{jl}*x'_{lk}\le\mathrm{lo}_{jk}\le x'_{jk}$. Bila tidak ada yang dinaikkan dan $x'_{jk}\ge x_{jk}$, segitiganya jelas tetap baik. Bila $x_{jk}$ diturunkan, $x'_{jk}=\mathrm{hi}_{jk}\ge x'_{jl}*x'_{lk}$.

(c) *Perubahan searah.* Untuk pivot berikutnya $i'$, (1) dengan $l=i'$ memberi $\mathrm{lo}_{i'}\le\mathrm{hi}_i$, dan bentuk residunya memberi $\mathrm{hi}_{i'}\ge\mathrm{lo}_i$. Jadi nilai yang pernah dinaikkan ke $\mathrm{lo}_i$ tidak akan diturunkan, dan sebaliknya. Akibatnya satu busur berubah paling banyak $h$ kali. Nilai akhir tetap di setiap selang sebelumnya, sehingga hasilnya $T$-transitif.

(d) *Banyak perubahan satu busur.* Misalkan $B$ himpunan titik $i$ yang membuat $jk$ harus berubah bila $i$ menjadi pivot. Menurut (b), $B$ tidak pernah bertambah. Bila pivotnya $i\in B$ dan $x_{jk}$ naik ke $\mathrm{lo}_i$, semua $i'\in B$ dengan $\mathrm{lo}_{i'}\le\mathrm{lo}_i$ keluar dari $B$: bila $x_{ji'}$ dan $x_{i'k}$ tidak naik, batasnya tidak lebih dari $\mathrm{lo}_{i'}\le\mathrm{lo}_i$; bila ada yang naik, pakai (1). Arah turun serupa, dan titik yang meminta arah sebaliknya keluar menurut (c). Jadi sisa $B$ paling banyak peringkat $i$ dikurangi satu, sedangkan pivot $j$ atau $k$ menghentikan proses. Dengan $b=|B|$, harapannya paling besar $f(b)$ dengan
$$(b+2)f(b)=b+\sum_{r<b}f(r)\ \Rightarrow\ f(b)-f(b-1)=\tfrac1{b+2}\ \Rightarrow\ f(b)=H_{b+2}-\tfrac32\le H_n-\tfrac32 .$$

(e) *Pembebanan.* Untuk segitiga rusak $t$ pada $R$, misalkan $p_t$ peluang bahwa pada saat pivot pertama jatuh di $t$, $t$ masih rusak. Menurut (b), setiap perubahan berasal dari segitiga yang rusak sejak awal, jadi $\mathbb E[\text{biaya}]\le\sum_tp_t$. Bersyarat pada kejadian itu, pivotnya seragam di antara ketiga titik $t$. Jadi untuk busur $e$, $\sum_{t\ni e}p_t=3\,\mathbb E[\#\{t\text{ rusak yang dikenai lewat titik di hadapan }e\}]\le3\kappa\,\mathbb E[\text{banyak perubahan }e]$. Di sini $\kappa=1$ pada versi simetris (segitiga dihitung sebagai himpunan tiga titik) dan $\kappa=2$ pada versi berarah, karena batas $\mathrm{hi}$ terdiri atas dua syarat. Maka $p_t/(c\min\{h,H_n-\frac32\})$ ialah kemasan pecahan segitiga rusak, dan nilainya paling besar $\mathrm{OPT}$ karena setiap perbaikan mengenai semua segitiga rusak. $\square$

**Penilaian jujur.** Algoritma dan kerangka pembebanannya milik pendahulu nomor 1. Yang baru menurut artikel yang diperiksa: berlaku berarah, untuk semua t-norm, sifat searah (c), konstanta eksplisit $H_n-\frac32$, dan batas taraf untuk selain ultrametrik.

### Proposisi 4 (PIVOT tidak dapat lebih baik untuk $\min$). Terbukti, lolos telaah

*Untuk $T=\min$ ada contoh simetris dengan $\mathrm{OPT}=1$, $n=\Theta(3^h)$, dan $\mathbb E[\text{biaya}]\ge\frac h3$.* Ambil pasangan $j,k$ bernilai $0$, dan $3^{h-q}$ titik bernilai $q$ terhadap keduanya untuk $q=1,\dots,h$; antartitik nilainya minimum kedua taraf. Mengubah $x_{jk}$ menjadi $h$ sudah cukup. Di antara $j,k$ dan titik bertaraf $\ge q$, peluang pivot pertama bertaraf tepat $q$ paling sedikit $\frac13$, dan saat itu $x_{jk}$ naik ke $q$. $\square$

Padahal versi simetris $\min$ memiliki rasio $5$ (pendahulu nomor 2). Jadi struktur $T$ berpengaruh, dan PIVOT sendiri tidak menangkapnya.

### Telaah Sesi 23.32 WIB terhadap Teorema 2

- (a) sampai (c) diperiksa ulang satu per satu, termasuk ketiga kedudukan pivot pada segitiga berarah $(j,i,k)$, $(i,j,k)$, dan $(j,k,i)$. Semuanya benar.
- (d) arah turun berarah: bila $x_{i'j}$ dinaikkan, $\mathrm{lo}_{i'j}*\mathrm{hi}_{jk}\le\mathrm{lo}_{i'k}\le x'_{i'k}$; bila $x_{i'k}$ diturunkan, $\mathrm{hi}_{i'j}*\mathrm{hi}_{jk}\le\mathrm{hi}_{i'k}$. Jadi batas atas $i'$ tidak kurang dari $\mathrm{hi}_i$. Syarat kedua setangkup.
- (e) $\kappa=2$ benar: satu penurunan busur $jk$ dapat dipicu oleh $(i,j,k)$ dan $(j,k,i)$ sekaligus, sedangkan kenaikan hanya oleh $(j,i,k)$. Kenaikan dan penurunan tidak mungkin diminta bersamaan karena $\mathrm{lo}\le\mathrm{hi}$.
- Kebaruan Akibat 3: empat pencarian dengan istilah lain (*closest preorder*, *directed metric violation*, *partial order aggregation*, *transitivity editing approximation*) tidak menemukan pendahulu. Akibat 3 menjawab bagian *Transitivity Editing* dari pertanyaan terbuka pada pendahulu nomor 7. Buktinya pendek, jadi nilainya bergantung pada Teorema 5 dan percobaan.

## Teorema 5: Rasio Ditentukan oleh Blok Terbesar. Terbukti, lolos telaah

T-norm divisibel pada rantai berhingga ialah jumlah ordinal blok Łukasiewicz (sumber nomor 12). Tulis idempotennya $0=e_0<e_1<\dots<e_m=h$, $\eta_s=e_s-e_{s-1}$, dan $\eta(T)=\max_s\eta_s$. Jadi $\eta(\min)=1$ dan $\eta(\text{Łukasiewicz})=h$. Semua pernyataan di bawah untuk versi **simetris**.

**Teorema 5.** *Untuk setiap t-norm divisibel $T$ pada rantai berhingga, ada algoritma acak polinomial berasio harapan paling besar*
$$253\bigl(1+6\min\{\eta(T)-1,\;H_n-\tfrac32\}\bigr).$$
*Rasionya tidak bergantung pada banyak blok.* Ini membuktikan Dugaan 1. Untuk $\eta(T)\le2$ faktor kedua hilang, karena setiap jarak dalam $\{1,2\}$ memenuhi ketaksamaan segitiga.

**Struktur.** Tulis $\varphi(v)=\max\{s:e_s\le v\}$. Karena $e_s$ idempoten, $\{x\ge e_s\}$ pada relasi $T$-transitif adalah relasi ekuivalen, jadi $\varphi(x)$ suatu ultrametrik (hierarki). Bila $j\sim j'$ pada tingkat $s$ dan $x_{jk}<e_s$, maka $x_{jk}=x_{j'k}$. Jadi di antara dua tingkat berurutan, relasi itu adalah metrik berjarak $1,\dots,\eta_s$ pada kelas-kelasnya. Sebaliknya, setiap hierarki dengan metrik seperti itu pada setiap induk menghasilkan relasi $T$-transitif.

**Mengapa tidak cukup memakai hierarki hampiran apa adanya.** Bila dua titik $a,j$ yang barisnya berbeda tergabung keliru dalam satu kelas, hierarkinya hanya salah satu pasang, tetapi nilainya salah pada $\Theta(n)$ pasang. Contoh `jebakan(N)`: biayanya $N+1$, padahal $\mathrm{OPT}=0$.

**Algoritma.**

1. Hitung hierarki $H$ untuk $\varphi(x)$ dengan algoritma berasio $5$ (sumber nomor 10).
2. *Perbaikan.* Untuk setiap kelas $A$ tingkat $s$ dengan induk $P\ne A$, tulis $E_A=P\setminus A$ dan $m_A(k)$ nilai terbanyak dari $x_{jk}$, $j\in A$. Titik $j\in A$ dijadikan kelas tunggal mulai tingkat $s$ bila barisnya berbeda dari $m_A$ pada lebih dari $c|A|$ titik di $E_A$. Ambil $c=0.6$. Hasilnya hierarki $H''$.
3. Pada setiap induk $H''$, beri setiap pasangan kelas nilai terbanyaknya di dalam blok, lalu jalankan PIVOT dengan peluang sebanding ukuran kelas.

**Lema 5a (perbaikan).** *Untuk hierarki $H$ sembarang dan relasi $T$-transitif $x^*$ sembarang, tulis $\varepsilon=\#\{x\ne x^*\}$, $\Delta=\#\{H\ne\varphi(x^*)\}$, $\iota=\#\{H\ne\varphi(x)\}$ (pasangan tak terurut). Ada relasi $T$-transitif berhierarki $H''$ dengan biaya paling besar*
$$\iota+\Bigl(6\Delta+\tfrac{14\varepsilon+2\Delta}{c}\Bigr)+2\bigl((8+6c)\Delta+14\varepsilon\bigr)+\varepsilon .$$

*Bukti.* Tulis $\Delta_j$ dan $\varepsilon_j$ untuk banyak pasangan salah yang memuat $j$; jumlahnya $2\Delta$ dan $2\varepsilon$. Titik $j\in A$ disebut *baik* bila kelas tingkat $s$ dari $j$ pada $x^*$ memuat paling sedikit $\frac23|A|$ titik $A$; selain itu *buruk*. Titik baik di $A$ berada pada satu bagian $A_0$ yang sama. Bila $j$ buruk pada $A$, maka $\Delta_j\ge\frac13|A|$.

(i) *Baris terbanyak hampir benar.* Misalkan $A_0$ ada dan $k\in E_A$ tidak sekelas dengan $A_0$ pada tingkat $s$ di $x^*$. Maka $x^*_{jk}=v$ sama untuk semua $j\in A_0$. Misalkan $W_A$ banyak $k$ seperti itu dengan $m_A(k)\ne v$. Bila $q$ anggota $A_0$ salah pada $k$, maka $|A_0|-q\le|A|-|A_0|+q$, jadi $q\ge\frac16|A|$. Akibatnya $W_A|A|\le6\,\varepsilon(A_0,E_A)$. Bila $k\in E_A$ justru sekelas dengan $A_0$ di $x^*$, nilai $x^*_{jk}$ dapat berbeda-beda, tetapi $H$ memisahkan $j$ dan $k$, sehingga pasangan itu terhitung pada $\Delta_j(E_A)$. Jadi untuk setiap titik baik
$$\mathrm{ham}_{E_A}(x_j,m_A)\le\varepsilon_j(E_A)+\Delta_j(E_A)+W_A.\tag{2}$$
Setiap pasangan terurut $(j,k)$ muncul pada paling banyak satu $(A,E_A)$, yaitu pada tingkat $H$ memisahkannya. Jadi jumlah ruas kanan (2) paling besar $2\varepsilon+2\Delta+12\varepsilon$.

(ii) *Biaya pemisahan.* Memisahkan $j$ dari $A$ berbiaya paling besar $|A|$, dan terjadi sekali per titik. Titik buruk: $|A|\le3\Delta_j$. Titik baik: $|A|$ kurang dari $\frac1c$ kali ruas kanan (2). Jumlahnya paling besar $6\Delta+\frac{14\varepsilon+2\Delta}c$.

(iii) *Simpangan baris.* Misalkan $U$ jumlah selisih baris terhadap $m_A$ untuk semua titik yang tidak dipisahkan. Titik baik memberi paling besar $14\varepsilon+2\Delta$ menurut (2). Untuk titik buruk, misalkan $A_{s_1}\supseteq A_{s_1+1}\supseteq\cdots$ kelas $j$ sejak tingkat buruk pertama. Simpangannya pada tingkat $s$ paling besar $\min\{c|A_s|,\,|A_{s-1}|-|A_s|\}$. Suku pertama dibatasi $c|A_{s_1}|$ dan sisanya **berteleskop**, jadi jumlahnya paling besar $(1+c)|A_{s_1}|\le3(1+c)\Delta_j$. Inilah alasan banyak blok tidak muncul pada rasio. Jadi $U\le(8+6c)\Delta+14\varepsilon$.

(iv) *Nilai dari wakil acak.* Pilih satu wakil acak seragam pada setiap kelas $H''$ dan beri pasangan kelas $(A'',B'')$ nilai $x^*_{a_0b_0}$ yang dijepit ke blok induknya. Penjepitan mempertahankan ketaksamaan segitiga, jadi hasilnya $T$-transitif. Untuk $(j,k)$ dan $(a_0,b_0)$ acak saling bebas,
$$\Pr[x_{jk}\ne x_{a_0b_0}]\le\Pr[x_{jk}\ne m_A(k)]+\Pr[x_{a_0k}\ne m_A(k)]+\Pr[x_{a_0k}\ne m_B(a_0)]+\Pr[x_{a_0b_0}\ne m_B(a_0)].$$
Dikalikan ukurannya lalu dijumlahkan, hasilnya paling besar $2U$. Kesalahan $x_{a_0b_0}\ne x^*_{a_0b_0}$ menambah paling besar $\varepsilon$. Pasangan yang nilainya di luar blok sudah terhitung pada $\iota$ atau pada biaya pemisahan.

Jumlah semua suku memberi batas pada lema. $\square$

*Bukti Teorema 5.* Ambil $x^*$ optimum. Karena $\varphi(x^*)$ ultrametrik dengan paling banyak $\mathrm{OPT}$ kesalahan, $\iota\le5\,\mathrm{OPT}$ dan $\Delta\le6\,\mathrm{OPT}$. Dengan $\varepsilon=\mathrm{OPT}$ dan $c=0.6$, Lema 5a memberi relasi berhierarki $H''$ dengan biaya paling besar $K\,\mathrm{OPT}$, $K=166+\frac{26}c+72c<253$.

Setelah $H''$ tetap, setiap induk menjadi masalah metrik berbobot $w=|A''||B''|$ dengan jarak $1,\dots,\eta_s$. Misalkan $V$ nilai terbanyak di dalam blok, dan $d^*$ metrik terbaik dengan biaya $q\le K\,\mathrm{OPT}$. Bila $d^*\ne V$ pada suatu pasangan, biayanya di sana paling sedikit $\frac w2$. Jadi $V$ berjarak paling besar $2q$ dari metrik $d^*$ menurut bobot $w$. Bobot $w$ sama dengan menyalin setiap kelas sebanyak anggotanya, dan PIVOT pada salinan itu selalu memberi hasil yang seragam per kelas. Banyak titik salinan paling besar $n$ dan setiap nilai berubah paling banyak $\eta_s-1$ kali, sehingga Teorema 2 memberi rasio $\rho=3\min\{\eta_s-1,H_n-\frac32\}$. Biaya akhirnya paling besar $q+\rho\cdot2q$. $\square$

### Akibat 6 (cukup menyelesaikan bloknya). Terbukti, lolos telaah

*Misalkan $T$ t-norm kontinu pada $[0,1]$ atau t-norm divisibel pada rantai berhingga, dan masalah metrik pada setiap bloknya memiliki algoritma polinomial berasio $\rho$. Maka masalah untuk $T$ memiliki rasio $253(1+2\rho)$. Sebaliknya, rasio $\rho$ untuk $T$ memberi rasio $\rho$ untuk setiap bloknya.*

*Bukti.* Arah pertama sama dengan bukti Teorema 5. Pada kasus kontinu, menurut teorema Mostert dan Shields bloknya Łukasiewicz atau hasil kali (sumber nomor 13). Tingkat $s$ diganti dengan blok dan idempoten yang muncul pada $x$ dan $x^*$; banyaknya berhingga. Nilai hasil penjepitan boleh sama dengan ujung atas blok $b$: bila $x_{AB}=b$ dan nilai di dalam $A$ paling sedikit $b$, syarat $T$-transitif tetap dipenuhi. Bobot diganti salinan titik; dari hasil pada salinan, wakil acak per kelas memberi harapan biaya yang tidak lebih besar. Arah kedua: instance blok $[a,b]$ adalah instance $T$, dan hasilnya dijepit ke $[a,b]$ tanpa menambah biaya. $\square$

Akibatnya, *semua* t-norm kontinu memiliki hampiran berasio konstan tepat bila blok Łukasiewicz (metrik terbatas) dan blok hasil kali (metrik dengan jarak $\infty$) memilikinya. Keberadaan rasio konstan untuk metrik masih terbuka (pendahulu nomor 3).

**Penilaian jujur.** Konstanta $253$ tidak dioptimalkan dan jauh dari praktis. Nilainya teoretis: struktur $T$ yang menentukan kesukaran hanyalah blok terbesarnya. Yang diandalkan dari luar ialah algoritma berasio $5$ untuk ultrametrik.

### Telaah Sesi 2026-12-29 terhadap Teorema 5 dan Akibat 6

Semua langkah dirunut ulang dan tidak ada yang patah. Yang diperiksa khusus:

- *(2) dan tetapan $\frac16$.* Nilai $v$ muncul paling sedikit $|A_0|-q$ kali dan nilai lain paling banyak $|A|-|A_0|+q$ kali, jadi $q\ge|A_0|-\frac12|A|\ge\frac16|A|$. Pasangan terurut $(j,k)$ memang hanya muncul pada satu $(A,E_A)$, termasuk bila satu kelas bertahan pada beberapa tingkat (di sana $E_A=\varnothing$).
- *Teleskop (iii).* Benar juga bila titik $j$ dipisahkan pada tingkat yang lebih rendah; jumlahnya hanya terpotong.
- *(iv) untuk kelas tunggal hasil pemisahan.* Bila $A''=\{j\}$, dua suku pertama bernilai nol, dan pasangan $j$ dengan sisa $A$ sudah dibayar pada biaya pemisahan.
- *Penjepitan.* Ketaksamaan segitiga bertahan pada keempat kedudukan nilai (di atas blok, di bawah blok, dan campuran).
- *Tetapan.* $5+(36+\frac{26}c)+(124+72c)+1=166+\frac{26}c+72c$, yaitu $252.6$ pada $c=0.6$.
- *PIVOT pada salinan.* Jarak antarkelas tidak pernah menjadi $0$, dan salinan selalu berakhir seragam karena jarak antarsalinan tetap $0$.

Dua penjelasan ditambahkan untuk Akibat 6. Pertama, algoritma tidak mengetahui $x^*$, tetapi $x^*$ boleh dipilih sebagai penutup-$T$ (Proposisi 1), sehingga idempoten yang muncul pada $x^*$ berasal dari nilai $x$, ujung bloknya, atau $0$. Jadi tingkat dapat dihitung dari $x$ saja. Kedua, isomorfisme blok ke blok baku dianggap dapat dihitung.

## Teorema 7 dan 8: Penghapusan Berasio $2$ dan Penyuntingan Berasio $4$. Terbukti, lolos telaah

Bagian ini menjawab Q.1 dan memperkecil konstanta $6$ pada Akibat 3. Di sini $D=(V,A)$ digraf biasa ($h=1$).

**Program linear.** Peubah $d_{ij}\in[0,1]$ untuk setiap pasangan terurut ($d_{ij}=1$ berarti tidak ada busur), dengan $d_{ik}\le d_{ij}+d_{jk}$.

- *Penghapusan:* $d_{ij}=1$ untuk $ij\notin A$; minimumkan $\sum_{ij\in A}d_{ij}$.
- *Penyuntingan:* minimumkan $\sum_{ij\in A}d_{ij}+\sum_{ij\notin A}(1-d_{ij})$.

**Algoritma (LP-PIVOT dengan keputusan tetap).** Setiap pasangan terurut berstatus *belum diputus*, $+$, atau $-$. Pasangan disebut *masuk* bila berstatus $+$, atau belum diputus dan $d<\frac12$. Pada pivot $p$, tulis $O$ himpunan $k$ yang masih ada dengan $pk$ masuk, dan $I$ himpunan $k$ dengan $kp$ masuk. Lalu:

1. putuskan semua pasangan yang memuat $p$ menurut status masuknya;
2. putuskan $xy$ menjadi $+$ untuk $x\in I$, $y\in O$, $x\ne y$;
3. putuskan $xy$ menjadi $-$ bila $x\in O,y\notin O$ atau $y\in I,x\notin I$.

Buang $p$ dan ulangi. Hasilnya semua busur berstatus $+$.

**Teorema 7.** *LP-PIVOT memberi hampiran berasio $2$ untuk Transitivity Deletion, dan dapat dibuat deterministik.*

**Teorema 8.** *LP-PIVOT memberi hampiran berasio $4$ untuk Transitivity Editing, dan dapat dibuat deterministik.*

Berbeda dengan pivot pada graf tak berarah, titik di $I\cup O$ tidak dibuang bersama $p$, karena prapeurutan tidak membagi titik ke dalam kelas. Status tetap menggantikan pembuangan itu.

*Bukti.*

**(a) Lema keputusan.** *Setiap pasangan diputus sekali tanpa pertentangan, dan pada setiap saat berlaku: bila $ij$ dan $jk$ masuk dan salah satunya berstatus $+$, maka $ik$ berstatus $+$.*

Misalkan $ij$ menjadi $+$ pada pivot $q$, jadi $i\in I(q)$ dan $j\in O(q)$. Bila $jk$ masih masuk sesudahnya, maka $k\in O(q)$, sebab kalau tidak $jk$ diputus $-$. Jadi $ik$ diputus $+$. Kasus $jk$ berstatus $+$ setangkup.

Dua macam pertentangan mungkin terjadi.

- *$xy$ berstatus $-$ tetapi diminta $+$ oleh $p$,* yaitu $xp$ dan $py$ masuk. Misalkan status $-$ berasal dari $q$ dengan $x\in O(q)$, $y\notin O(q)$. Karena $xp$ tetap masuk, $p\in O(q)$. Karena $py$ tetap masuk, $y\in O(q)$. Mustahil. Sebab yang lain ($y\in I(q)$, $x\notin I(q)$) setangkup.
- *$xy$ berstatus $+$ tetapi diminta $-$ oleh $p$,* misalnya $px$ masuk dan $py$ tidak. Menurut pernyataan di atas untuk $p,x,y$, pasangan $py$ berstatus $+$. Mustahil.

Pada satu pivot, butir 2 dan 3 tidak pernah meminta hal yang berlawanan, karena $x\in I$ dan $y\in O$ pada butir 2.

**(b) Hasilnya transitif.** Misalkan $ij$ dan $jk$ berakhir $+$, dan lihat pivot pertama di antara $i,j,k$. Status pasangan yang memuat pivot langsung final. Bila pivotnya $j$, maka $i\in I$ dan $k\in O$, jadi $ik$ menjadi $+$. Bila pivotnya $i$, maka $j\in O$. Karena $jk$ tidak berakhir $-$, butir 3 memaksa $k\in O$, jadi $ik$ menjadi $+$. Pivot $k$ setangkup.

**(c) Penghapusan tidak menambah busur.** Bila $xp$ dan $py$ masuk, maka $d_{xy}\le d_{xp}+d_{py}<1$ (keduanya belum diputus) atau $xy$ sudah $+$. Karena $d=1$ pada bukan busur, $xy\in A$.

**(d) Pasangan yang memuat pivot.** Yang belum diputus dan ditolak memiliki $d\ge\frac12$; yang diterima memiliki $1-d>\frac12$. Jadi biayanya paling besar $2$ kali suku LP-nya.

**(e) Pasangan di hadapan pivot.** Lihat pola $(i,j,k)$, yaitu $ij$ dan $jk$ dengan $ik$ sebagai pembanding, dan $a=d_{ij}$, $b=d_{jk}$, $c=d_{ik}\le a+b$. Pola ini memicu tiga kejadian: pivot $i$ memutus $jk$ menjadi $-$, pivot $k$ memutus $ij$ menjadi $-$, dan pivot $j$ memutus $ik$ menjadi $+$. Menurut (a), kejadian yang memutus pasangan baru hanya muncul bila ketiga pasangannya belum diputus.

Satu keputusan $-$ dapat dipicu oleh dua pola sekaligus, yaitu $jk$ oleh $(i,j,k)$ dan $(j,k,i)$ pada pivot $i$. Pada keadaan itu biaya dan suku LP-nya dibagi dua. Tulis bobotnya $\alpha,\beta\in\{\frac12,1\}$ untuk $jk$ dan $ij$. Keputusan $+$ hanya dipicu satu pola.

Pivot dipilih seragam, jadi cukup dibandingkan jumlah biaya dan jumlah suku LP pada ketiga pivot dalam satu pola.

*Penghapusan.* Hanya keputusan $-$ yang berbiaya.

- $a,b<\frac12\le c$: biayanya $\alpha+\beta$ dan LP-nya $\alpha b+\beta a+c$, dengan $a+b\ge c\ge\frac12$. Maka $2(\alpha b+\beta a+c)\ge\min\{\alpha,\beta\}+1\ge\alpha+\beta$.
- Tepat satu dari $a,b$ di bawah $\frac12$ dan $c\ge\frac12$: satu kejadian, dan pasangan yang diputus memiliki $d\ge\frac12$. Rasionya paling besar $2$.
- $c<\frac12$: tidak ada biaya.

*Penyuntingan.* Untuk $a,b<\frac12\le c$ rasionya paling besar:

| $ij$, $jk$, $ik$ | Biaya | Suku LP (dengan $c\le a+b$) | Rasio |
| --- | --- | --- | --- |
| busur, busur, bukan | $\alpha+\beta+1$ | $\alpha b+\beta a+1-c$ | $3$, $\frac{10}3$, $4$ untuk $(\alpha,\beta)=(1,1),(1,\frac12),(\frac12,\frac12)$ |
| busur, busur, busur | $\alpha+\beta$ | $\alpha b+\beta a+c$ | $2$ |
| busur, bukan, bukan | $\beta+1$ | $\alpha(1-b)+\beta a+1-c$ | $3$ |
| bukan, bukan, bukan | $1$ | $\alpha(1-b)+\beta(1-a)+1-c\ge\frac12$ | $2$ |
| $ik$ busur, tepat satu lainnya busur | $\le1$ | $\ge c\ge\frac12$ | $2$ |

Kasus lain hanya memuat satu kejadian, dan suku LP-nya paling sedikit separuh biayanya. Jadi rasionya paling besar $4$.

**(f) Penutup.** Setiap pasangan diputus tepat sekali, jadi jumlah suku LP yang dipakai paling besar nilai LP. Harapan biayanya paling besar $\rho$ kali LP dengan $\rho=2$ atau $4$. Pada setiap langkah ada pivot yang biayanya tidak melebihi $\rho$ kali suku LP yang diputusnya, jadi memilih pivot itu memberi versi deterministik. $\square$

**Proposisi 9 (batas untuk penghapusan). Terbukti, lolos telaah.**

1. *Transitivity Deletion APX-hard, bahkan bila setiap busur berpasangan dengan baliknya, graf dasarnya bebas segitiga, dan derajatnya terbatas.*
2. *Celah integralitas LP penghapusan paling sedikit $\frac32$.*

*Bukti.* (1) Ambil graf kubik $G$ dengan $m$ sisi, ganti setiap sisi dengan lintasan tiga sisi menjadi $H$, lalu beri setiap titik $H$ tiga daun, dan jadikan setiap sisi dua busur berlawanan. Karena bebas segitiga, busur tersisa $u\to w\to v$ mengharuskan $u=v$. Jadi setiap titik hanya sumber, hanya muara, atau bagian dari siklus dua busur yang terpisah. Siklus seperti itu menyimpan dua busur, sedangkan menjadikan titik $H$ di dalamnya sumber atau muara menyimpan paling sedikit tiga busur ke daunnya. Jadi busur tersisa terbanyak ialah $3|V(H)|+\mathrm{maxcut}(H)$, dan $\mathrm{maxcut}(H)=2m+\mathrm{maxcut}(G)$. Semua suku berorde $m$ dan $\mathrm{maxcut}(G)\ge\frac m2$, jadi ini reduksi-L dari *Max-Cut* pada graf kubik, yang APX-hard.

(2) Pada digraf berorientasi yang graf dasarnya bebas segitiga, $d=\frac12$ pada setiap busur layak, jadi LP paling besar $\frac m2$. Relasi transitif di dalamnya adalah potongan berarah, dan ada keluarga dengan potongan terbesar $\frac m4+cm^{4/5}$ (sumber nomor 14). Jadi $\mathrm{OPT}\ge\frac34m-o(m)$. $\square$

**Akibat 10 (urutan parsial terdekat). Terbukti, lolos telaah.** *Bila hasilnya harus antisimetris, tambahkan $d_{ij}+d_{ji}\ge1$. Kedua rasio tetap berlaku.* Kedua arah tidak mungkin sama-sama di bawah $\frac12$. Bila $xy$ menjadi $+$ pada pivot $p$ dengan $x\in I$ dan $y\in O$, secara induksi $y\notin I$, jadi $yx$ diputus $-$. Bila $x$ atau $y$ sendiri pivotnya dan $xy$ masuk, $yx$ tidak masuk.

**Penilaian jujur.** Program linear, ambang $\frac12$, dan pembebanan per tripel berasal dari *cluster deletion* dan *correlation clustering*. Yang baru menurut artikel yang diperiksa: versi berarahnya, dan lema keputusan yang menggantikan pembuangan klaster. Bersama Teorema 8, Teorema 7 menjawab kedua bagian pertanyaan terbuka Weller dkk. (2012). Sifat APX-hard untuk kasus umum mungkin sudah dikenal; naskah harus memeriksanya.

**Hambatan untuk Dugaan 2.** Untuk $T=\min$ berarah, algoritma yang sama dapat dijalankan pada semua tingkat dengan keputusan "$x_{jk}\ge s$". Pasangan $jk$ bernilai $v$ hanya memiliki suku LP pada tingkat $v$ dan $v+1$, dan masing-masing diputus sekali. Namun, ketika $jk$ diubah pada tingkat $v$, pasangan $ij$ dan $ik$ biasanya tidak memiliki suku LP pada tingkat itu. Pembebanan per tripel karena itu gagal, dan di sinilah faktor $\log$ masuk. Bukti Dugaan 2 memerlukan pembebanan lintas tingkat.

### Telaah Sesi 2026-12-29 Pukul 05.32 WIB terhadap Teorema 7, 8, Proposisi 9, dan Akibat 10

Semua langkah dirunut ulang dan tidak ada yang patah.

- *Lema (a).* Berlaku setelah diperjelas: lihat keputusan $+$ **terakhir** di antara $ij$ dan $jk$. Pasangan yang satunya masuk segera sesudah keputusan itu, jadi butir 3 memaksa ujungnya ikut berada di $O$ atau $I$. Pasangan yang semula ditolak ambang tetapi kemudian menjadi $+$ juga tercakup.
- *Klaim "ketiga pasangan belum diputus" pada (e).* Bila $ij$ sudah $+$ pada pivot $q$ dan $jk$ belum diputus, maka $k\in O(q)$, sehingga $ik$ sudah $+$ dan pola tidak aktif. Bila $ik$ sudah $-$ pada pivot $q$, salah satu dari $ij$ dan $jk$ ikut diputus $-$ pada pivot itu. Jadi klaimnya benar.
- *Bobot $\alpha,\beta$.* Pemicu ganda bergantung pada keadaan, tetapi perbandingannya dilakukan per keadaan, jadi tidak ada masalah.
- *Tabel penyuntingan.* Baris pertama: LP paling sedikit $\frac{\alpha+\beta}2$, jadi rasionya $3$, $\frac{10}3$, $4$. Baris ketiga: LP paling sedikit $\frac{\alpha+\beta}2$ dan biayanya $\beta+1$, jadi paling besar $3$. Sisanya cocok.
- *Proposisi 9.* Siklus dua busur antara dua titik $H$ menyimpan $2$ busur, sedangkan menggantinya dengan sumber dan muara menyimpan paling sedikit $7$. Untuk butir 2, sifat pada sumber nomor 14 dapat diganti argumen acak: orientasi acak graf bebas segitiga yang potongan terbesarnya $\frac m2+o(m)$.
- *Akibat 10.* Benar; $y\in O$ dan $x\notin O$ memutus $yx$ menjadi $-$.

`telaah_lp_pivot.py` ditulis terpisah, dengan bilangan bulat dan tanpa solver: 25950 titik LP layak ($n=3,4,5$; hapus, sunting, dan parsial), semua urutan pivot. Tidak ada pelanggaran invarian, pertentangan, hasil tak transitif, atau rasio.

**Pencarian ulang.** Tujuh pencarian dengan istilah baru (*closest partial order*, *poset editing*, *quasi-metric repair*, *entailment graph*, *minimal number of modified entries*) tidak menemukan pendahulu. Halaman yang dibuka: versi jurnal Weller dkk. (pertanyaan terbukanya terkonfirmasi, juga NP-lengkap pada derajat tiga), *Partial Optimality in the Preordering Problem* (tanpa rasio), [*Generalized Metric Repair on Graphs*](https://arxiv.org/pdf/1807.07619) (hanya simetris), [Garmendia dkk. (2009)](https://upcommons.upc.edu/server/api/core/bitstreams/2698b59e-df30-4105-baae-e5dba61bd6f2/content) (penutup, bukaan, dan hampiran min-transitif; tanpa ukuran banyak perubahan), dan [*Measuring and aggregating $\epsilon$-T-transitive fuzzy relations* (2026)](https://arxiv.org/pdf/2605.00045) (derajat pelanggaran). Yang gagal: tesis Weller (robots.txt tidak terbaca) dan survei *Fifty Years of Similarity Relations*.

### Proposisi 11 (rasio LP-PIVOT untuk penyuntingan paling sedikit $3$). Terbukti, lolos telaah

*Untuk setiap $\epsilon>0$ ada digraf dan titik LP layak bernilai paling besar $(1+\epsilon)$ kali optimum LP sehingga LP-PIVOT, dengan urutan pivot apa pun, berbiaya paling sedikit $(3-\epsilon)\mathrm{OPT}$.*

*Bukti.* Ambil digraf bipartit lengkap dua arah dengan bagian $X,Y$ berukuran $m$. Beri $d=\frac12-e$ antarbagian dan $d=1-2e$ di dalam bagian; ketaksamaan segitiga dipenuhi. Nilainya $m^2-2em^2+4em(m-1)$, yang menuju $m^2$ ketika $e\to0$.

Pivot pertama $x\in X$ memiliki $I=O=Y$. Busur antara $x$ dan $Y$ dipertahankan. Semua $m(m-1)$ pasangan di dalam $Y$ ditambahkan. Untuk $x'\ne x$, semua busur antara $Y$ dan $x'$ dihapus, karena $xx'$ dan $x'x$ tidak masuk. Pasangan di dalam $X$ tetap tidak masuk, dan pivot berikutnya tidak menambah biaya. Biayanya $m(m-1)+2m(m-1)=3m(m-1)$.

$\mathrm{OPT}\le m^2$, sebab menyimpan busur dari $X$ ke $Y$ saja sudah transitif. Optimum LP juga $m^2$. Untuk $x\ne x'$ dan $y$, ketaksamaan segitiga memberi $d_{xy}+d_{yx'}+(1-d_{xx'})\ge1$. Jumlahkan ketaksamaan itu atas semua $(x,x',y)$ dengan $x\ne x'$ dan semua $(y,y',x)$ dengan $y\ne y'$. Ruas kanannya $2m^2(m-1)$. Setiap busur antarbagian muncul $2(m-1)$ kali, dan setiap pasangan di dalam bagian muncul $m$ kali. Karena $m\le2(m-1)$ untuk $m\ge2$, ruas kiri paling besar $2(m-1)$ kali nilai LP. Jadi nilai LP paling sedikit $m^2$, dan $\mathrm{OPT}=m^2$. $\square$

Pada contoh ini pivot pertama menanggung seluruh biaya, sedangkan suku LP yang tersisa dibayar oleh pivot berikutnya tanpa biaya. Hal yang sama terjadi pada salinan siklus tiga: biaya pivot pertama $4$ kali suku LP-nya, tetapi biaya totalnya hanya $\frac43$ kali LP. Jadi tetapan $4$ mungkin dapat diperkecil dengan pembebanan lintas pivot.

`bipartit_tiga.py`: $m=2,3,5,8,12$ memberi biaya $6,18,60,168,396$, tepat $3m(m-1)$, dan $\mathrm{OPT}=m^2$ terperiksa sampai $m=5$. `salinan_besar.py` mencari pada digraf bersalinan tak hingga (2 sampai 5 kelas sama besar): penyuntingan paling besar $2.97$, menuju $3$ sesuai pembulatan kisi, dan penghapusan paling besar $2.00$. Pencarian pada 4 dan 5 kelas lemah, karena tidak menemukan kembali nilai $2.97$.

### Telaah Sesi 2026-12-29 Pukul 08.32 WIB terhadap Proposisi 11

Semua hitungan diulang dan cocok: nilai titik LP, biaya $m(m-1)+2m(m-1)$, dan pengali pada sertifikat dual ($2(m-1)$ untuk busur antarbagian, $m$ untuk pasangan di dalam bagian). Dua penjelasan:

- Titik LP pada bukti hanya hampir optimum. Bila aturan masuk diganti $d\le\frac12$, titik $d=\frac12$ antarbagian dan $d=1$ di dalam bagian memberi biaya yang sama, dan titik itu tepat optimum. Batas atas $4$ tetap berlaku untuk aturan tersebut.
- Proposisi ini menyangkut ambang tetap $\frac12$, bukan program linearnya. Pada contoh itu celah LP bernilai $1$. Jadi pembulatan yang lebih baik masih mungkin, dan Teorema 12 memberikannya.

## Teorema 12: Penyuntingan Berasio $3$ dengan Ambang Acak Tertaut. Terbukti, lolos telaah

**Lema 12a (keputusan untuk pilihan sembarang).** *Pada setiap pivot $p$, himpunan $O$ dan $I$ boleh dipilih dengan cara apa pun, asalkan pasangan berstatus $+$ masuk dan pasangan berstatus $-$ tidak masuk. Butir 1 sampai 3 pada LP-PIVOT tidak pernah bertentangan, dan hasil akhirnya transitif.*

*Bukti.* Sebut pasangan *hidup* bila statusnya bukan $-$. Untuk titik yang tersisa berlaku dua invarian:

- (V1) bila $ij$ dan $jk$ hidup dan salah satunya $+$, maka $ik$ berstatus $+$;
- (V2) bila $ik$ berstatus $-$, maka $ij$ atau $jk$ berstatus $-$.

*Tidak ada pertentangan.* Bila $xy$ diminta $+$, maka $xp$ dan $py$ hidup, jadi $xy$ bukan $-$ menurut (V2). Bila $xy$ berstatus $+$ dan diminta $-$ karena $x\in O$, $y\notin O$, maka $px$ hidup, sehingga $py$ berstatus $+$ menurut (V1) dan $y\in O$. Mustahil. Kasus $I$ setangkup. Satu pivot tidak mungkin meminta $+$ dan $-$ sekaligus, karena permintaan $+$ mengharuskan $x\in I$ dan $y\in O$.

*Invarian bertahan.* Misalkan $ij$ baru menjadi $+$, jadi $i\in I$ dan $j\in O$. Bila $jk$ tetap hidup, $k\in O$, jadi $ik$ menjadi $+$. Kasus $jk$ baru setangkup; bila tidak ada yang baru, pakai (V1) lama. Misalkan $ik$ baru menjadi $-$ karena $i\in O$, $k\notin O$. Bila $j\in O$, maka $jk$ menjadi $-$; bila tidak, $ij$ menjadi $-$. Kasus $I$ setangkup.

*Transitif.* Misalkan $ij$ dan $jk$ berakhir $+$ dan lihat pivot pertama di antara $i,j,k$. Bila pivotnya $j$, butir 2 memberi $ik$. Bila pivotnya $i$, maka $j\in O$ dan $jk$ hidup, jadi $k\in O$. Pivot $k$ setangkup. $\square$

Jadi aturan masuk boleh diacak ulang pada setiap pivot dengan korelasi apa pun. Inilah kebebasan yang tidak dipakai pada Teorema 8.

**Algoritma (ambang tertaut).** Selesaikan LP penyuntingan. Pada setiap langkah pilih pivot $p$ seragam dan $r$ seragam pada $[0,\frac13]\cup[\frac23,1]$. Untuk pasangan yang belum diputus, ambil
$$O=\{k:d_{pk}<r\},\qquad I=\{k:d_{kp}<1-r\}.$$

**Teorema 12.** *Algoritma ini memberi hampiran berasio harapan $3$ terhadap nilai LP untuk Transitivity Editing, dan dapat dibuat deterministik. Rasio yang sama berlaku bila hasilnya harus urutan parsial.*

*Bukti.* Tulis $H(x)=\Pr[r\le x]$, yaitu $\frac32x$ pada $[0,\frac13]$, $\frac12$ pada $[\frac13,\frac23]$, dan $\frac32x-\frac12$ pada $[\frac23,1]$. Karena sebaran $r$ setangkup, $\Pr[1-r\le x]=H(x)$. Berlaku $H(x)\le\frac32x$ dan $1-H(x)\le\frac32(1-x)$.

*Pasangan yang memuat pivot.* Busur ditolak dengan peluang $H(d)\le\frac32d$, dan bukan busur diterima dengan peluang $1-H(d)\le\frac32(1-d)$.

*Pasangan di hadapan pivot.* Lihat pola $(i,j,k)$ dengan $a=d_{ij}$, $b=d_{jk}$, $c=d_{ik}\le a+b$, dan $A=H(a)$, $B=H(b)$, $C=H(c)$. Menurut (V1) dan (V2), pola ini hanya memutus pasangan baru bila ketiga pasangannya belum diputus. Peluang kejadiannya:

- pivot $i$ memutus $jk$ menjadi $-$, yaitu $a<r\le c$: peluang $(C-A)^+$;
- pivot $k$ memutus $ij$ menjadi $-$, yaitu $b<1-r\le c$: peluang $(C-B)^+$;
- pivot $j$ memutus $ik$ menjadi $+$, yaitu $a<1-r$ dan $b<r$: peluang $(1-A-B)^+$.

Satu keputusan $-$ dapat dipicu dua pola sekaligus. Bagian peluang yang rangkap dibagi dua, jadi dua peluang pertama mendapat bobot $\alpha,\beta\in[\frac12,1]$. Keputusan $+$ hanya dipicu satu pola. Tulis $\varphi$ untuk biaya dikurangi $3$ kali suku LP pada keputusan $-$, yaitu $\varphi=1-3d$ (busur) atau $-3(1-d)$ (bukan busur), dan $\psi$ untuk keputusan $+$ pada $ik$, yaitu $-3c$ (busur) atau $3c-2$ (bukan busur). Cukup dibuktikan
$$F=\alpha(C-A)^+\varphi_{jk}+\beta(C-B)^+\varphi_{ij}+(1-A-B)^+\psi\le0.\tag{3}$$

Sebut $x$ *rendah* bila $x<\frac13$, *tengah* bila $\frac13\le x\le\frac23$, *tinggi* bila $x>\frac23$. Pada busur, $\varphi=1-2X$ bila rendah, $\varphi\le0$ bila tengah, dan $\varphi=-2X$ bila tinggi. Pada bukan busur $\varphi\le0$; nilainya $-2(1-X)$ bila tinggi. Jadi hanya busur rendah yang memberi $\varphi>0$.

**Kasus 1: $c$ tinggi.** Maka $\psi\le2C-1$, dengan kesamaan untuk bukan busur. Karena $c\le a+b$, $a$ dan $b$ tidak mungkin sama-sama rendah. Bila keduanya tidak rendah, $1-A-B\le0$ dan $F\le0$. Menurut kesetangkupan, tinggal $a$ rendah dan $b$ tidak rendah. Suku kedua terbesar bila $ij$ busur dan $\beta=1$. Suku pertama tidak positif, jadi terbesar bila $\alpha=\frac12$.

*1a, $b$ tengah.* Di sini $B=\frac12$. Tulis $p=2C-1$ dan $q=1-2A$, keduanya pada $[0,1]$. Suku kedua dan ketiga berjumlah paling besar $\frac p2q+\frac q2p=pq$, dan $C-A=\frac{p+q}2$. Dari $b\ge c-a$ diperoleh $3b\ge1+p+q$. Bila $jk$ busur, $\varphi_{jk}\le-(p+q)$, jadi $F\le pq-\frac{(p+q)^2}4\le0$. Bila $jk$ bukan busur, $b\le\frac23$ memberi $\varphi_{jk}\le-1$ dan $p+q\le1$, jadi $F\le pq-\frac{p+q}4\le\frac{(p+q)^2-(p+q)}4\le0$.

*1b, $b$ tinggi.* Dari $c\le a+b$ diperoleh $C\le A+B$. Karena $B\ge\frac12$, $\varphi_{jk}\le-2(1-B)$ pada kedua jenis. Jadi
$$F\le(C-B)^+(1-2A)+(1-A-B)^+(2C-1)-(C-A)(1-B).$$
Ruas kanan linear dalam $C$ pada $[\frac12,B]$ dan pada $[B,\min\{1,A+B\}]$, jadi cukup diperiksa ujungnya.

- $C=\frac12$: nilainya $-(\frac12-A)(1-B)\le0$.
- $C=B$: bila $A+B\ge1$ jelas; bila tidak, $1-A-B\le1-B$ dan $2B-1\le B-A$.
- $C=A+B\le1$: nilainya tepat $-(1-2A-B)^2$.
- $C=1$, $A+B\ge1$: nilainya $(1-B)(1-2A)-(1-A)(1-B)=-A(1-B)\le0$.

**Kasus 2: $c$ tinggi dan $ik$ busur.** Tercakup Kasus 1, karena $\psi=-3c\le2C-1$.

**Kasus 3: $c$ tidak tinggi.** Maka $\psi\le0$ dan $C\le\frac12$. Bila $a$ tidak rendah, $(C-A)^+=0$; suku kedua hanya mungkin positif bila $a$ rendah, jadi $F\le0$. Kasus $b$ tidak rendah setangkup. Tinggal $a,b$ rendah, dan terburuk bila $ij$, $jk$ busur dengan $\alpha=\beta=1$:
$$F\le(C-A)^+(1-2B)+(C-B)^+(1-2A)+(1-A-B)\psi.$$

*3a, $c$ rendah.* Di sini $\psi\le-2C$ untuk kedua jenis ($3c-2=2C-2\le-2C$). Bila $C\ge\max\{A,B\}$, ruas kanan paling besar $4AB-A-B\le0$, karena $A,B\le\frac12$. Bila $A\le C<B$, ruas kanan $(C-A)(1-2B)-2C(1-A-B)\le0$, karena $1-2B\le1-A-B$. Kasus $B\le C<A$ setangkup, dan bila $C<\min\{A,B\}$ jelas.

*3b, $c$ tengah.* Di sini $C=\frac12$. Tulis $p=1-2A$, $q=1-2B$. Ruas kanan $pq+\frac{p+q}2\psi$. Untuk busur $\psi\le-1$, dan $pq\le\frac{p+q}2$. Untuk bukan busur $3c\le3a+3b=2A+2B$ memberi $\psi\le-(p+q)$, dan $pq\le\frac{(p+q)^2}2$.

Jadi (3) berlaku. Setiap pasangan diputus tepat sekali, sehingga harapan biaya paling besar $3$ kali nilai LP.

*Versi deterministik.* Untuk setiap pivot, hanya ada $O(n)$ selang $r$ dengan $(I,O)$ berbeda. Harapan (biaya dikurangi $3$ kali suku LP) atas $p$ dan $r$ tidak positif, jadi pilih $(p,r)$ yang membuatnya paling kecil.

*Urutan parsial.* Tambahkan $d_{ij}+d_{ji}\ge1$. Bila $d_{pk}<r$, maka $d_{kp}\ge1-d_{pk}>1-r$, jadi $I\cap O=\varnothing$ untuk pasangan yang belum diputus; untuk yang sudah diputus, pakai induksi. Bila $xy$ menjadi $+$ dengan $x\in I$ dan $y\in O$, maka $y\notin I$, sehingga $yx$ diputus $-$. $\square$

**Mengapa ambang tertaut.** Dengan $r_I=1-r_O$, pasangan $xy$ ditambahkan hanya bila $d_{xp}+d_{py}<1$, dan dipotong hanya bila $r$ jatuh di antara dua jarak yang selisihnya paling besar $d_{xy}$. Ambang $\frac12$ untuk kedua sisi adalah titik tunggal dari keluarga ini.

**Mengapa $\frac13$.** Bila $r$ seragam pada seluruh $[0,1]$, rasio per tripelnya sedikit di atas $3$ (sekitar $3.05$, pada tripel siklik dengan $d$ sekitar $0.354$ dan arah baliknya dua kali lipat). Bila penyangganya lebih sempit dari $[0,\frac13]\cup[\frac23,1]$, rasionya naik karena kepadatannya terlalu besar (sekitar $4$ pada lebar $\frac14$).

**Letak hasil.** Rasio penyuntingan turun $6\to4\to3$. Contoh Proposisi 11 tidak lagi buruk: ambang tertaut memberi biaya tepat $m^2=\mathrm{OPT}$ pada $m=3,5,7$. Selisih dengan celah LP yang teramati ($\frac43$) masih besar.

**Dugaan 3 (teruji secara komputasi, belum terbukti).** *Tidak ada campuran ambang $(r_O,r_I)$ yang memberi rasio per tripel di bawah $3$.* Pencarian aturan terbaik lewat LP pada kepadatan bertangga dengan enam kotak (tertaut dan saling bebas) tidak layak pada $\rho=2.98$ terhadap tripel yang ditemukan (toleransi $10^{-5}$). Di antara $2.98$ dan $3$ hasilnya berubah menurut benih pencarian lawan, jadi rentang itu belum terputuskan. Ambang yang berbeda untuk busur dan bukan busur tidak membantu pada kisi $\frac15$. Pembulatan bebas per titik dengan fungsi bukan ambang belum diperiksa.

**Penghapusan.** Pencarian yang sama untuk *Transitivity Deletion* kembali ke $2$ pada kisi genap ($K=2,4,6$), jadi keluarga ambang tidak memperbaiki Teorema 7. Nilai di bawah $2$ pada kisi ganjil hanya akibat kisi yang tidak memuat $d=\frac12$.

**Penilaian jujur.** Pembulatan LP dengan pivot berasal dari *correlation clustering*; di sana titik dipilih saling bebas (Chawla dkk., sumber nomor 19). Yang baru menurut artikel yang diperiksa: Lema 12a, penautan $r_I=1-r_O$, dan tetapan $3$. Buktinya pendek dan sepenuhnya dapat diperiksa dengan tangan.

### Telaah Sesi 2026-12-29 Pukul 11.32 WIB terhadap Teorema 12 dan Lema 12a

Semua langkah dirunut ulang dengan tangan dan tidak ada yang patah. Tidak ada perbaikan yang diperlukan; tiga hal diperjelas.

- *Pola yang memutus pasangan baru.* Bila $ij$ sudah $+$ dan $jk$ hidup, (V1) memaksa $k\in O$, jadi pivot $i$ tidak memotong $jk$. Bila $ik$ sudah $-$, (V2) memaksa $ij$ atau $jk$ sudah $-$. Jadi ketiga pasangan memang belum diputus, termasuk pada pemicu rangkap.
- *Bobot $\alpha,\beta$.* Pemicu rangkap terjadi pada nilai $r$ yang sama, jadi bobotnya ialah satu dikurangi separuh bagian yang beririsan, dan selalu di $[\frac12,1]$. $F$ linear dalam $\alpha$ dan $\beta$, jadi ujungnya cukup.
- *Kasus 1b, $C=A+B$.* Penjabaran $A(1-2A)+(1-A-B)(2A+2B-1)-B(1-B)$ memang sama dengan $-(1-2A-B)^2$. Kesamaan tercapai pada $B=1-2A$, jadi tetapan $3$ tidak dapat diperkecil untuk sebaran $r$ ini lewat pembebanan per tripel.

`telaah_tertaut.py` ditulis terpisah tanpa solver: 6000 titik LP layak acak per versi pada kisi $\frac1{12}$ ($n\le6$), dengan 20969 dan 14719 status tengah. Harapan eksak satu langkah (biaya dikurangi $3$ kali suku LP) tidak pernah positif, dan nilai terbesarnya tepat $0$. Tidak ada pertentangan, hasil tak transitif, atau pelanggaran antisimetri.

## Dugaan yang Tersisa

**Dugaan 1.** Terjawab oleh Teorema 5.

**Dugaan 2 (berarah).** *Versi berarah untuk $T=\min$ memiliki rasio konstan yang tidak bergantung pada $h$.* Belum diuji. Cara Teorema 5 tidak langsung berlaku, karena $\{x\ge e_s\}$ pada versi berarah hanya prapeurutan dan tidak membagi titik ke dalam kelas.

**Pertanyaan Q.1.** Terjawab oleh Teorema 7: *Transitivity Deletion* memiliki rasio $2$ (lolos telaah).

**Pertanyaan Q.2.** Apakah rasio $4$ pada penyuntingan dapat diperkecil? Batas per tripelnya memang mendekati $4$, yaitu pada siklus $i\to j\to k\to i$ dengan $d$ mendekati $\frac12$ dan arah baliknya mendekati $1$. Rasio terbesar yang teramati semula hanya $2$, tetapi itu akibat ukuran kecil: Proposisi 11 memberi contoh dengan rasio menuju $3$. Jadi jawabannya untuk ambang $\frac12$ berada pada $[3,4]$. Untuk masalahnya sendiri, Teorema 12 memberi rasio $3$ (lolos telaah). Pertanyaan sisanya: dapatkah rasio di bawah $3$ dicapai, dan berapa celah LP penyuntingan?

**Pertanyaan Q.3.** Apakah versi "hanya menurunkan nilai" untuk t-norm umum juga memiliki rasio yang hanya bergantung pada blok terbesar?

## Uji (2026-12-28)

`pivot_tnorm.cpp`: **semua** t-norm pada rantai $h=1,2,3,4$ (banyaknya $1,2,6,22$), $n=4$ dan $5$, semua urutan pivot, dan $\mathrm{OPT}$ eksak lewat pencacahan himpunan busur.

| Yang diperiksa | Hasil pada 13 pengaturan |
| --- | --- |
| segitiga rusak baru, perubahan bolak-balik, selang kosong, hasil tidak transitif | 0 pelanggaran |
| $\mathbb E[\text{banyak perubahan busur}]\le H_{b+2}-\frac32$ | 0 pelanggaran; batasnya tercapai pada $n=4$, $h\ge2$ ($0.5833$) dan $n=5$, $h=3$ ($0.7833$) |
| $\mathbb E[\text{biaya}]/\mathrm{OPT}$, simetris | terbesar $2.35$ ($n=5$, $h=3$), yaitu tepat $3(H_5-\frac32)$ |
| $\mathbb E[\text{biaya}]/\mathrm{OPT}$, berarah | terbesar $2.9167$ ($n=4$, $h=2$ dan $3$), yaitu $5(H_4-\frac32)$; jadi konstanta berarah lebih dari $3$ |
| digraf biasa ($h=1$, $n=4$, pencarian mendaki) | terbesar $2.5$ |

`ketat_min.py` (Proposisi 4): rasio $1.00,2.50,4.28,6.14,7.89,10.73$ untuk $h=1,\dots,6$. Ini simulasi; galat baku pada $h=6$ sebesar $1.42$.

Rentangnya kecil. Uji ini mendukung lema dan konstanta, tetapi tidak menguji Dugaan 2.

`pemindahan_blok.py` (sesi 23.32 WIB): 4500 instance tertanam pada sepuluh susunan blok, $n\le18$, $c\in\{0.1,0.3,0.6,1,2\}$, dengan hierarki $H$ tepat, terganggu, dan acak penuh.

| Yang diperiksa | Hasil |
| --- | --- |
| batas biaya pemisahan (ii), batas $U$ (iii), dan harapan eksak biaya wakil acak terhadap $\iota+S+2U+\varepsilon$ (iv) | 0 pelanggaran; (ii) dan (iii) jauh dari tajam |
| hasil wakil acak dan hasil PIVOT per blok bersifat $T$-transitif | 0 pelanggaran |
| `jebakan(N)`, $N=5,10,20,40,80$ | tanpa perbaikan biayanya $6,11,21,41,81$; dengan perbaikan $0$ |

Pada data acak kecil, langkah perbaikan sering justru menambah biaya, terutama bila $c$ kecil dan $H$ sudah tepat. Jadi versi praktis perlu memilih yang terbaik dari kedua hasil. Hierarki pada uji ini buatan; algoritma berasio $5$ dari FOCS 2025 belum diprogram.

Uji sesi 2026-12-29 untuk Teorema 7, 8, Proposisi 9, dan Akibat 10:

| Berkas | Yang diperiksa | Hasil |
| --- | --- | --- |
| `lp_pivot_digraf.py` | 1780 digraf per versi, $n=4,5,8,12$; $\mathrm{OPT}$ eksak lewat program bilangan bulat | tidak ada keputusan bertentangan, semua hasil transitif, dan penghapusan tidak menambah busur |
| | harapan eksak atas semua urutan pivot ($n\le5$) dan versi deterministik terhadap LP, juga pada titik LP yang tidak optimum | paling besar $2.0000$ untuk kedua versi |
| | versi deterministik terhadap $\mathrm{OPT}$ | paling besar $2.0000$ (tercapai pada $n=4$); tepat optimum pada 1366 (hapus) dan 1420 (sunting) digraf |
| `periksa_ambang.py` | batas per tripel pada 623549 titik kisi | hapus $2.0000$; sunting $3.9992$, jadi tetapan $4$ tajam untuk pembebanan ini |
| | urutan parsial, 760 digraf per versi, $n=4,5,9$ | selalu antisimetris; rasio terhadap $\mathrm{OPT}$ paling besar $2.0$ |
| `rasio_tripel.py` | pembulatan lain (peluang $1-d$, dan fungsi berbentuk kuadrat) | batas per tripelnya juga mendekati $4$, jadi tidak lebih baik daripada ambang |
| `celah_hapus.py` | rumus reduksi pada empat graf kecil | cocok pada keempatnya |
| | celah pada digraf acak bebas segitiga, $n\le36$ | belum terlihat ($\mathrm{OPT}$ terhadap $m/2$ paling besar $1.01$); nilai $\frac32$ hanya asimtotik |

Uji sesi 2026-12-29 pukul 08.32 WIB untuk Teorema 12:

| Berkas | Yang diperiksa | Hasil |
| --- | --- | --- |
| `ambang_tertaut.py` | Lema 12a dengan $I,O$ acak sembarang, $n\le8$ | 60000 jalannya, tidak ada pertentangan atau hasil tak transitif |
| | ketaksamaan (3) dengan bilangan bulat pada kisi $\frac1{120}$, semua jenis dan bobot ujung | nilai terbesar tepat $0$ pada 1476321 titik |
| | algoritma penuh pada 560 digraf dan 560 versi parsial, $n=4,5,7,9$ | harapan satu langkah paling besar $1.52$ kali suku LP; versi deterministik paling besar $1.40$ (prapeurutan) dan $1.21$ (parsial) kali $\mathrm{OPT}$ |
| | dibandingkan ambang $\frac12$ | lebih murah 25, sama 532, lebih mahal 3 (prapeurutan); 40, 520, 0 (parsial) |
| `ambang_acak.cpp`, `ambang_acak.py` | aturan ambang terbaik pada kisi $d$, semua 93 keadaan tripel | lihat `ambang_acak.txt`; kisi kasar terlalu lunak |
| `ambang_kontinu.cpp`, `ambang_kontinu.py` | lawan kontinu (pencarian mendaki) | lebar $\frac13$ memberi $2.999$; lebar $\frac12$ memberi $3.045$ |

Contoh terburuk yang dikenal bagi Teorema 12 jauh di bawah $3$, jadi ketajaman $3$ hanya berlaku untuk pembebanan per tripel.

Celah LP terbesar yang teramati ialah $\frac43$. Ukuran digrafnya kecil, jadi uji ini mendukung lema tetapi belum menggambarkan mutu pada data nyata.

## Rencana

1. ~~Telaah Teorema 7, 8, Proposisi 9, dan Akibat 10.~~ Selesai, 2026-12-29 pukul 05.32 WIB.
2. Cari pendahulu untuk pemindahan dari ultrametrik ke jumlah ordinal, misalnya pada *hierarchical correlation clustering* dan ruang ultrametrik berlabel.
3. Uji Dugaan 2 dengan mencari instance berarah untuk $\min$ yang celah program linearnya naik terhadap $h$.
4. **Titik keputusan.** Bila Dugaan 2 gugur, hasil itu menjadi pemisahan antara versi simetris dan berarah. Bila bertahan, coba pembulatan program linear per tingkat.
5. ~~Kecilkan konstanta $4$ pada penyuntingan digraf (Q.2).~~ Teorema 12 memberi $3$. Lanjutannya: buktikan Dugaan 3 atau cari pembulatan lain di bawah $3$.
6. Percobaan pada digraf nyata dan matriks kemiripan: PIVOT, PIVOT per blok, dan pencarian lokal, dibandingkan dengan penutup transitif, metode Garmendia dan Recasens, serta solusi eksak kecil.
7. Jalan mundur: Teorema 7, 8, dan 2 (jawaban atas pertanyaan terbuka 2012), Proposisi 1, 4, dan 9, serta percobaan membentuk satu artikel tentang prapeurutan.

## Risiko

- Penelaah dapat menilai Teorema 2 sebagai perumuman langsung. Kekuatannya bergantung pada Teorema 5, 7, dan 8.
- Hampiran *transitivity editing* berasio konstan mungkin sudah ada dengan nama lain (*closest preorder*, *minimum disagreement preorder*, *transitive approximation*). Pencarian ulang pada sesi 23.32 WIB tidak menemukannya, tetapi versi TMLR dari pendahulu nomor 8 belum terbaca.
- Konstanta $253$ besar. Penelaah dapat meminta konstanta yang lebih kecil atau bukti manfaat praktis.
- Bidang perbaikan metrik sedang ramai (tiga pracetak terbuka dari Agustus sampai November 2026).

## Langkah Berikutnya

1. ~~Ganti rasio $4$ dengan $3$ pada RS-0007.~~ Selesai pada kurasi 2026-12-29 pukul 17.32 WIB.
2. Cari digraf yang membuat celah LP penyuntingan melebihi $\frac43$.
3. Coba ambang tertaut pada setiap tingkat untuk Dugaan 2; Lema 12a membolehkan pilihan $I,O$ yang berkorelasi antartingkat.
4. Percobaan pada digraf nyata (langkah rencana 6).
