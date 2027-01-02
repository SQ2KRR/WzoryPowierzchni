# SPDX-License-Identifier: MIT
"""Wygląd i ułożenie okien dodatku. Plik wspólny dla wszystkich dodatków SQ2KRR.

Wzór leży w SQ2KRR/standard/wyglad_wzor.py. Zmieniaj go tam i kopiuj poleceniem
python3 standard/skopiuj_wspolne.py; poprawka w kopii zniknie przy następnym kopiowaniu.

Dodatek używa czterech rzeczy:
    ubierz(korzen, wlasny)     kolory, kontrolki i automatyczna zmiana motywu
    Naglowek(...)              tytuł oraz przyciski: podpowiedzi, wygląd, język, menu
    pokaz_dok(dok)             panel po prawej na całą wysokość okna
    barwy()                    bieżące kolory dla własnych rysunków i arkusza dodatku
"""
from functools import lru_cache
from pathlib import Path

from .jezyk_wspolny import jezyk, przycisk_jezyka
try:
    from PySide import QtCore, QtGui, QtWidgets
except ImportError:  # poza FreeCAD: testy
    from PySide6 import QtCore, QtGui, QtWidgets

Qt = QtCore.Qt
DODATEK = "WzoryPowierzchni"
# Jeden wybór dla wszystkich dodatków, tak samo jak język.
WSPOLNE = "User parameter:BaseApp/Preferences/Mod/SQ2KRR"
WLASNE = "User parameter:BaseApp/Preferences/Mod/" + DODATEK

MOTYWY = {
    "ciemny": {
        "tlo": "#1B1E23", "powierzchnia": "#121418", "podniesienie": "#23272D", "zaglebienie": "#0D0F12", "linia": "#30353D",
        "linia_pola": "#69727E", "tekst": "#E9ECF0", "tekst_drugi": "#B3BAC4", "tekst_trzeci": "#959EAA", "skala": "#5A626D",
        "na_akcencie": "#0D0F12", "ok": "#52C46E", "uwaga": "#F2B53C", "blad": "#FF6B6B"},
    "jasny": {
        "tlo": "#EEF0F3", "powierzchnia": "#FFFFFF", "podniesienie": "#F7F8FA", "zaglebienie": "#E4E7EB", "linia": "#D3D8DE",
        "linia_pola": "#77808C", "tekst": "#16191E", "tekst_drugi": "#4B535E", "tekst_trzeci": "#5F6874", "skala": "#9AA3AE",
        "na_akcencie": "#FFFFFF", "ok": "#1B7A33", "uwaga": "#8F5B00", "blad": "#BE1E2D"},
    "kontrast": {
        "tlo": "#000000", "powierzchnia": "#000000", "podniesienie": "#0A0A0A", "zaglebienie": "#000000", "linia": "#FFFFFF",
        "linia_pola": "#FFFFFF", "tekst": "#FFFFFF", "tekst_drugi": "#FFFFFF", "tekst_trzeci": "#E6E6E6", "skala": "#FFFFFF",
        "na_akcencie": "#000000", "ok": "#7CFF9B", "uwaga": "#FFE14D", "blad": "#FF8A8A"},
}
# Akcent rozróżnia dodatki; wszystko poza nim jest takie samo. Kolejno: ciemny, jasny, kontrast.
AKCENTY = {
    "Gwintownik": ("#E3AE83", "#8A4F1D", "#FFD0A8"),
    "Uszczelki": ("#4DB8DB", "#0B6E8F", "#8FE0FF"),
    "Statywy": ("#52C46E", "#1B7A33", "#7CFF9B"),
    "Modelarstwo": ("#B9C95C", "#5A6612", "#E3F28A"),
    "GeneratorPudelek": ("#B4D455", "#4F6F10", "#DDF58C"),
    "GeneratorAnten": ("#B39AF5", "#5B3DB0", "#D3C4FF"),
    "RysunekTechniczny": ("#79A6F2", "#2456AE", "#9CC2FF"),
    "WzoryPowierzchni": ("#F0915A", "#B04A14", "#FFB27F"),
    "ObrazDoBryly": ("#F08FB8", "#A12F66", "#FFBFDA"),
    "SzablonyMalarskie": ("#E8C547", "#755800", "#FFE58A"),
}

