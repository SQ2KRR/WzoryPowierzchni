<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni (Oberflächenmuster) 2.0

[Polski](README.md) · [English](README.en.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md)

**Rändelungen, Texturen und 3D-Reliefs auf Modellflächen.**

Wähle Flächen und ein Muster, und das Add-on erzeugt ein druckbares Relief. Der Ausgangskörper bleibt unverändert. Es arbeitet offline. Früher hieß es Surface Studio.

| Version | Stand | Voraussetzungen | Lizenz |
|:---:|:---:|:---:|:---:|
| 2.0 | zum Testen | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Herunterladen: Version 2.0](https://github.com/SQ2KRR/WzoryPowierzchni/raw/main/wydania/WzoryPowierzchni-2.0.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Organische Textur auf einem Gehäuse, Version 1.0"><br><sub>Organische Textur auf einem Gehäuse, Version 1.0</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Rautenmuster, Version 1.0"><br><sub>Rautenmuster, Version 1.0</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Musterkatalog, Version 1.0"><br><sub>Musterkatalog, Version 1.0</sub></td>
</tr>
</table>

## Funktionen

- 182 Muster und Modi in 22 Familien: technisch, organisch und dekorativ
- Genaue Rändelung mit einstellbarer Teilung und einstellbarem Profil
- Mehrere Flächen und Zonen, Masken aus Bild oder Skizze, weiche Ränder
- Eigene Muster aus PNG, JPG, SVG oder einer mathematischen Formel
- Die Berechnung läuft in einem eigenen Prozess und lässt sich abbrechen
- Einfacher und erweiterter Modus, eine Beschreibung zu jeder Einstellung und Reliefdokumentation mit Modellansicht und verwendeten Einstellungen, gespeichert als PDF oder HTML

## Installation

**Über den Addon-Manager von FreeCAD.** Entferne eine von Hand installierte Kopie aus dem Ordner `Mod`. Trage in den Einstellungen des Managers unter **Custom repositories** die Adresse `https://github.com/SQ2KRR/WzoryPowierzchni` und den Branch `main` ein. Suche dann das Add-on in der Liste und installiere es.

**Von Hand aus dem Paket:**

1. Entferne den bisherigen Ordner `SurfaceStudio` aus `Mod`. Führe `App.getUserAppDataDir()` in der Python-Konsole von FreeCAD aus, um den Datenordner zu finden.
2. Entpacke das Paket nach `Mod`. Der Ordner heißt weiterhin `SurfaceStudio`, damit sich frühere Projekte öffnen lassen.
3. Starte FreeCAD neu und wähle den Arbeitsbereich **Wzory Powierzchni (Surface Patterns)**.

## Erste Schritte

1. Öffne ein Modell und wähle eine oder mehrere Flächen.
2. Wähle ein Muster, zum Beispiel die Rändelung **RGE**, und stelle Teilung und Höhe ein.
3. Klicke auf **Preview on model** und dann auf **Apply pattern to selected faces**.
4. Exportiere nur das Relief als STL oder 3MF und prüfe es im Slicer.

## Vor der Verwendung

- Das Ergebnis ist ein Netz, kein Volumenkörper. Exportiere zum Drucken nur das Relief.
- Ein Relief ist auf 400 000 Dreiecke begrenzt. Das Add-on kann das Netz vergröbern und meldet das dann.
- Nach einer größeren Änderung am Körper musst du die Fläche eventuell neu auswählen. In FreeCAD 26.3 unter Linux gelangen 9 von 10 Versuchen; der misslungene betraf genau das.
- Die Oberfläche ist auf Englisch, Polnisch und Russisch vollständig, auf Deutsch nur teilweise; hier stehen die englischen Bezeichnungen der Schaltflächen.

## Dokumentation

- [Benutzerhandbuch (Polnisch)](dokumentacja/INSTRUKCJA.md)
- [Benutzerhandbuch (Englisch)](dokumentacja/MANUAL_EN.md)
- [Musterkatalog (Polnisch)](dokumentacja/KATALOG_WZOROW.md)
- [Änderungsverlauf (Polnisch)](CHANGELOG.md)
- [Ausführliche Beschreibung (Polnisch)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Fehler melden](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Lizenz

Code und Dokumentation des Projekts: [MIT](LICENSE). Bibliotheken und Materialien anderer Urheber behalten ihre eigenen Lizenzen.

---

<p align="center"><a href="https://github.com/SQ2KRR">Alle Projekte</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Projektstandard (Polnisch)</a></p>
