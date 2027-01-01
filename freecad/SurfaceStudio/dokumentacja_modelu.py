# SPDX-License-Identifier: MIT
# SPDX-FileNotice: Part of the Wzory Powierzchni addon.
"""Dokumentacja reliefu we wspólnym układzie dodatków SQ2KRR. Wymaga FreeCAD.

Treść bierze z opisu powierzchni zapisanego w reliefie (OpisPowierzchniJSON), tego samego, z którego
korzysta Rysunek techniczny: wartości zadane i zastosowane nie mogą się więc rozejść z modelem.
"""
import json

from . import dokumentacja_wspolna as wspolna
from . import jezyki
from .precision_ui import tlumacz
from .zadanie import WERSJA

__all__ = ['dokument', 'ma_opis']

KIERUNKI = {'wypukly': ('wypukły', 'raised'), 'wklesly': ('wgłębny', 'inward')}


def _po_polsku():
    return jezyki.kod_jezyka().replace('_', '-').split('-')[0] == 'pl'


def ma_opis(obj):
    """Wynik Wzorów Powierzchni: siatka z zapisanym opisem powierzchni."""
    return hasattr(obj, 'Mesh') and bool(getattr(obj, 'OpisPowierzchniJSON', ''))


def _liczba(wartosc, jednostka=''):
    return '—' if wartosc is None else wspolna._liczba(float(wartosc), 3) + jednostka


def _zadane_i_uzyte(zadane, uzyte):
    """„1,2 → 1,25”, gdy silnik dopasował wartość do limitu siatki; sama liczba, gdy użył zadanej."""
    if uzyte is None or zadane is None or abs(float(uzyte) - float(zadane)) < 5e-4:
        return _liczba(zadane)
    return f'{_liczba(zadane)} → {_liczba(uzyte)}'


def _dodatki(wpis):
    zakres, uzyte = wpis.get('zakres') or {}, wpis.get('zastosowane') or {}
    uwagi = []
    if uzyte.get('liczba_zebow'):
        uwagi.append(tlumacz('{0} zębów', '{0} teeth').format(uzyte['liczba_zebow']))
    if zakres.get('drugi_wzor'):
        uwagi.append(tlumacz('z drugim wzorem', 'with a second pattern'))
    if zakres.get('strefy'):
        uwagi.append(tlumacz('strefy: {0}', 'zones: {0}').format(zakres['strefy']))
    if zakres.get('maska'):
        uwagi.append(tlumacz('z maską', 'masked'))
    if (wpis.get('obraz') or {}).get('plik'):
        uwagi.append(tlumacz('obraz: {0}', 'image: {0}').format(wpis['obraz']['plik']))
    return ', '.join(uwagi) or '—'


def _wiersz(wpis):
    zadane, uzyte = wpis.get('zadane') or {}, wpis.get('zastosowane') or {}
    nazwa = (wpis.get('nazwa') or {}).get('pl' if _po_polsku() else 'en') or wpis.get('wzor', '')
    sciana = wpis.get('sciana', '')
    return (tlumacz('cała bryła', 'whole solid') if sciana == 'Face0' else sciana, nazwa, tlumacz(*KIERUNKI.get(wpis.get('kierunek'), ('—', '—'))),
            _zadane_i_uzyte(zadane.get('podzialka_mm'), uzyte.get('podzialka_mm')), _liczba(zadane.get('wysokosc_mm')),
            _liczba(zadane.get('obrot_deg'), '°'), _dodatki(wpis))


def _ustawienia(obj, opis):
    wynik = [(tlumacz('Obiekt', 'Object'), obj.Label)]
    zrodlo = getattr(obj, 'Zrodlo', None)
    if zrodlo is not None:
        wynik.append((tlumacz('Bryła pod wzorem', 'Solid under the pattern'), zrodlo.Label))
    if opis.get('trojkaty'):
        wynik.append((tlumacz('Trójkąty siatki', 'Mesh triangles'), f"{int(opis['trojkaty']):,}".replace(',', ' ')))
    if opis.get('rozciagniecie_maks'):
        wynik.append((tlumacz('Największe rozciągnięcie wzoru', 'Largest pattern stretch'), _liczba(opis['rozciagniecie_maks'])))
    if getattr(obj, 'Nieaktualny', False):
        wynik.append((tlumacz('Stan', 'State'), tlumacz('nieaktualny: bryła zmieniła się po wygenerowaniu wzoru', 'outdated: the solid changed after the pattern was generated')))
    return wynik


def _druk(obj):
    from . import drukowalnosc
    from .jezyki import tr
    parametry = json.loads(getattr(obj, 'ParametryJSON', '') or '{}')
    wynik = []
    if parametry.get('profil') in drukowalnosc.NAZWY_PROFILI:
        wynik.append((tlumacz('Profil drukarki', 'Printer profile'), tr(drukowalnosc.NAZWY_PROFILI[parametry['profil']])))
    if isinstance(parametry.get('krok'), (int, float)):
        wynik.append((tlumacz('Największy krok siatki', 'Maximum mesh step'), _liczba(parametry['krok'], ' mm')))
    return wynik


def dokument(obj):
    opis = json.loads(obj.OpisPowierzchniJSON)
    naglowki = [tlumacz(*para) for para in (('Ściana', 'Face'), ('Wzór', 'Pattern'), ('Relief', 'Relief'), ('Podziałka [mm]', 'Pitch [mm]'),
                                            ('Wysokość [mm]', 'Height [mm]'), ('Obrót', 'Rotation'), ('Dodatki', 'Extras'))]
    uwagi = [opis['uwaga']] if opis.get('uwaga') and _po_polsku() else []      # uwaga zapisana w reliefie jest po polsku
    uwagi.append(tlumacz('Wzór jest siatką trójkątów nałożoną na bryłę. Przed drukiem obejrzyj podgląd warstw w slicerze: drobny wzór może zniknąć '
                         'przy zbyt grubej warstwie albo szerokiej dyszy.',
                         'The pattern is a triangle mesh laid on the solid. Check the layer preview in the slicer before printing: a fine pattern '
                         'can vanish with a thick layer or a wide nozzle.'))
    return wspolna.Dokument(
        tytul=obj.Label, podtytul=tlumacz('Wzory Powierzchni {0}', 'Wzory Powierzchni {0}').format(opis.get('wersja_surface') or WERSJA),
        czesci=wspolna.czesci_z_obiektow([obj], tylko_widoczne=False), parametry=_ustawienia(obj, opis), druk=_druk(obj),
        tabele=[(tlumacz('Wzory na ścianach', 'Patterns on faces'), naglowki, [_wiersz(w) for w in opis.get('sciany') or ()])], uwagi=uwagi)