TEKSTY = {
    "pl": {"wyglad": "Wygląd wszystkich dodatków SQ2KRR. Auto bierze go z FreeCAD.", "": "Auto (jak FreeCAD)", "jasny": "Jasny",
           "ciemny": "Ciemny", "kontrast": "Wysoki kontrast", "menu": "Pozostałe polecenia i ustawienia.",
           "dymki": "Włącza i wyłącza podpowiedzi po najechaniu myszą w tym panelu."},
    "en": {"wyglad": "Appearance of all SQ2KRR add-ons. Auto follows FreeCAD.", "": "Auto (like FreeCAD)", "jasny": "Light",
           "ciemny": "Dark", "kontrast": "High contrast", "menu": "More commands and settings.",
           "dymki": "Turns hover hints on or off in this panel."},
    "ru": {"wyglad": "Оформление всех дополнений SQ2KRR. Auto следует FreeCAD.", "": "Авто (как FreeCAD)", "jasny": "Светлое",
           "ciemny": "Тёмное", "kontrast": "Высокий контраст", "menu": "Остальные команды и настройки.",
           "dymki": "Включает и выключает подсказки при наведении в этой панели."},
    "de": {"wyglad": "Erscheinungsbild aller SQ2KRR-Erweiterungen. Auto folgt FreeCAD.", "": "Auto (wie FreeCAD)", "jasny": "Hell",
           "ciemny": "Dunkel", "kontrast": "Hoher Kontrast", "menu": "Weitere Befehle und Einstellungen.",
           "dymki": "Schaltet die Hinweise am Mauszeiger in diesem Panel ein und aus."},
    "fr": {"wyglad": "Apparence de toutes les extensions SQ2KRR. Auto suit FreeCAD.", "": "Auto (comme FreeCAD)", "jasny": "Clair",
           "ciemny": "Sombre", "kontrast": "Contraste élevé", "menu": "Autres commandes et réglages.",
           "dymki": "Active ou désactive les info-bulles dans ce panneau."},
}


def _ustawienia(sciezka):
    try:
        import FreeCAD
    except ImportError:
        return None
    # Atrapa FreeCAD w testach nie ma ustawień; wtedy obowiązują wartości domyślne.
    czytaj = getattr(FreeCAD, "ParamGet", None)
    return czytaj(sciezka) if czytaj else None


def _okno_glowne():
    try:
        import FreeCADGui
        okno = FreeCADGui.getMainWindow()
    except (ImportError, AttributeError):
        return None
    return okno if isinstance(okno, QtWidgets.QWidget) else None


# ------------------------------------------------------------------ wybór motywu

def wybrany_wyglad():
    """Klucz z MOTYWY albo "" dla automatycznego."""
    ustawienia = _ustawienia(WSPOLNE)
    wybor = ustawienia.GetString("Wyglad", "") if ustawienia is not None else ""
    return wybor if wybor in MOTYWY else ""


def nazwa_motywu():
    """Motyw faktycznie pokazywany.

    Paleta programu jest jasna także w ciemnym FreeCAD, bo jego motywy to arkusze stylów.
    Prawdziwy kolor zna dopiero paleta głównego okna, na które taki arkusz już działa.
    """
    wybor = wybrany_wyglad()
    if wybor:
        return wybor
    okno = _okno_glowne()
    if okno is None:
        if QtWidgets.QApplication.instance() is None:
            return "ciemny"
        paleta = QtWidgets.QApplication.palette()
    else:
        okno.ensurePolished()
        paleta = okno.palette()
    return "ciemny" if paleta.color(QtGui.QPalette.Window).lightness() < 128 else "jasny"


def zmieszaj(kolor, tlo, udzial):
    a, b = QtGui.QColor(kolor), QtGui.QColor(tlo)
    return QtGui.QColor(*(round(x + (y - x) * udzial) for x, y in zip(a.getRgb()[:3], b.getRgb()[:3]))).name()


def barwy(nazwa=None):
    """Kolory motywu razem z akcentem tego dodatku; „odcien” to tło wybranej pozycji."""
    nazwa = nazwa or nazwa_motywu()
    k = dict(MOTYWY[nazwa], nazwa=nazwa, akcent=AKCENTY[DODATEK][("ciemny", "jasny", "kontrast").index(nazwa)])
    k["odcien"] = zmieszaj(k["akcent"], k["powierzchnia"], .86 if nazwa == "jasny" else .74)
    return k


