# WordPress Auto Publisher

Kompletan Python projekat za automatsko preuzimanje članaka sa različitih internet stranica (putem URL linkova koje unosite) i postepeno objavljivanje na vašem **WordPress.org** sajtu putem **WordPress REST API-ja**.

## Mogućnosti

- **Podrška za različite izvore**: Višeslojna ekstrakcija (`trafilatura` + `readability-lxml` + semantički BeautifulSoup fallback) čuva strukturu članka (`h2`–`h4`, pasuse, liste, bold/italic, citate).
- **Automatsko preuzimanje i upload slika**: Sve relevantne slike iz članka se preuzimaju i šalju u WordPress Media Library, njihovi URL-ovi u tekstu se automatski zamenjuju, a glavna slika (`og:image` ili prva slika) se postavlja kao **Featured Image**.
- **Postepeno dnevno objavljivanje**: Podrazumevano 10 članaka dnevno u unapred definisanim terminima (npr. od `08:00` do `21:30`).
- **Zaštita od duplih objava**: Normalizacija URL-ova (uklanjanje `utm_*`, `fbclid`, `www`, kosih crta) + provera duplikata sadržaja putem SHA-256 heša u **SQLite** bazi.
- **Otpornost na greške**: Ako neki link ne radi ili sajt blokira pristup, članak se označava kao neuspešan, greška se beleži u bazu i `logs/publisher.log`, a program nastavlja sa sledećim linkom.
- **Jednostavan Web interfejs**: Dnevni unos 10 linkova odjednom, pregled reda, brisanje, ponovni pokušaj, evidencija svih objavljenih članaka sa WordPress URL-ovima i podešavanje rasporeda.

---

## 1. Priprema na WordPress sajtu (Application Password)

1. Ulogujte se u svoj **WordPress Admin** (`wp-admin`).
2. Idite na **Users → Profile** (Korisnici → Profil).
3. Skrolujte do sekcije **Application Passwords**.
4. Unesite naziv (npr. `WP Auto Publisher`) i kliknite **Add New Application Password**.
5. Sačuvajte generisanu lozinku (npr. `abcd efgh ijkl mnop qrst uvwx`).

---

## 2. Instalacija

Otvorite terminal (PowerShell / CMD) u folderu projekta `wp-auto-publisher`:

```bash
# 1. Kreirajte virtuelno okruženje
python -m venv .venv

# 2. Aktivirajte virtuelno okruženje (Windows PowerShell)
.venv\Scripts\Activate.ps1
# (Na Linux/Mac: source .venv/bin/activate)

# 3. Instalirajte zavisnosti
pip install -r requirements.txt
```

---

## 3. Konfiguracija

Kopirajte `.env.example` u `.env`:

```bash
copy .env.example .env
```

Otvorite `.env` i unesite vaše podatke:

```env
WP_SITE_URL=https://vas-sajt.com
WP_USERNAME=vas_korisnik
WP_APP_PASSWORD=xxxx xxxx xxxx xxxx xxxx xxxx
WP_DEFAULT_STATUS=publish
WP_DEFAULT_CATEGORY_ID=1

DAILY_LIMIT=10
PUBLISH_TIMES=08:00,09:30,11:00,12:30,14:00,15:30,17:00,18:30,20:00,21:30
TIMEZONE=Europe/Belgrade
```

---

## 4. Pokretanje

### Provera konekcije sa WordPress-om
```bash
python main.py --test-wp
```

### Pokretanje Web interfejsa i automatskog rasporeda
```bash
python main.py
```

Zatim u browseru otvorite: **http://127.0.0.1:5000**

### Ostale CLI opcije
- `python main.py --no-scheduler` — pokreće samo Web UI bez pozadinskog rasporeda.
- `python main.py --publish-one` — objavljuje jedan sledeći članak iz reda i izlazi (pogodno za eksterni cron / Task Scheduler).

---

## 5. Pokretanje testova

```bash
pytest
```
