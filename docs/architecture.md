# Mimari

## Genel bakış

HoopSense iki ana bölümden oluşuyor:

- **Skor katmanı (`domain`):** Maçı, takımları ve 3x3 skor kurallarını biliyor.
- **Görüntü işleme katmanı (`vision`):** Videodan oyuncu, takım ve basket çıkarıyor.

Bu iki katmanın arasında `review` katmanı var. Görüntü işlemenin emin olamadığı basketleri ekrandaki skorla ya da kullanıcı onayıyla karara bağlıyor. Maç bitince `reports` katmanı rapor ve özet video üretiyor. `api` katmanı düzeltme ekranına ve rapora erişim veriyor.

Skor katmanı diğer katmanların hiçbirini tanımıyor. Basketin videodan mı yoksa elle mi girildiğini bilmiyor, kendisine gelen `GameEvent`'i kurala göre işliyor. Bu sayede skor kuralları videosuz test edilebiliyor ve ilk ayın sonunda elle girilen basketlerle çalışan bir program çıkıyor.

## Bileşenler

| Bileşen | Sınıflar | Sorumluluk | Teknoloji |
|---|---|---|---|
| Skor katmanı | `Match`, `Team`, `Player`, `GameEvent`, `Basket`, `ScoringRule`, `EventSource`, `ManualInput` | Maç durumu, skor kuralları, olayların kaydı | Saf Python |
| Görüntü işleme | `VideoAnalyzer`, `PlayerDetector`, `TeamClassifier`, `BasketDetector` | Kareleri okuma, oyuncu ve top tespiti, takım ayrımı, aday basket bulma | OpenCV, NumPy, Apache-2.0 lisanslı tespit modeli |
| Doğrulama | `ScoreboardVerifier`, `ReviewQueue` | Aday basketi ekrandaki skorla karşılaştırma, emin olunamayanları kullanıcıya sorma | Python, OpenCV |
| Raporlar | `MatchReport`, `HighlightVideo` | Skor akışı, sayı serileri, 1'lik ve 2'lik dağılımı, özet video | Python, OpenCV |
| API | FastAPI uç noktaları | Düzeltme ekranı, rapor indirme | FastAPI |

`MatchReport` ve `HighlightVideo` isimleri geçici. Nisan ayında bu kısım yazılırken netleşecek.

## Sınıf ilişkileri

```mermaid
classDiagram
    class Match
    class Team
    class Player
    class ScoringRule
    class GameEvent {
        <<abstract>>
    }
    class Basket
    class Foul
    class EventSource {
        <<abstract>>
    }
    class ManualInput
    class VideoAnalyzer
    class PlayerDetector {
        <<abstract>>
    }
    class TeamClassifier
    class BasketDetector
    class ScoreboardVerifier
    class ReviewQueue

    Match --> "2" Team
    Team --> "*" Player
    Match --> ScoringRule
    Match --> "*" GameEvent
    GameEvent <|-- Basket
    GameEvent <|-- Foul
    EventSource <|-- ManualInput
    EventSource <|-- VideoAnalyzer
    EventSource ..> GameEvent : üretir
    VideoAnalyzer --> PlayerDetector
    VideoAnalyzer --> TeamClassifier
    VideoAnalyzer --> BasketDetector
    BasketDetector ..> ScoreboardVerifier : aday basket
    ScoreboardVerifier ..> ReviewQueue : emin değilse
    ReviewQueue ..> Match : onaylanırsa Basket ekler
```

`Foul` ilk sürümde yok, sonraki aşamaya ait. Şemada yerini göstermek için duruyor.

## Veri akışı

Bir maç videosunun işlenmesi:

1. **Kurulum.** Kullanıcı videonun ilk karesinde çemberi ve saha sınırını bir kez işaretler, iki takımın forma rengini seçer. Kamera sabit olduğu için bu bilgi bütün maç boyunca geçerli.
2. **Oyuncu ve top tespiti.** `PlayerDetector` her karede oyuncuları ve topu kutuya alır. Saha sınırının dışında kalan kutular (seyirci, yedekler) atılır. Kutular kareler arasında takip edilir.
3. **Takım ayrımı.** `TeamClassifier` her oyuncu kutusunun göğüs ve sırt bölgesinden baskın rengi çıkarır, maç başında seçilen iki renkten yakın olana atar. Hakemin siyah-beyaz forması ayrı bir sınıf.
4. **Basket tespiti.** `BasketDetector` topun çemberin üstünden girip altından çıktığı ardışık kareleri arar. Sonuç üç seçenekten biri: girdi, girmedi, emin değilim.
5. **Doğrulama.** "Girdi" ya da "emin değilim" denen her basket `ScoreboardVerifier`'a gider. Ekranda skor varsa basketten sonraki birkaç saniyede skorun değişip değişmediğine bakılır. Karar çıkmazsa basket `ReviewQueue`'ya girer.
6. **Kullanıcı onayı.** Kullanıcı düzeltme ekranında birkaç saniyelik klibi izler, "girdi" ya da "girmedi" der. Onaylanan basket `Match`'e eklenir, reddedilen silinir.
7. **Skor.** `Match`, basketi son topa sahip olan oyuncunun takımına yazar ve `ScoringRule`'a göre puanlar (3x3: yay içi 1, yay dışı 2; 21 sayıya ulaşan takım kazanır).
8. **Çıktılar.** Maç bitince skor akışı, rapor ve basket anlarından özet video üretilir.