class _Zmiana(QtCore.QObject):
    """Ogłasza zmianę wyglądu wszystkim panelom, także wywołaną w innym dodatku albo w FreeCAD."""
    zmieniono = QtCore.Signal()

    def __init__(self):
        super().__init__()
        self._motyw = nazwa_motywu()
        self._zegar = QtCore.QTimer(self, singleShot=True, interval=60, timeout=self._sprawdz)
        self._wspolne = _ustawienia(WSPOLNE)
        if hasattr(self._wspolne, "Attach"):
            self._wspolne.Attach(self)
        okno = _okno_glowne()
        if okno is not None:
            okno.installEventFilter(self)

    def onChange(self, _grupa, nazwa):
        if nazwa == "Wyglad":
            self._zegar.start()

    def eventFilter(self, _okno, zdarzenie):
        # FreeCAD nakłada nowy motyw dopiero po zapisaniu ustawienia, więc czekamy na sam skutek.
        if zdarzenie.type() == QtCore.QEvent.StyleChange:
            self._zegar.start()
        return False

    def _sprawdz(self):
        if self._motyw != nazwa_motywu():
            self._motyw = nazwa_motywu()
            self.zmieniono.emit()


@lru_cache(maxsize=1)
def zmiana():
    return _Zmiana()


def ustaw_wyglad(wybor):
    ustawienia = _ustawienia(WSPOLNE)
    ustawienia.SetString("Wyglad", wybor or "auto")


# ------------------------------------------------------------------ kontrolki

IKONY = {
    "podpowiedzi": '<circle cx="12" cy="12" r="9"/><path d="M9.3 9.4a2.8 2.8 0 1 1 3.9 2.6c-.9.4-1.2 1-1.2 1.9M12 16.8v.2"/>',
    "wyglad": '<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="{0}"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "dol": '<path d="M6 9l6 6 6-6"/>',
    "gora": '<path d="M6 15l6-6 6 6"/>',
    "ptaszek": '<path d="M5 12.5l4.5 4.5L19 7.5" stroke-width="3"/>',
}


def sciezka_ikony(nazwa, kolor):
    """Plik SVG w katalogu podręcznym: arkusz stylów Qt przyjmuje tylko ścieżkę."""
    try:
        import FreeCAD
        podreczny = Path(FreeCAD.getUserCachePath())
    except (ImportError, AttributeError, TypeError):
        podreczny = Path(QtCore.QDir.tempPath())
    plik = podreczny / "SQ2KRR" / f"{nazwa}_{kolor.lstrip('#')}.svg"
    if not plik.exists():
        plik.parent.mkdir(parents=True, exist_ok=True)
        plik.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" '
                        f'stroke-linejoin="round" stroke="{kolor}">{IKONY[nazwa].format(kolor)}</svg>', encoding="utf-8")
    return plik.as_posix()


def _rozmiary():
    """Pismo bierzemy z FreeCAD, więc panel rośnie razem z nim na ekranach o dużej rozdzielczości."""
    pismo = QtWidgets.QApplication.font()
    punkty = pismo.pointSizeF() if pismo.pointSizeF() > 0 else 9.
    return {"pismo": f"{punkty:g}pt", "male": f"{punkty * .9:g}pt", "tytul": f"{punkty * 1.3:g}pt",
            "pole": round(QtGui.QFontMetrics(pismo).height() * 1.35)}


