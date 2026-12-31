# Penempatan Bobot pada Titik Graf dengan Jumlah Lingkungan Hampir Sama

| Metadata | Nilai |
| --- | --- |
| ID | RS-0009 |
| Bidang | optimasi, graf, kombinatorika |
| Status | ready |
| Literatur dicek | 2027-01-01 |

## Sekilas

- **Masalah:** Bila jumlah label tetangga tidak dapat dibuat tepat sama di semua titik, seberapa kecil selisih terbesarnya, dan dapatkah penempatan yang baik ditemukan dengan cepat?
- **Target:** Orde tepat selisih terburuk pada graf teratur, algoritma polinomial yang mencapainya, dan bukti bahwa jaminan itu tidak dapat diperbaiki lebih dari konstanta.
- **Pembeda:** Artikel terdekat menuntut jumlah yang tepat sama, atau memilih grafnya. Di sini grafnya diberikan dan penyimpangannya diminimumkan dengan jaminan.

## Masalah Penelitian

Pelabelan ajaib jarak memberi label $1,\dots,n$ pada titik graf sehingga jumlah label tetangga sama di setiap titik. Kebanyakan graf tidak memilikinya.

**Definisi.** Diberikan graf $G$ dengan $n$ titik dan kekuatan $a_1\le\dots\le a_n$ dengan rentang $R=a_n-a_1$. Penempatan $f$ memasangkan setiap titik dengan tepat satu kekuatan. Tulis $w_f(v)=\sum_{u\in N(v)}f(u)$. Sebarannya ialah
$$s(G,a)=\min_f\Bigl(\max_vw_f(v)-\min_vw_f(v)\Bigr).$$
Untuk $a=(1,\dots,n)$ ditulis $s(G)$. Graf $G$ ajaib jarak tepat bila $s(G)=0$.

**Contoh.** Pada $K_n$ setiap titik melihat semua label kecuali labelnya sendiri, jadi $s(K_n)=n-1$ untuk penempatan apa pun. Pada siklus $C_4$, label $1$ dan $4$ diletakkan berseberangan, demikian pula $2$ dan $3$. Semua jumlahnya $5$, jadi $s(C_4)=0$.

**Makna.** Graf $r$-teratur adalah rancangan turnamen tak lengkap: titik ialah tempat undian dan sisi ialah pertandingan. Nilai $w_f(v)$ ialah total kekuatan lawan. Sebaran yang kecil berarti undian yang adil.

**Pertanyaan utama.** Untuk graf $r$-teratur, berapa sebaran paling buruk? Dapatkah penempatan dengan sebaran seorde itu ditemukan dalam waktu polinomial, dan dapatkah jaminannya diperbaiki?

## Tinjauan Literatur Singkat

Ukuran sebaran ini diperkenalkan oleh O'Neal dan Slater. Kajian sesudahnya hampir seluruhnya tentang sebaran nol. Syarat spektral untuk graf ajaib jarak sudah dikenal: graf teratur seperti itu harus memiliki nilai eigen nol. Gupta dkk. menunjukkan bahwa keadilan yang tepat NP-hard, juga pada kelas graf yang sempit, tetapi untuk multihimpunan kekuatan sembarang; kompleksitas untuk label $1,\dots,n$ mereka catat sebagai pertanyaan terbuka, dan Ebrahem, Hoory, dan Kotlar hanya menduga kesukaran untuk partisi ekuitabel yang berkaitan. Hampiran tidak dibahas. Artikel tentang undian adil memilih graf pertandingannya sekaligus, sehingga masalahnya berbeda. Pewarnaan dengan banyak tetangga merah dan biru yang sama ialah kasus kekuatan $\pm1$, dan kesukarannya diketahui untuk graf umum. Alat yang diperlukan berasal dari teori diskrepansi. Charikar, Newman, dan Nikolov membuktikan bahwa diskrepansi nol sukar dibedakan dari orde akar. Bansal dan Nagarajan memberi pembulatan yang menjaga matroid dengan galat berfaktor logaritma. Pada 2026 konjektur Komlós dibuktikan oleh Guo, Fang, dan Lu, lalu secara elementer oleh Karingula dan Lovett. Konstantanya diperkecil oleh Akbas dan Sra, dan Hollom menulis ulang bukti elementernya. Hubungan hasil itu dengan penempatan bobot secara bijektif tidak ditemukan pada artikel yang diperiksa.

