# Generuoja SEO puslapius. Paleisti: python3 _gen/build.py
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://dazykla.geleziniai-sprendimai.lt"
TEL, TEL_TXT, EMAIL = "+37069987271", "+370 699 87271", "dazykla@geleziniai-sprendimai.lt"

CSS = """:root{--ink:#16181b;--ink-3:#2a2e33;--paper:#f4f2ee;--card:#fbfaf8;--text:#1d1f22;--muted:#5d6168;--line:#d8d4cc;--on-dk:#eeece8;--on-dk-muted:#a3a7ad;--cta:#e5541f;--cta-hi:#f06a37;--display:'Big Shoulders Display',Impact,sans-serif;--body:'IBM Plex Sans',system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;font-family:var(--body);font-size:17px;line-height:1.65;color:var(--text);background:var(--paper)}
a{color:inherit}.wrap{max-width:860px;margin:0 auto;padding:0 24px}
header{background:var(--paper);color:var(--text);border-bottom:1px solid var(--line)}header .wrap{max-width:1200px;display:flex;justify-content:space-between;align-items:center;height:72px}
.logo{display:flex;gap:12px;align-items:center;text-decoration:none;font-family:var(--display);font-size:26px;font-weight:800;text-transform:uppercase}
.logo i{width:24px;height:24px;background:var(--cta);display:block}
header nav a{text-decoration:none;color:var(--muted);margin-left:24px;font-size:15px}header nav a:hover,header nav a.tel{color:var(--text)}
.hero{background:var(--paper);color:var(--text);padding:56px 0 64px;border-bottom:1px solid var(--line)}
main{background:#fbfaf8}
.crumbs{font-size:14px;color:var(--muted);margin-bottom:20px}.crumbs a{text-decoration:none}
h1,h2{font-family:var(--display);text-transform:uppercase;line-height:1.05;margin:0}
h1{font-size:clamp(40px,7vw,76px);font-weight:900}h2{font-size:clamp(30px,4.5vw,44px);font-weight:800;margin:56px 0 16px}
h3{font-size:20px;margin:28px 0 8px}
.lead{font-size:20px;color:#454950;margin:20px 0 32px;max-width:60ch}
.btn{display:inline-block;padding:16px 28px;border-radius:3px;background:var(--cta);color:#fff;text-decoration:none;font-weight:600}.btn:hover{background:var(--cta-hi)}
.btn.ghost{background:none;box-shadow:inset 0 0 0 1.5px currentColor;margin-left:8px}
main{padding:24px 0 80px}main p,main li{max-width:68ch}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:16px}th,td{text-align:left;padding:12px 8px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--muted);font-weight:500}
td.n{font-variant-numeric:tabular-nums}
@media(min-width:600px){td.n{white-space:nowrap}}
@media(max-width:599px){table{font-size:15px}th,td{padding:10px 4px}}
.box{background:var(--card);border-left:3px solid var(--cta);padding:20px 24px;margin:24px 0}
.cta{background:var(--ink);color:var(--on-dk);padding:40px;border-radius:4px;margin-top:56px}.cta h2{margin:0 0 12px}.cta p{color:var(--on-dk-muted)}
.related{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:24px}.related a{display:block;padding:18px;background:var(--card);border:1px solid var(--line);border-radius:3px;text-decoration:none;font-weight:600}
.related a:hover{border-color:var(--cta)}
figure{margin:24px 0}figure img{width:100%;border-radius:3px;display:block}figcaption{font-size:14px;color:var(--muted);margin-top:6px}
footer{background:#0e1012;color:var(--on-dk-muted);padding:40px 0;font-size:15px}footer a{text-decoration:none}
:focus-visible{outline:2px solid var(--cta);outline-offset:3px}
@media(max-width:700px){header nav a:not(.tel){display:none}.btn.ghost{margin:8px 0 0}}"""

