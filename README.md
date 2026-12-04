# Senler Media Webseite

Quellcode der Webseite senlermedia.com.
Design und Code: Sam Asuncion. Weiterentwicklung: Senler Media.

## Ordner

* `quellcode/`: hier wird bearbeitet (template.html, views.html, pages.css, pages.js, Logos, Bilder)
* `quellcode/build.py`: setzt alles zu `website/index.html` zusammen
* `website/`: fertige Seite, genau dieser Ordner geht online
* `website/_redirects`: Weiterleitungen (OdA Konfigurator, Pitch-Seiten). Diese Zeilen nie löschen.
* `netlify.toml`: sagt Netlify, dass der Ordner `website` veröffentlicht wird

## So geht eine Änderung online

1. Dateien in `quellcode/` ändern.
2. `python3 quellcode/build.py` ausführen (Python 3, keine Pakete nötig).
3. Änderungen in `quellcode/` und `website/` zusammen committen.
4. Auf einem eigenen Branch arbeiten: Netlify erstellt dafür automatisch eine Vorschau.
5. Erst nach dem OK in `main` übernehmen. Alles in `main` geht sofort live auf senlermedia.com.

## Wichtig

* Dieses Repo ist öffentlich. Keine Passwörter, Kundendaten oder internen Notizen hier ablegen.
* Pitch-Seiten liegen NICHT hier, sondern im separaten Netlify-Projekt incredible-dragon-194482.
* Kontaktdaten stehen in `quellcode/build.py` oben unter `KONTAKT`.

## Design

* Farben: Charcoal #1F2421, Magenta #E6187D, Off White #FAF6EC, Magenta Hell #EC4A99 nur auf Charcoal (kleine Schrift, Links, Buttons)
* Effektfarbe Giftgrün #A7F500: nur für digitale Effekte wie Hover und die Lupe über dem Hero-Titel, nie als Fläche oder Schrift
* Schriften: Outfit (Headlines, Navigation, Buttons, Beschriftungen) und Source Serif 4 (Fliesstext), beide selbst gehostet unter `website/fonts`, kein Google-Fonts-CDN
* Logo: im dunklen Modus Off White, im hellen Modus Magenta
* Die Seite startet dunkel, der Schalter oben rechts wechselt auf hell
* Keine Emojis
* Texte: Du-Form, Gendersternchen, keine Gedankenstriche als Satzzeichen
* Übernehmen von Pull Requests mit „Squash and merge“
