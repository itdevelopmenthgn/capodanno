# -*- coding: utf-8 -*-
"""Baut alle Seiten: python3 tools/build.py"""
import json,os,re,html,datetime as dt
from inhalt import DAYS,PLACES,JOKER,JUWELEN,lupa,P,U
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
R=json.load(open("tools/routen.json"))
V="5"
COL=dict(zip([d[0] for d in DAYS],["#e4572e","#8e44ad","#c0392b","#3e8e5a","#d6457f","#b9770e","#16a085","#2f7da8","#1f2a44","#d4a017","#7d3c98","#27ae60","#d35400","#148f77","#5b4a9c"]))
NAV=[("index.html","Start"),("zeitplan.html","Tagesplan"),("silvester.html","Silvester & Neujahr"),("orte.html","Orte"),("juwelen.html","💎 Juwelen"),("kirchen.html","⛪ Kirchen"),("karte.html","Karte"),("unterwegs.html","Unterwegs")]
def lab(d): return f"{d[2]} {int(d[0])}.{'12' if d[1]=='Dez' else '1'}."
def page(f,title,body,desc,leaf=False,extra=""):
    pre="../" if "/" in f else ""
    nav="".join(f'<a href="{pre}{u}"{" aria-current=\"page\"" if u==f or (u=="orte.html" and pre) else ""}>{html.escape(n)}</a>' for u,n in NAV)
    lc='<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">' if leaf else ""
    lj='<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>' if leaf else ""
    open(f,"w").write(f'''<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Fraunces:opsz,wght@9..144,700;9..144,800&family=Nunito:wght@400;600;700;800&display=swap">
  {lc}<link rel="stylesheet" href="{pre}style.css?v={V}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E🎆%3C/text%3E%3C/svg%3E">
</head>
<body>
  <header class="topbar"><div class="wrap">
    <a class="logo" href="{pre}index.html">🎆 Buon anno, <span>Annika!</span></a>
    <nav class="nav" aria-label="Hauptmenü">{nav}</nav>
  </div></header>
  <div class="awning" aria-hidden="true"></div>
  <main class="wrap">
{body}
  </main>
  <footer class="foot wrap"><span class="hand">Mit Liebe und zu viel Gelato geplant.</span>
  Rom · 23.12.2027–6.1.2028 · Stand der Recherche: Dezember 2026. Zeiten, Preise und Programme sind Richtwerte, bitte kurz vorher prüfen.</footer>
  {lj}{extra}
  <script src="{pre}site.js?v={V}"></script>
</body>
</html>
''')
def gmaps(k):
    m=[x for s in R[k] for x in s["marks"]]
    c=[f"{x['lat']},{x['lng']}" for i,x in enumerate(m) if i==0 or (x['lat'],x['lng'])!=(m[i-1]['lat'],m[i-1]['lng'])]
    w="%7C".join(c[1:-1])
    return f"https://www.google.com/maps/dir/?api=1&amp;origin={c[0]}&amp;destination={c[-1]}&amp;travelmode=walking"+(f"&amp;waypoints={w}" if w else "")
gm=lambda a,b:f"https://www.google.com/maps/search/?api=1&amp;query={a},{b}"

# ---------- Tagesplan
days=""
for k,mo,wd,e,t,ch,tl,rt in DAYS:
    chips="".join(f'<li class="chip {c}">{x}</li>' for x,c in zip(ch,["terra","sun","tiber","pino"]))
    li="".join(f'<li><span class="t">{a}</span>{b}</li>' for a,b in tl)
    km=sum(s["km"] for s in R[k])
    days+=f'''<details class="day{' hl' if k in('31','1') else ''}" id="tag-{k}"><summary><span class="stamp"><b>{k}</b>{mo} · {wd}</span><span class="day-title"><h3>{e} {html.escape(t)}</h3><ul class="chips">{chips}</ul></span></summary>
<div class="day-body"><ul class="timeline">{li}</ul>
<figure class="daymap-wrap"><div class="daymap" data-day="{k}" role="region" aria-label="Routenkarte"></div><figcaption class="hint">🚶 Fußweg ca. {str(round(km,1)).replace('.',',')} km · Zahlen = Reihenfolge. Bus- und Bahnfahrten sowie 💎-Extras sind nicht eingezeichnet.</figcaption></figure>
<div class="route"><p>{rt}</p></div>
<div class="more"><a class="btn small primary" href="{gmaps(k)}" target="_blank" rel="noopener">🗺️ Route in Google Maps</a></div></div></details>
'''
DC=f'<script>window.DAYCOL={json.dumps(COL)};</script>'
page("zeitplan.html","Tagesplan – Buon anno, Annika!",f'''<div class="hero"><p class="kicker">Piano piano</p><h1>Tagesplan</h1>
<p class="lead">15 Tage, pro Tag ein paar schöne Ziele und viel Luft. 💎 markiert freiwillige Extras. Alles ist auf die Wochentage und Feiertage abgestimmt, aber nichts ist Pflicht: Die Uhrzeiten sind Vorschläge. Tippe auf einen Tag, dann klappt er mit Karte auf.</p>
<p><button class="btn small" type="button" data-open-all="1" data-target="details.day">Alle aufklappen</button> <button class="btn small" type="button" data-open-all="0" data-target="details.day">Alle zuklappen</button> <a class="btn small primary" href="annika-rom.ics">📅 Kalender laden</a></p></div>
<section class="days">{days}</section>
<section><h2>🔁 Tage tauschen</h2><div class="card sun">{U("<strong>Fest sind nur</strong> der 25.12., 31.12., 1.1. und 6.1.","<strong>Ostia</strong> nicht auf Montag oder den 2.1. legen: Dann ist das Museum zu.","<strong>Petersdom-Kuppel</strong> lieber nicht am Mittwochvormittag.","<strong>Galleria Sciarra</strong> nur Montag bis Freitag.","<strong>Regen?</strong> Palazzo Massimo, Centrale Montemartini und die Kirchen sind trocken.")}</div></section>''',
"Tagesplan für Rom vom 23.12.2027 bis 6.1.2028",True,DC+f'<script src="routen.js?v={V}"></script><script src="tagkarte.js?v={V}"></script>')
open("routen.js","w").write("window.ROUTEN="+json.dumps({**R,**json.load(open("tools/parade.json"))},ensure_ascii=False,separators=(",",":"))+";\n")

