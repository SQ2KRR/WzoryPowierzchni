# SPDX-License-Identifier: MIT
"""Język interfejsu dodatku. Plik wspólny dla wszystkich dodatków SQ2KRR.

Tłumaczymy wyłącznie to, co widać. Nazwy opcji i właściwości zapisane w plikach
FCStd zostają po polsku, żeby projekt otworzył się tak samo w każdym języku.
"""
import json
import os
import re
from functools import lru_cache
from pathlib import Path

DODATEK = "WzoryPowierzchni"
KATALOGI = Path(__file__).parent / "jezyki"
PREFERENCJE = "User parameter:BaseApp/Preferences/Mod/" + DODATEK
# Jeden wybór dla wszystkich dodatków SQ2KRR: zmiana w jednym przełącza pozostałe.
WSPOLNE = "User parameter:BaseApp/Preferences/Mod/SQ2KRR"
KLUCZ = "JezykInterfejsu"
# Niemcy i Francuzi są bardzo aktywni na forum FreeCAD. Język, do którego dodatek nie ma jeszcze zdań, nie pojawia się w menu.
_WSZYSTKIE = {"pl": "Polski", "en": "English", "de": "Deutsch", "fr": "Français", "ru": "Русский"}
JEZYKI = {kod: nazwa for kod, nazwa in _WSZYSTKIE.items() if kod in ("pl", "en", "ru") or (KATALOGI / f"{kod}.json").exists()}
NAZWY_FREECAD = {"polish": "pl", "russian": "ru", "german": "de", "french": "fr"}
# Nazwa dodatku jest polska w każdym języku, więc obcy użytkownik potrzebuje dopisku, co on robi.
DOPISKI = {"en": "Surface Patterns", "de": "Oberflächenmuster", "fr": "Motifs de surface", "ru": "Узоры поверхности"}


def _ustawienia(sciezka):
    try:
        import FreeCAD
    except ImportError:
        return None
    # Atrapa FreeCAD w testach nie ma ustawień; wtedy zostaje język źródłowy.
    czytaj = getattr(FreeCAD, "ParamGet", None)
    return czytaj(sciezka) if czytaj else None


def _jezyk_freecad():
    ogolne = _ustawienia("User parameter:BaseApp/Preferences/General")
    if ogolne is None:
        return "pl"
    nazwa = ogolne.GetString("Language", "")
    if nazwa:
        kod = NAZWY_FREECAD.get(nazwa.lower(), "en")
        return kod if kod in JEZYKI else "en"
    try:
        from PySide import QtCore
    except ImportError:
        return "en"
    kod = QtCore.QLocale.system().name()[:2].lower()
    return kod if kod in JEZYKI else "en"


@lru_cache(maxsize=1)
def jezyk():
    """Kod języka tej sesji: zmienna środowiska (testy), wybór użytkownika, FreeCAD."""
    wymuszony = os.environ.get("SQ2KRR_JEZYK", "")
    if wymuszony in JEZYKI:
        return wymuszony
    wybor = wybrany_jezyk()
    return wybor if wybor in JEZYKI else _jezyk_freecad()


def wybrany_jezyk():
    """Kod wybrany ręcznie albo "" dla automatycznego. Stary wybór z jednego dodatku nadal działa."""
    for sciezka in (WSPOLNE, PREFERENCJE):
        ustawienia = _ustawienia(sciezka)
        wybor = ustawienia.GetString(KLUCZ, "") if ustawienia is not None else ""
        if wybor in JEZYKI or wybor == "auto":
            return "" if wybor == "auto" else wybor
    return ""


