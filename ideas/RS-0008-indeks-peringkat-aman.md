# Indeks Peringkat Fuzzy yang Aman untuk Optimasi Kombinatorial

| Metadata | Nilai |
| --- | --- |
| ID | RS-0008 |
| Bidang | optimasi, fuzzy, graf |
| Status | ready |
| Literatur dicek | 2026-12-30 |

## Sekilas

- **Masalah:** Bila bobot fuzzy dijumlahkan lalu dibandingkan dengan suatu indeks peringkat, kapan algoritma baku tetap benar, dan seberapa sukar masalahnya bila tidak?
- **Target:** Pembagian kelas indeks menurut kesukaran masalahnya, serta jaminan mutu yang tajam bagi algoritma baku.
- **Pembeda:** Artikel terdekat mencirikan indeks yang aditif, atau membahas fungsi taklinear tertentu. Hubungan antara sifat indeks dan kesukaran masalah kombinatorialnya belum dibagi secara lengkap.

## Masalah Penelitian

Lintasan terpendek dan pohon merentang minimum berbobot fuzzy sering diselesaikan dengan cara berikut. Bobot dijumlahkan secara fuzzy, hasilnya dibandingkan dengan indeks peringkat $F$, dan algoritmanya tetap Dijkstra, Prim, atau Kruskal.

**Ketentuan.** Bilangan fuzzy ditulis sebagai vektor parameter pada kerucut konveks $C\subseteq\mathbb R^d$ yang berinterior. Untuk segitiga $C=\{0\le a\le b\le c\}$, dan untuk trapesium $C=\{0\le a\le b\le c\le d\}$. Tulis $\mathbf 1$ untuk bilangan tegas satu. Indeks $F:C\to\mathbb R$ tetap, kontinu, dan naik tegas bila bilangan digeser ke kanan, yaitu searah $\mathbf 1$. Masalahnya ialah memilih struktur $S$ yang meminimumkan $F\bigl(\sum_{e\in S}w_e\bigr)$.

Indeks $F$ disebut *kuasi-cekung* bila nilainya pada ruas $xy$ tidak pernah kurang dari $\min\{F(x),F(y)\}$.

**Contoh.** Titik berat bilangan trapesium ialah
$$\bar x(a,b,c,d)=\frac{c^2+cd+d^2-a^2-ab-b^2}{3(c+d-a-b)}.$$
Pada segitiga nilainya $\frac{a+b+c}3$. Indeks itu linear, jadi Dijkstra benar. Pada trapesium indeks yang sama tidak linear. Dari dua lintasan ke suatu titik, yang lebih buruk dapat menjadi lebih baik setelah sisi berikutnya ditambahkan.

**Pertanyaan utama.** Untuk indeks yang mana algoritma baku benar? Untuk indeks lain, apakah masalahnya masih mudah? Bila sukar, seberapa jauh hasil algoritma baku dari optimum?

## Tinjauan Literatur Singkat

Kajian peringkat bilangan fuzzy sudah mencirikan indeks yang cocok dengan penjumlahan. Ban, Coroianu, dan Grzegorzewski menunjukkan bahwa indeks yang memenuhi aksioma mereka linear, dengan bentuk tepat untuk segitiga dan trapesium. Cominetti dan Torrico memperoleh hasil serupa untuk ukuran risiko dan menghubungkannya dengan lintasan terpendek. Keduanya tidak membahas kesukaran bila syarat itu dilanggar. Pada sisi optimasi, Henig sudah menyatakan tanpa bukti bahwa tujuan yang bukan transformasi monoton dari fungsi linear umumnya tidak memiliki algoritma efisien. Hassin dan Tamir membuktikan bahwa kasus cekung pada matroid mudah, sedangkan satu fungsi kuadrat cembung sudah NP-hard. Berstein dkk. memberi contoh serupa. Skema hampiran untuk fungsi berpangkat rendah tersedia pada Mittal dan Schulz serta Yang dkk. Pada optimasi berskenario, Kasperski dan Zieliński memetakan kesukaran kriteria rata-rata berbobot terurut dan memakai bobot linear sebagai hampiran. Jadi kasus mudah dan beberapa kasus sukar sudah dikenal secara terpisah. Batas di antara keduanya untuk indeks umum belum dinyatakan.

## Celah Riset

