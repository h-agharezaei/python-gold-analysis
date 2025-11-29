import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# دانلود داده طلا
gold = yf.download("GC=F", period="1y", interval="1d")

# رفع مشکل MultiIndex
gold.columns = gold.columns.droplevel(1)

# افزودن میانگین‌های متحرک
gold["MA50"] = gold["Close"].rolling(window=50).mean()
gold["MA200"] = gold["Close"].rolling(window=200).mean()

# ریست index
gold.reset_index(inplace=True)

# رسم نمودار
plt.figure(figsize=(14, 7))

sns.lineplot(data=gold, x="Date", y="Close", label="Close Price")
sns.lineplot(data=gold, x="Date", y="MA50", label="MA50")
sns.lineplot(data=gold, x="Date", y="MA200", label="MA200")

plt.title("Gold Price with MA50 and MA200")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.grid(True)
plt.legend()

plt.show()