# ---------- Silvester
page("silvester.html","Silvester & Neujahr – Buon anno, Annika!",f'''<div class="hero"><p class="kicker">Das hast du noch nie erlebt</p><h1>Silvester & Neujahr in Rom</h1>
<p class="lead">Erst Mitternacht mit Zehntausenden im Circo Massimo, am nächsten Nachmittag Blaskapellen und Cheerleader im Zentrum. Beides ist gratis.</p>
<p><a class="btn small primary" href="#konzert">🎆 Konzert</a> <a class="btn small" href="#parade">🥁 Parade</a> <a class="btn small" href="#tibersprung">🤿 Tibersprung</a> <a class="btn small" href="#befana">🧹 Befana</a></p></div>
<div class="infobox"><strong>⏳ Wichtig:</strong> Das Programm für 2027/28 ist noch nicht veröffentlicht. Alle Angaben hier stammen vom Jahreswechsel 2026/27. Das Konzertprogramm wurde damals erst Mitte Dezember bekannt. <strong>Prüfe ab Mitte Dezember 2027</strong> die Links unten.</div>
<section id="konzert"><h2>🎆 31.12.: Capodanno im Circo Massimo</h2>
{P("Wo früher Wagen um die Wette rasten, feiert Rom heute ins neue Jahr: mit großer Bühne, bekannten italienischen Künstlern und Countdown um Mitternacht. Zum Jahreswechsel 2026/27 standen <strong>Fiorella Mannoia, Mannarino, Noemi und Gigi D’Agostino</strong> auf dem Programm.")}
<div class="grid two"><div class="card terra"><h3>So war es 2026/27</h3>{U("🕘 Beginn <strong>21:00 Uhr</strong>","💶 Eintritt <strong>frei</strong>, ohne Ticket","🚧 <strong>Begrenzte Kapazität</strong>, Zählung und Metalldetektoren an den Eingängen","🍾 <strong>Kein Glas</strong>, keine Böller, kein Spray","Ⓜ️ Metro laut Presse bis ca. <strong>2:30 Uhr</strong>")}</div>
<div class="card pino"><h3>Dein Abend</h3>{U("<strong>Früh essen</strong> und noch mal auf die Toilette.","<strong>Gegen 19 Uhr da sein.</strong> Eingänge lagen zuletzt an der Via dei Cerchi und der Via del Circo Massimo.","<strong>Hinten auf der Wiese</strong> ist es entspannter als vor der Bühne, und du bist schneller draußen.","<strong>Treffpunkt ausmachen</strong>, falls ihr zu mehreren seid. Das Handynetz ist um Mitternacht oft überlastet.","<strong>Zwiebellook</strong>, feste Schuhe, Plastikflasche, Powerbank, kleine Tasche vorn.")}</div></div>
<h3>Und wie nach Hause?</h3>{P("Die Station <span class='stop'>Circo Massimo</span> kann wegen Andrang gesperrt sein. Dann läufst du ca. 15–20 Minuten bis <span class='stop'>Piramide</span> oder <span class='stop'>Colosseo</span>. Lass dir nach Mitternacht Zeit, die erste Welle ist die schlimmste. Taxis sind in dieser Nacht rar.")}
{lupa("Im Circo Massimo habe ich schon Wagenrennen gesehen. Glaub mir: Nach hinten raus war das Gedränge auch damals kleiner.")}
<h3>🇮🇹 Buon anno auf Römisch</h3>{U("<strong><a href='#cotechino'>Cotechino mit Linsen</a></strong>: Jede Linse steht für eine Münze.","<strong>Rote Unterwäsche</strong> bringt Glück, angeblich nur, wenn sie geschenkt wurde.","<strong>Zwölf Trauben</strong> essen viele zum Glockenschlag.")}
<div class="card sun" id="cotechino"><h3>🍽️ Dein Silvesteressen: Cotechino mit Linsen</h3>{P("<strong>Cotechino</strong> (sprich: kote-kino) ist eine dicke, würzige Kochwurst aus Schweinefleisch, ursprünglich aus der Gegend um Modena. Zu Silvester gehört sie in Italien einfach dazu: Die Linsen sehen aus wie kleine Münzen und sollen Geld und Glück bringen.")}{U("🛒 Im Supermarkt <strong>„Cotechino precotto“</strong> kaufen, der ist schon vorgekocht. Dazu eine Dose Linsen: <strong>„lenticchie“</strong>.","♨️ Den geschlossenen Beutel ca. <strong>20 Minuten</strong> in heißes Wasser legen, die genaue Zeit steht auf der Packung.","🧅 Zwiebel anbraten, Linsen und etwas Tomate dazu, warm werden lassen.","🔪 Beutel vorsichtig öffnen, Fett abgießen, Wurst in dicke Scheiben schneiden, auf die Linsen legen. Fertig!","👭 Ein Stück mit 500 g reicht für etwa vier Leute.","🕠 Am besten <strong>gegen 17:30 Uhr</strong> essen, dann bist du rechtzeitig beim Konzert.")}<p class="hint">Einkaufen am besten schon am 30.12.: An Silvester schließen viele Supermärkte früher, an Neujahr haben fast alle zu.</p></div>
<p class="more"><a class="btn small" href="zeitplan.html#tag-31">🗓 Zum 31.12. im Plan</a> <a class="btn small" href="{gm(41.88616,12.48531)}" target="_blank" rel="noopener">📍 Circo Massimo</a></p></section>
<section id="parade"><h2>🥁 1.1.: die Neujahrsparade</h2>
{P("Bei der <strong>Rome Parade</strong> ziehen Marching Bands, Cheerleader, Fahnenschwinger und Folkloregruppen durchs Zentrum, viele davon aus den USA. Zum 1.1.2027 war der Start um <strong>15:30 Uhr</strong> angekündigt, gratis und ohne Ticket.","<strong>Die Strecke 2027 laut Veranstalter:</strong> Viale Adamo Mickiewicz im Pincio-Park → Viale Gabriele D’Annunzio → <strong>Piazza del Popolo</strong> → Via del Babuino → Piazza di Spagna → Via dei Condotti → Via del Corso. Den Weg für 2028 bitte Ende Dezember 2027 prüfen.")}
<figure class="daymap-wrap" id="paradekarte"><div class="daymap" data-day="paradeplatz" data-solo data-focus data-arrows="45" role="region" aria-label="Karte der Piazza del Popolo mit Standpunkten"></div><figcaption class="hint">📍 Nahansicht: Zahlen = gute Standpunkte, 🚻 = WC. Die Pfeile zeigen die Laufrichtung 2027.</figcaption></figure>
<h3>📍 Wo stehen?</h3><div class="grid"><div class="card pino"><h3>🌲 Pincio-Terrasse</h3><p>Von oben auf die Piazza del Popolo schauen, luftig und mit Sonnenuntergang. Gut für Fotos, aber weiter weg.</p></div><div class="card sun"><h3>👍 Piazza del Popolo, Ecke Via del Babuino</h3><p>Der beste Platz: Alle Gruppen kommen vom Pincio herunter und biegen hier ab. Ab ca. 14:30 Uhr da sein.</p></div><div class="card terra"><h3>😬 Via del Babuino</h3><p>Ganz nah dran, aber eng. Nur wenn du Gedränge magst und früh da bist.</p></div></div>
<h3>🥁 Die ganze Route</h3><figure class="daymap-wrap"><div class="daymap" data-day="parade" data-solo data-arrows="130" role="region" aria-label="Karte der ganzen Paraderoute"></div><figcaption class="hint">Stand 1.1.2027. Gestrichelt = letztes Stück über die Via del Corso, der genaue Endpunkt war nicht angegeben.</figcaption></figure>
{lupa("Treffpunkt, falls ihr euch verliert: der Obelisk auf der Piazza del Popolo. Über 3.000 Jahre alt, 24 Meter hoch, läuft nicht weg.")}
<p class="more"><a class="btn small" href="zeitplan.html#tag-1">🗓 Zum 1.1. im Plan</a> <a class="btn small" href="{gm(41.9107,12.4763)}" target="_blank" rel="noopener">📍 Piazza del Popolo</a></p></section>
<section id="tibersprung"><h2>🤿 1.1.: der Sprung in den Tiber</h2>{P("Seit 1946 springt an Neujahr jemand von der <strong>Ponte Cavour</strong> in den eiskalten Fluss, aus rund 16 bis 18 Metern Höhe. Traditionell gleich nach dem Kanonenschuss um <strong>12 Uhr</strong>. Wer am Geländer stehen will, kommt gegen 11:30 Uhr. Nur zuschauen, bitte.")}</section>
<section id="befana"><h2>🧹 5. & 6.1.: Befana und Heilige Drei Könige</h2>{P("Am Abend des 5.1. ist auf der <a href='orte/navona.html#befana'>Piazza Navona</a> am meisten los. Am 6.1. zieht der Festzug <strong>„Viva la Befana“</strong> in historischen Kostümen über die Via della Conciliazione zum Petersplatz, in früheren Jahren ab 10 Uhr, rechtzeitig zum Angelus um 12 Uhr.")}</section>
<section><h2>🔗 Im Dezember 2027 prüfen</h2><div class="card"><ul class="plain"><li><a href="https://www.romeparade.com/" rel="noopener">Rome Parade (Veranstalter)</a></li><li><a href="https://www.turismoroma.it/de" rel="noopener">Turismo Roma: Konzert & Veranstaltungen</a></li><li><a href="https://www.atac.roma.it/" rel="noopener">ATAC: Metro und Busse an Silvester</a></li><li><a href="https://www.comune.roma.it/" rel="noopener">Stadt Rom</a></li></ul><p class="hint">Quellen 2026/27: <a href="https://www.romait.it/capodanno-2027-a-roma-grande-festa-al-circo-massimo-con-mannoia-mannarino-noemi-e-gigi-dagostino-ingresso-gratuito.html" rel="noopener">RomaIT</a>, <a href="https://www.lacapitale.it/articolo/capodanno-al-circo-massimo-scatta-il-piano-sicurezza-vietato-il-vetro-e-metal-detector-agli-ingressi" rel="noopener">La Capitale</a>, <a href="https://www.dimensionesuonoroma.it/news/eventi-lifestyle/rome-parade-capodanno-roma-piazza-del-popolo-piazza-di-spagna/" rel="noopener">Dimensione Suono Roma</a>.</p></div></section>''',"Silvesterkonzert im Circo Massimo und Neujahrsparade in Rom",True,f'<script src="routen.js?v={V}"></script><script src="tagkarte.js?v={V}"></script>')

