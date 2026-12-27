# Alternatif yang Dapat Dimenangkan dengan Umpan pada TOPSIS

| Metadata | Nilai |
| --- | --- |
| ID | RS-0006 |
| Bidang | optimasi |
| Status | ready |
| Literatur dicek | 2026-12-28 |

## Sekilas

- **Masalah:** Alternatif mana yang dapat dijadikan pemenang TOPSIS hanya dengan menambah alternatif umpan, dan seberapa jauh umpan itu harus menyimpang?
- **Target:** Karakterisasi pemenang yang mungkin, peta kesukaran, dan ukuran ketahanan yang disebut radius umpan beserta algoritmanya.
- **Pembeda:** Artikel terdekat meninjau pembalikan peringkat per pasangan atau lewat simulasi. Di sini yang dijawab ialah siapa yang dapat menang dan seberapa sukar memutuskannya.

## Masalah Penelitian

Ada $m$ alternatif $x_1,\dots,x_m\in\mathbb R^n$ dengan bobot kriteria $w_j>0$. Semua kriteria bertipe manfaat; kriteria biaya dibalik tandanya. Tulis $m_j$ dan $M_j$ untuk nilai terkecil dan terbesar pada kriteria $j$, dengan $m_j<M_j$.

TOPSIS dengan normalisasi min-maks memakai rentang $[l_j,u_j]$ dari semua alternatif yang hadir. Alternatif tambahan dapat melebarkan rentang itu, sehingga $l_j\le m_j$ dan $u_j\ge M_j$. Peringkat ditentukan oleh nisbah $N_i/M'_i$ dengan
$$N_i=\sum_jw_j^2\Big(\frac{x_{ij}-l_j}{u_j-l_j}\Big)^2,\qquad M'_i=\sum_jw_j^2\Big(\frac{u_j-x_{ij}}{u_j-l_j}\Big)^2.$$

Alternatif $p$ *dapat dimenangkan* bila ada umpan yang membuat $p$ mengungguli semua alternatif asli lainnya secara tegas.

*Radius umpan* $\rho^*(p)$ mengukur penyimpangan yang diperlukan. Nilainya ialah infimum $\rho\ge0$ sehingga $p$ menang dengan lantai $l_j=m_j-\rho_j(M_j-m_j)$, $0\le\rho_j\le\rho$, dan $u_j=M_j$. Jadi $\rho^*=0.5$ berarti cukup satu umpan yang pada setiap kriteria berada paling jauh setengah lebar rentang di bawah nilai terburuk.

**Contoh.** Ambil $p=(3,3)$, $(0,10)$, dan $(10,0)$. Tanpa umpan, $p$ tidak pernah menang untuk bobot mana pun, karena nisbahnya selalu $\frac9{49}$, sedangkan salah satu yang lain bernilai paling sedikit $1$. Dengan umpan yang cukup jelek pada kedua kriteria, $p$ menang.

**Pertanyaan utama.** Alternatif mana yang dapat dimenangkan? Bagaimana menghitung $\rho^*(p)$, dan kapan perhitungan itu sukar?

## Tinjauan Literatur Singkat

Pembalikan peringkat adalah kritik lama terhadap TOPSIS. Tinjauan de Farias Aires dan Ferreira mendapati hanya sedikit artikel yang membahas TOPSIS dan menganjurkan kajian tentang penyebabnya. Shih, Shyur, dan Hu menurunkan empat skenario pembalikan untuk satu pasangan ketika nilai terbesar satu kriteria berubah. Pengujian terbaru membandingkan banyak metode dengan gangguan acak. Pada literatur pengadaan, Telgen dan Schotanus membuktikan bahwa penawar mana pun dapat dimenangkan lewat pilihan kemiringan skor relatif bila tidak didominasi secara cembung. Yang diubah di sana ialah aturan skornya, bukan daftar penawar. Stilger dkk. menunjukkan lewat simulasi bahwa skor relatif membuka peluang penawaran pengiring. Pada literatur pemungutan suara, Menton membuktikan bahwa menambah kandidat dari daftar yang diberikan bersifat NP-hard untuk skor yang dinormalkan per pemilih. Skornya aditif dan kandidatnya tidak dirancang bebas. Pada pemrograman kompromi, Gearhart mengkaji hubungan titik terdekat ke ideal dengan himpunan tak terdominasi. Jadi yang tersedia ialah syarat per pasangan, manipulasi aturan skor, dan kendali dengan daftar kandidat tertentu.

