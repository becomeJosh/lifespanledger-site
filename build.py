#!/usr/bin/env python3
"""Baut die statische Seite von Lifespan Ledger nach ./docs.

Aufruf: python3 build.py
GitHub Pages liefert den Ordner docs aus. Die Seite kommt ohne externe Aufrufe aus:
Schriften (docs/assets/*.woff2), Stile und Symbole liegen lokal. Das Skript schreibt
nur HTML, CSS und die kleinen Hilfsdateien neu, die Schriftdateien bleiben liegen.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "docs"
BASE = "https://lifespanledger.com/"

# Brevo-Formulare. Solange kein Wert eingetragen ist, zeigt die Seite "startet in Kürze".
NEWSLETTER_ACTION = {
    "en": "https://ec202252.sibforms.com/serve/MUIFALYz42z4qpv6ilAvsfYNur0TQJs07U2ZPzG0T54EWHAuKQOhSAf2KvmHIH8AUwlaMbBGIAD5TvQwvqNef7Dr3iUrMoK53gIR9X5N55kMFOL1stNVczLJ6rxxxCBRlmL-2r07EtKmItUbHZg7BELSwGnvJEthnau5eADKzTe7_bnd7vFroSSk6lMfuMJ8QtUZA9HojaFJiihcaw==",
    "de": "https://ec202252.sibforms.com/serve/MUIFANMOntnRsTGdOoaaYEELFan4ojiICUYvytrj-71pVYn6qQyj5FdNRygxr7-vmuzknyToSFTQSW5bhZ-g8xdRyQbUq7knB7KGIG9ZuY1BOlUIUr75DofcjTJRKpBbv0Ium-FLB0GxeXRrLs9v1wvhWlzEMLYBBtyD_-94RafQKVKQlCMWbiTm3DzndNVBDPLPyxP_D4CFoASJmw==",
}

CSS = """\
@font-face{font-family:'Space Grotesk';font-style:normal;font-weight:300 700;font-display:swap;src:url('space-grotesk-latin-wght-normal.woff2') format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-style:normal;font-weight:400;font-display:swap;src:url('ibm-plex-mono-latin-400-normal.woff2') format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-style:normal;font-weight:500;font-display:swap;src:url('ibm-plex-mono-latin-500-normal.woff2') format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-style:normal;font-weight:600;font-display:swap;src:url('ibm-plex-mono-latin-600-normal.woff2') format('woff2')}

:root{
  --bg:#0F2A20;--ink:#F3F6EE;--muted:#B9C8BC;--line:#3E5A4C;--accent:#C9F26B;
  --field:#17382C;--field-line:#5C7A6A;
  --sans:'Space Grotesk',system-ui,-apple-system,'Segoe UI',sans-serif;
  --mono:'IBM Plex Mono',ui-monospace,'SFMono-Regular',Menlo,Consolas,monospace;
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;color-scheme:dark}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:1.125rem;line-height:1.5}
a{color:var(--ink);text-underline-offset:.2em}
a:hover{color:var(--accent)}
:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
h1,h2,h3,p{margin:0}
h1,h2{overflow-wrap:break-word}
.skip{position:absolute;left:-9999px;top:16px;padding:12px 16px;background:var(--accent);color:var(--bg);font-weight:700;border-radius:6px}
.skip:focus{left:16px}
.wrap{max-width:1040px;margin:0 auto;padding:32px 24px 56px;display:flex;flex-direction:column;gap:72px}
.mono{font-family:var(--mono);letter-spacing:.06em;text-transform:uppercase}

.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:16px;padding-bottom:20px;border-bottom:2px solid var(--line);font-family:var(--mono);font-size:1rem;letter-spacing:.08em;text-transform:uppercase}
.brand{font-weight:600;text-decoration:none}
.lang{display:flex;gap:24px}
.lang a{display:inline-block;padding:10px 0;margin:-10px 0}
.lang [aria-current]{color:var(--accent)}