ARKUSZ = """
QWidget {{ color: {tekst}; font-size: {pismo}; }}
QWidget[studio="tak"], QDialog, QScrollArea, QScrollArea > QWidget > QWidget, QStackedWidget {{ background: {tlo}; }}
QScrollArea {{ border: none; }}
QLabel, QCheckBox, QRadioButton {{ background: transparent; border: none; }}
QFrame[studio_naglowek="tak"] {{ background: {podniesienie}; border: none; border-bottom: 1px solid {linia}; }}
QLabel[studio_napis="tytul"] {{ font-size: {tytul}; font-weight: 600; }}
QLabel[studio_napis="podtytul"] {{ color: {tekst_drugi}; font-size: {male}; }}

QLineEdit, QComboBox, QAbstractSpinBox, QTextEdit, QPlainTextEdit, QTextBrowser {{ background: {powierzchnia}; color: {tekst};
  border: 1px solid {linia_pola}; border-radius: 4px; padding: 2px 6px; selection-background-color: {akcent}; selection-color: {na_akcencie}; }}
QLineEdit, QComboBox, QAbstractSpinBox {{ min-height: {pole}px; }}
QLineEdit:focus, QComboBox:focus, QAbstractSpinBox:focus {{ border-color: {akcent}; }}
QLineEdit:disabled, QComboBox:disabled, QAbstractSpinBox:disabled {{ color: {tekst_trzeci}; background: {zaglebienie}; border-color: {linia}; }}
QComboBox::drop-down {{ width: 22px; border: none; background: transparent; }}
QComboBox::down-arrow {{ image: url("{strzalka_dol}"); width: 12px; height: 12px; }}
QAbstractSpinBox::up-button, QAbstractSpinBox::down-button {{ width: 18px; border: none; background: transparent; }}
QAbstractSpinBox::up-arrow {{ image: url("{strzalka_gora}"); width: 10px; height: 10px; }}
QAbstractSpinBox::down-arrow {{ image: url("{strzalka_dol}"); width: 10px; height: 10px; }}
QComboBox QAbstractItemView {{ background: {powierzchnia}; color: {tekst}; border: 1px solid {linia_pola};
  selection-background-color: {odcien}; selection-color: {tekst}; outline: none; }}

QPushButton, QToolButton {{ background: {podniesienie}; color: {tekst}; border: 1px solid {linia_pola}; border-radius: 4px;
  min-width: 0; min-height: {pole}px; padding: 2px 10px; }}
QPushButton:hover, QToolButton:hover {{ border-color: {akcent}; }}
QPushButton:pressed, QToolButton:pressed {{ background: {zaglebienie}; }}
QPushButton:checked, QToolButton:checked {{ background: {odcien}; border-color: {akcent}; font-weight: 600; }}
QPushButton:disabled, QToolButton:disabled {{ color: {tekst_trzeci}; background: {zaglebienie}; border-color: {linia}; }}
QPushButton[glowny="tak"], QPushButton[rola="glowny"] {{ background: {akcent}; color: {na_akcencie}; border-color: {akcent}; font-weight: 600; }}
QPushButton[glowny="tak"]:hover, QPushButton[rola="glowny"]:hover {{ border-color: {tekst}; }}
QPushButton[glowny="tak"]:disabled, QPushButton[rola="glowny"]:disabled {{ color: {tekst_trzeci}; background: {zaglebienie}; border-color: {linia}; }}
QToolButton[studio_ikona="tak"], QToolButton#PrzyciskJezyka {{ background: transparent; border: 1px solid transparent; padding: 2px 5px; }}
QToolButton[studio_ikona="tak"]:hover, QToolButton#PrzyciskJezyka:hover {{ background: {powierzchnia}; border-color: {linia_pola}; }}
QToolButton[studio_ikona="tak"]:checked {{ background: {odcien}; border-color: {akcent}; }}
QToolButton::menu-indicator, QPushButton::menu-indicator {{ image: none; width: 0; }}

QCheckBox, QRadioButton {{ spacing: 8px; }}
QCheckBox::indicator, QRadioButton::indicator {{ width: 16px; height: 16px; border: 1px solid {linia_pola}; background: {powierzchnia}; image: none; }}
QCheckBox::indicator {{ border-radius: 3px; }}
QRadioButton::indicator {{ border-radius: 8px; }}
QCheckBox::indicator:hover, QRadioButton::indicator:hover {{ border-color: {akcent}; }}
QCheckBox::indicator:checked {{ background: {akcent}; border-color: {akcent}; image: url("{ptaszek}"); }}
QRadioButton::indicator:checked {{ background: {akcent}; border: 4px solid {powierzchnia}; }}
QCheckBox:disabled, QRadioButton:disabled {{ color: {tekst_trzeci}; }}

QListView, QTableView, QTreeView {{ background: {powierzchnia}; color: {tekst}; border: 1px solid {linia}; border-radius: 4px;
  gridline-color: {linia}; alternate-background-color: {podniesienie}; selection-background-color: {odcien}; selection-color: {tekst}; outline: none; }}
QListView::item:hover {{ background: {podniesienie}; }}
QListView::item:selected {{ background: {odcien}; color: {tekst}; }}
QHeaderView::section {{ background: {podniesienie}; color: {tekst_drugi}; border: none; border-bottom: 1px solid {linia}; padding: 4px 6px; }}
QTabWidget::pane {{ border: none; border-top: 1px solid {linia}; }}
QTabBar {{ background: transparent; }}
QTabBar::tab {{ background: transparent; color: {tekst_drugi}; border: none; border-bottom: 2px solid transparent; padding: 6px 12px; }}
QTabBar::tab:hover {{ color: {tekst}; }}
QTabBar::tab:selected {{ color: {tekst}; border-bottom-color: {akcent}; font-weight: 600; }}
QGroupBox {{ background: transparent; border: none; border-top: 1px solid {linia}; border-radius: 0; margin: 20px 0 2px 0; padding-top: 8px; }}
/* „top: 0” jest konieczne: motyw FreeCAD przesuwa tytuł o 18 px w górę i bez tego tytuł wraz z polem wyboru grupy znika nad jej krawędzią. */
QGroupBox::title {{ subcontrol-origin: margin; subcontrol-position: top left; top: 0; left: 0; padding-right: 8px; color: {tekst_drugi}; font-weight: 600; }}
/* Grupa pod wspólnym nagłówkiem kroku: tytuł i kreskę ma już nagłówek. */
QGroupBox[studio_pod_krokiem="tak"] {{ border: none; margin: 0; padding-top: 2px; }}

QSlider::groove:horizontal {{ height: 4px; border: none; border-radius: 2px; background: {linia}; }}
QSlider::sub-page:horizontal {{ height: 4px; border: none; border-radius: 2px; background: {akcent}; }}
QSlider::handle:horizontal {{ width: 14px; margin: -6px 0; border: none; border-radius: 7px; background: {akcent}; }}
QProgressBar {{ background: {zaglebienie}; border: 1px solid {linia}; border-radius: 4px; text-align: center; min-height: 6px; }}
QProgressBar::chunk {{ background: {akcent}; border-radius: 3px; }}
QScrollBar:vertical {{ background: transparent; border: none; width: 12px; margin: 0; }}
QScrollBar:horizontal {{ background: transparent; border: none; height: 12px; margin: 0; }}
QScrollBar::handle {{ background: {skala}; border: none; border-radius: 4px; margin: 2px; min-height: 32px; min-width: 32px; }}
QScrollBar::handle:hover {{ background: {linia_pola}; }}
QScrollBar::add-line, QScrollBar::sub-line {{ width: 0; height: 0; border: none; background: none; }}
QScrollBar::add-page, QScrollBar::sub-page {{ background: transparent; }}
QMenu {{ background: {powierzchnia}; color: {tekst}; border: 1px solid {linia_pola}; padding: 4px; }}
QMenu::item {{ padding: 5px 22px; border-radius: 3px; }}
QMenu::item:selected {{ background: {odcien}; color: {tekst}; }}
QMenu::item:disabled {{ color: {tekst_trzeci}; }}
QMenu::separator {{ height: 1px; background: {linia}; margin: 4px 6px; }}
QToolTip {{ background: {powierzchnia}; color: {tekst}; border: 1px solid {linia_pola}; padding: 4px; }}

/* Elementy wspólnego panelu. Selektory zaczynają się od „QWidget QWidget”, a reguły podają wysokość i odstępy wprost:
   dodatek z własnymi rolami przycisków (Kaliber w Wzorach Powierzchni i Rysunku technicznym) ma ogólną regułę dla
   każdego QPushButton i bez tego przełącznik trybu oraz nagłówki kroków wyglądałyby w nim jak zwykłe przyciski. */
QWidget[studio_tryb="tak"] {{ background: {zaglebienie}; border: 1px solid {linia}; border-radius: 6px; }}
QWidget QWidget[studio_tryb="tak"] > QPushButton {{ background: transparent; color: {tekst_drugi}; border: 1px solid transparent; border-radius: 4px;
  padding: 3px 10px; min-height: 18px; font-weight: 400; }}
QWidget QWidget[studio_tryb="tak"] > QPushButton:hover {{ background: transparent; color: {tekst}; border-color: transparent; }}
QWidget QWidget[studio_tryb="tak"] > QPushButton:checked {{ background: {odcien}; color: {tekst}; border-color: {akcent}; font-weight: 600; }}
QWidget QWidget QAbstractButton[studio_krok="tak"], QWidget QWidget QAbstractButton[studio_krok="staly"] {{ background: transparent; color: {tekst};
  border: none; border-bottom: 1px solid {linia}; border-radius: 0; text-align: left; font-weight: 600; padding: 7px 2px; min-height: 20px; }}
QWidget QWidget QAbstractButton[studio_krok="tak"]:hover {{ background: transparent; color: {akcent}; border-color: {linia}; }}
QWidget QWidget QAbstractButton[studio_krok="staly"]:hover {{ background: transparent; color: {tekst}; border-color: {linia}; }}
QListView[studio_galeria="tak"] {{ background: transparent; border: none; }}
QListView[studio_galeria="tak"]::item {{ background: {powierzchnia}; color: {tekst}; border: 1px solid {linia}; border-radius: 6px; padding: 4px 2px; margin: 3px; }}
QListView[studio_galeria="tak"]::item:hover {{ background: {podniesienie}; border-color: {linia_pola}; }}
QListView[studio_galeria="tak"]::item:selected {{ background: {odcien}; color: {tekst}; border: 2px solid {akcent}; }}
QFrame[studio_opis="tak"] {{ background: {podniesienie}; border: 1px solid {linia}; border-radius: 4px; }}
QFrame[studio_opis="tak"] QScrollArea, QFrame[studio_opis="tak"] QScrollArea > QWidget > QWidget {{ background: transparent; border: none; }}
QFrame[studio_opis="tak"] QLabel {{ color: {tekst_drugi}; padding: 0 8px 6px 8px; }}
QWidget QWidget QPushButton[studio_opis_naglowek="tak"] {{ background: transparent; color: {tekst_drugi}; border: none; text-align: left; font-weight: 600;
  padding: 4px 8px; min-height: 16px; }}
QWidget QWidget QPushButton[studio_opis_naglowek="tak"]:hover {{ background: transparent; color: {akcent}; }}
"""


