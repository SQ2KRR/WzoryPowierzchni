<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni 1.0.0

**Polski** · [English](README.en.md) · [Русский](README.ru.md)

**Moletowanie, faktury i reliefy 3D na ścianach modeli.**

Wskazujesz ściany i wzór, a dodatek tworzy relief gotowy do druku. Bryła źródłowa zostaje bez zmian. Działa bez internetu. Dawniej Surface Studio.

| Wersja | Stan | Wymagania | Licencja |
|:---:|:---:|:---:|:---:|
| 1.0.0 | do prób | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Pobierz wersję 1.0.0](https://github.com/SQ2KRR/WzoryPowierzchni/archive/refs/heads/main.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Faktura organiczna na obudowie"><br><sub>Faktura organiczna na obudowie</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Wzór diamentowy"><br><sub>Wzór diamentowy</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Katalog wzorów"><br><sub>Katalog wzorów</sub></td>
</tr>
</table>

## Możliwości

- 100 wzorów technicznych, organicznych i ozdobnych
- Dokładne moletowanie z regulowaną podziałką i zarysem
- Wiele ścian i stref, maski z obrazu lub szkicu, wygaszanie krawędzi
- Własne wzory z PNG, JPG, SVG lub wzoru matematycznego
- Obliczenia w osobnym procesie, z możliwością anulowania

## Instalacja

1. Pobierz i rozpakuj ZIP.
2. W FreeCAD uruchom makro `Zainstaluj_SurfaceStudio.FCMacro` i wskaż pobrany ZIP.
3. Uruchom FreeCAD ponownie. Na liście środowisk dodatek ma jeszcze starą nazwę **Surface Studio**.

## Zanim użyjesz

- Wynikiem jest siatka, a nie bryła. Do druku eksportuj sam relief.
- Relief może mieć najwyżej 400 tysięcy trójkątów. Program może zgrubić siatkę i o tym informuje.
- Używane w FreeCAD 26.3 pod Windows. Linuksa i macOS nie sprawdzono w działającym programie.

## Dokumentacja

- [Instrukcja](dokumentacja/INSTRUKCJA.md)
- [Instrukcja po angielsku](dokumentacja/MANUAL_EN.md)
- [Katalog wzorów](dokumentacja/KATALOG_WZOROW.md)
- [Wersja testowa 1.2.0-rc.1](https://github.com/SQ2KRR/WzoryPowierzchni/releases/tag/v1.2.0-rc.1)
- [Historia zmian](CHANGELOG.md)
- [Szczegółowy opis](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Zgłoś błąd](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Licencja

Kod i dokumentacja projektu: [MIT](LICENSE). Biblioteki i materiały innych autorów zachowują własne licencje.

---

<p align="center"><a href="https://github.com/SQ2KRR">Wszystkie projekty</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Zasady projektów</a></p>