## Celah Riset

Pada artikel yang diperiksa, belum ada batas atas atau batas bawah umum untuk sebaran pada graf teratur, algoritma berjaminan, ataupun kesukaran menghampirinya. Kompleksitas menentukan pelabelan ajaib jarak dengan label $1,\dots,n$ juga belum terjawab. Isi artikel O'Neal dan Slater baru terbaca pada abstrak dan pengantarnya, jadi celah ini masih perlu dicocokkan dengan naskah lengkapnya.

## Artikel Terdekat

- [O'Neal dan Slater (2011), An Introduction to Closed/Open Neighborhood Sums: Minimax, Maximin, and Spread](https://link.springer.com/doi/10.1007/s11786-011-0075-4): pendahulu definisi sebaran. Baru abstrak dan pengantarnya yang terbaca.
- [Gupta dkk. (2021), Multivariate Analysis of Scheduling Fair Competitions](https://arxiv.org/pdf/2102.03857): grafnya diberikan dan jumlahnya harus tepat sama. Tidak ada hampiran atau batas untuk penyimpangan.
- [Ebrahem, Hoory, dan Kotlar, An Infinite Family of Counterexamples to a Conjecture on Distance Magic Labeling](https://arxiv.org/html/2401.00807v2): partisi $\{1,\dots,n\}$ berjumlah sama untuk ukuran blok yang diberikan, dengan dugaan bahwa masalahnya mungkin NP-lengkap. Di sini kesukaran untuk label $1,\dots,n$ dibuktikan pada graf bipartit.
- [Finding Fair Draws for Incomplete Round Robin Tournaments (2026)](https://arxiv.org/pdf/2607.17901): grafnya dipilih bersama undiannya. Tidak ada jaminan hampiran atau batas spektral.
- [On Structural and Spectral Properties of Distance Magic Graphs](https://arxiv.org/html/2302.05652v2): syarat spektral untuk sebaran nol. Batas bawah di sini adalah versi kuantitatifnya.
- [Neighborhood Balanced Colorings](https://arxiv.org/html/2407.19793v1): kasus kekuatan $\pm1$ dengan sebaran nol. Graf pada bukti kesukarannya tidak dinyatakan teratur.
- [Charikar, Newman, dan Nikolov, Tight Hardness Results for Minimizing Discrepancy](https://www.cs.toronto.edu/~anikolov/Files/charikarM.pdf): sumber celah berorde akar. Banyak himpunan per unsur hanya dibatasi, tidak disamakan.
- [Bansal dan Nagarajan, Approximation-Friendly Discrepancy Rounding](https://arxiv.org/pdf/1512.02254): pembulatan yang menjaga matroid partisi, dengan faktor logaritma. Bijeksi tidak dibahas.
- [Weighted Equitability and Matroid-Constrained Discrepancy (2026)](https://arxiv.org/pdf/2608.13983): galat sebanding dengan derajat, bukan akarnya. Tidak ada penempatan bobot atau kesukaran.
- [Karingula dan Lovett (2026), An Elementary Proof of the Komlós Conjecture](https://arxiv.org/html/2609.20979v2): landasan batas atas.
- [Akbas dan Sra (2026), Tighter Bounds on Komlós Discrepancy](https://arxiv.org/html/2609.27172): konstanta keberadaan di bawah $6.9013$ dan algoritma deterministik polinomial berkonstanta $37.54$.
- [Hollom (2026), Proving the Komlós Conjecture Slowly](https://arxiv.org/pdf/2611.03427): uraian mandiri atas bukti elementer, dengan konstanta $18\sqrt3$.

## Kontribusi yang Ditargetkan

- **Utama:** sebaran terburuk pada graf $r$-teratur berorde tepat $\Theta(n\sqrt r)$ untuk setiap $r$, dan penempatan seorde itu ditemukan dalam waktu polinomial.
- **Utama:** pada graf bipartit $r$-teratur berkekuatan $\pm1$, untuk setiap $r$ yang cukup besar, sebaran terkecil yang mungkin NP-hard dibedakan dari $c\sqrt r$. Jadi jaminan $O(\sqrt r)$ tidak dapat diperbaiki lebih dari konstanta, kecuali $\mathrm P=\mathrm{NP}$.
- **Tambahan:** menentukan pelabelan ajaib jarak dengan label $1,\dots,n$ NP-lengkap, juga pada graf bipartit terhubung. Ini menjawab pertanyaan terbuka pada Gupta dkk. (2021) untuk graf umum.
- **Minimum:** batas bawah spektral, batas atas $O(R\sqrt{r\log r})$ lewat lema lokal Lovász, dan hasil kesukarannya. Ketiganya tidak memerlukan hasil Komlós 2026.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Batas spektral.* Misalkan $G$ teratur dan $\sigma$ nilai mutlak terkecil dari nilai eigennya pada ruang yang tegak lurus $\mathbf 1$. Maka
$$s(G)\ge\sigma\sqrt{\frac{n^2-1}3}.$$
Buktinya pendek: matriks ketetanggaan memperbesar simpangan baku label paling sedikit $\sigma$ kali, dan sebaran paling sedikit dua kali simpangan baku.
2. *Batas bawah untuk setiap derajat.* Ada $c>0$ sehingga untuk setiap $r\ge1$ ada graf $r$-teratur dengan $n$ sembarang besar dan $s(G)\ge cn\sqrt r$. Untuk $r\to\infty$ konstantanya mendekati $\frac1{\sqrt3}$. Grafnya dibangun dari himpunan selisih Singer yang ditambah sedikit unsur acak.
3. *Batas atas.* Tulis $K$ untuk konstanta Komlós. Untuk setiap graf $r$-teratur, $s(G,a)\le4\sqrt2\,KR\sqrt r$, dan untuk label $1,\dots,n$
$$s(G)\le\sqrt2\,K\sqrt r\,\bigl(n+\tfrac12\log_2n\bigr).$$
Gagasan kuncinya ada dua.
   - *Belahan bertingkat.* Kelas label dibelah dua berulang kali, dan setiap titik sementara bernilai rata-rata kelasnya. Pergeseran nilai mengecil secara geometris, jadi jumlah semua galatnya terbatas.
   - *Pasangan di dalam kelas.* Titik dipasangkan di dalam kelasnya, lalu satu naik dan satu turun. Penempatannya selalu bijektif, dan setiap taraf menjadi satu masalah penyeimbangan vektor bernorma paling besar $\sqrt{2r}$.

   Dengan $K<6.9013$ konstantanya paling besar $9.77$, tetapi itu hanya keberadaan. Algoritma polinomial berkonstanta $37.54$ memberi sekitar $53.1$.
4. *Tanpa Komlós.* Lema lokal Lovász pada blok label berlangkah memberi $s(G,a)=O(R\sqrt{r\log r})$ dalam waktu harapan polinomial. Batas itu tidak bergantung pada $n$ kecuali lewat $R$.
5. *Kesukaran.* Ada $c>0$, $\gamma>0$, dan $r_0$ sehingga untuk setiap $r\ge r_0$, tetap ataupun tumbuh sampai $\gamma n$, berlaku pada graf bipartit $r$-teratur dengan kekuatan $\pm1$ yang seimbang:
   - bila $r$ genap, NP-hard membedakan $s=0$ dari $s\ge c\sqrt r$;
   - bila $r$ ganjil, NP-hard membedakan $s=2$ dari $s\ge c\sqrt r$, dan $2$ ialah nilai terkecil yang mungkin.

   Reduksinya berangkat dari pembelahan himpunan berukuran empat menjadi dua lawan dua. Matriks sirkulan dari residu kuadratik memperbesar kegagalan sampai orde akar dan menjaga semua jumlah baris dan kolom tetap sama. Sisa derajat diisi blok $2\times2$ yang hanya mengubah jumlah sebesar konstanta.
6. *Akibat.* Pewarnaan dua warna dengan banyak tetangga merah dan biru yang sama NP-lengkap pada graf bipartit $r$-teratur untuk setiap $r$ genap yang cukup besar. Untuk kekuatan bulat positif yang semuanya berbeda dan berukuran polinomial, sebaran pada graf teratur tidak dapat dihampiri dalam faktor polinomial apa pun, kecuali $\mathrm P=\mathrm{NP}$.

7. *Kesukaran untuk label $1,\dots,n$.* Menentukan apakah $s(G)=0$ NP-lengkap, juga pada graf bipartit terhubung. Akibatnya $s(G)$ pada graf umum tidak dapat dihampiri dalam faktor berhingga apa pun, kecuali $\mathrm P=\mathrm{NP}$. Reduksinya dari RN3DM: diberikan $\tau_1,\dots,\tau_n$, adakah dua permutasi $\lambda,\mu$ dengan $\lambda(j)+\mu(j)=\tau_j$? Gagasan kuncinya tiga.
   - *Pemaksaan sisi.* Bila semua jumlah lingkungan pada graf bipartit sama dengan $w$, maka $\sum_{uv\in E}f(u)f(v)=w\,f(B)=w\,f(C)$, jadi kedua sisi berjumlah label sama. Bila $|B|=4D$ dan $T(N)=2T(4D)$, dengan $T(m)=\frac{m(m+1)}2$, sisi $B$ terpaksa menerima tepat label $1,\dots,4D$. Ukuran ini berasal dari persamaan Pell $x^2-2y^2=-1$ dengan $x=2N+1$ dan $y=8D+1$.
   - *Relasi linear.* Setiap titik baris memaksa jumlah label tetangganya sama dengan $W=D(4D+1)$. Dua baris yang berbeda hanya pada $P$ dan $Q$ memaksa $f(P)=f(Q)$. Relasi $f(b+i)+f(b+i+3)=f(b+i+1)+f(b+i+2)$ beserta dua relasi tambahan memaksa satu blok titik berlabel tepat seperti yang dimaksud, dan relasi jumlah memaksa himpunan label blok teratas.
   - *Peniruan.* Titik yang tersisa harus menerima dua blok label yang berjauhan, dan baris sasaran memaksa $f(x_j)+f(y_j)=8D+n+g+\tau_j$. Jadi setiap pasangan mengambil satu label dari tiap blok, yaitu penyelesaian RN3DM.

   Cara ini tidak berlaku pada graf teratur: di sana $n+1-f$ selalu ikut menjadi penyelesaian, sehingga label tidak dapat dipaksa.

**Yang hanya teruji secara komputasi.**

- Batas spektral tidak dilanggar pada 24 graf teratur kecil yang diperiksa menyeluruh dan 60 kasus kekuatan acak.
- Pada gabungan graf insidensi bidang proyektif berorde $2,3,5$, pencarian lokal memberi sebaran $0.557$ sampai $0.606$ kali $n\sqrt r$, dekat dengan batas bawahnya.
- Pada enam graf teratur acak dengan $64\le n\le512$, belahan bertingkat dengan penyeimbang heuristik memberi $0.84$ sampai $0.96$ kali $n\sqrt r$. Algoritma Komlós yang terbit belum dijalankan, jadi konstantanya belum teruji.
- Reduksi kesukaran diperiksa pada 144 masalah asal yang dapat dibelah, dan ketaksamaan kuncinya pada 6103 pewarnaan, tanpa pelanggaran.
- Reduksi kesukaran label $1,\dots,n$ pada graf 696 titik: penyelesaian RN3DM selalu memberi pelabelan yang sah. Pada model kolomnya, pemecah kendala membuktikan bahwa kedua sasaran tanpa penyelesaian untuk $n=4$ tidak memberi pelabelan, dan bahwa bentuk yang dipaksa tidak dapat dilanggar.
- Pada graf teratur acak, pencarian lokal memberi sebaran $0.077$ sampai $0.108$ kali $n\sqrt r$. Jadi kasus terburuk jauh lebih besar daripada kasus lazim.

## Rencana Pembuktian dan Komputasi

1. Baca naskah lengkap O'Neal dan Slater. Titik keputusan: bila batas umum untuk graf teratur sudah ada di sana, pusatkan artikel pada algoritma dan kesukarannya.
2. Tulis batas spektral, konstruksi batas bawah, dan batas atas tanpa Komlós dalam satu notasi. Bagian ini berdiri sendiri.
3. Tulis batas atas tanpa logaritma. Titik keputusan: bila hasil Komlós 2026 belum terbit di jurnal, nyatakan batasnya dengan $K$ sebagai parameter.
4. Tulis bukti kesukaran dari pembelahan himpunan sampai graf teratur. Nyatakan dengan jelas bahwa celah berorde akar berasal dari hasil terbit, dan yang ditambahkan ialah keteraturannya.
5. Terapkan belahan bertingkat yang diikuti pencarian lokal, dengan batas spektral sebagai sertifikat. Bandingkan dengan program bilangan bulat dan pencarian lokal saja pada anggaran yang sama, termasuk pada rancangan turnamen nyata.
6. Kaji graf teratur acak sebagai bagian tambahan.
7. Susun naskah beserta kode penguji.

## Relevansi Penerapan

Pada turnamen tak lengkap, setiap tim hanya bertemu sebagian lawan. Rancangan pertandingannya sering sudah tetap, dan yang dapat diatur ialah tim mana menempati tempat mana. Hasil ini memberi batas selisih kekuatan lawan yang selalu dapat dicapai, serta sertifikat bila suatu rancangan memang tidak dapat dibuat adil. Jaminannya bersifat kasus terburuk. Untuk rancangan kecil, program bilangan bulat mungkin lebih berguna, dan perbandingan itu belum dilakukan.

## Risiko dan Jalan Mundur

- **Pendahulu yang belum terbaca.** O'Neal dan Slater (2011) mungkin memuat batas umum. Naskahnya perlu diperoleh sebelum menulis. Slater (2016) membuktikan kesukaran untuk himpunan label umum dan perlu dibaca untuk memastikan label $1,\dots,n$ tidak tercakup; Gupta dkk. (2021) mengutipnya dan tetap mencatat kasus itu terbuka.
- **Landasan yang masih pracetak.** Batas atas tanpa logaritma mengutip hasil Komlós 2026. Bila landasan itu runtuh, batas dengan faktor $\sqrt{\log r}$ tetap berlaku.
- **Batas atas dinilai rutin.** Setelah Komlós tersedia, buktinya pendek. Naskah perlu menonjolkan orde yang tepat dan kesukaran pada graf teratur.
- **Celah akar sudah dikenal.** Yang baru ialah keteraturan penuh pada kedua sisi dan semua derajat besar, bukan celahnya.
- **Jalan mundur:** artikel yang memuat batas spektral, batas atas tanpa Komlós, konstruksi untuk setiap derajat, dan kesukaran pada graf teratur.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Seberapa sukar masalah ini untuk label $1,\dots,n$ pada graf teratur?
- Berapa konstanta terbaik di depan $n\sqrt r$? Kini letaknya di antara sekitar $0.577$ dan $9.77$.
- Berapa sebaran terkecil pada graf teratur acak?

## Riwayat Revisi

- 2027-01-01: Kesukaran untuk label $1,\dots,n$ pada graf bipartit ditambahkan setelah buktinya ditelaah ulang dan diperiksa dengan pemecah kendala.
- 2026-12-30: Ide dicatat setelah semua bukti pada bagian Bukti Awal ditelaah ulang dan pencarian literatur diulang.
