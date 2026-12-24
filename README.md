# HoopSense

[![CI](https://github.com/batyou/hoopsense/actions/workflows/ci.yml/badge.svg)](https://github.com/batyou/hoopsense/actions/workflows/ci.yml)

Basketball score and match analysis from a single fixed camera.

**English** | [Türkçe](#türkçe)

HoopSense is a Python project that extracts the score of a basketball game from the video of a single camera fixed by the court. It finds the players, separates the teams by jersey color, catches the moment the ball goes through the hoop and adds the points to that team. When it is not sure about a shot, it asks the user.

The first target is 3x3 basketball. The project is being developed between December 2026 and June 2027 as part of an internship at Trunçgil.

## Status

The 3x3 scoring layer is written and tested: players, teams, baskets, the scoring rule and the match. It keeps the score and ends the match when a team reaches 21. It is only used from Python code for now.

Next step: a command line tool to enter baskets by hand. Video analysis has not started yet.

## Development

Requires Python 3.12. In the project folder (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
```

On macOS or Linux, run `source .venv/bin/activate` and then use `pip install -e ".[dev]"`, `pytest` and `ruff check .` directly.

The development tools and their versions are listed in `pyproject.toml`, so they are not repeated here.

## Documents (in Turkish)

- [Implementation plan](implementation_plan.md): goals, scope, timeline, risks
- [Architecture](docs/architecture.md): layers, classes, data flow

## Data

Video files and frames taken from them are not in this repository. They are kept locally in the `data/` folder.

## Developer

Batuhan Turgut, [github.com/batyou](https://github.com/batyou)

---

## Türkçe

HoopSense, sahaya sabit konmuş tek bir kameranın videosundan basketbol maçının skorunu çıkaran bir Python projesi. Oyuncuları buluyor, forma renginden takımlarını ayırıyor, topun potadan geçtiği anı yakalıyor ve sayıyı o takıma yazıyor. Emin olmadığı şutları kullanıcıya soruyor.

İlk hedef 3x3 basketbol. Proje Trunçgil stajı kapsamında Aralık 2026 - Haziran 2027 arasında geliştiriliyor.

**Durum:** 3x3 skor katmanı yazıldı ve test edildi: oyuncular, takımlar, basketler, skor kuralı ve maç. Skoru tutuyor, bir takım 21 sayıya ulaşınca maçı bitiriyor. Şimdilik sadece Python kodundan kullanılabiliyor.

Sıradaki adım, basketleri elle girmek için bir komut satırı aracı. Video analizi henüz başlamadı.

Kurulum komutları yukarıdaki [Development](#development) bölümünde. Video dosyaları ve videodan alınan kareler bu repoda yer almıyor, yerelde `data/` klasöründe tutuluyor.
