from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def _toisen_siirto(self, ekan_siirto):
        return input("Toisen pelaajan siirto: ")

    def _toisen_siirto_webissa(self, ekan_siirto, annettu_siirto=None):
        return annettu_siirto
