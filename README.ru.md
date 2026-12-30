<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/WzoryPowierzchni.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Wzory Powierzchni"></p>

# Wzory Powierzchni 1.0.0

[Polski](README.md) · [English](README.en.md) · **Русский**

**Накатка, текстуры и 3D-рельефы на гранях моделей.**

Укажите грани и узор, и дополнение создаст рельеф, готовый к печати. Исходное тело не меняется. Работает без интернета. Прежнее название — Surface Studio.

| Версия | Состояние | Требования | Лицензия |
|:---:|:---:|:---:|:---:|
| 1.0.0 | для испытаний | FreeCAD 1.0+ | [MIT](LICENSE) |

### [⬇ Скачать версию 1.0.0](https://github.com/SQ2KRR/WzoryPowierzchni/archive/refs/heads/main.zip)

<table>
<tr>
<td width="33%" align="center"><img src="docs/media/organic.png" alt="Органическая текстура на корпусе"><br><sub>Органическая текстура на корпусе</sub></td>
<td width="33%" align="center"><img src="docs/media/diamond.png" alt="Ромбический узор"><br><sub>Ромбический узор</sub></td>
<td width="33%" align="center"><img src="dokumentacja/obrazy/katalog_wzorow.png" alt="Каталог узоров"><br><sub>Каталог узоров</sub></td>
</tr>
</table>

## Возможности

- 100 технических, органических и декоративных узоров
- Точная накатка с регулируемым шагом и профилем
- Несколько граней и зон, маски из изображения или эскиза, затухание у кромок
- Собственные узоры из PNG, JPG, SVG или математической формулы
- Расчёт в отдельном процессе с возможностью отмены

## Установка

1. Скачайте и распакуйте ZIP.
2. Запустите в FreeCAD макрос `Zainstaluj_SurfaceStudio.FCMacro` и укажите скачанный ZIP.
3. Перезапустите FreeCAD. В списке верстаков пока осталось старое имя **Surface Studio**.

## Перед использованием

- Результат — сетка, а не твёрдое тело. Для печати экспортируйте только рельеф.
- Рельеф ограничен 400 тысячами треугольников. Программа может огрубить сетку и сообщает об этом.
- Используется в FreeCAD 26.3 под Windows. Linux и macOS в работающей программе не проверялись.

## Документация

- [Инструкция (на польском)](dokumentacja/INSTRUKCJA.md)
- [Инструкция (на английском)](dokumentacja/MANUAL_EN.md)
- [Каталог узоров (на польском)](dokumentacja/KATALOG_WZOROW.md)
- [Тестовая версия 1.2.0-rc.1](https://github.com/SQ2KRR/WzoryPowierzchni/releases/tag/v1.2.0-rc.1)
- [История изменений (на польском)](CHANGELOG.md)
- [Подробное описание (на польском)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Сообщить об ошибке](https://github.com/SQ2KRR/WzoryPowierzchni/issues)

## Лицензия

Код и документация проекта: [MIT](LICENSE). Библиотеки и материалы других авторов сохраняют свои лицензии.

---

<p align="center"><a href="https://github.com/SQ2KRR">Все проекты</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Правила проектов (на польском)</a></p>
