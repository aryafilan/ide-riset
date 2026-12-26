# L-003: Harga Ketersarangan Selimut Titik pada Graf Fuzzy

- **Asal:** gagasan baru, dipicu oleh PB-024 (bilangan dominasi dan bilangan kromatik); bukan pengembangan graf flake
- **Bidang:** graf fuzzy, optimasi kombinatorial, algoritma hampiran
- **Tahap:** Tampil sebagai RS-0003 (semua hasil lolos telaah, termasuk Proposisi 10)
- **Sesi:** 2026-12-24 pukul 08.32 WIB (penyusun); 2026-12-24 pukul 11.32 WIB (penguji Teorema 1 sampai 5, penyusun Teorema 6 sampai 8); 2026-12-24 pukul 14.32 WIB (penguji Teorema 6 sampai 8); 2026-12-24 pukul 17.32 WIB (penyusun Teorema 9 dan argumen Lin dkk.); 2026-12-24 pukul 20.32 WIB (penguji Teorema 9 dan argumen Lin dkk.); 2026-12-24 pukul 23.32 WIB (penyusun Teorema 9' dan percobaan $f_4$); 2026-12-25 pukul 02.32 WIB (penguji Teorema 9', uji eksploratif Q.1a); 2026-12-25 pukul 17.32 WIB (kurasi, penyusun Proposisi 10); 2026-12-27 pukul 05.32 WIB (penguji Proposisi 10)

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