# ---------- Orte
SECRET={"coppede","celio","appia","aventin"}
for k,(e,ki,t,le,farbe,wann,tg,secs,fact,an,links) in PLACES.items():
    body=f'''<div class="place-hero"><span class="big" aria-hidden="true">{e}</span><p class="kicker">{ki}</p><h1>{html.escape(t)}</h1><p class="lead">{le}</p><ul class="chips"><li class="chip terra">📅 {wann}</li></ul>
<p>{"".join(f'<a class="btn small" href="../zeitplan.html#tag-{d}">🗓 {lab(next(x for x in DAYS if x[0]==d))} im Plan</a> ' for d in tg)}<a class="btn small" href="../orte.html">🏛 Alle Orte</a></p></div>
<div class="place-grid"><div class="place-main">{"".join(f'<section id="{i}"><h2>{h}</h2>{c}</section>' for i,h,c in secs)}</div>
<aside class="place-side"><div class="card tiber"><h3>🚇 Anfahrt</h3><p>{an}</p></div><div class="card sun"><h3>🧭 Praktisch</h3><ul class="factbox">{"".join(f'<li><span class="k">{x.split(" ",1)[0]}</span><span>{x.split(" ",1)[1]}</span></li>' for x in fact)}</ul></div>
<div class="card"><h3>🔗 Mehr Infos</h3><ul class="plain">{"".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for u,n in links)}</ul></div></aside></div>'''
    page(f"orte/{k}.html",t+" – Buon anno, Annika!",body,re.sub("<[^>]+>","",le))