Pada artikel yang diperiksa, belum ada teorema yang menentukan kesukaran masalah kombinatorial dari sifat indeksnya. Belum ada pula tetapan terburuk bagi algoritma baku yang memakai indeks linear sebagai pengganti seluruh kelas indeks.

## Artikel Terdekat

- [Ban, Coroianu, dan Grzegorzewski, Fuzzy Numbers: Approximations, Ranking and Applications](https://ipipan.waw.pl/pliki/wydawnictwo/Monografie_cz_9_Grzegorzewski_www.pdf): mencirikan indeks linear lewat aksioma, termasuk pencerminan. Optimasi dan kompleksitas tidak dibahas.
- [Cominetti dan Torrico, Additive Consistency of Risk Measures and Its Application to Risk-Averse Routing in Networks](https://arxiv.org/html/1312.4193): mencirikan ukuran risiko yang konsisten secara aditif. Tidak memberi hasil kesukaran.
- [Henig (1986), European Journal of Operational Research 25](https://doi.org/10.1016/0377-2217%2886%2990092-5): menyatakan secara informal bahwa tujuan taklinear umumnya sukar. Buktinya tidak diberikan.
- [Hassin dan Tamir (1989)](https://doi.org/10.1287/moor.14.2.362): kasus cekung pada matroid polinomial, dan satu fungsi kuadrat cembung NP-hard. Hasil di sini berlaku untuk setiap indeks yang tidak kuasi-cekung.
- [Berstein dkk., Nonlinear Matroid Optimization and Experimental Design](https://arxiv.org/pdf/0707.4618): kesukaran untuk fungsi kuadrat tertentu, tanpa pembagian kelas.
- [Yang dkk., Approximation Algorithms for Route Planning with Nonlinear Objectives](https://arxiv.org/pdf/1511.07412): skema hampiran untuk tujuan taklinear, tanpa pembagian kelas.
- [Mittal dan Schulz, An FPTAS for Optimizing a Class of Low-Rank Functions Over a Polytope](https://optimization-online.org/wp-content/uploads/2011/09/3152.pdf): skema hampiran bila fungsinya diketahui penuh. Jaminan di sini seragam bagi banyak indeks dan tidak mengubah algoritmanya.
- [Kasperski dan Zieliński, Combinatorial Optimization Problems with Uncertain Costs and the OWA Criterion](https://arxiv.org/pdf/1305.5339): kesukaran dan hampiran untuk kriteria rata-rata berbobot terurut, bukan untuk indeks umum.
- [Akdemir dan Moran (2026), Shortest Path Problem with Subnormal Gaussian Fuzzy Costs](https://arxiv.org/pdf/2605.27317.pdf): membuktikan bahwa indeks yang dipakainya aditif, tetapi tidak menandai indeks mana yang aman.

## Kontribusi yang Ditargetkan

- **Utama:** setiap indeks semialjabar yang naik tegas searah $\mathbf 1$ dan tidak kuasi-cekung membuat lintasan terpendek, pohon merentang, dan penugasan NP-hard.
- **Utama:** untuk indeks yang ikut bergeser dan setangkup terhadap pencerminan hanya ada dua kemungkinan, yaitu setara dengan indeks linear atau NP-hard.
- **Utama:** jaminan seragam yang tajam bagi algoritma baku berbobot linear, yaitu faktor $2$ pada segitiga dan $5-2\sqrt2\approx2.1716$ pada trapesium. Mulai lima parameter tidak ada jaminan seperti itu.
- **Minimum:** artikel pendek tentang titik berat pada trapesium: masalahnya NP-hard, tetapi satu bobot linear memberi rasio terbaik sekitar $1.0831$.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Indeks yang aman.* Bila $F\ge F(0)$, membandingkan label fuzzy dengan $F$ benar pada setiap graf tepat bila $F$ fungsi naik tegas dari indeks linear. Bagian linearnya sudah dikenal; yang ditambahkan ialah hubungannya dengan kebenaran Dijkstra dan Kruskal.
2. *Kesukaran.* Misalkan $F$ semialjabar dengan koefisien aljabar, kontinu, dan naik tegas searah $\mathbf 1$. Bila $F$ tidak kuasi-cekung, ketiga masalah NP-hard, bahkan pada lintasan yang setiap sisinya dirangkap dua. Gagasan kuncinya ada dua.
   - *Titik sentuh.* Ada titik $p$ di interior $C$ dan arah $v$ dengan $F(p+\tau v)>F(p)$ untuk semua $\tau\ne0$ yang kecil.
   - *Reduksi dari Partition.* Pasangan sisi ke-$i$ berbobot $\frac pn\pm\epsilon_iv$, dengan $\epsilon_i$ sebanding dengan bilangan ke-$i$. Jumlahnya kembali ke $p$ tepat bila bilangannya dapat dibagi dua sama besar.

   Syarat naik tegas tidak dapat dibuang: ada indeks yang hanya tidak turun dan tidak kuasi-cekung, tetapi masalah pada lintasan bersisi rangkap itu mudah.
3. *Kelas tengah.* Untuk indeks kuasi-cekung, basis matroid optimum ditemukan dalam waktu polinomial. Bila indeksnya juga naik per komponen, lintasan terpendek selesai dalam waktu $n^{O(\log^{d-1}n)}$. Bagian ini merangkai hasil terbit.
4. *Dikotomi.* Tulis $Rx$ untuk bayangan $x$ terhadap nol. Misalkan urutan menurut $F$ tidak berubah oleh pergeseran dan berbalik oleh pencerminan $x\mapsto T\mathbf 1+Rx$. Maka $F$ kuasi-cekung hanya bila $F$ fungsi naik dari indeks linear, jadi kelas tengah kosong. Gagasan kuncinya: pencerminan mengubah kuasi-cekung menjadi kuasi-cembung, sehingga himpunan arasnya berupa hiperbidang, dan pergeseran membuat semua hiperbidang itu sejajar.
5. *Indeks yang lazim.*
   - Titik berat linear pada segitiga, tetapi NP-hard pada trapesium.
   - Median luas NP-hard pada segitiga dan trapesium.
   - Jarak Tran dan Duckstein ke nol NP-hard pada segitiga.
   - Indeks Chu dan Tsao versi asli berada di kelas tengah pada segitiga dan NP-hard pada trapesium.
   - Rata-rata bertingkat dan indeks linear lain aman.
6. *Harga linearisasi.* Tulis $\pi(F)$ untuk $r$ terkecil sehingga ada $L$ linear dengan $L\le F\le rL$. Algoritma baku berbobot $L$ memberi hasil paling buruk $\pi(F)$ kali optimum. Untuk titik berat pada trapesium $\pi\approx1.0831$, dan untuk median luas pada segitiga $\pi\approx1.0310$.
7. *Jaminan seragam.* Indeks disebut wajar bila naik per komponen, homogen, dan ikut bergeser. Atas semua indeks wajar yang setangkup, nilai terburuk $\pi(F)$ ialah $2$ pada segitiga dan $5-2\sqrt2$ pada trapesium. Mulai lima parameter nilainya tak terbatas. Tanpa syarat setangkup, nilainya sudah tak terbatas pada segitiga.
8. *Cukup satu angka.* Pada segitiga, faktor $2$ dicapai dengan hanya mengetahui $f=F(0,0,1)$, lewat bobot $a+(1-f)b+fc$. Pada trapesium, bila hanya $f=F(0,0,0,1)$ yang diketahui, faktor terbaik pada kasus terburuk ialah $\frac{1+\sqrt{17}}2\approx2.5616$.
9. *Penerapan pada banyak skenario.* Setiap sisi memiliki $K$ biaya skenario, dengan $K$ tetap. Rata-rata berbobot terurut ialah $\sum_iw_ix_{(i)}$ dengan $x_{(1)}\ge\dots\ge x_{(K)}$ dan $w\ge0$. Bila $w_1\le\dots\le w_K$, masalahnya selesai dengan $K!$ masalah biasa. Bila $w_i>w_{i+1}$ untuk suatu $i$, lintasan terpendek, pohon merentang, dan penugasan NP-hard, bahkan untuk biaya bulat. Kasus $K=2$ dan beberapa kriteria khusus sudah dipetakan oleh Kasperski dan Zieliński.

**Yang hanya teruji secara komputasi.**

- Reduksi untuk titik berat cocok pada 400 masalah Partition, dan reduksi untuk median luas cocok pada 600 masalah.
- Pada 300 graf $K_5$ acak berbobot trapesium, Kruskal yang membandingkan titik berat meleset pada 23 graf, dengan rasio terbesar $1.0091$. Jadi kesalahannya nyata, tetapi kecil pada data acak.
- Pada 1418 indeks setangkup acak, wakil linear untuk trapesium berasio paling besar $2.052$, di bawah batas $5-2\sqrt2$.
- Reduksi untuk rata-rata berbobot terurut cocok pada 1185 masalah dengan $2\le K\le5$.
- Harga linearisasi median luas pada trapesium paling sedikit sekitar $1.0931$ menurut program linear pada kisi. Nilai tepatnya belum diketahui.

## Rencana Pembuktian dan Komputasi

1. Tulis bukti kesukaran dan dikotomi dalam satu notasi, mulai dari lema titik sentuh. Nyatakan bagian yang sudah dikenal dengan rujukan yang tepat.
2. Susun tabel letak indeks terbit pada ketiga kelas. Cocokkan setiap rumus dengan naskah aslinya, termasuk indeks yang bergantung pada luas kiri dan kanan.
3. Rapikan bukti faktor $5-2\sqrt2$, yang masih berisi banyak kasus. Titik keputusan: bila tidak dapat dipendekkan, bagian harga linearisasi menjadi artikel kedua.
4. Tulis klasifikasi rata-rata berbobot terurut untuk banyak skenario tetap sebagai penerapan di luar bilangan fuzzy. Periksa dahulu literatur dengan istilah *ordered median*. Titik keputusan: bila klasifikasinya sudah terbit di sana, pakai sebagai pembanding saja.
5. Tentukan harga linearisasi median luas pada trapesium, dengan cara yang sama seperti pada segitiga.
6. Hitung ulang contoh jaringan dari artikel lintasan fuzzy yang memakai indeks taklinear. Bandingkan algoritma baku, bobot linear pengganti, dan solusi eksak, lalu laporkan juga bila jawabannya tidak berubah.
7. Susun naskah beserta kode penguji.

## Relevansi Penerapan

Hasil ini memberi pedoman sederhana bagi pemakai optimasi fuzzy. Indeks linear aman dan algoritmanya tidak perlu diubah. Untuk indeks lain, bobot linear pengganti tetap memberi hasil dengan jaminan yang diketahui. Hampir semua artikel lintasan dan pohon merentang fuzzy yang diperiksa sudah memakai indeks linear, jadi algoritmanya sah. Karena itu nilai utama gagasan ini berada pada teori dan sebagai peringatan, bukan sebagai koreksi atas praktik yang luas.

## Risiko dan Jalan Mundur

- **Pendahulu dengan nama lain.** Pembagian kelas ini dapat saja sudah dikenal pada optimasi multikriteria. Pencarian dengan istilah *nonadditive*, *quasi-concave*, ukuran risiko, dan rata-rata berbobot terurut tidak menemukannya.
- **Bukti kesukaran dinilai baku.** Reduksi dari Partition untuk fungsi kuadrat sudah dikenal. Naskah harus menonjolkan berlakunya untuk setiap indeks yang tidak kuasi-cekung serta dikotominya.
- **Alasan penerapan lemah.** Bila contoh pemakaian indeks taklinear tetap sedikit, sasarannya jurnal optimasi atau teori fuzzy, bukan jurnal terapan.
- **Kesukaran bersifat lemah.** Reduksinya memakai bilangan besar. Untuk bobot bulat yang kecil, pemrograman dinamis cukup.
- **Jalan mundur:** artikel pendek tentang titik berat dan median luas, yang memuat kesukaran, dikotomi, dan rasio terbaiknya.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Berapa harga linearisasi median luas pada trapesium?
- Bila hanya $f=F(0,0,0,1)$ yang diketahui, berapa faktor terbaik untuk $f$ di atas sekitar $0.0883$?
- Apakah lintasan terpendek polinomial untuk indeks Chu dan Tsao versi asli pada segitiga?
- Apakah ada pembagian kelas serupa bila indeksnya bergantung pada seluruh himpunan alternatif?

## Riwayat Revisi

- 2026-12-30: Ide dicatat setelah semua bukti pada bagian Bukti Awal ditelaah ulang dan pencarian literatur diulang.
- 2026-12-30: Klasifikasi rata-rata berbobot terurut untuk banyak skenario tetap ditambahkan.
