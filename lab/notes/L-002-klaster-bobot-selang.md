# L-002: Klaster Single Linkage pada Graf dengan Bobot Selang

- **Asal:** PB-028 (segmentasi citra dengan pohon merentang minimum)
- **Bidang:** optimasi pada graf, algoritma, graf fuzzy
- **Tahap:** Tampil sebagai PB-028-A01 (Teorema 1 sampai 9, Proposisi 10, Teorema 12, Akibat 13, dan Proposisi 14 lolos telaah; Proposisi 11 menunggu telaah)
- **Sesi:** 2026-12-23 pukul 20.32 WIB; 2026-12-23 pukul 23.32 WIB (penguji); 2026-12-24 pukul 02.32 WIB (penguji kedua); 2026-12-24 pukul 05.32 WIB (kurasi); 2026-12-25 pukul 07.00 WIB (pembacaan Cicalese dan Laber); 2026-12-25 pukul 11.32 WIB (penyusun Teorema 12); 2026-12-25 pukul 14.32 WIB (penguji Teorema 12); 2026-12-25 pukul 23.32 WIB (penguji Proposisi 14)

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

Dibuka pada sesi 2026-12-24 pukul 02.32 (dibaca lewat ringkasan halaman, sebagian terpotong):

- [Uncertainty Exploration: Algorithms, Competitive Analysis, and Computational Experiments (disertasi, CWI)](https://ir.cwi.nl/pub/28413/28413D.pdf): merangkum nilai ke-$k$ ($OPT+k$), himpunan termurah ($d\cdot OPT+d$), dan rasio 2 yang mencirikan basis matroid di antara sistem himpunan. Klaster, komponen, dan flat tidak ditemukan pada bagian yang terbaca (sekitar seperempat naskah).
- [Round-Competitive Algorithms for Uncertainty Problems with Parallel Queries](https://ar5iv.labs.arxiv.org/html/2101.05032): pengurutan, minimum, dan seleksi, dihitung dalam putaran. Struktur graf atau matroid tidak ditemukan pada bagian yang terbaca.
- [Stochastic Minimum Spanning Tree Identification with Binary Weights (2026)](https://arxiv.org/pdf/2610.40844): memastikan pohon merentang minimum pada bobot biner acak. Ikatan dipakai sebagai batas bawah pada satu lema, bukan sebagai rasio, dan partisi tidak dipastikan.
- [Active Clustering: Robust and Efficient Hierarchical Clustering using Adaptively Selected Similarities](https://arxiv.org/pdf/1102.3887): $O(N\log N)$ kueri bila klasternya terpisah tegas. Tidak ada selang bobot atau perbandingan dengan sertifikat.
- [Almost Asymptotically Optimal Active Clustering Through Pairwise Observations (2026)](https://arxiv.org/pdf/2602.05690): jawaban Bernoulli dan batas asimtotik, bukan rasio kompetitif.
- [Computing the Largest Bond and the Maximum Connected Cut of a Graph](https://arxiv.org/abs/2007.04513), dibuka ulang: NP-sukar pada graf planar bipartit dan graf split, serta tidak dapat dihampiri dengan faktor konstan kecuali P = NP.

Tidak terbaca pada sesi ini: naskah lengkap Cicalese dan Laber (SODA 2006), karena alamat naskahnya tidak dapat dibuka dan [halaman katalognya](https://pub.uni-bielefeld.de/record/2499677) tidak memuat abstrak; serta [The minimum cost query problem on matroids with uncertainty areas](https://arxiv.org/html/1904.11668.pdf), karena layanan pengambil halaman sedang dibatasi pada dua percobaan. Keduanya perlu dibaca sebelum naskah ditulis.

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

## Teorema 7 (kueri pada $k$ tetap, rasio tepat). Terbukti, lolos telaah sesi 2026-12-24 pukul 02.32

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

**Aturan seri (diperjelas pada sesi 02.32).** Pada nilai yang sama, urutannya adalah batas atas elemen yang belum dikueri, lalu bobot yang sudah diketahui, lalu batas bawah elemen yang belum dikueri. Indeks hanya memecah seri di dalam jenis yang sama. Aturan ini setara dengan mengganti $(l,u)$ oleh $(l+\varepsilon,u-\varepsilon)$. Penggantian itu tidak menambah $OPT$, karena sertifikat tetap sah pada selang yang lebih sempit. Seri antara bobot yang diketahui dan ujung selang sudah dikecualikan oleh ketentuan generik. Tanpa pengecualian itu Lema P1 dapat keliru: elemen terkueri dengan $w=a$ dan elemen lain dengan $l=a$ memberi "$a=b$ dari dua elemen berbeda", padahal hasilnya belum tentu pasti. Kode memakai ujung selang yang digeser sedikit, sehingga ujinya tidak terpengaruh.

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
- **Rendah, $\tau^*<b$ (atau $\tau^*<w_{e^*}$ bila $a=b$).** Elemen yang berbatas bawah kini kurang dari $\tau^*$ termuat di $A$, dan peringkat $A$ adalah $r$, sehingga $P^*=\mathrm{cl}(A)$. Seluruh $B$ adalah elemen dalam di luar $C\supseteq\mathrm{cl}(M)$, sehingga dihitung oleh Lema P2. Setelah $Q$ dikueri, $P^*$ direntang oleh elemen berbatas atas kurang dari $\tau^*$. Semua elemen itu berbobot kurang dari $\tau^*$, sehingga berada di $A$, dan salah satunya di luar $H$, yaitu di $B$. Algoritma belum mengueri elemen itu, sehingga batas atas awalnya $\ge a>\tau^*$. Batas atasnya hanya dapat turun ke bawah $\tau^*$ karena ia dikueri oleh $Q$. Jadi ia anggota $Q_d$. Jadi setiap putaran memuat anggota baru $Q_d$, dan paling banyak satu kueri, yaitu $f$, tidak dihitung oleh Lema P2 atau $Q_s$.
- **Tinggi, $\tau^*>a$ (atau $\tau^*>w_{e^*}$ bila $a=b$).** Elemen $C$ pasti ringan, sehingga $C\subset P^*$. Semua elemen di luar $P^*$ dengan $l\le b$ berada di $Q_s$ bila belum dikueri. Bila $B$ tidak termuat dalam satu flat $C'$, sebagian $B$ berada di luar $P^*$. Bila $B\subseteq C'\ne P^*$, seluruh $B$ berada di luar $P^*$. Bila $C'=P^*$, maka $f\notin P^*$. Kasus terakhir tidak terjadi bila $f=e^*$, sebab $e^*$ pasti ringan dan berada di $P^*$. Jadi setiap putaran memuat anggota baru $Q_s$, dengan biaya paling banyak $\beta_r+1$.

**Penjumlahan.** Bila $\tau^*$ tidak pernah masuk kasus tinggi, banyak kueri paling besar $|Q_s|+\beta_r|Q_d|+|Q_d|$. Bila masuk kasus tinggi, misalkan $Q_s^1$ anggota $Q_s$ yang dikueri sebelumnya dan $Q_s^2$ sesudahnya. Banyak kueri paling besar $|Q_s^1|+\beta_r|Q_d|+(\beta_r+1)|Q_s^2|$. Keduanya tidak melebihi $(\beta_r+1)|Q|$. $\square$

### Akibat

- $\beta_k(G)=1$ jika dan hanya jika panjang siklus terpendek $G$ (sisi paralel dihitung sebagai siklus sepanjang $2$) sedikitnya $n-k+2$. Hanya pada kasus itu rasionya $2$. Pohon dan siklus termasuk. Bagian ini **tidak baru**: matroidnya menjadi seragam setelah dipotong pada peringkat $n-k+1$, dan rasio 2 mengikuti hasil Erlebach, Hoffmann, dan Kammer.
- Untuk ruang vektor lengkap atas $\mathbb F_q$ tanpa vektor nol, $\beta_r=q^r-q^{r-1}$. Untuk geometri proyektif, $\beta_r=q^{r-1}$.
- Untuk himpunan sisi, rasio basis matroid paling besar 2 pada semua matroid. Untuk partisi, rasionya bergantung pada struktur matroidnya dan dapat sebesar apa pun.

### Rasio pada $OPT$ besar: Dugaan Q.2 selesai pada sesi 2026-12-24 pukul 02.32

Dugaan Q.2 semula terdiri atas dua bagian. Bagian pertama, yaitu rasio $\beta+1$ tetap tercapai pada $OPT=m$ untuk setiap $m$ dan $\beta$, **terbukti** (Teorema 9). Bagian kedua, yaitu batas $\beta_k\,OPT+\min\{n-k,k-1\}$, **gugur**.

**Contoh penyangkal bagian kedua.** Ambil lintasan $0,1,2,3$ dengan $n=4$ dan $k=2$. Pasangan $01$ dan $12$ masing-masing dihubungkan dua sisi berselang $(0,2)$, dan pasangan $23$ dihubungkan dua sisi berselang $(1,3)$. Di sini $\beta_2=2$ dan $\min\{n-k,k-1\}=1$. Permainan eksak memberi selisih kueri terhadap $\beta\,OPT$ sebesar $2$. Teorema 9 memberi strategi lawannya untuk $OPT=2$: enam kueri, sedangkan batas itu hanya membolehkan lima.

## Teorema 8 (batas atas yang peka terhadap $OPT$). Terbukti, lolos telaah sesi 2026-12-24 pukul 05.32

*Algoritma Teorema 7 memakai paling banyak*
$$OPT+\beta_r(N)\cdot\min\{OPT,\,r\}$$
*kueri. Untuk graf, $r=n-k$ dan $\beta_r=\beta_k(G)$.*

**Lema 8a.** *$\beta_i(N)\le\beta_{i+1}(N)$ untuk $1\le i<\mathrm{rank}(N)$. Akibatnya setiap flat berperingkat $r$ memuat paling banyak $r\beta_r$ elemen.* Ambil $F\subset F'$ yang mencapai $\beta_i$ dan $x\notin F'$. Bila $e\in F'\setminus F$ berada di $\mathrm{cl}(F\cup x)$, sifat pertukaran memberi $x\in\mathrm{cl}(F\cup e)=F'$, suatu kontradiksi. Jadi $F'\setminus F\subseteq\mathrm{cl}(F'\cup x)\setminus\mathrm{cl}(F\cup x)$, dan kedua flat itu berperingkat $i+1$ dan $i$. Untuk akibatnya, jumlahkan sepanjang rantai flat $\varnothing=F_0\subset F_1\subset\dots\subset F_r$. $\square$

**Bukti Teorema 8.** Pakai $Q_d$, $Q_s$, $T$, dan ketiga kasus pada bukti Teorema 7.

- *Tanpa kasus tinggi.* Banyak kueri paling besar $|Q_s|+\beta_r|T|+|Q_d|$. Karena $T\subseteq Q_d$ bebas linear di dalam flat berperingkat $r$, berlaku $|T|\le\min\{OPT,r\}$.
- *Dengan kasus tinggi.* Kasus rendah tidak pernah terjadi, sehingga setiap elemen silang yang dikueri berada di $Q_s$. Elemen dalam yang dikueri paling banyak $|P^*|\le r\beta_r$ menurut Lema 8a. Jadi banyak kueri paling besar $OPT+r\beta_r$. Teorema 7 memberi $(1+\beta_r)OPT$. Ambil yang lebih kecil. $\square$

Untuk matroid seragam $\beta_r=1$, sehingga batasnya $OPT+\min\{OPT,r\}$. Bentuk ini sejalan dengan batas $OPT+k$ yang sudah dikenal untuk nilai ke-$k$. Bagian yang baru adalah faktor struktur $\beta_r$. Bila $OPT$ jauh lebih besar daripada $r\beta_r$, rasionya mendekati $1$.

## Teorema 9 (ketajaman). Terbukti, lolos telaah sesi 2026-12-24 pukul 05.32

*Untuk setiap $r,\beta,p\ge1$, ambil lintasan dengan $r$ berkas yang masing-masing berisi $\beta$ sisi sejajar berselang $(0,2)$, disambung $p$ sisi tunggal berselang $(1,3)$. Jadi $n=r+p+1$, $k=p+1$, $n-k=r$, dan $\beta_k=\beta$. Lawan dapat memaksa setiap algoritma deterministik mengueri semua $r\beta+p$ sisi, dengan $OPT\in\{r,p\}$.*

**Strategi lawan.** Di bawah ini "terakhir" berarti terakhir di dalam berkasnya atau di antara sisi tunggal.

- Sisi berkas yang bukan terakhir dijawab $1.9$. Sisi terakhir suatu berkas dijawab $0.5$, kecuali bila semua berkas lain sudah habis dan masih ada sisi tunggal; pada keadaan itu jawabannya $1.9$.
- Sisi tunggal dijawab $2.5$. Sisi tunggal terakhir dijawab $1.5$ bila masih ada berkas yang belum habis, dan $2.5$ bila semua berkas sudah habis.

**Bukti.** Selama ada berkas dan sisi tunggal yang sama-sama belum habis, keduanya dapat saling mendahului, sehingga hasil belum pasti. Ada dua akhir.

- *Berkas habis lebih dulu.* Berkas terakhir bernilai minimum $1.9$, dan setiap sisi tunggal yang belum dikueri masih mungkin kurang dari $1.9$. Jadi semuanya harus dikueri. Pada akhirnya semua sisi tunggal bernilai $2.5$ dan melebihi semua batas atas berkas. Sertifikat terkecilnya adalah $p$ sisi tunggal itu.
- *Sisi tunggal habis lebih dulu.* Ada sisi tunggal bernilai $1.5$, sedangkan setiap berkas yang belum habis hanya memiliki jawaban $1.9$ dan sisa berselang $(0,2)$. Jadi setiap berkas harus dihabiskan. Pada akhirnya setiap berkas memuat satu sisi bernilai $0.5<1$. Sertifikat terkecilnya memuat satu sisi per berkas, yaitu $r$. $\square$

**Akibat.** Untuk $p=r=m$ rasionya tepat $\beta+1$ dengan $OPT=m$. Jadi rasio $\beta_k+1$ bukan gejala pada $OPT=1$ saja. Untuk $p\ge r$, akhir pertama memberi tepat $OPT+\beta r$, sama dengan batas Teorema 8. Untuk $p>r$, akhir kedua memakai lebih banyak kueri daripada batas itu, sehingga algoritma Teorema 7 tidak pernah sampai ke sana. Strategi yang sama berlaku bila sisi tunggal dibuat sejajar ($k=2$) dengan $p\le\beta$, dan inilah yang menggugurkan suku $\min\{n-k,k-1\}$.

## Proposisi 10 (kesukaran menghitung $\beta_k$). Terbukti, lolos telaah sesi 2026-12-24 pukul 05.32

*Untuk setiap $k\ge2$ tetap, menghitung $\beta_k(G)$ NP-sukar, termasuk pada graf planar bipartit, dan tidak dapat dihampiri dengan faktor konstan kecuali P = NP.*

**Bukti.** Dari graf terhubung $G$ dengan sedikitnya satu sisi, bentuk $G'$ dengan menambah $k-1$ daun. Dua sisi ikatan terbesar $G$ bersama $k-1$ daun sebagai bagian tunggal memberi $\beta_k(G')\ge\beta(G)$. Sebaliknya, ambil partisi $G'$ menjadi $k+1$ bagian terhubung. Karena hanya ada $k-1$ daun, sedikitnya dua bagian memuat titik $G$, dan pembatasannya pada $G$ tetap terhubung. Bila dua bagian terpilih sama-sama memuat titik $G$, gabungkan bagian lain satu per satu ke salah satunya; banyak sisi di antara keduanya tidak berkurang dan hasilnya ikatan $G$. Bila salah satunya hanya daun, paling banyak ada satu sisi. Jadi $\beta_k(G')=\beta(G)$. Penambahan daun mempertahankan sifat planar dan bipartit. Kesukaran ikatan terbesar diambil dari artikel yang dibuka di atas. $\square$

Algoritma Teorema 7 tidak memerlukan nilai $\beta_k$, sehingga kesukaran ini hanya mengenai penghitungan jaminannya.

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
| `algoritma_ikatan.py` (syarat Teorema 8), benih 11 sampai 13 | Kueri $\le OPT+\beta_k\min\{OPT,n-k\}$, $n\le7$ | 454386 instance tak trivial, 0 pelanggaran |
| `algoritma_matroid.py` (syarat Teorema 8), benih 11 sampai 13 | Kueri $\le OPT+\beta_r\min\{OPT,r\}$, paling banyak 10 elemen | 663488 instance tak trivial, 0 pelanggaran |
| `minimaks_halus.c` dengan `ADD=2` | Nilai permainan eksak kueri $-\,OPT-\beta_k\min\{OPT,n-k\}$; $n\le7$, 4 sampai 7 sisi tak pasti, 2 nilai per sel | sekitar 1.8 juta kasus tak trivial (dengan pengulangan), tidak ada nilai positif; nilai $0$ tercapai |
| `minimaks_halus.c`, mode `satu`, `ADD=1` | Contoh penyangkal bagian kedua Q.2 | selisih $2$, melebihi $\min\{n-k,k-1\}=1$ |
| `lawan_teorema9.py 1 600` | Strategi lawan Teorema 9, $r,\beta\le4$, $p\le5$, paling banyak 16 sisi; semua urutan bila sisinya paling banyak 6, selain itu 600 urutan acak | 71320 urutan, 0 pelanggaran |
| `reduksi_beta_k.py` | Proposisi 10 untuk $k=2,3$, $G$ berorde 3 sampai 5 | 300 graf, 0 penyimpangan |

Tiga baris terkait Q.1 di atas berasal dari sesi 20.32 dan tidak sah sebagai dukungan, karena kisinya terlalu kasar. Batas uji lama Q.1: $n\le5$, paling banyak 5 sisi tak pasti, ujung selang bulat pada $[0,3]$, dan nilai kueri kelipatan $1/2$. Kisi ini membatasi lawan, sehingga rasio sejatinya dapat lebih besar. Kasus dihitung dengan pengulangan. Pencarian dibatasi waktu, sehingga banyak kasus dapat berbeda bila dijalankan ulang.

## Hal yang Gagal

- Dugaan awal bahwa rasio 2 dari basis matroid berlaku juga untuk klaster **gugur**. Tiga sisi paralel sudah memberi rasio 3.
- Dugaan bahwa $\beta(G)$ adalah nilai yang tepat pada $k$ tetap **gugur**. Ikatan yang menutup $V$ tidak menyisakan klaster lain. Penggantinya $\beta^\circ$.
- Percobaan pohon dengan lima sisi tak pasti tidak menghasilkan kasus karena pembangkitnya dibatasi $n\le5$.
- Galat pencuplikan urutan acak semula tampak melampaui $(\beta+1)/2$. Perhitungan eksak menunjukkan tidak ada pelanggaran.

- Dugaan Q.1 **gugur**; lihat contoh penyangkalnya. Pelajarannya: uji lawan pada selang memerlukan sedikitnya dua nilai per sel.
- Rumus uji kepastian yang pertama memakai $a\le b$ tanpa syarat. Rumus itu salah bila $a$ dan $b$ berasal dari satu elemen yang sudah diketahui. Kasus $a=b$ yang sama sempat terlewat pada algoritma dan tertangkap oleh pernyataan uji.
- Bagian kedua Dugaan Q.2 **gugur**: suku $\min\{n-k,k-1\}$ keliru karena banyak kelas silang tidak membatasi banyak sisi silang.
- Himpunan $B\cup\{f\}$ bukan himpunan saksi pada kasus tengah. Bukti berbasis himpunan saksi biasa gagal di sini, sehingga dipakai penghitungan global Lema P2.

## Kemungkinan Kontribusi

- **Utama:** Teorema 7, yaitu rasio tepat $\beta_r+1$ untuk memastikan flat Kruskal pada setiap matroid, dengan klaster single linkage sebagai kasus graf. Hasil ini kontras dengan rasio 2 untuk basis. Teorema 8 dan 9 menambahkan batas $OPT+\beta_r\min\{OPT,r\}$ yang tajam.
- **Minimum:** Teorema 1 sampai 6, yaitu struktur partisi, batas polinomial dan NP-lengkap, serta rasio tajam pada ambang tetap.
- **Tambahan:** derajat kemungkinan dan keperluan keanggotaan klaster pada graf fuzzy, serta uji pada segmentasi citra.

## Rencana

1. Telaah Teorema 8, Teorema 9, dan Proposisi 10 pada sesi lain. Selesai pada sesi 2026-12-24 pukul 05.32.
2. Baca Cicalese dan Laber serta artikel biaya kueri pada matroid secara lengkap. **Keputusan:** bila salah satunya memuat kepastian flat, kontribusi digeser ke Teorema 8 dan 9.
3. Rapikan pembuktian dalam bahasa matroid, lalu turunkan kasus graf dan bobot fuzzy sebagai akibat.
4. Selidiki versi acak. Dugaan lama $\max\{3/2,(\beta^\circ+1)/2\}$ harus dirumuskan ulang memakai $\beta_k$. Langkah pertamanya menghitung nilai permainan acak pada contoh penyangkal Q.1.
5. Cari batas per instance yang dapat dihitung, karena $\beta_k$ NP-sukar (Proposisi 10) dan dapat besar walaupun grafnya planar.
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

## Hasil Telaah Sesi 2026-12-24 Pukul 02.32

Bukti Teorema 7 ditelaah baris demi baris oleh sesi yang tidak menyusunnya.

- Titik (a), perpindahan $\tau^*$: benar. Nilai $b$ tidak turun, $a$ tidak naik, dan $\tau^*<b$ serta $\tau^*>a$ tidak dapat terjadi bersamaan selama $b\le a$.
- Titik (b), kasus rendah: benar, tetapi alasan keanggotaan $Q_d$ kurang tepat. Elemen berbobot kurang dari $\tau^*$ belum tentu dikueri oleh $Q$; yang harus dipakai adalah elemen perentang setelah $Q$ dikueri. Kalimatnya sudah diperbaiki.
- Titik (c), kasus $a=b$: benar setelah aturan seri diperjelas pada Lema P1.
- Titik (d), pendahulu: kerangka himpunan termurah memastikan himpunan, bukan rentangannya. Bila basis dipakai sebagai himpunannya, batasnya $r\cdot OPT+r$ terhadap sertifikat **basis**, sedangkan sertifikat flat dapat jauh lebih kecil. Jadi Teorema 7 tidak mengikutinya. Pencarian ulang dengan istilah *flat*, *span*, *truncation*, *cocircuit*, *maximum spacing*, dan *active clustering* tidak menemukan pendahulu.
- Batas bawah: benar untuk setiap $N$ tanpa loop dan $1\le r\le\mathrm{rank}(N)-1$.

**Penilaian terhadap gerbang.** Gagasan sudah melewati tiga sesi, dan teorema utamanya ditelaah oleh sesi yang berbeda dari penyusunnya. Contoh $\beta_k$ yang besar pada graf padat membatasi nilai terapannya, tetapi hasil matroidnya berdiri sendiri. Tahapnya dinaikkan ke **Matang**. Kurasi perlu menimbang dua sumber yang belum terbaca.

## Hasil Telaah dan Kurasi Sesi 2026-12-24 Pukul 05.32

Sesi ini tidak menyusun hasil yang ditelaah.

- **Teorema 7** dibaca ulang secara mandiri dan tetap benar. Pada kasus tinggi, bila $f$ sudah diketahui, maka $w_f=l_f\le b\le a\le u_f=w_f$, sehingga $f=e^*$. Ini membenarkan pernyataan bahwa hanya $e^*$ yang perlu dikecualikan.
- **Teorema 8** benar. Lema 8a hanya memerlukan $x\notin F'$, yang ada karena $i<\mathrm{rank}(N)$. Kasus tinggi tidak pernah didahului kasus rendah: $b$ tidak turun, sehingga $\tau^*<b$ menetap.
- **Teorema 9** benar. Selama satu berkas dan satu sisi tunggal belum habis, berkas itu masih dapat bernilai dekat $0$ atau $1.9$, sedangkan sisi tunggal dapat kurang dari $1.9$. Jadi hasilnya belum pasti. Minimalitas sertifikat juga diperiksa: pada akhir pertama perlu $\tau\ge1.9$, sehingga semua $p$ sisi silang wajib dikueri; pada akhir kedua setiap berkas berbatas atas awal $2$ sehingga memerlukan sedikitnya satu kueri.
- **Proposisi 10** benar. Daun yang tidak menjadi bagian tunggal harus sebagian dengan tetangganya, sehingga tidak menambah sisi di antara dua bagian.

### Sumber yang dibuka

- [Merino dan Soto, The minimum cost query problem on matroids with uncertainty areas](https://ar5iv.labs.arxiv.org/html/1904.11668): yang dipastikan adalah basis, dengan himpunan kueri yang ditetapkan sekaligus. Flat, klaster, dan pemotongan matroid tidak ditemukan pada sekitar $40\%$ naskah yang terbaca (sampai Akibat 3.15).
- [Query strategies for priced information, revisited](https://arxiv.org/pdf/2010.11381): biaya harapan untuk fungsi Boolean. Matroid, keterhubungan, dan partisi tidak dibahas.
- [Competitive evaluation of threshold functions in the priced information model (Cicalese dan Milanič, 2011)](https://ideas.repec.org/a/spr/annopr/v188y2011i1p111-13210.1007-s10479-009-0622-4.html), abstrak: fungsi ambang dengan rasio ekstremal, bukan partisi.
- [k-Clustering with Comparison and Distance Oracles](https://par.nsf.gov/biblio/10616188-clustering-comparison-distance-oracles), abstrak: hampiran $k$-center, $k$-median, dan $k$-means. Single linkage dan sertifikat tidak dibahas.
- Naskah Cicalese dan Laber (SODA 2006) tetap tidak dapat dibuka. Salindia Cicalese yang ditemukan tidak memuat teoremanya.

Pencarian ulang dengan istilah *explorable uncertainty clustering*, *threshold graph components*, *maximum spacing verification*, dan *possible/necessary cluster membership* tidak menemukan pendahulu.

### Uji pembanding pertama

`banding_mst.py`, benih 2 dan 3, masing-masing 60 ulangan, $k=3$. Selang memuat bobot sejati dengan lebar acak sampai nilai "lebar". Semua metode berhenti dengan uji Lema P1. Angka adalah rata-rata kueri kedua benih.

| Data | Lebar | $OPT$ | Teorema 7 | Dua sisi | Titik tengah | Pohon merentang minimum | Acak | Teorema 7 kalah dari dua sisi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Citra $9\times9$, 3 daerah | 5 | 1.9 | 2.9 | 3.6 | 4.0 | 50.7 | 76.2 | 19/120 |
| Citra $9\times9$, 3 daerah | 20 | 3.2 | 5.4 | 6.2 | 7.6 | 92.6 | 79.4 | 39/120 |
| Citra $9\times9$, derau besar | 5 | 1.8 | 2.5 | 3.2 | 3.6 | 19.2 | 81.2 | 7/120 |
| Citra $9\times9$, derau besar | 20 | 3.5 | 4.8 | 9.0 | 13.3 | 53.0 | 98.5 | 15/120 |
| Titik $n=24$, terpisah | 5 | 3.1 | 6.2 | 11.2 | 17.3 | 35.3 | 166.7 | 34/120 |
| Titik $n=24$, terpisah | 20 | 8.4 | 22.3 | 30.3 | 41.5 | 65.1 | 194.3 | 54/120 |
| Titik $n=24$, tumpang-tindih | 5 | 2.1 | 3.2 | 5.0 | 7.7 | 16.8 | 168.7 | 17/120 |
| Titik $n=24$, tumpang-tindih | 20 | 5.8 | 10.2 | 21.8 | 32.7 | 43.1 | 207.5 | 24/120 |

Pembanding pohon merentang minimum memproses sisi menurut batas bawah tanpa mengutamakan letak potongan, sehingga selisihnya sebagian berasal dari urutan itu. Pesaing yang adil adalah heuristik dua sisi. Datanya sintetis dan kecil, dan uji statistik belum dilakukan.

### Proposisi 11 (heuristik dua sisi tidak berjaminan). Terbukti, menunggu telaah sesi lain

Heuristik dua sisi hanya mengueri elemen penentu $a$ dan $b$. *Untuk setiap $m\ge2$ ada instance pada lintasan dengan $m$ sisi dan $k=n-1$, sehingga $\beta_k=1$ dan $OPT=1$, tetapi heuristik itu memakai $m$ kueri. Algoritma Teorema 7 memakai paling banyak $2$ kueri.*

**Bukti.** Sisi pertama berselang $(0,10)$. Sisi ke-$i$ berselang $(1+i\varepsilon,3+i\varepsilon)$ untuk $2\le i\le m$. Di sini $r=1$, sehingga $a$ adalah batas atas terkecil dan $b$ batas bawah terkecil kedua. Sisi pertama tidak pernah menjadi penentu selama ada sisi lain yang belum dikueri: batas atasnya terbesar dan batas bawahnya terkecil. Jawab sisi lain dengan nilai yang menurun di dekat $2.9$. Heuristik mengueri semua $m-1$ sisi itu, lalu masih memerlukan sisi pertama. Sisi pertama dijawab $0.5$, yang lebih kecil daripada semua batas bawah lain. Jadi sertifikatnya satu sisi. $\square$

### Hasil uji tambahan

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `algoritma_ikatan.py`, benih 91 dan 92 | Teorema 8 pada graf | 142878 instance tak trivial, 0 pelanggaran |
| `algoritma_matroid.py`, benih 93 | Teorema 8 pada matroid | 89386 instance tak trivial, 0 pelanggaran |
| `lawan_teorema9.py 7 200` | Teorema 9 | 32920 urutan, 0 pelanggaran |
| `lawan_dua_sisi.py`, benih 1 dan 2 | Apakah heuristik dua sisi memenuhi $(\beta_k+1)OPT$ | **Tidak**: 11762 pelanggaran pada 699153 instance |
| `keluarga_dua_sisi.py` | Proposisi 11, $m=2,\dots,12$ | sesuai; Teorema 7 memakai 2 kueri |

**Hal yang gagal.** Versi pertama heuristik dua sisi macet ketika $a=b$ berasal dari sisi yang sudah diketahui. Diberi cadangan, yaitu satu sisi lain yang selangnya memuat $a$.

### Penilaian gerbang

1. Tiga sesi sebelumnya, dua di antaranya sesi penguji: terpenuhi.
2. Celah bertahan setelah pencarian ulang: terpenuhi, dengan catatan naskah Cicalese dan Laber belum terbaca. Rasio ekstremalnya diketahui dari artikel yang mengutipnya, dan rasio itu untuk biaya sembarang.
3. Teorema utama tidak terpatahkan dan tidak langsung mengikuti teorema terbit: terpenuhi.
4. Kontribusi minimum: terpenuhi (Teorema 1 sampai 6 dan batas bawah).
5. Langkah pertama jelas: terpenuhi.
6. Kelayakan artikel: terpenuhi untuk hasil matroidnya. Nilai terapannya masih perlu data baku.

## Langkah Berikutnya

1. Baca naskah lengkap Cicalese dan Laber serta sisa naskah Merino dan Soto.
2. Hitung nilai permainan acak pada keluarga Teorema 9 dengan $r=p=1$.
3. Cari batas per instance yang dapat dihitung. Calon: ukuran ikatan terbesar yang benar-benar dipilih algoritma.
4. Periksa apakah gabungan heuristik dua sisi dan algoritma Teorema 7 dapat mempertahankan jaminan sambil mengurangi kekalahan pada tabel di atas.
5. Ulangi uji pembanding pada citra dan data klaster baku, disertai uji statistik.

## Pembacaan Cicalese dan Laber (2011), 2026-12-25

Naskah lengkap (J. ACM 58(3), [doi:10.1145/1970392.1970393](https://doi.org/10.1145/1970392.1970393)) diberikan pemilik. Yang dibaca: Bagian 1, 2.1, 4.1, sebagian 4.2 sampai 4.5, dan 6. Matroid, pohon merentang, dan klaster tidak ditemukan pada pencarian kata di seluruh naskah.

**Hasil mereka yang berlaku di sini.** Teorema 4.6 tidak terbatas pada fungsi Boolean. Untuk setiap fungsi $f$ yang nilai variabelnya dapat dipilih saling bebas, rasio untuk biaya *sembarang* paling besar $\mathrm{PROOF}(f)$, yaitu ukuran sertifikat minimal terbesar. Fungsi "partisi $k$ klaster" termasuk di dalamnya. Lema 4.1 lebih kuat: rasionya paling besar nilai terbesar, atas semua keadaan, dari program linear
$$\min\sum_e s(e)\quad\text{dengan}\quad \sum_{e\in Q}s(e)\ge1\ \text{untuk setiap sertifikat minimal }Q,\qquad s\ge0.$$

**Teorema 4.6 tidak memberi Teorema 7 (terbukti).** Ambil lintasan dengan satu sisi berselang $(0,2)$ dan $p$ sisi berselang $(1,3)$, serta $k=p+1$. Bila semua sisi jenis kedua berbobot $2.5$, himpunan $p$ sisi itu adalah sertifikat minimal. Jadi $\mathrm{PROOF}\ge p$, sedangkan $\beta_k+1=2$.

**Lema 4.1 mungkin memberi Teorema 7 (hanya teruji secara komputasi).** Pada $4063$ instance acak kecil ($n\le6$, paling banyak 8 sisi), nilai LP tidak pernah melebihi $\beta_k+1$. Pada $3563$ di antaranya diuji pula himpunan pemukul *bulat*: selalu ada himpunan berukuran paling besar $\beta_k+1$ yang mengenai semua sertifikat yang ditemukan. Sertifikat dikumpulkan dari realisasi yang disampel, jadi angka itu batas bawah bagi nilai sebenarnya. Yang diuji hanya keadaan awal, belum keadaan setelah sebagian sisi dikueri. Tidak adanya pelanggaran adalah dukungan, bukan bukti. Kode: `lp_cicalese_laber.py` dan `lp_cicalese_laber_lawan.py`.

**Dugaan Q.3 (himpunan saksi).** Pada setiap keadaan yang belum pasti ada himpunan $W$ dengan $|W|\le\beta_r(N)+1$ yang mengenai setiap sertifikat. Bila benar:

1. Lema 4.1 langsung memberi rasio $\beta_r+1$ untuk biaya kueri *sembarang*, bukan hanya satuan. Batas bawah Teorema 7 tetap berlaku, sehingga rasionya tepat.
2. Bukti batas atas Teorema 7 menjadi jauh lebih pendek, tetapi kebaruannya bergeser: yang baru adalah parameter $\beta_r$, keberadaan $W$, dan batas bawahnya, bukan cara menghitung rasionya.
3. Teorema 8 (batas peka $OPT$) tidak mengikuti cara ini dan tetap menjadi kontribusi tersendiri.

**Yang sudah diketahui tentang $W=B\cup\{f\}$ dari algoritma Teorema 7 (sketsa, perlu ditelaah).** Untuk sertifikat berambang $\tau\le b$ atau $\tau\ge a$, himpunan ini selalu kena. Pada kasus tengah $b<\tau<a$, sertifikat dapat menghindarinya: seluruh $W$ dapat berada di dalam klaster dan terentang oleh elemen lain. Jadi $W$ harus dipilih lebih cermat, dan inilah inti pembuktian Q.3.

**Langkah berikutnya:** buktikan atau patahkan Q.3. Mulailah dengan mendaftar semua $W$ minimum pada instance kecil yang gagal untuk $B\cup\{f\}$.

## Himpunan Saksi: Kemajuan pada Dugaan Q.3 (2026-12-25, 11.32 WIB)

Sesi ini tidak membuka sumber web. Bukti di bawah sudah ditelaah pada sesi 14.32; hasilnya ada pada bagian terakhir berkas ini.

### Kriteria kombinatorial

Pakai ketentuan Teorema 7: $M_\tau=\{e:u_e<\tau\}$, $A_\tau=\{e:l_e<\tau\}$, dan elemen terkueri memiliki $l=u=w$. *Himpunan $W$ **tidak** mengenai semua sertifikat jika dan hanya jika ada $\tau$ dan flat $P$ berperingkat $r$ dengan*

1. $M_\tau\subseteq P$,
2. $W\cap A_\tau\subseteq P$, dan
3. $P\cap A_\tau\setminus(W\setminus M_\tau)$ merentang $P$.

*Bukti.* Sertifikat berambang $\tau$ dan berhasil $P$ harus memuat setiap elemen silang yang belum dikueri dengan $l<\tau$. Sertifikat itu juga menurunkan batas atas cukup banyak elemen dalam ke bawah $\tau$ sehingga $P$ terentang. Bila $W$ tidak disentuh, elemen $W\cap A_\tau$ harus berada di dalam $P$, dan elemen $W$ yang belum pasti ringan tidak dapat dipakai untuk merentang. Sebaliknya, bila ketiga syarat berlaku, beri bobot di bawah $\tau$ pada elemen butir 3 dan di atas $\tau$ pada elemen $A_\tau\setminus P$, lalu kueri keduanya. $\square$

Kriteria ini membuat Q.3 dapat diuji secara eksak pada setiap keadaan, bukan lewat sampel realisasi.

### Teorema 12 (himpunan saksi pada interval modular). Terbukti, lolos telaah sesi 2026-12-25 pukul 14.32

*Misalkan untuk setiap flat $P$ berperingkat $r$, kekisi flat di dalam $P$ modular, yaitu $\mathrm{rank}X+\mathrm{rank}Y=\mathrm{rank}(X\cap Y)+\mathrm{rank}(X\cup Y)$ untuk semua flat $X,Y\subseteq P$. Maka pada setiap keadaan yang belum pasti ada $W$ dengan $|W|\le\beta_r(N)+1$ yang mengenai setiap sertifikat. Jadi Q.3 benar untuk $N$ dan $r$ itu.*

**Konstruksi.** Misalkan $C$ rentangan $r-1$ elemen pertama Kruskal menurut $u$, $a$ nilai $u$ dari elemen ke-$r$, $C'$ rentangan $r$ elemen pertama itu, dan $b$ nilai $l$ dari elemen ke-$(r+1)$ Kruskal menurut $l$. Tinjau semua pasangan flat $H\subset P$ dengan $\mathrm{rank}H=r-1$, $\mathrm{rank}P=r$, dan $P\cap C\subseteq H$. Urutkan elemen menurut $l$. Pilih pasangan yang himpunan $B=P\setminus H$-nya **maksimum secara leksikografis**: di antara dua himpunan, yang lebih besar adalah yang memuat elemen terawal pada selisih keduanya. Bila ada elemen $B$ dengan $l<a$ di luar $C'$, ambil $W=B$. Bila tidak, ambil $W=B\cup\{f\}$ dengan $f\notin C'$ dan $l_f\le b$. Elemen $f$ ada karena $\{l\le b\}$ berperingkat $r+1$. Terakhir, buang elemen yang sudah dikueri, sebab sertifikat tidak memuatnya.

**Bukti.** Jelas $|B|\le\beta_r$ dan $B\cap C=\varnothing$. Misalkan $x_1$ elemen pertama di luar $C$ menurut $l$. Pasangan $(\mathrm{cl}(C\cup x_1),C)$ sah dan memuat $x_1$, jadi $x_1\in B$. Andaikan $W$ gagal pada $(\tau,P')$.

*Kasus $\mathrm{rank}M_\tau=r$.* Maka $\tau>a$ dan $P'=C'$. Syarat 2 memaksa $W\cap A_\tau\subseteq C'$, bertentangan dengan pemilihan $W$.

*Kasus $\mathrm{rank}M_\tau\le r-1$.* Di sini $M_\tau\subseteq C$. Karena $\mathrm{rank}A_\tau\ge r$, $A_\tau\not\subseteq C$, sehingga $x_1\in A_\tau$ dan $x_1\in P'$. Tulis $D=P\cap P'$. Maka $B\cap A_\tau\subseteq D$ dan $D\not\subseteq H$, sebab $x_1\in D\setminus H$. Karena $P$ modular, $D\cap H$ adalah hiperbidang $D$.

Ambil $E=\mathrm{cl}\bigl((P'\cap C)\cup(D\cap H)\bigr)$. Karena $C\cap D\subseteq P\cap C\subseteq H$, hukum modular di dalam $P'$ memberi $E\cap D=D\cap H$. Perluas $E$ menjadi flat maksimal $K\subseteq P'$ dengan $K\cap D=D\cap H$. Modularitas memberi $\mathrm{rank}K=\mathrm{rank}(K\cup D)-1$. Bila $K\cup D$ belum merentang $P'$, tambahkan $y\in P'\setminus\mathrm{cl}(K\cup D)$. Kedua peringkat naik satu, sehingga $K\cap D$ tidak berubah, bertentangan dengan kemaksimalan. Jadi $K$ hiperbidang $P'$.

Pasangan $(P',K)$ sah karena $P'\cap C\subseteq K$. Himpunan $B'=P'\setminus K$ memuat $D\setminus K=D\setminus H\supseteq B\cap A_\tau$. Menurut syarat 3 ada $z\in P'\cap A_\tau\setminus K$ dengan $z\notin W\setminus M_\tau$. Karena $M_\tau\subseteq P'\cap C\subseteq K$, berlaku $z\notin M_\tau$, jadi $z\notin W$. Maka $B\cap A_\tau\subsetneq B'\cap A_\tau$. Karena $A_\tau$ ruas awal pada urutan $l$, $B'$ lebih besar secara leksikografis daripada $B$, suatu kontradiksi. $\square$

**Cakupan.**

- Semua matroid bila $r\le2$. Untuk graf ini berarti $k\ge n-2$.
- Semua matroid modular, yaitu jumlah langsung geometri proyektif, garis, dan berkas elemen sejajar.
- Graf (boleh bersisi ganda) tanpa siklus yang panjangnya dari $4$ sampai $n-k+1$. Alasannya: setiap blok pada flat berperingkat $n-k$ memiliki paling banyak $n-k+1$ titik, dan blok dengan sedikitnya empat titik memuat siklus sepanjang sedikitnya $4$. Jadi bloknya paling banyak tiga titik. Keluarga tajam pada Teorema 9 termasuk di sini.

### Akibat 13 (biaya kueri sembarang). Terbukti, lolos telaah sesi 2026-12-25 pukul 14.32

*Pada kelas yang tercakup Teorema 12, rasio deterministik terbaik untuk biaya kueri sembarang yang diketahui adalah tepat $\beta_r(N)+1$.*

**Bukti.** Pada setiap putaran ambil $W$ dari Teorema 12, kurangi sisa biaya setiap anggotanya dengan nilai terkecil $\delta$, lalu kueri elemen yang sisanya nol. Ini cara primal-dual Cicalese dan Laber. Bagian sertifikat optimum $Q$ yang belum dikueri adalah sertifikat keadaan itu, sehingga kena $W$. Jadi $\sum\delta\le c(Q)$, sedangkan biaya total paling besar $(\beta_r+1)\sum\delta$. Matroid $N$ tidak berubah oleh kueri, jadi $\beta_r$ tetap. Batas bawahnya berasal dari Teorema 7 dengan biaya satuan. $\square$

Teorema 7 hanya mencakup biaya satuan, sehingga ini perluasan sejati, tetapi baru pada kelas di atas.

### Status Q.3 secara umum: masih dugaan

Bentuk yang lebih tajam, juga hanya teruji: **Dugaan Q.3'.** *Selalu ada $W=(P\setminus H)\cup\{f\}$ dengan $H\subset P$ flat berperingkat $r-1$ dan $r$, $P\cap C\subseteq H$, dan $f\notin P$.*

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `himpunan_saksi.cpp`, jenis 0, 2, 3, 5 (benih 1) | Q.3 eksak pada graf dan matroid linear acak, $m\le9$, keadaan awal dan sebagian terkueri | 28.9 juta keadaan belum pasti, 0 kegagalan; $\beta+1$ tercapai untuk $\beta\le8$ |
| versi sementara dari kode yang sama | Q.3', $m\le8$ | 13.4 juta keadaan, 0 kegagalan |
| `lawan_himpunan_saksi.cpp` (benih 1) | Pencarian mendaki yang meminimumkan banyak pasangan $(P,H)$ yang berhasil; graf $n\le7$, $m\le13$ | 94.6 juta evaluasi; paling sedikit 1 pasangan, tidak pernah 0. **Tidak sah sebagai dukungan**: kode saat itu membolehkan $f\in C$ (lihat telaah sesi 14.32) |
| `aturan_leksikografis.cpp`, jenis 0 benih 11 dan jenis 2 benih 12 | Teorema 12 | 11.6 juta keadaan modular (983 ribu dengan $r\ge3$), 0 kegagalan |
| kode yang sama, keadaan tak modular | Apakah aturan leksikografis berlaku umum | **Tidak**: 1 kegagalan pada 957 ribu keadaan |

Contoh kegagalan aturan leksikografis: graf dengan sisi $30,01,05,45,15,24,34,40,13$, $r=4$, dan selang berturut-turut $(7,7),(4,13),(0,2),(1,10),(3,11),(9,9),(8,14),(6,15),(5,12)$. Pada keadaan ini $W$ berukuran $\beta_r+1$ tetap ada, jadi yang gagal adalah aturannya, bukan Q.3. Letak kegagalan pada bukti: tanpa modularitas, $\mathrm{rank}(D\cap H)$ dapat kurang dari $\mathrm{rank}D-1$, sehingga $K$ tidak selalu dapat menghindari seluruh $B\cap A_\tau$.

### Hal yang gagal

- $W=(P\setminus H)\cup\{f\}$ dengan $P$ dibatasi pada klaster menurut batas bawah, atau pada $P\supseteq C$, atau keduanya. Ada keadaan yang memerlukan $P$ lain.
- $P$ dibatasi pada $\mathrm{cl}(C_i\cup\text{rakus menurut }l)$, dengan $C_i$ rentangan $i$ elemen pertama menurut $u$.
- Memilih $|P\setminus H|$ terbesar.
- Klaim bahwa setiap himpunan pemukul minimal berukuran paling besar $\beta_r+1$. Salah, juga bila dibatasi pada $W\cap C=\varnothing$.
- Rakus menurut waktu (elemen ditambahkan hanya ketika $W$ gagal). Uji acak sampai $m=11$ tidak menemukan pelanggaran, tetapi `rakus_himpunan_saksi.cpp` menemukan ukuran sampai $\beta_r+4$. Pelajarannya: uji acak kecil tidak cukup; pencarian mendaki diperlukan.

### Penyederhanaan untuk bukti umum

Bila $W\cap C=\varnothing$, lawan boleh diperkuat: anggap $l=-\infty$ pada $C$ dan abaikan $M_\tau$ selama peringkatnya di bawah $r$. Yang tersisa hanya flat $C$ berperingkat $r-1$ dan satu urutan $x_1,x_2,\dots$ elemen di luarnya. Cari $W$ dengan $|W|\le\beta_r+1$, tidak termuat dalam $C'$, sehingga untuk setiap $i$ tidak ada flat $P$ berperingkat $r$ dengan $W\cap A_i\subseteq P$ dan $P\cap A_i\setminus W$ merentang $P$.

### Langkah berikutnya

1. Telaah Teorema 12 dan Akibat 13 pada sesi lain, terutama kasus $a=b$, elemen $W$ yang sudah dikueri, dan pemakaian hukum modular.
2. Tangani kasus tak modular pada bentuk sederhana di atas. Kasus terkecil adalah $r=3$ dengan blok siklus sepanjang $4$. **Titik keputusan:** dua sesi tanpa kemajuan berarti Teorema 12 berdiri sebagai hasil parsial dan Q.3 ditulis sebagai pertanyaan terbuka.
3. Bila lolos telaah, usulkan Akibat 13 sebagai tambahan pada PB-028-A01 lewat kurasi.

## Hasil Telaah Teorema 12 dan Akibat 13 (2026-12-25, 14.32 WIB)

Sesi ini tidak menyusun hasil yang ditelaah.

### Teorema 12: lolos

- **Kriteria kombinatorial:** benar. Elemen $W$ yang sudah dikueri memenuhi $l=u$, sehingga ia berada di $A_\tau$ tepat ketika berada di $M_\tau$. Membuangnya tidak mengubah ketiga syarat.
- **Kasus $\mathrm{rank}M_\tau=r$:** benar, termasuk saat $a=b$. Elemen dengan $u\le a$ menurut aturan seri berada di $C'$. Jadi elemen $W$ di luar $C'$ dengan $l\le a$ pasti belum dikueri dan tidak ikut terbuang.
- **Kasus $\mathrm{rank}M_\tau\le r-1$:** benar. Elemen $x_1$ belum dikueri, sebab bila sudah maka $x_1\in M_\tau\subseteq C$. Hukum modular dipakai tiga kali: di dalam $P$ untuk $\mathrm{rank}(D\cap H)=\mathrm{rank}D-1$, di dalam $P'$ untuk $E\cap D=D\cap H$ (sah karena $D\cap H\subseteq D$), dan di dalam $P'$ untuk peringkat $K$. Ketiganya sah.
- **Cakupan:** benar. Blok graf dengan sedikitnya empat titik memang memuat siklus sepanjang sedikitnya $4$.
- **Uji mandiri:** `telaah_teorema12.py` ditulis langsung dari definisi kepastian, tanpa kriteria kombinatorial, dan memeriksa setiap $f$ yang dibolehkan aturan. Hasilnya 211131 keadaan modular yang belum pasti ($m\le8$, 20227 di antaranya dengan $r\ge3$), 0 kegagalan. Uji lama lebih longgar karena menerima $f$ mana pun.

### Akibat 13: lolos, dengan satu penegasan

Bukti primal-dualnya benar. Batas bawah berlaku untuk kelas semua instance dengan biaya sembarang. Untuk satu vektor biaya tertentu, rasio terbaiknya dapat lebih kecil. Naskah perlu menyebut kuantor ini.

### Koreksi pada bukti komputasi Q.3

`lawan_himpunan_saksi.cpp` memakai bentuk sederhana dengan $l=-\infty$ pada $C$. Bentuk itu hanya sah bila $W\cap C=\varnothing$, tetapi kodenya membolehkan $f\in C$ dan juga $P\setminus H$ yang memotong $C$. Akibatnya skor terlalu besar, dan 94.6 juta evaluasi lama tidak mendukung Q.3 pada bentuk itu. Kode sudah diperbaiki, dan pencarian diulang (lihat tabel di bawah). Uji acak `himpunan_saksi.cpp` memakai kriteria eksak, sehingga tidak terpengaruh.

### Aturan leksikografis: contoh kecil pada $r=3$

Graf dengan titik $1,\dots,5$, $k=2$, $r=3$. Sisi $14$ sudah dikueri dengan bobot terkecil. Urutan batas bawah sisi lain adalah $25,12,13,24,24',34,34',35$, dan urutan batas atasnya sama. Semua batas atas itu melebihi semua batas bawah. Di sini $C=\{14,25\}$ dan aturan memilih $B=\{12,13\}$ dari $P=\{12,13,25,35\}$.

Pada ambang tepat setelah $34'$, klaster $P'$ pada titik $1,2,3,4$ terentang oleh $14,24,34$ tanpa menyentuh $B$. Sisi sejajar membuat satu $f$ di luar $C$ tidak menolong. Jadi aturan Teorema 12 gagal mulai $r=3$ bila tidak modular, dan batas $r\le2$ pada cakupannya tidak dapat dinaikkan dengan aturan itu. Q.3 tetap benar di sini, misalnya dengan $\{12,24,24',34\}$. Hanya $f=25$, yang berada di $C$, yang menyelamatkan $B$. Kode: `contoh_leksikografis_r3.py`.

## Proposisi 14 (sertifikat yang saling lepas). Terbukti, lolos telaah 2026-12-25 pukul 23.32

*Pada setiap matroid tanpa loop, setiap $1\le r\le\mathrm{rank}(N)-1$, dan setiap keadaan yang belum pasti:*

1. *dua sertifikat yang saling lepas selalu memastikan flat yang sama;*
2. *banyak sertifikat yang saling lepas berpasangan paling besar $\beta_r(N)+1$, dan batas ini tercapai.*

**Bukti.** Misalkan $Q_1,\dots,Q_m$ saling lepas, dengan ambang $\tau_1\le\dots\le\tau_m$ dan flat $P_1,\dots,P_m$. Tulis $M_j=M_{\tau_j}$ dan $A_j=A_{\tau_j}$. Ada $T_j\subseteq Q_j\cap A_j$ sehingga $M_j\cup T_j$ merentang $P_j$, dan $Q_j$ memuat semua elemen $A_j\setminus P_j$.

*Butir 1.* Ambil $j<m$. Elemen $T_j\setminus P_m$ berada di $A_j\setminus P_m\subseteq A_m\setminus P_m\subseteq Q_m$, sehingga harus kosong. Selain itu $M_j\subseteq M_m\subseteq P_m$. Jadi $P_j=\mathrm{cl}(M_j\cup T_j)\subseteq P_m$, dan peringkat yang sama memberi $P_j=P_m$. Tulis flat bersama itu $P$.

*Butir 2.* Misalkan $j$ sertifikat dengan $\mathrm{rank}M_j=r$. Maka $\tau_j>a\ge b$ dan $P=C'$. Himpunan $\{l\le b\}$ berperingkat $r+1$, sehingga ada $f\notin C'$ dengan $l_f\le b$. Elemen ini belum dikueri dan berada di $A_j\setminus P\subseteq Q_j$. Jadi paling banyak ada satu sertifikat jenis ini, dan ia berambang terbesar. Untuk sertifikat lain, misalkan $M$ himpunan $M_j$ yang terbesar. Peringkatnya kurang dari $r$, sehingga ada hiperbidang $H$ dari $P$ yang memuat $M$. Setiap $T_j$ harus memuat elemen $P\setminus H$. Himpunan $T_j$ saling lepas, sehingga banyaknya paling besar $|P\setminus H|\le\beta_r$.

*Ketajaman.* Pada batas bawah Teorema 7, setiap elemen $F'\setminus F$ sendirian adalah sertifikat bila dijawab $0.5$, dan $\{f\}$ adalah sertifikat bila dijawab $2.5$. Semuanya saling lepas dan banyaknya $\beta_r+1$. $\square$

**Telaah (2026-12-25, 23.32 WIB): lolos.** Tiga hal kecil perlu ditulis eksplisit. (i) $T_j$ dipilih di dalam $P_j$, sehingga pada butir 2 elemen $T_j$ di luar $H$ memang berada di $P\setminus H$. (ii) Elemen $f$ belum dikueri: bila sudah, $u_f=l_f\le b\le a<\tau_j$ sehingga $f\in M_j\subseteq P$, padahal $f\notin C'$. (iii) Elemen $f$ yang sama dimuat oleh semua sertifikat dengan $\mathrm{rank}M_j=r$, dan inilah alasan paling banyak ada satu; urutan ambang tidak diperlukan. Telaah ini hanya memeriksa bukti; tidak ada uji komputasi baru.

**Arti.** Himpunan saksi terkecil tidak mungkin lebih kecil daripada banyak sertifikat yang saling lepas. Q.3 menyatakan batas yang sama, $\beta_r+1$, juga berlaku untuk himpunan saksi. Proposisi 14 adalah sisi dualnya yang bulat, dan berlaku tanpa syarat modular. Proposisi ini **tidak** membuktikan Q.3 maupun rasio untuk biaya sembarang.

**Yang cukup untuk biaya sembarang.** Lema 4.1 Cicalese dan Laber hanya memerlukan bentuk pecahan: bobot sertifikat $y\ge0$ dengan beban paling besar $1$ pada setiap elemen memenuhi $\sum y\le\beta_r+1$. Ini lebih lemah daripada Q.3. Menurut butir 1, sertifikat berflat beda selalu beririsan, sehingga campuran flat menghabiskan kapasitas lebih cepat. Pada $r=1$ dengan satu ambang, $\kappa\ge2$ berkas berukuran $\beta$ yang semuanya diberi bobot hanya mencapai $\kappa\beta/(\kappa\beta-\beta+1)<2$.

## Pencarian Ulang Q.3 dan Perbaikan Lokal (2026-12-25, 14.32 WIB)

Untuk pasangan flat $(P,H)$ dengan $P\cap C\subseteq H$, sebut *waktu gagal* indeks ambang terkecil dengan suatu $P'$ yang menggagalkan $W=P\setminus H$ pada bentuk sederhana. Model ini memperkuat lawan, sehingga keberhasilan di sini cukup untuk Q.3, sedangkan kegagalan belum tentu menyangkalnya.

`perbaikan_lokal_saksi.cpp`, benih 21 sampai 28, masing-masing 200 detik. Evaluasi dihitung dengan pengulangan. Kolom waktu gagal diperiksa pada sepertiga evaluasi. "Tanpa $f$ gagal" berarti tidak ada $P\setminus H$ yang bertahan tanpa tambahan $f$.

| $r$ | $n,m,k$ | Evaluasi | Q.3' gagal | Pasangan gagal | $P'$ tanpa $K$ yang lebih lama | Tanpa $f$ gagal | Iterasi berputar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 5,9,2 | 20995852 | 0 | 19345717 | 415 | 0 | 3 |
| 3 | 5,11,2 | 15175137 | 0 | 17768741 | 747 | 0 | 6 |
| 3 | 6,12,3 | 2102865 | 0 | 5037725 | 181 | 0 | 8 |
| 3 | 7,12,4 | 667774 | 0 | 1711509 | 15 | 0 | 1 |
| 4 | 6,10,2 | 7287477 | 0 | 6868059 | 387 | 3 | 11 |
| 4 | 6,11,2 | 6175340 | 0 | 6593124 | 571 | 5 | 15 |
| 4 | 7,11,3 | 885484 | 0 | 1841297 | 212 | 5 | 5 |
| 5 | 7,11,2 | 4706676 | 0 | 4378338 | 357 | 4 | 4 |

Jumlah evaluasi 58.0 juta.

1. **Q.3' bertahan** pada kode yang sudah diperbaiki.
2. **Bentuk tanpa $f$ gugur pada $r=4$.** Pertanyaan yang diuji: apakah selalu ada $P\setminus H$ yang tidak pernah gagal selama $\mathrm{rank}M_\tau<r$? Pada $r=3$ tidak ditemukan kegagalan, tetapi pada $r\ge4$ ada. Contoh: $n=6$, $k=2$, sisi $42,50,25,10,01,23,34,30,14,50$ dengan urutan indeks $8,5,4,0,2,9,1,7,3,6$ (mulai dari $0$).
3. **Perbaikan lokal hampir selalu berhasil.** Bila $(P,H)$ gagal karena $P'$, hampir selalu ada hiperbidang $K$ dari $P'$ dengan waktu gagal yang lebih lama. Perkecualiannya langka tetapi nyata, sehingga waktu gagal saja bukan potensial yang sah.
4. **Iterasi** dari $(\mathrm{cl}(C\cup x_1),C)$ ke pasangan terbaik di dalam $P'$ selesai dalam paling banyak dua langkah, kecuali pada segelintir keadaan yang berputar.

### Sumber yang dibuka

- [Randomized MST Certification beyond Cacti (2026)](https://arxiv.org/pdf/2611.29623), dibaca lewat ringkasan halaman: rasio acak untuk pohon merentang minimum. Teorema 1.2 mencakup biaya sembarang dengan rasio di bawah $1+1/\sqrt2$. Yang dipastikan adalah basis; partisi, flat, dan klaster tidak ditemukan. Artikel ini perlu dirujuk saat membahas biaya sembarang.

Naskah Megow, Meißner, dan Skutella (versi 2015 dan 2017) tidak terbuka karena alamatnya dialihkan ke halaman umum.

### Langkah berikutnya

1. ~~Telaah Proposisi 14 pada sesi lain.~~ Lolos 2026-12-25 pukul 23.32 WIB.
2. Coba bentuk pecahan untuk $r=3$ lebih dahulu, dengan butir 1 Proposisi 14 sebagai alat. Bila gagal, cari $W$ tanpa $f$ pada $r=3$, yang belum punya penyangkal.
3. **Titik keputusan:** sesi ini adalah sesi pertama tanpa bukti pada kasus tak modular. Satu sesi lagi tanpa kemajuan berarti Q.3 ditulis sebagai pertanyaan terbuka.
4. ~~Tambahkan Akibat 13 pada PB-028-A01.~~ Selesai pada kurasi 2026-12-25 pukul 17.32 WIB.
