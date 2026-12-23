# L-002: Klaster Single Linkage pada Graf dengan Bobot Selang

- **Asal:** PB-028 (segmentasi citra dengan pohon merentang minimum)
- **Bidang:** optimasi pada graf, algoritma, graf fuzzy
- **Tahap:** Rencana, menunggu Penguji
- **Sesi:** 2026-12-23 pukul 20.32 WIB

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

Sebagian besar halaman panjang di atas hanya terbaca sebagian.

## Celah

Pada artikel yang diperiksa, bobot selang selalu dikaitkan dengan kepastian **sisi atau basis**. Kepastian **partisi titik** belum dibahas, baik kompleksitas maupun rasio kuerinya. Rasio 2 untuk basis tidak dapat dialihkan, karena sertifikat klaster dapat jauh lebih kecil daripada sertifikat basis. Contoh: bila semua sisi di dalam klaster pasti lebih ringan daripada semua sisi silang tetapi selang di dalam klaster saling bertumpang-tindih, sertifikat klaster berukuran $0$, sedangkan sertifikat hutannya dapat sebesar apa pun.

## Ketentuan

$G=(V,E)$ graf terhubung (boleh bersisi ganda), $|V|=n$. Bobot sejati $w_e\in(l_e,u_e)$ dan generik (semua berbeda, tidak sama dengan ujung selang). Bobot pasti ditulis sebagai selang yang sangat sempit. Untuk ambang $\tau$ yang bukan ujung selang, misalkan

- $M_\tau=\{e:u_e<\tau\}$ (pasti ringan) dan $A_\tau=\{e:l_e<\tau\}$ (dapat ringan);
- $H_\tau$ adalah minor dengan titik berupa komponen $(V,M_\tau)$ dan sisi dari $A_\tau$.

Hanya ada paling banyak $2|E|+1$ minor $H_\tau$ yang berbeda. Lambang $c(\cdot)$ menyatakan banyak komponen.

## Teorema 1 (struktur). Terbukti, menunggu telaah

*Partisi $P$ menjadi $k$ bagian adalah hasil single linkage untuk suatu bobot yang diizinkan jika dan hanya jika ada $\tau$ sehingga $P$ adalah partisi $H_\tau$ menjadi $k$ bagian terhubung.*

**Bukti.** Bila $P$ hasil $k$-klaster untuk $w$, setiap bagian terhubung oleh sisi berbobot kurang dari bobot sisi silang teringan. Pilih $\tau$ di antara keduanya. Sisi silang memenuhi $u_e>w_e>\tau$, sehingga tidak ada sisi $M_\tau$ yang terpotong. Setiap bagian terhubung oleh sisi dengan $l_e<w_e<\tau$. Sebaliknya, untuk $P$ yang terhubung pada $H_\tau$, beri bobot di bawah $\tau$ pada sisi $A_\tau$ di dalam bagian dan bobot di atas $\tau$ pada semua sisi silang. Hal ini boleh karena sisi silang bukan anggota $M_\tau$. Sisi lain bebas. Algoritma Kruskal menghasilkan $P$ tepat saat tersisa $k$ komponen. $\square$

## Teorema 2 (pasangan). Terbukti, menunggu telaah

- *$u,v$ mungkin seklaster jika dan hanya jika ada $\tau$ dengan $c(A_\tau)\le k\le |V(H_\tau)|-d_{H_\tau}(u,v)$.*
- *$u,v$ mungkin terpisah jika dan hanya jika ada $\tau$ sehingga $u,v$ berbeda titik pada $H_\tau$ dan $c(A_\tau)+[u,v\text{ sekomponen pada }A_\tau]\le k\le|V(H_\tau)|$.*

Akibatnya status pasti, mungkin, dan mustahil untuk semua pasangan dapat dihitung dalam waktu polinomial.

**Bukti.** Kerutkan lintasan terpendek untuk bagian pertama. Setelah itu tersisa $|V(H_\tau)|-d$ bagian, lalu bagian yang bertetangga digabung satu per satu sampai tersisa $k$. Untuk bagian kedua, bila $u,v$ sekomponen, buang satu sisi pada lintasan $u$-$v$ di pohon merentang komponen itu. Diperoleh $c+1$ bagian terhubung yang memisahkan keduanya, dan bagian itu dapat dipecah sampai $k$. $\square$

**Bobot fuzzy.** Potongan-$\alpha$ selang fuzzy tersarang, sehingga derajat kemungkinan "seklaster" adalah $\alpha$ terbesar yang masih memenuhi Teorema 2. Derajat keperluannya adalah satu dikurangi derajat kemungkinan "terpisah". Pencarian dilakukan pada nilai $\alpha$ tempat urutan ujung selang berubah.

