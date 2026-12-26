# Revizyon testleri: sonuçlar

Protokol: `docs/revizyon-testleri-protokol.md` (koşudan önce commit `0edd497`).

## Test 2: görülmemiş hücreler (2026-12-26)

128/128 koşu tamamlandı. Hücre, seed veya bütçe değiştirilmedi. 128 çözümün
hepsi, repo kodunu kullanmayan ayrı bir sayımla da doğrulandı. Ham veri ve
çözümler: `data/covering/results/revizyon-gorulmemis-20261226/`.

**Ana ölçüt: 32 hücrenin 13'ünde eşitleme (%41, %95 Wilson aralığı %26–58).**
Arşivin altında değer yok.

| İkincil ölçüt | Sonuç |
|---|---|
| t = 2 / 3 / 4 / 5 | 3/8, 4/8, 3/8, 3/8 |
| Afin yapının uygulanabildiği hücreler | 3/3 |
| Afin yapının uygulanamadığı hücreler | 10/29 |
| Tek tek koşularda eşitleme | 35/96 |
| Eşitlenemeyen 19 hücrede arşive fark | medyan %29, aralık %2–%101 |
| Başlangıç çözücüsüne karşı (ikisi de seed 0) | 29 daha iyi, 3 eşit, 0 kötü |
| Başlangıç çözücüsünün eşitlemesi | 3/32 |

**Sonradan fark edilen örüntü (protokolde yoktu, keşif amaçlı):** Arşiv
değeri en çok 50 blok olan 15 hücrenin 12'si, 50'den büyük 17 hücrenin 1'i
eşitlendi. Fark yaratan şey büyük olasılıkla çözüm boyutu.

**Yorum:** Benchmark'taki 22/29 (%76) oranı genellenemez. O 29 hücrenin 15'i
afin yapıya uyan grup olarak seçilmişti (rol `AFİN-H`), 22'si de aynı
programla daha önce koşulmuştu. Makale iki oranı yan yana vermeli.

*: arşivin alt sınırına eşit, yani optimal olduğu bilinen değer. Kalın: eşitleme.

| Hücre | Arşiv | full | seed_solver |
|---|---|---|---|
| C(66,5,2) | 225* | 237 | 297 |
| C(74,12,2) | 50 | 51–52 | 81 |
| C(76,4,2) | 475* | 496–497 | 582 |
| C(46,5,2) | 111* | 114–115 | 136 |
| C(69,23,2) | 13* | **13** | 21 |
| C(53,3,2) | 460* | **460** | 471 |
| C(81,22,2) | 19 | **19** | 36 |
| C(88,11,2) | 77 | 98 | 137 |
| C(39,8,3) | 218 | 291–292 | 363 |
| C(30,18,3) | 10 | **10** | **10** |
| C(51,24,3) | 16 | **16–18** | 39 |
| C(27,12,3) | 22 | **22–23** | 35 |
| C(47,14,3) | 67 | 107 | 134 |
| C(31,13,3) | 26 | **26–27** | 44 |
| C(66,17,3) | 89 | 179–181 | 233 |
| C(56,8,3) | 585 | 868–870 | 1115 |
| C(29,9,4) | 293 | 432–433 | 509 |
| C(23,5,4) | 1771* | 2004–2010 | 2222 |
| C(30,15,4) | 31 | 62–63 | 74 |
| C(22,6,4) | 580 | 723–726 | 802 |
| C(20,11,4) | 28 | **28** | 40 |
| C(32,20,4) | 18 | **18–19** | 30 |
| C(21,7,4) | 235 | 303–304 | 337 |
| C(31,22,4) | 10* | **10** | 14 |
| C(22,14,5) | 33 | 43–44 | 51 |
| C(23,18,5) | 10* | **10** | **10** |
| C(14,7,5) | 138 | 157 | 162 |
| C(16,6,5) | 808 | 882–886 | 947 |
| C(22,11,5) | 108 | 167 | 194 |
| C(10,6,5) | 50* | **50** | 55 |
| C(20,15,5) | 12* | **12** | **12** |
| C(22,12,5) | 63 | 103–104 | 119 |

Eşitleme (en iyi seed ≤ arşiv): full 13/32, seed_solver 3/32

## Test 1: parça çıkarma (2026-12-26)

435/435 koşu tamamlandı (dört ardışık dilim, kod değişmeden).
435 çözümün hepsi ayrı bir sayımla da doğrulandı. Ham veri ve çözümler:
`data/covering/results/revizyon-parca-cikarma-20261226/`.

**Ana ölçüt: eşitlenen hücre sayısı.** Medyan kıyası, `full` ile 3 seed'in
medyan blok sayısı farkıdır.

