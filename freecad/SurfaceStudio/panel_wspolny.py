# SPDX-License-Identifier: MIT
"""Elementy panelu wspólne dla wszystkich dodatków SQ2KRR.

Wzór leży w SQ2KRR/standard/panel_wzor.py. Zmieniaj go tam i kopiuj poleceniem
python3 standard/skopiuj_wspolne.py; poprawka w kopii zniknie przy następnym kopiowaniu.

Każdy dodatek prowadzi użytkownika tak samo:
    PrzelacznikTrybu          Prosty albo Zaawansowany, zaraz pod nagłówkiem
    Krok, oznacz_krok         ponumerowane, zwijane części panelu
    Galeria, dodaj_rysunki    wybór z listy z rysunkami
    OpisOpcji                 „Co robi to ustawienie?” dla kontrolki pod kursorem
    bez_podpowiedzi           kontrola przed wydaniem: kontrolki bez opisu
"""
import math
import re
import weakref

from .jezyk_wspolny import jezyk
from .wyglad_okna import WLASNE, _ustawienia, barwy, zmiana
try:
    from PySide import QtCore, QtGui, QtWidgets
except ImportError:  # poza FreeCAD: testy
    from PySide6 import QtCore, QtGui, QtWidgets

Qt = QtCore.Qt
TEKSTY = {
    "pl": {"prosty": "Prosty", "zaawansowany": "Zaawansowany",
           "opis_prosty": "Najważniejsze ustawienia w ponumerowanych krokach. Reszta ma sprawdzone wartości.",
           "opis_zaawansowany": "Wszystkie ustawienia. To, co wybrano w trybie prostym, zostaje.",
           "krok": "Zwija i rozwija tę część panelu.", "co_robi": "Co robi to ustawienie?",
           "zwin_opis": "Zwija i rozwija opis ustawień. Opis działa także wtedy, gdy podpowiedzi przy kursorze są wyłączone.",
           "najedz": "Najedź myszą na ustawienie albo kliknij je, a tutaj pojawi się jego opis."},
    "en": {"prosty": "Simple", "zaawansowany": "Advanced",
           "opis_prosty": "The key settings in numbered steps. Everything else keeps proven values.",
           "opis_zaawansowany": "All settings. Whatever you chose in Simple mode stays.",
           "krok": "Collapses and expands this part of the panel.", "co_robi": "What does this setting do?",
           "zwin_opis": "Collapses and expands the setting description. It works even when hover hints are off.",
           "najedz": "Point at a setting or click it and its description appears here."},
    "ru": {"prosty": "Простой", "zaawansowany": "Расширенный",
           "opis_prosty": "Главные настройки по шагам. Остальные имеют проверенные значения.",
           "opis_zaawansowany": "Все настройки. Выбранное в простом режиме сохраняется.",
           "krok": "Сворачивает и разворачивает эту часть панели.", "co_robi": "Что делает эта настройка?",
           "zwin_opis": "Сворачивает и разворачивает описание настроек. Оно работает и при выключенных подсказках.",
           "najedz": "Наведите курсор на настройку или щёлкните по ней, и здесь появится её описание."},
    "de": {"prosty": "Einfach", "zaawansowany": "Erweitert",
           "opis_prosty": "Die wichtigsten Einstellungen in nummerierten Schritten. Der Rest hat bewährte Werte.",
           "opis_zaawansowany": "Alle Einstellungen. Deine Auswahl aus dem einfachen Modus bleibt erhalten.",
           "krok": "Klappt diesen Teil des Panels ein und aus.", "co_robi": "Was bewirkt diese Einstellung?",
           "zwin_opis": "Klappt die Beschreibung ein und aus. Sie funktioniert auch bei ausgeschalteten Hinweisen am Mauszeiger.",
           "najedz": "Zeige auf eine Einstellung oder klicke sie an, hier erscheint ihre Beschreibung."},
    "fr": {"prosty": "Simple", "zaawansowany": "Avancé",
           "opis_prosty": "Les réglages essentiels en étapes numérotées. Le reste garde des valeurs éprouvées.",
           "opis_zaawansowany": "Tous les réglages. Vos choix du mode simple sont conservés.",
           "krok": "Replie et déplie cette partie du panneau.", "co_robi": "Que fait ce réglage ?",
           "zwin_opis": "Replie et déplie la description. Elle fonctionne même quand les info-bulles sont désactivées.",
           "najedz": "Survolez un réglage ou cliquez dessus, sa description apparaît ici."},
}
KONTROLKI = (QtWidgets.QAbstractButton, QtWidgets.QComboBox, QtWidgets.QAbstractSpinBox, QtWidgets.QLineEdit, QtWidgets.QAbstractSlider)
# Przyciski, które Qt dokłada samo: nie są ustawieniami dodatku.
WEWNETRZNE = ("qt_dockwidget_floatbutton", "qt_dockwidget_closebutton", "qt_spinbox_lineedit", "qt_scrollarea_viewport")


