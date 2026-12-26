# Revizyon testleri: protokol

Tarih: 2026-12-26. Bu dosya, hücre listesi ve kod, protokol koşularından
**önce** commit'lenmiştir. Sonuçlar ayrı bir dosyaya yazılır. Testler
**LLM çağrısı içermez**: ikisi de sabit bir programı koşturur.

TELO hakem raporundan sonra makale, 29 hücrelik doğrulanmış sonuçlar
etrafında yeniden kuruluyor. İki soru açıktı:

1. **Parça çıkarma:** Eşitlemeler programın hangi parçasından geliyor?
2. **Görülmemiş hücreler:** Program, sonuçları bilinmeden seçilen
   hücrelerde ne yapıyor?

## Ortak koşullar

- Program: `evolve/artifacts/best_v32_thinking_620_20260811.py`. SHA-256'sı
  `problems/covering/ablation.py` içinde sabittir, her koşuda kontrol edilir.
- Seed 0, 1, 2. Hücreye özel ayar yok.
- Her çıktı `evaluate_text` ile kesin sayılır. Programın bildirdiği sayı
  kullanılmaz. Süre aşımında diskteki son çözüm puanlanır.
- Bütün kollar aynı makinede, tuzlu hash ile karıştırılmış sırada koşar.
  Bulut konteyneri: 4 sanal çekirdek, 3 paralel iş. Paylaşımlı donanım
  olduğu için süre bütçeli sonuçlar makineye göre değişebilir. Bu yüzden
  ağustos tablosuyla değil, aynı koşudaki `full` koluyla kıyaslanır.
- Arşiv değeri programa verilmez. Kıyas, `targets.csv` içindeki 1 Mart 2026
  tarihli donmuş kopyayladır. **Makaleye yazmadan önce canlı siteyle
  karşılaştırılacak.**

## Test 1: parça çıkarma

29 benchmark hücresi, ağustos bütçeleriyle (60, 120 veya 300 sn), 5 kol:

| Kol | Değişiklik |
|---|---|
| `full` | yok |
| `no_affine` | afin yapı kapalı, kurulum açgözlü |
| `no_tabu` | sabit boyutlu tabu araması kapalı |
| `no_ruin` | söküp yeniden kurma kapalı |
| `construct_only` | yalnız kurulum ve fazlalık eleme |

**Ana ölçüt:** kol başına eşitlenen hücre sayısı (3 seed'in en iyisi ≤ arşiv).
**İkincil:** hücre başına `full` ile blok farkı (3 seed'in medyanı).
Bu hücrelerin `full` sonuçları önceden bilindiği için test açıklayıcıdır,
genelleme kanıtı değildir.

## Test 2: görülmemiş hücreler

- **Çerçeve:** `targets.csv` içinde 2 ≤ t ≤ 5, C(v,t) ≤ 50.000 ve arşiv
  değeri 10–2000 olan hücreler. Sınırlar bellek, süre ve önemsiz küçük
  hücreler içindir.
- **Dışlama:** repoda (main ve PR 1 dalı) adı geçen bütün hücreler ile
  25 Aralık planında ölçülenler (`seen_cells.csv`). Repoya yazılmamış yerel
  bir koşu varsa bu yöntem onu yakalayamaz.
- **Seçim:** her t için SHA-256(`telo-unseen-20261226:v,k,t`) sırasındaki ilk
  8 hücre, toplam 32 (`unseen_cells.csv`). `select` komutu listeyi yeniden üretir.
- **Koşu:** hücre başına 120 sn. `full` 3 seed, başlangıç çözücüsü
  (`seed_solver`) seed 0.

**Ana ölçüt:** 32 hücrede eşitleme sayısı (3 seed'in en iyisi ≤ arşiv),
%95 Wilson aralığıyla. Örnek t'ye göre katmanlı olduğu için oran, arşivin
tamamına değil bu katmanlı örneğe aittir.
**İkincil:** t'ye göre kırılım, afin yapının uygulanabildiği ve
uygulanamadığı hücreler, tek seed'lik eşitleme oranı, arşive göre yüzde fark,
başlangıç çözücüsüyle kıyas.

**Kayıt:** Araç denenirken ilk çekilen 32 hücrede 5 saniyelik bir deneme
yanlışlıkla başlatıldı. Sonuçlarına bakılmadan durduruldu ve silindi. O 32
hücre de dışlama listesine eklendi, aynı kuralla sonraki 32 hücre çekildi.

## Kurallar

- Sonuca bakıp hücre, kol, seed veya bütçe değiştirilmez. Bütün satırlar
  raporlanır, olumsuz olanlar dahil.
- Kesilen koşu kaldığı yerden sürer, biten satır yeniden koşulmaz.
- Arşivin altında bir değer çıkarsa bu yalnızca **aday**dır: bağımsız
  doğrulama ve canlı site kontrolü olmadan iddia edilmez.

## Komutlar

```bash
python -m problems.covering.paper_tests run --test unseen --out runs/revizyon/unseen --jobs 3
```

```bash
python -m problems.covering.paper_tests run --test ablation --out runs/revizyon/ablation --jobs 3
```

```bash
python -m problems.covering.paper_tests report --test unseen --out runs/revizyon/unseen
```