## Teorema 3 (himpunan). Terbukti, menunggu telaah

*Memutuskan apakah himpunan $T\subseteq V$ mungkin berada dalam satu klaster adalah NP-lengkap, walaupun semua selang identik. Masalah ini FPT terhadap $|T|$ dan terhadap $n-k$.*

**Bukti.** Syaratnya: ada $\tau$ sehingga $T$ memiliki pohon Steiner dengan $s$ titik pada $H_\tau$ dan $c(A_\tau)\le k\le |V(H_\tau)|-s+1$. Bila semua selang adalah $(0,1)$, $H_\tau=G$ untuk $0<\tau<1$, sehingga masalahnya adalah pohon Steiner berbobot satuan. FPT mengikuti pemrograman dinamis Dreyfus–Wagner dan kenyataan bahwa $|T|-1\le s-1\le n-k$. $\square$

Memisahkan semua anggota $T$ secara berpasangan tetap mudah. Dua syarat "$u_1,v_1$ seklaster" dan "$u_2,v_2$ seklaster" pada klaster berbeda setara dengan dua lintasan saling lepas titik dengan panjang total minimum pada $H_\tau$. Björklund dan Husfeldt memberi algoritma acak polinomial untuk masalah itu.

## Teorema 4 (radius pemisahan). Terbukti, menunggu telaah

Misalkan $l_e=w_e-\rho$, $u_e=w_e+\rho$, dan $w_{(1)}<\dots<w_{(n-1)}$ bobot sisi pohon merentang minimum. *Untuk $2\le k\le n-1$ dan pasangan seklaster dengan jarak minimaks $b(u,v)$, gangguan terkecil yang dapat memisahkannya adalah*
$$\rho^*(u,v)=\tfrac12\bigl(w_{(n-k+1)}-b(u,v)\bigr).$$

**Bukti.** Agar $u,v$ tidak menyatu pada $M_\tau$, perlu $\tau-\rho\le b(u,v)$. Karena $b(u,v)\le w_{(n-k)}$, keduanya sekomponen pada $A_\tau$, sehingga perlu $c(A_\tau)\le k-1$, yaitu $w_{(n-k+1)}<\tau+\rho$. Kedua syarat dapat dipenuhi bersamaan tepat bila $2\rho>w_{(n-k+1)}-b(u,v)$. Batas atas $k\le|V(H_\tau)|$ otomatis berlaku. $\square$

Radius untuk menyatukan pasangan dihitung dengan pencarian biner dan Teorema 2. Radius untuk menyatukan himpunan NP-sukar.

## Teorema 5 (sertifikat luring). Terbukti, menunggu telaah

*Bila bobot sejati diketahui, himpunan kueri terkecil yang memastikan partisinya dapat dihitung dalam waktu polinomial.* Partisi $P$ pasti jika dan hanya jika ada $\tau$ sehingga setiap sisi silang berbatas bawah kini $\ge\tau$ dan setiap bagian terhubung oleh sisi berbatas atas kini $\le\tau$. Untuk $\tau$ tetap, semua sisi silang dengan $l_e<\tau$ wajib dikueri. Di dalam bagian dicari pohon merentang minimum dengan biaya $0$ bila $u_e\le\tau$, biaya $1$ bila $w_e\le\tau<u_e$, dan tak hingga selain itu. Cukup dicoba $\tau$ dari ujung selang dan bobot.

## Teorema 6 (kueri pada ambang tetap). Terbukti, menunggu telaah

Pada versi ambang, $\tau$ diketahui dan klasternya adalah komponen $\{e:w_e<\tau\}$. Misalkan $\beta(G)$ ukuran ikatan terbesar, yaitu potongan dengan kedua sisi terhubung. *Untuk kelas semua instance pada $G$ dengan biaya kueri satuan, rasio kompetitif terbaik adalah tepat*
$$\beta(G)\ \text{(deterministik)},\qquad \frac{\beta(G)+1}{2}\ \text{(acak)}.$$

**Batas bawah.** Ambil ikatan $B$ berukuran $\beta$. Sisi di luar $B$ pasti ringan, sisi $B$ berselang melewati $\tau$. Lawan menjawab "berat" sampai sisi terakhir, yang dijawab "ringan". Algoritma memakai $\beta$ kueri, sedangkan sertifikatnya satu sisi. Untuk versi acak, letakkan satu sisi ringan secara seragam dan pakai prinsip Yao.