def napis(klucz):
    return TEKSTY[jezyk()][klucz]


# ------------------------------------------------------------------ tryb

class PrzelacznikTrybu(QtWidgets.QWidget):
    """Prosty | Zaawansowany, w każdym dodatku w tym samym miejscu.

    Zachowuje się jak pole wyboru (isChecked, setChecked, toggled; zaznaczone znaczy
    „zaawansowany”), więc zastępuje dawne przełączniki bez zmian w reszcie kodu dodatku.
    """
    toggled = QtCore.Signal(bool)

    def __init__(self, zaawansowany=False, opis_prostego="", opis_zaawansowanego=""):
        super().__init__()
        self.setProperty("studio_tryb", "tak")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.prosty = self._przycisk(napis("prosty"), opis_prostego or napis("opis_prosty"), False)
        self.zaawansowany = self._przycisk(napis("zaawansowany"), opis_zaawansowanego or napis("opis_zaawansowany"), True)
        uklad = QtWidgets.QHBoxLayout(self)
        uklad.setContentsMargins(2, 2, 2, 2)
        uklad.setSpacing(2)
        uklad.addWidget(self.prosty)
        uklad.addWidget(self.zaawansowany)
        self._tryb = bool(zaawansowany)
        self._zaznacz(self._tryb)

    def _przycisk(self, tekst, opis, tryb):
        przycisk = QtWidgets.QPushButton(tekst)
        przycisk.setCheckable(True)
        przycisk.setAutoDefault(False)
        przycisk.setToolTip(f"<p>{opis}</p>")
        przycisk.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        przycisk.clicked.connect(lambda *_: self.setChecked(tryb))
        return przycisk

    def _zaznacz(self, zaawansowany):
        self.prosty.setChecked(not zaawansowany)
        self.zaawansowany.setChecked(zaawansowany)

    def isChecked(self):
        return self._tryb

    def setChecked(self, zaawansowany):
        zaawansowany = bool(zaawansowany)
        # Kliknięcie wybranego przycisku odznaczyłoby go, więc stan nakładamy zawsze.
        self._zaznacz(zaawansowany)
        if zaawansowany != self._tryb:
            self._tryb = zaawansowany
            self.toggled.emit(zaawansowany)


# ------------------------------------------------------------------ kroki

_kroki = weakref.WeakSet()
_podlaczone = []


def znaczek(numer, bok=20):
    """Numer kroku w kółku w kolorze akcentu dodatku."""
    k = barwy()
    mapa = QtGui.QPixmap(2 * bok, 2 * bok)
    mapa.setDevicePixelRatio(2.0)
    mapa.fill(Qt.transparent)
    malarz = QtGui.QPainter(mapa)
    malarz.setRenderHint(QtGui.QPainter.Antialiasing)
    malarz.setPen(Qt.NoPen)
    malarz.setBrush(QtGui.QColor(k["akcent"]))
    malarz.drawEllipse(QtCore.QRectF(1, 1, bok - 2, bok - 2))
    pismo = malarz.font()
    pismo.setBold(True)
    pismo.setPixelSize(round(bok * .58))
    malarz.setFont(pismo)
    malarz.setPen(QtGui.QColor(k["na_akcencie"]))
    malarz.drawText(QtCore.QRectF(0, 0, bok, bok), Qt.AlignCenter, str(numer))
    malarz.end()
    return QtGui.QIcon(mapa)


def _pusta_ikona():
    mapa = QtGui.QPixmap(1, 20)
    mapa.fill(Qt.transparent)
    return QtGui.QIcon(mapa)


