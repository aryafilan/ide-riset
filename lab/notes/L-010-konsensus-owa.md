# L-010: Konsensus Berbiaya Minimum dengan Opini Kelompok OWA

- **Asal:** arah minat fuzzy dan optimasi (pengambilan keputusan kelompok). Bukan dari antrean karya lama.
- **Tahap:** Matang (dibuka 2027-01-01 pukul 08.32 WIB). Proposisi 1 sampai 4 lolos telaah pada sesi 11.32 WIB. Teorema 5, 6, 7, 9 dan Proposisi 8 **lolos telaah** pada sesi 14.32 WIB. Lema 10, Teorema 11, dan Teorema 12 disusun pada sesi 14.32 WIB dan **menunggu telaah** sesi lain.
- **Sesi:** 2027-01-01 pukul 08.32 WIB (penyusun); 2027-01-01 pukul 11.32 WIB (penguji Proposisi 1 sampai 4, penyusun Teorema 5 sampai 9); 2027-01-01 pukul 14.32 WIB (penguji Teorema 5 sampai 9, penyusun Lema 10, Teorema 11, dan Teorema 12).

## Masalah

Ada $n$ pakar dengan opini $o_1,\dots,o_n\in[0,1]$ dan biaya satuan $c_k>0$. Opini baru $x\in[0,1]^n$ dicari dengan biaya sekecil mungkin, sehingga semua pakar dekat dengan opini kelompok:
$$\min_x\sum_k c_k|x_k-o_k|\quad\text{s.t.}\quad |x_k-g(x)|\le\varepsilon\ (\forall k),\qquad g(x)=\sum_{j=1}^n\omega_jy_j,$$
dengan $y_1\ge\dots\ge y_n$ nilai $x$ yang diurutkan turun dan $\omega$ bobot OWA ($\omega_j\ge0$, $\sum\omega_j=1$). Ini model OWA-MCC (Zhang dkk. 2011). Tulis $W_i=\omega_1+\dots+\omega_i$ dan $d_i=y_i-y_{i+1}\ge0$.

**Pertanyaan.** Untuk bobot $\omega$ dan biaya $c$ sebagai masukan, apakah OWA-MCC NP-hard? Untuk keluarga bobot mana masalahnya polinomial?

**Makna.** Pustaka menyebut model ini NP-hard tanpa bukti dan menyelesaikannya dengan program biner yang sudah kehabisan waktu pada sepuluh pakar. Batas yang tepat antara kasus mudah dan sukar menentukan kapan program biner memang perlu.

## Literatur yang Dibuka (2027-01-01)

