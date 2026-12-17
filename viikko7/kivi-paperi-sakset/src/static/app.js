const lomake = document.querySelector("#uusi-peli-lomake");
const pelialue = document.querySelector("#pelialue");
const ekaValinta = document.querySelector("#ekan-siirron-valinta");
const tokaAlue = document.querySelector("#tokan-siirron-alue");
const tokaValinta = document.querySelector("#tokan-siirron-valinta");
const kierrosPainike = document.querySelector("#pelaa-kierros");
let pelimuoto = null;
let valittuEka = null;
let valittuToka = null;

function naytaVirhe(teksti = "") {
  document.querySelector("#virhe").textContent = teksti;
}

function paivitaTilanne(tilanne) {
  document.querySelector("#eka-siirto").textContent = tilanne.eka_siirto || "–";
  document.querySelector("#toka-siirto").textContent = tilanne.toka_siirto || "–";
  document.querySelector("#kierroksen-tulos").textContent = tilanne.tulos || "Valitse siirto aloittaaksesi.";
  document.querySelector("#ekan-pisteet").textContent = tilanne.ekan_pisteet;
  document.querySelector("#tokan-pisteet").textContent = tilanne.tokan_pisteet;
  document.querySelector("#tasapelit").textContent = tilanne.tasapelit;
}

async function pyynto(osoite, tiedot) {
  const vastaus = await fetch(osoite, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(tiedot),
  });
  const data = await vastaus.json();
  if (!vastaus.ok) throw new Error(data.virhe || "Pyyntö epäonnistui.");
  return data;
}

lomake.addEventListener("submit", async (tapahtuma) => {
  tapahtuma.preventDefault();
  pelimuoto = document.querySelector("#pelimuoto").value;
  naytaVirhe();
  try {
    const tilanne = await pyynto("/api/uusi-peli", { pelimuoto });
    pelialue.hidden = false;
    tokaAlue.hidden = pelimuoto !== "pelaajat";
    document.querySelector("#pelaaja-otsikko").textContent = pelimuoto === "pelaajat"
      ? "Ensimmäinen pelaaja"
      : "Sinun siirtosi";
    valittuEka = null;
    valittuToka = null;
    kierrosPainike.disabled = true;
    paivitaTilanne(tilanne);
  } catch (virhe) {
    naytaVirhe(virhe.message);
  }
});

ekaValinta.addEventListener("click", async (tapahtuma) => {
  const siirto = tapahtuma.target.dataset.siirto;
  if (!siirto || !pelimuoto) return;
  naytaVirhe();
  if (pelimuoto === "pelaajat") {
    valittuEka = siirto;
    document.querySelector("#pelaaja-otsikko").textContent = "Valitse toisen pelaajan siirto";
    return;
  }

  try {
    paivitaTilanne(await pyynto("/api/kierros", { eka_siirto: siirto }));
  } catch (virhe) {
    naytaVirhe(virhe.message);
  }
});

tokaValinta.addEventListener("click", (tapahtuma) => {
  const siirto = tapahtuma.target.dataset.siirto;
  if (!siirto) return;
  valittuToka = siirto;
  kierrosPainike.disabled = valittuEka === null;
});

kierrosPainike.addEventListener("click", async () => {
  if (!valittuEka || !valittuToka) return;
  naytaVirhe();
  try {
    paivitaTilanne(await pyynto("/api/kierros", {
      eka_siirto: valittuEka,
      toka_siirto: valittuToka,
    }));
    valittuEka = null;
    valittuToka = null;
    kierrosPainike.disabled = true;
    document.querySelector("#pelaaja-otsikko").textContent = "Ensimmäinen pelaaja";
  } catch (virhe) {
    naytaVirhe(virhe.message);
  }
});