PAGES = [
 dict(slug="miltelinio-dazymo-kaina", nav="Kaina",
  title="Miltelinio dažymo kaina: kiek kainuoja m² | GS Dažykla",
  desc="Miltelinio dažymo kaina nuo 12 €/m² be PVM, miltelinis gruntas 6 €/m². Kainų pavyzdžiai turėklams, tvoroms ir vartams, kas lemia kainą.",
  h1="Miltelinio dažymo kaina", lead="Kiek kainuoja nudažyti turėklą, tvoros segmentą ar vartus? Kainas skelbiame atvirai, o savo gaminio kainą galite paskaičiuoti per minutę.",
  img=("laiptai-antracitas.jpg","Lauko laiptai, nudažyti antracito pilka"),
  body="""
<h2>Kainos už m²</h2>
<table>
<tr><th>Paslauga</th><th>Kaina be PVM</th></tr>
<tr><td>Miltelinis dažymas, vienas spalvos sluoksnis</td><td class="n">nuo <b data-price="dazymas">12</b> €/m²</td></tr>
<tr><td>Miltelinis gruntas po spalviniu sluoksniu</td><td class="n">+<b data-price="gruntas">6</b> €/m²</td></tr>
<tr><td>Struktūrinė, metalik ar ne katalogo spalva</td><td class="n">+<b data-price="specSpalva">3</b> €/m²</td></tr>
<tr><td>Minimalus užsakymas</td><td class="n"><b data-price="minimalus">60</b> €</td></tr>
</table>
<p>Kaina skaičiuojama už dažomą plotą. Lauko gaminiams ir cinkuotam metalui rekomenduojame dviejų sluoksnių sistemą: gruntą ir spalvinį sluoksnį.</p>

<h2>Kainų pavyzdžiai</h2>
<p>Pavyzdžiai su milteliniu gruntu ir standartine RAL spalva, be PVM:</p>
<table>
<tr><th>Gaminys</th><th>Plotas</th><th>Kaina</th></tr>
<tr><td>Balkono turėklas 10 m, aukštis 1,1 m</td><td class="n">11 m²</td><td class="n" data-ex="11">198 €</td></tr>
<tr><td>Tvoros segmentas 2,5 × 1,5 m, 4 vnt.</td><td class="n">15 m²</td><td class="n" data-ex="15">270 €</td></tr>
<tr><td>Varteliai su vientisu užpildu 1 × 1,5 m</td><td class="n">3 m²</td><td class="n" data-ex="3">60 € (minimalus užsakymas)</td></tr>
<tr><td>Profilis 40×40, 6 m, 10 vnt.</td><td class="n">9,6 m²</td><td class="n" data-ex="9.6">172,80 €</td></tr>
</table>

<h2>Kaip skaičiuojamas plotas</h2>
<ul>
<li><b>Turėklai ir tvoros segmentai:</b> ilgis × aukštis.</li>
<li><b>Lakštai, plokštės, vartai su užpildu:</b> ilgis × plotis × 2 pusės.</li>
<li><b>Vamzdžiai ir profiliai:</b> perimetras × ilgis.</li>
<li><b>Smulkios detalės:</b> ne mažiau kaip 0,15 m² už vienetą.</li>
</ul>

<h2>Kas lemia galutinę kainą</h2>
<h3>Gaminio forma</h3>
<p>Plokščią detalę nudažyti greita. Erdvinės formos su daug vidinių kampų reikalauja daugiau laiko, todėl jų kainą patvirtiname pamatę gaminį ar nuotrauką.</p>
<h3>Paviršiaus būklė</h3>
<p>Smėliavimo nedarome. Gaminys turi būti švarus, be rūdžių, okalinių ir senų dažų. Naujus gaminius tik nuriebaliname.</p>
<h3>Spalva ir danga</h3>
<p>Standartinės RAL spalvos (matinės, pusiau matinės ir blizgios) kainuoja vienodai. Struktūrinė ar metalo efekto danga brangesnė.</p>
<h3>Kiekis</h3>
<p>Kiekvienas krosnies ciklas turi savo kainą, todėl galioja minimalus užsakymas. Kelias smulkias detales verta atvežti kartu. Pastoviems užsakovams galime sutarti fiksuotą kainą už m².</p>
"""),
 dict(slug="turekliu-tvoru-dazymas", nav="Turėklai ir tvoros",
  title="Turėklų, tvorų ir vartų miltelinis dažymas Vilniuje | GS Dažykla",
  desc="Turėklų, tvorų segmentų ir vartų miltelinis dažymas RAL spalvomis Avižieniuose prie Vilniaus. Gruntas, struktūrinė danga, kaina nuo 12 €/m².",
  h1="Turėklų ir tvorų miltelinis dažymas", lead="Balkonų ir laiptų turėklai, tvoros segmentai, stulpai ir vartai. Dažome bet kuria RAL spalva, o kainą pamatysite iš karto.",
  img=("pandusas-juodas.jpg","Pandusų turėklai, nudažyti juodai"),
  body="""
<h2>Kodėl miltelinė danga tvoroms ir turėklams</h2>
<p>Tvoros ir turėklai stovi lauke ištisus metus: lietus, sniegas, druska ir saulė. Miltelinė danga kepama krosnyje, todėl ji storesnė ir kietesnė už teptuku ar purškimu dengtus skystus dažus, geriau atlaiko smūgius ir įbrėžimus.</p>

<h2>Kokią sistemą rinktis</h2>
<table>
<tr><th>Gaminys</th><th>Rekomenduojama danga</th></tr>
<tr><td>Juodo plieno turėklai ir tvoros lauke</td><td>Miltelinis gruntas + spalvinis sluoksnis</td></tr>
<tr><td>Cinkuoti segmentai, stulpai, vartai</td><td>Miltelinis gruntas + spalvinis sluoksnis (<a href="/cinkuoto-metalo-dazymas/">kodėl</a>)</td></tr>
<tr><td>Vidaus laiptų turėklai</td><td>Vienas spalvinis sluoksnis</td></tr>
</table>

<h2>Populiariausios spalvos</h2>
<p>Dažniausiai renkamasi antracito pilka RAL 7016 ir juoda RAL 9005, matinė arba struktūrinė. Struktūrinė danga paslepia suvirinimo siūles ir smulkius nelygumus, todėl tinka suvirintiems turėklams. Šviesiems fasadams dažnai renkamasi balta RAL 9010 ar 9016.</p>

<h2>Ką reikia žinoti prieš atvežant</h2>
<ul>
<li>Gaminys turi būti švarus, be rūdžių ir senų dažų. Smėliavimo nedarome.</li>
<li>Kiekviename segmente turi būti vieta pakabinti, pvz., skylė ar kilpa.</li>
<li>Pažymėkite sriegius ir sandūras, kurių nereikia dažyti.</li>
<li>Didelius kiekius galime paimti ir pristatyti Vilniuje ir aplink, dėl transporto susitarkime iš anksto.</li>
</ul>

<h2>Kaina</h2>
<p>Turėklo ar tvoros segmento plotas skaičiuojamas kaip ilgis × aukštis. Pavyzdžiui, 10 m ilgio ir 1,1 m aukščio turėklas su gruntu kainuoja apie <b data-ex="11">198 €</b> be PVM. Daugiau pavyzdžių rasite puslapyje <a href="/miltelinio-dazymo-kaina/">miltelinio dažymo kaina</a>.</p>

<h2>Neturite gaminio?</h2>
<p>MB „Geležiniai sprendimai“ pati gamina turėklus, tvoras, vartus ir laiptus. Galime pagaminti, nudažyti ir sumontuoti, viskas vieno rangovo atsakomybe. Daugiau apie gamybą: <a href="https://www.geleziniai-sprendimai.lt">geleziniai-sprendimai.lt</a>.</p>
"""),
 dict(slug="cinkuoto-metalo-dazymas", nav="Cinkuotas metalas",
  title="Cinkuoto metalo miltelinis dažymas | GS Dažykla",
  desc="Kaip dažyti cinkuotą metalą, kad danga nesilupintų: miltelinis gruntas ir spalvinis sluoksnis. Cinkuotų tvorų, vartų ir konstrukcijų dažymas prie Vilniaus.",
  h1="Cinkuoto metalo dažymas", lead="Cinkuotas metalas apsaugo nuo rūdžių, bet jo paviršius sudėtingas dažyti. Paaiškiname, kaip dažome, kad danga laikytųsi.",
  img=("laiptai-lauko.jpg","Lauko laiptai po stogu"),
  body="""
<h2>Kodėl ant cinko danga lupasi</h2>
<p>Karštai cinkuotas paviršius lygus ir chemiškai aktyvus. Jei ant jo tiesiog užpurkšti dažus, jie dažnai prastai sukimba, o po metų ar kelerių ima luptis lakštais. Todėl cinkuotiems gaminiams naudojame dviejų sluoksnių sistemą.</p>

<h2>Kaip dažome cinkuotą metalą</h2>
<ol>
<li><b>Apžiūra.</b> Patikriname, ar nėra cinko nuotekų, aštrių lašų ir baltų cinko oksido dėmių.</li>
<li><b>Nuriebalinimas.</b> Pašaliname riebalus ir nešvarumus, kad milteliai sukibtų.</li>
<li><b>Miltelinis gruntas.</b> Užpurškiame antikorozinį miltelinį gruntą.</li>
<li><b>Spalvinis sluoksnis.</b> Užpurškiame pasirinktą RAL spalvą.</li>
<li><b>Kepimas.</b> Danga išsilydo krosnyje ir sukietėja.</li>
</ol>

<div class="box"><b>Dvigubos apsaugos sistema.</b> Cinkas saugo metalą nuo korozijos, o miltelinė danga saugo patį cinką ir suteikia spalvą. Lauke tokia sistema tarnauja ilgiausiai.</div>

<h2>Ką dažome</h2>
<ul>
<li>Cinkuotus tvoros segmentus ir stulpus</li>
<li>Vartus ir vartelius</li>
<li>Lauko laiptus, pakopas ir aikšteles</li>
<li>Stoginių ir terasų konstrukcijas</li>
<li>Turėklus, kopėčias ir pandusų porankius</li>
</ul>

<h2>Kaina</h2>
<p>Cinkuotiems gaminiams visada skaičiuojame gruntą ir spalvinį sluoksnį: nuo <b data-price-sum="1">18</b> €/m² be PVM. Tikslią kainą pagal matmenis galite pasiskaičiuoti <a href="/#skaiciuokle">skaičiuoklėje</a>.</p>
"""),
]

