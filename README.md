# AI Work Backend Test – Receipt Processor

## Overview

This project implements a simple receipt processing API using **FastAPI**.
Receipts are submitted to the API and points are calculated based on specific rules.

The application stores receipts in memory and exposes REST endpoints for processing and retrieving points.

---

## Tech Stack

* Python 3
* FastAPI
* Uvicorn
* Pydantic

---

## Setup Instructions

### 1. Clone the repository

```
git clone <repository-url>
cd python-service
```

### 2. Create a virtual environment

```
python -m venv venv
```

Activate it:

Windows

```
venv\Scripts\activate
```

Mac/Linux

```
source venv/bin/activate
```

### 3. Install dependencies

```
pip install fastapi uvicorn
```

---

## Running the Server

Start the API server:

```
python -m uvicorn app.main:app --reload --port 8001
```

Server will run at:

```
http://127.0.0.1:8001
```

Interactive API documentation:

```
http://127.0.0.1:8001/docs
```

---

## API Endpoints

### Process Receipt

POST `/receipts/process`

Example request body:

```
{
  "retailer": "Target",
  "purchaseDate": "2022-01-01",
  "purchaseTime": "13:01",
  "items": [
    { "shortDescription": "Mountain Dew 12PK", "price": "6.49" },
    { "shortDescription": "Emils Cheese Pizza", "price": "12.25" }
  ],
  "total": "18.74"
}
```

Response:

```
{
  "id": "generated-uuid"
}
```

---

### Get Receipt Points

GET `/receipts/{id}/points`

Example response:

```
{
  "points": 20
}
```

---

## Notes

* Receipts are stored **in memory**
* No external database is required
* FastAPI automatically provides interactive API documentation via Swagger