def tile(k):
    e,_,t,le,f,w=PLACES[k][:6]
    return f'<a class="tile {f}" href="orte/{k}.html"><span class="ico">{e}</span><h3>{html.escape(t)}</h3><p>{le}</p><span class="when">📅 {w}</span></a>'
page("orte.html","Orte – Buon anno, Annika!",f'''<div class="hero"><p class="kicker">Wohin zuerst?</p><h1>Die Orte</h1><p class="lead">Die großen Klassiker und viele Ecken, an denen die meisten vorbeilaufen.</p></div>
<section><h2>🤫 Unbekannt und wunderschön</h2><div class="tiles">{"".join(tile(k) for k in PLACES if k in SECRET)}</div></section>
<section><h2>🏛 Klassiker mit Extras</h2><div class="tiles">{"".join(tile(k) for k in PLACES if k not in SECRET)}</div></section>
<section id="joker"><h2>🃏 Joker für freie Stunden</h2><p>Kein Muss, nur falls ein Tag noch Platz hat.</p><div class="grid">{"".join(f'<div class="card"><h3>{e} {n}</h3><p>{d} <a href="{gm(a,b)}" target="_blank" rel="noopener">📍 Karte</a></p></div>' for e,n,d,a,b in JOKER)}</div></section>''',"Klassiker und Geheimtipps in Rom")

# ---------- Juwelen
def jw(j):
    i,e,n,u,d,t,p,a,b,f,l,ln=j
    day=next((x for x in DAYS if x[0]==d),None)
    plan=f'<a class="btn small primary" href="zeitplan.html#tag-{d}">🗓 {lab(day)} im Plan</a> ' if day else ""
    return f'''<div class="card {f if f!="rosa" else ""}" id="{i}"><h3>{e} {n}</h3><p class="kicker">{u}</p><p>{t}</p><p class="hint">🕘 {p}</p><p class="more">{plan}<a class="btn small" href="{gm(a,b)}" target="_blank" rel="noopener">📍 Karte</a> <a class="btn small" href="{l}" rel="noopener">🔗 {ln}</a></p></div>'''
page("juwelen.html","Juwelen – Buon anno, Annika!",f'''<div class="hero"><p class="kicker">Psst, nicht weitersagen</p><h1>💎 Verborgene Juwelen</h1><p class="lead">Elf Orte, an denen die meisten vorbeilaufen: unter der Erde, hinter Klostertüren oder in fremden Wohnungen. Neun davon stehen schon im Tagesplan, alle sind freiwillig.</p><p><a class="btn small primary" href="karte.html#juwel">🗺 Alle Juwelen auf der Karte</a></p></div>
<div class="infobox"><strong>☎️ Klein heißt auch: eigenwillig.</strong> Solche Orte ändern ihre Zeiten gern, besonders an den Feiertagen. Ein kurzer Anruf vorher erspart dir verschlossene Türen.</div>
<section><div class="grid two">{"".join(jw(j) for j in JUWELEN)}</div>{lupa("Wer nur die großen Sachen sieht, war in Rom. Wer an eine Klostertür klopft, war bei Rom zu Besuch.")}</section>
<section><h2>Noch mehr Stille</h2><p>Auch diese Seiten zeigen Ecken abseits der Massen: <a href="orte/celio.html">der Celio</a>, <a href="orte/coppede.html">Coppedè & Galleria Sciarra</a>, <a href="orte/appia.html">Via Appia Antica</a> und die <a href="orte.html#joker">Joker</a>.</p></section>''',"Selten besuchte Orte in Rom")

