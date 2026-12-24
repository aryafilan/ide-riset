# L-003: Harga Ketersarangan Selimut Titik pada Graf Fuzzy

- **Asal:** gagasan baru, dipicu oleh PB-024 (bilangan dominasi dan bilangan kromatik); bukan pengembangan graf flake
- **Bidang:** graf fuzzy, optimasi kombinatorial, algoritma hampiran
- **Tahap:** Rencana (Teorema 1 sampai 5 terbukti oleh penyusunnya dan menunggu penguji)
- **Sesi:** 2026-12-24 pukul 08.32 WIB (penyusun)

## Masalah

Misalkan $G$ graf dengan bobot titik $w \ge 0$ dan derajat keanggotaan sisi $\mu(e) \in (0,1]$. Misalkan nilai keanggotaan yang muncul adalah $\alpha_1 > \alpha_2 > \dots > \alpha_m$. Potongan-$\alpha$ membentuk barisan $G_1 \subseteq G_2 \subseteq \dots \subseteq G_m$ dengan $G_j$ memuat semua sisi berkeanggotaan minimal $\alpha_j$. Tulis $\tau_j$ untuk bobot minimum selimut titik $G_j$.

Selimut titik fuzzy adalah himpunan fuzzy $\mu_D$ pada titik dengan $\max\{\mu_D(u),\mu_D(v)\} \ge \mu(uv)$ untuk setiap sisi. Syarat ini setara dengan rantai $D_1 \subseteq \dots \subseteq D_m$ dengan $D_j$ selimut titik $G_j$. Selimut minimum tiap taraf umumnya tidak tersarang, sehingga kumpulan solusi per taraf bukan himpunan fuzzy.

**Harga ketersarangan** adalah $\pi(G)=\min_{D_1 \subseteq \dots \subseteq D_m}\max_j w(D_j)/\tau_j$, dengan taraf ber-$\tau_j=0$ diabaikan (di sana dipilih $D_j$ kosong setelah titik berbobot nol dimasukkan). Pertanyaannya: berapa nilai terbesar $\pi(G)$ untuk $m$ taraf?

Dalam bahasa algoritma, ini sama dengan selimut titik inkremental dengan urutan sisi yang sudah diketahui.

## Literatur yang Dibuka

