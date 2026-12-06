# FlatAnalyzer 🏠

**An interactive application for analyzing real estate prices in Poland.**

### 🚀 [Demo (GitHub Pages)](https://earthalign.github.io/FlatAnalyzer/)

The GitHub Pages demo uses embedded sample data from 2015–2025. The local
FastAPI application downloads the current quarterly workbook from the
**National Bank of Poland (NBP)** when it starts.

![Stack](https://img.shields.io/badge/Python-FastAPI-green)
![Stack](https://img.shields.io/badge/Frontend-Vanilla%20JS-blue)
![Stack](https://img.shields.io/badge/Data-NBP-red)
![Tests](https://img.shields.io/badge/Tests-pytest-yellow)

---

## 🚀 Local Setup

### 1. Install dependencies

```bash
cd backend
python -m pip install -r requirements.txt
```

### 2. Run the server

```bash
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

### 3. Open your browser

Navigate to:
```text
http://localhost:8000
```

API Documentation (Swagger UI) is available at: `http://localhost:8000/api/docs`

---

## 🧪 Running Tests

Install the test dependencies and run the unit and API tests:

```bash
cd backend
python -m pip install -r requirements-dev.txt
python -m pytest tests/ -q
```

---

## 📁 Project Structure

```text
FlatAnalyzer/
├── render.yaml                 # Render deployment configuration
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry point
│   │   ├── config.py            # Configuration (pydantic-settings)
│   │   ├── models/
│   │   │   ├── filters.py       # Validated filters for the price API
│   │   │   └── price_record.py  # Price records, summaries and comparisons
│   │   ├── services/
│   │   │   ├── data_sources/
│   │   │   │   └── nbp_data_source.py
│   │   │   ├── parsers/
│   │   │   │   └── nbp_parser.py
│   │   │   └── price_service.py
│   │   └── routers/             # API endpoints (/api/prices, /api/cities)
│   ├── data/
│   │   ├── flatanalyzer.db      # Legacy database; not used by the live API
│   │   └── nbp_prices_dataset.json  # Legacy file used by small_cities scripts, not the live API
│   ├── small_cities/            # Legacy scraping and insertion scripts; not used by the live API
│   ├── requirements.txt         # Runtime dependencies
│   ├── requirements-dev.txt     # Test dependencies
│   └── tests/
│   │   ├── api/
│   │   │   └── test_endpoints.py
│   │   ├── models/
│   │   │   └── test_price_record.py
│   │   ├── services/
│   │   │   ├── data_sources/
│   │   │   │   └── test_nbp_data_source.py
│   │   │   ├── parsers/
│   │   │   │   └── test_nbp_parser.py
│   │   │   └── test_price_service.py
│   │   └── small_cities/
│   │       └── test_scraper_oborniki.py
├── frontend/
│   ├── index.html               # Main application frontend
│   └── js/
│       ├── api.js               # REST API Client
│       ├── charts.js            # Chart.js visualization logic
│       └── app.js               # Core frontend application logic
└── docs/
    ├── index.html               # Standalone demo for GitHub Pages
    ├── style.css
    └── script.js
```

The backend loads the NBP workbook once during application startup. Downloading,
parsing and price queries are separate modules; the service keeps the parsed
records in memory for API requests. The `small_cities/` scripts and local JSON
dataset are legacy/demo utilities and are not used by the live API. Unit tests
mirror the backend modules under `backend/tests/`, while endpoint integration
tests live under `backend/tests/api/`.

---

## 🔌 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/cities/` | List all available cities |
| `GET /api/prices/?city=warszawa` | Get price data for a specific city |
| `GET /api/prices/?city=krakow&market=secondary&price_type=transaction` | Get prices with filters |
| `GET /api/prices/summary?city=warszawa` | Get statistical summary (min/max/YoY change) |
| `GET /api/prices/compare?city_a=warszawa&city_b=krakow` | Compare two cities |
| `GET /api/health` | Check API availability |
| `GET /api/docs` | Swagger Interactive UI |

Price records also include `average_negotiation_pct`, calculated from the
quarterly averages as `(transaction price - offer price) / offer price * 100`.
A negative value means the transaction average was below the offer average; a
positive value means it was above. This compares quarterly averages, not
individual negotiated sales. It is returned only for transaction records and
is `null` if either price is missing.

---

## 🌐 Portfolio Demo (GitHub Pages)

The `docs/` folder contains a fully standalone demo version (without the Python backend, using an embedded dataset) designed to be published directly via GitHub Pages.

**🌐 Live Version:** [https://earthalign.github.io/FlatAnalyzer/](https://earthalign.github.io/FlatAnalyzer/)

**To deploy:**
1. Push the `docs/` folder to your GitHub repository.
2. Go to Repository Settings -> Pages.
3. Select "Deploy from a branch", choose `main` branch and folder `/docs`.
4. Your demo will be available at `https://your-username.github.io/FlatAnalyzer/`.

---

## 📊 Data Source

**NBP – National Bank of Poland**  
[Quarterly real estate market information](https://nbp.pl/publikacje/cykliczne-materialy-analityczne-nbp/rynek-nieruchomosci/informacja-kwartalna/)

The live backend downloads the official BaRN workbook from NBP when it starts:
[`ceny_mieszkan.xlsx`](https://static.nbp.pl/dane/rynek-nieruchomosci/ceny_mieszkan.xlsx).
It contains quarterly offer and transaction prices for primary and secondary
markets, with historical data beginning in 2006. NBP notes that historical
values can be revised as the database is updated. The backend normalizes the
workbook into its own REST API; it does not use a local JSON file as its live
data source. The historical secondary-market transaction series starts in
2000; the other series start in 2006 Q3.

---

## 🛠 Tech Stack

**Backend:**
- Python 3.11+
- FastAPI + Uvicorn (ASGI)
- Pydantic v2 (Data validation)
- HTTPX + openpyxl (download and parse the NBP workbook)
- pytest (Testing; installed via `requirements-dev.txt`)

**Frontend:**
- Vanilla HTML/CSS/JavaScript
- Chart.js (Data visualization)
- Google Fonts (Inter, JetBrains Mono)

---

*Portfolio Project – Witold Wluczkowski*