# ---------- Karte
URL={"Supplì Roma":"orte/trastevere.html#suppli","Trevi-Brunnen":"zeitplan.html#tag-6","Galleria Sciarra":"orte/coppede.html#sciarra","Sant’Ignazio":"orte/navona.html#sant-ignazio","Stadio di Domiziano":"orte/navona.html#stadio","Piazza Navona":"orte/navona.html","Largo Argentina":"orte/trastevere.html#largo-argentina","Campo de’ Fiori":"orte/navona.html#biscione","Passetto del Biscione":"orte/navona.html#biscione","San Luigi dei Francesi":"orte/navona.html#caravaggio","Sant’Agostino":"orte/navona.html#caravaggio","Pantheon":"zeitplan.html#tag-24","Santa Maria in Aracoeli":"orte/kolosseum.html#aracoeli","Petersplatz":"orte/petersdom.html#weihnachten","Via della Conciliazione":"silvester.html#befana","Engelsbrücke":"orte/petersdom.html#engelsburg","Domine Quo Vadis":"orte/appia.html#quo-vadis","Katakomben San Callisto":"orte/appia.html#katakomben","San Sebastiano":"orte/appia.html","Circo di Massenzio":"orte/appia.html#massenzio","Cecilia Metella":"orte/appia.html#metella","Capo di Bove":"orte/appia.html#weiter","Quartiere Coppedè":"orte/coppede.html","Santa Maria della Vittoria":"orte/coppede.html#vittoria","San Carlino":"orte/coppede.html#vittoria","Kapuzinergruft":"orte/coppede.html#kapuziner","Theater":"orte/ostia.html#stadt","Museo Ostiense":"orte/ostia.html#museo","Synagoge":"orte/ostia.html#synagoge","Centrale Montemartini":"orte/aventin.html#montemartini","Cestius-Pyramide":"orte/ostia.html#piramide","Mercato di Testaccio":"orte/aventin.html#testaccio","Schlüsselloch":"orte/aventin.html#schluesselloch","Orangengarten":"orte/aventin.html#schluesselloch","Bocca della Verità":"orte/aventin.html#bocca","Petersdom & Kuppel":"orte/petersdom.html#kuppel","Il Gianfornaio":"orte/petersdom.html#engelsburg","Engelsburg":"orte/petersdom.html#engelsburg","Galleria Spada":"orte/navona.html#spada","Schildkrötenbrunnen":"orte/trastevere.html#ghetto","Portico d’Ottavia":"orte/trastevere.html#ghetto","Tiberinsel":"orte/trastevere.html#tiberinsel","Circo Massimo":"silvester.html#konzert","Ponte Cavour":"silvester.html#tibersprung","Ara Pacis":"zeitplan.html#tag-1","Santa Maria del Popolo":"orte/borghese.html#popolo","Wasseruhr im Pincio":"orte/borghese.html#pincio","Pincio-Terrasse":"silvester.html#parade","Palazzo Massimo":"orte/massimo.html","Santa Maria Maggiore":"orte/massimo.html#maggiore","Santa Prassede":"orte/massimo.html#prassede","San Pietro in Vincoli":"orte/massimo.html#vincoli","Monti":"orte/massimo.html#monti","Villa Doria Pamphilj":"orte/gianicolo.html#pamphilj","Porta San Pancrazio":"orte/gianicolo.html#aussicht","Fontanone":"orte/gianicolo.html#aussicht","Gianicolo-Kanone":"orte/gianicolo.html#kanone","Santa Maria in Trastevere":"orte/trastevere.html#trastevere","Santa Cecilia":"orte/trastevere.html#trastevere","Kolosseum":"orte/kolosseum.html","Forum Romanum":"orte/kolosseum.html#forum","Kapitol-Terrasse":"orte/kolosseum.html#kapitol","San Clemente":"orte/kolosseum.html#san-clemente","Santi Quattro Coronati":"orte/celio.html#quattro","Santo Stefano Rotondo":"orte/celio.html#stefano","Villa Celimontana":"orte/celio.html#celimontana"}
pl=[];lst="";btn='<button class="btn small" type="button" data-day="all" aria-pressed="true">Alle (Stadt)</button>'
for d in DAYS:
    k=d[0];btn+=f'<button class="btn small" type="button" data-day="{k}" aria-pressed="false" style="--c:{COL[k]}"><i class="dot"></i>{lab(d)}</button>'
    it=""
    for m in [m for s in R[k] for m in s["marks"] if m["k"]=="p"]:
        u=URL[m["n"]];pl.append(dict(d=k,e=m["e"],n=m["n"],lat=m["lat"],lng=m["lng"],u=u))
        it+=f'<li><span class="e">{m["e"]}</span><span class="n"><a href="{u}">{html.escape(m["n"])}</a></span><a class="gm" href="{gm(m["lat"],m["lng"])}" rel="noopener">Google Maps ↗</a></li>'
    if k=='30': it+=f'<li><span class="e">🖼️</span><span class="n"><a href="orte/petersdom.html#museen">Vatikanische Museen (optional)</a></span><a class="gm" href="{gm(41.9065,12.4536)}" rel="noopener">Google Maps ↗</a></li>'
    lst+=f'<div class="card daylist" style="--c:{COL[k]}"><h3><i class="dot"></i>{lab(d)} · {html.escape(d[4])}</h3><ul>{it}</ul></div>'
pl.append(dict(d="30",e="🖼️",n="Vatikanische Museen (optional)",lat=41.9065,lng=12.4536,u="orte/petersdom.html#museen"))
for e,n,_,a,b in JOKER: pl.append(dict(d="joker",e=e,n=n+" (Joker)",lat=a,lng=b,u="orte.html#joker"))
for j in JUWELEN: pl.append(dict(d="juwel",e=j[1],n=j[2],lat=j[7],lng=j[8],u="juwelen.html#"+j[0]))
btn+='<button class="btn small" type="button" data-day="juwel" aria-pressed="false" style="--c:#c2185b"><i class="dot"></i>💎 Juwelen</button>'
btn+='<button class="btn small" type="button" data-day="joker" aria-pressed="false" style="--c:#777"><i class="dot"></i>🃏 Joker</button>'
page("karte.html","Karte – Buon anno, Annika!",f'''<div class="hero"><p class="kicker">Wo war das nochmal?</p><h1>Karte</h1><p class="lead">Alle Ziele, farbig nach Tagen. Tippe auf einen Tag, dann bleiben nur seine Orte übrig.</p></div>
<div class="map-tools" role="group" aria-label="Tag auswählen">{btn}</div><div id="map" class="map" role="region" aria-label="Karte"></div><p class="hint">Ostia Antica liegt außerhalb und erscheint bei „Di 28.12.“.</p>
<section><h2>Alle Orte nach Tagen</h2><div class="grid">{lst}</div></section>
<script id="places" type="application/json">{json.dumps(pl,ensure_ascii=False)}</script>''',"Karte aller Ziele",True,f'<script>window.DAYCOL={json.dumps({**COL,"joker":"#777777","juwel":"#c2185b"})};</script><script src="karte.js?v={V}"></script>')

