# Hafta 1: Kurulum, Player ve Team

14-18 Aralık 2026. Bu rapor 25 Aralık'ta, commit ve PR geçmişine bakılarak yazıldı.

## Hedef

Repo kurulumu, plan ve mimari belgesi, CI, `Player` ve `Team` sınıfları.

## Ne çıktı

| İş | PR | Hafta sonundaki durum |
|---|---|---|
| README ve `.gitignore` | #1 | Onaylandı |
| Paket iskeleti, pytest, ruff | #2 | Onaylandı |
| `Player` | #19 | Düzeltmeden sonra onaylandı |
| CI (ruff ve pytest) | #20 | Onaylandı |
| `Team` | #21 | Düzeltildi, Berkay Bey'in ikinci incelemesini bekliyordu |
| `GameEvent` ve `Basket` | #22 | Düzeltildi, Berkay Bey'in ikinci incelemesini bekliyordu |

`GameEvent` ve `Basket` 2. haftanın işiydi, öne alındı. PR'ların hepsi 22 Aralık'a kadar `main`'e girdi.

## Neler iyi gitti

- CI ilk haftada kuruldu. O günden beri her PR'da ruff ve pytest çalışıyor.
- Forma numarası metin olarak saklandı, böylece "0" ile "00" ayrı kaldı.

## Neler aksadı

- Aynı eksik üç PR'da tekrar etti: dışarıdan gelen değerin tipi kontrol edilmiyordu (#19, #21, #22).
- PR'lar birbirinin üstüne kuruldu. Alttaki değişince üsttekileri de güncellemek gerekti.

## Sonraki hafta için karar

- Yeni sınıf yazarken tip kontrolü ve testi ilk commit'lerde gelecek.
- PR zinciri kısa tutulacak.
