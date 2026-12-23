# L-002: Klaster Single Linkage pada Graf dengan Bobot Selang

- **Asal:** PB-028 (segmentasi citra dengan pohon merentang minimum)
- **Bidang:** optimasi pada graf, algoritma, graf fuzzy
- **Tahap:** Penguji (telaah pertama selesai; Teorema 7 masih perlu ditelaah sesi lain)
- **Sesi:** 2026-12-23 pukul 20.32 WIB; 2026-12-23 pukul 23.32 WIB (penguji)

## Masalah

Pemotongan $k-1$ sisi terberat pada pohon merentang minimum menghasilkan $k$ klaster (single linkage). Bobot sisi sering hanya diketahui sebagai selang $(l_e,u_e)$. Ada dua pertanyaan.

1. **Kepastian.** Pasangan atau himpunan titik mana yang pasti, mungkin, atau mustahil berada dalam satu klaster?
2. **Kueri.** Bila bobot sejati dapat diukur sisi demi sisi, berapa pengukuran yang diperlukan untuk memastikan partisinya, dibandingkan dengan sertifikat terkecil?

Klaster tidak memerlukan pohon merentang minimum secara lengkap. Banyak sisi di dalam klaster tidak perlu diketahui. Perbedaan inilah inti gagasannya.

## Literatur yang Dibuka

