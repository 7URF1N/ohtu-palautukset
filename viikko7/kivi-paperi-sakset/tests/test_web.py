"""Web-rajapinnan pelin päättymissäännön testit."""

import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from web import app  # noqa: E402


class WebPelinPaattymistestit(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def aloita_peli(self):
        return self.client.post("/api/uusi-peli", json={"pelimuoto": "pelaajat"})

    def pelaa_kierros(self, eka, toka):
        return self.client.post(
            "/api/kierros", json={"eka_siirto": eka, "toka_siirto": toka}
        )

    def test_viides_voitto_paattaa_pelin_eika_uutta_kierrosta_voi_pelata(self):
        self.aloita_peli()

        for _ in range(2):
            vastaus = self.pelaa_kierros("k", "s")
            self.assertEqual(vastaus.status_code, 200)
            self.assertFalse(vastaus.json["peli_paattynyt"])

        tasapeli = self.pelaa_kierros("k", "k").json
        self.assertEqual(tasapeli["ekan_pisteet"], 2)
        self.assertEqual(tasapeli["tokan_pisteet"], 0)
        self.assertEqual(tasapeli["tasapelit"], 1)
        self.assertEqual(tasapeli["kierroshistoria"][0]["tulos"], "Tasapeli.")

        for _ in range(3):
            vastaus = self.pelaa_kierros("k", "s")

        self.assertTrue(vastaus.json["peli_paattynyt"])
        self.assertEqual(vastaus.json["voittaja"], "Ensimmäinen pelaaja")
        self.assertEqual(vastaus.json["ekan_pisteet"], 5)
        self.assertEqual(vastaus.json["tokan_pisteet"], 0)
        self.assertIn("Lopputulos: 5–0", vastaus.json["tulos"])

        estetty = self.pelaa_kierros("k", "s")
        self.assertEqual(estetty.status_code, 409)
        self.assertEqual(estetty.json["ekan_pisteet"], 5)
        self.assertEqual(estetty.json["tokan_pisteet"], 0)

        uusi = self.aloita_peli()
        self.assertFalse(uusi.json["peli_paattynyt"])
        self.assertIsNone(uusi.json["voittaja"])
        self.assertEqual(uusi.json["ekan_pisteet"], 0)
        self.assertEqual(uusi.json["tokan_pisteet"], 0)

    def test_toisen_pelaajan_viides_voitto_paattaa_pelin(self):
        self.aloita_peli()
        for _ in range(5):
            vastaus = self.pelaa_kierros("s", "k")

        self.assertTrue(vastaus.json["peli_paattynyt"])
        self.assertEqual(vastaus.json["voittaja"], "Toinen pelaaja")
        self.assertEqual(vastaus.json["ekan_pisteet"], 0)
        self.assertEqual(vastaus.json["tokan_pisteet"], 5)


class WebKierroshistoriaTestit(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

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
