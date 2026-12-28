# Hafta 2: Skor kuralları ve maç

21-25 Aralık 2026.

## Hedef

`GameEvent`, `Basket`, 3x3 için `ScoringRule` ve `Match`.

## Ne çıktı

| İş | PR | Durum |
|---|---|---|
| `Team.player_by_number` | #23 | `main`'de |
| `ScoringRule` ve `THREE_ON_THREE` | #24 | `main`'de |
| `Match` | #25, #26 | `main`'de |
| `Player` ve `Team` kontrolleri | #28 | İncelemede |
| README durum bölümü | #30 | İncelemede |

Hedefteki dört sınıf da `main`'de. Kod iki takımın skorunu tutuyor, kuralın izin vermediği basketi reddediyor ve bir takım 21'e ulaşınca maçı bitiriyor.

3. haftanın işi olan `EventSource` da başladı (#15).

## Neler iyi gitti

- İzin verilen puanlar iki yerde yazılıydı, Berkay Bey fark etti. Artık tek kaynak `ScoringRule`.
- Ümit Bey'in "önemli" dediği önerilerin hepsi merge'den önce koda girdi.

## Neler aksadı

- #25 yanlışlıkla `main` yerine `feat/scoring-rule` dalına merge oldu. Aynı kod #26 ile `main`'e alındı, #26 ayrıca incelenmedi.
- #24, Berkay Bey'in değişiklik isteği GitHub'da açık görünürken merge oldu. İstediği düzeltme koddaydı.
- İsteğe bağlı bazı öneriler not edilmediği için unutuldu, hafta sonunda toplandı.

## Sonraki hafta için karar

- Yeni dallar güncel `main`'den açılacak.
- Merge'den önce hedef dala ve bütün inceleyenlerin durumuna bakılacak.
- Ertelenen her öneri için issue açılacak.

## Sıradaki hedef

Hafta 3 (28 Aralık - 1 Ocak): `ManualInput`, basketleri elle girmek için komut satırı aracı, entegrasyon testi ve README örneği.