def page(p, others):
    rel = "".join(f'<a href="/{o["slug"]}/">{html.escape(o["h1"])} →</a>' for o in others)
    ld = {"@context":"https://schema.org","@graph":[
        {"@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":"GS Dažykla","item":BASE+"/"},
            {"@type":"ListItem","position":2,"name":p["h1"],"item":f'{BASE}/{p["slug"]}/'}]},
        {"@type":"Service","name":p["h1"],"provider":{"@id":BASE+"/#dazykla"},"areaServed":"Vilnius","url":f'{BASE}/{p["slug"]}/'}]}
    img, alt = p["img"]
    return f"""<!DOCTYPE html>
<html lang="lt"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["desc"])}">
<link rel="canonical" href="{BASE}/{p["slug"]}/">
<meta property="og:title" content="{html.escape(p["title"])}"><meta property="og:description" content="{html.escape(p["desc"])}">
<meta property="og:type" content="article"><meta property="og:url" content="{BASE}/{p["slug"]}/"><meta property="og:image" content="{BASE}/og-image.jpg"><meta property="og:locale" content="lt_LT">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#16181b">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/sub.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<header><div class="wrap"><a class="logo" href="/"><i></i>GS Dažykla</a>
<nav><a href="/#paslaugos">Paslaugos</a><a href="/#skaiciuokle">Skaičiuoklė</a><a href="/#galerija">Darbai</a><a class="tel" href="tel:{TEL}">{TEL_TXT}</a></nav></div></header>
<section class="hero"><div class="wrap">
<div class="crumbs"><a href="/">GS Dažykla</a> / {html.escape(p["h1"])}</div>
<h1>{html.escape(p["h1"])}</h1>
<p class="lead">{html.escape(p["lead"])}</p>
<a class="btn" href="/#skaiciuokle">Paskaičiuoti mano kainą →</a><a class="btn ghost" href="tel:{TEL}">Paskambinti</a>
</div></section>
<main><div class="wrap">
<figure><img src="/foto/{img}" alt="{html.escape(alt)}" width="1050" height="700" style="height:auto;max-height:520px;object-fit:cover" loading="lazy"><figcaption>{html.escape(alt)}. Mūsų darbas.</figcaption></figure>
{p["body"]}
<div class="cta"><h2>Gaukite tikslią kainą</h2><p>Atsiųskite gaminio nuotrauką ar brėžinį, ir per 1 darbo dieną atsakysime su kaina.</p>
<a class="btn" href="/#kontaktai">Siųsti užklausą →</a><a class="btn ghost" href="tel:{TEL}">{TEL_TXT}</a></div>
<h2>Taip pat skaitykite</h2><div class="related">{rel}</div>
</div></main>
<footer><div class="wrap">GS Dažykla · MB „Geležiniai sprendimai“ · Klevų g. 10, Avižienių k., Vilniaus r. · <a href="tel:{TEL}">{TEL_TXT}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="/privatumas.html">Privatumo politika</a></div></footer>
<script>
fetch("https://gs-sistema-production.up.railway.app/api/svetaine/dazykla").then(r=>r.ok?r.json():null).then(d=>{{if(!d||!d.kainos)return;const k=d.kainos,f=n=>n.toLocaleString("lt-LT",{{maximumFractionDigits:2}});
document.querySelectorAll("[data-price]").forEach(e=>{{const v=k[e.dataset.price];if(typeof v==="number")e.textContent=f(v)}});
document.querySelectorAll("[data-price-sum]").forEach(e=>e.textContent=f(k.dazymas+k.gruntas));
document.querySelectorAll("[data-ex]").forEach(e=>{{const t=+e.dataset.ex*(k.dazymas+k.gruntas);e.textContent=t<k.minimalus?f(k.minimalus)+" € (minimalus užsakymas)":f(Math.round(t*100)/100)+" €"}});
const c=d.kontaktai||{{}};if(c.telefonas)document.querySelectorAll('a[href^="tel:"]').forEach(a=>{{a.href="tel:"+c.telefonas.replace(/[^+\\d]/g,"");if(/\\d{{3}}/.test(a.textContent))a.textContent=c.telefonas}});
if(c.el_pastas)document.querySelectorAll('a[href^="mailto:"]').forEach(a=>{{a.href="mailto:"+c.el_pastas;a.textContent=c.el_pastas}})}}).catch(()=>{{}});
</script>
</body></html>"""

open(os.path.join(ROOT, "sub.css"), "w").write(CSS)
for p in PAGES:
    d = os.path.join(ROOT, p["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(p, [o for o in PAGES if o is not p]))

urls = [BASE + "/"] + [f'{BASE}/{p["slug"]}/' for p in PAGES]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{u}</loc><lastmod>2026-12-07</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /_gen/\n\nSitemap: {BASE}/sitemap.xml\n")
print("ok", len(PAGES))
