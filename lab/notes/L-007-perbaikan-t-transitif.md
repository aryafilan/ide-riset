# L-007: Perubahan Paling Sedikit agar Relasi Fuzzy Transitif terhadap Suatu T-Norm

- **Asal:** gagasan baru, berdekatan dengan L-005 (revisi paling sedikit), tetapi objek dan syaratnya berbeda.
- **Tahap:** Penguji. Proposisi 1, Teorema 2, Akibat 3, dan Proposisi 4 **lolos telaah**. Teorema 5 dan Akibat 6 (menjawab Dugaan 1) **menunggu telaah sesi lain**.
- **Sesi:** 2026-12-28 pukul 20.32 WIB (penyusun); 2026-12-28 pukul 23.32 WIB (penguji Teorema 2, penyusun Teorema 5).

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

Versi TMLR (2026) dari pendahulu nomor 8 gagal dibuka, jadi pemeriksaannya masih memakai versi arXiv.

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

## Teorema 5: Rasio Ditentukan oleh Blok Terbesar. Terbukti, menunggu telaah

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

### Akibat 6 (cukup menyelesaikan bloknya). Terbukti, menunggu telaah

*Misalkan $T$ t-norm kontinu pada $[0,1]$ atau t-norm divisibel pada rantai berhingga, dan masalah metrik pada setiap bloknya memiliki algoritma polinomial berasio $\rho$. Maka masalah untuk $T$ memiliki rasio $253(1+2\rho)$. Sebaliknya, rasio $\rho$ untuk $T$ memberi rasio $\rho$ untuk setiap bloknya.*

*Bukti.* Arah pertama sama dengan bukti Teorema 5. Pada kasus kontinu, menurut teorema Mostert dan Shields bloknya Łukasiewicz atau hasil kali (sumber nomor 13). Tingkat $s$ diganti dengan blok dan idempoten yang muncul pada $x$ dan $x^*$; banyaknya berhingga. Nilai hasil penjepitan boleh sama dengan ujung atas blok $b$: bila $x_{AB}=b$ dan nilai di dalam $A$ paling sedikit $b$, syarat $T$-transitif tetap dipenuhi. Bobot diganti salinan titik; dari hasil pada salinan, wakil acak per kelas memberi harapan biaya yang tidak lebih besar. Arah kedua: instance blok $[a,b]$ adalah instance $T$, dan hasilnya dijepit ke $[a,b]$ tanpa menambah biaya. $\square$

Akibatnya, *semua* t-norm kontinu memiliki hampiran berasio konstan tepat bila blok Łukasiewicz (metrik terbatas) dan blok hasil kali (metrik dengan jarak $\infty$) memilikinya. Keberadaan rasio konstan untuk metrik masih terbuka (pendahulu nomor 3).

**Penilaian jujur.** Konstanta $253$ tidak dioptimalkan dan jauh dari praktis. Nilainya teoretis: struktur $T$ yang menentukan kesukaran hanyalah blok terbesarnya. Yang diandalkan dari luar ialah algoritma berasio $5$ untuk ultrametrik.

## Dugaan yang Tersisa

**Dugaan 1.** Terjawab oleh Teorema 5 (menunggu telaah).

**Dugaan 2 (berarah).** *Versi berarah untuk $T=\min$ memiliki rasio konstan yang tidak bergantung pada $h$.* Belum diuji. Cara Teorema 5 tidak langsung berlaku, karena $\{x\ge e_s\}$ pada versi berarah hanya prapeurutan dan tidak membagi titik ke dalam kelas.

**Pertanyaan Q.1.** Apakah *Transitivity Deletion* (hanya boleh menghapus busur) juga memiliki rasio konstan? Bagian ini dari pertanyaan terbuka Weller dkk. tidak dijawab oleh Akibat 3.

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

## Rencana

1. Telaah Teorema 5 dan Akibat 6 oleh sesi lain, terutama (2), teleskop pada (iii), dan kasus kontinu.
2. Cari pendahulu untuk pemindahan dari ultrametrik ke jumlah ordinal, misalnya pada *hierarchical correlation clustering* dan ruang ultrametrik berlabel.
3. Uji Dugaan 2 dengan mencari instance berarah untuk $\min$ yang celah program linearnya naik terhadap $h$.
4. **Titik keputusan.** Bila Dugaan 2 gugur, hasil itu menjadi pemisahan antara versi simetris dan berarah. Bila bertahan, coba pembulatan program linear per tingkat.
5. Kecilkan konstanta $6$ pada digraf dan telaah Q.1.
6. Percobaan pada digraf nyata dan matriks kemiripan: PIVOT, PIVOT per blok, dan pencarian lokal, dibandingkan dengan penutup transitif, metode Garmendia dan Recasens, serta solusi eksak kecil.
7. Jalan mundur: Teorema 2, Akibat 3 (jawaban atas pertanyaan terbuka 2012), Proposisi 1 dan 4, serta percobaan membentuk satu artikel tentang prapeurutan fuzzy.

## Risiko

- Penelaah dapat menilai Teorema 2 sebagai perumuman langsung. Kekuatannya bergantung pada Akibat 3 dan Teorema 5.
- Hampiran *transitivity editing* berasio konstan mungkin sudah ada dengan nama lain (*closest preorder*, *minimum disagreement preorder*, *transitive approximation*). Pencarian ulang pada sesi 23.32 WIB tidak menemukannya, tetapi versi TMLR dari pendahulu nomor 8 belum terbaca.
- Konstanta $253$ besar. Penelaah dapat meminta konstanta yang lebih kecil atau bukti manfaat praktis.
- Bidang perbaikan metrik sedang ramai (tiga pracetak terbuka dari Agustus sampai November 2026).

## Langkah Berikutnya

Sesi penguji: gugurkan atau loloskan Teorema 5 dan Akibat 6, lalu uji Dugaan 2 (langkah rencana 3).