Elle giriş yolunda 2-6 arası adımlar yok: `ManualInput` doğrudan `Basket` üretip `Match`'e verir.

- Girilen basketler sırada bekler, `send_to` onları girildikleri sırayla `Match`'e ekler. Skor o zaman değişir.
- Forma numarası yazılırsa oyuncu sayıyı atan takımda aranır, bulunamazsa hata verilir. Numara yazmak zorunlu değil.
- Basketin kurala uygun olup olmadığına `ManualInput` değil `Match` bakar. `Match` bir basketi reddederse arkasındakiler sırada kalır.

```mermaid
sequenceDiagram
    participant V as VideoAnalyzer
    participant B as BasketDetector
    participant S as ScoreboardVerifier
    participant Q as ReviewQueue
    participant U as Kullanıcı
    participant M as Match

    V->>B: kareler, oyuncu ve top kutuları
    B->>S: aday basket
    alt ekrandaki skor doğruluyor
        S->>M: Basket
    else karar çıkmıyor
        S->>Q: emin olunamayan basket
        Q->>U: klip
        U->>Q: girdi / girmedi
        Q->>M: onaylanırsa Basket
    end
```

## Teknoloji seçimleri ve gerekçeleri

- **Python 3.12:** Görüntü işleme ve makine öğrenmesi kütüphanelerinin büyük kısmı Python'da. Nesne yönelimli tasarım için de yeterli.
- **OpenCV, NumPy:** Video okuma, kare kırpma, renk çıkarma ve çizim için standart araçlar.
- **Apache-2.0 lisanslı tespit modeli (RT-DETR, RF-DETR ya da YOLOX):** Ultralytics YOLO'nun AGPL-3.0 lisansı ürünü kapalı kaynak sunmayı ücretli lisansa bağlıyor. HoopSense ileride kulüplere sunulabileceği için baştan Apache-2.0 seçildi. Şubat ayında hız ve doğruluk denemesiyle aralarından biri seçilecek. Modelin kodunun ve ağırlıklarının lisansı ayrı ayrı kontrol edilecek.
- **Model soyut bir sınıfın arkasında:** Kodun geri kalanı modeli değil `PlayerDetector`'ı çağırıyor. Modeller karşılaştırılırken ya da model değiştirilirken sadece alt sınıf değişiyor.
- **FastAPI:** Düzeltme ekranı için küçük bir API yeterli. FastAPI hızlı kuruluyor ve otomatik API belgesi çıkarıyor.
- **pytest, ruff:** Testler ve kod stili kontrolü. İkisi de GitHub Actions'ta her pull request'te çalışıyor.

## Klasör yapısı

```
.
├── implementation_plan.md
├── README.md
├── docs/
│   └── architecture.md
├── src/
│   └── hoopsense/
│       ├── cli.py       elle skor tutma aracı (python -m hoopsense)
│       ├── domain/      Match, Team, Player, GameEvent, ScoringRule, EventSource, ManualInput
│       ├── vision/      VideoAnalyzer, PlayerDetector, TeamClassifier, BasketDetector
│       ├── review/      ScoreboardVerifier, ReviewQueue
│       ├── reports/     maç raporu, özet video
│       └── api/         FastAPI uç noktaları
├── tests/
│   ├── unit/
│   └── integration/
└── data/                videolar ve kareler (.gitignore, repoya girmez)
```

## Veri kuralları

- Video dosyaları ve videodan alınan kareler `data/` klasöründe duruyor ve repoya girmiyor.
- Entegrasyon testleri için gereken kısa klip de `data/` altında. Testler klip yoksa atlanıyor, böylece CI video olmadan çalışıyor.
- Kulüp videoları yalnızca kulüple paylaşılıyor. Çocuk oyuncu varsa işleme başlamadan velilerden yazılı izin alınıyor.

## Başarı kriterleri

Bkz. [implementation_plan.md](../implementation_plan.md) bölüm 5.
