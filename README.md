# Lifespan Ledger: Website

Statische Seite für lifespanledger.com. Englisch liegt auf der Startseite, Deutsch unter `/de/`.

## Aufbau

- `docs/` – die fertige Seite. GitHub Pages liefert diesen Ordner aus (Settings → Pages → Branch `main`, Ordner `/docs`).
- `docs/assets/` – Stile, Symbol und die Schriften Space Grotesk und IBM Plex Mono (SIL Open Font License, Lizenztexte liegen daneben).
- `build.py` – erzeugt alle HTML-Dateien und das Stylesheet neu: `python3 build.py`.

## Ändern

Texte, Rechtstexte und Kanal-Links stehen in `build.py`. Nach einer Änderung `python3 build.py` ausführen und den Ordner `docs/` mit hochladen.

Die Seite lädt nichts von fremden Servern nach: keine Cookies, keine Analyse, keine externen Schriften.

## Newsletter

In `build.py` steht `NEWSLETTER_ACTION`. Solange dort nichts eingetragen ist, zeigt die Seite „Startet in Kürze“. Mit der Formular-Adresse von Brevo erscheint das Anmeldeformular.

## Offen vor der Veröffentlichung

`build.py` meldet am Ende offene Platzhalter, zum Beispiel die Telefonnummer im Impressum.
