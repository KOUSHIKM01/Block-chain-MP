# PyChain — Blockchain Implementation in Python

An educational, Bitcoin-inspired blockchain implementation in Python with a clean web UI.

## Features

- **Blocks + Proof-of-Work mining**: mine a single block on demand
- **Transactions + signatures**: create and verify signed transactions (P2PKH-style script)
- **Mempool + UTXO cache**: keep pending transactions before mining
- **MongoDB persistence**: blocks stored as backup; chain runs in memory
- **Modern multi-page frontend**: Login/Register, Dashboard, Mine, Transactions, About

## Tech stack

- **Backend**: Python + Flask
- **Frontend**: HTML + CSS + minimal JavaScript (no heavy frameworks)
- **Storage**: MongoDB (persistence), in-memory list (runtime logic)

## Project structure

```text
project/
├── backend/
│   ├── app.py                  # Flask API entrypoint
│   ├── blockchain/             # Node state + service wrapper
│   ├── routes/                 # API routes (Blueprint)
│   └── utils/                  # API helpers (responses)
│
├── frontend/
│   ├── index.html              # Entry (redirects to login/dashboard)
│   ├── css/
│   ├── js/
│   └── pages/                  # Login, Register, Dashboard, Mine, Transactions, About
│
├── Blockchain/                 # Original core implementation (kept for learning)
└── requirements.txt
```

## Setup

### 1) Install dependencies

```bash
pip install -r requirements.txt
```

### 2) Run the backend (API)

```bash
python backend/app.py
```

The API runs at `http://127.0.0.1:5000`.

#### MongoDB config

By default the backend connects to:
- `MONGODB_URI=mongodb://127.0.0.1:27017`
- `MONGODB_DB=pychain`

You can override them via environment variables or a `.env` file.

##### Using MongoDB Atlas (recommended if you want cloud)

1) Copy `.env.example` to `.env`
2) Put your Atlas connection string in `MONGODB_URI`
3) Run:

```bash
python backend/app.py
```

### 3) Open the frontend

Run it like a React app (Vite dev server):

```bash
cd frontend
npm install
npm run dev
```

Open the URL Vite prints (default `http://127.0.0.1:5173/`).

#### Auth-first flow

- When logged out, opening `/` redirects you to **Login**.
- After login, you’re redirected to **Dashboard** and the rest of the app becomes accessible.

## API endpoints

- **GET** `/api/health`: health check
- **GET** `/api/chain`: returns the blockchain (auto-creates genesis if needed)
- **GET** `/api/mempool`: returns mempool tx ids + count
- **POST** `/api/mine`: mines the next block (one block per request)
- **POST** `/api/transactions`: creates a signed transaction and adds it to the mempool

### Example: create a transaction

```bash
curl -X POST http://127.0.0.1:5000/api/transactions ^
  -H "Content-Type: application/json" ^
  -d "{\"fromAddress\":\"<FROM>\",\"toAddress\":\"<TO>\",\"amount\":1}"
```

## Notes

- This is an educational chain (not a full Bitcoin node). It prioritizes clarity over completeness.
- The original implementation lives under `Blockchain/` and is used by the refactored API wrapper in `backend/`.
