# App FC San Miguel (PWA)

## Da dove arrivano i dati
- **Risultati, dettagli delle partite (marcatori, formazione, cartellini), calendario, classifica,
  marcatori, rosa e staff**: dal file `dati.json`, creato da `aggiorna_dati.py` leggendo
  la pagina della squadra su bergamotornei.com.
- **Comunicazioni ufficiali, prodotti, prezzi, social, sponsor, campi, numero WhatsApp e colori**: in `config.js`.
  Le comunicazioni hanno una sezione loro (campanella in alto) e le 2 più recenti vanno in home;
  `importante: true` le mette in evidenza e in cima.
- **Campi e Google Maps**: `config.js` → `campi` collega il nome del campo di Bergamo Tornei al testo
  cercato su Google Maps. Se un indirizzo è sbagliato, correggi il testo a destra.

## Aggiornare i risultati
A mano, dal Terminale dentro la cartella `app-squadra`:

    python3 aggiorna_dati.py

Lo script legge solo le partite nuove: quelle già giocate restano salvate in `dati.json`.
Scarica anche gli stemmi delle squadre avversarie in `img/squadre/`.

**In automatico**: se la cartella diventa un repository GitHub, il file
`.github/workflows/aggiorna-dati.yml` lancia lo script ogni giorno alle 8 e alle 23
e salva le novità. Se il sito è pubblicato da quel repository (Netlify o GitHub Pages),
l'app si aggiorna da sola.

Nuova stagione o nuovo girone: cambia `TEAM_URL`, `TID`, `ROUND` e `GIRONE`
in cima ad `aggiorna_dati.py`.

## Logo e icone
- `img/logo.png`: stemma ufficiale in alta qualità (595×595). Le icone in `icons/` sono fatte da qui.
- `img/partite/gN.jpg`: grafica "Full Time" della giornata N (da Instagram). Per una nuova partita salva
  l'immagine qui e aggiungi la riga in `config.js` → `fotoPartite`. Compare nel dettaglio partita e nella galleria.
- `img/social/`: anteprime dei post Instagram. La sezione "Dai social" in home legge `config.js` → `post`
  (data, foto o giornata, testo, link al post) e li mette in ordine di data da sola.
- `img/rosa/` e `img/rosa/full/`: foto dei giocatori (dai caroselli Instagram), collegate in `config.js` → `fotoRosa`.
  Toccando un giocatore nella Rosa si apre la foto grande.
- `img/sponsor/bianco/`: loghi degli sponsor in bianco su fondo trasparente, mostrati sulla fascia nera.
  In `img/sponsor/` restano le versioni a colori originali.
  `config.js` → `sponsor` (link e `scala` facoltativi). L'app bilancia da sola loghi larghi e quadrati.
- `img/shop/`: foto dei prodotti (dal catalogo PDF e dalla foto ufficiale della divisa).
  Se avete una versione più grande, sostituitela con lo stesso nome.
- `icons/`: icone dell'app, fatte dallo stemma.

Dopo ogni modifica a index.html, config.js o alle immagini, aumenta la versione in `sw.js`
(`squadra-v4` → `squadra-v5`) così i telefoni che hanno già installato l'app la aggiornano.

## Metterla online (gratis)
- Veloce: https://app.netlify.com/drop e trascina la cartella `app-squadra`
  (in questo modo però i risultati si aggiornano solo quando ricarichi la cartella).
- Con aggiornamento automatico: carica la cartella su GitHub e collega il repository a Netlify.

## Installarla sul telefono
- **Android (Chrome):** apri il link e tocca "Installa".
- **iPhone (Safari):** apri il link, tocca Condividi → "Aggiungi alla schermata Home".

## Shop
Niente pagamenti online: chi ordina compila il form e l'app prepara un messaggio WhatsApp
già scritto per il numero in `config.js` (`ordini.whatsapp`).

Prodotti e prezzi sono in `config.js` → `prodotti` (nome, prezzo, foto, descrizione, taglie;
`taglie: []` vuol dire taglia unica, `personalizza: true` aggiunge nome e numero sulla maglia).
I numeri di maglia ufficiali sono in `config.js` → `numeri` e valgono più di quelli di Bergamo Tornei.

Ogni volta che cambi file o immagini, alza la versione in `sw.js` (es. squadra-v5 → squadra-v6)
e, se aggiungi immagini da usare offline, mettile nella lista `FILE`.
