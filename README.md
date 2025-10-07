# DDD FastAPI Skeleton (Crops + Farmers + Users)

## Rodar local (SQLite)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.http.main:app --reload --app-dir src
```

## Endpoints

### Criar Crop
POST http://127.0.0.1:8000/v1/crops
```json
{
  "name": "Soybean 24/25",
  "sowing_date": "2025-10-01",
  "harvest_date": "2026-02-15",
  "variety": "NA 5909 RG",
  "inter_row_spacing_m": 0.45
}
```

### Registrar Farmer
POST http://127.0.0.1:8000/v1/farmers
```json
{
  "name": "João da Silva",
  "street": "Rua A, 123",
  "city": "Quixadá",
  "state": "CE",
  "postal_code": "63900-000",
  "country": "BR"
}
```

### Registrar User
POST http://127.0.0.1:8000/v1/users
```json
{
  "email": "admin@example.com",
  "password": "secret123"
}
```
