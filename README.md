# Binance Futures Testnet Trading Bot

## Overview

This project is a command-line Python application that places **Market** and **Limit** orders on the **Binance Futures Testnet (USDT-M)**.

It is built as part of a Python Developer assessment and demonstrates:

* Binance Futures API integration
* Command Line Interface (CLI)
* Input validation
* Logging
* Exception handling
* Modular project structure

---

# Features

* Place **MARKET** orders
* Place **LIMIT** orders
* Support **BUY** and **SELL**
* Validate user inputs
* Log API requests, responses, and errors
* Store API credentials securely using a `.env` file
* Modular and reusable code

---

# Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── cli.py
│
├── logs/
│   └── trading.log
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

# Requirements

* Python 3.10 or later
* Binance Futures Testnet account
* Binance Testnet API Key
* Internet connection

---

# Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>

cd trading_bot
```

---

# Step 2: Create a Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

# Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Step 4: Create Binance Futures Testnet Account

1. Visit:

https://testnet.binancefuture.com

2. Log in.

3. Open **API Management**.

4. Create an API Key.

5. Copy:

* API Key
* Secret Key

---

# Step 5: Configure Environment Variables

Create a file named `.env`.

Example:

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_SECRET_KEY
TESTNET_URL=https://testnet.binancefuture.com
```

Do **not** upload this file to GitHub.

---

# Step 6: Run a MARKET Order

Example:

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Expected output:

```text
========== ORDER REQUEST ==========

Symbol     : BTCUSDT

Side       : BUY

Type       : MARKET

Quantity   : 0.001

===================================

✅ ORDER PLACED SUCCESSFULLY

Order ID       : 123456789

Status         : FILLED

Executed Qty   : 0.001

Average Price  : 107850.12
```

---

# Step 7: Run a LIMIT Order

Example:

```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

Expected output:

```text
========== ORDER REQUEST ==========

Symbol     : BTCUSDT

Side       : SELL

Type       : LIMIT

Quantity   : 0.001

Price      : 120000

===================================

✅ ORDER PLACED SUCCESSFULLY

Order ID       : 987654321

Status         : NEW

Executed Qty   : 0

Average Price  : N/A
```

---

# Log File

Logs are automatically stored in:

```text
logs/trading.log
```

Example:

```text
2026-07-03 12:10:30 | INFO | Connected to Binance Futures Testnet

2026-07-03 12:10:35 | INFO | Request -> Symbol=BTCUSDT, Side=BUY, Type=MARKET, Quantity=0.001

2026-07-03 12:10:36 | INFO | Response -> {'orderId':123456789}

2026-07-03 12:12:15 | INFO | Request -> Symbol=BTCUSDT, Side=SELL, Type=LIMIT, Quantity=0.001, Price=120000

2026-07-03 12:12:16 | INFO | Response -> {'orderId':987654321}
```

---

# Error Handling

The application handles:

* Invalid trading symbol
* Invalid order side
* Invalid order type
* Invalid quantity
* Invalid price
* Missing API credentials
* Binance API errors
* Network failures
* Unexpected exceptions

---

# Assumptions

* User has a Binance Futures Testnet account.
* User has generated valid API credentials.
* User has Python installed.
* Internet connection is available.
* Orders are executed only on the Binance Futures Testnet.

---

# Technologies Used

* Python 3
* python-binance
* python-dotenv
* argparse
* logging

---

# Install Dependencies

```bash
pip install python-binance python-dotenv colorama
```

or

```bash
pip install -r requirements.txt
```

---

# Future Improvements

* Stop-Limit Orders
* OCO Orders
* Grid Trading
* TWAP Orders
* Interactive CLI using Typer
* Streamlit-based Web UI
* Unit Tests
* Docker Support

---

# Author

**Danakonda Rajasekhar**

Python Developer

GitHub: https://github.com/danakonda