# ---------- Unterwegs
page("unterwegs.html","Unterwegs – Buon anno, Annika!",f'''<div class="hero"><p class="kicker">Gut zu wissen</p><h1>Unterwegs</h1><p class="lead">Tickets, Feiertage, Wetter und was du vorher buchen solltest.</p></div>
<section><h2>🎫 Bus & Metro</h2><div class="grid two"><div class="card tiber"><h3>Tickets</h3>{U("Am einfachsten: mit Bankkarte oder Handy direkt am Metro-Drehkreuz und im Bus (<strong>Tap & Go</strong>).","Für viele Fahrten lohnt sich eine Zeitkarte, z. B. die Wochenkarte <strong>CIS</strong>. Sie gilt auch für die Bahn nach Ostia Antica.","Preise und Apps: <a href='https://www.atac.roma.it/' rel='noopener'>ATAC</a>.")}</div>
<div class="card terra"><h3>An den Feiertagen</h3>{U("<strong>24.12. abends & 25.12.:</strong> stark eingeschränkt.","<strong>31.12.:</strong> Metro zuletzt bis ca. 2:30 Uhr, viele Buslinien umgeleitet.","<strong>1.1. & 6.1.:</strong> Feiertagsfahrplan.")}</div></div></section>
<section><h2>⛔ Was wann zu ist</h2><div class="card"><table class="mtable"><tr><th>Tag</th><th>Achtung</th></tr><tr><td>Sa 25.12.</td><td>Fast alle Museen und viele Läden zu</td></tr><tr><td>Mo 27.12. & 3.1.</td><td>Viele Museen zu, auch Ostia und Engelsburg</td></tr><tr><td>Fr 31.12.</td><td>Vieles schließt früh, Konzert ab ca. 21 Uhr</td></tr><tr><td>Sa 1.1.</td><td>Kolosseum und viele Museen zu, Parade ca. 15:30 Uhr</td></tr><tr><td>So 2.1.</td><td>Staatliche und städtische Museen meist gratis, dafür voller. Museo Ostiense zu.</td></tr><tr><td>Do 6.1.</td><td>Feiertag</td></tr></table></div></section>
<section><h2>🧥 Wetter & Packen</h2><div class="grid two"><div class="card sun"><h3>So fühlt es sich an</h3><p>Um den Jahreswechsel hat Rom meist etwa <strong>12–13 °C</strong> am Tag und <strong>3–5 °C</strong> in der Nacht, mit Sonne und Regen im Wechsel. Sonnenuntergang gegen 16:45 Uhr.</p></div><div class="card pino"><h3>In die Tasche</h3>{U("Schichten, Schal und Mütze für die Silvesternacht","Feste Schuhe für Appia und Ostia","Tuch für Kirchen, Münzen fürs Licht","Trinkflasche: Die Brunnen (nasoni) sind gratis","Ausweis, wichtig für Gratis- und Ermäßigungstickets")}</div></div></section>
<section><h2>🍽️ Einmal probieren</h2>{U("<strong>Supplì</strong>: frittierte Reisbällchen mit Mozzarella-Fäden, am besten bei <a href='orte/trastevere.html#suppli'>Supplì Roma</a> in Trastevere","<strong>Cacio e pepe</strong>, <strong>Carbonara</strong> und <strong>Gricia</strong>","<strong>Carciofi alla giudia</strong> im Ghetto","<strong>Panettone</strong>, <strong>Pandoro</strong> und <strong>Torrone</strong>, nach Weihnachten oft reduziert")}</section>''',"Tickets, Feiertage und Wetter in Rom")

# ---------- Start
week="".join(f'<li><a href="zeitplan.html#tag-{d[0]}"><span class="d">{lab(d)}</span><span class="e">{d[3]}</span><span>{html.escape(d[4])}</span></a></li>' for d in DAYS)
TODO=[("mette","<strong>Herbst 2027:</strong> Gratis-Ticket für die Christmette im Petersdom anfragen"),("kolo","<strong>Anfang Dezember:</strong> Kolosseum für den 4.1. buchen (<a href='https://colosseo.it/' rel='noopener'>colosseo.it</a>)"),("kata","<strong>Anfang Dezember:</strong> Katakomben San Callisto für den 26.12. buchen (<a href='https://www.catacombesancallisto.it/it/prenota.php' rel='noopener'>zur Buchung</a>)"),("clem","<strong>Anfang Dezember:</strong> San Clemente, Ausgrabung für den 5.1."),("kuppel","<strong>Dezember:</strong> Kuppel des Petersdoms für den 30.12. prüfen"),("juwel","<strong>Dezember:</strong> 💎 Vicus Caprarius (23.12.) und Casa Praz (5.1.) reservieren"),("museen","<strong>Anfang Dezember, optional:</strong> Vatikanische Museen für den 30.12. nachmittags buchen (<a href='https://www.museivaticani.va/' rel='noopener'>museivaticani.va</a>)"),("prog","<strong>Ab Mitte Dezember:</strong> Programm für Konzert und Parade nachsehen"),("essen","<strong>Dezember:</strong> Restaurant für den 24. und 25.12. reservieren")]
page("index.html","Buon anno, Annika! – Rom 2027/28",f'''<div class="hero"><p class="kicker">Ciao Annika!</p><h1>Dein Silvester in Rom</h1>
<p class="lead">Dein letztes Jahr in Italien verdient ein großes Finale: Konzert im Circo Massimo, Neujahrsparade und dazwischen viele stille, schöne Ecken, die kaum jemand kennt. Vom 23. Dezember 2027 bis zum 6. Januar 2028, ganz ohne Stress.</p>
<div class="card sun"><p class="countdown" id="countdown">23.12.2027</p><p id="countdown-sub" class="muted"></p></div></div>
<section><div class="tiles"><a class="tile terra" href="silvester.html#konzert"><span class="ico">🎆</span><h3>Konzert im Circo Massimo</h3><p>Mitternacht mit ganz Rom, gratis und unter freiem Himmel.</p><span class="when">Fr 31.12. · ca. 21 Uhr</span></a><a class="tile sun" href="silvester.html#parade"><span class="ico">🥁</span><h3>Neujahrsparade</h3><p>Marching Bands und Cheerleader rund um die Piazza del Popolo.</p><span class="when">Sa 1.1. · ca. 15:30 Uhr</span></a><a class="tile pino" href="juwelen.html"><span class="ico">💎</span><h3>Verborgene Juwelen</h3><p>Eine Wasserstadt unter dem Trevi-Brunnen, ein Eulenhaus, Handabdrücke aus dem Jenseits.</p><span class="when">11 Geheimtipps</span></a><a class="tile tiber" href="kirchen.html"><span class="ico">⛪</span><h3>Alle Kirchen Roms</h3><p>Ein Fahrplan zum Abhaken, mal drei, mal zwölf Kirchen am Tag.</p><span class="when">Januar 2027 – Juni 2028</span></a></div></section>
<section><h2>Die 15 Tage auf einen Blick</h2><ul class="week">{week}</ul></section>
<section><h2>✨ Neu und besonders</h2><div class="grid"><div class="card tiber"><h3>🧗 Petersdom-Kuppel</h3><p>551 Stufen bis zum besten Blick über Rom. <a href="orte/petersdom.html#kuppel">So klappt es</a></p></div><div class="card terra"><h3>🏟️ Stadio di Domiziano</h3><p>Die Arena unter der Piazza Navona. <a href="orte/navona.html#stadio">Hinuntersteigen</a></p></div><div class="card sun"><h3>🏺 Museo Ostiense</h3><p>Das Museum in Ostia Antica ist neu gestaltet und wieder offen. <a href="orte/ostia.html#museo">Alles dazu</a></p></div></div></section>
<section><h2>✅ Vorher erledigen</h2><div class="card pino" id="vorher"><ul class="todo">{"".join(f'<li><label><input type="checkbox" data-id="{i}"><span>{t}</span></label></li>' for i,t in TODO)}</ul><p class="hint"><span data-count-for="vorher" data-label="erledigt"></span></p></div></section>''',"Ein Rom-Reiseführer für den Jahreswechsel 2027/28")

