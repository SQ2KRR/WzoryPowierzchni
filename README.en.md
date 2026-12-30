<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni 1.0.0

[Polski](README.md) · **English** · [Русский](README.ru.md)

**Knurling, textures and 3D reliefs on model faces.**

Select faces and a pattern, and the add-on creates a printable relief. The source solid stays unchanged. It works offline. Formerly Surface Studio.

| Version | Status | Requires | Licence |
|:---:|:---:|:---:|:---:|
| 1.0.0 | for testing | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Download version 1.0.0](https://github.com/SQ2KRR/WzoryPowierzchni/archive/refs/heads/main.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Organic texture on an enclosure"><br><sub>Organic texture on an enclosure</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Diamond pattern"><br><sub>Diamond pattern</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Pattern catalogue"><br><sub>Pattern catalogue</sub></td>
</tr>
</table>

## Features

- 100 technical, organic and decorative patterns
- Precise knurling with adjustable pitch and profile
- Multiple faces and zones, image or sketch masks, edge fading
- Custom patterns from PNG, JPG, SVG or a mathematical formula
- Calculations run in a separate process and can be cancelled

## Installation

1. Download and extract the ZIP.
2. Run the `Zainstaluj_SurfaceStudio.FCMacro` macro in FreeCAD and select the downloaded ZIP.
3. Restart FreeCAD. The workbench list still shows the old name, **Surface Studio**.

## Before you use it

- The result is a mesh, not a solid. Export only the relief for printing.
- A relief is limited to 400,000 triangles. The add-on may coarsen the mesh and tells you when it does.
- Used in FreeCAD 26.3 on Windows. Linux and macOS have not been tested in the running program.

## Documentation

- [User guide (Polish)](dokumentacja/INSTRUKCJA.md)
- [User guide](dokumentacja/MANUAL_EN.md)
- [Pattern catalogue (Polish)](dokumentacja/KATALOG_WZOROW.md)
- [Test version 1.2.0-rc.1](https://github.com/SQ2KRR/WzoryPowierzchni/releases/tag/v1.2.0-rc.1)
- [Changelog (Polish)](CHANGELOG.md)
- [Detailed description (Polish)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Report a problem](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Licence

Project code and documentation: [MIT](LICENSE). Third-party libraries and materials keep their own licences.

---

<p align="center"><a href="https://github.com/SQ2KRR">All projects</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Project standard (Polish)</a></p>
