#!/usr/bin/env python3
"""
Aggiorna dati.json con rosa, risultati, dettagli partite, calendario,
classifica e marcatori di FC San Miguel, letti da bergamotornei.com.

Uso:  python3 aggiorna_dati.py
Serve solo Python 3 (nessuna libreria da installare).
Le partite gia' giocate vengono lette una volta sola e poi riprese da dati.json.
"""
import datetime
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

# ---- impostazioni della squadra su Bergamo Tornei --------------------------
BASE = "https://www.bergamotornei.com"
TEAM_URL = BASE + "/it/team/7019/fc-san-miguel-2025/?desk=1"
TEAM_NAME = "FC San Miguel 2025"
TID = 154            # torneo: Campionato nazionale ASI calcio a 7
ROUND = 1222         # girone: SERIE C gir B
GIRONE = "Serie C girone B"
# ----------------------------------------------------------------------------

DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DIR, "dati.json")
IMG_DIR = os.path.join(DIR, "img", "squadre")
UA = "Mozilla/5.0 (compatible; app-squadra-aggiornamento/1.0)"
MESI = {m: i + 1 for i, m in enumerate(
    "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split())}
STAFF = {"Allenatore", "Dirigente", "Vice allenatore", "Preparatore", "Massaggiatore", "Accompagnatore"}


def get(url, data=None, referer=None):
    headers = {"User-Agent": UA}
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["X-Requested-With"] = "XMLHttpRequest"
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def txt(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def plain(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z0-9]+", "-", "".join(c for c in s if not unicodedata.combining(c)).lower()).strip("-")


def nome_proprio(cognome_nome, slug):
    """'Castelli Marco Armando' + slug 'marco-armando-castelli' -> 'Marco Armando Castelli'."""
    parti = cognome_nome.split()
    for k in range(1, len(parti)):
        prova = parti[k:] + parti[:k]
        if plain(" ".join(prova)) == slug:
            return " ".join(prova)
    return " ".join(parti[1:] + parti[:1]) if len(parti) > 1 else cognome_nome


def badge_locale(url):
    """Scarica lo stemma (una sola volta) e restituisce il percorso locale."""
    if not url:
        return ""
    url = url.replace("/badge/s/", "/badge/q/")
    nome = os.path.basename(urllib.parse.urlparse(url).path)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+\.(png|jpg|jpeg|gif|webp)", nome):
        return ""
    dest = os.path.join(IMG_DIR, nome)
    if not os.path.exists(dest):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                dati = r.read()
            if len(dati) < 200:
                return ""
            os.makedirs(IMG_DIR, exist_ok=True)
            with open(dest, "wb") as f:
                f.write(dati)
            time.sleep(0.3)
        except Exception as e:
            print("  stemma non scaricato:", url, e)
            return ""
    return "img/squadre/" + nome


def data_iso(testo):
    """"lun 02 novembre '26 - 20:30" -> ('2026-11-02', '20:30')."""
    m = re.search(r"(\d{1,2})\s+([a-zà]+)\s+'(\d{2})(?:\s*-\s*(\d{1,2}:\d{2}))?", testo.lower())
    if not m or m.group(2) not in MESI:
        return "", ""
    d = datetime.date(2000 + int(m.group(3)), MESI[m.group(2)], int(m.group(1)))
    return d.isoformat(), m.group(4) or ""


# ---------------------------------------------------------------- pagina squadra
def leggi_squadra():
    pagina = get(TEAM_URL)
    rosa, staff = [], []
    for m in re.finditer(r'<a href="(https?://[^"]*/player/(\d+)/([^/"]+)/)">\s*<div class="player-container">(.*?)</a>', pagina, re.S):
        url, pid, slug, blocco = m.groups()
        nome = txt(re.search(r'class="player-name">(.*?)</span>', blocco, re.S).group(1))
        ruolo_m = re.search(r'class="player-role">(.*?)</span>', blocco, re.S)
        ruolo = txt(ruolo_m.group(1)) if ruolo_m else ""
        num_m = re.search(r'class="player-number">(.*?)</div>', blocco, re.S)
        num = txt(num_m.group(1)) if num_m else ""
        persona = {"id": int(pid), "nome": nome_proprio(nome, slug), "nomeSito": nome, "ruolo": ruolo, "url": url}
        if ruolo in STAFF:
            staff.append(persona)
        else:
            persona["numero"] = int(num) if num.isdigit() else None
            rosa.append(persona)

    partite = []
    for m in re.finditer(r'<a href="(https?://[^"]*/match/(\d+)/[^"]*)"><div class="row match"(.*?)</div></a>', pagina, re.S):
        url, mid, b = m.groups()
        def g(rx):
            r = re.search(rx, b, re.S)
            return txt(r.group(1)) if r else ""
        badges = re.findall(r'class="badge_[ab]" src="([^"]+)"', b)
        giornata = g(r'(\d+)\s*°\s*GIORNATA')
        partite.append({
            "id": int(mid), "url": url,
            "giornata": int(giornata) if giornata.isdigit() else None,
            "campo": g(r'<span class="field">(.*?)</span>'),
            "casa": {"nome": g(r'<div class="name wl-font-header">(.*?)</div>'), "badgeUrl": badges[0] if badges else ""},
            "ospite": {"nome": g(r'<span class="name wl-font-header">(.*?)</span>'), "badgeUrl": badges[1] if len(badges) > 1 else ""},
            "punteggio": g(r'<div class="score[^"]*">(.*?)</div>'),
            "dataBreve": g(r'<div class="date[^"]*">(.*?)</div>'),
        })
    stemma = re.search(r'src="([^"]*/badge/[sq]/[^"]+)"', pagina)
    return rosa, staff, partite, stemma.group(1) if stemma else ""


# ---------------------------------------------------------------- pagina partita
def lista_marcatori(blocco):
    out = []
    for m in re.finditer(r'<a [^>]*?(?:/player/\d+/([^/"]+)/)?"?>(.*?)</a>\s*(?:\((\d+)\))?', blocco or "", re.S):
        nome = txt(m.group(2))
        out.append({"nome": nome_proprio(nome, m.group(1)) if m.group(1) else nome, "gol": int(m.group(3) or 1)})
    return out


def formazione(blocco):
    """Giocatori della formazione con i loro eventi (gol, ammonizioni...).
    La pagina ripete la formazione due volte (versione desktop e mobile): si tiene la prima."""
    out, visti = [], set()
    for m in re.finditer(r'<div class="player-name"><a href="[^"]*/player/(\d+)/([^/"]+)/">(.*?)</a></div>\s*<div class="player-stat">(.*?)</div>', blocco or "", re.S):
        pid, slug, nome, stat = m.groups()
        if pid in visti:
            continue
        visti.add(pid)
        eventi = {}
        for e in re.finditer(r'<img[^>]*title="([^"]+)"[^>]*>\s*(?:x(\d+))?', stat):
            eventi[e.group(1)] = eventi.get(e.group(1), 0) + int(e.group(2) or 1)
        out.append({"id": int(pid), "nome": nome_proprio(txt(nome), slug), "eventi": eventi})
    return out


def leggi_partita(p):
    pagina = get(p["url"])
    info = re.findall(r'<div class="info wl-theme-color[^"]*">(.*?)</div>', pagina, re.S)
    data, ora = data_iso(txt(info[0])) if info else ("", "")
    campo = txt(info[1]) if len(info) > 1 else p["campo"]
    score = re.search(r'<div class="score wl-theme-color-2[^"]*">(.*?)</div>', pagina, re.S)
    sa = re.search(r'<div class="scorer_a">(.*?)</div>', pagina, re.S)
    sb = re.search(r'<div class="scorer_b">(.*?)</div>', pagina, re.S)
    lineup = pagina[pagina.find('id="team-lineup"'):] if 'id="team-lineup"' in pagina else ""
    return {
        "data": data, "ora": ora, "campoCompleto": campo,
        "punteggioPagina": txt(score.group(1)) if score else "",
        "marcatoriCasa": lista_marcatori(sa.group(1) if sa else ""),
        "marcatoriOspite": lista_marcatori(sb.group(1) if sb else ""),
        "formazione": formazione(lineup),   # entrambe le squadre: si filtra poi con la rosa
    }


# ---------------------------------------------------------------- tabelle del girone
def righe_tabella(h):
    sx = h.split('class="right-table"')[0]
    dx = h.split('class="right-table"')[1] if 'class="right-table"' in h else ""
    nomi = re.findall(r'<div class="col-pos tables-pos"\s*><small>(\d+)</small></div>\s*<div class=\'col-name tables-main\'><img[^>]*src="([^"]*)"[^>]*>\s*<div class="participant-name"[^>]*>(.*?)</div>', sx, re.S)
    valori = [re.findall(r'<small>(-?\d+)</small>', r) for r in re.split(r'<div class="tables-body tables-row', dx)[1:]]
    return nomi, valori


def leggi_classifica():
    h = json.loads(get(BASE + "/system/include/ajax/public/league.php", {"op": 20, "tid": TID, "round": ROUND},
                       referer=BASE + "/it/t-teamtable/%d/x/" % TID))["html"]
    nomi, valori = righe_tabella(h)
    out = []
    for (pos, badge, nome), v in zip(nomi, valori):
        v = [int(x) for x in v] + [0] * 9
        nome = txt(nome)
        out.append({"pos": int(pos), "squadra": nome, "badge": badge_locale(badge), "noi": nome == TEAM_NAME,
                    "pt": v[0], "g": v[1], "v": v[2], "n": v[3], "p": v[4], "f": v[5], "s": v[6], "dr": v[7], "fp": v[8]})
    return out


def leggi_marcatori_girone():
    h = json.loads(get(BASE + "/system/include/ajax/public/league.php", {"op": 19, "tid": TID, "round": ROUND, "type": "score"},
                       referer=BASE + "/it/t-player-stats/%d/x/" % TID))["html"]
    nomi, valori = righe_tabella(h)
    out = []
    for (pos, _img, blocco), v in zip(nomi, valori):
        sq = re.search(r"<small>(.*?)</small>", blocco, re.S)
        out.append({"pos": int(pos), "nome": txt(re.sub(r"<small>.*?</small>", "", blocco, flags=re.S)),
                    "squadra": txt(sq.group(1)) if sq else "", "gol": int(v[0]) if v else 0})
    return out


# ---------------------------------------------------------------- main
def main():
    vecchi = {}
    if os.path.exists(OUT):
        try:
            with open(OUT, encoding="utf-8") as f:
                vecchi = {p["id"]: p for p in json.load(f).get("partite", []) if p.get("stato") == "giocata"}
        except Exception:
            vecchi = {}

    print("Leggo la pagina della squadra...")
    rosa, staff, partite, nostro_stemma = leggi_squadra()
    if not rosa or not partite:
        sys.exit("Pagina della squadra non letta correttamente: dati.json non modificato.")
    ids_rosa = {p["id"] for p in rosa}

    elenco = []
    for p in partite:
        giocata = bool(re.fullmatch(r"\d+\s*-\s*\d+", p["punteggio"]))
        if giocata and p["id"] in vecchi and vecchi[p["id"]].get("punteggio") == p["punteggio"]:
            elenco.append(vecchi[p["id"]])
            continue
        print("  partita", p["giornata"], p["casa"]["nome"], "-", p["ospite"]["nome"])
        try:
            d = leggi_partita(p)
        except Exception as e:
            print("    non letta:", e)
            d = {"data": "", "ora": "", "campoCompleto": p["campo"], "marcatoriCasa": [], "marcatoriOspite": [],
                 "formazione": []}
        time.sleep(0.4)
        in_casa = p["casa"]["nome"] == TEAM_NAME
        voce = {
            "id": p["id"], "url": p["url"], "giornata": p["giornata"],
            "data": d["data"], "ora": d["ora"] or ("" if giocata else p["punteggio"]),
            "dataBreve": p["dataBreve"], "campo": p["campo"],
            "casa": {"nome": p["casa"]["nome"], "badge": badge_locale(p["casa"]["badgeUrl"])},
            "ospite": {"nome": p["ospite"]["nome"], "badge": badge_locale(p["ospite"]["badgeUrl"])},
            "inCasa": in_casa, "stato": "giocata" if giocata else "da giocare",
            "punteggio": p["punteggio"] if giocata else "",
        }
        if giocata:
            a, b = [int(x) for x in re.findall(r"\d+", p["punteggio"])]
            noi, loro = (a, b) if in_casa else (b, a)
            voce.update({"golNoi": noi, "golLoro": loro, "esito": "V" if noi > loro else "N" if noi == loro else "P"})
            nostra = d["formazione"]
            voce["marcatoriNoi"] = d["marcatoriCasa"] if in_casa else d["marcatoriOspite"]
            voce["marcatoriLoro"] = d["marcatoriOspite"] if in_casa else d["marcatoriCasa"]
            voce["formazione"] = [g for g in nostra if g["id"] in ids_rosa]
            # i gol segnati dalla formazione sono piu' completi dell'elenco in testa alla pagina
            dalla_form = sorted(({"nome": g["nome"], "gol": g["eventi"].get("Goal", 0)}
                                 for g in voce["formazione"] if g["eventi"].get("Goal")), key=lambda x: -x["gol"])
            if sum(x["gol"] for x in dalla_form) >= sum(x["gol"] for x in voce["marcatoriNoi"]):
                voce["marcatoriNoi"] = dalla_form
        elenco.append(voce)

    # turni di riposo: giornate mancanti nella sequenza
    giornate = sorted(p["giornata"] for p in elenco if p.get("giornata"))
    for n in range(1, (giornate[-1] if giornate else 0) + 1):
        if n not in giornate:
            elenco.append({"id": -n, "giornata": n, "stato": "riposo"})
    elenco.sort(key=lambda p: (p.get("giornata") or 0))

    # statistiche dei giocatori dalle formazioni
    stat = {p["id"]: {"presenze": 0, "gol": 0, "eventi": {}} for p in rosa}
    for p in elenco:
        for g in p.get("formazione", []):
            s = stat.setdefault(g["id"], {"presenze": 0, "gol": 0, "eventi": {}})
            s["presenze"] += 1
            for k, v in g["eventi"].items():
                s["eventi"][k] = s["eventi"].get(k, 0) + v
                if k.lower() == "goal":
                    s["gol"] += v
    for p in rosa:
        p.update(stat.get(p["id"], {}))

    print("Leggo classifica e marcatori del girone...")
    classifica = leggi_classifica()
    girone = leggi_marcatori_girone()
    for p in rosa:
        parti = p["nomeSito"].split()
        breve = "%s %s." % (" ".join(parti[:-1]) if len(parti) > 2 else parti[0], parti[-1][0]) if len(parti) > 1 else p["nomeSito"]
        breve2 = "%s %s." % (parti[0], parti[1][0]) if len(parti) > 1 else breve
        for r in girone:
            if r["squadra"] == TEAM_NAME and r["nome"] in (breve, breve2):
                p["posMarcatoriGirone"] = r["pos"]
                p["golUfficiali"] = r["gol"]

    dati = {
        "aggiornato": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M"),
        "fonte": TEAM_URL.replace("?desk=1", ""),
        "squadra": {"nome": TEAM_NAME, "badge": badge_locale(nostro_stemma), "girone": GIRONE},
        "classifica": classifica,
        "rosa": rosa,
        "staff": staff,
        "partite": elenco,
    }
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False, indent=1)
    os.replace(tmp, OUT)
    giocate = [p for p in elenco if p["stato"] == "giocata"]
    print("Fatto: %d partite giocate, %d da giocare, %d giocatori. Salvato in %s" % (
        len(giocate), sum(p["stato"] == "da giocare" for p in elenco), len(rosa), OUT))


if __name__ == "__main__":
    main()
