# L-010: Konsensus Berbiaya Minimum dengan Opini Kelompok OWA

- **Asal:** arah minat fuzzy dan optimasi (pengambilan keputusan kelompok). Bukan dari antrean karya lama.
- **Tahap:** Uji (dibuka 2027-01-01 pukul 08.32 WIB; Benih, Literatur, Dugaan, dan Uji awal pada sesi yang sama). Semua proposisi di bawah disusun sesi ini dan **menunggu telaah** sesi lain.
- **Sesi:** 2027-01-01 pukul 08.32 WIB (penyusun).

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

## Hasil Awal (menunggu telaah)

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

## Dugaan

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

## Rencana Sementara

1. Tulis dan uji algoritma median (Dugaan 2, $K=1$); perluas ke $K$ tetap.
2. Cari reduksi untuk Dugaan 1 dengan $W$ taklinear dan opini pakar murah yang berbeda; kandidat sumber: Subset Sum berkardinalitas atau 3-Partition.
3. Karakterisasi kecembungan (Q.2).
4. Titik keputusan: bila Dugaan 1 terbukti, artikel berupa peta kompleksitas. Bila justru ada algoritma polinomial umum, artikel berupa algoritma yang menggantikan program biner. Jalan mundur: Proposisi 4 dan algoritma median sebagai kontribusi minimum, ditambah uji skala besar.
5. Buka Zhang dkk. (2013) dan periksa apakah kesukaran sudah dibuktikan di sana.

## Langkah Berikutnya

Sesi lain menelaah Proposisi 1 sampai 4 sebagai penguji, lalu mengerjakan butir 1 dan 5 rencana.