def arkusz(k=None):
    """Wspólny arkusz kontrolek. Zwykłe selektory: arkusz działa tylko wewnątrz okna, na które go nałożono."""
    k = k or barwy()
    strzalki = {"strzalka_dol": sciezka_ikony("dol", k["tekst_drugi"]), "strzalka_gora": sciezka_ikony("gora", k["tekst_drugi"]),
                "ptaszek": sciezka_ikony("ptaszek", k["na_akcencie"])}
    return ARKUSZ.format(**k, **_rozmiary(), **strzalki)


ROLE_PALETY = {"Window": "tlo", "WindowText": "tekst", "Base": "powierzchnia", "AlternateBase": "podniesienie", "Text": "tekst",
               "Button": "podniesienie", "ButtonText": "tekst", "Highlight": "akcent", "HighlightedText": "na_akcencie",
               "ToolTipBase": "powierzchnia", "ToolTipText": "tekst", "PlaceholderText": "tekst_trzeci", "Mid": "linia_pola"}


class _Ubranie(QtCore.QObject):
    """Należy do okna, więc znika razem z nim i nie odświeża skasowanych kontrolek."""

    def __init__(self, korzen, wlasny, po_zmianie):
        super().__init__(korzen)
        self.korzen, self.wlasny, self.po_zmianie = korzen, wlasny, po_zmianie
        zmiana().zmieniono.connect(self.naloz)
        self.naloz()

    def naloz(self):
        k = barwy()
        paleta = QtGui.QPalette(self.korzen.palette())
        for rola, barwa in ROLE_PALETY.items():
            paleta.setColor(getattr(QtGui.QPalette, rola), QtGui.QColor(k[barwa]))
        self.korzen.setPalette(paleta)
        self.korzen.setStyleSheet(arkusz(k) + (self.wlasny(k) if self.wlasny else ""))
        if self.po_zmianie:
            self.po_zmianie(k)


