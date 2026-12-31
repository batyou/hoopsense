<div align="center">

# 🏀 HoopSense

**One fixed camera watches the game, HoopSense keeps the score.**<br>
No sensors, no special ball. Starting with 3x3 basketball.

[![CI](https://github.com/batyou/hoopsense/actions/workflows/ci.yml/badge.svg)](https://github.com/batyou/hoopsense/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Tested with pytest](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![Status: early development](https://img.shields.io/badge/status-early%20development-E4572E)

[At a glance](#-at-a-glance) · [Quick start](#-quick-start) · [How it works](#-how-it-works) · [Shot value](#-expected-shot-value) · [Roadmap](#-roadmap) · **[Türkçe](#-türkçe)**

<img src="docs/images/overview.svg" alt="Illustration: players in team-colored boxes, the score, the list of baskets and a question about an unclear shot" width="900">

</div>

## ✨ At a glance

Small clubs often write the score on paper, or do not keep it at all. HoopSense aims to get it from the match video.

| | What it does | Status |
|---|---|---|
| 🧮 **Score rules** | Keeps a 3x3 score, rejects baskets the rules do not allow, ends the match at 21 | ✅ Works |
| ⌨️ **Manual entry** | Type baskets while you watch, see the score after each one | ✅ Works |
| 🎥 **Video score** | Finds players, separates teams by jersey color, detects baskets | 📅 Planned |
| ❓ **Asks when unsure** | Shows a short clip and asks if the ball went in, so a wrong score does not stay hidden | 📅 Planned |
| 📊 **Match report** | Score timeline, scoring runs, highlight video | 📅 Planned |
| 🎯 **Expected shot value** | Compares a player's day with what they usually make | 💡 After 1.0 |

## 🚀 Quick start

You need Git and Python 3.12 or newer.

```shell
git clone https://github.com/batyou/hoopsense.git
cd hoopsense
python -m pip install -e .
```

Keep the score of a match by hand. `h` is the first team, `a` is the second:

```text
> python -m hoopsense Hawks Bulls
Type "h 2" when Hawks score 2, "a 1" when Bulls score 1.
Type "q" to quit.
Hawks 0 - 0 Bulls
> h 2
Hawks 2 - 0 Bulls
> a 1
Hawks 2 - 1 Bulls
> q
Final score: Hawks 2 - 1 Bulls
```

The match ends by itself when a team reaches 21. Put a name with a space in quotes: `"Red Foxes"`.

You can also use it from Python. Save this as `example.py` and run it with `python example.py`:

```python
from hoopsense.domain import Basket, Match, Team

hawks = Team("Hawks", "red")
bulls = Team("Bulls", "white")
match = Match(hawks, bulls)  # 3x3: baskets are worth 1 or 2, first to 21 wins

match.add_event(Basket(hawks, time_s=12.5, points=2))
match.add_event(Basket(bulls, time_s=31.0, points=1))

print(match.score(hawks), "-", match.score(bulls))  # 2 - 1
```

## 🔄 How it works

Only the green part is written today. The rest is the plan.

```mermaid
flowchart LR
    V["🎥 Video"] --> P["👥 Find players<br/>and the ball"] --> T["👕 Separate teams<br/>by jersey color"] --> B{"🏀 Did it<br/>go in?"}
    B -->|yes| S["🧮 Score"]
    B -->|not sure| U["❓ Ask the user"]
    U -->|yes| S
    U -.->|"answers become<br/>training examples"| B
    S --> R["📊 Report and<br/>highlight video"]

    classDef done fill:#2A9D6F,stroke:#1F7553,color:#fff
    classDef plan fill:#33475B,stroke:#5B6B7A,color:#fff
    class S done
    class V,P,T,B,U,R plan
```

The score does not care where a basket comes from. Typed in by hand or found in a video, it follows the same rules.

### 📷 Camera

<img src="docs/images/camera-setup.svg" alt="Side view: the camera stands about 4 m high, above the 3.05 m hoop, and looks down into it" width="760">

From a low camera, a ball passing in front of the hoop can look like a basket. A camera above the hoop can see the ball go through.

## 🎯 Expected shot value

Football has xG. The idea here is similar: how many shots should this player have made today, and how many did they make?

1. Split the court into zones and count made and missed shots in each one.
2. Estimate the player's rate. With few shots the average of all players counts more, with many shots the player's own record does:

   `rate = (made + k × average) / (shots + k)`

3. Add up the rates of today's shots and compare the total with the baskets made.

**Example with invented numbers:** Ali made 12 of 20 shots from one zone, the average there is 40% and `k` is 20. His rate is (12 + 8) / 40 = **50%**. If he takes 10 shots from there today, we expect 5 baskets. If he makes 3, he is 2 below. Ten shots are few, so this can still be luck, and the report should say so.

This needs missed shots, shot locations and player identity, which will come from the video part. That is why it is planned after 1.0.

## 🧭 Roadmap

```mermaid
gantt
    title From score rules to a real club match
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    todayMarker off
    section Score
    0.1 Score rules                  :done, 2026-12-14, 2026-12-30
    0.2 Manual entry                 :active, 2026-12-25, 2027-01-02
    section Video
    0.3 Read video, mark the court   :2027-01-04, 2027-01-31
    0.4 Players and teams            :2027-02-01, 2027-02-28
    0.5 Basket detection             :2027-03-01, 2027-03-31
    section Product
    0.6 Correction screen, report    :2027-04-01, 2027-04-30
    Trial with a club's own video    :2027-05-01, 2027-05-31
    1.0 release                      :milestone, 2027-06-15, 0d
```

**First targets for the video part:** find 90% of the baskets, count at most 1 wrong basket per match, put 95% of the players in the right team. They will be measured on test matches without looking at the score on screen.

**Later ideas:** player statistics, shot map, expected shot value, marking fouls, live analysis.

Version numbers follow [SemVer](https://semver.org/) (`MAJOR.MINOR.PATCH`): MAJOR for breaking changes, MINOR for new features, PATCH for bug fixes. Before 1.0, a MINOR version can also break things. See the [releases](https://github.com/batyou/hoopsense/releases) and the [changelog](CHANGELOG.md).

## 🛠️ Development

<details>
<summary><b>Set up, test and lint</b></summary>

In PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
```

On macOS or Linux, use `.venv/bin/python` instead of `.\.venv\Scripts\python.exe`. The same checks run on every pull request.

</details>

<details>
<summary><b>Code layout</b></summary>

| Package | Job | Status |
|---|---|---|
| `domain` | Match, teams, players and score rules. Depends on no other package. | ✅ |
| `cli` | Command line tool to keep the score by hand | ✅ |
| `vision` | Finds players, teams and baskets in the video | 📅 |
| `review` | Decides unclear shots with the score on screen or the user | 📅 |
| `reports` | Match report and highlight video | 📅 |
| `api` | Backend of the correction screen | 📅 |

</details>

More detail, in Turkish: [implementation plan](implementation_plan.md) · [architecture](docs/architecture.md). Match videos are not in this repository.

Made by [Batuhan Turgut](https://github.com/batyou) during an internship at Trunçgil.

---

## 🇹🇷 Türkçe

**Tek sabit kamera maçı izler, skoru HoopSense tutar.** Sensör ya da özel top gerekmez. İlk hedef 3x3 basketbol.

Küçük kulüpler skoru çoğu zaman kâğıda yazıyor ya da hiç tutmuyor. HoopSense skoru maç videosundan çıkarmayı hedefliyor.

| | Ne yapıyor | Durum |
|---|---|---|
| 🧮 **Skor kuralları** | 3x3 skorunu tutar, kurala uymayan basketi reddeder, 21'de maçı bitirir | ✅ Çalışıyor |
| ⌨️ **Elle giriş** | Maçı izlerken basketleri yazarsın, skor her basketten sonra görünür | ✅ Çalışıyor |
| 🎥 **Videodan skor** | Oyuncuları bulur, takımları forma renginden ayırır, basketi yakalar | 📅 Planlandı |
| ❓ **Emin değilse sorar** | Kısa klibi gösterip topun girip girmediğini sorar, böylece yanlış skor gizli kalmaz | 📅 Planlandı |
| 📊 **Maç raporu** | Skor akışı, sayı serileri, özet video | 📅 Planlandı |
| 🎯 **Beklenen şut değeri** | Oyuncunun gününü kendi alışılmış isabetiyle karşılaştırır | 💡 1.0'dan sonra |

### Hızlı başlangıç

[Quick start](#-quick-start) bölümündeki üç kurulum komutunu çalıştır, sonra skoru elle tut. `h` ilk takım, `a` ikinci takım:

```text
> python -m hoopsense Hawks Bulls
Type "h 2" when Hawks score 2, "a 1" when Bulls score 1.
Type "q" to quit.
Hawks 0 - 0 Bulls
> h 2
Hawks 2 - 0 Bulls
> a 1
Hawks 2 - 1 Bulls
> q
Final score: Hawks 2 - 1 Bulls
```

Bir takım 21'e ulaşınca maç kendiliğinden biter. Boşluklu takım adını tırnak içinde yaz: `"Red Foxes"`. Python kodundan kullanmak istersen aynı bölümde kısa bir örnek var.

### Nasıl çalışacak

1. Kullanıcı videonun ilk karesinde potayı ve sahayı bir kez işaretler.
2. Program her karede oyuncuları ve topu bulur.
3. Takımları forma renginden ayırır.
4. Topun çemberden geçip geçmediğine bakar: girdi, girmedi ya da emin değilim.
5. Emin değilse kullanıcıya sorar. Verilen cevaplar modeli eğitmek için örnek olur.
6. Basketi skora ekler, maç sonunda rapor ve özet video çıkarır.

Bugün yalnızca skor kısmı yazıldı. Kamera çemberden yüksekte durmalı (yaklaşık 4 m), çünkü alçaktan bakınca potanın önünden geçen top girmiş gibi görünebilir.

### Beklenen şut değeri

Futboldaki xG'ye benzer bir fikir: bu oyuncu bugün kaç şut sokmalıydı, kaç tane soktu?

`oran = (isabet + k × ortalama) / (şut + k)`

Az şutta bütün oyuncuların ortalaması, çok şutta oyuncunun kendi geçmişi ağır basar. **Uydurma sayılarla örnek:** Ali bir bölgeden 20 şutta 12 isabet bulmuş, o bölgenin ortalaması %40, `k` de 20 olsun. Oranı (12 + 8) / 40 = **%50** çıkar. Bugün oradan 10 şut atarsa 5 isabet bekleriz. 3 isabet bulduysa beklenenin 2 altındadır. 10 şut az olduğu için bu şans da olabilir, rapor bunu da söylemeli.

Bunun için kaçan şutlar, atış yeri ve atan oyuncu gerekiyor. Bunlar video kısmından geleceği için 1.0'dan sonraya planlandı.

### Yol haritası

| Sürüm | Ne ekliyor | Planlanan |
|---|---|---|
| **0.1** | 3x3 skor kuralları ([yayımlandı](https://github.com/batyou/hoopsense/releases/tag/v0.1.0)) | Aralık 2026 |
| 0.2 | Elle basket girişi | Ocak 2027 |
| 0.3 | Video okuma, pota ve sahayı işaretleme | Ocak 2027 |
| 0.4 | Oyuncuları bulma, takımları ayırma | Şubat 2027 |
| 0.5 | Basket tespiti | Mart 2027 |
| 0.6 | Düzeltme ekranı, maç raporu, özet video | Nisan 2027 |
| 1.0 | Bir kulübün kendi videosuyla denenmiş sürüm | Haziran 2027 |

Sürüm numaraları [SemVer](https://semver.org/lang/tr/) kurallarına uyuyor (`MAJOR.MINOR.PATCH`): MAJOR uyumu bozan değişiklik, MINOR yeni özellik, PATCH hata düzeltmesi. 1.0'dan önce MINOR sürümler de uyumu bozabilir. Değişiklikler [CHANGELOG.md](CHANGELOG.md) dosyasında, ayrıntılar [uygulama planında](implementation_plan.md) ve [mimari belgesinde](docs/architecture.md).