1. [García-Zamora, Dutta, dan Martínez (2025), *Mutual Consensus and its Application in Minimum Cost Consensus Models*](https://arxiv.org/html/2511.01614v1): konsensus mutual $\max_{i<j}|x_i-x_j|\le\delta$ menjadi program linear setelah diurutkan. Pengantarnya menyatakan OWA-MCC umum "lead[s] to NP-hard problems" **tanpa bukti**. Hampirannya (ApOWAMCC) menjepit biaya optimum di antara dua program linear, tanpa jaminan rasio. Dengan biaya dan bobot pakar seragam, OWA-MCC menjadi program linear (Teorema 4 di sana).
2. [García-Zamora, Dutta, Labella, dan Martínez (2025), *OWA Operators in Large-Scale Group Decision-Making: An Analysis Based on Comprehensive Minimum Cost Consensus*, Informatica 36(3)](https://informatica.vu.lt/journal/INFORMATICA/article/1380/text) (sekitar 100 ribu dari 130 ribu karakter terbaca): OWA-CMCC diselesaikan sebagai program linear biner mengikuti Zhang dkk. (2013); program biner itu disebut NP-hard. Bobot umum mencapai batas waktu pada $\ge10$ pakar; bobot turun dan biaya seragam menjadi program linear (representasi Galand dan Spanjaard).
3. [García-Zamora dkk. (2022), *Relationship between the distance consensus and the consensus degree in CMCC models: A polytope-based analysis*, EJOR](https://sinbad2.ujaen.es/sites/default/files/publications/1-s2.0-S0377221722006580-main.pdf): untuk agregasi rata-rata berbobot, daerah layak berupa politop cembung; hubungan $\varepsilon$ dan $\gamma$ lewat redundansi kendala. Tidak ada hasil kompleksitas.
4. [Zhang, Huang, Xu, dan Herrera-Viedma (2022), *Consensus models with aggregation operators for minimum quadratic cost in group decision making*, Applied Intelligence](https://pmc.ncbi.nlm.nih.gov/articles/PMC9047610) (sekitar seperempat teks terbaca): untuk OWA, kasus biaya seragam menjadi program kuadrat dan urutan opini terjaga (Teorema 2); kasus rata-rata terpangkas $(0,\frac1{n-2},\dots,\frac1{n-2},0)$ ditangani khusus lewat pakar terkecil dan terbesar (Lema 3). Tidak ada hasil kompleksitas.
5. [Zhang, Dong, Xu, dan Li (2011), *Minimum-cost consensus models under aggregation operators*, IEEE TSMC-A](https://scholar.xjtu.edu.cn/en/publications/minimum-cost-consensus-models-under-aggregation-operators/) (hanya abstrak): memperkenalkan OWA-MCC dan pendekatan program linear; bobot $(\frac12,0,\dots,0,\frac12)$ memberi model Ben-Arieh.

Satu halaman gagal dibuka (digibug.ugr.es, penolakan bot). Artikel Zhang dkk. (2013) tentang program biner belum dibuka.

**Sintesis.** Semua artikel yang diperiksa menyelesaikan OWA-MCC dengan program linear pada kasus khusus (biaya seragam, bobot turun, rata-rata terpangkas) dan dengan program biner pada kasus lain. Kesukaran disebut, tetapi yang dibuktikan hanya bahwa program biner umum NP-hard, yang tidak berkata apa-apa tentang OWA-MCC.

**Celah.** Pada artikel yang diperiksa, kompleksitas OWA-MCC dengan biaya tak seragam belum dibuktikan, dan belum ada algoritma polinomial untuk keluarga bobot di luar kasus cembung.

## Hasil Awal (lolos telaah 2027-01-01 pukul 11.32 WIB)

**Proposisi 1 (bentuk celah).** $x$ layak bila dan hanya bila, dengan $R=y_1-y_n$,
$$R-\varepsilon\le\sum_{i=1}^{n-1}W_id_i\le\varepsilon.$$
*Bukti.* $g-y_n=\sum_j\omega_j\sum_{i\ge j}d_i=\sum_id_iW_i$ dan $y_1-g=\sum_j\omega_j\sum_{i<j}d_i=\sum_id_i(1-W_i)=R-\sum_iW_id_i$. Kendala $|x_k-g|\le\varepsilon$ untuk semua $k$ setara dengan $y_1-g\le\varepsilon$ dan $g-y_n\le\varepsilon$. $\square$

Jadi setiap celah $d_i$ membebani kendala atas dengan bobot $W_i$ yang naik menurut peringkatnya. Pakar murah dapat **melompati** pakar mahal untuk menggeser peringkat celah milik pakar mahal; di situlah sifat kombinatorialnya.

**Proposisi 2 (kasus cembung, cukup).** Bila $\omega_1\ge\omega_2\ge\dots\ge\omega_{n-1}$ dan $\omega_2\le\omega_3\le\dots\le\omega_n$ (jadi $\omega_2=\dots=\omega_{n-1}\le\min\{\omega_1,\omega_n\}$), daerah layaknya cembung dan OWA-MCC menjadi program linear.
*Bukti.* $g-y_n=\sum_j\lambda_jy_j$ dengan $\lambda=(\omega_1,\dots,\omega_{n-1},\omega_n-1)$ dan $y_1-g$ dengan $\lambda=(1-\omega_1,-\omega_2,\dots,-\omega_n)$. Jumlah terurut berkoefisien tak naik ialah kombinasi tak negatif jumlah $k$ terbesar ditambah fungsi linear, sehingga cembung. $\square$

Syarat ini **tidak perlu**: uji menunjukkan daerah layak untuk bobot turun $(0.6,0.3,0.1)$ tetap cembung pada kisi $26^3$, sejalan dengan klaim Informatica bahwa bobot turun memberi program linear. Karakterisasi tepat kecembungan masih terbuka (Q.2). Rata-rata terpangkas memberi daerah tak cembung untuk $n=4,5,6$.

**Proposisi 3 (struktur titik ekstrem).** Ada penyelesaian optimal yang semua nilainya berada di $O=\{o_k\}\cup\{0,1\}$, kecuali paling banyak dua blok nilai.
*Bukti.* Untuk permutasi tetap, masalahnya program linear pada $y$. Di titik ekstrem ada $n$ kendala aktif yang bebas linear di antara: $y_j=y_{j+1}$, $y_j=o_{\pi(j)}$ (titik patah biaya), $y_j\in\{0,1\}$, dan dua kendala Proposisi 1. Setiap blok nilai yang tidak memuat titik patah atau batas harus ditentukan oleh salah satu dari dua kendala terakhir. $\square$

**Proposisi 4 (bobot tengah konstan).** Bila $\omega_{a+1}=\dots=\omega_{n-b}$ dengan $a,b$ tetap, OWA-MCC dapat diselesaikan dengan $O(n^{a+b})$ program linear.
*Bukti.* Tebak $a$ pakar teratas beserta urutannya dan $b$ pakar terbawah beserta urutannya. Pakar lain berbobot sama, sehingga $g$ linear dan kendala urutan yang tersisa hanya "teratas $\ge$ tengah $\ge$ terbawah". $\square$

Keluarga ini memuat rata-rata, model Ben-Arieh $(\frac12,0,\dots,0,\frac12)$, dan rata-rata terpangkas dengan banyak pemangkasan tetap. Untuk rata-rata terpangkas, program biner pada Informatica sudah kehabisan waktu pada sepuluh pakar.

## Dugaan (dari sesi 08.32 WIB; Dugaan 1, Dugaan 2, dan Q.2 terjawab di bawah, menunggu telaah)

- **Dugaan 1.** OWA-MCC dengan $\omega$, $c$, dan $o$ sebagai masukan NP-hard (paling tidak dalam arti lemah).
- **Dugaan 2.** Untuk bobot median $\omega=e_m$ dan, lebih umum, bobot yang $W$-nya berupa tangga dengan $K$ anak tangga, OWA-MCC polinomial untuk $K$ tetap. Sketsa untuk median: tebak nilai median $v$; setiap pakar memilih sisi atas $[v,v+\varepsilon]$ atau bawah $[v-\varepsilon,v]$ dengan jumlah minimum per sisi, yang diselesaikan secara serakah; $v$ cukup diambil dari $O(n)$ titik patah. Belum ditulis rapi dan belum diuji.
- **Pertanyaan Q.2.** Untuk $\omega$ mana daerah layak cembung?

## Uji (2027-01-01)

- `mcc_eksak.py`: penyelesai eksak lewat semua permutasi dan program linear (HiGHS), $n\le6$.
- `uji1.py` → `uji1.txt`: 300 instans acak ($3\le n\le6$). Pada 122 instans urutan opini semula **tidak** optimal; rasio terburuk program linear berurutan terhadap optimum $9.90$. Pada contoh itu dua pakar murah melompat ke puncak bersama pakar mahal. Jadi Teorema 2 Zhang dkk. (2022) tidak meluas ke biaya tak seragam.
- `uji_cembung.py` → `uji_cembung.txt`: 400 bobot; semua 213 bobot pada keluarga Proposisi 2 tampak cembung; 35 bobot di luar keluarga juga tampak cembung, jadi syaratnya tidak perlu.
- `uji_turun.py` → `uji_turun.txt`: bobot $(0.6,0.3,0.1)$, semua pasangan titik layak pada kisi $26^3$, tidak ada titik tengah yang tak layak.
- `uji_ujung.py` → `uji_ujung.txt`: algoritma Proposisi 4 cocok dengan enumerasi pada 145 instans ($4\le n\le6$, $a,b\le2$); selisih terbesar $9.4\times10^{-14}$.
- `uji_blok.py` → `uji_blok.txt`: 200 instans; banyak blok bebas paling besar $2$, sesuai Proposisi 3.

## Yang Gagal

- Dugaan awal bahwa daerah layak cembung **tepat** pada keluarga Proposisi 2 gugur (35 bobot di luar keluarga tampak cembung, termasuk bobot turun).
- Percobaan reduksi kesukaran dengan pakar murah berbiaya nol gagal: pakar murah dapat diletakkan pada nilai kontinu, sehingga jumlah $\sum W_id_i$ dapat diatur sembarang dan tidak menyandikan Partition. Dengan $W$ linear ($\omega$ seragam) masalahnya memang mudah.
- Bila pakar murah hanya boleh menumpuk pada nilai pakar mahal dan semuanya beropini sama, masalahnya dapat diselesaikan dengan pemrograman dinamis atas peringkat; reduksi harus memakai opini pakar murah yang berbeda-beda.

## Sesi 2027-01-01 pukul 11.32 WIB

### Telaah Proposisi 1 sampai 4

Keempatnya lolos. Rincian yang perlu ditulis di naskah:

- Proposisi 1: hanya penjumlahan bertukar; berlaku juga bila $R=0$.
- Proposisi 2: syaratnya cukup, dan kini digantikan karakterisasi pada Proposisi 8.
- Proposisi 3: biaya linear sepotong-sepotong, jadi titik ekstrem diambil pada sel susunan titik patah; daerahnya terbatas sehingga optimum ada.
- Proposisi 4: bila $a=0$ atau $b=0$, kendala harus ditulis untuk semua pakar karena pakar tertinggi atau terendah tidak ditebak. Kode uji sudah melakukannya.

### Bentuk himpunan taraf

Tulis $O_t=\{k:o_k\ge t\}$ dan $S_t=\{k:x_k\ge t\}$. Keluarga $S_t$ tersarang turun terhadap $t$, dan
$$\sum_kc_k|x_k-o_k|=\int c(S_t\triangle O_t)\,dt,\qquad \sum_iW_id_i=\int_{y_n}^{y_1}W_{|S_t|}\,dt.$$
Semua bukti di bawah memakai bentuk ini. Biaya dihitung per taraf $t$, sedangkan kendala hanya melihat banyaknya anggota $S_t$.

### Teorema 5 (kesukaran dengan dua nilai biaya) — lolos telaah 14.32 WIB

**Pernyataan.** Untuk setiap bilangan rasional tetap $M>1$, menentukan apakah OWA-MCC memiliki penyelesaian berbiaya paling besar $C$ adalah NP-hard, walaupun $c_k\in\{1,M\}$ dan setiap bobot bernilai $0$ atau $\frac1m$ dengan $n=5m$.

*Konstruksi (dari Subset Sum $a_1,\dots,a_m$, sasaran $0<B<\sum a_i$).* Pilih $\theta$ rasional dengan $1<\theta<\min\{M,2\}$ dan $L=\theta\sum a_i$. Susun selang $I_i=(p_i,q_i]$ bersambung dari atas ke bawah: $q_1=2L$, $q_{i+1}=p_i$, $q_i-p_i=\theta a_i$, sehingga $p_m=L$. Tulis $u_i=p_i+a_i$. Pakar pada gawai $i$: satu **murah** (biaya $1$) di $q_i$, dan dua **mahal** (biaya $M$) di $u_i$ dan $p_i$. Tambahkan $2m$ pakar mahal di $0$. Peringkat $r_i=3(i-1)+2$ (milik $u_i$) berbobot $\frac1m$; yang lain nol. Tulis $G=\sum_iy_{r_i}$, $G_0$ nilai awalnya, $\varepsilon=\frac{G_0-B}m$, dan $C=\theta B$. Semua nilai lalu dibagi $2L$.

*Ya.* Bila $\sum_{i\in S}a_i=B$, geser pakar murah gawai $i\in S$ dari $q_i$ ke $p_i$. Biayanya $\theta B$, dan $y_{r_i}$ turun dari $u_i$ ke $p_i$, jadi $g-y_n=\varepsilon$. Karena $G\ge mL$, berlaku $g\ge L$, sehingga $y_1-g\le2L-g\le g=\varepsilon$.

*Tidak.* Ambil $x$ layak berbiaya paling besar $\theta B$, dengan $\eta=y_n$. Kendala memberi $G_0-G\ge B-m\eta$. Tulis $H(N)=\#\{i:r_i\le N\}$, $\delta(t)=(H(|O_t|)-H(|S_t|))^+$, dan $e(t)=c(S_t\triangle O_t)$. Maka $G_0-G\le\int\delta$.

1. Untuk $t<\eta$: $S_t$ memuat semua pakar, jadi $\delta=0$ dan $e\ge2mM$.
2. Pada $(0,p_m]$: $|O_t|=r_m+1$, jadi penurunan $\delta=\ell\ge1$ memerlukan paling sedikit $3\ell-1\ge2\ell$ pakar hilang, dan $e>\theta\delta$.
3. Pada $(u_i,q_i]$: $|O_t|=r_i-1$, jadi $\delta=\ell\ge1$ memerlukan $3\ell$ pakar hilang, dan $e\ge3\ell>\theta\ell+1$.
4. Pada $(p_i,u_i]$: $|O_t|=r_i$. Bila $\delta\ge2$ maka $e\ge3\delta-2\ge2\delta>\theta\delta$. Bila $\delta=1$ maka $e=1$ (tepat satu pakar murah hilang dan tidak ada perubahan lain) atau $e\ge\min\{M,2\}>\theta$.

Misalkan $T_i$ himpunan $t\in(p_i,u_i]$ dengan $\delta=e=1$. Bila $T_i=\emptyset$, maka $\int_{I_i}e\ge\theta\int_{I_i}\delta$, dengan kesamaan hanya bila $\delta=0$ hampir di mana-mana. Bila $T_i\ne\emptyset$, pakar murah yang hilang berasal dari nilai paling sedikit $q_i$, jadi ia hilang pula pada seluruh $(u_i,q_i]$. Di sana $e\ge\theta\delta+1$, sehingga
$$\int_{I_i}e\ \ge\ \theta\int_{I_i}\delta+(\theta-1)a_i-(\theta-1)|T_i|\ \ge\ \theta\int_{I_i}\delta,$$
dengan kesamaan hanya bila $|T_i|=a_i$, dan saat itu $\int_{I_i}\delta=a_i$.

Jadi biaya $\ge\theta\int\delta+2mM\eta\ge\theta B+(2M-\theta)m\eta$. Agar tidak lebih dari $\theta B$, haruslah $\eta=0$ dan semua kesamaan berlaku. Akibatnya $\int\delta=B$ dan setiap gawai menyumbang $0$ atau $a_i$: ada himpunan bagian berjumlah $B$. $\square$

**Ketajaman.** Dengan satu nilai biaya, urutan opini terjaga dan OWA-MCC menjadi satu program linear (sudah terbit). Jadi batasnya tepat antara satu dan dua nilai biaya.

### Teorema 6 (sedikit peringkat berbobot) — lolos telaah 14.32 WIB

**Pernyataan.** Bila banyak bobot tak nol paling besar $K$ dengan $K$ tetap, OWA-MCC diselesaikan dengan menyelesaikan $O(n^{K+2})$ masalah penugasan. Ini memuat median, kuantil, dan model Ben-Arieh.

*Bukti.* Sebut peringkat $1$, $n$, dan peringkat berbobot tak nol **istimewa**. Menurut Proposisi 3 ada optimum dengan paling banyak dua blok nilai di luar $O$, dan blok itu ditentukan oleh kendala yang ketat, jadi memuat peringkat istimewa. Tebak untuk setiap peringkat istimewa: nilainya di $O$, atau ia termasuk blok bebas pertama atau kedua (selang berurutan). Nilai blok bebas diperoleh dari satu atau dua kendala ketat yang taksingular. Setelah semua nilai istimewa $v_1\ge\dots\ge v_q$ tetap, kendala konsensus hanya perlu diperiksa. Sisanya masalah penugasan pakar ke posisi: posisi istimewa menuntut nilai $v_j$, dan posisi di antaranya membolehkan selang $[v_{j+1},v_j]$ dengan biaya $c_k$ kali jarak $o_k$ ke selang itu. Urutan di dalam selang dapat ditata ulang tanpa mengubah kendala. $\square$

### Teorema 7 (campuran rata-rata dan median) — lolos telaah 14.32 WIB

**Pernyataan.** Untuk setiap bilangan rasional tetap $\lambda\in(0,1)$, OWA-MCC dengan opini kelompok
$$g(x)=(1-\lambda)\cdot\text{rata-rata}(x)+\lambda\cdot\text{median}(x)$$
NP-hard. Padahal masalahnya polinomial untuk $\lambda=0$ (program linear) dan $\lambda=1$ (Teorema 6).

*Konstruksi (dari Subset Sum berkardinalitas: $a_1,\dots,a_m$, $q$, $B$).* Tulis $D=1+\sum a_k$, $\delta_k=D+a_k$, $v=8D$, dan $B'=qD+B$. Pakar **lentur** $k$ beropini $v+\delta_k$ dengan biaya $c_k=1+D/\delta_k\in(1,2]$. Pakar kaku berbiaya $M$: $q+1+e$ di $v+2D$, $m-q+1+e$ di $v$, dan satu di $0$. Jadi $n=2m+3+2e$ dan median berada pada peringkat $r=m+2+e$. Tulis $t=\frac{1-\lambda}n$ dan $\sigma=\lambda/t$; pilih $e$ polinomial sehingga $\sigma>2q+1$, lalu $M>\max\{\sigma+2,\frac1t\}$. Ambil $\varepsilon=t(\sum_ko_k-B')+\lambda v$ dan ambang biaya $C=qD+B'$.

*Ya.* Bila $|Z|=q$ dan $\sum_Za_k=B$, geser semua $k\in Z$ ke $v$. Biayanya $\sum_Z(\delta_k+D)=C$, mediannya menjadi $v$, dan $g=\varepsilon$ dengan $y_n=0$. Nilai $g$ paling sedikit $v(1-\frac1n)$, sehingga $2g\ge v+2D\ge y_1$ dan kendala atas dipenuhi.

*Tidak.* Ambil $x$ layak. Tulis $m_k$ besar penurunan pakar lentur, $\Phi$ jumlah penurunan pakar kaku, $\eta=y_n$, dan $y_r=v+h$ dengan $h^+=\max\{h,0\}$. Kendala memberi
$$\sum_km_k+\Phi\ \ge\ B'+\sigma h-\tfrac\eta t.$$
Karena semua pakar lentur yang turun di bawah $v$ belum cukup untuk membuat $y_r<v$, berlaku $h\ge-\Phi$. Misalkan $z$ pakar kaku atas turun sampai paling tinggi $y_r$. Paling banyak $r-1$ pakar bernilai di atas $y_r$, jadi paling sedikit $q-z$ pakar lentur memenuhi $m_k\ge\delta_k-h^+$. Karena $c_km_k=m_k+Dm_k/\delta_k$ dan $\delta_k\ge D$,
$$\text{biaya}\ \ge\ B'+qD-D\min\{z,q\}+(\sigma-q)h^++(M-\sigma-1)\Phi+\left(M-\tfrac1t\right)\eta.$$
Bila $z\ge1$: untuk $h^+\le D$ berlaku $\Phi\ge zD$, sehingga suku $\Phi$ melebihi $zD$; untuk $h^+>D$ berlaku $(\sigma-q)h^+>(q+1)D$. Jadi biaya selalu paling sedikit $C$, dan kesamaan memaksa $z=0$, $h^+=0$, $\Phi=0$, $\eta=0$, $\sum_km_k=B'$, serta $\sum_km_k/\delta_k=q$ dengan paling sedikit $q$ suku bernilai $\ge1$. Maka tepat $q$ pakar turun penuh dan yang lain diam, sehingga ada $Z$ dengan $|Z|=q$ dan $\sum_Za_k=B$. $\square$

**Kedudukan.** Proposisi 4 menangani bobot yang konstan kecuali pada ujung. Teorema 7 menunjukkan bahwa satu pengecualian di **tengah** sudah membuat masalahnya sukar.

### Proposisi 8 (kecembungan, menjawab Q.2) — lolos telaah 14.32 WIB

**Pernyataan.** Misalkan $n\ge3$ dan $0<\varepsilon<\frac12$. Daerah layak OWA-MCC cembung bila dan hanya bila kedua syarat berikut berlaku:

- (a) $\omega_n\ge\frac12$ atau $\omega_1\ge\omega_2\ge\dots\ge\omega_{n-1}$;
- (b) $\omega_1\ge\frac12$ atau $\omega_2\le\omega_3\le\dots\le\omega_n$.

*Bukti.* Tulis $f_1=g-y_n=\sum W_id_i$ dan $f_2=y_1-g=\sum(1-W_i)d_i$. Bila $\omega_n\ge\frac12$, semua $W_i\le\frac12$, jadi $f_1\le f_2$ dan kendala $f_1$ berlebih. Bila tidak, tetapi $\omega_1\ge\dots\ge\omega_{n-1}$, maka $f_1$ cembung. Hal yang sama berlaku untuk $f_2$. Jadi kedua syarat cukup. Sebaliknya, misalkan (a) gagal: $W_{n-1}>\frac12$ dan $\omega_j<\omega_{j+1}$ untuk suatu $j\le n-2$. Ambil $d_{n-1}$ besar dan $d_j>0$ kecil (bila perlu ditambahkan padanya) sehingga $f_1=\varepsilon$ dan $f_2<\varepsilon$; rentangnya kurang dari $2\varepsilon<1$. Tukar nilai pakar pada peringkat $j$ dan $j+1$. Kedua titik layak, tetapi pada titik tengahnya $f_1$ bertambah $\frac12(\omega_{j+1}-\omega_j)d_j>0$. Untuk (b) buktinya sama dengan $f_2$ dan $d_1$ besar. $\square$

Akibatnya bobot turun **tidak** selalu memberi daerah cembung: untuk $n\ge4$ diperlukan pula $\omega_1\ge\frac12$ atau nilai tengah yang konstan. Contoh $(0.6,0.3,0.1)$ dari sesi sebelumnya cembung karena $\omega_1\ge\frac12$. Hasil terbit tentang bobot turun memakai biaya seragam, jadi tidak bertentangan.

### Teorema 9 (waktu pseudo-polinomial) — lolos telaah 14.32 WIB, dicakup Teorema 11

**Pernyataan.** Misalkan hanya ada $\kappa$ nilai biaya yang berbeda dengan $\kappa$ tetap, opini dan $\varepsilon$ kelipatan $\frac1Q$, dan bobot kelipatan $\frac1Z$. OWA-MCC dapat diselesaikan dalam waktu polinomial dalam $n$, $Q$, dan $Z$. Jadi kesukaran Teorema 5 hanya kesukaran lemah.

*Bukti ringkas.* Pertukaran menunjukkan bahwa pakar berbiaya sama boleh dianggap menjaga urutan. Jadi $S_t$ ditentukan oleh vektor banyaknya anggota per kelas biaya, dan ada $O(n^\kappa)$ keadaan. Menurut Proposisi 3, keadaan hanya berubah di $O$ kecuali pada paling banyak dua taraf. Tebak kedua perubahan bebas itu (selang dan pasangan keadaan) serta letak $y_1$ dan $y_n$. Sisanya lintasan dengan $\sum W_id_i$ kelipatan $\frac1{QZ}$, sehingga biaya terkecil untuk setiap nilai jumlah itu dihitung dengan pemrograman dinamis. Untuk setiap nilai jumlah, letak dua perubahan bebas diperoleh dari program linear dengan dua peubah. $\square$

### Peta yang dihasilkan

| Kasus | Kerumitan |
| --- | --- |
| Satu nilai biaya, bobot sembarang | Program linear (terbit) |
| Dua nilai biaya, bobot $0$ atau $\frac1m$ | NP-hard (Teorema 5), pseudo-polinomial (Teorema 9) |
| Bobot tak nol paling banyak $K$ (median, kuantil) | Polinomial (Teorema 6) |
| Bobot konstan kecuali pada $a+b$ ujung (rata-rata terpangkas) | Polinomial (Proposisi 4) |
| Bobot konstan kecuali pada satu peringkat tengah | NP-hard (Teorema 7) |
| Banyak nilai biaya sembarang | Pseudo-polinomial (Teorema 11) dan memiliki FPTAS (Teorema 12); menunggu telaah |

### Literatur tambahan

6. [Zhang, Dong, dan Xu (2013), *Maximum expert consensus models with linear cost function and aggregation operators*, Computers and Industrial Engineering 66(1)](https://scholar.xjtu.edu.cn/en/publications/maximum-expert-consensus-models-with-linear-cost-function-and-agg/) (hanya abstrak): OWA-MCC berbobot sembarang ditulis sebagai program linear campuran $0$-$1$. Abstraknya tidak menyebut kesukaran. Teks lengkapnya belum terbaca.
7. [*Robust Min-Max (Regret) Optimization using Ordered Weighted Averaging* (arXiv 2308.08522)](https://arxiv.org/pdf/2308.08522) (lewat ringkasan halaman): meminimumkan OWA $K$ skenario pada politop NP-hard kuat bila $K$ masukan dan bobotnya tidak turun, lewat MINSAT, dan polinomial bila $K$ tetap. Ini **pendahulu wajib dirujuk**. Bedanya: di sana OWA berada pada fungsi tujuan dengan politop sembarang, sedangkan di sini politopnya hanya kubus dengan biaya terpisah, dan yang dibatasi ialah jarak ke OWA. Reduksinya tidak langsung berlaku di sini.
8. [*On the Strength of Linear Relaxations in Ordered Optimization* (arXiv 2510.09166)](https://arxiv.org/html/2510.09166v1) (lewat ringkasan halaman): kecembungan fungsi median terurut setara dengan bobot tak naik. Proposisi 8 berbeda karena menyangkut daerah layak dua kendala, yang dapat cembung walaupun salah satu fungsinya tidak.

Halaman García-Zamora dkk. (arXiv 2511.01614) dibuka ulang: kata NP-hard hanya muncul di pengantar, tanpa bukti dan tanpa rujukan. Mathematics 13(19), 3098 dibuka sebagian dan tidak membahas OWA. Lima pencarian baku dan satu pencarian mendalam tidak menemukan bukti kesukaran OWA-MCC.

### Uji

- `kelas.py`: penyelesai eksak yang hanya mencoba susunan kelas biaya, lalu satu program linear per susunan.
- `uji_teoremaA.py` → `uji_teoremaA.txt` (Teorema 5): 160 instans, $2\le m\le4$, $(M,\theta)\in\{(2,1.5),(1.2,1.1),(10,1.5)\}$; 61 ya dan 99 tidak; tanpa pelanggaran. Celah terkecil pada kasus tidak $0.1$.
- `uji_teoremaD.py` → `uji_teoremaD.txt` (Teorema 7): 200 instans, $m\le3$, $\lambda\in\{\frac12,\frac34\}$; 135 ya dan 65 tidak; tanpa pelanggaran. Celah terkecil $0.057$.
- `uji_jarang.py` → `uji_jarang.txt` (Teorema 6): 150 instans, $n\le6$, $K\le3$, 28 di antaranya median murni; selisih terbesar terhadap enumerasi $1.8\times10^{-14}$.
- `uji_cembung2.py` → `uji_cembung2.txt` (Proposisi 8): 3000 bobot, $3\le n\le7$; 1409 memenuhi syarat dan tidak ada penyangkal dari 300 pasangan titik per bobot; 1591 tidak memenuhi syarat dan semuanya memiliki penyangkal eksplisit.
- Teorema 9 belum diuji.

### Yang Belum Berhasil

- Syarat tersarang pada $S_t$ menghalangi pemrograman dinamis untuk banyak nilai biaya: pakar murah yang sudah dipakai harus diingat. Karena itu Teorema 9 memerlukan $\kappa$ tetap.
- Skema hampiran penuh tidak diklaim. Bila $R$ mendekati $2\varepsilon$, kendala $R-\varepsilon\le\sum W_id_i\le\varepsilon$ menjadi hampir berupa kesamaan, sehingga penskalaan biasa tidak menjaga kelayakan.

## Sesi 2027-01-01 pukul 14.32 WIB

### Telaah Teorema 5 sampai 9

Semuanya lolos setelah setiap langkah dihitung ulang.

- **Teorema 5.** Banyak pakar hilang yang diperlukan per taraf ($3\ell-1$, $3\ell$, dan $3\ell-2$) benar. Pada kasus kesamaan perlu ditulis bahwa $\delta=0$ hampir di mana-mana pada $(u_i,q_i]$, sehingga $\int_{I_i}\delta=a_i$.
- **Teorema 6.** Blok bebas yang tidak memuat peringkat istimewa tidak muncul pada kendala mana pun, sehingga tidak mungkin ada pada titik ekstrem. Syarat itu cukup untuk pembuktian.
- **Teorema 7.** Perlu ditulis bahwa pakar kaku di $v$ dan di atasnya berjumlah $m+2+2e\ge r$; dari situ $h\ge-\Phi$. Batas $m_k\ge\delta_k-h^+$ boleh bernilai negatif.
- **Proposisi 8.** Keterangan "bila perlu ditambahkan padanya" tidak diperlukan karena $j\le n-2$.
- **Teorema 9.** Pertukaran, titik ekstrem, dan pemrograman dinamisnya sah. Hasil ini kini dicakup Teorema 11, yang tidak memerlukan banyak nilai biaya tetap.

Kedua reduksi dijalankan ulang (48 instans Teorema 5 dan 60 instans Teorema 7) tanpa pelanggaran.

### Lema 10 (satu parameter dan satu arah) — terbukti, menunggu telaah

Tulis $g$ untuk OWA, $P_\gamma(o)$ untuk $o$ yang setiap komponennya dipotong ke $[\gamma-\varepsilon,\gamma+\varepsilon]$, $K(\gamma)=\sum_kc_k|o_k-P_\gamma(o)_k|$, dan $\Phi(\gamma)=g(P_\gamma(o))-\gamma$.

**Pernyataan.**
(i) $x$ layak bila dan hanya bila ada $\gamma$ dengan $x\in[\gamma-\varepsilon,\gamma+\varepsilon]^n$ dan $g(x)=\gamma$.
(ii) Untuk $\gamma$ tetap dengan $\Phi(\gamma)\ge0$, ada penyelesaian termurah dengan $x\le P_\gamma(o)$. Biayanya $K(\gamma)$ ditambah biaya termurah menurunkan $P_\gamma(o)$ di dalam jendela sampai $g(x)\le\gamma$. Bila $\Phi(\gamma)\le0$, berlaku pernyataan cermin dengan menaikkan.
(iii) $\Phi$ tidak naik terhadap $\gamma$.

*Bukti.* (i) langsung dari definisi. (ii) Untuk $x$ di dalam jendela, biayanya $K(\gamma)+\sum c_k|x_k-P_\gamma(o)_k|$. Ganti $x$ dengan $x'=\min\{x,P_\gamma(o)\}$: biayanya tidak naik dan $g(x')\le\gamma$. Gerakkan $x'$ lurus menuju $P_\gamma(o)$; biayanya turun, dan karena $g$ kontinu serta $g(P_\gamma(o))\ge\gamma$, suatu saat $g=\gamma$. Titik itu layak. (iii) $P_\gamma(o)$ naik paling banyak sebesar kenaikan $\gamma$ pada setiap komponen, dan OWA monoton serta setara terhadap geseran, jadi $g(P_\gamma(o))$ berkonstanta Lipschitz $1$. $\square$

**Arti.** Kendala dua sisi $R-\varepsilon\le\sum W_id_i\le\varepsilon$ berubah menjadi **satu** kendala monoton $g(x)\le\gamma$. Sifat "hampir berupa kesamaan" yang menghalangi skema hampiran pada sesi 11.32 WIB hilang, dan toleransi tidak perlu dilonggarkan.

### Pemrograman dinamis selang

Ambil $\gamma$ tetap dengan $\Phi(\gamma)>0$; kasus lain lewat $x\mapsto1-x$ dan bobot yang dibalik. Tulis $o'=P_\gamma(o)$ dan $l=\max\{\gamma-\varepsilon,0\}$. Titik patah $b_1>\dots>b_m$ ialah nilai $o'_k>l$, ditambah beberapa nilai tambahan bila perlu, dengan $b_{m+1}=l$. Taraf $i$ adalah selang $(b_{i+1},b_i]$. Misalkan $x$ hanya bernilai pada titik patah. Tulis $A_i$ himpunan pakar yang turun melewati taraf $i$, $N_i$ pakar dengan $o'_k=b_i$, dan $M_i=\#\{k:o'_k\ge b_i\}$. Maka $A_i\subseteq A_{i-1}\cup N_i$, biayanya $\sum_i(b_i-b_{i+1})c(A_i)$, dan
$$g(x)-l=\sum_i(b_i-b_{i+1})\,W_{M_i-|A_i|}.$$

**Ambang.** Urutkan pakar menurut biaya dengan pemecah seri yang tetap. Ada pilihan termurah yang setiap $A_i$-nya berupa $|A_i|$ pakar termurah dari $A_{i-1}\cup N_i$. Bila $e\in A_i$ lebih mahal daripada $f\in(A_{i-1}\cup N_i)\setminus A_i$, ganti $e$ dengan $f$ pada semua taraf mulai $i$ selama $e$ masih aktif; semua $|A_i|$ tetap. Jadi ada ambang $\theta_i$ sehingga $k\in A_i$ tepat bila peringkat biaya $k$ tidak melebihi $\theta_s$ untuk setiap taraf $s$ dari asal $k$ sampai $i$.

**Rekursi.** Pecah selang taraf $[i,j]$ pada taraf $s$ yang ambangnya paling kecil, $\theta^*$. Pakar yang berasal dari $[i,j]$ dengan peringkat paling besar $\theta^*$ tidak pernah berhenti di dalam $[i,j]$, jadi biayanya pasti. Misalkan $F(i,j,\theta,e)$ memuat pasangan (biaya, $J$) tak terdominasi untuk taraf $i..j$ bila semua ambangnya $\ge\theta$, dengan $e$ pakar berperingkat $\le\theta$ yang masuk dari atas, dan biaya hanya dihitung untuk pakar berperingkat $>\theta$ yang berasal dari $[i,j]$. Maka $F(i,j,\theta,e)$ diperoleh dari semua $s$ dan $\theta^*\ge\theta$ dengan menjumlahkan
- biaya pasti pakar asal $[i,j]$ berperingkat dalam $(\theta,\theta^*]$, dihitung sampai akhir taraf $j$;
- suku taraf $s$, yaitu $(b_s-b_{s+1})W_{M_s-e'}$ dengan $e'=e+\#\{\text{asal }[i,s],\ \text{peringkat}\le\theta^*\}$;
- satu unsur $F(i,s-1,\theta^*,e)$ dan satu unsur $F(s+1,j,\theta^*,e')$.

Ada $O(n^4)$ keadaan dengan $O(n^2)$ pilihan $(s,\theta^*)$. Banyak nilai biaya tidak berpengaruh.

### Teorema 11 (pseudo-polinomial untuk biaya sembarang) — terbukti, menunggu telaah

**Pernyataan.** Bila opini dan $\varepsilon$ kelipatan $\frac1Q$ serta bobot kelipatan $\frac1Z$, OWA-MCC diselesaikan secara eksak dalam waktu polinomial terhadap $n$, $Q$, $Z$, dan panjang biner biaya $c$.

*Bukti.* Menurut Proposisi 3, nilai bebas pada titik ekstrem ditentukan oleh paling banyak dua persamaan kendala. Setelah dikalikan $Z$, koefisiennya bilangan bulat yang mutlaknya $\le Z$, jadi determinannya bilangan bulat $D$ dengan $|D|\le2Z^2$. Semua nilai opini optimum berupa kelipatan $\frac1{QD}$ dan $\gamma=g(x)$ kelipatan $\frac1{QDZ}$. Coba semua $D$ dan semua $\gamma$ yang demikian, lalu tambahkan semua kelipatan $\frac1{QD}$ di dalam jendela sebagai titik patah. Banyaknya polinomial dalam $Q$ dan $Z$, dan semua $J$ kelipatan dari satu bilangan yang penyebutnya polinomial dalam $Q$ dan $Z$. Jadi untuk setiap nilai $J$ cukup disimpan biaya terkecilnya. $\square$

Akibatnya OWA-MCC **tidak** NP-hard kuat (kecuali P $=$ NP) dengan pengodean uner untuk opini, $\varepsilon$, dan bobot. Kesukaran lemah pada Teorema 5 dan 7 tidak dapat ditingkatkan.

### Teorema 12 (skema hampiran penuh) — terbukti, menunggu telaah

**Pernyataan.** OWA-MCC dengan bobot dan biaya sembarang memiliki FPTAS: untuk setiap $\delta\in(0,1]$ diperoleh penyelesaian yang **layak secara eksak** dengan biaya paling besar $(1+\delta)$ kali optimum, dalam waktu polinomial terhadap panjang masukan dan $\frac1\delta$.

*Bukti.* Nilai optimum $0$ hanya bila $o$ sendiri layak. Ambil penyelesaian optimal di titik ekstrem dan $\gamma^*=g(x^*)$; anggap $\Phi(\gamma^*)>0$.

1. *Kisi untuk $\gamma$.* Misalkan $a$ titik $o_k\pm\varepsilon$ (atau $0$) terbesar yang tidak melebihi $\gamma^*$. Naikkan $\gamma^*$ ke $\gamma'\le(1+\delta)(\gamma^*-a)+a$ tanpa melewati titik semacam itu yang berikutnya. Ambil $x'=\max\{x^*,\gamma'-\varepsilon\}$. Karena geseran itu, $g(x')\le\gamma'$ dan $x'$ berada di jendela $\gamma'$. Biaya hanya bertambah pada pakar dengan $o_k\le\gamma^*-\varepsilon$. Pergeserannya semula paling sedikit $\gamma^*-a$ dan bertambah paling besar $\delta(\gamma^*-a)$, jadi biaya total naik paling besar dengan faktor $1+\delta$. Bila $\Phi(\gamma')<0$, pakai nol $\gamma_0$ dari $\Phi$ di antara $\gamma^*$ dan $\gamma'$; biaya $K(\gamma_0)$ terbatas oleh hitungan yang sama.
2. *Kisi untuk satu nilai bebas.* Untuk $\gamma'$ tetap hanya ada satu kendala selain batas, jadi ada paling banyak satu blok bernilai $b_i-z$ di luar titik patah. Setiap pakar pada blok itu telah turun paling sedikit $z$. Memperbesar $z$ menjadi paling besar $(1+\delta)z$ di dalam taraf yang sama menurunkan $g$ dan menaikkan biaya paling besar dengan faktor $1+\delta$.
3. *Ukuran kisi.* $\gamma^*-a$ dan $z$ yang tidak nol berupa bilangan rasional dengan panjang biner polinomial, jadi kisi geometriknya memuat polinomial$/\delta$ titik. Titik kisi dibulatkan ke bilangan rasional pendek.
4. *Pembulatan biaya.* Setelah $\gamma'$ dan $z$ ditebak, semua nilai berada pada $m\le n+2$ titik patah. Untuk tebakan nilai $V$, bulatkan setiap biaya pasti ke bawah menjadi kelipatan $u=\delta V/m$, dan simpan $J$ terkecil untuk setiap biaya bulat sampai $V$. Ada paling banyak $m$ suku, jadi kesalahannya paling besar $\delta V$. Nilai $V$ dicari pada kisi geometrik.
5. *Kelayakan.* Hasilnya memenuhi $g(x)\le\gamma'$; menurut Lema 10 gerakan menuju $P_{\gamma'}(o)$ memberi $g=\gamma'$ tanpa menambah biaya.

Ketiga faktor digabung dan $\delta$ diperkecil dengan tetapan. $\square$

**Gabungan dengan Teorema 5 dan 7.** Peta kini tertutup untuk kesukaran umum: masalahnya NP-hard dalam arti lemah dan memiliki FPTAS, untuk bobot dan biaya apa pun.

### Uji

- `dp_selang.py`: pemrograman dinamis selang dengan garis depan Pareto.
- `uji_dp.py` → `uji_dp.txt`, $3\le n\le6$, separuh instans memuat opini seri:
  - (A) 400 instans dengan $\gamma$ acak, 201 memerlukan gerakan: pemrograman dinamis cocok dengan enumerasi semua pilihan titik patah.
  - (B) 378 instans: nilai pada $\gamma=g(x^*)$ sama dengan optimum OWA-MCC dari enumerasi permutasi; selisih terbesar $1.5\times10^{-8}$. Optimum memakai arah turun pada 141 instans, arah naik pada 150, dan hanya pemotongan pada 87.
  - (C) sebagian instans (B): kisi $\gamma$ dan satu nilai bebas dengan $\delta=0.1$ memberi rasio terbesar $1.0614$, di bawah batas $1.21$.
- `uji_dp_skala.py` → `uji_dp_skala.txt`: pembulatan biaya pada 158 instans tanpa pelanggaran (kekurangan terbesar $0.075$ dengan batas $0.1$). Satu pemrograman dinamis untuk $n=14$ memakan $0.2$ detik.
- **Belum diuji:** FPTAS dari awal sampai akhir dengan semua kisi, Teorema 11 dengan semua penyebut $D$, dan perbandingan waktu dengan program biner.

### Pencarian ulang pendahulu

Tujuh pencarian dengan istilah lain (*inverse ordered median*, *bribery*, *distortion risk measure*, *pseudo-polynomial consensus*) dan enam halaman. Tidak ditemukan bukti kesukaran atau skema hampiran untuk OWA-MCC.

9. [Gassner (2012), *An inverse approach to convex ordered median problems in trees*, J. Comb. Optim. 23(2)](https://ideas.repec.org/a/spr/jcomop/v23y2012i2d10.1007_s10878-010-9353-3.html) (abstrak): mengubah panjang sisi dengan biaya terkecil supaya suatu titik menjadi median terurut; NP-hard pada pohon. **Wajib dirujuk.** Bedanya: kendalanya keoptimalan lokasi, bukan jarak ke nilai OWA.
10. [Nguyen, Nguyen-Thu, dan Hung (2018), *On the complexity of inverse convex ordered 1-median problem on the plane and on tree networks*, Math. Methods Oper. Res. 88(2)](https://ideas.repec.org/a/spr/mathme/v88y2018i2d10.1007_s00186-018-0632-6.html) (abstrak): NP-hard pada garis bila bobot atau koordinat boleh diubah. **Wajib dirujuk**, terutama kasus koordinat pada garis, yang paling dekat dengan menggeser opini. Teks lengkapnya perlu dibaca.
11. [Chassein, Goerigk, Kasperski, dan Zieliński, *Approximating multiobjective combinatorial optimization problems with the OWA criterion* (arXiv 1804.03594)](https://arxiv.org/pdf/1804.03594) (lewat ringkasan halaman): OWA sebagai fungsi tujuan atas $K$ skenario; FPTAS hanya untuk $K$ tetap, dan bobot umum tidak dapat dihampiri pada lintasan terpendek. Tidak membahas perubahan masukan berbiaya minimum.

Tiga halaman lain dibuka dan tidak terkait: arXiv 2603.28574, Ferraioli dan Ventre (2019), serta Guo dkk. (EJOR 2023, hanya abstrak).

## Rencana Penyelesaian

1. Telaah Lema 10, Teorema 11, dan Teorema 12 oleh sesi lain. **Titik keputusan:** bila bertahan, artikel berupa peta kerumitan lengkap OWA-MCC dengan FPTAS. Bila Teorema 12 gagal, jalan mundurnya peta tanpa FPTAS (Teorema 5, 6, 7, 9 dan Proposisi 8).
2. Baca teks lengkap Nguyen dkk. (2018) dan Zhang, Dong, dan Xu (2013) untuk memastikan tidak ada hasil yang mendahului.
3. Susun algoritma praktis: pangkas pencarian $\gamma$ dengan batas bawah $K(\gamma)$ yang cembung, dan rapatkan waktu pemrograman dinamis.
4. Perluas ke konsensus menyeluruh (CMCC), yang menambahkan syarat rata-rata jarak, dan ke biaya naik dan turun yang berbeda. Lema 10 tetap berlaku untuk biaya tak setangkup; CMCC belum diperiksa.
5. Bandingkan dengan program biner terbit pada 10 sampai beberapa ratus pakar, dengan anggaran waktu yang sama, termasuk kasus yang dimenangkan program biner.
6. Tulis naskah.

## Langkah Berikutnya

Sesi lain menelaah Lema 10, Teorema 11, dan Teorema 12, terutama argumen ambang, pembagian biaya pada rekursi, dan kisi $\gamma$ ketika $\Phi$ berganti tanda. Setelah itu kurasi menilai gerbang. Bahan yang dicari: teks lengkap Nguyen dkk. (2018) dan Zhang, Dong, dan Xu (2013).
