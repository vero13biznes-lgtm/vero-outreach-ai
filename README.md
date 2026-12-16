# Vero Outreach AI - Generator Leadów B2B i Cold Email

Platforma SaaS do automatycznego pozyskiwania leadów B2B i generowania spersonalizowanych wiadomości cold email przez AI.

## 🎯 Do czego służy

Pozwala firmom B2B i agencjom sprzedaży:
1. **Znaleźć firmy** w wybranej branży i lokalizacji (CEIDG/KRS/Google Maps)
2. **Wyciągnąć dane kontaktowe** (email, telefon, strona WWW, NIP)
3. **Wygenerować spersonalizowane cold emaile** dopasowane do profilu każdej firmy przez AI
4. **Eksportować leady i maile do CSV** do importu w CRM lub narzędziu mailingowym

## 🏗️ Stos technologiczny

| Komponent | Technologia |
|-----------|-------------|
| Backend | FastAPI + Python 3.11 |
| Frontend | HTML5 + Tailwind CSS (single-page) |
| Deployment | Docker + docker-compose |
| Baza (przyszłość) | PostgreSQL |

## 🚀 Szybki start (lokalnie)

### Wymagania
- Python 3.11+
- (opcjonalnie) Docker & Docker Compose

### 1. Sklonuj i skonfiguruj
```bash
git clone https://github.com/vero13biznes-lgtm/vero-outreach-ai.git
cd vero-outreach-ai
cp .env.example .env
# Edytuj .env jeśli masz klucze API (opcjonalne w trybie demo)
```

### 2. Uruchom lokalnie
```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```
Otwórz przeglądarkę: http://localhost:8000

### 3. Uruchom przez Docker
```bash
docker compose up -d --build
```
Otwórz przeglądarkę: http://localhost:8003

## 📋 Jak używać (krok po kroku)

1. **KROK 1 - Twoja oferta:** Wpisz nazwę firmy, proposition value (co sprzedajesz) oraz call to action (co klient ma zrobić po przeczytaniu maila).
2. **KROK 2 - Znajdź leady:** Wpisz branżę (np. „hurtownie florystyczne”), lokalizację (np. „Lublin”) i liczbę leadów do znalezienia. Kliknij „Znajdź leady”.
3. **KROK 3 - Generuj emaile:** Kliknij „Wygeneruj cold emaile dla wszystkich” – AI wygeneruje spersonalizowane wiadomości dla każdej znalezionej firmy.
4. **KROK 4 - Eksport:** Kliknij „Pobierz CSV” aby wyeksportować listę leadów i maili do pliku CSV (gotowy do importu w CRM, Mailchimp, Gmass, Lemlist itp.).

## 🔌 API Endpoints (Swagger: http://localhost:8000/docs)

| Metoda | Endpoint | Opis |
|--------|----------|------|
| `POST` | `/api/v1/find-leads` | Znajduje firmy w wybranej branży i lokalizacji |
| `POST` | `/api/v1/generate-outreach` | Generuje spersonalizowane cold emaile dla znalezionych firm |
| `POST` | `/api/v1/export-csv` | Eksportuje leady i maile do formatu CSV |

## 🧪 Testy

```bash
pip install pytest pytest-asyncio httpx
pytest test_app.py -v
```

Wszystkie 4 testy jednostkowe przechodzą pomyślnie.

## 💰 Model biznesowy

Vero Outreach AI sprzedawany w modelu B2B SaaS:
- **Starter:** 199 PLN/mies – do 500 leadów/miesiąc
- **Pro:** 499 PLN/mies – do 5000 leadów/miesiąc + wsparcie
- **Enterprise:** 1299 PLN/mies – nieograniczona liczba + integracja z CRM

## 🔐 Bezpieczeństwo

- Dane leadów nie są przechowywane na serwerze (w wersji demo)
- W wersji produkcyjnej: szyfrowanie bazy, multi-tenancy, autoryzacja przez klucz API
- Cold emaile generowane są lokalnie przez AI, nie wysyłane automatycznie (zgodnie z RODO/GDPR)

## 📄 Licencja

MIT License

## 🤝 Wsparcie

- Email: support@vero-backoffice.pl
- Issues: [GitHub Issues](https://github.com/vero13biznes-lgtm/vero-outreach-ai/issues)

---

**Zbudowane z ❤️ przez zespół Vero Backoffice AI**