def ubierz(korzen, wlasny=None, po_zmianie=None):
    """Nakłada wspólny wygląd i pilnuje go po zmianie motywu.

    wlasny(k): arkusz z tym, czego nie ma we wspólnym; po_zmianie(k): własne rysunki i ikony.
    """
    korzen.setProperty("studio", "tak")
    korzen.setAttribute(Qt.WA_StyledBackground, True)
    korzen._ubranie = _Ubranie(korzen, wlasny, po_zmianie)
    return korzen


def glowny(przycisk):
    """Jeden wyróżniony przycisk w panelu: ten, który tworzy wynik."""
    przycisk.setProperty("glowny", "tak")
    return przycisk


# ------------------------------------------------------------------ nagłówek

def przycisk_ikony(nazwa, podpowiedz):
    przycisk = QtWidgets.QToolButton()
    przycisk.setProperty("studio_ikona", "tak")
    przycisk.setToolTip(podpowiedz)
    przycisk.setAccessibleName(podpowiedz)
    przycisk.setIconSize(QtCore.QSize(18, 18))
    przycisk.setPopupMode(QtWidgets.QToolButton.InstantPopup)
    przycisk._ikona_studia = nazwa
    return przycisk


def przycisk_wygladu():
    """Auto, jasny, ciemny albo wysoki kontrast; wybór działa od razu we wszystkich otwartych dodatkach."""
    napisy = TEKSTY[jezyk()]
    przycisk = przycisk_ikony("wyglad", napisy["wyglad"])
    menu = QtWidgets.QMenu(przycisk)
    grupa = QtGui.QActionGroup(menu) if hasattr(QtGui, "QActionGroup") else QtWidgets.QActionGroup(menu)
    akcje = {}
    for klucz in ("", *("jasny", "ciemny", "kontrast")):
        akcje[klucz] = akcja = menu.addAction(napisy[klucz])
        akcja.setCheckable(True)
        grupa.addAction(akcja)
        akcja.triggered.connect(lambda *_, w=klucz: ustaw_wyglad(w))
    # Wybór mógł się zmienić w innym dodatku.
    menu.aboutToShow.connect(lambda: akcje[wybrany_wyglad()].setChecked(True))
    przycisk.setMenu(menu)
    return przycisk