**Batas atas.** Kerutkan sisi yang pasti ringan dan hapus sisi yang pasti berat. Sertifikat apa pun memuat semua sisi silang yang tak pasti dan sedikitnya $r=\sum(|C|-1)$ sisi dalam. Pilih pohon merentang ringan $T$ pada tiap klaster. Setiap sisi dalam di luar $T$ melewati sedikitnya satu potongan fundamental $T$, dan potongan itu adalah ikatan yang dapat diperluas menjadi ikatan $G$. Jadi banyak sisi dalam tidak melebihi $r\beta$, dan mengueri semuanya sudah cukup.

Untuk versi acak, kueri sisi dalam urutan acak dan lewati sisi yang ujungnya sudah terhubung oleh sisi ringan. Misalkan $C_e$ siklus fundamental dari $e\notin T$. Bila $e$ terakhir pada $C_e$, sisi itu dilewati, sehingga peluang $e$ dikueri paling besar $1-1/|C_e|\le(|C_e|-1)/2$. Hitung ganda memberi $\sum_{e\notin T}(|C_e|-1)=\sum_{f\in T}(|B_f|-1)\le r(\beta-1)$, dengan $B_f$ potongan fundamental. Jadi harapan kueri dalam paling banyak $r+r(\beta-1)/2=r(\beta+1)/2$. Sisi silang berbiaya sama pada algoritma dan sertifikat. $\square$

**Hubungan dengan teorema terbit.** Untuk biaya *sembarang* dan fungsi "graf terhubung", minterm adalah pohon merentang dan maksterm adalah ikatan. Hasil Cicalese dan Laber langsung memberi rasio $\max\{n-1,\beta\}$. Teorema 6 berbeda karena biayanya satuan, yang dipastikan adalah partisi, dan versi acaknya tajam. Penguji perlu menilai apakah perbedaan ini cukup. Teorema 6 sendirian kemungkinan **tidak** cukup untuk satu artikel.

## Dugaan Utama Q.1 (kueri pada $k$ tetap). Dugaan

Pada $k$ tetap, ambangnya tidak diketahui dan harus ditemukan. Misalkan $\beta^\circ(G)$ banyak sisi terbanyak di antara dua himpunan titik $S,S'$ yang saling lepas, masing-masing terhubung, dan $S\cup S'\ne V$.

*Untuk setiap graf terhubung $G$ dan setiap $k$, ada algoritma deterministik dengan rasio kompetitif paling besar $\max\{2,\beta^\circ(G)\}$.*

**Batas bawah $\beta^\circ$ terbukti (menunggu telaah).** Sisi di dalam $S$ dan $S'$ berbobot $0$, sisi di antara keduanya berselang $(0,2)$, dan sisi lain berbobot $1$. Titik pada $V\setminus(S\cup S')$ berjumlah $q\ge1$ dan masing-masing menjadi klaster tersendiri, dan ambil $k=q+1$. Lawan menjawab di atas $1$ sampai sisi terakhir. Sertifikatnya satu sisi. Batas bawah $2$ sudah muncul pada pohon.

**Mengapa sulit.** Argumen himpunan saksi langsung hanya memberi himpunan berukuran $\beta+|F|$. Ambil $\tau$ terbesar dengan $c(\{l<\tau\})\ge k$. Bila $c(\{l<\tau\})=k$ dan belum pasti, ada ikatan $B$ di dalam satu komponen. Sertifikat yang menghindari $B$ harus memakai ambang di atas $\tau$, sehingga ia memuat sisi silang dengan $l_e=\tau$, tetapi sisi yang mana bergantung pada sertifikatnya. Kasus $c(\{l<\tau\})>k$ belum digarap.

## Hasil Uji

| Kode | Yang diperiksa | Hasil |
| --- | --- | --- |
| `struktur_partisi.py 1 400` | Teorema 1, 2, dan syarat Steiner untuk $|T|\le3$; $n\le5$, $|E|\le7$, dibandingkan dengan semua urutan bobot | 1593 kasus, 0 penyimpangan |
| `periksa_radius_dan_acak.py` | Teorema 4 dengan $n\le6$, toleransi $1/8$ | 11033 kasus, 0 penyimpangan |
| `periksa_radius_dan_acak.py` | Batas atas acak Teorema 6, eksak atas semua urutan, $n\le4$, $|E|\le6$ | 6026 kasus, 0 penyimpangan; nilai $(\beta+1)/2$ tercapai untuk $\beta=1,\dots,6$ |
| `permainan_kueri.py 1 3000 4` | Rasio minimaks eksak untuk $k$ tetap | Rasio di bawah $\beta$ muncul untuk $\beta\ge4$, sehingga $\beta$ diganti $\beta^\circ$ |
| `cari_penyangkal.py` | Batas $\max\{2,\beta\}$, 4 atau 5 sisi tak pasti, $\beta\in\{2,3\}$ | 106869 kasus, tidak ada contoh penyangkal |
| `uji_beta_terbatas.py` | Dugaan Q.1 pada graf dengan $\beta^\circ<\beta$, termasuk $K_4$ | 169882 kasus, tidak ada contoh penyangkal; nilai 2 dan 3 tercapai |

