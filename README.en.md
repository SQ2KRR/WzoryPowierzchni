<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni (Surface Patterns) 2.0

[Polski](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

**Knurling, textures and 3D reliefs on model faces.**

Select faces and a pattern, and the add-on creates a printable relief. The source solid stays unchanged. It works offline. Formerly Surface Studio.

| Version | Status | Requires | Licence |
|:---:|:---:|:---:|:---:|
| 2.0 | for testing | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Download version 2.0](https://github.com/SQ2KRR/WzoryPowierzchni/raw/main/wydania/WzoryPowierzchni-2.0.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Organic texture on an enclosure, version 1.0"><br><sub>Organic texture on an enclosure, version 1.0</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Diamond pattern, version 1.0"><br><sub>Diamond pattern, version 1.0</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Pattern catalogue, version 1.0"><br><sub>Pattern catalogue, version 1.0</sub></td>
</tr>
</table>

## Features

- 182 patterns and modes in 22 families: technical, organic and decorative
- Precise knurling with adjustable pitch and profile
- Multiple faces and zones, image or sketch masks, edge fading
- Custom patterns from PNG, JPG, SVG or a mathematical formula
- Calculations run in a separate process and can be cancelled
- Simple and advanced mode, a description of every setting, and relief documentation with a model view and the settings used, saved as PDF or HTML

## Installation

**From the FreeCAD Addon Manager.** Remove any copy you installed by hand from the `Mod` folder. In the manager settings, under **Custom repositories**, add `https://github.com/SQ2KRR/WzoryPowierzchni` with the branch `main`. Then find the add-on in the list and install it.

**By hand from the package:**

1. Remove the previous `SurfaceStudio` folder from `Mod`. Run `App.getUserAppDataDir()` in the FreeCAD Python console to find the data folder.
2. Extract the package into `Mod`. The folder is still called `SurfaceStudio` so that earlier projects open.
3. Restart FreeCAD and select the **Wzory Powierzchni (Surface Patterns)** workbench.

## First steps

1. Open a model and select one or more faces.
2. Choose a pattern, for example the **RGE** knurl, and set its pitch and height.
3. Press **Preview on model**, then **Apply pattern to selected faces**.
4. Export only the relief as STL or 3MF and check it in your slicer.

## Before you use it

- The result is a mesh, not a solid. Export only the relief for printing.
- A relief is limited to 400,000 triangles. The add-on may coarsen the mesh and tells you when it does.
- After a major change to the solid you may have to select the face again. In FreeCAD 26.3 on Linux, 9 of 10 trials passed; the failed one concerned exactly this.

## Documentation

- [User guide (Polish)](dokumentacja/INSTRUKCJA.md)
- [User guide](dokumentacja/MANUAL_EN.md)
- [Pattern catalogue (Polish)](dokumentacja/KATALOG_WZOROW.md)
- [Changelog (Polish)](CHANGELOG.md)
- [Detailed description (Polish)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Report a problem](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Licence

Project code and documentation: [MIT](LICENSE). Third-party libraries and materials keep their own licences.

---

<p align="center"><a href="https://github.com/SQ2KRR">All projects</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Project standard (Polish)</a></p>