## Celah Riset

Pada artikel yang diperiksa, karakterisasi alternatif yang dapat dimenangkan dengan umpan bebas pada TOPSIS belum dibahas. Kompleksitas keputusannya dan ukuran umpan terkecil yang diperlukan juga belum ditemukan.

## Artikel Terdekat

- [de Farias Aires dan Ferreira (2018), The Rank Reversal Problem in Multi-Criteria Decision Making: A Literature Review](https://www.scielo.br/j/pope/a/BPwgsywPZqgctBDcfPXxczg/?lang=en&ilang=en): tinjauan luas tanpa teorema umum untuk TOPSIS.
- [Shih, Shyur, dan Hu (2026), Managing Critical Rank Reversals in TOPSIS](https://ord.pwr.edu.pl/assets/papers_archive/ord2026vol36no3_1.pdf): empat skenario untuk satu pasangan. Tidak ada aturan tentang siapa yang dapat menang.
- [Closing a 17-Year Gap (arXiv 2508.00129)](https://arxiv.org/pdf/2508.00129): alat uji pembalikan untuk 27 rangkaian metode dengan gangguan acak, tanpa karakterisasi atau hasil kesukaran.
- [Telgen dan Schotanus, Supplier Selection Requires Full Transparency](https://ris.utwente.nl/ws/files/6160610/supplier.pdf): analog terdekat untuk syarat konveks. Yang dimanipulasi ialah aturan skor, dan skornya linear.
- [Telgen dan Timmer (2016), Conditions for Rank Reversal in Supplier Selection](https://research.utwente.nl/en/publications/conditions-for-rank-reversal-in-supplier-selection/): syarat pembalikan pada skor relatif terhadap penawaran terbaik. Baru abstraknya yang terbaca, jadi naskahnya wajib diperiksa.
- [Menton, Normalized Range Voting Broadly Resists Control](https://arxiv.org/pdf/1005.5698): menambah kandidat dari daftar tertentu bersifat NP-hard. Skornya aditif dan kandidatnya tidak dirancang bebas.
- [Gearhart (1979), Compromise Solutions and Estimation of the Noninferior Set](https://link.springer.com/doi/10.1007/BF00933599): hubungan solusi kompromi dengan himpunan tak terdominasi, tanpa umpan. Baru abstraknya yang terbaca.
- [Stilger dkk. (2017), kajian 38 rumus skor tender](https://www.ippa.org/images/JOPP/vol17/issue-1/Article_4_Stilger-et-al.pdf): peluang persekongkolan pada skor relatif, ditunjukkan lewat simulasi.

## Kontribusi yang Ditargetkan

- **Utama:** karakterisasi pemenang yang mungkin lewat satu program linear, disertai peta yang menunjukkan bahwa lantai domain menentukan mudah atau sukarnya masalah.
- **Utama:** radius umpan sebagai ukuran ketahanan. Nilainya tidak dapat dihampiri dalam faktor polinomial apa pun kecuali $\mathrm P=\mathrm{NP}$, bahkan pada bobot sama, tetapi kemenangan bersela dapat ditemukan secara efisien.
- **Tambahan:** algoritma batas bawah dan batas atas radius, beserta penerapannya pada matriks keputusan terbit.
- **Minimum:** karakterisasi, kesukaran pada domain tak negatif, dan radius pada data.

## Bukti Awal

**Yang sudah memiliki bukti tertulis dan telah ditelaah ulang.** Bukti ini perlu diperiksa pemilik sebelum menjadi naskah.

1. *Karakterisasi.* Bila nilai umpan boleh sembarang bilangan real, untuk setiap $w>0$ pernyataan berikut setara:
   - $p$ dapat dimenangkan dengan umpan;
   - $p$ dapat dimenangkan dengan satu umpan yang tidak lebih baik daripada alternatif asli mana pun;
   - ada $\alpha\in\mathbb R^n_{\ge0}$ sehingga $p$ peminimum tunggal $\sum_j\alpha_j(M_j-x_j)^2$ di antara alternatif asli;
   - tidak ada bobot peluang $\lambda$ pada alternatif selain $p$ dengan $\sum_i\lambda_i(M_j-x_{ij})^2\le(M_j-x_{pj})^2$ untuk setiap $j$.

   Butir ketiga adalah satu program linear. Hasil yang sama berlaku bila pangkat $2$ diganti $q\ge1$. Gagasan kuncinya: tulis $z=(M_j-x)^q$. Untuk setiap $c\ge0$, setiap suku $N-cM'$ cembung dan tidak naik terhadap $z$, sehingga garis singgung di $p$ memberi $\alpha$. Sebaliknya, lantai yang sangat rendah membuat semua $N_i$ hampir sama dan menyisakan $M'_i$ dengan bobot yang dapat dipilih.
2. *Arti karakterisasi.* Himpunan yang dapat dimenangkan tidak bergantung pada bobot. Umpan jelek menukar bobot pilihan pengambil keputusan dengan bobot pilihan pembuat umpan.
3. *Kesukaran bila nilai umpan dibatasi.* Untuk $q=2$, keputusannya NP-hard kuat pada domain kotak dan juga pada domain $[0,\infty)$. Bila lantainya bebas, atap tidak berpengaruh dan masalahnya tetap satu program linear. Untuk $q=1$ masalahnya selalu program linear.
4. *Radius tidak dapat dihampiri.* Untuk setiap $\rho_0>0$ rasional tetap dan setiap polinomial $R$, membedakan $\rho^*(p)\le\rho_0$ dari $\rho^*(p)>R$ adalah NP-hard kuat, juga bila semua bobot sama. Reduksinya dari himpunan bebas. Lebar setiap kriteria titik dipaksa mendekati salah satu dari dua nilai. Satu alternatif jangkar mengunci kriteria dasar, dan ketaksamaan Jensen membuat satu jangkar cukup untuk semua salinannya.
5. *Kemenangan bersela mudah.* Misalkan $p$ menang dengan $\rho_j\le\rho$ dan sela $g$, yaitu selisih ternormalkan terhadap total $\sum_jw_j^2$. Untuk bobot sama, algoritma polinomial menemukan umpan dengan sela paling sedikit $g-\zeta-\frac\rho{1+\rho}\sqrt{2\ln m/n}$ untuk setiap $\zeta>0$. Caranya program linear pada kisi, lalu pembulatan acak yang dihilangkan keacakannya. Jadi kesukaran pada butir 4 berasal dari sela yang sangat tipis.
6. *Pembanding aditif.* Pada penjumlahan berbobot dengan normalisasi min-maks, radius dihitung oleh dua program linear. Kesukaran berasal dari nisbah jarak TOPSIS, bukan dari normalisasinya saja.

**Yang hanya teruji secara komputasi.**

- Pada $1200000$ rentang acak tidak ada pemenang yang melanggar karakterisasi.
- Reduksi butir 4 pada bobot sama diperiksa untuk semua graf dengan 2 sampai 4 titik. Semua 148 instance "ya" menang secara eksak, dan pada 92 instance "tidak" tidak ditemukan contoh penyangkal. Pencarian mendaki terpisah dengan salinan kriteria yang tidak seragam juga tidak menemukannya.
- Algoritma cabang dan batas memberi selang radius dengan celah median sekitar $0.1\%$ pada data acak. Celah terbesar yang teramati $33\%$, dan batas bawahnya masih numerik.

**Radius pada data terbit.** Peringkat dihitung ulang dengan min-maks dan jarak Euclides, jadi dapat berbeda dari artikelnya. Angka matriks dibaca dari hasil ekstraksi halaman dan perlu dicocokkan dengan PDF.

| Data | Pemenang awal | Radius alternatif lain | Tidak dapat dimenangkan |
| --- | --- | --- | --- |
| Wang dan Luo ($m=4$, $n=4$) | A3 | A2 $0.426$; A4 $0.495$; A1 $1.06$ | tidak ada |
| Pesawat tempur ($m=4$, $n=3$) | A2 | A4 $0.316$; A3 $0.445$ | A1 |
| Pemasok, bobot RECA ($m=7$, $n=6$) | A | T $0.868$; D $1.37$; U $3.28$ | F, S, R |
| Pemasok, bobot LOPCOW | A | D $0.074$; T $0.319$; U $1.47$ | F, S, R |

Dua data pertama diambil dari [Shih, Shyur, dan Hu](https://ord.pwr.edu.pl/assets/papers_archive/ord2026vol36no3_1.pdf), dan data pemasok dari [Wang dkk. (2026)](https://jurnal.radenfatah.ac.id/index.php/jusifo/article/download/34387/10338/119405). Pada data pemasok, himpunan yang dapat dimenangkan sama untuk kedua bobot, tetapi radiusnya sangat berbeda.

## Rencana Pembuktian dan Komputasi

1. Baca naskah Telgen dan Timmer (2016). Titik keputusan: bila mereka sudah mengarakterisasi pemenang pada skor taklinear, naskah bertumpu pada kesukaran dan radius.
2. Tulis ulang bukti dalam satu notasi. Mulai dari karakterisasi, lalu kesukaran pada $[0,\infty)$, lalu ketakterhampiran pada bobot sama.
3. Perluas ke fuzzy TOPSIS dengan bilangan segitiga. Setiap kriteria memuat tiga koordinat dengan rentang bersama, sehingga kecembungan terhadap satu peubah tidak lagi cukup. Tentukan kerucut fungsi yang menggantikannya.
4. Kaji radius bila umpan juga boleh menaikkan nilai terbaik. Tentukan pula apakah sela berorde $\frac1n$ masih sukar pada bobot sama.
5. Kaji banyak alternatif yang tetap. Coba pemrograman dinamis pada nilai $(N_i,M'_i)$ yang dibulatkan. Titik keputusan: bila tidak ada skema hampiran, laporkan algoritma cabang dan batas saja.
6. Ganti batas bawah numerik dengan sertifikat rasional. Bandingkan dengan solver taklinear global, lalu hitung radius pada kumpulan matriks terbit yang lebih besar.
7. Susun naskah beserta anjuran pencegahan dan kode pengujinya.

## Relevansi Penerapan

Pada tender dengan skor relatif, penawaran pengiring dapat mengubah pemenang tanpa berniat menang. Hasil ini menunjukkan bahwa penawaran yang jelas jelek pun cukup, sehingga melarang penawaran yang terlalu bagus tidak menolong. Pencegahan yang sederhana ialah menetapkan rentang acuan sebelum alternatif masuk. Bila hal itu tidak dapat dilakukan, radius umpan memberi tahu seberapa rapuh keputusan yang diambil. Pada salah satu data di atas, pemenang jatuh dengan pelebaran rentang sekitar $7.4\%$.

## Risiko dan Jalan Mundur

- **Pendahulu yang belum terbaca.** Naskah Telgen dan Timmer (2016) dapat mendahului sebagian semangat karakterisasi. Dari abstraknya, kesukaran dan radius tidak dibahas. Jalan mundurnya ada pada langkah 1.
- **Bukti karakterisasi pendek.** Sendirian, hasil itu hanya cukup untuk catatan singkat. Bobot naskah bergantung pada peta kesukaran, radius, dan data.
- **Pembalikan peringkat adalah tema lama.** Naskah harus menonjolkan siapa yang dapat menang dan seberapa jauh umpannya, bukan sekadar bahwa pembalikan ada.
- **Terbatas pada min-maks dan jarak Euclides.** Normalisasi vektor belum tercakup dan perlu dinyatakan sebagai batasan.
- **Kesukaran hidup pada sela tipis.** Pada data nyata berukuran kecil radius dapat dihitung. Hal itu harus dinyatakan supaya hasil kesukaran tidak dilebihkan.

## Calon Jurnal

- Belum ditetapkan. Cakupan dan status indeks Scopus belum diperiksa.

## Pertanyaan Terbuka

- Bagaimana karakterisasinya pada normalisasi vektor, ketika umpan mengubah norma kolom?
- Apakah masalahnya memiliki skema hampiran bila banyak alternatif tetap?
- Pada bobot sama, di mana tepatnya batas antara sela yang mudah dan yang sukar?
- Seberapa sukar memutuskan apakah suatu peringkat penuh dapat dicapai dengan umpan?

## Riwayat Revisi

- 2026-12-28: Ide dicatat setelah bukti utama ditelaah ulang dan pencarian literatur diulang.