# ---------- Kirchen-Fahrplan (Daten: tools/kirchen.json, aus OpenStreetMap, Stand 1.1.2027)
KI=json.load(open("tools/kirchen.json")); KT=[x for w in KI["w"] for x in w["t"]]; KN=len(KI["k"])
open("kirchen-daten.js","w").write("window.KIRCHEN="+json.dumps(KI,ensure_ascii=False,separators=(",",":"))+";\n")
kz=lambda y:sum(x["typ"]==y for x in KT)
filt="".join(f'<button type="button" class="btn small" data-f="{f}" aria-pressed="{"true" if f=="alle" else "false"}">{n}</button> ' for f,n in [("alle","Alle"),("offen","Noch offen"),("mini","🟢 Piccolina"),("spazier","🟡 Passeggiata"),("giro","🟠 Gran Giro"),("maratona","🔴 Maratona"),("ausflug","🚗 Ausflug")])
page("kirchen.html","Alle Kirchen Roms – der Fahrplan",f'''<div class="hero"><p class="kicker">Das Projekt für Verrückte</p><h1>Alle Kirchen Roms</h1>
<p class="lead">{KN} Kirchen in {len(KT)} Touren, vom 13. Januar 2027 bis Anfang Juni 2028. Mal drei nach Feierabend, mal zwölf an einem Samstag. Jede Kirche kommt genau einmal vor.</p>
<div class="card sun"><p class="countdown" id="k-zahl">0 von {KN} Kirchen</p><div class="kbar"><span id="k-balken"></span></div><p id="k-soll" class="muted"></p></div>
<p><a class="btn small primary" href="#plan">🗓 Zum Fahrplan</a> <a class="btn small" href="#regeln">📏 Spielregeln</a> <a class="btn small" href="#finale">🏆 Finale</a> <a class="btn small" href="annika-kirchen.ics">📅 Touren in den Kalender</a></p></div>
<section><h2>👉 Als Nächstes</h2><div id="k-next"></div></section>
<section><h2>🌡️ Wie viel Kirche darf es sein?</h2><div class="grid">
<div class="card pino"><h3>🟢 Piccolina</h3><p>2–4 Kirchen, ca. 1 Stunde. Mittwochs ab 17 Uhr, wenn die Kirchen wieder offen sind. <strong>{kz("mini")}-mal</strong></p></div>
<div class="card sun"><h3>🟡 Passeggiata</h3><p>Bis 6 Kirchen, ein Spaziergang mit Kaffeepause. <strong>{kz("spazier")}-mal</strong></p></div>
<div class="card tiber"><h3>🟠 Gran Giro</h3><p>7–9 Kirchen, ein Vormittag. <strong>{kz("giro")}-mal</strong></p></div>
<div class="card terra"><h3>🔴 Maratona</h3><p>12 Kirchen an einem Vormittag in der Altstadt, nur in kühlen Monaten. <strong>{kz("maratona")}-mal</strong></p></div>
<div class="card"><h3>🚗 Ausflug</h3><p>Die weiten Außenbezirke, am besten zu zweit mit Auto oder Roller. <strong>{kz("ausflug")}-mal</strong></p></div>
<div class="card"><h3>🃏 Joker & Pausen</h3><p>5 Joker-Wochen zum Nachholen. Frei sind Ostern, fast der ganze August und Weihnachten.</p></div></div></section>
<section id="regeln"><h2>📏 Spielregeln</h2>{U("<strong>Öffnungszeiten:</strong> Viele Kirchen sind nur ca. 8–12 und 16–19 Uhr offen, kleine oft nur zur Messe. Die Zeiten in den Listen stammen aus OpenStreetMap und können veraltet sein.","<strong>Zu?</strong> Von außen anschauen zählt als besucht. Wer es streng mag, kommt in der Joker-Woche wieder.","<strong>Messe?</strong> Leise hinten setzen oder draußen warten. Nicht herumlaufen und nicht fotografieren.","<strong>Dabei haben:</strong> Tuch für die Schultern, 50-Cent-Stücke fürs Licht, Wasserflasche.","<strong>Tauschen erlaubt:</strong> Bei Regen oder Hitze einfach eine andere Tour vorziehen.")}{lupa("Ich habe schon Tempel gezählt, bevor es Kirchen gab. Mein Tipp: nach jeder dritten ein Gelato.")}</section>
<section id="plan"><h2>🗓 Der Fahrplan</h2><p class="map-tools">{filt}</p><p><label for="k-suche"><strong>🔎 Wann kommt welche Kirche?</strong></label><br><input id="k-suche" class="ksuche" type="search" placeholder="z. B. Clemente" autocomplete="off"></p><div id="k-treffer"></div><div id="k-liste"></div><noscript><p>Für den Fahrplan bitte JavaScript einschalten oder den <a href="annika-kirchen.ics">Kalender</a> laden.</p></noscript></section>
<section><h2>📅 Besondere Tage</h2><div class="card"><table class="mtable"><tr><th>Tag</th><th>Warum</th></tr>
<tr><td>21. Januar</td><td><strong>Sant’Agnese fuori le mura:</strong> Am Tag der heiligen Agnes werden traditionell zwei Lämmer gesegnet.</td></tr>
<tr><td>10.2.–27.3.2027 und 1.3.–15.4.2028</td><td><strong>Stationskirchen:</strong> In der Fastenzeit ist jeden Tag eine andere alte Kirche dran. Gute Gelegenheit für Kirchen, die sonst oft zu sind.</td></tr>
<tr><td>16.5.2027 und 4.6.2028</td><td><strong>Pantheon an Pfingsten:</strong> Nach der Messe regnet es traditionell Rosenblätter durch das Loch im Dach.</td></tr>
<tr><td>29. Juni</td><td><strong>Peter und Paul:</strong> Roms Stadtfeiertag.</td></tr></table><p class="hint">Uhrzeiten bitte jeweils vorher prüfen.</p></div></section>
<section id="finale"><h2>🏆 Das Finale: Giro delle Sette Chiese</h2>{P("Am <strong>Samstag, 3. Juni 2028</strong>, kommt die Krönung: die alte Wallfahrt zu den sieben großen Pilgerkirchen, die Filippo Neri im 16. Jahrhundert beliebt gemacht hat. Gut <strong>20 Kilometer</strong> zu Fuß, also früh losgehen oder auf zwei Tage verteilen. Du kennst dann alle sieben schon, es ist deine Abschiedsrunde.")}<ol><li>San Pietro</li><li>San Paolo fuori le mura</li><li>San Sebastiano</li><li>San Giovanni in Laterano</li><li>Santa Croce in Gerusalemme</li><li>San Lorenzo fuori le mura</li><li>Santa Maria Maggiore</li></ol>{P("Und am nächsten Tag ist <strong>Pfingsten</strong>: Mit etwas Glück stehst du im Pantheon unter dem Rosenregen. Einen schöneren Schluss gibt es nicht.")}</section>
<section><h2>⭐ Bonus: Kapellen und Oratorien</h2><details class="kmonat"><summary><strong>{len(KI["b"])} Kapellen für Fortgeschrittene</strong></summary><p class="hint">Viele gehören zu Klöstern, Schulen oder zum Vatikan und sind nicht öffentlich. Sie zählen nicht zu den {KN}.</p><ul class="todo kliste" id="k-bonus"></ul></details></section>
<section><h2>🔍 Wirklich alle?</h2>{P(f"Eine amtliche Liste gibt es nicht. Grundlage sind alle christlichen Kirchen mit Namen, die am 1.1.2027 in <a href='https://www.openstreetmap.org/' rel='noopener'>OpenStreetMap</a> im Stadtgebiet und im Vatikan eingetragen waren, auch orthodoxe, evangelische und andere. Zwei fehlende habe ich nachgetragen. {KI['ohne']} Orte ohne Namen fehlen. Einzelne Einträge können falsch, geschlossen oder doppelt sein.","Der Plan endet Anfang Juni 2028, weil in Italien dann meist die Sommerferien beginnen. Die genauen Ferientermine bitte prüfen.")}<p class="hint storage-hint">Häkchen werden nur in diesem Browser auf diesem Gerät gespeichert. Daten: © OpenStreetMap-Mitwirkende (ODbL).</p></section>''',"Fahrplan zu allen Kirchen Roms bis Sommer 2028",True,f'<script src="kirchen-daten.js?v={V}"></script><script src="kirchen.js?v={V}"></script>')