def oznacz_krok(przycisk, tytul, numer=0, otwarty=True, zwijany=True):
    """Nagłówek kroku: numer w kółku, strzałka i tytuł.

    Dodatki mają własne klasy sekcji. Wszystkie opisują nagłówek tą funkcją, dlatego kroki wyglądają
    wszędzie jednakowo. Numer 0 oznacza zwykłą sekcję bez numeru, jak w trybie zaawansowanym.
    Krok, którego nie da się zwinąć (zwijany=False), nie ma strzałki.
    """
    rola = "tak" if zwijany else "staly"
    if przycisk.property("studio_krok") != rola:
        przycisk.setProperty("studio_krok", rola)
        # Qt dobiera reguły stylu raz; cecha nadana już ubranemu przyciskowi działa dopiero po ponownym ubraniu.
        przycisk.style().unpolish(przycisk)
        przycisk.style().polish(przycisk)
    przycisk._krok = (tytul, numer, otwarty, zwijany)
    if isinstance(przycisk, QtWidgets.QToolButton):
        przycisk.setArrowType(Qt.NoArrow)
        przycisk.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
    # QToolButton bez ikony środkuje napis; wąska, pusta ikona trzyma go przy lewej krawędzi.
    przycisk.setIconSize(QtCore.QSize(20 if numer else 1, 20))
    przycisk.setIcon(znaczek(numer) if numer else _pusta_ikona())
    przycisk.setText((("▾  " if otwarty else "▸  ") if zwijany else "") + tytul)
    _kroki.add(przycisk)
    if not _podlaczone:
        # Kolor znaczka należy do motywu, więc po zmianie wyglądu rysujemy je od nowa.
        _podlaczone.append(zmiana().zmieniono.connect(_odswiez_kroki))


def naglowek_kroku(tytul, podpowiedz=""):
    """Nagłówek kroku, którego nie da się zwinąć: zwykle ostatni, z wymiarami i opcjami."""
    przycisk = QtWidgets.QPushButton()
    przycisk.setAutoDefault(False)
    przycisk.setFocusPolicy(Qt.NoFocus)
    przycisk.setToolTip(f"<p>{podpowiedz}</p>" if podpowiedz else "")
    oznacz_krok(przycisk, tytul, zwijany=False)
    return przycisk


def _odswiez_kroki():
    for przycisk in list(_kroki):
        try:
            oznacz_krok(przycisk, *przycisk._krok)
        except RuntimeError:
            pass      # Qt usunął już przycisk zamkniętego okna


class Krok(QtWidgets.QWidget):
    """Zwijana część panelu dla dodatków, które nie mają własnej klasy sekcji."""
    przelaczono = QtCore.Signal(bool)

    def __init__(self, tytul, otwarty=True, podpowiedz=""):
        super().__init__()
        self.tytul, self.numer, self.wybor = tytul, 0, ""
        self.naglowek = QtWidgets.QPushButton()
        self.naglowek.setAutoDefault(False)
        self.naglowek.setToolTip(f"<p>{podpowiedz or napis('krok')}</p>")
        self.naglowek.clicked.connect(lambda *_: self.otworz(not self.otwarty, True))
        self.tresc = QtWidgets.QWidget()
        self.uklad = QtWidgets.QVBoxLayout(self.tresc)
        self.uklad.setContentsMargins(0, 6, 0, 10)
        self.uklad.setSpacing(8)
        calosc = QtWidgets.QVBoxLayout(self)
        calosc.setContentsMargins(0, 0, 0, 0)
        calosc.setSpacing(0)
        calosc.addWidget(self.naglowek)
        calosc.addWidget(self.tresc)
        self.otworz(otwarty)

    def _opisz(self):
        oznacz_krok(self.naglowek, f"{self.tytul}: {self.wybor}" if self.wybor else self.tytul, self.numer, self.otwarty)

    def otworz(self, tak=True, zglos=False):
        self.otwarty = bool(tak)
        self.tresc.setVisible(self.otwarty)
        self._opisz()
        if zglos:
            self.przelaczono.emit(self.otwarty)

    def ponumeruj(self, numer=0):
        self.numer = numer
        self._opisz()

    def podsumuj(self, wybor=""):
        """Zwinięty krok pokazuje w nagłówku, co w nim wybrano."""
        self.wybor = wybor
        self._opisz()

    def dodaj(self, *elementy):
        for element in elementy:
            (self.uklad.addLayout if isinstance(element, QtWidgets.QLayout) else self.uklad.addWidget)(element)
        return self


