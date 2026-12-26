# HoopSense: Uygulama planı

## 1. Proje özeti

- **Proje adı:** HoopSense
- **Ne yapıyor:** Sahaya sabit konmuş tek bir kameranın videosundan basketbol maçının skorunu çıkarıyor. Oyuncuları buluyor, forma renginden hangi takımda olduklarını ayırıyor, topun potadan geçtiği anı yakalıyor ve sayıyı o takıma yazıyor. Emin olmadığı şutları kullanıcıya soruyor, bu yüzden skor sessizce yanlış kalmıyor.
- **Hangi problemi çözüyor:** Küçük kulüplerde maçın skoru ve istatistiği genelde kâğıda yazılıyor ya da hiç tutulmuyor. Profesyonel takip sistemleri birden fazla kamera veya sensör istiyor ve küçük bir kulübün bütçesine uymuyor.
- **Hedef kullanıcı:** Tabelası, istatistikçisi ve bütçesi olmayan küçük kulüpler, antrenörler, 3x3 turnuvası düzenleyenler.
- **İlk hedef oyun:** 3x3 basketbol. Yarım saha ve tek pota olduğu için kamera bütün oyunu tek karede görebiliyor.
- **Geliştirme videosu:** BSKT CUP 3x3 turnuvasının sabit kameralı yayını ([YouTube](https://www.youtube.com/watch?v=dwssROlretE)). Ekranda resmi skor yazdığı için sistemin doğruluğunu ölçmek mümkün. Yayını yapan Eye Sport Live'dan kullanım izni istendi.
- **Staj süresi:** Aralık 2026 - 15 Haziran 2027
- **Geliştirici:** Batuhan Turgut ([github.com/batyou](https://github.com/batyou))

## 2. Hedefler

Staj sonunda şunlar çalışıyor olacak:

- [ ] Elle girilen basketlerle 3x3 skorunu tutan, testleri yazılmış skor katmanı
- [ ] Video okuma, pota ve saha sınırını bir kez işaretleme aracı
- [ ] Oyuncu tespiti ve forma rengine göre takım ayrımı
- [ ] Basket tespiti, "girdi / girmedi / emin değilim" kararı ve ekrandaki skorla doğrulama
- [ ] Emin olunamayan şutların klibini gösteren düzeltme ekranı
- [ ] Maç raporu (skor akışı, sayı serileri, 1'lik ve 2'lik dağılımı) ve basket anlarından özet video
- [ ] Bir kulübün kendi çektiği videoyla deneme

## 3. Kapsam

| İlk sürümde | Sonraki aşamalarda |
|---|---|
| Video dosyasını okuma, kareleri işleme | Oyuncu bazında istatistik (forma numarası okuma) |
| Pota ve saha sınırını işaretleme | Şut haritası |
| Oyuncu ve top tespiti, kareler arası takip | 1'lik ve 2'lik atışı atış yerinden otomatik ayırma |
| Forma rengine göre takım ayrımı | Faul anlarını işaretleme |
| Basket tespiti ve "emin değilim" kararı | Beklenen şut değeri (futboldaki xG gibi, aşağıda) |
| Ekrandaki skorla doğrulama (skor varsa) | Canlı analiz |
| Düzeltme ekranı | Birden fazla kamera |
| Takım skoru, maç raporu, özet video | |

İlk sürüm maç bittikten sonra videoyu işliyor. Canlı çalışmıyor.

### Kamera kurulumu

Kulüplerden isteyeceğim kurulum:

- Kamera çemberden (3,05 m) yüksekte dursun. Alçak açıdan, potanın önünden geçen top girmiş gibi görünebilir. 4 m başlangıç değeri, ilk denemelerde netleşecek.
- Yandan ya da çaprazdan baksın, pota ve yarım saha hep karede olsun.
- Yatay, 1080p, mümkünse 60 kare/sn çeksin. Maç boyunca yakınlaştırma ve kaydırma olmasın.

### Kullanıcının cevaplarından öğrenme

Emin olunamayan her şutun klibi, kullanıcının "girdi" ya da "girmedi" cevabıyla birlikte saklanacak. Bu klipler basket tespitini yeniden eğitmek için etiketli örnek olacak. Model kendiliğinden öğrenmiyor, eğitim ayrı bir adım. Test maçlarının klipleri eğitimde kullanılmayacak, yoksa ölçülen doğruluk gerçeği göstermez. Kulüp videoları ancak yazılı anlaşma izin veriyorsa kullanılacak.

### Beklenen şut değeri (1.0'dan sonra)

Soru şu: bu oyuncu bugün attığı şutlardan kaçını sokmalıydı, kaçını soktu?

1. Saha bölgelere ayrılır. Her bölgede oyuncunun şutları ve isabetleri sayılır.
2. Oyuncunun o bölgedeki oranı hesaplanır: `oran = (isabet + k × ortalama) / (şut + k)`. `ortalama` bütün oyuncuların o bölgedeki isabet oranı. `k` ortalamanın ağırlığı: az şutta ortalama, çok şutta oyuncunun kendi geçmişi belirleyici olur.
3. O günkü her şutun oranı toplanır, çıkan sayı beklenen isabettir. Gerçek isabetle farkına bakılır. Oran hesabına o günün şutları katılmaz.

Uydurma sayılarla örnek: 20 şutta 12 isabet, bölge ortalaması %40, `k` = 20 ise oran (12 + 8) / 40 = %50. Bugün oradan 10 şutta 5 isabet beklenir. 3 isabet 2 eksiktir. Şutlar birbirinden bağımsız sayılırsa standart sapma √(10 × 0,5 × 0,5) ≈ 1,6 olduğu için bu fark şansla da açıklanabilir. Rapor "beklenenin altında" derken bunu da göstermeli.

`k` tahminle seçilmeyecek. Eski maçlardan hesaplanan oranın sonraki maçları en iyi tahmin ettiği değer alınacak.

Gerekenler:

- Kaçan şutların kaydı. Bugün sadece giren basketler tutuluyor.
- Atış yeri ve atan oyuncu. İkisi de video kısmından gelecek.
- Birden fazla maçın verisi.

## 4. Mimari (özet)

Ayrıntılar: [docs/architecture.md](docs/architecture.md)

Skor kurallarını bilen kısım ile görüntüyü işleyen kısım birbirinden ayrı. Skor katmanı bir basketin videodan mı yoksa elle mi geldiğini bilmiyor. Olayı alıp kurala göre işliyor.

| Paket | İçindeki sınıflar | Görevi |
|---|---|---|
| `domain` | `Match`, `Team`, `Player`, `GameEvent`, `Basket`, `ScoringRule`, `EventSource`, `ManualInput` | Maç, takımlar ve skor kuralları. Hiçbir pakete bağımlı değil. |
| `vision` | `VideoAnalyzer`, `PlayerDetector`, `TeamClassifier`, `BasketDetector` | Videodan oyuncu, takım ve basket çıkarmak |
| `review` | `ScoreboardVerifier`, `ReviewQueue` | Emin olunamayan basketi ekrandaki skorla ya da kullanıcı onayıyla karara bağlamak |
| `reports` | maç raporu, özet video | Maç sonu çıktıları |
| `api` | FastAPI uç noktaları | Düzeltme ekranının ve raporun arkasındaki API |

Bir basketin yolu: `BasketDetector` aday basketi bulur, `ScoreboardVerifier` ekrandaki skorla karşılaştırır. Karar çıkmazsa basket `ReviewQueue`'ya girer. Kullanıcı onaylarsa `Basket` olarak `Match`'e eklenir.

**Teknoloji yığını**

| Araç | Ne için |
|---|---|
| Python 3.12 | Bütün proje |
| OpenCV, NumPy | Video okuma, renk çıkarma, çizim ve kırpma |
| Nesne tespit modeli | Oyuncu ve top tespiti. Apache-2.0 lisanslı adaylar: RT-DETR, RF-DETR, YOLOX |
| FastAPI | Düzeltme ekranı ve rapor API'si |
| pytest, ruff | Testler ve kod stili kontrolü |
| GitHub Projects, GitHub Actions | Scrumban panosu, her pull request'te otomatik test ve lint |

**İki tasarım kararı**

1. **Model bir sınıfın arkasında.** Kodun geri kalanı modeli doğrudan çağırmıyor, soyut `PlayerDetector` sınıfını çağırıyor. Model değişirse sadece onun alt sınıfı değişiyor.
2. **Apache-2.0 lisanslı model.** Ultralytics YOLO AGPL-3.0 lisanslı. Bu lisansla ürünü kapalı kaynak sunmak için ücretli lisans gerekiyor. HoopSense ileride kulüplere sunulabileceği için Apache-2.0 lisanslı bir modelle başlıyorum. Seçtiğim modelin kodunun ve hazır ağırlıklarının lisansını ayrı ayrı kontrol edeceğim.

## 5. Başarı kriterleri (Definition of Done)

Her pull request için:

- 0 build hatası, 0 lint hatası (`ruff check` temiz)
- İlgili birim testleri yazılmış ve geçiyor; video hattı için kısa bir klip üzerinde uçtan uca entegrasyon testi geçiyor
- Dokümantasyon güncel (README, `docs/architecture.md`, gerekirse bu plan)
- Sprint review raporu hazır

Projeye özel ölçütler (ilk hedefler; ilk ölçümden sonra güncellenecek):

| Ölçüt | İlk hedef | Nasıl ölçülür |
|---|---|---|
| Basket tespiti | %90 doğru | Test maçlarında sistemin bulduğu basketler ile ekrandaki resmi skorun karşılaştırılması |
| Yanlış basket | Maç başına en fazla 1 | Sistemin "girdi" dediği ama skorda olmayan şutlar |
| Takım ayrımı | %95 doğru | Elle etiketlenmiş karelerde oyuncunun doğru takıma atanma oranı |
| Onaya düşen şut | Maç başına en fazla 5 | Kullanıcının izlemesi gereken klip sayısı |

Test maçlarında sistem ekrandaki skora bakmadan sayıyor. Skor yalnızca sonucu karşılaştırmak için okunuyor.

## 6. Çalışma yöntemi

- **Görev yönetimi:** GitHub Projects üzerinde Scrumban panosu
  - Kolonlar: Yapılacak → Devam ediyor (en fazla 2) → İncelemede (en fazla 2) → Bitti
  - Her görev için ayrı bir issue açılıyor. Birlikte giden işler bir ana issue altında toplanıyor.
  - Milestone'lar haftalık sprint olarak kullanılıyor.
  - WIP limiti doluysa yeni iş çekilmiyor, önce eldeki iş bitiriliyor.
- **Git akışı:**
  - `main` dalına doğrudan push yok.
  - Her görev için ayrı dal: `feat/...`, `fix/...`, `docs/...`, `test/...`, `refactor/...`
  - Küçük, tek işe odaklı commit'ler ve anlamlı mesajlar. Örnekler:
    - `feat(domain): add Basket class`
    - `test(domain): cover 2-point basket from beyond the arc`
    - `fix(vision): ignore referee in team classification`
  - Gün sonunda `Closes #<issue>` ile pull request, mentor incelemesinden sonra merge.
- **Günlük ritim:** Sabah daily stand-up (dün ne yaptım, bugün ne yapacağım, nerede takıldım). Her gün commit ve staj defterine o günün teknik özeti ile PR bağlantısı.
- **Sprint sonu:** Haftanın kısa review ve retrospektif notu [docs/sprints](docs/sprints) klasörüne yazılıyor.
- **Blog:** Paneldeki blog sekmesine staj boyunca teknik yazılar. Konu adayları: forma rengiyle takım ayırma, AGPL ile Apache-2.0 farkı, skoru doğrulamak için ekrandaki tabelayı kullanmak.

## 7. Yol haritası

### Aralık: haftalık

| Hafta | Hedef | Çıktı |
|---|---|---|
| 14-18 Aralık | Repo kurulumu, bu plan, mimari belgesi, CI (ruff + pytest), `Player` ve `Team` sınıfları | Public repo, `implementation_plan.md`, `docs/architecture.md`, çalışan GitHub Actions |
| 21-25 Aralık | `GameEvent`, `Basket`, 3x3 için `ScoringRule` (içeriden 1, yay dışından 2, 21 sayıda maç biter), `Match` | Skor kurallarının birim testleri |
| 28 Aralık - 1 Ocak | `EventSource`, `ManualInput`, basketleri elle girmek için komut satırı aracı | Elle girilen basketlerle 3x3 skorunu tutan program ve entegrasyon testi |

### Ocak - Haziran: aylık

Her ayın işleri ay başında haftalık milestone'lara ve issue'lara bölünüyor. Bir ay gecikirse ek özellikler bırakılıyor, skor sistemi ve düzeltme ekranı korunuyor.

| Ay | Hedef | Ay sonunda çalışan |
|---|---|---|
| Ocak | Video okuma, pota ve saha sınırını işaretleme aracı, BSKT CUP videosundan seçili bölümlerin etiketlenmesi | Etiketli test seti ve işaretleme aracı |
| Şubat | Model denemeleri ve seçimi, oyuncu tespiti, kareler arası takip, forma rengine göre takım ayrımı | Oyuncuları takım rengiyle kutulayan video çıktısı |
| Mart | Basket tespiti, "emin değilim" kararı, ekrandaki skorla doğrulama | İlk otomatik skor ve doğruluk ölçümü |
| Nisan | Düzeltme ekranı, maç raporu, özet video, küçük bir kulübe tanıtım | Kulübe gösterilebilir prototip |
| Mayıs | Kulübün kendi videosuyla deneme, çıkan hataların düzeltilmesi, zaman kalırsa şut haritası | Gerçek kulüp videosunda çalışan sürüm |
| 1-15 Haziran | Son testler, belgeler, kurulum rehberi, sunum, staj defteri çıktısı | Teslim, sertifika ve transkript |

## 8. Riskler

| Risk | Önlem |
|---|---|
| Eye Sport Live izin vermez ya da cevap gelmez | Kod videoya bağlı değil, geliştirme sürer. README'de maç karesi yerine kendi şemalarımı kullanırım. Test için Creative Commons lisanslı bir video ya da kulübün çektiği bir klip kullanırım. |
| Basket tespiti tutmaz (top küçük, oyuncular potayı kapatıyor) | Emin olunamayan şutlar ekrandaki skorla karşılaştırılır, kalanlar düzeltme ekranında onaylanır. İlk sürümün hedefi takım skoru. |
| Formalar birbirine yakın (kırmızı ve turuncu) | Maç başında iki takımın rengini kullanıcı seçer. İlk denemeler kırmızı-mavi maçla yapılır. |
| Hakem, yedekler ve seyirci oyuncularla karışır | Saha dışı maskelenir. Hakemin siyah-beyaz forması ayrı bir sınıf olur. |
| Bilgisayarım videoyu hızlı işleyemez | İlk sürüm canlı çalışmaz. Gerekirse kare atlanır ya da çözünürlük düşürülür. |
| Deneme için kulüp bulunamaz | Pahalı kurulum gerekmiyor, sabit duran bir telefon yeter. Bir kulüp kabul etmezse sıradakine gidilir. |
| Kulüp videolarında çocuk oyuncular var (KVKK) | Velilerden yazılı izin alınır. Kulüp videoları GitHub'a girmez. |
| Model lisansı ticari kullanıma uymaz | Baştan Apache-2.0 lisanslı model. Model `PlayerDetector` arkasında olduğu için değişirse sadece o sınıf değişir. |
| Takvim kayar | Her ayın sonunda çalışan bir sürüm var. Gecikmede şut haritası ve faul gibi ek özellikler bırakılır. |

## 9. Veri ve lisans kuralları

- Video dosyaları ve videodan alınan kareler repoya girmiyor. `data/` klasörü `.gitignore`'da.
- README'de maç karesi ancak Eye Sport Live izin verirse, kaynak gösterilerek kullanılacak.
- Kulüplerle denemeden önce yazılı anlaşma yapılacak: deneme süresi, videoların kime ait olduğu, nerede saklanacağı.
- Staj sırasında yazılan kodun sahipliği ve ileride ticari kullanımı Trunçgil ile konuşulup yazılı hale getirilecek.
