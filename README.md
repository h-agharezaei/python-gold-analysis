# 📘 Gold Price Analysis

A Python-based data analysis project for studying gold price trends
using Yahoo Finance data, calculating key indicators (MA50 & MA200), and
generating visual charts.

## 📌 Features

-   Fetches gold price data (GC=F) from Yahoo Finance
-   Cleans and prepares the dataset
-   Calculates:
    -   **50-day Moving Average (MA50)**
    -   **200-day Moving Average (MA200)**
-   Generates charts:
    -   Daily closing price
    -   MA50 and MA200 overlay
-   Organized project structure with virtual environment support

## 📁 Project Structure

    gold-analysis/
    │── scripts/
    │   └── analyze.py
    │── env/ (ignored)
    │── charts/ (ignored)
    │── README.md
    │── requirements.txt
    │── .gitignore

## 🚀 Installation & Usage

### 1️⃣ Create a virtual environment

``` sh
python3 -m venv env
source env/bin/activate
```

### 2️⃣ Install dependencies

``` sh
pip install -r requirements.txt
```

### 3️⃣ Run the analysis script

``` sh
python scripts/analyze.py
```

All generated charts will be saved inside the **charts/** directory.

## 📦 Dependencies

-   pandas
-   yfinance
-   numpy
-   matplotlib
-   seaborn

## 🧮 Moving Average Calculation

``` python
gold["MA50"] = gold["Close"].rolling(window=50).mean()
gold["MA200"] = gold["Close"].rolling(window=200).mean()
```

## 📊 Sample Output

The script produces: - Daily gold price chart - Price chart with MA50
and MA200 - Signals like Golden Cross / Death Cross (if applicable)

Charts are stored in the `charts/` directory.

## 🛠 Future Improvements

-   Add indicators such as RSI, MACD, Bollinger Bands
-   Compare gold with other markets (SP500, DXY, Bitcoin)
-   Implement predictive models using Scikit-Learn
-   Add CLI arguments for custom dates and intervals

## 🤝 Contributing

Contributions are welcome!\
Feel free to open Issues or submit Pull Requests.

## 📄 License

MIT License