@lru_cache(maxsize=None)
def katalog(kod):
    if kod == "pl":
        return {}
    try:
        return json.loads((KATALOGI / f"{kod}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}   # Brak pliku nie może zablokować dodatku.


def T(tekst):
    """Tekst w języku sesji. Bez tłumaczenia wraca oryginał po polsku."""
    return katalog(jezyk()).get(tekst, tekst) if isinstance(tekst, str) else tekst


def nazwa_z_dopiskiem(nazwa):
    """„Gwintownik” po polsku, „Gwintownik (Threads)” po angielsku. Do listy środowisk i menu, nie do identyfikatorów."""
    dopisek = None if jezyk() == "pl" else DOPISKI.get(jezyk(), DOPISKI["en"])
    return f"{nazwa} ({dopisek})" if dopisek else nazwa


# Flagi jako SVG w kodzie: moduł zostaje jednym plikiem, który kopiuje się do każdego dodatku.
FLAGI = {
    "de": '<rect width="60" height="14" fill="#000"/><rect y="13" width="60" height="14" fill="#dd0000"/>'
          '<rect y="26" width="60" height="14" fill="#ffce00"/>',
    "fr": '<rect width="20" height="40" fill="#0055a4"/><rect x="20" width="20" height="40" fill="#fff"/>'
          '<rect x="40" width="20" height="40" fill="#ef4135"/>',
    "pl": '<rect width="60" height="20" fill="#fff"/><rect y="20" width="60" height="20" fill="#dc143c"/>',
    "ru": '<rect width="60" height="14" fill="#fff"/><rect y="13" width="60" height="14" fill="#0039a6"/>'
          '<rect y="26" width="60" height="14" fill="#d52b1e"/>',
    "en": '<rect width="60" height="40" fill="#012169"/><path d="M0,0 60,40M60,0 0,40" stroke="#fff" stroke-width="8"/>'
          '<path d="M0,0 60,40M60,0 0,40" stroke="#c8102e" stroke-width="3"/>'
          '<path d="M30,0V40M0,20H60" stroke="#fff" stroke-width="12"/><path d="M30,0V40M0,20H60" stroke="#c8102e" stroke-width="7"/>',
    "": '<rect width="60" height="40" rx="6" fill="#5b6b7a"/><circle cx="30" cy="20" r="15" fill="none" stroke="#fff" stroke-width="3"/>'
        '<ellipse cx="30" cy="20" rx="6" ry="15" fill="none" stroke="#fff" stroke-width="2.5"/>'
        '<path d="M15,20H45M18,12H42M18,28H42" stroke="#fff" stroke-width="2.5"/>',
}
NAZWY = {"": "Auto (FreeCAD)", **JEZYKI}
PODPOWIEDZ = {"pl": "Język wszystkich dodatków SQ2KRR. Auto bierze język z FreeCAD.",
              "en": "Language of all SQ2KRR add-ons. Auto follows FreeCAD.",
              "de": "Sprache aller SQ2KRR-Erweiterungen. Auto folgt FreeCAD.",
              "fr": "Langue de toutes les extensions SQ2KRR. Auto suit FreeCAD.",
              "ru": "Язык всех дополнений SQ2KRR. Auto следует языку FreeCAD."}
RESTART = ("Język zmieni się w całym dodatku i we wszystkich dodatkach SQ2KRR po ponownym uruchomieniu FreeCAD. Uruchomić teraz?\n\n"
           "The language of all SQ2KRR add-ons changes after FreeCAD restarts. Restart now?\n\n"
           "Die Sprache aller SQ2KRR-Erweiterungen ändert sich nach einem Neustart von FreeCAD. Jetzt neu starten?\n\n"
           "La langue de toutes les extensions SQ2KRR change après le redémarrage de FreeCAD. Redémarrer maintenant ?\n\n"
           "Язык всех дополнений SQ2KRR сменится после перезапуска FreeCAD. Перезапустить сейчас?")


def sciezka_flagi(kod):
    """Plik SVG flagi w katalogu podręcznym FreeCAD; polecenie menu przyjmuje tylko ścieżkę."""
    import FreeCAD
    katalog_flag = Path(FreeCAD.getUserCachePath()) / "SQ2KRR"
    plik = katalog_flag / f"flaga_{kod or 'auto'}.svg"
    if not plik.exists():
        katalog_flag.mkdir(parents=True, exist_ok=True)
        plik.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">{FLAGI[kod]}</svg>', encoding="utf-8")
    return str(plik)


def ustaw_jezyk(kod):
    import FreeCAD
    FreeCAD.ParamGet(WSPOLNE).SetString(KLUCZ, kod or "auto")
    FreeCAD.ParamGet(PREFERENCJE).SetString(KLUCZ, kod)
    FreeCAD.saveParameter()


def zapytaj_o_restart(rodzic=None):
    """Tak jak w menedżerze dodatków: FreeCAD zamyka się, pytając o niezapisane pliki, i startuje ponownie."""
    from PySide import QtCore, QtWidgets
    import FreeCADGui
    okno = FreeCADGui.getMainWindow()
    odpowiedz = QtWidgets.QMessageBox.question(rodzic or okno, "Język / Language / Sprache / Langue / Язык", RESTART,
                                               QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
    if odpowiedz != QtWidgets.QMessageBox.Yes:
        return
    aplikacja = QtWidgets.QApplication.instance()
    # Zamknięcie może zostać anulowane przy pytaniu o zapis; wtedy nie uruchamiamy drugiej kopii.
    if okno.close():
        QtCore.QProcess.startDetached(aplikacja.applicationFilePath(), aplikacja.arguments()[1:])


def wybierz_jezyk(kod, rodzic=None):
    if kod == wybrany_jezyk():
        return
    ustaw_jezyk(kod)
    zapytaj_o_restart(rodzic)


def przycisk_jezyka(rodzic=None, wybierz=wybierz_jezyk):
    """Przycisk z flagą do nagłówka panelu. Wygląda tak samo we wszystkich dodatkach.

    wybierz: własna obsługa dodatku, który oprócz wspólnych języków ma jeszcze inne.
    """
    from PySide import QtCore, QtGui, QtWidgets
    przycisk = QtWidgets.QToolButton(rodzic)
    przycisk.setObjectName("PrzyciskJezyka")
    przycisk.setIcon(QtGui.QIcon(sciezka_flagi(jezyk())))
    przycisk.setIconSize(QtCore.QSize(24, 16))
    przycisk.setText(jezyk().upper())
    przycisk.setToolButtonStyle(QtCore.Qt.ToolButtonTextBesideIcon)
    przycisk.setPopupMode(QtWidgets.QToolButton.InstantPopup)
    przycisk.setToolTip(PODPOWIEDZ[jezyk()])
    menu = QtWidgets.QMenu(przycisk)
    grupa = QtGui.QActionGroup(menu) if hasattr(QtGui, "QActionGroup") else QtWidgets.QActionGroup(menu)
    for kod, nazwa in NAZWY.items():
        akcja = menu.addAction(QtGui.QIcon(sciezka_flagi(kod)), nazwa)
        akcja.setCheckable(True)
        akcja.setChecked(kod == wybrany_jezyk())
        grupa.addAction(akcja)
        akcja.triggered.connect(lambda *_, k=kod: wybierz(k, przycisk))
    przycisk.setMenu(menu)
    return przycisk


class PolecenieJezyka:
    """Jedna pozycja menu „Język”: automatycznie, polski, angielski albo rosyjski."""

    def __init__(self, kod):
        self.kod = kod

    def GetResources(self):
        return {"MenuText": NAZWY[self.kod], "CmdType": "NoTransaction", "Pixmap": sciezka_flagi(self.kod),
                "ToolTip": PODPOWIEDZ[jezyk()]}

    def IsActive(self):
        return True

    def Activated(self):
        wybierz_jezyk(self.kod)


def dodaj_menu_jezyka(srodowisko, menu):
    """Podmenu ma stałą nazwę w dwóch językach, żeby dało się je znaleźć zawsze."""
    import FreeCADGui
    nazwy = []
    for kod in ("", *JEZYKI):
        nazwa = f"{DODATEK}_Jezyk_{kod or 'auto'}"
        FreeCADGui.addCommand(nazwa, PolecenieJezyka(kod))
        nazwy.append(nazwa)
    srodowisko.appendMenu([menu, "Język / Language"], nazwy)


def znak():
    """Znak dziesiętny w języku sesji."""
    return "." if jezyk() == "en" else ","


def przecinek(tekst):
    """Znak dziesiętny zgodny z językiem: kropka po angielsku, przecinek po polsku i rosyjsku."""
    return tekst if jezyk() == "en" else tekst.replace(".", ",")


def Lista(*argumenty):
    """QComboBox, który pokazuje tłumaczenie, a oddaje i przyjmuje polski oryginał.

    Dzięki temu nastawy zapisane w dokumencie i porównania w kodzie nie zależą od języka.
    """
    return klasa_listy()(*argumenty)


@lru_cache(maxsize=1)
def klasa_listy():
    try:
        from PySide import QtCore, QtWidgets
    except ImportError:
        from PySide6 import QtCore, QtWidgets
    sygnal = getattr(QtCore, "Signal", None) or QtCore.pyqtSignal
    ORYGINAL = QtCore.Qt.UserRole + 77

    class ListaJezykowa(QtWidgets.QComboBox):
        currentTextChanged = sygnal(str)

        def __init__(self, *argumenty):
            super().__init__(*argumenty)
            self.currentIndexChanged.connect(lambda *_: self.currentTextChanged.emit(self.currentText()))

        def addItem(self, *argumenty):
            miejsce = next(i for i, a in enumerate(argumenty) if isinstance(a, str))
            tekst = argumenty[miejsce]
            super().addItem(*argumenty[:miejsce], T(tekst), *argumenty[miejsce + 1:])
            self.setItemData(self.count() - 1, tekst, ORYGINAL)

        def addItems(self, teksty):
            for tekst in teksty:
                self.addItem(tekst)

        def itemText(self, numer):
            oryginal = self.itemData(numer, ORYGINAL)
            return super().itemText(numer) if oryginal is None else oryginal

        def currentText(self):
            return super().currentText() if self.isEditable() else self.itemText(self.currentIndex())

        def findText(self, tekst, *_):
            return next((i for i in range(self.count()) if self.itemText(i) == tekst), -1)

        def setCurrentText(self, tekst):
            numer = self.findText(tekst)
            if numer >= 0:
                self.setCurrentIndex(numer)
            elif self.isEditable():
                super().setCurrentText(tekst)

    return ListaJezykowa


@lru_cache(maxsize=None)
def _szablony(kod):
    """Wpisy z polami {0} jako wyrażenia: „Koło {0}” rozpozna gotowe „Koło 3”."""
    wynik = []
    for wzor, tlumaczenie in katalog(kod).items():
        if "{" not in wzor or len(re.sub(r"\{[^}]*\}|\W", "", wzor)) < 3:
            continue
        czesci = re.split(r"\{\d[^}]*\}", wzor)
        wynik.append((re.compile("(.+?)".join(map(re.escape, czesci)), re.DOTALL), re.findall(r"\{(\d)[^}]*\}", wzor),
                      re.sub(r"\{(\d)[^}]*\}", r"{\1}", tlumaczenie)))
    # Najdłuższy wzór jest najdokładniejszy, więc ma pierwszeństwo.
    return sorted(wynik, key=lambda w: -len(w[0].pattern))


def Tn(nazwa):
    """Nazwa złożona zapisana po polsku w danych, np. część modelu, w języku sesji."""
    gotowa = T(nazwa)
    if gotowa != nazwa or jezyk() == "pl" or not isinstance(nazwa, str):
        return gotowa
    for wzor, numery, tlumaczenie in _szablony(jezyk()):
        pasuje = wzor.fullmatch(nazwa)
        if pasuje:
            pola = [Tn(pasuje[1 + numery.index(str(i))]) for i in range(len(set(numery)))]
            if jezyk() == "en":
                pola = [re.sub(r"(?<=\d),(?=\d)", ".", p) for p in pola]
            return tlumaczenie.format(*pola)
    rdzen, _, koniec = nazwa.rpartition(" ")     # „Kadłub 2” to drugi segment części „Kadłub”
    return f"{Tn(rdzen)} {koniec}" if rdzen and koniec.isdigit() else nazwa
