# SPDX-License-Identifier: MIT
# SPDX-FileNotice: Part of the Wzory Powierzchni addon.
"""Tłumaczenia interfejsu: standardowy mechanizm Qt/FreeCAD (pliki TS → QM).

Domyślnie obowiązuje język FreeCAD (Gui.addLanguagePath + Gui.updateLocale). Ręczny wybór
przyciskiem z flagą ładuje własny QTranslator i omija tłumacza FreeCAD tylko dla tekstów
Wzory Powierzchni. Brak tłumaczenia → tekst angielski (źródłowy). Nowy język: dodaj plik
resources/translations/SurfaceStudio_<kod>.ts (instrukcja w dokumentacja/TLUMACZENIA.md)
— bez zmian w kodzie generatora.
"""
import os
import re
from pathlib import Path

from . import jezyk_wspolny as wspolny
from .komunikaty import KONTEKST

TLUMACZENIA = Path(__file__).resolve().parent / 'resources' / 'translations'
# Nazwy języków w ich własnym zapisie — nie tłumaczymy ich.
JEZYKI = {
    'en': 'English', 'pl': 'Polski', 'de': 'Deutsch', 'fr': 'Français', 'it': 'Italiano', 'es': 'Español',
    'pt-PT': 'Português', 'pt-BR': 'Português (Brasil)', 'cs': 'Čeština', 'sk': 'Slovenčina',
    'uk': 'Українська', 'ru': 'Русский', 'nl': 'Nederlands', 'zh-CN': '简体中文', 'ja': '日本語', 'ko': '한국어',
}
_wlasny = None   # QTranslator wybranego ręcznie języka; None = język FreeCAD


def nazwa_jezyka(kod):
    """Nazwa w zapisie danego języka; dla języka spoza JEZYKI pytamy QLocale."""
    if kod in JEZYKI:
        return JEZYKI[kod]
    try:
        from PySide import QtCore
        return QtCore.QLocale(kod.replace('-', '_')).nativeLanguageName() or kod
    except Exception:
        return kod


def dostepne_jezyki():
    """[(kod, nazwa)]: angielski i każdy skompilowany plik QM — nowy język nie wymaga zmian w kodzie."""
    kody = sorted(p.stem[len('SurfaceStudio_'):] for p in TLUMACZENIA.glob('SurfaceStudio_*.qm'))
    return [(kod, nazwa_jezyka(kod)) for kod in ['en', *kody]]


def wybrany_jezyk():
    # Zmienna ta sama co w pozostałych dodatkach: próby okien w każdym języku bez zmiany ustawień użytkownika.
    if os.environ.get('SQ2KRR_JEZYK'):
        return os.environ['SQ2KRR_JEZYK']
    return _lokalny_wybor() or wspolny.wybrany_jezyk()


def _ustawienia_panelu():
    from PySide import QtCore
    return QtCore.QSettings('SurfaceStudio', 'Panel')


def _lokalny_wybor():
    """Jeden z trzynastu języków, które ma tylko ten dodatek. Polski, angielski i rosyjski są wspólne."""
    try:
        kod = str(_ustawienia_panelu().value('jezyk', '') or '')
    except Exception:
        return ''
    return '' if kod in wspolny.JEZYKI else kod


def przenies_dawny_wybor():
    """Do wersji 1.5 polski, angielski i rosyjski też były zapisane tylko w tym dodatku."""
    import FreeCAD as App
    kod = str(_ustawienia_panelu().value('jezyk', '') or '')
    if kod not in wspolny.JEZYKI:
        return
    pref = App.ParamGet(wspolny.PREFERENCJE)
    if not pref.GetString(wspolny.KLUCZ, ''):
        pref.SetString(wspolny.KLUCZ, kod)
    _ustawienia_panelu().setValue('jezyk', '')


def wybierz(kod, rodzic=None):
    if kod == (_lokalny_wybor() or wspolny.wybrany_jezyk()):
        return
    if kod in ('', *wspolny.JEZYKI):
        _ustawienia_panelu().setValue('jezyk', '')
        wspolny.ustaw_jezyk(kod)
    else:
        _ustawienia_panelu().setValue('jezyk', kod)
    wspolny.zapytaj_o_restart(rodzic)


