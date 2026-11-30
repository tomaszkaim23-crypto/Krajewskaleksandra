# Strona Aleksandra Krajewska Studio

## Pliki
- `index.html`: strona gabinetu (zdjęcia są wbudowane w plik)
- `karta-opinii.html`: karty z kodem QR do opinii Google (do druku)
- `img/`: zdjęcia (oryginały, używane m.in. jako podgląd przy udostępnianiu linku)
- `js/qrcode.js`: biblioteka do kodów QR (licencja MIT, nie ruszać)

## Publikacja (Cloudflare)
Strona działa na Cloudflare jako Worker ze stroną statyczną (projekt `krajewskastudio`) połączony z tym repozytorium. Każda zmiana na gałęzi `main` (także wpis opublikowany przez bota) automatycznie aktualizuje stronę po około minucie.

- Strona: https://krajewskastudio.pl/
- Karty z QR: https://krajewskastudio.pl/karta-opinii

Konfiguracja: `wrangler.jsonc`. Lista plików, które nie trafiają na stronę (kod bota, README): `.assetsignore`.

## Własna domena (później)
Kup domenę (np. `krajewskastudio.pl`) u polskiego rejestratora (OVH, nazwa.pl, home.pl). Domena jest podłączona w Cloudflare (Workers & Pages → krajewskastudio → Domains) i wpisana w `wrangler.jsonc` (sekcja `routes`), żeby automatyczne wdrożenia jej nie odłączały. Przy zmianie domeny popraw ją tam, w `bot/wrangler.jsonc` (`SITE_URL`), `sitemap.xml` i `robots.txt`.

## Bot „Efekty” na Telegramie
Folder `bot/` zawiera bota, przez którego Ola publikuje wpisy w sekcji **Efekty** prosto z telefonu (zdjęcie + krótki opis → tekst pisany przez AI → zatwierdzenie → publikacja). Instrukcja uruchomienia: [`bot/README.md`](bot/README.md).

## Podstrony zabiegów
Strony `modelowanie-ust-krakow`, `dermapen-krakow`, `stymulator-tkankowy-krakow` i `wampirzy-lifting-krakow` są generowane skryptem `narzedzia/podstrony.py`. Teksty i ceny zmieniasz w tym skrypcie, a potem uruchamiasz `python3 narzedzia/podstrony.py` (albo prosisz o to Claude'a). Skrypt aktualizuje też `sitemap-strony.xml`. Mapę z wpisami (`sitemap.xml`) aktualizuje bot.

## Poradnik i llms.txt
Artykuły w `poradnik/` generuje `narzedzia/poradnik.py` (teksty w liście `ARTICLES`). Uruchom `python3 narzedzia/poradnik.py` – zapisze artykuły, odświeży podstrony zabiegów (sekcja „Z poradnika”) i `sitemap-strony.xml`. Plik `llms.txt` to opis gabinetu dla czatów AI (ChatGPT itp.) – przy zmianie cen warto go zaktualizować.
