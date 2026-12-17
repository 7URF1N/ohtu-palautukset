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


if __name__ == "__main__":
    unittest.main()