- [McAulay, The Incremental Constraint of k-Server (tesis, Waterloo, 2012)](https://core.ac.uk/download/144145742.pdf) (dibaca sebagian besar lewat ringkasan alat baca): **pendahulu penting**. Bagian 4.3 membahas selimut titik inkremental dengan urutan sisi diketahui dan ukuran yang sama, yaitu maksimum rasio atas semua langkah. Batas bawahnya $3/2$ (menurut tesis itu, batas sebelumnya $7/6$ dari Sharp) dan batas atasnya 2. Bobot titik, banyaknya taraf, dan nilai tepat tidak dibahas pada bagian yang terbaca.
- [Bernstein, Disser, Groß, General Bounds for Incremental Maximization (2017/2018)](https://arxiv.org/pdf/1705.10253) (dibaca lewat alat baca): menyebut bahwa kerangka Lin dkk. berlaku untuk setiap masalah minimisasi yang memiliki subrutin augmentasi, termasuk masalah selimut. Selimut titik tidak disebut.
- [The Power of Amortized Recourse for Online Graph Problems](https://arxiv.org/pdf/2206.01077): selimut titik daring dengan pembatalan keputusan. Urutan yang diketahui tanpa pembatalan tidak dibahas.

- [Arutyunova dan Röglin, The Price of Hierarchical Clustering (ESA 2022)](https://arxiv.org/pdf/2205.01417) (dibaca lewat alat baca): memuat pernyataan teorema umum Lin dkk. Sifat sarang-$(\gamma,\delta)$: untuk solusi $C$ dan $D$ ada $C'$ yang serasi dengan $C$ dan $\mathrm{cost}(C')\le\gamma\,\mathrm{cost}(C)+\delta\,\mathrm{cost}(D)$. Algoritmanya memakai ambang ongkos geometrik $(2\gamma)^{t-i}$ dan memberi jaminan $4\gamma\delta$. Selimut titik tidak disebut.

- [Lin, Nagarajan, Rajaraman, Williamson, A General Approach for Incremental Approximation and Hierarchical Clustering (SIAM J. Comput. 39(8), 2010)](https://doi.org/10.1137/070698257) (naskah lengkap dari pemilik; Bagian 1, 2, 3.4, dan 6 dibaca): lihat bagian "Pembacaan Lin dkk."

**Celah.** Pada tesis McAulay, rasio untuk graf umum hanya diketahui berada di antara $3/2$ dan 2. Teorema 1 dan 2 menutup selang itu: supremumnya tepat 2, dan untuk $m$ taraf tepat $\rho_m$. Pada artikel yang diperiksa, rasio tepat selimut titik bulat yang tersarang pada graf umum sebagai fungsi banyaknya taraf belum dibahas. Kajian selimut pada graf fuzzy yang dibuka juga tidak memberi jaminan mutu serentak pada semua potongan-$\alpha$.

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

### Versi pecahan dan acak

Bagian ini disusun pada sesi pukul 11.32 WIB. Tulis $f_m$ untuk supremum harga ketersarangan **pecahan** pada graf bipartit berbobot dengan $m$ taraf. Rantainya $x_1\le\dots\le x_m$, dan $x_j$ adalah selimut pecahan $G_j$.

**Pecahan sama dengan acak.** Ambil $\theta$ seragam pada $[0,1]$. Pilih titik kiri bila $x_j\ge\theta$ dan titik kanan bila $x_j\ge1-\theta$. Hasilnya selimut, tetap tersarang, dan nilai harapan bobotnya $w\cdot x_j$. Jadi $f_m$ juga merupakan harga terbaik bila rantai boleh dipilih acak dan yang diukur adalah $\mathbb E\,w(D_j)/\tau_j$.

**Dualitas.** Untuk satu graf bipartit, harga pecahannya sama dengan $\max_{c\ge0}\ \min_{\text{rantai}}\sum_j c_jw(D_j)\big/\sum_j c_j\tau_j$ menurut dualitas program linear. Minimum di dalamnya dicapai oleh rantai bulat menurut pembulatan di atas.

### Teorema 6 (reduksi ke graf tipe berhingga)

Untuk $c\ge0$ dan $S\subseteq[m]$, tulis $c(S)=\sum_{j\in S}c_j$. Misalkan $\Phi_m(c)$ nilai terkecil $F$ yang memiliki $x_j(S)\ge0$, naik terhadap $j$, sehingga

- $\sum_j c_jx_j(S)\le F\,c(S)$ untuk setiap $S\subseteq[m]$;
- $x_t(S)+x_t(T)\ge1$ bila $S\cup T\supseteq\{t,\dots,m\}$.

Maka $f_m=\sup_c\Phi_m(c)$. Jadi $f_m$ ditentukan oleh program linear dengan $2^m$ tipe titik, berapa pun besar grafnya.

*Bukti.* Batas atas: pilih selimut minimum $C_j$ untuk setiap $G_j$, lalu beri titik $v$ tipe $S(v)=\{j:v\in C_j\}$. Sisi $uv$ yang hadir pada taraf $t$ diselimuti oleh $C_t,\dots,C_m$, sehingga $S(u)\cup S(v)\supseteq\{t,\dots,m\}$. Jadi $x_j(S(v))$ adalah rantai pecahan yang sah. Ongkosnya $\sum_vw_v\sum_jc_jx_j(S(v))\le F\sum_vw_vc(S(v))=F\sum_jc_j\tau_j$.

Batas bawah: dual program linear memberi bobot $w_S\ge0$ dengan $\sum_Sw_Sc(S)=1$, sedangkan $\sum_Sw_S\sum_jc_jx_j(S)\ge\Phi_m(c)$ untuk setiap $x$ yang memenuhi syarat kedua. Buat graf bipartit dengan satu salinan semua tipe pada tiap sisi bipartisi. Sambungkan $S$ dan $T$ pada taraf $t$ terkecil dengan $S\cup T\supseteq\{t,\dots,m\}$. Himpunan $\{S:j\in S\}$ pada kedua sisi menyelimuti $G_j$, sehingga $\sum_jc_j\tau_j\le2$. Rata-rata kedua salinan dari suatu rantai pecahan memenuhi syarat kedua, sehingga ongkosnya minimal $2\Phi_m(c)$. ∎

**Akibat.** $f_2=4/3$. Batas bawahnya dari bintang. Untuk batas atas, normalkan $\tau_2=c_1+c_2=1$ dan tulis $a=\tau_1$, $q=c_2$. Memakai $C_2$ sejak awal berongkos 1. Memakai $C_1$ lalu $C_1\cup C_2$ berongkos paling besar $a+q$. Pembandingnya $a+q-aq$. Bila $a+q\ge1$, pembanding itu $1-(1-a)(1-q)\ge3/4$. Bila $a+q=s<1$, rasionya paling besar $1/(1-s/4)<4/3$. ∎

### Teorema 7 (aturan mayoritas)

Untuk setiap graf berbobot, tidak harus bipartit, dan setiap $c>0$, ada rantai dengan $\sum_jc_jw(D_j)\le2\sum_jc_j\tau_j$. Aturannya eksplisit: $v\in D_j$ bila ada $i\le j$ sehingga $v$ berada pada $C_i,\dots,C_m$ dengan bobot $c$ minimal setengah dari $c_i+\dots+c_m$.

*Bukti.* Rantainya tersarang menurut definisi. Sisi $uv$ pada $G_i$ diselimuti oleh setiap $C_k$ dengan $k\ge i$, sehingga salah satu ujungnya mendapat minimal setengah bobot dan masuk $D_i$. Untuk titik $v$ yang pertama kali masuk pada taraf $i$, ongkosnya $w_v(c_i+\dots+c_m)\le2w_vc(S(v)\cap\{i,\dots,m\})\le2w_vc(S(v))$. Jumlahkan atas $v$. ∎

**Akibat.**

- Menurut dualitas, untuk setiap graf ada rantai **acak** dengan $\mathbb E\,w(D_j)\le2\tau_j$ pada semua taraf.
- Bila $C_j$ diganti solusi program linear $z^{(j)}$ dan keanggotaan diganti rata-ratanya, aturan yang sama berjalan dalam waktu polinomial pada graf umum. Faktor 2 itu berlaku terhadap optimum pecahan.
- Pada hipergraf dengan sisi berukuran paling besar $r$, ambang $1/r$ memberi faktor $r$.

Faktor 2 pada graf umum sudah dapat dicapai serentak lewat pencocokan maksimal. Nilai Teorema 7 terletak pada aturannya yang sederhana, bukan pada konstantanya.

### Teorema 8 (batas bawah pecahan, berbantuan komputer)

$f_9\ge1.5838$ dan $f_{10}\ge1.5988$. Keduanya melebihi $e/(e-1)\approx1.58198$. Untuk $f_9$ cukup dipakai bobot taraf seragam $c_j=1$.

*Revisi 14.32 WIB.* Versi sebelumnya menulis $f_{10}\ge1.6002$ dan $f_9\ge1.5913$. Vektor $c$ untuk angka itu tidak disimpan, sehingga angkanya tidak dapat diulang dan tidak dipakai lagi. Angka baru di atas berasal dari sertifikat yang tersimpan dan diperiksa ulang oleh pemeriksa terpisah.

*Bukti.* `sertifikat_pecahan.py` menghasilkan bobot tipe $w$, bobot taraf $c$, dan dual $y\ge0$ pada sisi graf tipe, semuanya bilangan rasional. Skrip itu memeriksa dengan aritmetika eksak bahwa $\sum_{e\ni v,\,t(e)\ge i}y_e\le w_v(c_i+\dots+c_m)$ untuk semua $v$ dan $i$. Dualitas lemah lalu memberi $\sum_jc_jw\cdot x_j\ge\sum_ey_e$ untuk setiap rantai pecahan. ∎

Sertifikat tersimpan di `lab/code/L-003/`: `sert_m9_seragam.json` ($1.58382$), `sert_m10_seragam.json` ($1.59502$), dan `sert_m10_terbaik.json` ($1.59881$, dari $c$ yang tercantum pada Uji Komputasi). Berkas `periksa_sertifikat.py` memeriksanya dengan aritmetika pecahan tanpa memakai LP. Ia menghitung ulang taraf setiap sisi dari tipe kedua ujungnya, memeriksa $y\ge0$ dan syarat dual, lalu menghitung rasionya.

Artinya nilai $3/2$ yang tepat untuk pohon tak berbobot tidak berlaku pada graf bipartit umum. Bintang berbobot saja sudah melampauinya karena nilainya menuju $e/(e-1)$. Graf tipe melampaui bintang juga.

| $m$ | $f_m$ (LP; batas bawah numerik) | sertifikat eksak (angka $m\le8$ dari sesi 11.32 WIB, belum tersimpan) | bintang $s_m$ | $\rho_m$ |
| --- | --- | --- | --- | --- |
| 2 | 1.33333 (tepat) | 1.33333 | 1.33333 | 1.61803 |
| 3 | 1.42369 (terbukti: $f_3=\alpha_3\approx1.4236875638$; Teorema 9', lolos telaah) | 1.42368756 | 1.42105 | 1.83929 |
| 4 | 1.4766465213 (maksimum lokal tegas rumus basis; global belum terbukti) | 1.47664 | 1.46286 | 1.92756 |
| 5 | 1.51354 | 1.51353 | 1.48739 | 1.96595 |
| 6 | 1.53986 | 1.53985 | 1.50353 | 1.98358 |
| 7 | 1.55933 | 1.55931 | 1.51496 | 1.99196 |
| 8 | 1.57780 | 1.57703 | 1.52348 | 1.99603 |
| 9 | 1.59191 | 1.58382 (c seragam) | 1.53008 | 1.99803 |
| 10 | 1.60321 | 1.59881 | 1.53534 | 1.99902 |
| 12 | 1.62119 | belum | 1.54320 | 1.99976 |

Untuk $c$ tetap, LP memberi nilai tepat. Maksimum atas $c$ dicari dengan pendakian bergradien dari beberapa titik awal dan fungsinya mempunyai maksimum lokal, sehingga angka untuk $m\ge3$ adalah batas bawah numerik dan bukan nilai yang terbukti optimal.

## Hasil Telaah Penguji (2026-12-24, 11.32 WIB)

- **Lema 1, Lema 2, Teorema 1:** benar. Tiap langkah diperiksa ulang, termasuk kesalinglepasan $N_G(A_1)$ dan $N_G(A_2)\setminus C$, serta kasus $i=1$.
- **Teorema 2:** benar. Identitas $\rho_m-1=1-\rho_m^{-m}$ mengikuti $\sum_{k\le m}\rho_m^{-k}=1$. Versi tak berbobot juga berlaku bila sisi datang satu per satu, sebab langkah tambahan hanya menambah syarat.
- **Teorema 3, 4, 5:** benar. Dua syarat pada Teorema 4 memang bertemu tepat pada $e=A/3$.
- **Kebaruan:** ditemukan tesis McAulay (2012) yang belum tercatat. Tesis itu tidak menggugurkan gagasan, melainkan memperkuatnya, karena selang $[3/2,2]$ di sana kini tertutup. Rujukan ini wajib dicantumkan.
- **Kelemahan yang tersisa:** Lin dkk. (2010) belum terbaca karena halamannya menolak akses. Bukti Teorema 1 pendek, sehingga bobot artikel bergantung pada versi pecahan.

## Hasil Telaah Penguji (2026-12-24, 14.32 WIB)

Sesi ini tidak menyusun Teorema 6 sampai 8.

- **Teorema 6:** benar. Bentuk dual untuk satu graf diperiksa: $\min_x\max_j w\cdot x_j/\tau_j\le F$ tepat bila $\min_x\sum_jc_jw\cdot x_j\le F\sum_jc_j\tau_j$ untuk setiap $c\ge0$, menurut teorema minimaks pada politop rantai. Pada batas atas, syarat pasangan program tipe juga berlaku bila $S=T$, sehingga program itu lebih ketat daripada yang dibutuhkan graf. Arah ketaksamaannya tetap benar. Pada batas bawah, kedua sisi $(S_{\rm kiri},T_{\rm kanan})$ dan $(T_{\rm kiri},S_{\rm kanan})$ hadir pada taraf yang sama, sehingga rata-rata kedua salinan memenuhi syarat pasangan. **Perlu satu kalimat tambahan:** taraf dengan $\tau_j=0$ selalu berupa awalan. Pada taraf itu rantai dapat diganti dengan himpunan semua titik berbobot nol, lalu digabung dengan rantai semula pada taraf berikutnya, tanpa menambah ongkos. Dengan begitu rata-rata berbobot tetap menjadi batas bawah maksimum rasio.
- **Akibat $f_2=4/3$:** benar. Pada kasus $a+q\ge1$, $(1-a)(1-q)\le\bigl((2-a-q)/2\bigr)^2\le1/4$. Pada kasus $s<1$, $aq\le s^2/4$.
- **Teorema 7:** benar, termasuk bila sebagian $c_j$ nol. Versi LP dan versi hipergraf juga benar. **Catatan:** akibat pertama (rantai acak dengan faktor 2) lebih lemah daripada hasil yang sudah dikenal. Pencocokan maksimal yang diperluas secara serakah atau dual serakah berbobot sudah memberi rantai **pasti** dengan faktor 2. Akibat itu sebaiknya tidak ditonjolkan.
- **Teorema 8:** logika dualitas lemahnya benar. Untuk rantai monoton tulis $x_t=\sum_{i\le t}\delta_i$ dengan $\delta_i\ge0$. Syarat $\sum_{e\ni v,\,t(e)\ge i}y_e\le w_vC_i$ untuk semua $i$ tepat menjamin $\sum_{e\ni v}y_ex_{t(e)}(v)\le w_v\sum_jc_jx_j(v)$. Kode menghitung taraf sisi sebagai indeks terkecil $t$ dengan $\{t,\dots,m-1\}\subseteq S\cup T$, sesuai definisi. **Kelemahan:** angka lama tidak dapat diulang (lihat revisi di atas). Kini angka itu diganti oleh sertifikat tersimpan dengan pemeriksa terpisah.
- **Kebaruan, pencarian ulang:** Baligács (2026) menyatakan versi bulat pada hutan tak berbobot masih terbuka dan menduga nilainya $3/2$. Ini tidak bertentangan dengan Teorema 2, karena bintang pada Teorema 2 berbobot dan versi tak berbobotnya memakai graf bipartit lengkap, bukan pohon. Bernstein dkk. (2017/2018) menyebut bahwa kerangka Lin dkk. (2010) berlaku untuk setiap masalah minimisasi yang memiliki subrutin augmentasi dan memberi batas baru untuk **masalah selimut**. Lema 2 adalah lema augmentasi semacam itu. **Risiko utama:** Teorema 1 mungkin langsung mengikuti kerangka Lin dkk. bila kerangka itu berlaku untuk urutan sisi yang diketahui dan memberi konstanta yang bergantung pada banyak taraf. Halaman jurnal, halaman Bohrium, dan katalog MaRDI tidak memuat isi artikelnya. Gagasan **ditahan pada tahap Penguji** sampai artikel itu terbaca.

## Sesi 2026-12-24 pukul 17.32 WIB (penyusun)

Sesi ini tidak menelaah ulang Teorema 1 sampai 8. Isinya dua hal baru yang perlu ditelaah sesi lain.

### A. Apakah Teorema 1 mengikuti kerangka Lin dkk. (2010)?

Naskah Lin dkk. tetap tidak terbaca (SIAM dan ACM DL menolak akses, dblp memasang tembok verifikasi). Pernyataan teorema umumnya terbaca pada Arutyunova dan Röglin (2022): sifat sarang-$(\gamma,\delta)$ dengan $\mathrm{cost}(C')\le\gamma\,\mathrm{cost}(C)+\delta\,\mathrm{cost}(D)$, ambang geometrik, dan jaminan $4\gamma\delta$.

**Argumen bahwa Teorema 1 tidak mengikutinya.**

1. Selimut titik memenuhi sifat sarang-$(1,1)$: gabungan solusi lama dengan selimut minimum taraf baru. Kerangka itu lalu memberi $4$, lebih lemah daripada $2$ dari pencocokan maksimal.
2. Bila banyak taraf dan semua $\tau_j$ diketahui, argumen yang hanya memakai sifat sarang-$(1,1)$ paling baik setara dengan permainan tawaran luring, yaitu $\beta_m\to4$. Ini tidak dapat diperbaiki secara umum: himpunan dominasi juga bersifat sarang-$(1,1)$, dan Teorema 5 menunjukkan harganya tepat $\beta_m$. Jadi tidak ada penalaran yang hanya bertumpu pada sifat sarang dapat menghasilkan $\rho_m<2$.
3. Teorema 1 memakai sifat yang lebih kuat. Lema 2 membatasi $w(X\cup C)$ oleh $\tau(H)+\tau(G)$, bukan oleh $w(X)+\tau(G)$. Ongkos solusi lama tidak menumpuk karena sifat S diwariskan. Inilah sebabnya konstanta turun dari $\beta_m$ ke $\rho_m$, misalnya $\beta_3=2$ lawan $\rho_3\approx1.839$.

**Batas klaim.** Argumen ini hanya mengenai teorema umum yang terbaca lewat sumber kedua. Naskah asli mungkin memuat catatan khusus tentang selimut titik. Abstrak seminar yang terbaca sebelumnya hanya menyebut $k$-vertex cover sebagai kemungkinan perluasan. Pemilik perlu memutuskan apakah sumber kedua ini cukup, atau naskah asli tetap wajib.

### B. Teorema 9 (nilai $f_3$)

Misalkan $\alpha_3\approx1.4236875638$ akar real terbesar dari
$$128185f^3-254309f^2+90732f+16384=0.$$
**Yang terbukti:** $1.4236875610\le f_3\le1.424$ (dirapatkan menjadi $1.4238$ pada sesi 20.32 WIB). **Yang teruji secara komputasi:** $f_3=\alpha_3$.

*Batas bawah (terbukti).* Sertifikat rasional `sert_m3_optimum.json` dibuat dengan `PRESISI=10^{12}` dan diperiksa oleh `periksa_sertifikat.py`. Dukungannya hanya lima tipe, yaitu $\emptyset,\{2\},\{1,2\},\{3\},\{1,3\}$ (taraf diberi indeks $1,2,3$), dengan bobot taraf $c\approx(0.2228,0.3776,0.3996)$.

*Bentuk tertutup (teruji secara komputasi).* Di sekitar optimum, basis LP Teorema 6 tetap. Dengan menyelesaikan persamaan basis itu secara simbolik diperoleh
$$\Phi_3(c)=\frac{(c_1+c_2+c_3)^2\,(2c_1c_2+c_1c_3+c_2^2+c_2c_3)}{2c_1^3c_2+c_1^3c_3+4c_1^2c_2^2+5c_1^2c_2c_3+c_1^2c_3^2+3c_1c_2^3+5c_1c_2^2c_3+4c_1c_2c_3^2+c_1c_3^3+c_2^4+2c_2^3c_3+2c_2^2c_3^2+c_2c_3^3}.$$
Rumus ini cocok dengan LP sampai $16$ angka pada titik optimum. Titik kritisnya memenuhi $t=c_2/c_1$ dengan $8t^3+5t^2-22t-16=0$ dan $c_3/c_1=(40+9t-8t^2)/18$. Kedua gradien nol diperiksa secara eksak dalam $\mathbb{Q}(t)$, dan resultan memberi polinomial kubik di atas untuk nilai fungsinya. Uji beda hingga menunjukkan maksimum yang mulus, bukan titik patah. Yang belum terbukti adalah bahwa basis itu tetap optimal pada seluruh lingkungan dan bahwa maksimum ini global; 30 titik awal Nelder–Mead semuanya sampai pada nilai yang sama.

*Batas atas (terbukti, berbantuan komputer).* Dua lema menangani tepi simpleks bobot taraf, tempat satu rantai tidak cukup.

**Lema D (taraf ringan).** Untuk $m$ sembarang, bila $c_k\le\varepsilon c_j$ untuk semua $j\ne k$, maka $\Phi_m(c)\le\Phi_{m-1}(c^{(-k)})+\varepsilon$, dengan $c^{(-k)}$ adalah $c$ tanpa taraf $k$.

*Bukti.* Ambil rantai optimum $x'$ untuk $m-1$ taraf pada tipe $S'=S\setminus\{k\}$, dipotong di 1 (pemotongan mempertahankan semua syarat). Tetapkan $x_j(S)=x'_j(S')$ untuk $j\ne k$. Untuk $k<m$ tetapkan $x_k=x'_{k+1}$; untuk $k=m$ tetapkan $x_m(S)=\max\{x'_{m-1}(S'),[m\in S]\}$. Rantainya monoton. Syarat pasangan pada taraf $t$ berlaku karena $S\cup T\supseteq\{t,\dots,m\}$ mengakibatkan $S'\cup T'\supseteq\{t,\dots,m\}\setminus\{k\}$, dan untuk $t=m=k$ salah satu tipe memuat $m$. Suku tambahan $c_kx_k(S)$ paling besar $c_k$, dan hanya positif bila $S'\ne\emptyset$ atau $k\in S$. Bila $S'\neq\emptyset$, suku itu paling besar $\varepsilon\,c^{(-k)}(S')$. Bila $S'=\emptyset$ dan $k\in S$, ia paling besar $c_k=c(S)$. Karena $\Phi_{m-1}\ge1$, ketaksamaannya berlaku. ∎

**Lema T (taraf dominan), $m=3$.** Bila $c_k\ge\delta\,(c_1+c_2+c_3)$, maka $\Phi_3(c)\le\max\{4/3,\,1/\delta\}$.

*Bukti.* Untuk $k=1$: $x_1(S)=[1\in S]$, dan untuk $j=2,3$, $x_j(S)=1$ bila $1\in S$ dan $x_j(S)=x'_j(S)$ bila tidak, dengan $x'$ rantai optimum dua taraf pada taraf $2,3$; nilainya paling besar $f_2=4/3$. Untuk $k=2$: $x_1=x_2=[2\in S]$ dan $x_3=[2\in S\text{ atau }3\in S]$. Untuk $k=3$: $x_j=[3\in S]$ untuk semua $j$. Pada setiap kasus, tipe yang memuat $k$ berongkos paling besar $c_1+c_2+c_3\le c(S)/\delta$, dan tipe lain berongkos nol atau sudah terbatasi. ∎

Dengan $\varepsilon=9/100$ dan $\delta=71/100$, kedua lema memberi paling besar $1.4234<\alpha_3$. Sisa simpleks dibagi segitiga secara adaptif oleh `batas_atas_f3.py`. Untuk setiap segitiga, satu LP mencari rantai yang meminimumkan rasio serentak pada ketiga titik sudutnya. Rantai itu dibulatkan ke atas ke kelipatan $2^{-34}$ dan kelayakannya diperiksa ulang dengan pecahan eksak. Syarat $\sum_jc_jx_j(S)\le U\,c(S)$ linear dalam $c$, sehingga pemeriksaan pada titik sudut berlaku untuk seluruh segitiga. Segitiga yang diterima, termasuk yang lewat lema, menutup seluruh simpleks tertutup beserta tepinya.

Hasil: dengan $U=1.425$ cukup $12\,607$ segitiga, dan dengan $U=1.424$ cukup $41\,575$ segitiga (39 di antaranya lewat lema). Keluarannya tersimpan pada `hasil_batas_atas_f3_1425.txt` dan `hasil_batas_atas_f3_1424.txt`. Jadi $f_3\le1.424$ terbukti, dengan catatan bahwa kode pembagi segitiga belum ditelaah. Selisih dengan batas bawah sekitar $3\times10^{-4}$. Untuk $U=1.4237$ banyaknya segitiga tumbuh kira-kira berbanding terbalik dengan selisih, sehingga perlu sekitar satu jam komputasi.

**Arti hasil.** Nilai $f_3$ kini diketahui sampai sekitar lima angka, dan bentuk aljabarnya teruji. Bersama $f_2=4/3$, ini memberi dua nilai tepat pertama barisan $f_m$. Lema D dan Lema T juga berlaku sebagai alat umum untuk memeriksa $f_m$ secara terbukti pada $m$ kecil.

**Langkah berikutnya untuk sesi lain:**

- Telaah argumen A dan Teorema 9, termasuk kedua lema.
- Coba buktikan bahwa basis tersebut optimal pada lingkungan titik kritis. Bila berhasil, batas atas dapat dirapatkan sampai tepat $\alpha_3$ dengan menggabungkan analisis lokal dan pembagian segitiga di luar lingkungan itu.
- Ulangi untuk $m=4$ guna melihat apakah $f_4$ juga aljabar berderajat kecil. Polanya mungkin menunjukkan rumus umum.

## Hasil Telaah Penguji (2026-12-24, 20.32 WIB)

Sesi ini tidak menyusun Teorema 9 maupun argumen A.

**Argumen A (kerangka Lin dkk.).** Lolos, dengan dua koreksi.

1. Untuk $m=2$ berlaku $\beta_2=\varphi=\rho_2$. Jadi kasus dua taraf dari Teorema 1 **memang** mengikuti argumen yang hanya memakai sifat sarang-$(1,1)$ dan nilai $\tau_j$: pilih $C_2$ sejak awal atau $C_1$ lalu $C_1\cup C_2$. Kebaruan Teorema 1 dimulai pada $m\ge3$, misalnya $\rho_3\approx1.839<\beta_3=2$. Naskah harus menyatakannya demikian.
2. Butir 2 adalah pernyataan tentang **jenis argumen**, bukan teorema. Isinya benar: himpunan dominasi memenuhi hipotesis abstrak yang sama (gabungan solusi lama dengan solusi minimum taraf baru tetap sah, dengan ongkos paling besar jumlah keduanya), dan Teorema 5 menunjukkan harganya tepat $\beta_m$. Jadi setiap jaminan yang diturunkan hanya dari hipotesis itu paling baik $\beta_m$. Ini cukup untuk menunjukkan bahwa Teorema 1 tidak mengikuti teorema umum Lin dkk., tetapi belum menutup kemungkinan bahwa naskah asli memuat catatan khusus tentang selimut titik.

Bukti tambahan dari pencarian ulang: Baligács (2026) mengutip Lin dkk. (2010), tetapi hanya untuk $k$-median dan $k$-MST, dan menulis bahwa selimut titik pecahan tampaknya belum pernah dikaji dari sudut inkremental. Artikel itu juga menyebut hasil pencocokan inkremental Hassin–Rubinstein ($\sqrt2$) dan Matuschke–Skutella–Soto ($\ln4$, acak) serta menyatakan keduanya tampaknya tidak dapat dipindahkan ke selimut titik. Ini sejalan dengan celah L-003, walaupun bukan bukti bahwa Lin dkk. tidak membahas selimut titik.

**Lema D.** Benar. Diperiksa: kemonotonan pada kasus $k<m$ ($x_{k-1}=x'_{k-1}\le x'_{k+1}=x_k$) dan $k=m$; syarat pasangan pada $t\ne k$, $t=k<m$, dan $t=k=m$; serta kasus $S'=\emptyset$. Pada kasus terakhir, bila $c_k>0$ maka semua $c_j>0$, sehingga syarat ongkos memaksa $x'_j(\emptyset)=0$ dan suku tambahan hanya muncul untuk $k=m\in S$, dengan ongkos $c_k=c(S)$. Bila $c_k=0$, suku tambahan nol. Lema juga berlaku bila sebagian $c_j$ nol (misalnya di titik sudut simpleks), karena $\sup_c\Phi_2(c)=f_2=4/3$ mencakup $c$ dengan koordinat nol.

**Lema T.** Benar pada ketiga kasus. Pada $k=1$, tipe tanpa taraf 1 memakai rantai dua taraf, sehingga ongkosnya paling besar $\tfrac43c(S)$; tipe yang memuat taraf 1 berongkos $c_1+c_2+c_3\le c_1/\delta$. Pada $k=2$, tipe yang memuat taraf 3 tetapi tidak taraf 2 berongkos $c_3\le c(S)$.

**Kode `batas_atas_f3.py`.** Lolos telaah.

- LP ringkas (`tipe_pecahan_ringkas.bangun`) memuat $p_t(A)$ yang monoton dengan $p_t(A)+p_t(A^c)\ge1$ dan $x_t(S)\ge p_t(S\cap\{t,\dots\})$. Kelayakan pada bentuk ini mengakibatkan syarat pasangan Teorema 6: bila $S\cup T\supseteq\{t,\dots,m\}$, maka $T\cap\{t,\dots\}\supseteq A^c$ untuk $A=S\cap\{t,\dots\}$, sehingga $x_t(S)+x_t(T)\ge p_t(A)+p_t(A^c)\ge1$. Untuk batas atas, arah ini saja yang diperlukan.
- `layak` memeriksa semua baris kendala dengan pecahan eksak, dan `lolos` memeriksa syarat ongkos pada ketiga titik sudut dengan pecahan eksak. Kelinearan dalam $c$ membuat pemeriksaan titik sudut berlaku untuk seluruh segitiga.
- Syarat lema pada `tertangani` berbentuk linear dengan $k$ yang sama di ketiga titik sudut, sehingga berlaku di seluruh segitiga. Pemeriksaan `assert` cocok dengan nilai $4/3+9/100$ dan $1/\delta$.
- Pembagian titik tengah menjadi empat segitiga menutup simpleks.

**Pengulangan.** Sertifikat batas bawah diperiksa ulang: $1.4236875610003$. Batas $U=1.425$ diulang dan memberi tepat $12\,607$ segitiga (39 lewat lema, 4 pembulatan tak layak) dalam 81 detik. Batas $U=1.424$ juga diulang dan memberi tepat $41\,575$ segitiga (39 lewat lema, 4 pembulatan tak layak). Sampel acak 4000 titik $c$ memberi maksimum LP $1.42366$ di dekat $c\approx(0.222,0.375,0.403)$, sejalan dengan $\alpha_3$.

**Bentuk tertutup.** Rumus rasional $\Phi_3$ cocok dengan LP (selisih di bawah $10^{-9}$) pada semua 200 titik acak di sekitar optimum dengan simpangan $0.01$ dan $0.03$, pada $96\%$ titik dengan simpangan $0.06$, dan hanya pada $49\%$ titik dengan simpangan $0.2$. Jadi basis itu tetap optimal pada lingkungan berjari-jari sekitar $0.03$ (teruji, belum terbukti).

**Jalan menuju $f_3=\alpha_3$ terbukti.** Untuk batas atas hanya diperlukan kelayakan primal, bukan keoptimalan basis. Bila penyelesaian basis $x(c)$ (fungsi rasional dalam $c$, dihasilkan `basis_simbolik_f3.py`) terbukti layak pada suatu kotak $R$ di sekitar titik kritis, maka $\Phi_3(c)\le\Phi^{\rm rumus}_3(c)\le\alpha_3$ pada $R$, asalkan titik kritis itu maksimum tunggal rumus pada $R$. Di luar $R$ cukup pembagian segitiga dengan $U=\alpha_3$ karena di sana $\Phi_3$ menjauh dari $\alpha_3$. Kedua pemeriksaan pada $R$ berupa ketaksamaan polinomial pada kotak, yang dapat dibuktikan dengan aritmetika selang eksak.

*Uji awal jalan itu (`kotak_basis_f3.py`).* Dengan normalisasi $c=(1,c_1,c_2)$ dan titik kritis $(c_1^*,c_2^*)\approx(1.6945,1.7934)$, penyelesaian basis $x(c)$ tetap layak primal pada semua $11\times11$ titik kisi kotak $c_1\in c_1^*[0.8,1.2]$, $c_2\in c_2^*[0.8,1.2]$, tetapi tidak pada kotak $\pm30\%$. Jadi kotak $R$ yang cukup besar tampaknya tersedia (teruji pada kisi, belum terbukti). Sisa pekerjaannya dua ketaksamaan polinomial pada $R$: kelayakan setiap kendala tak aktif, dan $\alpha_3\cdot\mathrm{penyebut}-\mathrm{pembilang}\ge0$. Ketaksamaan kedua bernilai nol di titik kritis, sehingga aritmetika selang biasa tidak cukup di dekatnya; perlu uraian kuadrat di sekitar titik kritis atau sertifikat jumlah kuadrat.

**Batas atas yang dirapatkan.** Dengan $U=1.4238$ pembagian segitiga selesai dengan $118\,615$ segitiga (39 lewat lema, 4 pembulatan tak layak) dalam sekitar 35 menit. Keluarannya `hasil_batas_atas_f3_14238.txt`. Jadi kini $1.4236875610\le f_3\le1.4238$, dengan selisih sekitar $1.1\times10^{-4}$.

**Putusan.** Teorema 9 lolos dalam bentuk yang dirapatkan: $1.4236875610\le f_3\le1.4238$ terbukti (batas atas berbantuan komputer), dan $f_3=\alpha_3$ teruji secara komputasi. Argumen A lolos dengan koreksi untuk $m=2$. Secara matematis tidak ada lagi keberatan penguji yang terbuka. Satu-satunya penahan adalah syarat dari sesi 14.32 WIB bahwa naskah Lin dkk. dibaca, yang kini menjadi keputusan pemilik.

## Sesi 2026-12-24 pukul 23.32 WIB (penyusun)

Sesi ini tidak menelaah ulang hasil lama. Isinya dua hal baru yang perlu ditelaah sesi lain.

### Teorema 9' ($f_3=\alpha_3$, berbantuan komputer)

$f_3=\alpha_3$, dengan $\alpha_3\approx1.4236875637822677$ akar real terbesar dari $128185f^3-254309f^2+90732f+16384$. Polinomial itu tak tereduksi atas $\mathbb Q$, dan akar lainnya $-0.1301$ dan $0.6903$.

Normalkan $c=(1,c_1,c_2)$ dan tulis
$$\Phi^{\rm r}(c)=\frac{(1+c_1+c_2)^2(c_1^2+c_1c_2+2c_1+c_2)}{c_1^4+2c_1^3c_2+3c_1^3+2c_1^2c_2^2+5c_1^2c_2+4c_1^2+c_1c_2^3+4c_1c_2^2+5c_1c_2+2c_1+c_2^3+c_2^2+c_2},$$
yaitu rumus Teorema 9 dalam normalisasi ini. Kotak $R$: $c_1\in[1.4,2]$, $c_2\in[1.5,2.1]$.

*Batas bawah (`bukti_dual_f3.py`).* Titik kritisnya $c^*=(1,t,(40+9t-8t^2)/18)$ dengan $t\approx1.69448$ akar positif $8t^3+5t^2-22t-16$ (tak tereduksi). Dual LP Teorema 6 di $c^*$ diselesaikan secara eksak dalam $\mathbb Q(t)$. Kelayakan dual diperiksa dengan tanda eksak setiap unsur $\mathbb Q(t)$ lewat selang rasional selebar $10^{-30}$ untuk $t$. Nilai dualnya $-\tfrac{27964}{128185}t^2+\tfrac{129397}{256370}t+\tfrac{153157}{128185}$, dan unsur ini tepat memenuhi kubik di atas. Jadi $f_3\ge\Phi_3(c^*)\ge\alpha_3$. Bobot tipe pada dukungan: $\emptyset\approx0.3172$, $\{2\}\approx0.1306$, $\{1,2\}\approx0.0599$, $\{3\}\approx0.2688$, $\{1,3\}\approx0.0485$. Ini menggantikan sertifikat desimal $1.4236875610$.

*Batas atas pada $R$ (`bukti_kotak_f3.py`).* Dua langkah.

- **(K) Kelayakan basis.** Penyelesaian basis $x(c)$ dari `basis_simbolik_f3.py` adalah fungsi rasional dalam $(c_1,c_2)$. Ada 111 syarat: $x\ge0$, baris LP ringkas, dan syarat ongkos $\sum_jc_jx_j(S)\le\Phi^{\rm r}(c)\,c(S)$. Sebanyak 47 syarat identik nol. Sisanya 64 berupa pecahan polinomial yang penyebutnya dibuktikan positif tegas dan pembilangnya taknegatif pada $R$ lewat koefisien Bernstein rasional eksak (dengan pembagian kotak bila perlu). Jadi $\Phi_3(c)\le\Phi^{\rm r}(c)$ pada $R$.
- **(H) Maksimum.** Tulis $g_f=f\cdot\mathrm{penyebut}-\mathrm{pembilang}$. Untuk semua $f\in[1.4236875637,1.4236875639]$ dan $c\in R$, koefisien Bernstein memberi $\partial_{11}g_f>0$ dan $\det\nabla^2g_f>0$, sehingga $g_f$ konveks tegas. Pada $f=\alpha_3$, $g$ dan gradiennya nol di $c^*$ (diperiksa secara eksak dalam $\mathbb Q(t)$), dan $c^*\in R$. Jadi $g\ge0$ pada $R$, yaitu $\Phi^{\rm r}\le\alpha_3$. Selang $[1.4236875637,1.4236875639]$ memuat tepat satu akar kubik, dan tidak ada akar yang lebih besar (barisan Sturm).

*Batas atas di luar $R$ (`batas_atas_luar_kotak_f3.py`).* Pembagian segitiga yang sama dengan `batas_atas_f3.py`, dengan $U=1.4236875<\alpha_3$. Segitiga yang ketiga titik sudutnya berada dalam $R$ (syarat linear dalam koordinat simpleks, sehingga seluruh segitiga ada dalam $R$) diterima lewat langkah di atas. Hasilnya $13\,165$ segitiga: 396 lewat $R$, 39 lewat Lema D dan T, dan 4 pembulatan tak layak yang kemudian dibagi lagi. Waktu jalan sekitar satu menit. Keluarannya `hasil_luar_kotak_f3.txt`.

Bersama-sama: $\Phi_3\le\alpha_3$ pada seluruh simpleks, jadi $f_3\le\alpha_3$. ∎

*Pemeriksaan bebas.* `cek_acak_kotak.py` membandingkan LP dengan $\Phi^{\rm r}$ pada 1500 titik acak di $R$. Keduanya sama pada semua titik (selisih paling besar $10^{-15}$), dan $\alpha_3-\Phi^{\rm r}\ge6\times10^{-7}$ pada sampel itu.

*Yang perlu diperiksa penguji.* (i) `bern_min` menganggap koefisien yang tidak muncul bernilai nol, yang aman untuk batas bawah. (ii) Penyelesaian basis memakai `sympy.solve` dengan satu penyelesaian tunggal. Langkah (K) memeriksa kelayakan secara langsung, sehingga kebenaran basis tidak perlu dipercaya. (iii) Kotak $R$ dinyatakan dalam rasio $c_2/c_1$ dan $c_3/c_1$ pada skrip pembagi, sesuai normalisasi $c_1=1$. (iv) Kesinambungan $\Phi_3$ tidak dipakai, karena setiap segitiga ditangani secara utuh.

### Percobaan $m=4$ (`basis_f4.py`, `kritis_f4.py`)

Pendakian L-BFGS-B dari 12 titik awal mencapai $1.4766465213341$ di $c\approx(1,0.8081,0.7685,0.8171)$. Bobot taraf hampir seragam, berbeda dengan $m=3$. Dukungan tipe pada optimum: $\emptyset,\{3\},\{1,3\},\{2,3\},\{4\},\{1,4\},\{2,4\}$. Pola ini sama dengan pola $m=5,6$ yang tercatat: satu sisi memuat taraf $m-1$ dengan himpunan bagian sejati $\{1,\dots,m-2\}$, sisi lain memuat taraf $m$, dan tidak ada tipe yang memuat kedua taraf teratas. Basisnya tunggal (80 peubah, rank 80), dan penyelesaian simbolik memberi rumus rasional $\Phi_4$ berderajat 6 per 6 setelah faktor $(1+c_1+c_2+c_3)$, tersimpan di `rumus_phi4.txt`.

Titik kritis rumus itu dihitung pada 400 angka: $f_4^{\rm lok}=1.47664652133413112012267704872\dots$, dan ketiga nilai eigen Hesse negatif ($-0.18,-0.037,-0.36$), jadi maksimum lokal tegas. PSLQ tidak menemukan polinomial minimal berderajat sampai 12 dengan koefisien sampai $10^{12}$, dan hasil berderajat 14 yang muncul berkoefisien $10^{37}$ sehingga palsu. **Teruji:** $f_4\ge1.4766465213$ (nilai LP; sertifikat eksak belum dibuat). **Dugaan:** $f_4=f_4^{\rm lok}$, aljabar berderajat tinggi. Jadi tidak ada rumus tertutup kecil yang terlihat, dan Rencana langkah 3 sebaiknya berhenti di $m=3$.

**Langkah berikutnya untuk sesi lain:** telaah Teorema 9' (ketiga skrip dan keluarannya). Bila lolos, $f_2=4/3$ dan $f_3=\alpha_3$ menjadi dua nilai tepat yang terbukti. Untuk $m=4$ cukup sertifikat batas bawah dan, bila perlu, batas atas numerik; pembuktian $f_4$ tidak sepadan.

## Hasil Telaah Penguji (2026-12-25, 02.32 WIB)

Sesi ini tidak menyusun Teorema 9'.

**Pengulangan.** Ketiga skrip dijalankan ulang dengan hasil yang sama: `bukti_kotak_f3.py` (47 syarat identik nol, 64 positif; $\partial_{11}g_f>0$ dan $\det\nabla^2g_f>0$; titik kritis di $R$; 4 detik), `bukti_dual_f3.py` (22 pengali dual, nilai dual dalam $\mathbb Q(t)$ memenuhi kubik; 2 detik), dan `batas_atas_luar_kotak_f3.py` ($13\,165$ segitiga, 396 lewat $R$, 39 lewat lema, 4 pembulatan tak layak; 64 detik).

**Pemeriksaan lewat jalur lain (`telaah_f3_mandiri.py`).**

- Langkah (K) diperiksa ulang **tanpa LP ringkas**, langsung pada syarat asli Teorema 6: $x_1(S)\ge0$, kemonotonan $x_{j+1}(S)\ge x_j(S)$, syarat ongkos, dan syarat pasangan $x_t(S)+x_t(T)\ge1$ untuk semua $S\le T$ dengan $S\cup T\supseteq\{t,\dots,m\}$ (termasuk $S=T$). Kotak $R$ dipetakan ke $u,v\ge0$ lewat $c_1=(\ell+hu)/(1+u)$, dan suatu pecahan dianggap taknegatif bila semua koefisien pembilang dan penyebutnya setanda, dengan pembagian kotak bila perlu. Ke-91 syarat lolos. Ini memastikan bahwa (K) tidak bergantung pada kesetaraan LP ringkas dengan Teorema 6.
- Rumus $\Phi^{\rm r}$ pada kisi rasional $401\times401$ di $R$ paling besar $1.42368755329<\alpha_3$ (uji, bukan bukti).
- Bobot tipe dari `bukti_dual_f3.py`, dibulatkan ke 16 angka, dimasukkan ke LP **penuh** (bukan ringkas) dengan $c^*$: nilai minimumnya $1.4236875637822672$, sesuai $\alpha_3$.

**Butir yang diminta penyusun.** (i) `bern_min` mengembalikan $\min(\cdot,0)$ bila ada koefisien yang tidak muncul; ini aman. (ii) Kebenaran basis tidak dipercaya, karena kelayakan diperiksa langsung, kini juga lewat jalur kedua. (iii) Pada skrip pembagi, `dalam_R` memakai $v_1/v_0$ dan $v_2/v_0$ dengan $v_0>0$, sesuai normalisasi $c_1=1$. Karena syaratnya linear dalam koordinat simpleks, segitiga dengan ketiga titik sudut di $R$ seluruhnya berada di $R$. (iv) Pada (H), $R$ cembung, $g$ konveks tegas, serta $g$ dan gradiennya nol di $c^*\in R$, sehingga $g\ge0$ pada $R$. Untuk batas atas cukup $\Phi_3\le\Phi^{\rm r}$, jadi keoptimalan basis tidak diperlukan.

**Putusan.** Teorema 9' lolos: $f_3=\alpha_3$ terbukti dengan bantuan komputer. Bersama $f_2=4/3$, ini memberi dua nilai tepat pertama barisan $f_m$. Secara matematis tidak ada keberatan penguji yang terbuka. L-003 tetap pada tahap Penguji hanya karena syarat naskah Lin dkk., yang menjadi keputusan pemilik.

### Strategi berkeadaan untuk Q.1a (uji eksploratif, 2026-12-25)

Pertanyaannya: adakah strategi pecahan dengan konstanta di bawah 2 untuk semua $m$? Sesi sebelumnya menunjukkan bahwa strategi yang hanya melihat jumlah bobot taraf mendatang tidak turun jauh di bawah 2. Sesi ini mencoba strategi yang **mengingat susunan** taraf.

*Model.* Bobot taraf dibuat geometrik dengan faktor $q$ (taraf terbaru berbobot terbesar, menurut waktu logaritmik). Tipe titik dibaca sebagai barisan bit menurut taraf. Strategi menetapkan nilai $p(s)\in[0,1]$ menurut keadaan otomaton $s$ yang dibaca dari bit-bit itu, dengan syarat antisimetri $p(\bar s)=1-p(s)$ sehingga syarat pasangan terpenuhi. Kemonotonan dijaga dengan maksimum berjalan. Lawan terburuk untuk satu tipe dihitung dengan iterasi nilai pada keadaan × maksimum berjalan (kisi $K=60$ sampai $100$), lalu $p$ dioptimalkan dengan bidang potong. Keadaan otomaton yang dicoba: jendela $k$ bit terakhir, jendela bit ditambah kepadatan lama, dan beberapa rata-rata bergerak eksponensial dengan laju berbeda.

*Hasil (heuristik).* Nilai UB adalah rasio terburuk dalam model dengan bobot geometrik $q$. Kolom $q\cdot$UB adalah perkiraan kasar setelah koreksi diskretisasi bobot taraf; koreksi ini belum diturunkan dengan ketat.

| keadaan | $q$ | UB | $q\cdot$UB |
| --- | --- | --- | --- |
| jendela 11 bit, tanpa pemadatan | 1.3 | 1.720 | 2.236 |
| satu EMA | 1.1 | 2.071 | 2.278 |
| dua EMA (laju 1 dan 8) | 1.1 | 1.827 | 2.010 |
| dua EMA (laju 1 dan 8) | 1.07 | 1.856 | 1.986 |
| tiga EMA | 1.1 | 1.834 | 2.017 |

Celah antara batas bawah dan atas bidang potong sekitar $0.013$ pada setiap baris. UB naik ketika $q\to1$, sedangkan $q\cdot$UB berkisar di sekitar 2. Strategi berkeadaan jelas lebih baik daripada strategi satu rata-rata (yang memberi nilai di atas 2), tetapi **tidak ada bukti, bahkan bukti numerik yang meyakinkan**, bahwa konstanta di bawah 2 tercapai. Data ini sejalan dengan dugaan bahwa $\lim f_m=2$, tetapi juga belum menyingkirkan limit sedikit di bawah 2.

*Arti bagi rencana.* Langkah 2 sudah memakai dua sesi tanpa kemajuan terbukti. Sesuai titik keputusannya, naskah sebaiknya hanya memuat selang $1.5988\le\lim f_m\le2$ dan nilai kecil $f_2,f_3$ serta batas bawah untuk $m\le10$, dengan Q.1 dan Q.1a sebagai pertanyaan terbuka. Kode: `lab/code/L-003/strategi_berkeadaan/` (kompilasi `gcc -O3 -fopenmp -shared -fPIC da.c -o da.so`, lalu misalnya `python3 em.py 1.07 280 60 1:301:9 8:31:7`).

## Pembacaan Lin dkk. (2010), 2026-12-25

Naskah lengkap diberikan pemilik. Yang dibaca: pendahuluan, kerangka umum (Bagian 2), masalah selimut (Bagian 3.4), dan penutup (Bagian 6).

- **Kerangkanya memang mencakup masalah ini.** Dengan manfaat $\mathrm{ben}(D)=\max\{j: D\text{ menyelimuti }G_j\}$, selimut titik tersarang memenuhi augmentasi-$(1,1)$, seperti Lema 3.17 mereka untuk selimut himpunan. Teorema 2.3 lalu memberi rasio $4$ (deterministik) dan $e$ (acak).
- **Contoh selimut titik mereka berbeda.** Teorema 3.19 membahas *incremental $k$-vertex cover*: graf tetap, manfaatnya banyak sisi terselimuti, dan sisi mana yang diselimuti boleh dipilih. Di sini urutan sisinya ditetapkan oleh derajat keanggotaan. Rasio mereka $4$, atau $8$ dalam waktu polinomial.
- **Catatan penutup yang wajib dikutip.** Bagian 6 menyebut bahwa cara primal-dual baku memberi rasio 2 untuk selimut titik tak berbobot, lebih baik daripada kerangka umum mereka. Jadi batas atas 2 **bukan** hal baru. Mereka juga menyatakan bahwa rasio terbaik untuk setiap masalah yang dibahas belum diketahui.
- **Tidak ditemukan** pada bagian yang dibaca: ketergantungan pada banyak taraf, konstanta $\rho_m$, sifat S, atau contoh yang menunjukkan bahwa 2 tajam. Pencarian kata *vertex cover* pada seluruh naskah hanya menemukan tempat-tempat di atas.

**Kesimpulan.** Argumen A bertahan: Teorema 1 (untuk $m\ge3$) dan Teorema 2 tidak mengikuti kerangka itu. Syarat sesi 14.32 WIB terpenuhi. Pada naskah, batas 2 harus dirujuk ke cara primal-dual, dan yang diklaim baru adalah nilai tepat $\rho_m$, ketajaman 2, dan versi pecahan. Tahap naik ke Matang. Kurasi berikutnya tetap perlu mencari ulang pendahulu dan menilai keenam syarat gerbang.

## Kurasi 2026-12-25 pukul 17.32 WIB

**Pencarian ulang.** Istilah *incremental*, *nested*, *known sequence*, *price of incrementality*, *irrevocable*, *multistage*, *batch arrival*, dan rantai potongan $s$-$t$. Tidak ada artikel yang memuat $\rho_m$ atau nilai tepat pada graf umum. Dibuka ulang: Baligács (2026), batas ketat 2 pada urutan tak diketahui (2026), McAulay (Bagian 4.3), dan metadata Bhattacharya dkk. Satu pendahulu baru yang wajib dirujuk:

- [Lee dan Singla, Maximum Matching in the Online Batch-Arrival Model (IPCO 2017)](https://faculty.cc.gatech.edu/~ssingla7/papers/LS-IPCO17-TwoStageMatching.pdf) (dibaca lewat alat baca): selimut pecahan bipartit dengan $s$ tahap kedatangan sisi, tahap mendatang tidak diketahui. Rumus rasionya rusak pada hasil baca, tetapi rekurensi $q=2p/(2p+1)$ terbaca, dan [artikel 2608.04994](https://arxiv.org/pdf/2608.04994) mengutip rasionya sebagai $2-2^{1-s}$. Dengan $p=1$ untuk satu tahap, rekurensi itu memang memberi $1/(2-2^{1-s})$.

### Proposisi 10 (akibat Lee dan Singla; lolos telaah 2026-12-27)

*Untuk setiap $m\ge1$, $f_m\le2-2^{1-m}$. Untuk $m\ge2$ nilai ini lebih kecil daripada $\rho_m$.*

**Bukti.** Algoritma daring mereka untuk $m$ tahap menghasilkan rantai selimut pecahan. Jaminannya berlaku pada setiap taraf $j$: bila tahap $j+1,\dots,m$ kosong, optimum akhirnya $\tau_j$, sedangkan solusi pada tahap $j$ tidak bergantung pada tahap mendatang dan tidak lebih besar daripada solusi akhirnya. Untuk bobot bulat, ganti setiap titik $v$ dengan $w_v$ salinan dan setiap sisi dengan graf bipartit lengkap antarsalinan. Optimumnya tetap $\tau_j$. Rata-rata nilai salinan adalah selimut pecahan graf asal dengan bobot yang sama. Bobot rasional dan real menyusul lewat penskalaan dan limit.

Untuk perbandingan, $x\le\rho_m$ tepat bila $\sum_{k\le m}x^{-k}\ge1$, yaitu $2-x\ge x^{-m}$ untuk $x\in(1,2)$. Dengan $x=2-2^{1-m}$ syarat ini menjadi $(1-2^{-m})^m\ge\frac12$. Ketaksamaan Bernoulli memberi $(1-2^{-m})^m\ge1-m2^{-m}\ge\frac12$, dan untuk $m\ge2$ yang pertama tegas. $\square$

**Telaah Proposisi 10 (2026-12-27 pukul 05.32 WIB, sesi penguji): lolos.** [Naskah Lee dan Singla](https://faculty.cc.gatech.edu/~ssingla7/papers/LS-IPCO17-TwoStageMatching.pdf) dibuka ulang lewat alat baca halaman. Rumus tertutupnya rusak pada hasil baca, tetapi rekursinya terbaca: dari nisbah $p$ untuk $s-1$ tahap diperoleh $q=\frac{2p}{2p+1}$ untuk $s$ tahap, dengan $p=1$ pada $s=1$. Jadi $\frac1q=1+\frac1{2p}$, sehingga $\frac1{q_s}=2-2^{1-s}$, sesuai Proposisi 10. Corollary 2 mereka menyatakan nisbah yang sama untuk selimut titik bipartit $s$ tahap, dengan nilai titik yang hanya boleh naik. Argumen tahap kosong sah karena keputusan pada tahap $j$ tidak bergantung pada tahap berikutnya. Rata-rata salinan sah karena setiap pasangan salinan dari satu sisi bertetangga. Perbandingan dengan $\rho_m$ juga benar; pada $m=2$ nilainya $\frac9{16}>\frac12$. Rumus tertutup tetap perlu dicocokkan dengan PDF asli sebelum naskah dikirim.

**Akibat.** Pada kasus terburuk graf bipartit, rantai acak lebih baik daripada rantai pasti untuk setiap $m\ge2$. Ini menutup celah yang sebelumnya dicatat pada Kontribusi minimum. Selisih $f_2=4/3$ lawan $3/2$ dan $f_3\approx1.4237$ lawan $1.75$ membandingkan dua jaminan. Selisih itu baru berarti "nilai mengetahui masa depan" bila $2-2^{1-m}$ terbukti tajam untuk versi daring, dan hal itu belum diperiksa.

**Pengulangan.** Keempat sertifikat dan ketiga skrip bukti $f_3$ dijalankan ulang dengan hasil yang sama ($13\,165$ segitiga). Teorema 1 dan 2 dibaca ulang tanpa keberatan.

**Gerbang.** (1) Tujuh sesi sebelum kurasi ini, beberapa di antaranya sesi penguji: terpenuhi. (2) Celah bertahan setelah pencarian ulang, dengan satu rujukan tambahan. (3) Teorema 1 untuk $m\ge3$ tidak mengikuti kerangka Lin dkk. maupun Lee dan Singla, karena yang terakhir bersifat pecahan. (4) Kontribusi minimum jelas. (5) Langkah pertama jelas. (6) Menutup selang yang tercatat pada literatur, ditambah teori versi pecahan: layak. Tampil sebagai RS-0003.

## Uji Komputasi

Kode berada di `lab/code/L-003/`.

- `cari_harga_vc.c`: pendakian acak atas waktu sisi dan bobot, dengan nilai $\pi$ dihitung eksak lewat pemrograman dinamis himpunan bagian. Rentang: $k\le7$ titik, $m\le5$, 60 awal acak per pasangan, graf umum dan bipartit. Maksimum yang ditemukan: $1.618034$ ($m=2$), $1.839286$ ($m=3$), dan $1.92756$ ($m=4$). Pola inilah yang memunculkan dugaan konstanta $m$-bonacci sebelum buktinya ditemukan. Untuk $m=5$ pencarian berhenti di $1.92756$, di bawah $\rho_5\approx1.96595$, karena ruang carinya lebih besar. Ini bukan bukti batas.
- `verifikasi_batas_atas.py`: 55 ribu percobaan graf acak ($n\le7$, $m\le5$; percobaan tanpa sisi taraf 1 dilewati). Kesahan rantai, rasio, dan sifat S diperiksa pada semua himpunan bebas. Tidak ada pelanggaran.
- `uji_bintang_dan_reduksi.py`: graf bipartit lengkap untuk $m\le8$ mendekati $\rho_m$ dari bawah. Rumus reduksi Teorema 4 cocok pada 3000 instance.
- `permainan_tawaran.py`: $\beta_1,\dots,\beta_6\approx1,\ 1.618,\ 2,\ 2.247,\ 2.414,\ 2.532$. Nilai ini cocok dengan $1+2\cos(2\pi/(m+3))$, tetapi rumus itu gagal pada $m=7$: pencarian menemukan $2.627$, sedangkan rumus memberi $2.618$.
- `harga_pecahan.py`: versi pecahan pada graf bipartit.
- `tipe_pecahan.py`, `tipe_pecahan_gradien.py`: LP pada Teorema 6 untuk $m\le7$. Untuk $m=3$ hasilnya $1.42369$, sejalan dengan pencarian langsung $1.42366$ pada graf $3+3$ titik.
- `tipe_pecahan_ringkas.py`: bentuk setara dengan jauh lebih sedikit kendala, untuk $m\le12$. Nilainya cocok dengan versi pertama pada $m=3,4,5$; pada $m=6$ titik awal yang lebih banyak menaikkannya dari $1.53959$ ke $1.53986$.
- `sertifikat_pecahan.py`: sertifikat rasional untuk Teorema 8.
- `sertifikat_pecahan.py` kini menyimpan sertifikat bila diberi nama berkas kedua. Ketelitian pembulatan diatur dengan variabel lingkungan `PRESISI`, bawaannya $10^6$. Sertifikat `sert_m10_terbaik.json` dibuat dengan `PRESISI=1000000000` dan $c=(0.138,0.1197,0.0966,0.1034,0.0756,0.0975,0.0915,0.0848,0.0557,0.1373)$. Nilai LP untuk $c$ itu $1.60321$, lebih tinggi daripada $1.60250$ pada tabel. Selisih dengan sertifikat ($1.59881$) muncul karena bobot tipe diambil dari pengali titik interior yang tidak eksak.
- LP Teorema 6 dengan $c$ seragam: $1,\ 4/3,\ 1.40625,\ 1.47465,\ 1.50261,\ 1.53235,\ 1.55599,\ 1.57007,\ 1.58385,\ 1.59511$ untuk $m=1,\dots,10$.
- `dukungan_tipe.py`: susunan tipe berbobot positif pada optimum. Untuk $m=5$ dan $m=6$ (dengan $c$ terbaik yang ditemukan) muncul pola yang rapi. Sisi kiri memuat $\{m-2\}$ atau $\{m-3,m-2\}\cup B$. Sisi kanan memuat $\{m-1\}\cup B$. Di sini $B$ berjalan atas semua himpunan bagian sejati dari $\{0,\dots,m-4\}$ (taraf diberi indeks $0,\dots,m-1$). Tidak ada tipe yang memuat kedua taraf teratas. Pola ini menjadi bahan untuk keluarga serupa-diri pada rencana langkah 2. Pola ini baru teramati pada dua nilai $m$.
- Tipe yang dibatasi pada selang $[a,b]$ jauh lebih lemah: untuk $m=6$ hanya $1.42105$, sama dengan bintang. Jadi lawan terburuk memerlukan tipe yang tidak berupa selang.
- `strategi_ukuran.c`: strategi pecahan yang hanya bergantung pada bagian bobot taraf mendatang, $x_u=\max_{s\ge u}\varphi(\nu_s(S))$, diuji terhadap lawan pada model taraf malar. Ambang $1/2$ memberi $1.997$, sesuai nilai 2 yang diketahui. Fungsi $\varphi$ linear memberi $5.6$. Pencarian acak atas $\varphi$ sepotong-sepotong (4 dan 8 simpul) hanya turun ke $1.96$ sampai $1.99$ pada kisi kasar. Ini mendukung sketsa pada Hal yang Gagal: strategi semacam ini tidak dapat jauh di bawah 2. Kisinya kasar, jadi ini bukan bukti.
- `basis_simbolik_f3.py`, `periksa_eksak_f3.py` (sesi 17.32 WIB): fungsi rasional $\Phi_3$ dari basis optimum, pemeriksaan eksak titik kritis, dan resultan yang memberi polinomial $f_3$.
- `batas_atas_f3.py` (sesi 17.32 WIB): batas atas $f_3$ terbukti lewat pembagian segitiga, dengan keluaran `hasil_batas_atas_f3_*.txt`. Lema D dan T dipakai di dekat tepi simpleks.
- `sert_m3_optimum.json` (sesi 17.32 WIB): sertifikat batas bawah $f_3\ge1.4236875610$.
- Sesi 20.32 WIB: pengulangan `batas_atas_f3.py` untuk $U=1.425$ (12\,607 segitiga, sama dengan sesi sebelumnya), pengulangan sertifikat $f_3$, sampel acak 4000 titik $c$, dan uji wilayah berlakunya rumus $\Phi_3$ (skrip `sampel_f3.py`, `wilayah_rumus_f3.py`, `kotak_basis_f3.py`).
- `aturan_mayoritas.py`: 20 ribu graf umum acak ($n\le7$, $m\le5$) tanpa pelanggaran Teorema 7. Rasio terbesar $1.9997$.

## Dugaan dan Pertanyaan Terbuka

- **Q.1 (pecahan).** Dugaan awal bahwa bintang selalu terburuk **gugur** sejak $m=3$, kini dengan sertifikat eksak. Berapa $\lim f_m$? Yang terbukti hanya $1.5988\le\lim f_m\le2$ (Teorema 8, revisi 14.32 WIB). Data untuk $m\le12$ cocok dengan dua pola yang bertentangan: $f_m\approx1.70-0.98/m$ dan $1/(2-f_m)\approx1+0.66\ln m$. Pola kedua berarti limitnya 2. Keduanya hanya pencocokan angka.
- **Q.1a.** Apakah ada strategi pecahan dengan konstanta di bawah 2 untuk semua $m$? Bila tidak, mengetahui seluruh urutan sisi tidak menurunkan rasio asimtotik, termasuk bagi rantai acak.
- **Q.2 (hipergraf).** Untuk himpunan pemukul pada hipergraf seragam-$r$, harga paling besar $\min\{r,\beta_m\}$. Untuk jumlah berbobot, faktor $r$ juga diperoleh dari aturan ambang (Teorema 7). Berapa nilai tepatnya bila $3\le r<m$?
- **Q.3 (tak berbobot).** Apakah Teorema 4 tetap berlaku pada graf bipartit tak berbobot, dan apakah kesukarannya kuat?
- **Q.4 (pewarnaan).** Pewarnaan tersarang meminta kelas warna graf padat memperhalus kelas warna graf jarang. Sketsa pada kisi $K_a\times K_b$ menunjukkan harga dua taraf dapat tumbuh seperti $\sqrt{\chi}$. Belum dibuktikan.

## Rencana

1. Baca Lin dkk. (2010) lewat naskah dari pemilik. Periksa apakah kerangka augmentasinya berlaku untuk urutan sisi yang diketahui dan apakah memberi konstanta $\rho_m$. **Titik keputusan:** bila Teorema 1 mengikuti langsung, bobot artikel berpindah ke versi pecahan dan kesukaran, dan Teorema 1 ditulis sebagai akibat.
2. Tentukan $\lim f_m$. Jalur batas bawah: keluarga tipe yang serupa-diri pada skala geometrik, mengikuti pola dukungan untuk $m=5,6$, dengan $y$ hanya pada pasangan titik yang jumlah nilainya tepat 1. Jalur batas atas: strategi $p_t(A)+p_t(A^c)=1$ yang monoton pada himpunan taraf mendatang. **Titik keputusan:** bila setelah dua sesi belum ada kemajuan, laporkan selang dan nilai kecil saja. *Sesi 02.32 WIB (25 Desember):* titik keputusan ini tercapai; lihat Strategi berkeadaan.
3. Tentukan nilai tepat $f_3$ secara simbolik dari dukungan LP (lima tipe). *Sesi 02.32 WIB (25 Desember):* Teorema 9' lolos telaah. *Sesi 17.32 WIB:* bentuk aljabar teruji dan selang terbukti (Teorema 9). *Sesi 23.32 WIB:* $f_3=\alpha_3$ terbukti berbantuan komputer (Teorema 9', menunggu telaah). Untuk $m=4$ basisnya rasional tetapi nilainya tidak dikenali sebagai aljabar berderajat kecil; langkah ini berhenti di $m=3$.
4. Tentukan harga hipergraf seragam-$r$ (Q.2) bila pola untuk $r=3$ terlihat.
5. Susun algoritma eksak untuk treewidth terbatas dan $m$ tetap.
6. Uji pada graf fuzzy nyata: rantai terjamin, aturan mayoritas, pencocokan maksimal, dan selimut per taraf.
7. Tulis naskah.

**Kontribusi minimum:** Teorema 1 dan 2 (untuk $m\ge3$) (menutup selang $[3/2,2]$), algoritma bipartit, serta reduksi tipe dan batas bawah pecahan (Teorema 6 dan 8). Rantai acak terbukti lebih baik daripada rantai pasti, yaitu $4/3$ lawan $\varphi$ untuk $m=2$, dan menurut Proposisi 10 hal serupa berlaku untuk setiap $m\ge2$. **Jalan mundur:** bila versi pecahan dan hipergraf buntu, artikel memuat rasio tepat, kesukaran, dan algoritma treewidth.

## Risiko

- Bukti Teorema 1 pendek. Penelaah dapat menganggapnya kurang untuk satu artikel, sehingga Q.1 atau Q.2 penting.
- Kaitan dengan graf fuzzy harus ditulis sebagai arti solusi pada semua potongan-$\alpha$, bukan sekadar penggantian istilah.
- Pendahulu mungkin memakai nama lain, misalnya *incremental*, *robust*, atau *ski rental* dengan horizon berhingga.

## Hal yang Gagal

- PSLQ untuk nilai $f_4$ lokal tidak menemukan polinomial berderajat kecil (sampai 12, koefisien $10^{12}$). Upaya pertama dengan 400 angka gagal karena `findroot` diberi matriks, bukan tupel.
- Pembagian segitiga pertama untuk batas atas $f_3$ tidak pernah selesai. Di dekat titik sudut simpleks, syarat $c(S)=0$ pada dua tepi yang bertemu memaksa nilai nol yang saling bertentangan, sehingga tidak ada satu rantai pun yang layak untuk segitiga sekecil apa pun. Masalah ini diselesaikan dengan Lema D dan Lema T.
- Basis Groebner untuk titik kritis $\Phi_3$ terlalu lambat (lebih dari dua menit). Titik kritis dicari secara numerik pada 80 angka, lalu dikenali dan diperiksa secara eksak.
- Dugaan bahwa bintang terburuk untuk versi pecahan gugur (Q.1).
- Reduksi pertama Teorema 4 hanya menambah satu bilangan $B$ pada Partition. Reduksi itu salah karena bilangan tambahan sendiri sudah memenuhi target. Versi di atas memakai dua bilangan tambahan.
- `ide-riset-s1` tidak dapat diakses, sehingga arah skripsi terkait belum diperiksa.
- Fungsi ambang yang diperhalus tidak memperbaiki aturan mayoritas. Bila $x=\varphi(u)$ dengan $u$ bagian bobot $c$ pada taraf mendatang dan $\varphi(u)+\varphi(1-u)=1$, maka untuk taraf yang sangat halus konstanta terburuknya $\varphi(1)+\int_0^1\varphi(u)u^{-2}\,du$. Nilai terkecilnya tepat 2, dicapai oleh ambang $1/2$. Strategi yang lebih baik harus melihat susunan taraf, bukan hanya jumlah bobotnya. Perhitungan ini sketsa dan belum ditelaah.
- Memilih selimut taraf mendatang secara acak dengan titik ganti geometrik juga tidak turun di bawah 2: batas dari Lema 2 menjadi $2\sinh(L)/L\ge2$ untuk panjang jeda $L$.
- Angka sertifikat sesi 11.32 WIB tidak dapat diulang karena vektor $c$ tidak disimpan. Kini setiap sertifikat disimpan sebagai berkas.
- Halaman Lin dkk. (2010) di SIAM, Bohrium (tembok verifikasi), dan MaRDI (hanya katalog) tidak memuat isi. Tesis MIT Unda Surawski yang mungkin meringkasnya gagal dibuka.
- Sertifikat pertama memberi angka terlalu rendah karena tipe kosong, yaitu titik yang tidak pernah berada pada selimut minimum, terbuang. Setelah dimasukkan, angkanya cocok dengan LP.
