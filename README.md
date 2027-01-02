<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni (Surface Patterns) 2.1

**Polski** · [English](README.en.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

**Moletowanie, faktury i reliefy 3D na ścianach modeli.**

Wskazujesz ściany i wzór, a dodatek tworzy relief gotowy do druku. Bryła źródłowa zostaje bez zmian. Działa bez internetu. Dawniej Surface Studio.

| Wersja | Stan | Wymagania | Licencja |
|:---:|:---:|:---:|:---:|
| 2.1 | do prób | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Pobierz wersję 2.1](https://github.com/SQ2KRR/WzoryPowierzchni/raw/main/wydania/WzoryPowierzchni-2.1.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Faktura organiczna na obudowie, wersja 1.0"><br><sub>Faktura organiczna na obudowie, wersja 1.0</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Wzór diamentowy, wersja 1.0"><br><sub>Wzór diamentowy, wersja 1.0</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Katalog wzorów, wersja 1.0"><br><sub>Katalog wzorów, wersja 1.0</sub></td>
</tr>
</table>

## Możliwości

- 182 wzory i tryby w 22 rodzinach: techniczne, organiczne i ozdobne
- Dokładne moletowanie z regulowaną podziałką i zarysem
- Wiele ścian i stref, maski z obrazu lub szkicu, wygaszanie krawędzi
- Własne wzory z PNG, JPG, SVG lub wzoru matematycznego
- Obliczenia w osobnym procesie, z możliwością anulowania
- Tryb prosty i zaawansowany, opis każdego ustawienia oraz dokumentacja reliefu z widokiem modelu i użytymi ustawieniami, do PDF albo HTML

## Instalacja

**Z menedżera dodatków FreeCAD.** Usuń z katalogu `Mod` kopię zainstalowaną ręcznie. W ustawieniach menedżera, w tabeli **Custom repositories**, dodaj adres `https://github.com/SQ2KRR/WzoryPowierzchni` i gałąź `main`. Potem znajdź dodatek na liście i zainstaluj go.

**Ręcznie z paczki:**

1. Usuń z katalogu `Mod` poprzedni folder `SurfaceStudio`. Katalog danych pokaże `App.getUserAppDataDir()` w konsoli Pythona FreeCAD.
2. Rozpakuj paczkę do `Mod`. Folder nadal nazywa się `SurfaceStudio`, żeby otwierały się wcześniejsze projekty.
3. Uruchom FreeCAD ponownie i wybierz środowisko **Wzory Powierzchni**.

## Pierwsze kroki

1. Otwórz model i zaznacz jedną lub kilka ścian.
2. Wybierz wzór, na przykład molet **RGE**, i ustaw podziałkę oraz wysokość.
3. Naciśnij **Podgląd na modelu**, a potem **Nałóż wzór**.
4. Wyeksportuj sam relief do STL lub 3MF i sprawdź go w slicerze.

## Zanim użyjesz

- Wynikiem jest siatka, a nie bryła. Do druku eksportuj sam relief.
- Relief może mieć najwyżej 400 tysięcy trójkątów. Program może zgrubić siatkę i o tym informuje.
- Po dużej zmianie bryły program może poprosić o ponowne wskazanie ściany. W FreeCAD 26.3 pod Linuksem przeszło 9 z 10 prób, a nieudana dotyczyła właśnie tego.

## Dokumentacja

- [Instrukcja](dokumentacja/INSTRUKCJA.md)
- [Instrukcja po angielsku](dokumentacja/MANUAL_EN.md)
- [Katalog wzorów](dokumentacja/KATALOG_WZOROW.md)
- [Historia zmian](CHANGELOG.md)
- [Szczegółowy opis](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Zgłoś błąd](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Licencja

Kod i dokumentacja projektu: [MIT](LICENSE). Biblioteki i materiały innych autorów zachowują własne licencje.

---

<p align="center"><a href="https://github.com/SQ2KRR">Wszystkie projekty</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Zasady projektów</a></p>
