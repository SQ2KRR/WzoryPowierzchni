<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni (Motifs de surface) 2.0

[Polski](README.md) · [English](README.en.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md)

**Moletages, textures et reliefs 3D sur les faces d'un modèle.**

Sélectionnez des faces et un motif : l'extension crée un relief imprimable. Le solide d'origine reste inchangé. Elle fonctionne hors ligne. Elle s'appelait auparavant Surface Studio.

| Version | État | Prérequis | Licence |
|:---:|:---:|:---:|:---:|
| 2.0 | pour essais | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Télécharger la version 2.0](https://github.com/SQ2KRR/WzoryPowierzchni/raw/main/wydania/WzoryPowierzchni-2.0.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Texture organique sur un boîtier, version 1.0"><br><sub>Texture organique sur un boîtier, version 1.0</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Motif de losanges, version 1.0"><br><sub>Motif de losanges, version 1.0</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Catalogue de motifs, version 1.0"><br><sub>Catalogue de motifs, version 1.0</sub></td>
</tr>
</table>

## Fonctions

- 182 motifs et modes en 22 familles : techniques, organiques et décoratifs
- Moletage précis à pas et profil réglables
- Plusieurs faces et zones, masques d'après image ou esquisse, bords estompés
- Motifs personnels depuis PNG, JPG, SVG ou une formule mathématique
- Les calculs tournent dans un processus séparé et peuvent être annulés
- Mode simple et mode avancé, une description de chaque réglage et la documentation du relief avec vue du modèle et réglages utilisés, enregistrée en PDF ou HTML

## Installation

**Depuis le gestionnaire d'extensions de FreeCAD.** Supprimez du dossier `Mod` toute copie installée à la main. Dans les réglages du gestionnaire, sous **Custom repositories**, ajoutez l'adresse `https://github.com/SQ2KRR/WzoryPowierzchni` et la branche `main`. Trouvez ensuite l'extension dans la liste et installez-la.

**À la main depuis le paquet :**

1. Supprimez l'ancien dossier `SurfaceStudio` de `Mod`. Exécutez `App.getUserAppDataDir()` dans la console Python de FreeCAD pour trouver le dossier de données.
2. Décompressez le paquet dans `Mod`. Le dossier s'appelle toujours `SurfaceStudio` pour que les projets antérieurs s'ouvrent.
3. Redémarrez FreeCAD et choisissez l'atelier **Wzory Powierzchni (Surface Patterns)**.

## Premiers pas

1. Ouvrez un modèle et sélectionnez une ou plusieurs faces.
2. Choisissez un motif, par exemple le moletage **RGE**, puis réglez son pas et sa hauteur.
3. Cliquez sur **Preview on model**, puis sur **Apply pattern to selected faces**.
4. N'exportez que le relief en STL ou 3MF et vérifiez-le dans votre trancheur.

## Avant l'utilisation

- Le résultat est un maillage, pas un solide. N'exportez que le relief pour l'impression.
- Un relief est limité à 400 000 triangles. L'extension peut simplifier le maillage et vous en avertit.
- Après une modification importante du solide, il faut parfois resélectionner la face. Dans FreeCAD 26.3 sous Linux, 9 essais sur 10 ont réussi ; l'échec concernait justement ce cas.
- L'interface est complète en anglais, polonais et russe, et seulement partielle en français ; cette page donne les noms anglais des boutons.

## Documentation

- [Manuel d'utilisation (en polonais)](dokumentacja/INSTRUKCJA.md)
- [Manuel d'utilisation (en anglais)](dokumentacja/MANUAL_EN.md)
- [Catalogue de motifs (en polonais)](dokumentacja/KATALOG_WZOROW.md)
- [Historique des versions (en polonais)](CHANGELOG.md)
- [Description détaillée (en polonais)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Signaler un problème](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Licence

Code et documentation du projet : [MIT](LICENSE). Les bibliothèques et éléments d'autres auteurs gardent leurs propres licences.

---

<p align="center"><a href="https://github.com/SQ2KRR">Tous les projets</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Norme des projets (en polonais)</a></p>
