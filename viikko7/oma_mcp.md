# Viikko 7 – Tehtävä 7
# 1. Osasiko agentti käyttää oman palvelimesi työkaluja oikein?

Kyllä. Agentti käytti kaikkia kolmea MCP-työkalua oikein ja palautti NHL-pelaajien tilastoja. Varmistin toiminnan MCP Inspectorilla ja tarkistin työkalukutsut myös mcp.log-tiedostosta.

# 2. Miten docstringit vaikuttivat agentin toimintaan?

Tarkensin query_players-työkalun docstringiä lisäämällä ohjeita kyselykielen käytöstä. Agentti osasi valita oikean työkalun sekä ennen muutosta että sen jälkeen. Uusi kuvaus teki työkalun käyttötarkoituksesta selkeämmän, mutta en huomannut muutosta agentin toiminnassa.

# 3. Mitä riskejä liittyisi palvelimeen, joka voisi myös muuttaa dataa, tai joka hakisi dataa epäluotettavista lähteistä?

Dataa muuttava palvelin voisi vahingossa poistaa tai muuttaa tärkeitä tietoja, jos agentti tekee virheen. Epäluotettavista lähteistä voisi tulla virheellistä tai haitallista sisältöä, joka yrittää ohjata agentin toimintaa. Siksi käyttöoikeuksia pitäisi rajoittaa ja tärkeät muutokset hyväksyttää käyttäjällä.