class Naglowek(QtWidgets.QFrame):
    """Góra każdego panelu: znak, nazwa z wersją i zawsze te same przyciski w tej samej kolejności."""
    przelaczono_dymki = QtCore.Signal(bool)

    def __init__(self, tytul, podtytul, ikona, menu=None, jezyk_dodatku=None):
        super().__init__()
        napisy = TEKSTY[jezyk()]
        self.setProperty("studio_naglowek", "tak")
        znak = QtWidgets.QLabel()
        znak.setPixmap(QtGui.QIcon(str(ikona)).pixmap(30, 30))
        self.tytul, self.podtytul = QtWidgets.QLabel(tytul), QtWidgets.QLabel(podtytul)
        for napis, rola in ((self.tytul, "tytul"), (self.podtytul, "podtytul")):
            napis.setProperty("studio_napis", rola)
            # Wąski panel skraca napis, zamiast rozpychać się na ekranie.
            napis.setSizePolicy(QtWidgets.QSizePolicy.Ignored, QtWidgets.QSizePolicy.Fixed)
        self.podtytul.setToolTip(podtytul)
        napisy_panelu = QtWidgets.QVBoxLayout()
        napisy_panelu.setSpacing(0)
        napisy_panelu.addWidget(self.tytul)
        napisy_panelu.addWidget(self.podtytul)
        self.dymki = przycisk_ikony("podpowiedzi", napisy["dymki"])
        self.dymki.setCheckable(True)
        ustawienia = _ustawienia(WLASNE)
        self.dymki.setChecked(ustawienia is None or ustawienia.GetBool("Dymki", True))
        self.dymki.toggled.connect(self._zapamietaj_dymki)
        self.wyglad = przycisk_wygladu()
        self.jezyk = jezyk_dodatku or przycisk_jezyka(self)
        self.menu = przycisk_ikony("menu", napisy["menu"])
        self.menu.setVisible(False)
        if menu is not None:
            self.ustaw_menu(menu)
        uklad = QtWidgets.QHBoxLayout(self)
        uklad.setContentsMargins(10, 8, 8, 8)
        uklad.setSpacing(4)
        uklad.addWidget(znak)
        uklad.addSpacing(6)
        uklad.addLayout(napisy_panelu, 1)
        for przycisk in (self.dymki, self.wyglad, self.jezyk, self.menu):
            uklad.addWidget(przycisk)
        zmiana().zmieniono.connect(self.odswiez_ikony)
        self.odswiez_ikony()
        QtWidgets.QApplication.instance().installEventFilter(self)

    def ustaw_menu(self, menu):
        self.menu.setMenu(menu)
        self.menu.setVisible(True)

    def odswiez_ikony(self):
        kolor = barwy()["tekst_drugi"]
        for przycisk in (self.dymki, self.wyglad, self.menu):
            przycisk.setIcon(QtGui.QIcon(sciezka_ikony(przycisk._ikona_studia, kolor)))

    def _zapamietaj_dymki(self, wlaczone):
        ustawienia = _ustawienia(WLASNE)
        if ustawienia is not None:
            ustawienia.SetBool("Dymki", wlaczone)
        if not wlaczone:
            QtWidgets.QToolTip.hideText()
        self.przelaczono_dymki.emit(wlaczone)

    _w_filtrze = False

    def eventFilter(self, obiekt, zdarzenie):
        """Gasi dymki tylko w panelu z tym nagłówkiem; reszta FreeCAD zachowuje swoje."""
        # Samo odczytanie rodzaju potrafi posprzątać stare obiekty Qt, a ich znikanie wysyła następne zdarzenia do tego filtra.
        if self._w_filtrze:
            return False
        self._w_filtrze = True
        try:
            rodzaj = zdarzenie.type()
        finally:
            self._w_filtrze = False
        if rodzaj != QtCore.QEvent.ToolTip or self.dymki.isChecked() or obiekt is self.dymki:
            return False
        panel = self.parentWidget()
        return isinstance(obiekt, QtWidgets.QWidget) and panel is not None and panel.isAncestorOf(obiekt)


