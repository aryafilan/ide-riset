# Revisi Paling Sedikit pada Perbandingan Fuzzy Lengkap Bertoleransi

| Metadata | Nilai |
| --- | --- |
| ID | RS-0005 |
| Bidang | optimasi, fuzzy, graf |
| Status | ready |
| Literatur dicek | 2026-12-27 |

## Sekilas

- **Masalah:** Berapa sedikit perbandingan berpasangan yang harus ditanyakan ulang supaya sisanya serasi dengan satu bobot, bila setiap perbandingan memiliki toleransi?
- **Target:** Pertukaran tepat antara jaminan hampiran dan pelonggaran toleransi, beserta algoritma yang mencapainya.
- **Pembeda:** Artikel terdekat menuntut kesamaan tepat atau memakai program bulat tanpa jaminan. Di sini toleransi termasuk dalam masalah, dan pengaruhnya diukur dari dua sisi.

## Masalah Penelitian

Ada $n$ alternatif. Setiap pasangan $i<j$ dibandingkan dan menghasilkan bilangan $a_{ij}$, dengan $a_{ji}=-a_{ij}$. Pada AHP nilai itu ialah logaritma nisbah kepentingan. Pada relasi preferensi aditif nilai itu ialah selisih. Bila penilaian berupa bilangan fuzzy segitiga simetris, potongan-$\alpha$ memberi selang $[a_{ij}-r,a_{ij}+r]$. Skalanya dapat dipilih sehingga $r=1$.

Bobot $w\in\mathbb R^n$ *memenuhi* pasangan $ij$ pada toleransi $t$ bila
$$|a_{ij}-(w_j-w_i)|\le t.$$
Tulis $\mathrm{OPT}$ untuk banyak pasangan paling sedikit yang dilanggar pada toleransi $1$. Itulah banyak penilaian paling sedikit yang perlu direvisi.

Algoritma disebut *hampiran-$(C,1+\delta)$* bila keluarannya melanggar paling banyak $C\cdot\mathrm{OPT}$ pasangan pada toleransi $1+\delta$. Nilai $\mathrm{OPT}$ tetap diukur pada toleransi $1$. Tulis $C^*(\delta)$ untuk faktor terbaik yang dapat dicapai dalam waktu polinomial.

**Contoh.** Ambil tiga alternatif dengan $a_{12}=a_{23}=0$ dan $a_{13}=4$. Bila pasangan $12$ dan $23$ terpenuhi, maka $w_3-w_1\le2$, sehingga galat pasangan $13$ paling sedikit $2$. Jadi satu penilaian harus direvisi pada toleransi $1$. Pada toleransi $\frac43$ ketiganya serasi, yaitu dengan $w=(0,\frac43,\frac83)$.

**Pertanyaan utama.** Bagaimana $C^*(\delta)$ bergantung pada $\delta$? Apakah melonggarkan toleransi sedikit saja membuat masalah ini jauh lebih mudah?

## Tinjauan Literatur Singkat

Pada literatur AHP, Bozóki, Fülöp, dan Poesz merumuskan revisi paling sedikit sebagai program bulat, baik menuju konsistensi tepat maupun menuju indeks di bawah ambang. Tu dkk. memakai program bulat campuran yang praktis sampai sekitar sembilan alternatif. Pada bagian yang dibaca, ketiganya tidak memberi jaminan waktu polinomial. Pada literatur algoritma, persamaan selisih yang tepat di graf lengkap memiliki algoritma poros berfaktor $3$, dan skema hampiran tersedia bila alfabetnya tetap. Skema serupa ada untuk hampiran matriks berpangkat rendah atas bilangan real dan untuk realisasi jarak Euclides. Karpinski dan Schudy menjelaskan sebabnya: pada instance rapat, skema hampiran diperoleh bila kendalanya rapuh, yaitu langsung gagal ketika satu peubah diubah. Kendala bertoleransi tidak rapuh, sebab bobot dapat digeser sedikit tanpa melanggar apa pun. Artikel jarak Euclides menyebut versi dengan galat kecil sebagai pertanyaan terbuka. Pada sisi kesukaran, Svensson membuktikan bahwa memutus semua lintasan sepanjang $k$ pada digraf sukar dihampiri dengan faktor mendekati $k$. Hasil itu berlaku pada digraf sembarang, bukan pada perbandingan lengkap. Untuk masalah penghapusan busur yang berkerabat, Kalantarzadeh, Klein, dan Reis membulatkan program linear dengan label acak yang saling bebas, dan pembulatan itu dipakai kembali di sini. Jadi yang diketahui ialah kasus lengkap tanpa toleransi dan kasus tidak lengkap yang sukar.

## Celah Riset

