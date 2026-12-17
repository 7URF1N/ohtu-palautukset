from tuomari import Tuomari


class KiviPaperiSakset:
    def pelaa(self):
        tuomari = Tuomari()

        while True:
            ekan_siirto = self._ensimmaisen_siirto()

            if not self._onko_ok_siirto(ekan_siirto):
                break

            tokan_siirto = self._toisen_siirto(ekan_siirto)

            if not self._onko_ok_siirto(tokan_siirto):
                break

            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

        print("Kiitos!")
        print(tuomari)

    def pelaa_kierros(self, ekan_siirto, tuomari, tokan_siirto=None):
        """Pelaa yhden kierroksen web-käyttöliittymälle.

        Kierroksen kirjaaminen tehdään samalla Tuomari-luokalla kuin
        komentorivipelissä. Aliluokat vastaavat edelleen vastustajan siirrosta.
        """
        if not self._onko_ok_siirto(ekan_siirto):
            raise ValueError("Ensimmäisen pelaajan siirron pitää olla k, p tai s")

        tokan_siirto = self._toisen_siirto_webissa(ekan_siirto, tokan_siirto)
        if not self._onko_ok_siirto(tokan_siirto):
            raise ValueError("Toisen pelaajan siirron pitää olla k, p tai s")

        tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return ekan_siirto, tokan_siirto

    def _toisen_siirto_webissa(self, ekan_siirto, annettu_siirto=None):
        return self._toisen_siirto(ekan_siirto)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_siirto(self, ekan_siirto):
        raise NotImplementedError(
            "Aliluokan täytyy toteuttaa _toisen_siirto"
        )

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