main{display:flex;flex-direction:column;gap:72px}
section{display:flex;flex-direction:column;gap:24px}
.kicker{font-family:var(--mono);font-size:1rem;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
h1{font-size:clamp(2.5rem,7vw,5rem);line-height:1.05;font-weight:700;letter-spacing:-.02em}
h2{font-size:2rem;line-height:1.15;font-weight:700}
.lead{max-width:42rem;font-size:1.375rem;line-height:1.45;color:var(--muted)}
.sub{max-width:42rem;color:var(--muted)}
.small{max-width:42rem;font-size:1rem;color:var(--muted)}

.signup{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px;max-width:42rem;margin-top:8px}
.signup .field{flex:1 1 280px;display:flex;flex-direction:column;gap:8px}
.signup label{font-family:var(--mono);font-size:.875rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.signup input[type=email]{height:56px;padding:0 16px;font-family:inherit;font-size:1.125rem;color:var(--ink);background:var(--field);border:2px solid var(--field-line);border-radius:6px}
.signup input::placeholder{color:var(--muted)}
.signup button{height:56px;padding:0 24px;font-family:inherit;font-size:1.125rem;font-weight:700;color:var(--bg);background:var(--accent);border:0;border-radius:6px;cursor:pointer}
.signup button:hover{filter:brightness(1.08)}
.hp{position:absolute;left:-9999px}
.soon{display:flex;flex-direction:column;align-items:flex-start;gap:12px;max-width:42rem;margin-top:8px;padding:24px;border:2px solid var(--accent);border-radius:6px}
.chip{font-family:var(--mono);font-size:1rem;font-weight:600;background:var(--accent);color:var(--bg);padding:4px 10px;border-radius:4px}

.cards{display:flex;flex-wrap:wrap;gap:16px}
.card{flex:1 1 260px;display:flex;flex-direction:column;align-items:flex-start;gap:16px;padding:24px;border:2px solid var(--line);border-radius:6px}
.card svg{color:var(--accent)}
.card p{font-size:1.0625rem}

.rows{display:flex;flex-direction:column;border-top:2px solid var(--line)}
.row{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 24px;padding:18px 0;border-bottom:2px solid var(--line)}
.row .k{flex:0 0 220px;font-family:var(--mono);font-size:1rem;letter-spacing:.06em;text-transform:uppercase;color:var(--accent)}
.row .v{flex:1 1 320px}
a.row{justify-content:space-between;align-items:center;gap:16px;min-height:44px;font-size:1.25rem;text-decoration:none}
a.row .h{font-family:var(--mono);font-size:1rem}

.foot{display:flex;flex-direction:column;gap:12px;padding-top:24px;border-top:2px solid var(--line);font-size:1rem;color:var(--muted)}
.foot .note{color:var(--ink)}
.foot nav{display:flex;flex-wrap:wrap;gap:8px 24px}
.foot nav a{display:inline-block;padding:10px 0}

.prose{display:flex;flex-direction:column;gap:20px;max-width:46rem}
.prose h1{font-size:clamp(2.25rem,6vw,3.5rem)}
.prose h2{font-size:1.5rem;margin-top:20px}
.prose p,.prose li,.prose address{font-size:1.0625rem;line-height:1.6}
.prose address{font-style:normal}
.prose a{overflow-wrap:anywhere}
.prose ul{margin:0;padding-left:1.25rem;display:flex;flex-direction:column;gap:6px}
.prose .meta{color:var(--muted);font-size:1rem}
.todo{background:#FFD166;color:#0F2A20;padding:0 6px;border-radius:3px;font-weight:700}

@media (max-width:640px){
  .wrap,main{gap:56px}
  .wrap{padding:24px 20px 48px}
  .row .k{flex-basis:100%}
  .lead{font-size:1.25rem}
}
@media (prefers-reduced-motion:no-preference){a,button{transition:color .15s,filter .15s}}
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0F2A20"/><rect x="12" y="38" width="10" height="14" fill="#C9F26B"/><rect x="27" y="26" width="10" height="26" fill="#C9F26B"/><rect x="42" y="12" width="10" height="40" fill="#C9F26B"/></svg>
"""

METER = {
    3: '<rect x="0" y="0" width="40" height="14" fill="currentColor"/><rect x="48" y="0" width="40" height="14" fill="currentColor"/><rect x="96" y="0" width="40" height="14" fill="currentColor"/>',
    2: '<rect x="0" y="0" width="40" height="14" fill="currentColor"/><rect x="48" y="0" width="40" height="14" fill="currentColor"/><rect x="97" y="1" width="38" height="12" fill="none" stroke="currentColor" stroke-width="2"/>',
    1: '<rect x="0" y="0" width="40" height="14" fill="currentColor"/><rect x="49" y="1" width="38" height="12" fill="none" stroke="currentColor" stroke-width="2"/><rect x="97" y="1" width="38" height="12" fill="none" stroke="currentColor" stroke-width="2"/>',
}

T = {
    "de": {
        "home": "de/", "imprint": "de/impressum.html", "privacy": "de/datenschutz.html",
        "thanks": "de/danke.html", "confirmed": "de/bestaetigt.html",
        "skip": "Zum Inhalt springen", "lang_label": "Sprache",
        "foot_note": "Lifespan Ledger berichtet über Forschung und gibt keine medizinische Beratung.",
        "foot_owner": "ALEF SOLUTIONS LTD · Maroni, Larnaca, Zypern",
        "foot_nav": "Rechtliches", "imprint_label": "Impressum", "privacy_label": "Datenschutz",
        "meter": "Evidenzstufe {n} von 3",
    },
    "en": {
        "home": "", "imprint": "legal-notice.html", "privacy": "privacy.html",
        "thanks": "thanks.html", "confirmed": "confirmed.html",
        "skip": "Skip to content", "lang_label": "Language",
        "foot_note": "Lifespan Ledger reports on research and does not give medical advice.",
        "foot_owner": "ALEF SOLUTIONS LTD · Maroni, Larnaca, Cyprus",
        "foot_nav": "Legal", "imprint_label": "Legal notice", "privacy_label": "Privacy",
        "meter": "Evidence level {n} of 3",
    },
}


def rel(target: str, current: str) -> str:
    """Relativer Link von der Seite `current` zum Ziel `target` (beide relativ zur Wurzel)."""
    up = "../" * current.count("/")
    return (up + target) or "./"


def meter(lang: str, n: int) -> str:
    label = T[lang]["meter"].format(n=n)
    return f'<svg role="img" aria-label="{label}" width="136" height="14" viewBox="0 0 136 14">{METER[n]}</svg>'


def signup(lang: str, path: str) -> str:
    action = NEWSLETTER_ACTION[lang]
    if lang == "de":
        txt = {
            "label": "E-Mail-Adresse", "ph": "name@beispiel.de", "btn": "Wochenauszug abonnieren",
            "soon": "Startet in Kürze",
            "soon_text": "Der Wochenauszug: einmal pro Woche die Einträge der letzten sieben Tage in einer E-Mail. Kostenlos, Abmeldung jederzeit. Die Anmeldung öffnet in Kürze. Bis dahin findest du die Einträge auf den Kanälen unten.",
            "info": f'Einmal pro Woche die Einträge der letzten sieben Tage in einer E-Mail. Kostenlos, Abmeldung jederzeit. Mit der Anmeldung willigst du ein, den Wochenauszug per E-Mail zu erhalten. Du bestätigst die Anmeldung über einen Link in einer E-Mail. Mehr dazu in der <a href="{rel(T["de"]["privacy"], path)}">Datenschutzerklärung</a>.',
        }
    else:
        txt = {
            "label": "Email address", "ph": "name@example.com", "btn": "Get the weekly statement",
            "soon": "Starting soon",
            "soon_text": "The weekly statement: once a week, the entries of the last seven days in one email. Free, unsubscribe any time. Sign-up opens soon. Until then you find the entries on the channels below.",
            "info": f'Once a week, the entries of the last seven days in one email. Free, unsubscribe any time. By signing up you agree to receive the weekly statement by email. You confirm your sign-up through a link in an email. More in the <a href="{rel(T["en"]["privacy"], path)}">privacy policy</a>.',
        }
    if not action:
        return f'<div class="soon"><span class="chip">{txt["soon"]}</span><p>{txt["soon_text"]}</p></div>'
    return (
        f'<form class="signup" method="post" action="{action}">'
        f'<div class="field"><label for="email">{txt["label"]}</label>'
        f'<input id="email" name="EMAIL" type="email" autocomplete="email" required placeholder="{txt["ph"]}"></div>'
        f'<input class="hp" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">'
        f'<input type="hidden" name="locale" value="{lang}"><input type="hidden" name="html_type" value="simple">'
        f'{SOURCE_FIELDS}'
        f'<button type="submit">{txt["btn"]}</button></form>'
        f'<p class="small">{txt["info"]}</p>'
        f'{SOURCE_SCRIPT}'
    )


# Herkunft der Anmeldung: versteckte Felder, die Brevo als Kontaktmerkmale speichert
# (Attribute UTM_SOURCE, UTM_MEDIUM, UTM_CONTENT, REFERRER, in beiden Formularen als optionale Felder angelegt).
# Das Skript liest nur die Adresse der aufgerufenen Seite und die verweisende Domain.
# Es speichert nichts im Browser (keine Cookies, kein localStorage) und lädt nichts nach.
SOURCE_FIELDS = "".join(
    f'<input type="hidden" name="{n}" value="">' for n in ("UTM_SOURCE", "UTM_MEDIUM", "UTM_CONTENT", "REFERRER")
)
SOURCE_SCRIPT = (
    "<script>(function(){var f=document.querySelector('form.signup');if(!f)return;"
    "var p=new URLSearchParams(location.search);"
    "function s(n,v){var i=f.querySelector('input[name=\"'+n+'\"]');if(i&&v)i.value=String(v).slice(0,100);}"
    "s('UTM_SOURCE',p.get('utm_source'));s('UTM_MEDIUM',p.get('utm_medium'));s('UTM_CONTENT',p.get('utm_content'));"
    # Verweisende Domain: von der .de-Weiterleitung als ?ref= übergeben, sonst aus document.referrer;
    # eigene Domains zählen nicht als Herkunft.
    "var r=p.get('ref');if(!r){try{var h=document.referrer?new URL(document.referrer).hostname:'';"
    "if(h&&!/(^|\\.)lifespanledger\\.(de|com)$/.test(h))r=h;}catch(e){}}s('REFERRER',r);})();</script>"
)


def home(lang: str, path: str) -> str:
    if lang == "de":
        c = {
            "kicker": "Longevity-Forschung, Eintrag für Eintrag",
            "h1": "Eine Studie pro Tag. Mit Quelle, Zahl und Haken.",
            "lead": "Lifespan Ledger liest Studien zu Ernährung, Bewegung, Schlaf, Blutwerten und Medizin und trägt ein, was sie zeigen: eine Ursache, einen Zusammenhang oder nur einen Hinweis.",
            "h2a": "So liest du einen Eintrag", "suba": "Jeder Eintrag trägt ein Etikett. Es sagt, was die Studie zeigen kann.",
            "cards": [
                (3, "Zeigt: Ursache", "Randomisierte Studie am Menschen. Der Zufall verteilt die Gruppen, deshalb lässt sich die Wirkung zuordnen."),
                (2, "Zeigt: Zusammenhang", "Beobachtungsstudie. Zwei Dinge treten gemeinsam auf. Ob eines das andere auslöst, bleibt offen."),
                (1, "Zeigt: Hinweis", "Tier- oder Zellstudie. Ein Anlass für weitere Forschung, auf Menschen nicht übertragbar."),
            ],
            "h2b": "Was in jedem Eintrag steht",
            "rows": [
                ("01 · Die Studie", "Wer untersucht wurde, wie viele und wie gemessen wurde."),
                ("02 · Das Ergebnis", "Die wichtigste Zahl, als relatives Risiko benannt, wenn sie eines ist."),
                ("03 · Der Haken", "Was die Studie nicht zeigt."),
                ("04 · Die Quelle", "Fachzeitschrift, Jahr und DOI zum Nachlesen."),
            ],
            "h2c": "Kanäle",
            "channels": [
                ("Instagram", "@lifespanledger_de", "https://www.instagram.com/lifespanledger_de/"),
                ("Facebook", "Lifespan Ledger Deutsch", "https://www.facebook.com/profile.php?id=61596876159102"),
                ("TikTok", "@lifespanledger_de", "https://www.tiktok.com/@lifespanledger_de"),
                ("YouTube", "@lifespanledger_de", "https://www.youtube.com/@lifespanledger_de"),
            ],
        }
    else:
        c = {
            "kicker": "Longevity research, entry by entry",
            "h1": "One study a day. With the source, the number and the catch.",
            "lead": "Lifespan Ledger reads studies on nutrition, movement, sleep, blood markers and medicine and records what they show: a cause, an association or only a hint.",
            "h2a": "How to read an entry", "suba": "Every entry carries a label. It says what the study can show.",
            "cards": [
                (3, "Shows: cause", "Randomized trial in humans. Chance assigns the groups, so the effect can be attributed."),
                (2, "Shows: association", "Observational study. Two things occur together. Whether one causes the other stays open."),
                (1, "Shows: a hint", "Animal or cell study. A reason for more research, not transferable to humans."),
            ],
            "h2b": "What every entry contains",
            "rows": [
                ("01 · The study", "Who was studied, how many, and how it was measured."),
                ("02 · The result", "The key number, named as a relative risk when it is one."),
                ("03 · The catch", "What the study does not show."),
                ("04 · The source", "Journal, year and DOI, so you can check it."),
            ],
            "h2c": "Channels",
            "channels": [
                ("Instagram", "@lifespanledger", "https://www.instagram.com/lifespanledger/"),
                ("Facebook", "Lifespan Ledger", "https://www.facebook.com/profile.php?id=61596693706976"),
                ("TikTok", "@lifespanledger", "https://www.tiktok.com/@lifespanledger"),
                ("YouTube", "@LifespanLedger", "https://www.youtube.com/@LifespanLedger"),
            ],
        }
    cards = "".join(
        f'<div class="card">{meter(lang, n)}<span class="chip">{chip}</span><p>{text}</p></div>' for n, chip, text in c["cards"]
    )
    rows = "".join(f'<div class="row"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in c["rows"])
    channels = "".join(f'<a class="row" href="{url}"><span>{name}</span><span class="h">{handle}</span></a>' for name, handle, url in c["channels"])
    return (
        f'<section><p class="kicker">{c["kicker"]}</p><h1>{c["h1"]}</h1><p class="lead">{c["lead"]}</p>{signup(lang, path)}</section>'
        f'<section><h2>{c["h2a"]}</h2><p class="sub">{c["suba"]}</p><div class="cards">{cards}</div></section>'
        f'<section><h2>{c["h2b"]}</h2><div class="rows">{rows}</div></section>'
        f'<section><h2>{c["h2c"]}</h2><div class="rows">{channels}</div></section>'
    )


IMPRINT_DE = """
<div class="prose">
<p class="kicker">Rechtliches</p>
<h1>Impressum</h1>
<h2>Anbieter</h2>
<address>ALEF SOLUTIONS LTD<br>Pentadaktylou 45 A2<br>Maroni, 7737 Larnaca<br>Zypern</address>
<p>Rechtsform: Private Company Limited by Shares nach zyprischem Recht<br>Register: Registrar of Companies, Nikosia · Registernummer HE 488028<br>Vertreten durch: Joshua Theodor Alef (Director)<br>Umsatzsteuer-Identifikationsnummer: CY60314862F</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:alef@alef-consulting.eu">alef@alef-consulting.eu</a><br>Telefon: <a href="tel:+35794102433">+357 94 102433</a></p>
<h2>Inhaltlich verantwortlich</h2>
<p>Joshua Theodor Alef, Anschrift wie oben (§ 18 Abs. 2 Medienstaatsvertrag).</p>
<h2>Geltungsbereich</h2>
<p>Dieses Impressum gilt auch für die Profile von Lifespan Ledger auf Instagram, Facebook, TikTok und YouTube.</p>
<h2>Keine medizinische Beratung</h2>
<p>Lifespan Ledger berichtet über Forschung. Die Einträge sind keine medizinische Beratung und ersetzen nicht das Gespräch mit einer Ärztin oder einem Arzt. Ändere Medikamente oder Behandlungen nicht auf Grundlage dieser Inhalte.</p>
<h2>Links auf andere Websites</h2>
<p>Unsere Einträge verweisen auf Studien und andere fremde Websites. Für deren Inhalte sind die jeweiligen Betreiber verantwortlich. Zum Zeitpunkt der Verlinkung waren keine Rechtsverstöße erkennbar. Erfahren wir von einem Verstoß, entfernen wir den Link.</p>
<h2>Urheberrecht</h2>
<p>Texte, Grafiken und Videos von Lifespan Ledger sind urheberrechtlich geschützt. Zitate mit Quellenangabe sind willkommen. Jede weitere Nutzung braucht unsere Zustimmung.</p>
</div>
"""

IMPRINT_EN = """
<div class="prose">
<p class="kicker">Legal</p>
<h1>Legal notice</h1>
<h2>Provider</h2>
<address>ALEF SOLUTIONS LTD<br>Pentadaktylou 45 A2<br>Maroni, 7737 Larnaca<br>Cyprus</address>
<p>Legal form: private company limited by shares under Cyprus law<br>Register: Registrar of Companies, Nicosia · registration number HE 488028<br>Represented by: Joshua Theodor Alef (Director)<br>VAT ID: CY60314862F</p>
<h2>Contact</h2>
<p>Email: <a href="mailto:alef@alef-consulting.eu">alef@alef-consulting.eu</a><br>Phone: <a href="tel:+35794102433">+357 94 102433</a></p>
<h2>Responsible for content</h2>
<p>Joshua Theodor Alef, address as above.</p>
<h2>Scope</h2>
<p>This legal notice also applies to the Lifespan Ledger profiles on Instagram, Facebook, TikTok and YouTube.</p>
<h2>No medical advice</h2>
<p>Lifespan Ledger reports on research. The entries are not medical advice and do not replace a conversation with a doctor. Do not change medication or treatment on the basis of this content.</p>
<h2>Links to other websites</h2>
<p>Our entries link to studies and other third-party websites. Their operators are responsible for that content. We saw no legal violations when we set the links. If we learn of one, we remove the link.</p>
<h2>Copyright</h2>
<p>Texts, graphics and videos by Lifespan Ledger are protected by copyright. Quotes with a source reference are welcome. Any further use needs our consent.</p>
</div>
"""

PRIVACY_DE = """
<div class="prose">
<p class="kicker">Rechtliches</p>
<h1>Datenschutz&shy;erklärung</h1>
<p class="meta">Stand: November 2026</p>
<h2>1. Verantwortlicher</h2>
<address>ALEF SOLUTIONS LTD<br>Pentadaktylou 45 A2<br>Maroni, 7737 Larnaca<br>Zypern<br>E-Mail: <a href="mailto:alef@alef-consulting.eu">alef@alef-consulting.eu</a></address>
<h2>2. Kurz gesagt</h2>
<ul>
<li>Diese Website setzt keine Cookies und nutzt keine Analyse- oder Werbedienste.</li>
<li>Schriften, Stile und Grafiken liegen auf dem Server dieser Website. Beim Aufruf werden keine Inhalte von Dritten nachgeladen.</li>
<li>Personenbezogene Daten fallen an, wenn du die Website aufrufst (technische Daten beim Hosting-Anbieter), den Wochenauszug abonnierst oder uns schreibst.</li>
</ul>
<h2>3. Aufruf der Website</h2>
<p>Diese Website liegt bei GitHub Pages, einem Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA. Ansprechpartner in der EU ist die GitHub B.V., Prins Bernhardplein 200, 1097 JB Amsterdam, Niederlande.</p>
<p>Wenn du eine Seite aufrufst, verarbeitet GitHub die Daten, die dein Browser dabei überträgt, darunter deine IP-Adresse, Datum und Uhrzeit, die aufgerufene Adresse und Angaben zum Browser. GitHub speichert die IP-Adresse nach eigenen Angaben zu Sicherheitszwecken. Wir haben keinen Zugriff auf diese Protokolle.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 Buchst. f DSGVO. Unser Interesse ist, die Website sicher und zuverlässig bereitzustellen. Dabei können Daten in die USA gelangen. GitHub gibt an, unter dem EU-U.S. Data Privacy Framework zertifiziert zu sein, und nutzt zusätzlich Standardvertragsklauseln der Europäischen Kommission. Mehr dazu steht in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p>
<h2>4. Wochenauszug (Newsletter)</h2>
<p>Den Wochenauszug bekommst du nur, wenn du dich angemeldet und die Anmeldung über den Link in einer Bestätigungs-E-Mail bestätigt hast.</p>
<p>Dabei verarbeiten wir deine E-Mail-Adresse, die gewählte Sprache, Datum und Uhrzeit der Anmeldung und der Bestätigung sowie die dabei übertragene IP-Adresse. Die Angaben zur Anmeldung brauchen wir, um deine Einwilligung nachweisen zu können.</p>
<p>Zusätzlich speichern wir bei deiner Anmeldung, über welchen Weg du gekommen bist. Das sind die Kampagnenangaben aus der Adresse des Links (utm_source, utm_medium, utm_content, zum Beispiel „ig“ für Instagram) und der Name der Website, von der du kamst, falls dein Browser ihn mitschickt. Ein kleines Skript auf der Seite liest dafür nur diese Angaben aus. Es setzt keine Cookies und speichert nichts in deinem Browser. So sehen wir, welche Kanäle Leser bringen. Rechtsgrundlage ist Art. 6 Abs. 1 Buchst. f DSGVO; unser Interesse ist, unsere Kanäle sinnvoll auszuwerten.</p>
<p>Wir erfassen, ob eine Ausgabe geöffnet wurde und welche Links angeklickt wurden. So sehen wir, welche Themen gelesen werden.</p>
<p>Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 Buchst. a DSGVO). Du kannst sie jederzeit widerrufen: über den Abmeldelink in jeder Ausgabe oder mit einer E-Mail an uns. Nach der Abmeldung bleibt deine Adresse auf einer Sperrliste, damit du keine weiteren Ausgaben bekommst.</p>
<p>Den Versand übernimmt Brevo für uns als Auftragsverarbeiter: Brevo SAS, 9–17 rue Salneuve, 75017 Paris, Frankreich (Handelsregister Paris 498 019 298). Grundlage ist der Auftragsverarbeitungsvertrag, der Teil der Nutzungsbedingungen von Brevo ist. Brevo speichert die Daten überwiegend auf Servern in der EU. Einzelne Unterauftragnehmer sitzen außerhalb des Europäischen Wirtschaftsraums, unter anderem in den USA, in Indien und in Serbien. Solche Übermittlungen sichert Brevo mit Standardvertragsklauseln der Europäischen Kommission ab, für die USA auch über das EU-U.S. Data Privacy Framework. Mehr dazu steht in den <a href="https://www.brevo.com/legal/termsofuse/">Nutzungsbedingungen von Brevo</a> (Anhang 3) und in der <a href="https://www.brevo.com/de/legal/privacypolicy/">Datenschutzerklärung von Brevo</a>.</p>
<h2>5. Kontakt per E-Mail</h2>
<p>Schreibst du uns, verarbeiten wir deine E-Mail-Adresse und den Inhalt deiner Nachricht, um zu antworten. Rechtsgrundlage ist Art. 6 Abs. 1 Buchst. f DSGVO. Wir löschen die Nachricht, wenn das Anliegen erledigt ist und keine Aufbewahrungspflicht besteht.</p>
<h2>6. Kanäle auf Instagram, Facebook, TikTok und YouTube</h2>
<p>Diese Website verlinkt unsere Kanäle, bettet aber keine Inhalte der Plattformen ein. Daten gehen erst an eine Plattform, wenn du einen der Links anklickst.</p>
<p>Auf den Plattformen gelten deren Datenschutzerklärungen: Instagram und Facebook (Meta Platforms Ireland Limited), TikTok (TikTok Technology Limited, Irland) und YouTube (Google Ireland Limited). Die Plattformen zeigen uns zusammengefasste Statistiken, zum Beispiel Aufrufe und Reichweite. Einzelne Personen erkennen wir darin nicht.</p>
<p>Für die Statistiken unserer Facebook-Seiten (Seiten-Insights) sind wir gemeinsam mit Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irland, verantwortlich (Art. 26 DSGVO). Was dabei gilt, regelt die <a href="https://www.facebook.com/legal/terms/page_controller_addendum">Vereinbarung von Meta zu Seiten-Insights</a>. Danach übernimmt Meta die Hauptverantwortung für diese Verarbeitung, auch für Anfragen zu deinen Rechten. Rechtsgrundlage für unseren Teil ist Art. 6 Abs. 1 Buchst. f DSGVO; unser Interesse ist, die Reichweite unserer Seiten auszuwerten.</p>
<h2>7. Speicherdauer</h2>
<p>Wir speichern personenbezogene Daten nur so lange, wie es für den jeweiligen Zweck nötig ist oder das Gesetz es verlangt. Daten zum Wochenauszug speichern wir bis zu deiner Abmeldung, den Nachweis der Einwilligung darüber hinaus, solange wir ihn zur Verteidigung gegen Ansprüche brauchen können.</p>
<h2>8. Deine Rechte</h2>
<ul>
<li>Auskunft über deine Daten (Art. 15 DSGVO)</li>
<li>Berichtigung (Art. 16 DSGVO)</li>
<li>Löschung (Art. 17 DSGVO)</li>
<li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
<li>Datenübertragbarkeit (Art. 20 DSGVO)</li>
<li>Widerspruch gegen Verarbeitungen, die auf Art. 6 Abs. 1 Buchst. f DSGVO beruhen (Art. 21 DSGVO)</li>
<li>Widerruf einer Einwilligung mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO)</li>
</ul>
<p>Schreib dafür an <a href="mailto:alef@alef-consulting.eu">alef@alef-consulting.eu</a>.</p>
<h2>9. Beschwerde bei einer Aufsichtsbehörde</h2>
<p>Du kannst dich bei einer Datenschutzaufsichtsbehörde beschweren, zum Beispiel an deinem Wohnort. Für uns zuständig ist:</p>
<address>Office of the Commissioner for Personal Data Protection<br>Kypranoros 15, 1061 Nikosia, Zypern<br>Postanschrift: P.O. Box 23378, 1682 Nikosia<br>E-Mail: <a href="mailto:commissioner@dataprotection.gov.cy">commissioner@dataprotection.gov.cy</a></address>
</div>
"""

PRIVACY_EN = """
<div class="prose">
<p class="kicker">Legal</p>
<h1>Privacy policy</h1>
<p class="meta">Last updated: November 2026</p>
<h2>1. Controller</h2>
<address>ALEF SOLUTIONS LTD<br>Pentadaktylou 45 A2<br>Maroni, 7737 Larnaca<br>Cyprus<br>Email: <a href="mailto:alef@alef-consulting.eu">alef@alef-consulting.eu</a></address>
<h2>2. In short</h2>
<ul>
<li>This website sets no cookies and uses no analytics or advertising services.</li>
<li>Fonts, styles and graphics are served from this website. No third-party content is loaded when you open a page.</li>
<li>Personal data is processed when you open the website (technical data at the hosting provider), subscribe to the weekly statement or write to us.</li>
</ul>
<h2>3. Visiting the website</h2>
<p>This website is hosted on GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA. The contact in the EU is GitHub B.V., Prins Bernhardplein 200, 1097 JB Amsterdam, The Netherlands.</p>
<p>When you open a page, GitHub processes the data your browser sends, including your IP address, date and time, the address requested and browser details. GitHub states that it stores the IP address for security purposes. We have no access to these logs.</p>
<p>The legal basis is Art. 6(1)(f) GDPR. Our interest is to provide the website securely and reliably. Data may reach the United States in the process. GitHub states that it is certified under the EU-U.S. Data Privacy Framework and also uses the European Commission's standard contractual clauses. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</p>
<h2>4. Weekly statement (newsletter)</h2>
<p>You receive the weekly statement only if you signed up and confirmed the sign-up through the link in a confirmation email.</p>
<p>We process your email address, the language you chose, the date and time of sign-up and confirmation, and the IP address sent with them. We need the sign-up details to be able to prove your consent.</p>
<p>When you sign up, we also store how you reached us. That is the campaign information in the address of the link you followed (utm_source, utm_medium, utm_content, for example "ig" for Instagram) and the name of the website you came from, if your browser sends it. A small script on the page reads only this information. It sets no cookies and stores nothing in your browser. This shows us which channels bring readers. The legal basis is Art. 6(1)(f) GDPR; our interest is to evaluate our channels sensibly.</p>
<p>We record whether an issue was opened and which links were clicked. This shows us which topics are read.</p>
<p>The legal basis is your consent (Art. 6(1)(a) GDPR). You can withdraw it at any time: through the unsubscribe link in every issue or by email to us. After you unsubscribe, your address stays on a suppression list so that you receive no further issues.</p>
<p>Brevo sends the emails for us as a processor: Brevo SAS, 9–17 rue Salneuve, 75017 Paris, France (Paris Trade and Companies Register 498 019 298). This is based on the data processing agreement that forms part of Brevo's terms of service. Brevo stores the data mostly on servers in the EU. Some subprocessors are located outside the European Economic Area, including in the United States, India and Serbia. Brevo protects such transfers with the European Commission's standard contractual clauses and, for the United States, also through the EU-U.S. Data Privacy Framework. See Brevo's <a href="https://www.brevo.com/legal/termsofuse/">terms of service</a> (Appendix 3) and the <a href="https://www.brevo.com/legal/privacypolicy/">Brevo privacy policy</a>.</p>
<h2>5. Contact by email</h2>
<p>If you write to us, we process your email address and the content of your message in order to reply. The legal basis is Art. 6(1)(f) GDPR. We delete the message once the matter is settled and no retention duty applies.</p>
<h2>6. Channels on Instagram, Facebook, TikTok and YouTube</h2>
<p>This website links to our channels but embeds no content from the platforms. Data reaches a platform only when you click one of the links.</p>
<p>On the platforms, their privacy policies apply: Instagram and Facebook (Meta Platforms Ireland Limited), TikTok (TikTok Technology Limited, Ireland) and YouTube (Google Ireland Limited). The platforms show us aggregated statistics such as views and reach. We cannot identify individual people in them.</p>
<p>For the statistics of our Facebook pages (Page Insights), we are joint controllers with Meta Platforms Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Ireland (Art. 26 GDPR). The terms are set out in Meta's <a href="https://www.facebook.com/legal/terms/page_controller_addendum">Page Insights Controller Addendum</a>. Under it, Meta takes primary responsibility for this processing, including requests about your rights. The legal basis for our part is Art. 6(1)(f) GDPR; our interest is to evaluate the reach of our pages.</p>
<h2>7. Retention</h2>
<p>We keep personal data only as long as the purpose requires or the law demands. We keep data for the weekly statement until you unsubscribe, and the proof of consent beyond that for as long as we may need it to defend against claims.</p>
<h2>8. Your rights</h2>
<ul>
<li>Access to your data (Art. 15 GDPR)</li>
<li>Rectification (Art. 16 GDPR)</li>
<li>Erasure (Art. 17 GDPR)</li>
<li>Restriction of processing (Art. 18 GDPR)</li>
<li>Data portability (Art. 20 GDPR)</li>
<li>Objection to processing based on Art. 6(1)(f) GDPR (Art. 21 GDPR)</li>
<li>Withdrawal of consent with effect for the future (Art. 7(3) GDPR)</li>
</ul>
<p>Write to <a href="mailto:alef@alef-consulting.eu">alef@alef-consulting.eu</a>.</p>
<h2>9. Complaint to a supervisory authority</h2>
<p>You can complain to a data protection authority, for example where you live. The authority responsible for us is:</p>
<address>Office of the Commissioner for Personal Data Protection<br>Kypranoros 15, 1061 Nicosia, Cyprus<br>Postal address: P.O. Box 23378, 1682 Nicosia<br>Email: <a href="mailto:commissioner@dataprotection.gov.cy">commissioner@dataprotection.gov.cy</a></address>
</div>
"""


def simple(kicker: str, h1: str, text: str, back_label: str, back_href: str) -> str:
    return f'<div class="prose"><p class="kicker">{kicker}</p><h1>{h1}</h1><p>{text}</p><p><a href="{back_href}">{back_label}</a></p></div>'


def page(path: str, lang: str, alt: str, title: str, desc: str, body: str, noindex: bool = False, bilingual_switch: bool = True) -> str:
    t = T[lang]
    other = "en" if lang == "de" else "de"
    css = rel("assets/style.css", path)
    icon = rel("assets/favicon.svg", path)
    canonical = BASE + path
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    alternates = ""
    if not noindex:
        en_url = BASE + (path if lang == "en" else alt)
        de_url = BASE + (path if lang == "de" else alt)
        alternates = (
            f'<link rel="alternate" hreflang="en" href="{en_url}">'
            f'<link rel="alternate" hreflang="de" href="{de_url}">'
            f'<link rel="alternate" hreflang="x-default" href="{en_url}">'
        )
    de_item = '<span aria-current="page">Deutsch</span>' if lang == "de" else f'<a href="{rel(alt, path)}" lang="de" hreflang="de">Deutsch</a>'
    en_item = '<span aria-current="page">English</span>' if lang == "en" else f'<a href="{rel(alt, path)}" lang="en" hreflang="en">English</a>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canonical}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lifespan Ledger">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#0F2A20">
<link rel="icon" href="{icon}" type="image/svg+xml">
<link rel="stylesheet" href="{css}">
</head>
<body>
<a class="skip" href="#inhalt">{t["skip"]}</a>
<div class="wrap">
<header class="top">
<a class="brand" href="{rel(t["home"], path)}">Lifespan Ledger</a>
<nav class="lang" aria-label="{t["lang_label"]}">{de_item}{en_item}</nav>
</header>
<main id="inhalt">
{body}
</main>
<footer class="foot">
<p class="note">{t["foot_note"]}</p>
<p>{t["foot_owner"]}</p>
<nav aria-label="{t["foot_nav"]}"><a href="{rel(t["imprint"], path)}">{t["imprint_label"]}</a><a href="{rel(t["privacy"], path)}">{t["privacy_label"]}</a></nav>
</footer>
</div>
</body>
</html>
"""


def write(path: str, html: str) -> None:
    target = OUT / (path + "index.html" if path == "" or path.endswith("/") else path)
    target.parent.mkdir(parents=True, exist_ok=True)
    html = re.sub(r"\n{2,}", "\n", html)
    target.write_text(html, encoding="utf-8")


def main() -> None:
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    missing = [n for n in ("space-grotesk-latin-wght-normal.woff2", "ibm-plex-mono-latin-400-normal.woff2", "ibm-plex-mono-latin-500-normal.woff2", "ibm-plex-mono-latin-600-normal.woff2") if not (OUT / "assets" / n).exists()]
    if missing:
        print("Achtung, Schriftdateien fehlen in docs/assets:", missing)
    (OUT / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (OUT / "assets" / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    # GitHub Pages liest die eigene Domain aus docs/CNAME. Ohne diese Datei geht die Domain-Bindung verloren.
    (OUT / "CNAME").write_text("lifespanledger.com\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"<url><loc>{BASE}</loc></url>\n<url><loc>{BASE}de/</loc></url>\n</urlset>\n",
        encoding="utf-8",
    )

    de, en = T["de"], T["en"]
    pages = [
        (en["home"], "en", de["home"], "Lifespan Ledger: one longevity study a day",
         "One longevity study a day, with the source, the number and the catch. Every entry says whether a study shows a cause, an association or only a hint.",
         home("en", en["home"]), False),
        (de["home"], "de", en["home"], "Lifespan Ledger: eine Longevity-Studie pro Tag",
         "Eine Longevity-Studie pro Tag, mit Quelle, Zahl und Haken. Jeder Eintrag sagt, ob eine Studie eine Ursache, einen Zusammenhang oder nur einen Hinweis zeigt.",
         home("de", de["home"]), False),
        (en["imprint"], "en", de["imprint"], "Legal notice · Lifespan Ledger", "Legal notice of Lifespan Ledger.", IMPRINT_EN, True),
        (de["imprint"], "de", en["imprint"], "Impressum · Lifespan Ledger", "Impressum von Lifespan Ledger.", IMPRINT_DE, True),
        (en["privacy"], "en", de["privacy"], "Privacy policy · Lifespan Ledger", "Privacy policy of Lifespan Ledger.", PRIVACY_EN, True),
        (de["privacy"], "de", en["privacy"], "Datenschutzerklärung · Lifespan Ledger", "Datenschutzerklärung von Lifespan Ledger.", PRIVACY_DE, True),
        (en["thanks"], "en", de["thanks"], "Almost done · Lifespan Ledger", "Please confirm your sign-up.",
         simple("Weekly statement", "Almost done.", "We have sent you an email. Please confirm your sign-up through the link in it. If nothing arrives, check your spam folder.", "Back to the start page", rel(en["home"], en["thanks"])), True),
        (de["thanks"], "de", en["thanks"], "Fast geschafft · Lifespan Ledger", "Bitte bestätige deine Anmeldung.",
         simple("Wochenauszug", "Fast geschafft.", "Wir haben dir eine E-Mail geschickt. Bitte bestätige deine Anmeldung über den Link darin. Kommt nichts an, sieh im Spam-Ordner nach.", "Zurück zur Startseite", rel(de["home"], de["thanks"])), True),
        (en["confirmed"], "en", de["confirmed"], "Sign-up confirmed · Lifespan Ledger", "Your sign-up is confirmed.",
         simple("Weekly statement", "Sign-up confirmed.", "You are on the list. The next weekly statement comes to your inbox.", "Back to the start page", rel(en["home"], en["confirmed"])), True),
        (de["confirmed"], "de", en["confirmed"], "Anmeldung bestätigt · Lifespan Ledger", "Deine Anmeldung ist bestätigt.",
         simple("Wochenauszug", "Anmeldung bestätigt.", "Du stehst auf der Liste. Der nächste Wochenauszug kommt in dein Postfach.", "Zurück zur Startseite", rel(de["home"], de["confirmed"])), True),
    ]
    for path, lang, alt, title, desc, body, noindex in pages:
        write(path, page(path, lang, alt, title, desc, body, noindex))

    # 404 liegt in der Wurzel und wird unter beliebigen Pfaden ausgeliefert: absolute Pfade.
    body404 = (
        '<div class="prose"><p class="kicker">404</p><h1>No entry at this address.</h1>'
        '<p>The page you are looking for does not exist. <a href="/">Go to the start page</a>.</p>'
        '<p lang="de">Unter dieser Adresse gibt es keinen Eintrag. <a href="/de/">Zur deutschen Startseite</a>.</p></div>'
    )
    html404 = page("", "en", "de/", "Page not found · Lifespan Ledger", "Page not found.", body404, True)
    html404 = html404.replace('href="assets/', 'href="/assets/').replace('href="./"', 'href="/"').replace('href="de/"', 'href="/de/"')
    html404 = html404.replace('href="legal-notice.html"', 'href="/legal-notice.html"').replace('href="privacy.html"', 'href="/privacy.html"')
    (OUT / "404.html").write_text(re.sub(r"\n{2,}", "\n", html404), encoding="utf-8")

    todos = []
    for f in sorted(OUT.rglob("*.html")):
        for m in re.findall(r'class="todo">([^<]+)<', f.read_text(encoding="utf-8")):
            todos.append(f"{f.relative_to(OUT)}: {m}")
    print("Seiten:", len(list(OUT.rglob("*.html"))))
    print("Offene Platzhalter:", todos or "keine")
    print("Newsletter angeschlossen:", {k: bool(v) for k, v in NEWSLETTER_ACTION.items()})


if __name__ == "__main__":
    main()
