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

## Test 1: parça çıkarma

Koşu sürüyor.
