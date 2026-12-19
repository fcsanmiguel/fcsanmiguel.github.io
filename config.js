// ============================================================
//  CONFIGURAZIONE DELL'APP: modifica solo questo file.
//  Risultati, calendario, classifica, rosa e marcatori NON si
//  scrivono qui: arrivano da dati.json, creato da aggiorna_dati.py
//  leggendo bergamotornei.com.
//  Dopo ogni modifica, salva e pubblica: il sito si aggiorna da solo.
// ============================================================
window.CFG = {
  squadra: "FC San Miguel",
  logo: "img/logo.png",
  torneo: "Serie C girone B · Campionato nazionale ASI calcio a 7",
  stagione: "2026/2027",
  campo: "San Paolo d'Argon",          // campo delle partite in casa
  marchioRegistrato: false,          // metti true solo se il marchio è registrato: aggiunge ® nel footer

  // Colori dello stemma e della divisa
  colori: {
    nero: "#0b0b0b",
    oro: "#bc8a32",
    verde: "#0f3d2a",
    rosso: "#b3141b"
  },

  // Numeri di maglia ufficiali (dal post "La nostra squadra" su Instagram).
  // Hanno la precedenza sui numeri di Bergamo Tornei.
  numeri: {
    "Riccardo Giavarini": 1, "Simone Ferazzini": 3, "Francesco Bianchi": 4, "Marco Bognini": 5,
    "Nicolò Goisis": 6, "Alberto Marauta": 7, "Davide Coglio": 8, "Luca Colombini": 9,
    "Nicola Coglio": 10, "Marco Signorelli": 11, "Simone Sanga": 13, "Andrea Suardi": 14,
    "Simone Micheletti": 15, "Daniel Rivellini": 29, "Luca Bertoli": 98,
    "Alex Camozzi": 2, "Fabio Oberti": 21
  },

  // Foto dei giocatori (dai caroselli Instagram): nome → file in img/rosa/ e img/rosa/full/
  fotoRosa: {
    "Riccardo Giavarini": "giavarini", "Luca Bertoli": "bertoli", "Fabio Oberti": "oberti",
    "Nicolò Goisis": "goisis", "Marco Bognini": "bognini", "Simone Ferazzini": "ferazzini",
    "Andrea Suardi": "suardi", "Josip Ram": "ram",
    "Nicola Coglio": "nicola-coglio", "Davide Coglio": "davide-coglio", "Francesco Bianchi": "bianchi",
    "Simone Sanga": "sanga", "Simone Micheletti": "micheletti", "Alex Camozzi": "camozzi",
    "Alberto Marauta": "marauta",
    "Luca Colombini": "colombini", "Daniel Rivellini": "rivellini", "Marco Signorelli": "signorelli"
  },
  capitano: "Nicola Coglio",

  // Foto "Full Time" di ogni partita (da Instagram), per giornata
  fotoPartite: {
    1: "img/partite/g1.jpg", 2: "img/partite/g2.jpg", 3: "img/partite/g3.jpg", 4: "img/partite/g4.jpg",
    5: "img/partite/g5.jpg", 6: "img/partite/g6.jpg", 7: "img/partite/g7.jpg", 8: "img/partite/g8.jpg",
    10: "img/partite/g10.jpg", 11: "img/partite/g11.jpg"
  },
  // Post di Instagram mostrati in home ("Dai social"), messi in ordine di data in automatico.
  // giornata: N usa la foto Full Time e il risultato di quella giornata.
  // url = link al post (vuoto = apre il profilo Instagram).
  post: [
    { data: "2026-12-14", foto: "img/foto/cena.jpg", testo: "Cena di Natale della squadra", url: "https://www.instagram.com/p/Dg8Toy8FRCG/" },
    { data: "2026-12-04", giornata: 11, url: "https://www.instagram.com/p/DghVOh-t_J_/" },
    { data: "2026-11-24", giornata: 10, url: "https://www.instagram.com/p/DgH1kVooRY1/" },
    { data: "2026-11-14", giornata: 8, url: "https://www.instagram.com/p/DfuEJ1Zox8H/" },
    { data: "2026-11-11", foto: "img/social/staff.jpg", testo: "Il nostro staff", url: "https://www.instagram.com/p/DfmPLKIiFpS/" },
    { data: "2026-11-07", foto: "img/social/attaccanti.jpg", testo: "I nostri attaccanti", url: "https://www.instagram.com/p/DfcfM6xiGTa/" },
    { data: "2026-11-04", foto: "img/social/centrocampisti.jpg", testo: "I nostri centrocampisti", url: "https://www.instagram.com/p/DfU8V4xCIwn/" },
    { data: "2026-11-03", giornata: 7, url: "https://www.instagram.com/p/DfR0B0Zodko/" },
    { data: "2026-10-30", giornata: 6, url: "https://www.instagram.com/p/DfHd3EbI6sL/" },
    { data: "2026-10-26", foto: "img/social/difensori.jpg", testo: "I nostri difensori", url: "https://www.instagram.com/p/De9Pcz-CKW_/" },
    { data: "2026-10-24", foto: "img/social/portieri.jpg", testo: "I nostri portieri", url: "https://www.instagram.com/p/De4m_ALiCNU/" },
    { data: "2026-10-20", giornata: 5, url: "https://www.instagram.com/p/DetmBNzIp5l/" },
    { data: "2026-10-13", giornata: 4, url: "https://www.instagram.com/p/Deblo5nIjeB/" },
    { data: "2026-10-06", giornata: 3, url: "https://www.instagram.com/p/DeJkgHhIdq8/" },
    { data: "2026-10-02", giornata: 2, url: "https://www.instagram.com/p/DeAXJxXsDu5/" },
    { data: "2026-09-22", giornata: 1, url: "https://www.instagram.com/p/Ddlhy9eIHzA/" },
    { data: "2026-09-18", foto: "img/social/girone.jpg", testo: "Il nostro girone: Serie C girone B", url: "https://www.instagram.com/p/DdbN0SfIBnW/" },
    { data: "2026-09-13", foto: "img/social/rosa.jpg", testo: "La nostra squadra 2026/27", url: "https://www.instagram.com/p/DdOrTkGIP_B/" },
    { data: "2026-08-30", foto: "img/shop/maglia.jpg", testo: "La divisa ufficiale 2026/27", url: "https://www.instagram.com/p/DcrUf8HiDGa/" },
    { data: "2026-08-17", foto: "img/social/logo.jpg", testo: "Nasce l'FC San Miguel", url: "https://www.instagram.com/p/DcItt1KIo0a/" }
  ],

  // Campi: come cercarli su Google Maps (a sinistra il nome che usa Bergamo Tornei).
  // Se un indirizzo non è giusto, correggi solo il testo a destra.
  campi: {
    "San Paolo D'Argon": "Centro sportivo comunale, San Paolo d'Argon BG",
    "Curno Marigolda Centro sportivo": "Centro sportivo Marigolda, Curno BG",
    "Comonte Centro Sportivo": "Centro sportivo Comonte, Seriate BG",
    "Brembate Sopra Centro sportivo": "Centro sportivo comunale, Brembate di Sopra BG",
    "Comun Nuovo Centro Sportivo": "Centro sportivo comunale, Comun Nuovo BG",
    "Dalmine Sforzatica": "Centro sportivo Sforzatica, Dalmine BG",
    "Medolago Palazzetto": "Palazzetto dello sport, Medolago BG",
    "Mozzo Centro sportivo La Rabona": "Centro sportivo La Rabona, Mozzo BG"
  },

  // Sponsor (fascia nera in fondo alla home). Loghi BIANCHI su fondo trasparente in img/sponsor/bianco/.
  // Le versioni a colori originali restano in img/sponsor/ (per tornare ai colori basta cambiare il percorso).
  // url facoltativo (sito o Instagram). scala facoltativa per bilanciare a occhio (1 = normale).
  sponsor: [
    { nome: "La Faraona", logo: "img/sponsor/bianco/faraona.png", url: "" },
    { nome: "Tecnograff", logo: "img/sponsor/bianco/tecnograff.png", url: "" },
    { nome: "Grucar", logo: "img/sponsor/bianco/grucar.png", url: "" },
    { nome: "Pavem 2000", logo: "img/sponsor/bianco/pavem.png", url: "", scala: 0.85 },
    { nome: "Sport24", logo: "img/sponsor/bianco/sport24.png", url: "", scala: 1.35 },
    { nome: "Blade Informatica", logo: "img/sponsor/bianco/blade.png", url: "" }
  ],

  bergamoTornei: {
    squadra: "https://www.bergamotornei.com/it/team/7019/fc-san-miguel-2025/",
    classifica: "https://www.bergamotornei.com/it/t-teamtable/154/campionato-nazionale-asi-bergamo-tornei-calcio-a-7/",
    calendario: "https://www.bergamotornei.com/it/t-calendar/154/campionato-nazionale-asi-bergamo-tornei-calcio-a-7/",
    ios: "https://apps.apple.com/it/app/bergamo-tornei/id1590319324",
    android: "https://play.google.com/store/apps/details?id=com.enjore.bergamotornei"
  },

  // Social: lascia url vuoto ("") per nascondere un canale
  social: [
    { nome: "Instagram", handle: "@fcsanmiguel2025", url: "https://www.instagram.com/fcsanmiguel2025/" },
    { nome: "Canale WhatsApp", handle: "Avvisi e convocazioni", url: "" },
    { nome: "TikTok", handle: "", url: "" },
    { nome: "Facebook", handle: "", url: "" }
  ],

  // Dove arrivano le richieste d'ordine dello shop
  ordini: {
    whatsapp: "393401417896",          // chi gestisce gli ordini. Prefisso 39, senza + e spazi. Vuoto = gli ordini vanno su Instagram
    email: "",                         // facoltativa
    ritiro: ["Ritiro al campo dopo la partita", "Consegna a mano"]
  },

  // Comunicazioni ufficiali della squadra. In home compaiono le 2 più recenti
  // (prima quelle con importante: true). Date in formato AAAA-MM-GG.
  // tipo: una parola, es. "Ufficiale", "Partita", "Allenamento", "Evento", "Shop".
  // link facoltativo: { testo: "...", url: "..." }
  comunicazioni: [
    { data: "2026-12-15", tipo: "Ufficiale", titolo: "Benvenuti nell'app del San Miguel",
      testo: "Risultati, prossime partite, classifica e marcatori arrivano da Bergamo Tornei. Qui trovate le comunicazioni della società e lo shop." },
    { data: "2026-12-10", tipo: "Shop", titolo: "Shop aperto",
      testo: "Felpa, t-shirt, cappello e berretto si ordinano dalla sezione Shop.",
      link: { testo: "Vai allo shop", url: "#shop" } }
  ],

  // Prodotti dello shop (nessun pagamento online: si invia una richiesta)
  // taglie: lascia [] per taglia unica
  prodotti: [
    { id: "felpa", nome: "Felpa con zip e cappuccio", prezzo: 40, foto: "img/shop/felpa.jpg",
      descrizione: "Nera, stemma sul petto e scritta San Miguel Futbol Club sulla schiena.",
      taglie: ["S", "M", "L", "XL", "XXL"] },
    { id: "tshirt", nome: "T-shirt", prezzo: 15, foto: "img/shop/tshirt.jpg",
      descrizione: "Nera, San Miguel Futbol Club davanti e \"Niente di trascendentale\" dietro.",
      taglie: ["S", "M", "L", "XL", "XXL"] },
    { id: "cappello", nome: "Cappello con visiera", prezzo: 10, foto: "img/shop/cappello.jpg",
      descrizione: "Nero, con la scritta San Miguel Futbol Club ricamata.", taglie: [] },
    { id: "berretto", nome: "Berretto invernale", prezzo: 10, foto: "img/shop/berretto.jpg",
      descrizione: "Nero in maglia, con la toppa dello stemma sul risvolto.", taglie: [] },
    // Bundle: il prezzo barrato è la somma dei prodotti in "include", calcolata da sola
    { id: "bundle", nome: "Bundle San Miguel", prezzo: 70, foto: "img/shop/bundle.jpg",
      descrizione: "Tutto il kit insieme: felpa, t-shirt, cappello e berretto.",
      include: ["felpa", "tshirt", "cappello", "berretto"] }
  ]
};
