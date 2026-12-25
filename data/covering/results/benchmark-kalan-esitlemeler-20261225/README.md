# Benchmark'ın sertifikası eksik eşitlemeleri (2026-12-25'te yeniden üretildi)

Makaledeki 22 eşitlemenin 16'sının nihai programla üretilmiş çözüm dosyası
repodaydı. Kalan altısı burada: C(7,3,2)=7, C(13,3,2)=26, C(21,10,3)=18,
C(20,12,4)=20, C(23,10,3)=24, C(25,16,4)=17.

Dosyalar 13 Ağustos benchmark koşusunun özgün çıktıları DEĞİLDİR (onlar
kayıp). Aynı program (`evolve/artifacts/best_v32_thinking_620_20260811.py`),
aynı seed (0) ve protokoldeki sürelerle yeniden üretildi. Hepsi doğrulandı:

```
python verify_cover.py <v> <k> <t> C<v>-<k>-<t>-cost<N>.txt
```

**Ek: C(22,15,5)=22.** Bu dosya nihai programla değil, kırılma öncesi
programla üretildi (`best_v32_smoke_20260811.py`, seed 0, 60 sn). Nihai
program aynı hücrede 29-30'da kalıyor; yani nihai program bu hücrede
öncekine göre geriledi. Arşiv değeri 22'dir.