def przycisk_jezyka(rodzic=None):
    """Wspólny przycisk z flagą, a pod nim języki dostępne tylko w tym dodatku."""
    from PySide import QtGui
    przycisk = wspolny.przycisk_jezyka(rodzic, wybierz)
    biezacy, lokalny = kod_jezyka(), _lokalny_wybor()
    if biezacy.split('-')[0] not in wspolny.JEZYKI:   # np. FreeCAD po niemiecku
        przycisk.setIcon(QtGui.QIcon(wspolny.sciezka_flagi('')))
        przycisk.setText(biezacy[:2].upper())
    if lokalny:
        for akcja in przycisk.menu().actions():
            akcja.setChecked(False)
    inne = przycisk.menu().addMenu(translate('SurfaceStudio', 'Other languages (partly translated)'))
    for kod, nazwa in dostepne_jezyki():
        if kod in wspolny.JEZYKI:
            continue
        akcja = inne.addAction(nazwa)
        akcja.setCheckable(True)
        akcja.setChecked(kod == lokalny)
        akcja.triggered.connect(lambda *_, k=kod: wybierz(k, przycisk))
    return przycisk


def zainstaluj():
    """Wołane z init_gui: rejestracja katalogu QM w FreeCAD i ewentualny ręczny wybór języka."""
    global _wlasny
    import FreeCADGui as Gui
    Gui.addLanguagePath(str(TLUMACZENIA))
    Gui.updateLocale()
    przenies_dawny_wybor()
    kod = wybrany_jezyk()
    if not kod:
        return
    from PySide import QtCore
    _wlasny = QtCore.QTranslator()
    if kod != 'en':
        _wlasny.load(str(TLUMACZENIA / f'SurfaceStudio_{kod}.qm'))


def ustaw_tlumacza(tlumacz):
    """Dla testów i narzędzi: jawny QTranslator (None = mechanizm Qt aplikacji)."""
    global _wlasny
    _wlasny = tlumacz


def kod_jezyka():
    kod = wybrany_jezyk()
    if kod:
        return kod
    try:
        from PySide import QtCore
        return QtCore.QLocale().name().replace('_', '-')
    except ImportError:
        return 'en'


def translate(kontekst, tekst):
    """Katalog Qt, następnie uzupełnienia wydania, na końcu tekst angielski."""
    kod = kod_jezyka()
    if kod == 'en':
        return tekst
    if _wlasny is not None:
        wynik = _wlasny.translate(kontekst, tekst) or tekst
    else:
        try:
            from PySide import QtCore
            wynik = QtCore.QCoreApplication.translate(kontekst, tekst)
        except ImportError:
            wynik = tekst
    if wynik == tekst and kontekst == KONTEKST:
        from .tlumaczenia_wydania import uzupelnij
        wynik = uzupelnij(kod, tekst)
    return wynik


def tr(tekst):
    """Tekst bez literału (np. etap postępu z procesu roboczego, nazwa wzoru z katalogu)."""
    wynik=translate(KONTEKST, tekst)
    if wynik==tekst:
        from .wzory_ornamenty import TLUMACZENIA as starsze
        from .wzory_p11m import TLUMACZENIA as aktualne
        from .wzory_p12 import TLUMACZENIA as p12
        from .wzory_p12_w2 import TLUMACZENIA as w2
        from .wzory_p12_w3 import TLUMACZENIA as w3
        from .opisy import NAPISY_STRUKTUR
        nowe = {**NAPISY_STRUKTUR, **starsze, **aktualne, **p12, **w2, **w3}
        if tekst in nowe:
            kod=wybrany_jezyk()
            try:
                from PySide import QtCore
                if kod=='pl' or (not kod and QtCore.QLocale().language()==QtCore.QLocale.Polish):
                    return nowe[tekst]
            except ImportError:
                pass
    return wynik


def blad_struktury(e):
    """Silnik struktur mówi tylko po polsku; w innym języku dopisujemy, co się stało, i zostawiamy szczegół."""
    tekst = str(e)
    if kod_jezyka().split('-')[0] == 'pl' or not re.search('[ąćęłńóśźż]|^(Brak|Za|Nie|Limit|Pusta) ', tekst):
        return tekst
    return tr('The structure cannot be made with these settings. Engine message (Polish only): {0}').format(tekst)


def tekst_bledu(e):
    """Komunikat wyjątku w języku interfejsu; Blad niesie szablon i parametry osobno."""
    szablon = getattr(e, 'szablon', None)
    if szablon is None:
        return str(e)
    try:
        return translate(KONTEKST, szablon).format(*e.argumenty)
    except (IndexError, KeyError, ValueError):
        return str(e)   # uszkodzone tłumaczenie (np. brak {0}) nie może ukryć błędu


def tekst_procesu(wiersz):
    """Ostatni wiersz stderr procesu roboczego: JSON {szablon, argumenty} albo zwykły tekst."""
    import json
    try:
        d = json.loads(wiersz)
        return translate(KONTEKST, d['szablon']).format(*d.get('argumenty', []))
    except (ValueError, KeyError, TypeError, IndexError):
        return wiersz
