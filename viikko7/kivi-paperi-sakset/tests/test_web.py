"""Web-rajapinnan pelin päättymissäännön testit."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import web  # noqa: E402


class OhjattuPeli:
    """Tuottaa kierrosten tulokset hallitusti kaikissa web-pelimuodoissa."""

    def __init__(self, tulokset):
        self.tulokset = iter(tulokset)

    def pelaa_kierros(self, eka, tuomari, toka=None):
        tulos = next(self.tulokset)
        if tulos == "A":
            eka, toka = "k", "s"
        elif tulos == "B":
            eka, toka = "s", "k"
        else:
            eka, toka = "k", "k"
        tuomari.kirjaa_siirto(eka, toka)
        return eka, toka


class WebPelinPaattymistestit(unittest.TestCase):
    def setUp(self):
        self.client = web.app.test_client()

    def aloita_peli(self, pelimuoto="pelaajat"):
        return self.client.post("/api/uusi-peli", json={"pelimuoto": pelimuoto})

    def pelaa_kierros(self, eka, toka):
        return self.client.post(
            "/api/kierros", json={"eka_siirto": eka, "toka_siirto": toka}
        )

    def test_pelin_paattymissaanto_pistetilanteissa(self):
        tilanteet = (
            # A = ensimmäisen pelaajan voitto, B = toisen voitto, T = tasapeli.
            ("3–0 tasapelin jälkeen", ("A", "T", "A", "A"), True),
            ("3–1", ("A", "B", "A", "A"), True),
            ("3–2", ("A", "B", "A", "B", "A"), False),
            ("4–3", ("A", "B", "A", "B", "A", "B", "A"), False),
            ("5–3", ("A", "B", "A", "B", "A", "B", "A", "A"), True),
        )

        for kuvaus, kierrokset, paattyy in tilanteet:
            for pelimuoto in ("pelaajat", "tekoaly", "parempi-tekoaly"):
                with self.subTest(tilanne=kuvaus, pelimuoto=pelimuoto):
                    with patch(
                        "web.luo_peli", return_value=OhjattuPeli(kierrokset)
                    ):
                        self.aloita_peli(pelimuoto)
                        ekan_pisteet = 0
                        tokan_pisteet = 0
                        tasapelit = 0

                        for tulos in kierrokset:
                            if tulos == "A":
                                ekan_pisteet += 1
                            elif tulos == "B":
                                tokan_pisteet += 1
                            else:
                                tasapelit += 1

                            vastaus = self.pelaa_kierros("k", "s")
                            self.assertEqual(vastaus.status_code, 200)
                            tila = vastaus.json
                            self.assertEqual(tila["ekan_pisteet"], ekan_pisteet)
                            self.assertEqual(tila["tokan_pisteet"], tokan_pisteet)
                            self.assertEqual(tila["tasapelit"], tasapelit)
                            odotettu_paattyminen = (
                                max(ekan_pisteet, tokan_pisteet) >= 3
                                and abs(ekan_pisteet - tokan_pisteet) >= 2
                            )
                            self.assertEqual(
                                tila["peli_paattynyt"], odotettu_paattyminen
                            )

                        self.assertEqual(tila["peli_paattynyt"], paattyy)
                        if paattyy:
                            if ekan_pisteet > tokan_pisteet:
                                voittaja = "Ensimmäinen pelaaja"
                            else:
                                voittaja = (
                                    "Toinen pelaaja"
                                    if pelimuoto == "pelaajat"
                                    else "Tietokone"
                                )
                            self.assertEqual(tila["voittaja"], voittaja)

    def test_toisen_pelaajan_3_0_voitto_estaa_uudet_kierrokset_ja_uusi_peli_nollaa(self):
        self.aloita_peli()
        for _ in range(3):
            vastaus = self.pelaa_kierros("s", "k")

        self.assertTrue(vastaus.json["peli_paattynyt"])
        self.assertEqual(vastaus.json["voittaja"], "Toinen pelaaja")
        self.assertEqual(vastaus.json["ekan_pisteet"], 0)
        self.assertEqual(vastaus.json["tokan_pisteet"], 3)

        estetty = self.pelaa_kierros("k", "s")
        self.assertEqual(estetty.status_code, 409)
        self.assertEqual(estetty.json["ekan_pisteet"], 0)
        self.assertEqual(estetty.json["tokan_pisteet"], 3)

        uusi = self.aloita_peli()
        self.assertFalse(uusi.json["peli_paattynyt"])
        self.assertIsNone(uusi.json["voittaja"])
        self.assertEqual(uusi.json["ekan_pisteet"], 0)
        self.assertEqual(uusi.json["tokan_pisteet"], 0)
        self.assertEqual(uusi.json["tasapelit"], 0)


class WebKierroshistoriaTestit(unittest.TestCase):
    def setUp(self):
        self.client = web.app.test_client()

    def aloita_peli(self, pelimuoto):
        return self.client.post("/api/uusi-peli", json={"pelimuoto": pelimuoto})

    def pelaa_kierros(self, eka, toka=None):
        tiedot = {"eka_siirto": eka}
        if toka is not None:
            tiedot["toka_siirto"] = toka
        return self.client.post("/api/kierros", json=tiedot)

    def test_historia_toimii_kaikissa_pelimuodoissa_ja_uusi_peli_tyhjentaa_sen(self):
        for pelimuoto in ("pelaajat", "tekoaly", "parempi-tekoaly"):
            with self.subTest(pelimuoto=pelimuoto):
                aloitus = self.aloita_peli(pelimuoto)
                self.assertEqual(aloitus.status_code, 200)
                self.assertEqual(aloitus.json["kierroshistoria"], [])

                vastaus = self.pelaa_kierros("k", "p" if pelimuoto == "pelaajat" else None)
                self.assertEqual(vastaus.status_code, 200)
                historia = vastaus.json["kierroshistoria"]
                self.assertEqual(len(historia), 1)
                self.assertEqual(historia[0]["eka_siirto"], "Kivi")
                self.assertIn(historia[0]["toka_siirto"], ("Kivi", "Paperi", "Sakset"))
                self.assertTrue(historia[0]["tulos"])

                uusi = self.aloita_peli(pelimuoto)
                self.assertEqual(uusi.json["kierroshistoria"], [])

    def test_historia_nayttaa_enintaan_viisi_viimeisinta_kierrosta_uusimmasta_aloittaen(self):
        self.aloita_peli("pelaajat")

        for kierros in range(7):
            siirrot = ("k", "s") if kierros % 2 == 0 else ("s", "k")
            vastaus = self.pelaa_kierros(*siirrot)

        historia = vastaus.json["kierroshistoria"]
        self.assertEqual(len(historia), 5)
        self.assertEqual(
            [(kierros["eka_siirto"], kierros["toka_siirto"]) for kierros in historia],
            [("Kivi", "Sakset"), ("Sakset", "Kivi"), ("Kivi", "Sakset"),
             ("Sakset", "Kivi"), ("Kivi", "Sakset")],
        )
        self.assertEqual(
            [kierros["tulos"] for kierros in historia],
            ["Ensimmäinen pelaaja voitti kierroksen.",
             "Toinen pelaaja voitti kierroksen.",
             "Ensimmäinen pelaaja voitti kierroksen.",
             "Toinen pelaaja voitti kierroksen.",
             "Ensimmäinen pelaaja voitti kierroksen."],
        )


if __name__ == "__main__":
    unittest.main()