# ---------- Kalender
def esc(s): return re.sub("<[^>]+>","",html.unescape(s)).replace("\\","\\\\").replace(",","\\,").replace(";","\\;")
def fold(l):
    o="";n=0
    for c in l:
        b=len(c.encode())
        if n+b>73: o+="\r\n ";n=1
        o+=c;n+=b
    return o
L=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Capodanno//DE","CALSCALE:GREGORIAN","X-WR-CALNAME:Rom 2027/28"]
d0=dt.date(2027,12,23)
for i,d in enumerate(DAYS):
    a=d0+dt.timedelta(i); assert a.day==int(d[0]) and ["Mo","Di","Mi","Do","Fr","Sa","So"][a.weekday()]==d[2]
    L+=["BEGIN:VEVENT",f"UID:rom-{a:%Y%m%d}@capodanno","DTSTAMP:20261229T120000Z",f"DTSTART;VALUE=DATE:{a:%Y%m%d}",f"DTEND;VALUE=DATE:{a+dt.timedelta(1):%Y%m%d}",f"SUMMARY:{d[3]} {esc(d[4])}","DESCRIPTION:"+"\\n".join(esc(f"{x}: {y}") for x,y in d[6]),"TRANSP:TRANSPARENT","END:VEVENT"]
for u,s,e,t,loc in [("konzert","20271231T200000Z","20280101T000000Z","🎆 Konzert Circo Massimo (Uhrzeit prüfen)","Circo Massimo, Roma"),("parade","20280101T143000Z","20280101T170000Z","🥁 Rome Parade (Uhrzeit prüfen)","Piazza del Popolo, Roma")]:
    L+=["BEGIN:VEVENT",f"UID:{u}@capodanno","DTSTAMP:20261229T120000Z",f"DTSTART:{s}",f"DTEND:{e}",f"SUMMARY:{t}","LOCATION:"+esc(loc),"END:VEVENT"]
open("annika-rom.ics","w",newline="").write("\r\n".join(fold(x) for x in L+["END:VCALENDAR"])+"\r\n")
KL=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Kirchen//DE","CALSCALE:GREGORIAN","X-WR-CALNAME:Alle Kirchen Roms"]
TY=dict(mini="🟢 Piccolina",spazier="🟡 Passeggiata",giro="🟠 Gran Giro",maratona="🔴 Maratona",ausflug="🚗 Ausflug")
for x in KT:
    s=dt.datetime.fromisoformat(x["d"])+dt.timedelta(hours={"Mi":17,"Sa":9,"So":16}[x["tag"]])
    KL+=["BEGIN:VEVENT",f"UID:kirche-{x['d']}@capodanno","DTSTAMP:20270101T120000Z",f"DTSTART;TZID=Europe/Rome:{s:%Y%m%dT%H%M%S}",f"DTEND;TZID=Europe/Rome:{s+dt.timedelta(minutes=x['min']):%Y%m%dT%H%M%S}","SUMMARY:"+esc(f"⛪ {x['n']} · {TY[x['typ']]}"),"DESCRIPTION:"+"\\n".join(esc(f"{i}. {KI['k'][j][0]}") for i,j in enumerate(x["k"],1)),"END:VEVENT"]
KL+=["BEGIN:VEVENT","UID:kirche-finale@capodanno","DTSTAMP:20270101T120000Z","DTSTART;VALUE=DATE:20280603","DTEND;VALUE=DATE:20280604","SUMMARY:🏆 Giro delle Sette Chiese","END:VEVENT"]
open("annika-kirchen.ics","w",newline="").write("\r\n".join(fold(x) for x in KL+["END:VCALENDAR"])+"\r\n")
print("ok",len(pl),"Kartenpunkte")