def ponumeruj(kroki, numerowac=True):
    """Numeruje widoczne kroki od 1; w trybie zaawansowanym (numerowac=False) zdejmuje numery.

    Krokiem jest obiekt z metodą ponumeruj albo sam przycisk nagłówka opisany przez oznacz_krok.
    """
    numer = 0
    for krok in kroki:
        if krok.isHidden():
            continue
        numer += 1
        if hasattr(krok, "ponumeruj"):
            krok.ponumeruj(numer if numerowac else 0)
        else:
            tytul, _, otwarty, zwijany = krok._krok
            oznacz_krok(krok, tytul, numer if numerowac else 0, otwarty, zwijany)


# ------------------------------------------------------------------ listy z rysunkami

def _ikona(obraz):
    if isinstance(obraz, QtGui.QIcon):
        return obraz
    return QtGui.QIcon(obraz if isinstance(obraz, QtGui.QPixmap) else str(obraz))


def _dymek(nazwa, opis):
    return f"<p><b>{nazwa}</b></p><p>{opis}</p>" if opis else nazwa


class Galeria(QtWidgets.QListWidget):
    """Lista wyboru z rysunkami: obrazek, pod nim nazwa, a opis w podpowiedzi i w polu „Co robi to ustawienie?”.

    Lista rośnie do wszystkich pozycji i przewija się razem z panelem; `wiersze` ogranicza wysokość
    długich list, które wtedy przewijają się u siebie.
    """
    wybrano = QtCore.Signal(str)

    def __init__(self, pozycje=(), rozmiar=(112, 84), wiersze=0):
        super().__init__()
        self.setProperty("studio_galeria", "tak")
        self.wiersze = wiersze
        self.setViewMode(QtWidgets.QListView.IconMode)
        self.setIconSize(QtCore.QSize(*rozmiar))
        # Miejsce na rysunek, dwa wiersze nazwy oraz ramkę i odstępy karty; ciaśniejsza karta ucinała drugi wiersz.
        self.setGridSize(QtCore.QSize(rozmiar[0] + 18, rozmiar[1] + 2 * self.fontMetrics().lineSpacing() + 36))
        self.setResizeMode(QtWidgets.QListView.Adjust)
        self.setMovement(QtWidgets.QListView.Static)
        self.setWordWrap(True)
        # Nazwa łamie się na dwa wiersze; skracanie wielokropkiem ucinało ją już po pierwszym słowie.
        self.setTextElideMode(Qt.ElideNone)
        self.setMouseTracking(True)      # opis pozycji pod kursorem bez czekania na dymek
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded if wiersze else Qt.ScrollBarAlwaysOff)
        self.itemClicked.connect(lambda element: self.wybrano.emit(element.data(Qt.UserRole)))
        self.itemActivated.connect(lambda element: self.wybrano.emit(element.data(Qt.UserRole)))
        self.wstaw(pozycje)

    def wstaw(self, pozycje):
        """pozycje: [(klucz, nazwa, opis, obraz)]; obraz to ścieżka pliku, QPixmap albo QIcon."""
        self.clear()
        for klucz, nazwa, opis, obraz in pozycje:
            element = QtWidgets.QListWidgetItem(_ikona(obraz), nazwa)
            element.setData(Qt.UserRole, klucz)
            element.setToolTip(_dymek(nazwa, opis))
            element.setTextAlignment(Qt.AlignHCenter | Qt.AlignTop)
            # Równe karty bez względu na proporcje rysunku i długość nazwy.
            element.setSizeHint(self.gridSize() - QtCore.QSize(6, 6))
            self.addItem(element)
        self._dopasuj()

    def _elementy(self):
        return [self.item(i) for i in range(self.count())]

    def biezacy(self):
        element = self.currentItem()
        return element.data(Qt.UserRole) if element is not None and element.isSelected() else None

    def ustaw(self, klucz):
        """Zaznacza pozycję bez zgłaszania wyboru: to program odtwarza stan, a nie użytkownik klika."""
        element = next((e for e in self._elementy() if e.data(Qt.UserRole) == klucz), None)
        if element is None:
            self.clearSelection()
            return
        self.setCurrentItem(element)

    def filtruj(self, fraza):
        """Zostawia pozycje, których nazwa albo opis zawiera wszystkie słowa; zwraca, ile ich zostało."""
        slowa = fraza.lower().split()
        for element in self._elementy():
            tresc = (element.text() + " " + re.sub(r"<[^>]+>", " ", element.toolTip())).lower()
            element.setHidden(not all(s in tresc for s in slowa))
        self._dopasuj()
        return sum(not e.isHidden() for e in self._elementy())

    def _dopasuj(self):
        widoczne = sum(not e.isHidden() for e in self._elementy())
        kolumny = max(1, (self.viewport().width() or self.width()) // self.gridSize().width())
        rzedy = max(1, math.ceil(widoczne / kolumny))
        if self.wiersze:
            rzedy = min(rzedy, self.wiersze)
        self.setFixedHeight(rzedy * self.gridSize().height() + 2 * self.frameWidth() + 6)

    def resizeEvent(self, zdarzenie):
        super().resizeEvent(zdarzenie)
        self._dopasuj()

    def wheelEvent(self, zdarzenie):
        # Lista bez własnego przewijania oddaje kółko panelowi, inaczej zatrzymywałaby przewijanie.
        if self.wiersze:
            super().wheelEvent(zdarzenie)
        else:
            zdarzenie.ignore()


class _WierszZRysunkiem(QtWidgets.QStyledItemDelegate):
    """Wiersz rozwiniętej listy z dużym rysunkiem. Qt bierze rozmiar ikon z małego, zwiniętego pola, więc podajemy go sami."""

    def __init__(self, rozmiar, rodzic):
        super().__init__(rodzic)
        self.rozmiar = QtCore.QSize(*rozmiar)

    def initStyleOption(self, opcja, indeks):
        super().initStyleOption(opcja, indeks)
        opcja.decorationSize = self.rozmiar

    def sizeHint(self, opcja, indeks):
        zwykly = super().sizeHint(opcja, indeks)
        return QtCore.QSize(zwykly.width() + self.rozmiar.width(), max(zwykly.height(), self.rozmiar.height() + 8))


def dodaj_rysunki(lista, obrazy, rozmiar=(64, 48)):
    """Rysunki przy pozycjach listy rozwijanej. obrazy: {dane albo tekst pozycji: ścieżka, QPixmap albo QIcon}.

    W rozwiniętej liście rysunek jest duży, a w zwiniętym polu zostaje mały znaczek, żeby pole nie rosło.
    """
    lista.setIconSize(QtCore.QSize(round(rozmiar[0] * .42), round(rozmiar[1] * .42)))
    if not isinstance(lista.itemDelegate(), _WierszZRysunkiem):      # lista wypełniana od nowa przy każdej zmianie pasma dostaje go raz
        lista.setItemDelegate(_WierszZRysunkiem(rozmiar, lista))
    for numer in range(lista.count()):
        dane = lista.itemData(numer)
        obraz = obrazy.get(dane) if isinstance(dane, str) and dane in obrazy else obrazy.get(lista.itemText(numer))
        if obraz is not None:
            lista.setItemIcon(numer, _ikona(obraz))
    return lista


# ------------------------------------------------------------------ opis opcji

def _w_gore(widzet, granica, ile):
    """Kontrolka i jej rodzice: opis ma często dopiero wiersz albo ramka wokół pola."""
    while widzet is not None and ile > 0:
        yield widzet
        if widzet is granica:
            return
        widzet, ile = widzet.parentWidget(), ile - 1


def _miejsce_w_ukladzie(uklad, widzet):
    """(układ, numer pozycji) kontrolki, także w układzie zagnieżdżonym."""
    for numer in range(uklad.count()):
        pozycja = uklad.itemAt(numer)
        if pozycja.widget() is widzet:
            return uklad, numer
        znalezione = _miejsce_w_ukladzie(pozycja.layout(), widzet) if pozycja.layout() is not None else None
        if znalezione:
            return znalezione
    return None


def _etykieta(widzet):
    """Napis stojący przy polu: w formularzu, w tym samym wierszu siatki albo przed polem w rzędzie."""
    rodzic = widzet.parentWidget()
    miejsce = _miejsce_w_ukladzie(rodzic.layout(), widzet) if rodzic is not None and rodzic.layout() is not None else None
    if miejsce is None:
        return ""
    uklad, numer = miejsce
    if isinstance(uklad, QtWidgets.QFormLayout):
        kandydaci = [uklad.labelForField(widzet)]
    elif isinstance(uklad, QtWidgets.QGridLayout):
        wiersz, kolumna = uklad.getItemPosition(numer)[:2]
        kandydaci = [p.widget() for p in (uklad.itemAtPosition(wiersz, k) for k in range(kolumna - 1, -1, -1)) if p is not None]
    else:
        kandydaci = [uklad.itemAt(i).widget() for i in range(numer - 1, -1, -1)]
    return next((k.text() for k in kandydaci if isinstance(k, QtWidgets.QLabel) and k.text().strip()), "")


def _nazwa(widzet):
    """Krótka nazwa ustawienia do tytułu opisu. Pola liczbowe i listy mają ją w napisie obok."""
    if widzet.accessibleName():
        tekst = widzet.accessibleName()
    elif isinstance(widzet, (QtWidgets.QAbstractButton, QtWidgets.QLabel)):
        tekst = widzet.text()
    elif isinstance(widzet, QtWidgets.QGroupBox):
        tekst = widzet.title()
    else:
        tekst = _etykieta(widzet)
    tekst = re.sub(r"<[^>]+>|^[▾▸]\s*|&(?=\w)", "", tekst).strip().rstrip(":")
    return tekst if len(tekst) <= 60 else ""


def opis_kontrolki(widzet, granica=None, miejsce=None, ile=5):
    """(nazwa, opis) kontrolki. Opis to jej podpowiedź, także wtedy, gdy dymki są wyłączone."""
    widok = widzet.parentWidget() if widzet.objectName() == "qt_scrollarea_viewport" else None
    if isinstance(widok, QtWidgets.QAbstractItemView) and miejsce is not None:
        pozycja = widok.indexAt(miejsce)
        tekst = pozycja.data(Qt.ToolTipRole) if pozycja.isValid() else ""
        if tekst:
            return "", tekst
    for przodek in _w_gore(widzet, granica, ile):
        # Dodatki, które gaszą dymki przez wyczyszczenie tekstu, trzymają jego kopię we własności.
        tekst = przodek.toolTip() or przodek.property("podpowiedz") or przodek.accessibleDescription()
        if tekst:
            return _nazwa(widzet) or _nazwa(przodek), str(tekst)
    return "", ""


class OpisOpcji(QtWidgets.QFrame):
    """„Co robi to ustawienie?”: opis kontrolki pod kursorem albo z fokusem.

    Tekst bierze z podpowiedzi kontrolek, więc dodatek niczego nie opisuje drugi raz. Pole da się
    zwinąć do jednego wiersza; wybór pamięta każdy dodatek osobno, tak jak wyłączenie dymków.
    """
    ZDARZENIA = (QtCore.QEvent.Enter, QtCore.QEvent.FocusIn, QtCore.QEvent.MouseMove)

    def __init__(self, panel, poczatek=""):
        super().__init__()
        self.panel, self.poczatek = panel, poczatek or napis("najedz")
        self.setProperty("studio_opis", "tak")
        self.naglowek = QtWidgets.QPushButton()
        self.naglowek.setAutoDefault(False)
        self.naglowek.setProperty("studio_opis_naglowek", "tak")
        self.naglowek.setToolTip(f"<p>{napis('zwin_opis')}</p>")
        self.naglowek.clicked.connect(lambda *_: self.rozwin(not self.rozwiniety, True))
        self.tresc = QtWidgets.QLabel()
        self.tresc.setWordWrap(True)
        self.tresc.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.tresc.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.przewijanie = QtWidgets.QScrollArea()
        self.przewijanie.setWidgetResizable(True)
        self.przewijanie.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.przewijanie.setWidget(self.tresc)
        # Stała wysokość: panel nie skacze, gdy opisy mają różną długość.
        self.przewijanie.setFixedHeight(round(self.fontMetrics().lineSpacing() * 4.4))
        uklad = QtWidgets.QVBoxLayout(self)
        uklad.setContentsMargins(0, 0, 0, 0)
        uklad.setSpacing(0)
        uklad.addWidget(self.naglowek)
        uklad.addWidget(self.przewijanie)
        ustawienia = _ustawienia(WLASNE)
        self.rozwin(ustawienia is None or ustawienia.GetBool("OpisOpcji", True))
        self.pokaz("", self.poczatek)
        QtWidgets.QApplication.instance().installEventFilter(self)

    def rozwin(self, tak=True, zapamietaj=False):
        self.rozwiniety = bool(tak)
        self.przewijanie.setVisible(self.rozwiniety)
        self.naglowek.setText(("▾  " if self.rozwiniety else "▸  ") + napis("co_robi"))
        ustawienia = _ustawienia(WLASNE)
        if zapamietaj and ustawienia is not None:
            ustawienia.SetBool("OpisOpcji", self.rozwiniety)

    def pokaz(self, nazwa, opis):
        # Podpowiedzi bywają akapitem HTML; zdejmujemy go, żeby nazwa i opis stały tuż pod sobą.
        tresc = re.sub(r"^\s*(<qt>|<p>)+|(</p>|</qt>)+\s*$", "", opis)
        self.tresc.setText((f"<b>{nazwa}</b><br>" if nazwa else "") + tresc)
        self.przewijanie.verticalScrollBar().setValue(0)

    _w_filtrze = False

    def eventFilter(self, obiekt, zdarzenie):
        # Samo odczytanie rodzaju potrafi posprzątać stare obiekty Qt, a ich znikanie wysyła następne zdarzenia do tego filtra.
        if self._w_filtrze:
            return False
        self._w_filtrze = True
        try:
            rodzaj = zdarzenie.type()
        finally:
            self._w_filtrze = False
        if rodzaj not in self.ZDARZENIA or not self.rozwiniety or not isinstance(obiekt, QtWidgets.QWidget):
            return False
        if obiekt is self.panel or not self.panel.isAncestorOf(obiekt) or self.isAncestorOf(obiekt):
            return False
        miejsce = None
        if rodzaj == QtCore.QEvent.MouseMove:
            # Ruch myszy interesuje nas tylko nad listami, gdzie każda pozycja ma własny opis.
            if obiekt.objectName() != "qt_scrollarea_viewport":
                return False
            miejsce = zdarzenie.position().toPoint() if hasattr(zdarzenie, "position") else zdarzenie.pos()
        nazwa, opis = opis_kontrolki(obiekt, self.panel, miejsce)
        if opis:
            self.pokaz(nazwa, opis)
        return False


# ------------------------------------------------------------------ kontrola przed wydaniem

def bez_podpowiedzi(panel):
    """Widoczne kontrolki panelu bez podpowiedzi. Przed wydaniem lista ma być pusta (konstytucja, rozdział 8)."""
    wynik = []
    for kontrolka in panel.findChildren(QtWidgets.QWidget):
        if not isinstance(kontrolka, KONTROLKI) or not kontrolka.isVisibleTo(panel) or kontrolka.objectName() in WEWNETRZNE:
            continue
        # Pole wewnątrz listy albo pola liczbowego dziedziczy opis po całej kontrolce.
        if isinstance(kontrolka.parentWidget(), (QtWidgets.QAbstractSpinBox, QtWidgets.QComboBox, QtWidgets.QScrollBar, QtWidgets.QAbstractItemView,
                                                 QtWidgets.QTabBar)):
            continue      # także strzałki przewijania zakładek: rysuje je Qt i nie mają własnej treści
        if isinstance(kontrolka, QtWidgets.QScrollBar) or opis_kontrolki(kontrolka, panel, ile=2)[1]:
            continue
        if kontrolka.property("studio_krok") == "staly":
            continue      # nagłówek, którego nie da się zwinąć, niczego nie przełącza: to tytuł, a nie kontrolka
        wynik.append(f"{type(kontrolka).__name__}: {_nazwa(kontrolka) or kontrolka.objectName() or '?'}")
    return wynik
