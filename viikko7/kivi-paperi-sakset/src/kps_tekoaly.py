from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly=None):
        self._tekoaly = tekoaly if tekoaly is not None else Tekoaly()

    def _toisen_siirto(self, ekan_siirto):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        self._tekoaly.aseta_siirto(ekan_siirto)
        return siirto

    def _toisen_siirto_webissa(self, ekan_siirto, annettu_siirto=None):
        siirto = self._tekoaly.anna_siirto()
        self._tekoaly.aseta_siirto(ekan_siirto)
        return siirto
