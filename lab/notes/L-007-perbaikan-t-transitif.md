# L-007: Perubahan Paling Sedikit agar Relasi Fuzzy Transitif terhadap Suatu T-Norm

- **Asal:** gagasan baru, berdekatan dengan L-005 (revisi paling sedikit), tetapi objek dan syaratnya berbeda.
- **Tahap:** Rencana. Semua bukti di bawah **menunggu telaah sesi lain**.
- **Sesi:** 2026-12-28 pukul 20.32 WIB (penyusun).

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
7. [Weller dkk., *On Making Directed Graphs Transitive* (WADS 2009)](https://uni-marburg.de/de/fb12/arbeitsgruppen/algorith/paper/transitivity-editing-wads09.pdf). NP-lengkap, FPT, dan kernel $k(k+2)$ titik. Tidak ada hasil hampiran.
8. [*Algorithms for the preordering problem*](https://arxiv.org/pdf/2502.14536). Rasio $4$ untuk versi **maksimisasi**. Versi minimisasi tidak dibahas. [*Partial Optimality in the Preordering Problem* (2026)](https://arxiv.org/html/2602.17346v1) juga tidak memuat hasil hampiran.
9. [Garmendia dan Recasens (2009), *How to make T-transitive a proximity relation*](https://recercat.cat/handle/2117/19223?show=full). Hampiran terhadap jarak Euclides untuk t-norm Archimedes, dan algoritma tersendiri untuk $\min$. Hanya abstrak yang terbaca; abstrak itu tidak menyebut banyak nilai yang diubah atau kompleksitas.

**Celah.** Pada artikel yang diperiksa, (a) versi minimisasi berarah belum memiliki jaminan hampiran, bahkan untuk digraf biasa; (b) literatur $T$-transitif dan literatur perbaikan metrik belum dihubungkan; (c) peran struktur $T$ terhadap rasio belum dibahas.

## Hasil

### Proposisi 1 (batas umum). Terbukti, menunggu telaah

1. *$S$ dapat diperbaiki tepat bila tidak ada lintasan di luar $S$ yang melanggar busur di luar $S$; perbaikannya penutup-$T$ dari $R$ di luar $S$.* Penutup itu adalah relasi $T$-transitif terkecil yang memuat nilai di luar $S$.
2. *Untuk setiap $T$, masalahnya memuat correlation clustering (simetris) dan transitivity editing (berarah).* Bila nilai $R$ hanya $0$ dan $1$, penutup pada butir 1 juga bernilai $0$ dan $1$ untuk $T$ apa pun, jadi nilai antara tidak pernah menguntungkan. Akibatnya masalah ini NP-hard untuk setiap t-norm, dan versi simetrisnya APX-hard.
3. *Versi galat terbesar mudah.* Untuk toleransi $\delta$, ada relasi $T$-transitif dalam $[R-\delta,R+\delta]$ tepat bila penutup-$T$ dari batas bawahnya tidak melebihi batas atasnya. Jadi kesukaran berasal dari menghitung banyak perubahan.

### Teorema 2 (PIVOT untuk setiap t-norm, juga berarah). Terbukti, menunggu telaah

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

### Proposisi 4 (PIVOT tidak dapat lebih baik untuk $\min$). Terbukti, menunggu telaah

*Untuk $T=\min$ ada contoh simetris dengan $\mathrm{OPT}=1$, $n=\Theta(3^h)$, dan $\mathbb E[\text{biaya}]\ge\frac h3$.* Ambil pasangan $j,k$ bernilai $0$, dan $3^{h-q}$ titik bernilai $q$ terhadap keduanya untuk $q=1,\dots,h$; antartitik nilainya minimum kedua taraf. Mengubah $x_{jk}$ menjadi $h$ sudah cukup. Di antara $j,k$ dan titik bertaraf $\ge q$, peluang pivot pertama bertaraf tepat $q$ paling sedikit $\frac13$, dan saat itu $x_{jk}$ naik ke $q$. $\square$

Padahal versi simetris $\min$ memiliki rasio $5$ (pendahulu nomor 2). Jadi struktur $T$ berpengaruh, dan PIVOT sendiri tidak menangkapnya.

## Dugaan

T-norm *divisibel* pada rantai berhingga (yang memenuhi $a\le b\Rightarrow a=T(b,c)$ untuk suatu $c$) dikenal sebagai jumlah ordinal blok Łukasiewicz. (Pernyataan ini pengetahuan umum; sumbernya belum dibuka.) Misalkan $\eta(T)$ tinggi blok terbesar. Jadi $\eta(\min)=1$ dan $\eta(\text{Łukasiewicz})=h$.

**Dugaan 1.** *Ada tetapan $C$ sehingga untuk setiap t-norm divisibel $T$ pada rantai berhingga, versi simetris memiliki algoritma polinomial berasio $C\,\eta(T)$, tidak bergantung pada banyak blok maupun $n$.* Kasus $\eta=1$ sudah diketahui dari pendahulu nomor 1 dan 2. Kasus satu blok mengikuti Teorema 2. Yang baru ialah campurannya.

**Dugaan 2 (berarah).** *Versi berarah untuk $T=\min$ memiliki rasio konstan yang tidak bergantung pada $h$.* Ini belum diuji; bila gugur, versi berarah dan simetris terpisah secara nyata.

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

Rentangnya kecil. Uji ini mendukung lema dan konstanta, tetapi tidak menguji Dugaan 1 dan 2.

## Rencana

1. Telaah Teorema 2 oleh sesi lain, terutama (d) untuk arah turun berarah dan (e) untuk $\kappa=2$.
2. Uji Dugaan 1 pada kasus terkecil yang bukan $\min$ dan bukan satu blok, yaitu dua blok ($h=3$, blok $2+1$ dan $1+2$). Gagasan kunci: himpunan pada nilai idempoten ialah relasi ekuivalen, jadi masalahnya berupa pengelompokan bertingkat dengan satu masalah metrik terbatas di antara dua tingkat. Kerjakan dari atas ke bawah dengan pengelompokan yang menghaluskan klaster optimum (teknik pendahulu nomor 1), lalu PIVOT di dalam blok.
3. **Titik keputusan.** Bila penghalusan merusak batas di dalam blok, cari contoh yang rasionya tumbuh dengan banyak blok.
4. Kecilkan konstanta $6$ pada digraf lewat pembulatan program linear, dan cari batas bawah celah integralitasnya.
5. Uji Dugaan 2 dengan mencari instance berarah untuk $\min$ yang celah program linearnya naik terhadap $h$.
6. Percobaan pada digraf nyata dan matriks kemiripan: PIVOT dan PIVOT dengan pencarian lokal, dibandingkan dengan penutup transitif, metode Garmendia dan Recasens, serta solusi eksak kecil.
7. Jalan mundur: Teorema 2, Akibat 3, Proposisi 1 dan 4, serta percobaan membentuk satu artikel tentang prapeurutan fuzzy.

## Risiko

- Penelaah dapat menilai Teorema 2 sebagai perumuman langsung. Kekuatannya bergantung pada Akibat 3 dan Dugaan 1.
- Hampiran *transitivity editing* berasio konstan mungkin sudah ada dengan nama lain (*closest preorder*, *minimum disagreement preorder*, *transitive approximation*). Penguji wajib mencarinya kembali.
- Bidang perbaikan metrik sedang ramai (tiga pracetak terbuka dari Agustus sampai November 2026).

## Langkah Berikutnya

Sesi penguji: gugurkan atau loloskan Teorema 2 dan kebaruan Akibat 3, lalu mulai langkah rencana 2.