| Kol | Eşitleme | Kaybedilen | Medyanı kötüleşen hücre |
|---|---|---|---|
| `full` | 22/29 | – | – |
| `no_affine` | 13/29 | 9 | 10 |
| `no_tabu` | 18/29 | 4 | 11 |
| `no_ruin` | 22/29 | 0 | 2 (1 ve 2 blok) |
| `construct_only` | 16/29 | 6 | 13 |

- `full`, ağustos tablosundaki 22 eşitlemenin aynısını başka bir makinede verdi.
- 22 eşitlemenin 16'sı arama olmadan, yalnız kurulumla geliyor. Bunların 15'i
  afin yapının uygulanabildiği hücrelerdir. Yani bu benchmark'taki başarının
  büyük kısmı bilinen bir sonlu geometri yapısından gelir.
- Afin yapı kapanınca kaybedilen 9 hücre: C(32,8,4), C(27,9,3), C(32,4,3),
  C(32,16,5), C(32,17,5), C(49,7,2), C(49,8,2), C(64,4,3), C(81,9,3).
- Tabu araması kapanınca kaybedilen 4 hücre: C(20,12,4), C(23,10,3),
  C(25,16,4), C(49,8,2). C(49,8,2) iki parçaya birden muhtaç.
- Afin yapının uygulanamadığı 11 hücrede fark yaratan parça tabu aramasıdır:
  kapanınca 8'inde medyan kötüleşir.
- Söküp yeniden kurmanın, tabu araması açıkken ölçülebilir bir katkısı yok.
  Tabu kapalıyken iki hücreyi (C(13,3,2), C(21,10,3)) tek başına kurtarıyor.

| Hücre | Arşiv | full | no_affine | no_tabu | no_ruin | construct_only |
|---|---|---|---|---|---|---|
| C(7,3,2) | 7* | **7** | **7** | **7** | **7** | **7** |
| C(13,3,2) | 26* | **26** | **26** | **26** | **26** | 28–29 |
| C(32,8,4) | 620 | **620** | 1055–1058 | **620** | **620** | **620** |
| C(8,4,3) | 14* | **14** | **14** | **14** | **14** | **14** |
| C(9,3,2) | 12* | **12** | **12** | **12** | **12** | **12** |
| C(16,4,3) | 140* | **140** | **140–144** | **140** | **140** | **140** |
| C(16,8,4) | 30* | **30** | **30** | **30** | **30** | **30** |
| C(25,5,2) | 30* | **30** | **30** | **30** | **30** | **30** |
| C(27,3,2) | 117* | **117** | **117** | **117** | **117** | **117** |
| C(27,9,3) | 39* | **39** | 47–62 | **39** | **39** | **39** |
| C(32,4,3) | 1240* | **1240** | 1305–1306 | **1240** | **1240** | **1240** |
| C(32,16,5) | 62* | **62** | 190 | **62** | **62** | **62** |
| C(32,17,5) | 62 | **62** | 137–138 | **62** | **62** | **62** |
| C(49,7,2) | 56* | **56** | 68–69 | **56** | **56** | **56** |
| C(49,8,2) | 49 | **49** | 51–52 | 54 | **49** | 56 |
| C(64,4,3) | 10416* | **10416** | 11504–11510 | **10416** | **10416** | **10416** |
| C(81,3,2) | 1080* | **1080** | **1080** | **1080** | **1080** | **1080** |
| C(81,9,3) | 1170 | **1170** | 1879–1886 | **1170** | **1170** | **1170** |
| C(27,10,3) | 35 | 36 | 36 | 38–39 | 36 | 39 |
| C(32,18,5) | 56 | 99–100 | 100–101 | 106–107 | 99–100 | 107 |
| C(24,6,4) | 784 | 1047–1048 | 1045–1050 | 1089–1094 | 1049–1050 | 1130–1134 |
| C(28,9,3) | 56 | 57–62 | 58–66 | 78–80 | 58–69 | 82 |
| C(21,10,3) | 18 | **18** | **18** | **18** | **18** | 25 |
| C(20,12,4) | 20 | **20–21** | **20–21** | 26–27 | **20** | 28–30 |
| C(23,10,3) | 24 | **24** | **24** | 25–30 | **24** | 33 |
| C(25,16,4) | 17 | **17** | **17** | 19–21 | **17** | 22–23 |
| C(30,12,3) | 30 | 31 | 31 | 43 | 31 | 44–45 |
| C(30,9,3) | 66 | 90 | 90 | 98–100 | 90–91 | 100–102 |
| C(22,15,5) | 22 | 29–30 | 28–30 | 31–32 | 28–30 | 32–34 |

Eşitleme (en iyi seed ≤ arşiv): full 22/29, no_affine 13/29, no_tabu 18/29, no_ruin 22/29, construct_only 16/29