Batas uji Q.1: $n\le5$, paling banyak 5 sisi tak pasti, ujung selang bulat pada $[0,3]$, dan nilai kueri kelipatan $1/2$. Kisi ini membatasi lawan, sehingga rasio sejatinya dapat lebih besar. Kasus dihitung dengan pengulangan. Pencarian dibatasi waktu, sehingga banyak kasus dapat berbeda bila dijalankan ulang.

## Hal yang Gagal

- Dugaan awal bahwa rasio 2 dari basis matroid berlaku juga untuk klaster **gugur**. Tiga sisi paralel sudah memberi rasio 3.
- Dugaan bahwa $\beta(G)$ adalah nilai yang tepat pada $k$ tetap **gugur**. Ikatan yang menutup $V$ tidak menyisakan klaster lain. Penggantinya $\beta^\circ$.
- Percobaan pohon dengan lima sisi tak pasti tidak menghasilkan kasus karena pembangkitnya dibatasi $n\le5$.
- Galat pencuplikan urutan acak semula tampak melampaui $(\beta+1)/2$. Perhitungan eksak menunjukkan tidak ada pelanggaran.

## Kemungkinan Kontribusi

- **Utama:** rasio kompetitif yang tepat untuk memastikan $k$-klaster (Q.1), dengan parameter graf $\beta^\circ$, sebagai lawan dari rasio 2 untuk pohon merentang minimum.
- **Minimum:** Teorema 1 sampai 6, yaitu struktur partisi, batas polinomial dan NP-lengkap, serta rasio tajam pada ambang tetap.
- **Tambahan:** derajat kemungkinan dan keperluan keanggotaan klaster pada graf fuzzy, serta uji pada segmentasi citra.

## Rencana

1. Telaah ulang Teorema 1 sampai 6 dan cari pendahulu dengan istilah lain (*threshold clustering*, *percolation certificate*, *matroid closure query*). **Keputusan:** bila Teorema 1 sampai 3 sudah terbit, tekanan dipindah ke Q.1.
2. Buktikan Q.1 untuk pohon dan siklus. Pada kedua kelas itu partisi setara dengan pilihan sisi terberat, sehingga matroid seragam seharusnya memberi rasio 2.
3. Buktikan batas $O(\beta^\circ)$ untuk graf umum, lalu ketatkan. Gagasannya: gabungkan ikatan $B$ dengan pasangan saksi untuk ambang, dan bebankan kueri ambang pada sisi silang sertifikat. **Keputusan:** bila $O(\beta^\circ)$ gagal, batasi pada kaktus atau graf dengan siklomatik blok terbatas.
4. Perluas ke algoritma acak. Dugaan awalnya $\max\{3/2,(\beta^\circ+1)/2\}$; belum diuji.
5. Selidiki jarak metrik. Bila titik berada pada ruang berdimensi penggandaan $d$, periksa apakah pertidaksamaan segitiga membuat rasionya bergantung pada $d$ saja.
6. Uji algoritma pada graf citra dan data klaster baku. Pembandingnya algoritma pohon merentang minimum berasio 2 yang berhenti begitu partisi pasti, dengan anggaran kueri sama. Kasus kekalahan dilaporkan.
7. Susun naskah.

**Jalan mundur:** bila Q.1 terpatahkan, contoh penyangkalnya menunjukkan parameter yang benar. Bila tidak terselesaikan, Teorema 1 sampai 6 ditulis bersama perlakuan fuzzy.

## Risiko

- Teorema 2 dan 3 mudah setelah Teorema 1. Penelaah dapat menganggapnya ringan bila Q.1 tidak terbukti.
- Pendahulu pada bidang evaluasi fungsi Boolean mungkin mencakup lebih banyak daripada yang terbaca.

## Langkah Berikutnya

Sesi lain berperan sebagai penguji. Titik serang yang disarankan: (a) apakah Teorema 6 mengikuti Cicalese dan Laber bila biaya diatur satuan; (b) Q.1 dengan kisi nilai yang lebih halus dan enam sisi tak pasti; (c) kasus $c(\{l<\tau\})>k$.