Pada artikel yang diperiksa, revisi paling sedikit pada perbandingan lengkap dengan toleransi belum memiliki jaminan hampiran maupun batas kesukaran. Pertukaran antara banyak revisi dan pelonggaran toleransi juga belum dibahas.

## Artikel Terdekat

- [Bozóki, Fülöp, dan Poesz (2011), On Pairwise Comparison Matrices That Can Be Made Consistent by the Modification of a Few Elements](https://core.ac.uk/download/12355367.pdf): revisi paling sedikit menuju konsistensi tepat lewat program bulat. Toleransi dan jaminan hampiran tidak dibahas.
- [Bozóki, Fülöp, dan Poesz, On Reducing Inconsistency of Pairwise Comparison Matrices Below an Acceptance Threshold](https://arxiv.org/pdf/1311.0748): revisi paling sedikit sampai indeks inkonsistensi di bawah ambang. Ukurannya satu indeks global, bukan toleransi tiap pasangan.
- [Tu dkk. (2024), Optimization Models to Meet the Conditions of Order Preservation in the AHP](https://arxiv.org/html/2411.02227v1): program bulat campuran untuk ukuran kecil, tanpa jaminan hampiran.
- [Méot, de Mesmay, Mühlenthaler, dan Newman, Voting Algorithms for Unique Games on Complete Graphs](https://www.arxiv.org/pdf/2110.11851): faktor $3$ dan skema hampiran untuk persamaan tepat dengan alfabet berhingga. Versi bertoleransi atas bilangan real tidak ditemukan.
- [Bhore, Dey, de Mesmay, dan Newman (2026), Fitting Euclidean Distances with Minimum Disagreements](https://arxiv.org/html/2612.07493): skema hampiran untuk jarak tak bertanda dengan kesamaan tepat. Versi bertoleransi disebut sebagai pertanyaan terbuka.
- [Cohen-Addad dkk.: A PTAS for $\ell_0$-Low Rank Approximation: Solving Dense CSPs over Reals](https://arxiv.org/pdf/2311.00892): skema hampiran atas bilangan real dengan kesamaan tepat. Kendala bertoleransi tidak dibahas.
- [Karpinski dan Schudy (2009), Linear Time Approximation Schemes for the Gale-Berlekamp Game and Related Minimization Problems](https://arxiv.org/pdf/0811.3244): skema hampiran untuk kendala rapuh pada instance rapat. Kendala di sini tidak rapuh.
- [Svensson (2013), Hardness of Vertex Deletion and Project Scheduling](https://arxiv.org/pdf/1206.3408): bahan untuk batas bawah. Masalahnya pada digraf sembarang dan tanpa toleransi.
- [Kalantarzadeh, Klein, dan Reis (2025): A Randomized Rounding Approach for DAG Edge Deletion](https://arxiv.org/html/2507.07943v1): sumber gagasan pembulatan dengan label acak bebas dan konstanta $\alpha$, dengan $0.542<\alpha<0.549$. Masalahnya penghapusan busur pada digraf tanpa siklus, bukan perbandingan lengkap bertoleransi.

## Kontribusi yang Ditargetkan

- **Utama:** pertukaran $C^*(\delta)=\Theta(1/\delta)$ di bawah Unique Games Conjecture (UGC), dengan $\frac1{2\delta}\le C^*(\delta)\le\frac{3.264}\delta+5$ untuk $0<\delta<\frac12$. Pada toleransi tepat ($\delta=0$) tidak ada faktor konstan apa pun.
- **Utama:** dua alat pembuktian, yaitu lema bobot poros yang seimbang dan penjelasan mengapa pembulatan program linear berhenti pada konstanta $\alpha\approx0.543$.
- **Tambahan:** kesukaran tanpa UGC. Untuk $0\le\delta<\frac16$, faktor di bawah $\sqrt2$ bersifat NP-sukar.
- **Minimum:** algoritma program linear berjaminan, kesukaran tanpa UGC, dan percobaan pembanding dengan metode AHP yang lazim.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Algoritma.* Coba setiap alternatif $i$ sebagai poros dan tetapkan $w_i=0$. Buang pasangan $jk$ dengan $|a_{ij}+a_{jk}-a_{ik}|>3$. Pada pasangan yang tersisa, selesaikan program linear yang meminimumkan $\sum y_{jk}$ dengan kendala $|a_{jk}-(w_k-w_j)|\le1+y_{jk}$, $y\ge0$, dan $|w_j-a_{ij}|\le1$. Keluarkan solusi terbaik di antara semua poros.
2. *Batas atas $10/\delta$ untuk $\delta\le3$.* Ambil poros dengan pasangan buruk paling sedikit pada solusi optimum, yaitu paling banyak $2\,\mathrm{OPT}/n$. Jendela poros membatasi kelebihan setiap pasangan yang tersisa pada $4$, atau pada $3$ bila memuat tetangga buruk poros. Pasangan yang dilanggar pada toleransi $1+\delta$ memiliki $y_{jk}>\delta$, sehingga banyaknya terkendali oleh nilai program linear.
3. *Batas bawah $1/(2\delta)$ di bawah UGC.* Setiap titik $v$ pada digraf Svensson menjadi pasangan $v^-,v^+$ yang harus naik paling sedikit $\frac1{k-1}$. Setiap busur $uv$ menuntut $x_{v^-}\ge x_{u^+}$. Sekelompok poros mengurung semua unsur lain dalam jendela sepanjang $1$. Gagasan kuncinya: di dalam jendela itu, pasangan dengan $a=0$ terpenuhi dengan sendirinya, sehingga perbandingan lengkap dapat meniru digraf sembarang. Lintasan yang panjang tidak muat di dalam jendela bila $\delta<\frac1{2(k-1)}$.
4. *Tanpa UGC.* Gadget yang sama dengan $k=2$ memberi reduksi dari selimut titik yang mempertahankan faktor hampiran untuk $\delta<\frac16$. Bahannya ialah kesukaran $\sqrt2$ yang mengikuti teorema Khot, Minzer, dan Safra.

5. *Batas atas $\frac6\delta+5$.* Algoritma yang sama melanggar paling banyak $(\frac6\delta+5)\mathrm{OPT}$ pasangan untuk setiap $\delta>0$. Buktinya memotong bobot optimum ke jendela poros, lalu merata-ratakan ongkos atas poros dengan bobot $x_i/n$. Lema kuncinya: untuk setiap matriks antisimetris $c$ dengan $|c_{ij}|\le1$ ada $x\ge0$ dengan $\sum x_i=n$ dan
$$x_i+\Big|\frac1n\sum_jc_{ij}(x_i+x_j)\Big|\le2\quad\text{untuk semua }i.$$
Keberadaan $x$ mengikuti teorema titik tetap Brouwer, dan jumlahnya dikendalikan oleh sifat antisimetris.
6. *Batas atas $\frac{3.264}\delta+5$.* Geser solusi program linear menjadi $w_j-\delta g_j$, dengan $g_j\in[0,1]$ acak, saling bebas, dan berhukum $\mu$. Pasangan yang terpenuhi pada toleransi $1$ tetap terpenuhi pada $1+\delta$. Pasangan dengan galat $1+s\delta$ dilanggar dengan peluang $\Pr[g-g'>1-s]$. Gagasan pembulatan ini milik Kalantarzadeh, Klein, dan Reis. Dengan
$$\alpha=\inf_\mu\sup_{0<s\le2}\frac{\Pr[g-g'>1-s]}s,$$
suku $\frac6\delta$ menyusut menjadi $\frac{6\alpha'}\delta$ untuk setiap $\alpha'>\alpha$. Keacakan dihilangkan dengan metode harapan bersyarat.
7. *Nilai $\alpha$.* Berlaku $0.5429\le\alpha\le0.5439$. Batas atasnya diperiksa dengan bilangan rasional, sedangkan batas bawahnya dengan aritmetika selang. Keduanya terbukti dengan bantuan komputer.
8. *Batas cara ini.* Misalkan $\bar\alpha\ge0.5429$ ialah nilai $\alpha$ bila campuran hukum diizinkan. Untuk setiap $\varepsilon>0$ ada instance lengkap dengan nilai program linear $L>0$ yang setiap bobotnya melanggar paling sedikit $(\bar\alpha-\varepsilon)L/\delta$ pasangan pada toleransi $1+\delta$. Jadi pembulatan yang hanya dibandingkan dengan $L$ tidak dapat melampaui konstanta itu. Ini bukan batas bawah untuk $C^*(\delta)$, karena $\mathrm{OPT}$ pada instance itu juga besar.

**Yang hanya teruji secara komputasi.**

- Pada $540$ instance dengan $n\le8$, batas atas dari bukti tidak pernah dilanggar. Pada $27$ gadget kecil, optimumnya sama dengan nilai yang diramalkan. Lema bobot dan ongkos reratanya lolos pada $2300$ instance dengan $n\le14$.
- Pada matriks AHP buatan dengan $n\le9$, algoritma ini mendekati optimum. Untuk $n=9$ dengan $10\%$ penilaian rusak dan $\delta=0.1$, jumlah pelanggarannya pada $30$ matriks ialah $84$, sama dengan optimum. Kuadrat terkecil logaritmik melanggar $190$.
- Pada $n\ge50$ algoritma ini **kalah** dari kuadrat terkecil berulang yang membuang sisa terbesar, yaitu $788$ terhadap $635$ pelanggaran pada enam matriks dengan $n=50$.
- Kuadrat terkecil berulang tidak memiliki jaminan. Ada matriks dengan $n=6$ yang seluruhnya serasi, tetapi metode itu tetap melanggar dua pasangan. Karena itu dianjurkan mengambil hasil terbaik dari beberapa metode. Cara gabungan ini tetap berjaminan dan tidak merugi pada percobaan sampai $n=100$.

## Rencana Pembuktian dan Komputasi

1. Tulis ulang semua bukti dalam satu notasi, dimulai dari lema bobot poros. Periksa pernyataan Svensson serta Khot, Minzer, dan Safra dari naskah terbitnya.
2. Rapatkan konstanta $\lim_{\delta\to0}\delta\,C^*(\delta)$. Pembulatan program linear sudah berhenti pada $\alpha$, jadi perbaikan harus datang dari faktor $6$ pada rerata poros atau dari relaksasi yang lebih kuat. Langkah pertama ialah mencari keluarga instance yang membuat nisbah nilai program linear poros terhadap $\mathrm{OPT}$ mendekati $6$. Titik keputusan: bila dua sesi kerja tidak mengubah selangnya, laporkan selang itu.
3. Kaji pelonggaran besar. Untuk $\delta\ge\frac12$ batas bawah di atas tidak berlaku, sehingga skema hampiran mungkin ada.
4. Perluas ke toleransi yang berbeda tiap pasangan, dengan nisbah terbesar $\kappa$. Bukti dasar sudah memberi faktor $12\kappa/\delta$. Tentukan apakah ketergantungan pada $\kappa$ perlu.
5. Kaitkan dengan bilangan fuzzy segitiga. Toleransi berubah menurut $\alpha$, dan $\mathrm{OPT}$ menjadi fungsi tangga terhadap $\alpha$. Susun algoritma yang menghitung semua taraf sekaligus.
6. Bandingkan pada matriks AHP terbit dan matriks buatan. Pembandingnya program bulat Bozóki dkk., kuadrat terkecil berulang, dan program linear tanpa jendela. Laporkan juga kasus kekalahan.
7. Susun naskah beserta kode pengujinya.

## Relevansi Penerapan

Pembuat keputusan sering diminta memperbaiki penilaian yang tidak konsisten. Menanyakan ulang semua penilaian itu mahal dan melelahkan. Hasil ini menyatakan bahwa menuntut toleransi persis membuat pencarian daftar revisi terpendek sangat sukar. Dengan ambang yang sedikit lebih longgar, daftar yang panjangnya terjamin dapat dihitung dengan cepat. Ongkosnya berbanding terbalik dengan pelonggaran itu. Bentuk masalah yang sama muncul pada penyelarasan waktu antarperangkat dan penentuan posisi dari selisih yang terukur.

## Risiko dan Jalan Mundur

- **Batas bawah bersyarat UGC.** Tanpa UGC hanya tersedia faktor konstan di bawah $\sqrt2$. Naskah harus memisahkan kedua pernyataan itu.
- **Selang konstanta belum tertutup.** Batas atas dan bawah berbeda sekitar $6.5$ kali. Bila tidak dapat dirapatkan, orde $\Theta(1/\delta)$ dan kontras dengan versi tepat tetap menjadi hasil utama.
- **Jaminan jauh di atas perilaku nyata.** Percobaan perlu menunjukkan kapan jaminan itu berguna, terutama pada matriks kecil dan matriks yang mengecoh metode lazim.
- **Toleransi tiap pasangan kurang lazim pada AHP.** Indeks Saaty lebih dikenal. Naskah perlu menjelaskan bahwa toleransi tiap pasangan langsung menunjuk penilaian yang bermasalah.
- **Pendahulu dengan nama lain.** Literatur kendala temporal, sinkronisasi, dan CSP rapat sudah ditelusuri. Pencarian perlu diulang sebelum naskah dikirim.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Berapa nilai $\lim_{\delta\to0}\delta\,C^*(\delta)$, yang berada di antara $\frac12$ dan $3.264$ di bawah UGC?
- Apakah faktor $6$ pada rerata poros tajam? Pada pencarian kecil dengan $n\le8$, nisbah terbesar yang ditemukan hanya $1.75$.
- Adakah skema hampiran untuk $\delta$ tetap yang cukup besar?
- Bila hanya sedikit penilaian yang salah secara acak, apakah program linear menemukan penilaian itu dengan tepat?

## Riwayat Revisi

- 2026-12-27: Ide dicatat setelah bukti utama ditelaah ulang dan pencarian literatur diulang.
- 2026-12-27: Batas atas dirapatkan menjadi $3.264/\delta+5$ setelah buktinya ditelaah ulang. Batas untuk $\alpha$ dan keterbatasan pembulatan program linear ditambahkan.