# ------------------------------------------------------------------ miejsce w oknie FreeCAD

NAJWEZSZY, NAJSZERSZY = 420, 640


def szerokosc_panelu(okno):
    """Ostatnia szerokość wybrana przez użytkownika albo około jednej czwartej okna."""
    ustawienia = _ustawienia(WSPOLNE)
    zapisana = ustawienia.GetInt("SzerokoscPanelu", 0) if ustawienia is not None else 0
    domyslna = min(NAJSZERSZY, max(NAJWEZSZY, round(okno.width() * .25)))
    return min(max(zapisana or domyslna, NAJWEZSZY), round(okno.width() * .5))


class _StrazDoku(QtCore.QObject):
    """Pamięta szerokość i po zamknięciu szkicu wyciąga panel spod pustej karty „Zadania”."""

    def __init__(self, dok):
        super().__init__(dok)
        self.dok = dok
        dok.installEventFilter(self)
        import FreeCADGui
        if hasattr(FreeCADGui, "addDocumentObserver"):
            FreeCADGui.addDocumentObserver(self)

    def eventFilter(self, _obiekt, zdarzenie):
        if zdarzenie.type() == QtCore.QEvent.Hide and not self.dok.isFloating():
            okno, szerokosc = self.dok.parentWidget(), self.dok.width()
            if okno is not None and NAJWEZSZY <= szerokosc <= okno.width() * .5:
                _ustawienia(WSPOLNE).SetInt("SzerokoscPanelu", szerokosc)
        return False

    def slotResetEdit(self, _widok):
        QtCore.QTimer.singleShot(100, self, self._wroc_na_wierzch)

    def _wroc_na_wierzch(self):
        import FreeCADGui
        if not self.dok.isHidden() and not FreeCADGui.Control.activeDialog():
            self.dok.raise_()


def _prawa_kolumna(okno, dok):
    """Panele, z którymi dzielimy miejsce jako karty: „Zadania” FreeCAD i inne dodatki SQ2KRR."""
    return [d for d in okno.findChildren(QtWidgets.QDockWidget) if d is not dok and not d.isFloating()
            and okno.dockWidgetArea(d) == Qt.RightDockWidgetArea and (d.objectName() == "Tasks" or d.property("studio_dok"))]


def pokaz_dok(dok):
    """Pokazuje panel po prawej na całą wysokość okna.

    Pusty panel „Zadania” zabierał górę kolumny i spychał dodatek do rogu. Teraz oba są kartami
    w tym samym miejscu, a FreeCAD sam wysuwa „Zadania”, gdy otwiera szkic albo inne okno zadań.
    Panelu odpiętego albo przeniesionego przez użytkownika nie ruszamy.
    """
    okno = _okno_glowne()
    if okno is None:
        dok.show()
        return dok
    if not dok.property("studio_dok"):
        dok.setProperty("studio_dok", True)
        okno.addDockWidget(Qt.RightDockWidgetArea, dok)
        dok._straz = _StrazDoku(dok)
    ukryty = dok.isHidden()
    dok.show()
    if not dok.isFloating() and okno.dockWidgetArea(dok) == Qt.RightDockWidgetArea:
        for sasiad in _prawa_kolumna(okno, dok):
            if dok not in okno.tabifiedDockWidgets(sasiad):
                okno.tabifyDockWidget(sasiad, dok)
        # Rozmiar można nadać dopiero wtedy, gdy Qt ułoży kolumnę; widocznego panelu nie zmieniamy.
        if ukryty:
            QtCore.QTimer.singleShot(0, dok, lambda: okno.resizeDocks([dok], [szerokosc_panelu(okno)], Qt.Horizontal))
    dok.raise_()
    return dok