- [Baligács, Online and Incremental Fractional Vertex Cover on Trees (ESA 2026)](https://arxiv.org/pdf/2608.24630): **terdekat**. Urutan sisi diketahui dan solusi hanya boleh bertambah. Rasio tepat $3/2$ untuk selimut pecahan pada pohon tak berbobot; versi bulat pada hutan masih dugaan. Pada bagian yang dibaca, graf umum, bobot titik, dan ketergantungan pada $m$ tidak dibahas.
- [A Tight Bound on Online Vertex Cover under Edge Arrivals (2026)](https://arxiv.org/pdf/2608.04994): bila sisi berikutnya tidak diketahui, rasio 2 tidak dapat diperbaiki, juga untuk selimut pecahan pada graf bipartit. Versi dengan urutan diketahui tidak dibahas.
- [Some Results on Incremental Vertex Cover Problem (2010)](https://www.springerprofessional.de/en/some-results-on-incremental-vertex-cover-problem/3325426) (halaman abstrak): graf tetap dan target banyaknya sisi terselimuti yang naik. Batas bawah $\varphi$, dan $\varphi\alpha$ untuk dua target. Masalahnya berbeda, tetapi kemunculan $\varphi$ perlu dibandingkan.
- [Incremental Medians via Online Bidding](https://arxiv.org/pdf/cs/0504103): permainan tawaran dengan nilai tepat 4 (deterministik) dan $e$ (acak).
- [Incremental Dominating Set (2026)](https://arxiv.org/pdf/2606.27469): titik datang satu per satu dan pembandingnya juga solusi inkremental, sehingga ukurannya berbeda.
- [Multistage Vertex Cover](https://arxiv.org/pdf/1906.00659): perubahan antartahap dibatasi, tetapi solusi tidak harus tersarang dan tidak ada rasio per tahap.
- [On Valuation and Optimization Problems in Fuzzy Graphs](https://pubsonline.informs.org/doi/fpi/10.1287/ijoc.2.1.74) (halaman abstrak): prosedur umum lewat potongan-$\alpha$, diterapkan pada lintasan minimum.
- [Fuzzy vertex covering of fuzzy graphs (2025/2026)](https://api.crossref.org/works/10.1142%2FS1793005726500390) (metadata dan abstrak): selimut fuzzy berdasarkan radius, diselesaikan dengan LINGO.
- [The price of incrementality in k-center clustering (2026)](https://arxiv.org/pdf/2606.08713): harga inkremental tepat 2 untuk $k$-center, dicapai sebagai limit konstanta berhingga yang di bawah 2. Bentuk hasilnya mirip, tetapi masalah dan konstantanya berbeda. Istilahnya perlu diselaraskan.
- [Fuzzy covering problem of fuzzy graphs](https://pmc.ncbi.nlm.nih.gov/articles/PMC8012023/) (sebagian terbaca): selimut didefinisikan lewat fungsi kesamaan. Pada bagian yang terbaca tidak ada potongan-$\alpha$ atau jaminan hampiran.
- [Max-min fuzzy relational equalities as a generalization of the vertex cover problem](https://arxiv.org/pdf/2309.12185) (sebagian terbaca): optimum global satu fungsi tujuan, bukan mutu serentak per taraf.

**Belum terbaca:** [Lin dkk., A General Approach for Incremental Approximation and Hierarchical Clustering](https://epubs.siam.org/doi/abs/10.1137/070698257) (halaman jurnal tidak terbuka). Abstrak seminar salah satu penulisnya hanya menyebut $k$-vertex cover sebagai kemungkinan perluasan. Ini rujukan wajib bagi penguji.

**Celah.** Pada artikel yang diperiksa, rasio tepat selimut titik bulat yang tersarang pada graf umum sebagai fungsi banyaknya taraf belum dibahas. Kajian selimut pada graf fuzzy yang dibuka juga tidak memberi jaminan mutu serentak pada semua potongan-$\alpha$.

## Hasil

Tulis $\rho_m$ untuk akar di $[1,2)$ dari $\sum_{k=1}^m \rho^{-k}=1$, yaitu konstanta $m$-bonacci: $\rho_1=1$, $\rho_2=\varphi\approx1.618$, $\rho_3\approx1.839$, $\rho_4\approx1.928$, dan $\rho_m\to2$. Barisan ini naik tegas.

### Teorema 1 (batas atas)

Untuk setiap graf berbobot dengan $m$ taraf, $\pi(G)\le\rho_m$.

**Sifat S.** Himpunan $D$ bersifat S pada graf $H$ bila $w(A)\le w(N_H(A))$ untuk setiap himpunan bebas $A\subseteq D$ di $H$.

**Lema 1.** Bila $D$ bersifat S pada $H$ dan $I$ bebas di $H$, maka $w(D\cap I)\le\tau(H)$.

*Bukti.* Ambil selimut minimum $C'$ dan $A=(D\cap I)\setminus C'$. Titik $A$ tidak terselimuti, sehingga $N(A)\subseteq C'$. Karena $A\subseteq I$, berlaku $N(A)\cap I=\emptyset$. Jadi $w(D\cap I)\le w(A)+w(C'\cap I)\le w(N(A))+w(C'\cap I)\le w(C')$. ∎

**Lema 2 (penggabungan).** Misalkan $H\subseteq G$, $X$ bersifat S pada $H$, dan $C$ selimut minimum $G$. Maka $X\cup C$ bersifat S pada $G$ dan $w(X\cup C)\le\tau(H)+\tau(G)$.

*Bukti.* Himpunan $V\setminus C$ bebas di $G$, jadi juga bebas di $H$. Lema 1 memberi $w(X\setminus C)\le\tau(H)$, sehingga batas bobotnya berlaku. Sekarang ambil $A\subseteq X\cup C$ yang bebas di $G$, lalu tulis $A_1=A\setminus C\subseteq X$ dan $A_2=A\cap C$.

- $A_1$ bebas di $H$, sehingga $w(A_1)\le w(N_H(A_1))\le w(N_G(A_1))$. Selain itu $N_G(A_1)\subseteq C$.
- $A_2$ bebas, sehingga $(C\setminus A_2)\cup(N_G(A_2)\setminus C)$ juga selimut $G$. Keminimuman $C$ memberi $w(A_2)\le w(N_G(A_2)\setminus C)$.

Kedua himpunan tetangga itu saling lepas dan termuat di $N_G(A)$. Jadi $w(A)\le w(N_G(A))$. ∎

*Bukti Teorema 1.* Induksi pada $m$ dengan pernyataan yang diperkuat: ada rantai berasio paling besar $\rho_m$ dengan $D_m$ bersifat S pada $G_m$. Taraf ber-$\tau_j=0$ dapat dibuang, jadi anggap $\tau_1>0$, dan tulis $\tau_0=0$. Ada $i$ dengan $\tau_{i-1}+\tau_m\le\rho_m\tau_i$. Bila tidak, $\tau_i<(\tau_{i-1}+\tau_m)/\rho_m$ untuk semua $i$, sehingga $\tau_m<\tau_m\sum_{k=1}^m\rho_m^{-k}=\tau_m$, suatu kontradiksi. Untuk $i$ tersebut, ambil rantai $X_1\subseteq\dots\subseteq X_{i-1}$ dari hipotesis induksi (kosong bila $i=1$) dan selimut minimum $C$ dari $G_m$. Tetapkan $D_j=X_j$ untuk $j<i$ dan $D_j=X_{i-1}\cup C$ untuk $j\ge i$. Rasio pada $j<i$ paling besar $\rho_{i-1}\le\rho_m$. Pada $j\ge i$, Lema 2 memberi $w(D_j)\le\tau_{i-1}+\tau_m\le\rho_m\tau_i\le\rho_m\tau_j$. Lema 2 juga memberi sifat S. ∎

### Teorema 2 (ketajaman)

Untuk setiap $m$, ada bintang berbobot dengan $\pi=\rho_m$. Graf bipartit lengkap tak berbobot mendekati $\rho_m$ sedekat yang diinginkan.

*Bukti.* Beri pusat bobot 1. Tetapkan $b_0=0$, $b_i=(b_{i-1}+1)/\rho_m$ untuk $i<m$, dan $b_m\geq\rho_m$. Daun berbobot $b_i-b_{i-1}$ disambungkan pada taraf $i$. Karena $b_i=\sum_{k\le i}\rho_m^{-k}$, berlaku $b_i<1$ untuk $i<m$, sehingga $\tau_i=b_i$ dan $\tau_m=1$. Bila pusat pertama kali dipakai pada taraf $i$, ongkosnya minimal $b_{i-1}+1$. Untuk $i<m$ rasionya $\rho_m$. Untuk $i=m$ rasionya $b_{m-1}+1=\rho_m$ karena $b_{m-1}=1-\rho_m^{-m}$ dan $\rho_m-1=1-\rho_m^{-m}$. Bila pusat tidak pernah dipakai, rasio taraf $m$ minimal $b_m\ge\rho_m$. Untuk versi tak berbobot, ganti pusat dan daun dengan salinan saling bebas berjumlah sebanding. Setiap selimut memuat semua salinan pusat atau semua daun yang sudah hadir. ∎

**Akibat.** Untuk banyak taraf yang tidak dibatasi, konstanta 2 dari cara pencocokan maksimal tidak dapat diperbaiki, walaupun seluruh urutan sisi diketahui. Untuk $m$ tertentu, nilainya selalu di bawah 2.

### Teorema 3 (algoritma)

Bila selimut minimum tiap $G_j$ dapat dihitung, rantai berasio $\rho_m$ diperoleh dengan paling banyak $m$ perhitungan itu ditambah $O(m^2)$ operasi pada nilai $\tau$. Jadi pada graf bipartit algoritmanya polinomial. Pada graf umum, pencocokan maksimal (atau dual serakah untuk versi berbobot) memberi rantai berasio 2 dalam waktu polinomial.

### Teorema 4 (kesukaran)

Menentukan apakah $\pi(G)\le4/3$ bersifat NP-sukar untuk $m=2$ pada gabungan saling lepas lintasan $P_3$ berbobot, walaupun $\tau_1$ dan $\tau_2$ mudah dihitung. Ini kesukaran lemah.

*Bukti.* Langkah pertama membuktikan bahwa masalah himpunan bagian berjumlah sepertiga total bersifat NP-sukar. Diberikan Partition dengan jumlah $2B$, $B\ge1$. Tambahkan bilangan $4B$ dan $9B$, sehingga totalnya $A=15B$ dan targetnya $5B$. Bilangan $9B$ melebihi target. Tanpa $4B$, jumlah terbesar hanya $2B$. Jadi $4B$ harus dipakai dan sisanya tepat $B$.

Langkah kedua: untuk setiap bilangan $a_i$, buat pusat berbobot $2a_i$, daun taraf 1 berbobot $a_i$, dan daun taraf 2 berbobot $5A$. Daun taraf 2 tidak mungkin dipakai pada rasio $4/3$ karena $5A>\frac83A$, sehingga semua pusat dipakai pada taraf 2. Bila pusat pada himpunan $E$ dipakai sejak taraf 1 dan $e=\sum_{i\in E}a_i$, maka $w(D_1)=A+e$ dan $w(D_2)=3A-e$, sedangkan $\tau_1=A$ dan $\tau_2=2A$. Syarat $A+e\le\frac43A$ dan $3A-e\le\frac83A$ setara dengan $e=A/3$. ∎

### Teorema 5 (dominasi, pembanding)

Untuk himpunan dominasi, potongan yang lebih jarang memerlukan himpunan lebih besar, dan solusi untuk graf jarang juga mendominasi graf yang lebih padat. Harga ketersarangan terburuknya untuk $m$ taraf sama dengan nilai $\beta_m$ dari permainan tawaran luring dengan $m$ nilai, dan $\beta_m\to4$.

*Bukti.* Batas atas: gabungkan himpunan minimum pada taraf terpilih. Batas bawah: ambil himpunan saling lepas $A_1,\dots,A_m$ dengan $|A_j|=b_j$ naik, jadikan $A=\bigcup A_j$ klik, dan buat $K$ salinan dari $U=A_1\times\dots\times A_m$ dengan $K$ sangat besar. Pada taraf $t$, titik $a\in A_j$ bertetangga dengan salinan $u$ tepat bila $j\ge t$ dan $u_j=a$. Himpunan berukuran kurang dari $K$ menyisakan satu salinan utuh yang tidak terpakai. Salinan itu hanya terdominasi bila suatu $A_j$ dengan $j\ge t$ termuat seluruhnya, sebab bila tidak, ada $u$ yang menghindari semua titik terpilih. Jadi $\gamma(G_t)=b_t$ dan setiap rantai menghasilkan strategi tawaran dengan ongkos tidak lebih besar. Limit 4 berasal dari Chrobak dkk. ∎

Teorema ini hampir langsung mengikuti argumen tawaran yang dikenal. Perannya hanya pembanding: selimut titik berhenti di 2, sedangkan dominasi mencapai 4.

## Uji Komputasi

Kode berada di `lab/code/L-003/`.

- `cari_harga_vc.c`: pendakian acak atas waktu sisi dan bobot, dengan nilai $\pi$ dihitung eksak lewat pemrograman dinamis himpunan bagian. Rentang: $k\le7$ titik, $m\le5$, 60 awal acak per pasangan, graf umum dan bipartit. Maksimum yang ditemukan: $1.618034$ ($m=2$), $1.839286$ ($m=3$), dan $1.92756$ ($m=4$). Pola inilah yang memunculkan dugaan konstanta $m$-bonacci sebelum buktinya ditemukan. Untuk $m=5$ pencarian berhenti di $1.92756$, di bawah $\rho_5\approx1.96595$, karena ruang carinya lebih besar. Ini bukan bukti batas.
- `verifikasi_batas_atas.py`: 55 ribu percobaan graf acak ($n\le7$, $m\le5$; percobaan tanpa sisi taraf 1 dilewati). Kesahan rantai, rasio, dan sifat S diperiksa pada semua himpunan bebas. Tidak ada pelanggaran.
- `uji_bintang_dan_reduksi.py`: graf bipartit lengkap untuk $m\le8$ mendekati $\rho_m$ dari bawah. Rumus reduksi Teorema 4 cocok pada 3000 instance.
- `permainan_tawaran.py`: $\beta_1,\dots,\beta_6\approx1,\ 1.618,\ 2,\ 2.247,\ 2.414,\ 2.532$. Nilai ini cocok dengan $1+2\cos(2\pi/(m+3))$, tetapi rumus itu gagal pada $m=7$: pencarian menemukan $2.627$, sedangkan rumus memberi $2.618$.
- `harga_pecahan.py`: versi pecahan pada graf bipartit.

## Dugaan dan Pertanyaan Terbuka

- **Q.1 (pecahan).** Pada bintang, nilai pecahan terburuk yang cocok dengan hitungan adalah $s_m=1/(1-(1-1/m)^m)$. Untuk $m=2$, turunan manual memberi $4/3$. Dugaan awal bahwa bintang selalu terburuk **gugur** secara numerik: pada $3+3$ titik dan $m=3$ ditemukan $1.42366>s_3=1.42105$. Nilai tepatnya terbuka. Batas atas sementara adalah $\rho_m$ pada graf bipartit.
- **Q.2 (hipergraf).** Untuk himpunan pemukul pada hipergraf seragam-$r$, harga paling besar $\min\{r,\beta_m\}$. Berapa nilai tepatnya bila $3\le r<m$?
- **Q.3 (tak berbobot).** Apakah Teorema 4 tetap berlaku pada graf bipartit tak berbobot, dan apakah kesukarannya kuat?
- **Q.4 (pewarnaan).** Pewarnaan tersarang meminta kelas warna graf padat memperhalus kelas warna graf jarang. Sketsa pada kisi $K_a\times K_b$ menunjukkan harga dua taraf dapat tumbuh seperti $\sqrt{\chi}$. Belum dibuktikan.

## Rencana

1. Penguji memeriksa Lema 1, Lema 2, Teorema 1, dan Teorema 4, lalu mencari pendahulu, terutama Lin dkk. (2010) dan rujukan lanjutannya.
2. Perluas ke bobot yang berbeda per taraf atau ke fungsi submodular, atau tunjukkan kegagalannya.
3. Tentukan harga hipergraf seragam-$r$ (Q.2). **Titik keputusan:** bila $r=3$ dan $m=4$ tidak memperlihatkan pola, batasi artikel pada graf.
4. Kerjakan versi pecahan (Q.1) dengan LP dan dualnya.
5. Susun algoritma eksak untuk treewidth terbatas dan $m$ tetap, beserta skema hampirannya.
6. Uji pada graf fuzzy nyata: bandingkan rantai terjamin, pencocokan maksimal, dan selimut per taraf.
7. Tulis naskah.

**Kontribusi minimum:** Teorema 1 dan 2 beserta algoritma bipartit. **Jalan mundur:** bila versi pecahan dan hipergraf buntu, artikel memuat rasio tepat, kesukaran, dan algoritma treewidth.

## Risiko

- Bukti Teorema 1 pendek. Penelaah dapat menganggapnya kurang untuk satu artikel, sehingga Q.1 atau Q.2 penting.
- Kaitan dengan graf fuzzy harus ditulis sebagai arti solusi pada semua potongan-$\alpha$, bukan sekadar penggantian istilah.
- Pendahulu mungkin memakai nama lain, misalnya *incremental*, *robust*, atau *ski rental* dengan horizon berhingga.

## Hal yang Gagal

- Dugaan bahwa bintang terburuk untuk versi pecahan gugur (Q.1).
- Reduksi pertama Teorema 4 hanya menambah satu bilangan $B$ pada Partition. Reduksi itu salah karena bilangan tambahan sendiri sudah memenuhi target. Versi di atas memakai dua bilangan tambahan.
- `ide-riset-s1` tidak dapat diakses, sehingga arah skripsi terkait belum diperiksa.