- [Kasperski dan Zieliński, Some methods for evaluating the optimality of elements in matroids with ill-known weights](https://cs.pwr.edu.pl/zielinski/publications/papers/fss08.pdf): keoptimalan yang mungkin dan yang perlu untuk satu elemen matroid pada bobot selang dan fuzzy, dalam waktu polinomial. Keanggotaan bersama titik tidak dibahas.
- [On Hamming–Lipschitz Type Stability of the Subdominant (2026)](https://arxiv.org/pdf/2608.04014): perubahan tinggi penggabungan bila beberapa jarak disunting. Selang bobot dan kompleksitas keanggotaan tidak dibahas.
- [Is Data Clustering in Adversarial Settings Secure?](https://arxiv.org/pdf/1811.09982): serangan heuristik terhadap single linkage dengan menambah titik. Tidak ada algoritma eksak atau hasil kompleksitas.
- [Bracketing Uncertainty in Clustering Under the Manifold Hypothesis (2026)](https://arxiv.org/pdf/2609.17892): ketidakpastian banyak klaster akibat pencuplikan, bukan akibat selang jarak.
- [Erlebach, Hoffmann, dan Kammer (2014), Query-competitive algorithms for cheapest set problems under uncertainty](https://www.cs.le.ac.uk/people/te17/papers/mfcs2014.pdf): basis matroid berbobot minimum dapat dipastikan dengan rasio 2. Yang dipastikan adalah himpunan sisinya.
- [Diwan, Hellerstein, Megow, dan Schlöter, Optimal Verification of a Minimum-Weight Basis in an Uncertainty Matroid (STACS 2026)](https://arxiv.org/html/2512.17116v1): sertifikat basis termurah dalam waktu polinomial. Komponen atau klaster tidak dibahas pada bagian yang terbaca.
- [Randomized MST Certification beyond Cacti (2026)](https://arxiv.org/pdf/2611.29623): rasio acak untuk memastikan pohon merentang minimum. Klaster tidak dibahas.
- [Metric Clustering and MST with Strong and Weak Distance Oracles](https://arxiv.org/pdf/2310.15863): batas kueri kasus terburuk dengan orakel lemah dan kuat, bukan analisis kompetitif.
- [Sublinear Algorithms for Estimating Single-Linkage Clustering Costs (2025)](https://arxiv.org/pdf/2510.11547): menaksir biaya single linkage. Kepastian partisi tidak dibahas pada bagian yang terbaca.
- [Competitive Boolean Function Evaluation](https://ar5iv.labs.arxiv.org/html/1006.4136): untuk fungsi Boolean monoton dan biaya sembarang, rasio ekstremalnya sama dengan maksimum ukuran minterm dan maksterm terbesar.
- [No Price Tags? No Problem: Query Strategies for Unpriced Information (2025)](https://arxiv.org/html/2511.06170v1): evaluasi fungsi Boolean dengan biaya tak diketahui. Keterhubungan graf tidak ditemukan pada bagian yang terbaca.
- [Limited Query Graph Connectivity Test](https://arxiv.org/pdf/2302.13036): menguji keterhubungan $s$-$t$ dengan banyak kueri harapan minimum; #P-sukar.
- [Computing the largest bond of a graph](https://arxiv.org/pdf/1910.01071): ikatan (bond) terbesar NP-lengkap, tetapi FPT terhadap ukuran solusi.
- [Björklund dan Husfeldt (2014), Shortest Two Disjoint Paths in Polynomial Time](https://lup.lub.lu.se/record/5152872): algoritma Monte Carlo polinomial.

Dibuka pada sesi 23.32:

- [Huang dan Ribeiro, Hierarchical Clustering Given Confidence Intervals of Metric Distances](https://arxiv.org/pdf/1610.04274): pendekatan aksiomatik untuk dendrogram dari selang jarak. Single linkage pada batas atas dan batas bawah digabungkan. Kepastian keanggotaan pada $k$ tetap, kompleksitas, dan kueri tidak dibahas. Ini pendahulu terdekat untuk Teorema 1 dan 2 dan wajib dirujuk.
- [Erlebach, Hoffmann, dan Kammer (2014)](https://www.cs.le.ac.uk/people/te17/papers/mfcs2014.pdf), dibaca ulang: $d\cdot OPT+d$ untuk himpunan termurah, $d\cdot OPT+1$ untuk multipotongan pada pohon, dan $2\cdot OPT$ untuk basis matroid. Klaster dan flat tidak dibahas.
- [Diwan dkk. (STACS 2026), versi prosiding](https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/html/LIPIcs.STACS.2026.32/LIPIcs.STACS.2026.32.html): sertifikat basis; flat sebagai objek yang dipastikan tidak ditemukan pada bagian yang terbaca.
- [Dürr, Merino, Soto, dan Verschae, Set Selection with Uncertain Weights: Non-Adaptive Queries and Thresholds](https://arxiv.org/html/2404.17214v1): kueri tak adaptif dan ambang per elemen. Flat dan klaster tidak ditemukan pada bagian yang terbaca.
- [Peng, Sohler, dan Xu (ESA 2026)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/LIPIcs.ESA.2026.86/LIPIcs.ESA.2026.86.pdf): biaya single linkage secara sublinear dengan bobot yang diketahui.
- [Computing the Largest Bond and the Maximum Connected Cut of a Graph](https://arxiv.org/pdf/2007.04513): ikatan terbesar tidak dapat dihampiri dengan faktor konstan kecuali P = NP. Partisi terhubung menjadi lebih dari dua bagian tidak dibahas.

Artikel Cicalese dan Laber tentang rasio fungsi berbiaya belum berhasil dibuka secara lengkap.

Sebagian besar halaman panjang di atas hanya terbaca sebagian.

## Celah

Pada artikel yang diperiksa, bobot selang selalu dikaitkan dengan kepastian **sisi atau basis**. Kepastian **partisi titik** belum dibahas, baik kompleksitas maupun rasio kuerinya. Rasio 2 untuk basis tidak dapat dialihkan, karena sertifikat klaster dapat jauh lebih kecil daripada sertifikat basis. Contoh: bila semua sisi di dalam klaster pasti lebih ringan daripada semua sisi silang tetapi selang di dalam klaster saling bertumpang-tindih, sertifikat klaster berukuran $0$, sedangkan sertifikat hutannya dapat sebesar apa pun.

## Ketentuan

$G=(V,E)$ graf terhubung (boleh bersisi ganda), $|V|=n$. Bobot sejati $w_e\in(l_e,u_e)$ dan generik (semua berbeda, tidak sama dengan ujung selang). Bobot pasti ditulis sebagai selang yang sangat sempit. Untuk ambang $\tau$ yang bukan ujung selang, misalkan

- $M_\tau=\{e:u_e<\tau\}$ (pasti ringan) dan $A_\tau=\{e:l_e<\tau\}$ (dapat ringan);
- $H_\tau$ adalah minor dengan titik berupa komponen $(V,M_\tau)$ dan sisi dari $A_\tau$.

Hanya ada paling banyak $2|E|+1$ minor $H_\tau$ yang berbeda. Lambang $c(\cdot)$ menyatakan banyak komponen.

## Teorema 1 (struktur). Terbukti, lolos telaah sesi 23.32

*Partisi $P$ menjadi $k$ bagian adalah hasil single linkage untuk suatu bobot yang diizinkan jika dan hanya jika ada $\tau$ sehingga $P$ adalah partisi $H_\tau$ menjadi $k$ bagian terhubung.*

**Bukti.** Bila $P$ hasil $k$-klaster untuk $w$, setiap bagian terhubung oleh sisi berbobot kurang dari bobot sisi silang teringan. Pilih $\tau$ di antara keduanya. Sisi silang memenuhi $u_e>w_e>\tau$, sehingga tidak ada sisi $M_\tau$ yang terpotong. Setiap bagian terhubung oleh sisi dengan $l_e<w_e<\tau$. Sebaliknya, untuk $P$ yang terhubung pada $H_\tau$, beri bobot di bawah $\tau$ pada sisi $A_\tau$ di dalam bagian dan bobot di atas $\tau$ pada semua sisi silang. Hal ini boleh karena sisi silang bukan anggota $M_\tau$. Sisi lain bebas. Algoritma Kruskal menghasilkan $P$ tepat saat tersisa $k$ komponen. $\square$

## Teorema 2 (pasangan). Terbukti, lolos telaah sesi 23.32

- *$u,v$ mungkin seklaster jika dan hanya jika ada $\tau$ dengan $c(A_\tau)\le k\le |V(H_\tau)|-d_{H_\tau}(u,v)$.*
- *$u,v$ mungkin terpisah jika dan hanya jika ada $\tau$ sehingga $u,v$ berbeda titik pada $H_\tau$ dan $c(A_\tau)+[u,v\text{ sekomponen pada }A_\tau]\le k\le|V(H_\tau)|$.*

Akibatnya status pasti, mungkin, dan mustahil untuk semua pasangan dapat dihitung dalam waktu polinomial.

**Bukti.** Kerutkan lintasan terpendek untuk bagian pertama. Setelah itu tersisa $|V(H_\tau)|-d$ bagian, lalu bagian yang bertetangga digabung satu per satu sampai tersisa $k$. Untuk bagian kedua, bila $u,v$ sekomponen, buang satu sisi pada lintasan $u$-$v$ di pohon merentang komponen itu. Diperoleh $c+1$ bagian terhubung yang memisahkan keduanya, dan bagian itu dapat dipecah sampai $k$. $\square$

**Bobot fuzzy.** Potongan-$\alpha$ selang fuzzy tersarang, sehingga derajat kemungkinan "seklaster" adalah $\alpha$ terbesar yang masih memenuhi Teorema 2. Derajat keperluannya adalah satu dikurangi derajat kemungkinan "terpisah". Pencarian dilakukan pada nilai $\alpha$ tempat urutan ujung selang berubah.

## Teorema 3 (himpunan). Terbukti, lolos telaah sesi 23.32

*Memutuskan apakah himpunan $T\subseteq V$ mungkin berada dalam satu klaster adalah NP-lengkap, walaupun semua selang identik. Masalah ini FPT terhadap $|T|$ dan terhadap $n-k$.*

**Bukti.** Syaratnya: ada $\tau$ sehingga $T$ memiliki pohon Steiner dengan $s$ titik pada $H_\tau$ dan $c(A_\tau)\le k\le |V(H_\tau)|-s+1$. Bila semua selang adalah $(0,1)$, $H_\tau=G$ untuk $0<\tau<1$, sehingga masalahnya adalah pohon Steiner berbobot satuan. FPT mengikuti pemrograman dinamis Dreyfus–Wagner dan kenyataan bahwa $|T|-1\le s-1\le n-k$. $\square$

Memisahkan semua anggota $T$ secara berpasangan tetap mudah. Dua syarat "$u_1,v_1$ seklaster" dan "$u_2,v_2$ seklaster" pada klaster berbeda setara dengan dua lintasan saling lepas titik dengan panjang total minimum pada $H_\tau$. Björklund dan Husfeldt memberi algoritma acak polinomial untuk masalah itu.

## Teorema 4 (radius pemisahan). Terbukti, lolos telaah sesi 23.32

Misalkan $l_e=w_e-\rho$, $u_e=w_e+\rho$, dan $w_{(1)}<\dots<w_{(n-1)}$ bobot sisi pohon merentang minimum. *Untuk $2\le k\le n-1$ dan pasangan seklaster dengan jarak minimaks $b(u,v)$, gangguan terkecil yang dapat memisahkannya adalah*
$$\rho^*(u,v)=\tfrac12\bigl(w_{(n-k+1)}-b(u,v)\bigr).$$

**Bukti.** Agar $u,v$ tidak menyatu pada $M_\tau$, perlu $\tau-\rho\le b(u,v)$. Karena $b(u,v)\le w_{(n-k)}$, keduanya sekomponen pada $A_\tau$, sehingga perlu $c(A_\tau)\le k-1$, yaitu $w_{(n-k+1)}<\tau+\rho$. Kedua syarat dapat dipenuhi bersamaan tepat bila $2\rho>w_{(n-k+1)}-b(u,v)$. Batas atas $k\le|V(H_\tau)|$ otomatis berlaku. $\square$

Radius untuk menyatukan pasangan dihitung dengan pencarian biner dan Teorema 2. Radius untuk menyatukan himpunan NP-sukar.

## Teorema 5 (sertifikat luring). Terbukti, lolos telaah sesi 23.32

*Bila bobot sejati diketahui, himpunan kueri terkecil yang memastikan partisinya dapat dihitung dalam waktu polinomial.* Partisi $P$ pasti jika dan hanya jika ada $\tau$ sehingga setiap sisi silang berbatas bawah kini $\ge\tau$ dan setiap bagian terhubung oleh sisi berbatas atas kini $\le\tau$. Untuk $\tau$ tetap, semua sisi silang dengan $l_e<\tau$ wajib dikueri. Di dalam bagian dicari pohon merentang minimum dengan biaya $0$ bila $u_e\le\tau$, biaya $1$ bila $w_e\le\tau<u_e$, dan tak hingga selain itu. Cukup dicoba $\tau$ dari ujung selang dan bobot.

## Teorema 6 (kueri pada ambang tetap). Terbukti, lolos telaah sesi 23.32

Pada versi ambang, $\tau$ diketahui dan klasternya adalah komponen $\{e:w_e<\tau\}$. Misalkan $\beta(G)$ ukuran ikatan terbesar, yaitu potongan dengan kedua sisi terhubung. *Untuk kelas semua instance pada $G$ dengan biaya kueri satuan, rasio kompetitif terbaik adalah tepat*
$$\beta(G)\ \text{(deterministik)},\qquad \frac{\beta(G)+1}{2}\ \text{(acak)}.$$

**Batas bawah.** Ambil ikatan $B$ berukuran $\beta$. Sisi di luar $B$ pasti ringan, sisi $B$ berselang melewati $\tau$. Lawan menjawab "berat" sampai sisi terakhir, yang dijawab "ringan". Algoritma memakai $\beta$ kueri, sedangkan sertifikatnya satu sisi. Untuk versi acak, letakkan satu sisi ringan secara seragam dan pakai prinsip Yao.

**Batas atas.** Kerutkan sisi yang pasti ringan dan hapus sisi yang pasti berat. Sertifikat apa pun memuat semua sisi silang yang tak pasti dan sedikitnya $r=\sum(|C|-1)$ sisi dalam. Pilih pohon merentang ringan $T$ pada tiap klaster. Setiap sisi dalam di luar $T$ melewati sedikitnya satu potongan fundamental $T$, dan potongan itu adalah ikatan yang dapat diperluas menjadi ikatan $G$. Jadi banyak sisi dalam tidak melebihi $r\beta$, dan mengueri semuanya sudah cukup.

Untuk versi acak, kueri sisi dalam urutan acak dan lewati sisi yang ujungnya sudah terhubung oleh sisi ringan. Misalkan $C_e$ siklus fundamental dari $e\notin T$. Bila $e$ terakhir pada $C_e$, sisi itu dilewati, sehingga peluang $e$ dikueri paling besar $1-1/|C_e|\le(|C_e|-1)/2$. Hitung ganda memberi $\sum_{e\notin T}(|C_e|-1)=\sum_{f\in T}(|B_f|-1)\le r(\beta-1)$, dengan $B_f$ potongan fundamental. Jadi harapan kueri dalam paling banyak $r+r(\beta-1)/2=r(\beta+1)/2$. Sisi silang berbiaya sama pada algoritma dan sertifikat. $\square$

**Hubungan dengan teorema terbit.** Untuk biaya *sembarang* dan fungsi "graf terhubung", minterm adalah pohon merentang dan maksterm adalah ikatan. Hasil Cicalese dan Laber langsung memberi rasio $\max\{n-1,\beta\}$. Teorema 6 berbeda karena biayanya satuan, yang dipastikan adalah partisi, dan versi acaknya tajam. Penguji perlu menilai apakah perbedaan ini cukup. Teorema 6 sendirian kemungkinan **tidak** cukup untuk satu artikel.

## Dugaan Q.1 (kueri pada $k$ tetap). Gugur pada sesi 23.32

Dugaan semula: untuk setiap graf terhubung $G$ dan setiap $k$ ada algoritma deterministik berasio paling besar $\max\{2,\beta^\circ(G)\}$, dengan $\beta^\circ(G)$ banyak sisi terbanyak di antara dua himpunan titik terhubung yang saling lepas dan tidak menutup $V$.

**Contoh penyangkal.** Ambil tiga titik $s,s',z$, sebanyak $\beta$ sisi paralel $s$–$s'$ berselang $(0,2)$, satu sisi $f=s'z$ berselang $(1,3)$, dan $k=2$. Di sini $\beta^\circ=\beta$, tetapi rasionya $\beta+1$.

- Selama $f$ belum dikueri, lawan menjawab setiap sisi paralel dengan $1.9$.
- Bila $f$ dikueri saat masih ada sisi paralel yang belum dikueri, lawan menjawab $1.5$. Sisi paralel sisanya dijawab $1.9$, kecuali yang terakhir, yaitu $0.5$. Sertifikatnya satu sisi, karena $0.5<l_f=1$.
- Bila semua sisi paralel sudah dikueri, lawan menjawab $f=2.5$. Sertifikatnya $\{f\}$, karena $2.5$ melebihi semua batas atas sisi paralel.

Pada kedua cabang algoritma memakai $\beta+1$ kueri, sedangkan sertifikatnya berukuran $1$. Uji sesi 20.32 melewatkannya karena kisi $1/2$ hanya memberi satu nilai di dalam $(1,2)$, padahal lawan memerlukan dua.

## Teorema 7 (kueri pada $k$ tetap, rasio tepat). Terbukti, menunggu telaah sesi lain

**Parameter.** Untuk $2\le k\le n-1$, misalkan $\beta_k(G)$ banyak sisi terbanyak di antara dua bagian pada suatu partisi $V$ menjadi $k+1$ bagian terhubung.

*Untuk setiap graf terhubung $G$ dan $2\le k\le n-1$, rasio kompetitif deterministik terbaik untuk memastikan $k$-klaster, atas semua instance pada $G$ dengan biaya satuan, adalah tepat $\beta_k(G)+1$. Algoritmanya berjalan dalam waktu polinomial dan tidak perlu mengetahui $\beta_k(G)$.*

**Bentuk matroid.** Misalkan $N$ matroid tanpa loop dan $1\le r\le \mathrm{rank}(N)-1$. Yang dipastikan adalah flat $P^*$ yang direntang $r$ elemen pertama algoritma Kruskal. Rasio terbaiknya tepat $\beta_r(N)+1$ dengan
$$\beta_r(N)=\max\{|F'\setminus F|: F\subset F'\text{ flat},\ \mathrm{rank}\,F=r-1,\ \mathrm{rank}\,F'=r\}.$$
Kasus graf adalah $r=n-k$: flat berperingkat $n-k-1$ sama dengan partisi menjadi $k+1$ bagian terhubung. Elemen dengan bobot pasti ikut dihitung di sini, tetapi buktinya hanya memakai elemen tak pasti, sehingga batas per instance dapat lebih kecil.

### Batas bawah

Ambil $F\subset F'$ yang mencapai $\beta_r$ dan $f\notin F'$, yang ada karena $r<\mathrm{rank}(N)$. Elemen $F$ berbobot $0$, elemen $F'\setminus F$ berselang $(0,2)$, elemen $f$ berselang $(1,3)$, dan elemen lain berbobot $10$. Hasilnya $F'$ bila elemen teringan pada $(F'\setminus F)\cup\{f\}$ berada di $F'$, dan $\mathrm{cl}(F\cup f)\ne F'$ bila elemen itu $f$. Lawan di atas berlaku tanpa perubahan. $\square$

### Lema P1 (uji kepastian)

Pada suatu keadaan dengan batas kini $l,u$ (elemen terkueri memiliki $l=u=w$), misalkan $a$ bobot elemen ke-$r$ Kruskal menurut $u$ dan $b$ bobot elemen ke-$(r+1)$ menurut $l$. Seri dipecah menurut indeks. *Hasilnya pasti jika dan hanya jika $a<b$, atau $a=b$ dari dua elemen berbeda.*

**Bukti.** Menurut Teorema 5, hasil pasti jika dan hanya jika ada $\tau$ dengan $\mathrm{rank}\{u<\tau\}\ge r\ge\mathrm{rank}\{l<\tau\}$. Karena $\{u<\tau\}\subseteq\{l<\tau\}$, kedua himpunan itu merentang flat yang sama. Syarat pertama berarti $\tau>a$ dan syarat kedua berarti $\tau\le b$, dengan penyesuaian pada nilai seri. $\square$

Selama belum pasti, $b\le a$, dan $b=a$ hanya bila keduanya berasal dari satu elemen $e^*$ yang bobotnya sudah diketahui.

### Algoritma

Pada setiap putaran, selama hasil belum pasti:

1. $C$ = flat berperingkat $r-1$ dari $r-1$ elemen pertama Kruskal menurut $u$. $A$ = elemen yang mendahului elemen ke-$(r+1)$ Kruskal menurut $l$, sehingga $\mathrm{rank}\,A=r$ dan $l\le b$ pada $A$.
2. Pilih hiperbidang $H$ dari $\mathrm{cl}(A)$ yang memuat $A\cap C$. Hiperbidang ini ada karena $\mathrm{rank}(A\cap C)\le r-1$. Tetapkan $B=A\setminus H$.
3. Bila $B$ termuat dalam satu flat $C'=\mathrm{cl}(C\cup e)$ berperingkat $r$, pilih $f\notin C'$ dengan $l_f\le b$. Elemen ini ada karena $\{l\le b\}$ berperingkat sedikitnya $r+1$.
4. Kueri $B$, dan $f$ bila ada serta belum diketahui.

Pada graf, $C$ adalah $k+1$ komponen pertama menurut batas atas, $\mathrm{cl}(A)$ adalah $k$ komponen menurut batas bawah, $B$ adalah ikatan di dalam satu komponen itu, dan $f$ adalah sisi dari pasangan kelas $C$ yang lain.

**Sifat elemen yang dikueri.** $B\ne\varnothing$ karena $A$ merentang $\mathrm{cl}(A)$. Setiap $e\in B\cup\{f\}$ berada di luar $C$, sehingga $l_e\le b\le a\le u_e$. Elemen $B$ pasti belum dikueri, sebab $l_e=u_e$ memaksa $e=e^*$, sedangkan $e^*\notin A$. Dengan $F=H$ dan $F'=\mathrm{cl}(A)$ diperoleh $|B|\le\beta_r$. Jadi satu putaran memakai paling banyak $\beta_r+1$ kueri.

### Batas atas

Misalkan $Q$ sertifikat terkecil, $\tau^*$ ambangnya yang generik, dan $P^*$ hasilnya. Tulis $Q=Q_d\cup Q_s$, dengan $Q_d=Q\cap P^*$ (elemen dalam) dan $Q_s=Q\setminus P^*$ (elemen silang). Setiap elemen silang dengan batas bawah awal kurang dari $\tau^*$ berada di $Q_s$.

**Lema P2 (elemen dalam).** *Banyak elemen $e\in P^*$ yang tidak berada pada $\mathrm{cl}(M)$, dengan $M$ himpunan elemen berbatas atas awal kurang dari $\tau^*$, paling banyak $\beta_r|Q_d|$.* Setelah $Q$ dikueri, $P^*$ direntang oleh elemen berbatas atas kurang dari $\tau^*$. Lengkapi basis $M$ menjadi basis $P^*$ dengan himpunan $T\subseteq Q_d$. Setiap $e$ yang dimaksud mempunyai sirkuit fundamental yang memuat suatu $t\in T$. Jadi $e$ berada di luar hiperbidang $P^*$ yang direntang basis tanpa $t$. Untuk setiap $t$ ada paling banyak $\beta_r$ elemen seperti itu. $\square$

Karena $b$ tidak turun dan $a$ tidak naik, letak $\tau^*$ hanya dapat berpindah dari kasus tengah ke salah satu dari dua kasus lain, lalu menetap.

- **Tengah, $b<\tau^*<a$.** Semua elemen yang dikueri memenuhi $l<\tau^*<u$ dan berada di luar $C\supseteq\mathrm{cl}(M)$. Elemen silangnya berada di $Q_s$ dan elemen dalamnya dihitung oleh Lema P2.
- **Rendah, $\tau^*<b$ (atau $\tau^*<w_{e^*}$ bila $a=b$).** Elemen yang berbatas bawah kini kurang dari $\tau^*$ termuat di $A$, dan peringkat $A$ adalah $r$, sehingga $P^*=\mathrm{cl}(A)$. Seluruh $B$ adalah elemen dalam di luar $C\supseteq\mathrm{cl}(M)$, sehingga dihitung oleh Lema P2. Elemen berbobot kurang dari $\tau^*$ yang merentang $P^*$ semuanya berada di $A$, dan salah satunya di luar $H$, yaitu di $B$. Elemen itu belum dikueri dan $u\ge a>\tau^*$, sehingga ia anggota $Q_d$. Jadi setiap putaran memuat anggota baru $Q_d$, dan paling banyak satu kueri, yaitu $f$, tidak dihitung oleh Lema P2 atau $Q_s$.
- **Tinggi, $\tau^*>a$ (atau $\tau^*>w_{e^*}$ bila $a=b$).** Elemen $C$ pasti ringan, sehingga $C\subset P^*$. Semua elemen di luar $P^*$ dengan $l\le b$ berada di $Q_s$ bila belum dikueri. Bila $B$ tidak termuat dalam satu flat $C'$, sebagian $B$ berada di luar $P^*$. Bila $B\subseteq C'\ne P^*$, seluruh $B$ berada di luar $P^*$. Bila $C'=P^*$, maka $f\notin P^*$. Kasus terakhir tidak terjadi bila $f=e^*$, sebab $e^*$ pasti ringan dan berada di $P^*$. Jadi setiap putaran memuat anggota baru $Q_s$, dengan biaya paling banyak $\beta_r+1$.

**Penjumlahan.** Bila $\tau^*$ tidak pernah masuk kasus tinggi, banyak kueri paling besar $|Q_s|+\beta_r|Q_d|+|Q_d|$. Bila masuk kasus tinggi, misalkan $Q_s^1$ anggota $Q_s$ yang dikueri sebelumnya dan $Q_s^2$ sesudahnya. Banyak kueri paling besar $|Q_s^1|+\beta_r|Q_d|+(\beta_r+1)|Q_s^2|$. Keduanya tidak melebihi $(\beta_r+1)|Q|$. $\square$

### Akibat

- $\beta_k(G)=1$ jika dan hanya jika panjang siklus terpendek $G$ (sisi paralel dihitung sebagai siklus sepanjang $2$) sedikitnya $n-k+2$. Hanya pada kasus itu rasionya $2$. Pohon dan siklus termasuk. Bagian ini **tidak baru**: matroidnya menjadi seragam setelah dipotong pada peringkat $n-k+1$, dan rasio 2 mengikuti hasil Erlebach, Hoffmann, dan Kammer.
- Untuk ruang vektor lengkap atas $\mathbb F_q$ tanpa vektor nol, $\beta_r=q^r-q^{r-1}$. Untuk geometri proyektif, $\beta_r=q^{r-1}$.
- Untuk himpunan sisi, rasio basis matroid paling besar 2 pada semua matroid. Untuk partisi, rasionya bergantung pada struktur matroidnya dan dapat sebesar apa pun.

### Rasio pada $OPT$ besar. Hanya teruji secara komputasi

Batas bawah di atas memakai $OPT=1$. Pada $m$ berkas saling lepas berukuran $\beta$ dengan selang $(0,2)$ dan $m$ sisi berselang $(1,3)$, permainan eksak memberi rasio $\beta+1$ untuk $(m,\beta)\in\{(1,1),(2,1),(3,1),(2,2)\}$, dengan selisih kueri terhadap $\beta\,OPT$ sebesar $m$. **Dugaan Q.2:** rasio $\beta+1$ tetap tercapai pada $OPT=m$ untuk setiap $m$ dan $\beta$, dan banyak kueri terbaik pada $G$ paling besar $\beta_k\,OPT+\min\{n-k,k-1\}$.

## Hasil Uji

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `struktur_partisi.py 1 400` | Teorema 1, 2, dan syarat Steiner untuk $|T|\le3$; $n\le5$, $|E|\le7$, dibandingkan dengan semua urutan bobot | 1593 kasus, 0 penyimpangan |
| `periksa_radius_dan_acak.py` | Teorema 4 dengan $n\le6$, toleransi $1/8$ | 11033 kasus, 0 penyimpangan |
| `periksa_radius_dan_acak.py` | Batas atas acak Teorema 6, eksak atas semua urutan, $n\le4$, $|E|\le6$ | 6026 kasus, 0 penyimpangan; nilai $(\beta+1)/2$ tercapai untuk $\beta=1,\dots,6$ |
| `permainan_kueri.py 1 3000 4` | Rasio minimaks eksak untuk $k$ tetap | Rasio di bawah $\beta$ muncul untuk $\beta\ge4$, sehingga $\beta$ diganti $\beta^\circ$ |
| `cari_penyangkal.py` | Batas $\max\{2,\beta\}$, 4 atau 5 sisi tak pasti, $\beta\in\{2,3\}$ | 106869 kasus, tidak ada contoh penyangkal |
| `uji_beta_terbatas.py` | Dugaan Q.1 pada graf dengan $\beta^\circ<\beta$, termasuk $K_4$ | 169882 kasus, tidak ada contoh penyangkal; nilai 2 dan 3 tercapai |
| `minimaks_halus.c`, mode `lawan` | Contoh penyangkal Q.1 untuk $\beta=1,\dots,5$ | Rasio eksak $\beta+1$ bila tiap sel memuat 2 atau 3 nilai; hanya $2$ bila memuat 1 nilai |
| `minimaks_halus.c`, mode `acak` | Batas $\beta_k+1$; $n\le6$, 4 sampai 7 sisi tak pasti, 2 nilai per sel | sekitar 3.2 juta kasus termasuk yang trivial, 0 pelanggaran; nilai 2, 3, dan 4 tercapai untuk $\beta_k=1,2,3$ |
| `pembanding_minimaks.py` (langsung dari definisi) | Kebenaran `minimaks_halus.c` | 400 instance kecil (47 tak trivial), 0 perbedaan |
| `algoritma_ikatan.py` | Algoritma Teorema 7 pada graf, $n\le7$, bobot acak dan lawan acak; klaim pada tiga kasus ikut diperiksa per putaran | 464447 instance tak trivial, 0 pelanggaran; $\beta_k+1$ tercapai untuk $\beta_k\le7$ |
| `algoritma_matroid.py` | Teorema 7 pada matroid biner dan potongannya, paling banyak 10 elemen | 540274 instance tak trivial, 0 pelanggaran; $\beta_r+1$ tercapai untuk $\beta_r\le7$ |

Tiga baris terkait Q.1 di atas berasal dari sesi 20.32 dan tidak sah sebagai dukungan, karena kisinya terlalu kasar. Batas uji lama Q.1: $n\le5$, paling banyak 5 sisi tak pasti, ujung selang bulat pada $[0,3]$, dan nilai kueri kelipatan $1/2$. Kisi ini membatasi lawan, sehingga rasio sejatinya dapat lebih besar. Kasus dihitung dengan pengulangan. Pencarian dibatasi waktu, sehingga banyak kasus dapat berbeda bila dijalankan ulang.

## Hal yang Gagal

- Dugaan awal bahwa rasio 2 dari basis matroid berlaku juga untuk klaster **gugur**. Tiga sisi paralel sudah memberi rasio 3.
- Dugaan bahwa $\beta(G)$ adalah nilai yang tepat pada $k$ tetap **gugur**. Ikatan yang menutup $V$ tidak menyisakan klaster lain. Penggantinya $\beta^\circ$.
- Percobaan pohon dengan lima sisi tak pasti tidak menghasilkan kasus karena pembangkitnya dibatasi $n\le5$.
- Galat pencuplikan urutan acak semula tampak melampaui $(\beta+1)/2$. Perhitungan eksak menunjukkan tidak ada pelanggaran.

- Dugaan Q.1 **gugur**; lihat contoh penyangkalnya. Pelajarannya: uji lawan pada selang memerlukan sedikitnya dua nilai per sel.
- Rumus uji kepastian yang pertama memakai $a\le b$ tanpa syarat. Rumus itu salah bila $a$ dan $b$ berasal dari satu elemen yang sudah diketahui. Kasus $a=b$ yang sama sempat terlewat pada algoritma dan tertangkap oleh pernyataan uji.
- Himpunan $B\cup\{f\}$ bukan himpunan saksi pada kasus tengah. Bukti berbasis himpunan saksi biasa gagal di sini, sehingga dipakai penghitungan global Lema P2.

## Kemungkinan Kontribusi

- **Utama:** Teorema 7, yaitu rasio tepat $\beta_r+1$ untuk memastikan flat Kruskal pada setiap matroid, dengan klaster single linkage sebagai kasus graf. Hasil ini kontras dengan rasio 2 untuk basis.
- **Minimum:** Teorema 1 sampai 6, yaitu struktur partisi, batas polinomial dan NP-lengkap, serta rasio tajam pada ambang tetap.
- **Tambahan:** derajat kemungkinan dan keperluan keanggotaan klaster pada graf fuzzy, serta uji pada segmentasi citra.

## Rencana

1. Sesi lain menelaah bukti Teorema 7 baris demi baris, terutama kasus rendah dan penjumlahan akhir. **Keputusan:** bila ada celah yang tidak dapat ditutup, batas atas diturunkan menjadi $2\beta_k$ atau dibatasi pada kelas graf tertentu.
2. Baca Cicalese dan Laber secara lengkap serta cari pendahulu dengan istilah *flat*, *span*, *truncation*, dan *cocircuit*.
3. Buktikan atau patahkan Dugaan Q.2 (rasio pada $OPT$ besar dan suku tambahan $\min\{n-k,k-1\}$).
4. Selidiki versi acak. Dugaan lama $\max\{3/2,(\beta^\circ+1)/2\}$ harus dirumuskan ulang memakai $\beta_k$. Langkah pertamanya menghitung nilai permainan acak pada contoh penyangkal Q.1.
5. Tentukan kompleksitas menghitung $\beta_k(G)$ dan batasnya pada graf citra. Pada graf planar sederhana, periksa apakah $\beta_k$ tetap besar akibat pengerutan daerah.
6. Uji algoritma pada graf citra dan data klaster baku. Pembandingnya algoritma pohon merentang minimum berasio 2 yang berhenti begitu partisi pasti, dengan anggaran kueri sama. Kasus kekalahan dilaporkan.
7. Susun naskah.

**Jalan mundur:** bila Teorema 7 bercelah, versi ambang tetap (Teorema 6), batas bawah $\beta_k+1$, dan Teorema 1 sampai 5 ditulis bersama perlakuan fuzzy.

## Risiko

- Teorema 2 dan 3 mudah setelah Teorema 1. Penelaah dapat menganggapnya ringan bila Teorema 7 tidak bertahan.
- Nilai $\beta_k$ dapat besar pada graf padat, sehingga jaminan kasus terburuk lemah untuk data nyata. Batas per instance dan uji pada citra perlu menjawab hal ini.
- Biaya kueri tak seragam belum dicakup.
- Pendahulu pada bidang evaluasi fungsi Boolean mungkin mencakup lebih banyak daripada yang terbaca.

## Hasil Telaah Sesi 23.32

- Titik (a): Teorema 6 tidak mengikuti rasio ekstremal Cicalese dan Laber, sebab rasio itu untuk biaya sembarang dan bernilai $\max\{n-1,\beta\}$. Namun batas bawah Teorema 6 sederhana, sehingga teorema itu diposisikan sebagai pendukung.
- Titik (b): kisi yang lebih halus mematahkan Q.1.
- Titik (c): kasus $c(\{l<\tau\})>k$ hanya muncul akibat nilai seri dan hilang setelah seri dipecah menurut indeks.
- Gagasan **tidak gugur**. Pernyataan utamanya diganti Teorema 7, yang lebih kuat dan berlaku pada setiap matroid. Karena teorema itu baru disusun pada sesi ini, tahapnya belum dapat dinaikkan ke Matang.

## Langkah Berikutnya

Sesi lain menelaah Teorema 7. Titik serang yang disarankan: (a) klaim bahwa $\tau^*$ hanya berpindah satu kali; (b) kasus rendah, yaitu apakah $f$ satu-satunya kueri yang tidak terhitung; (c) kasus $a=b$; (d) apakah hasilnya mengikuti kerangka himpunan termurah atau hasil pada matroid terpotong. Bila lolos, periksa gerbang kematangan pada kurasi.
