import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# دانلود داده
gold = yf.download("GC=F", period="1y", interval="1d")

# حذف سطح دوم ستون‌ها (رفع MultiIndex)
gold.columns = gold.columns.droplevel(1)

# تبدیل index به ستون
gold.reset_index(inplace=True)

# رسم نمودار
plt.figure(figsize=(12, 6))
sns.lineplot(data=gold, x="Date", y="Close")

plt.title("Gold Close Price - Last 1 Year")
plt.xlabel("Date")
plt.ylabel("Close Price (USD)")
plt.grid(True)

plt.savefig("../charts/gold_close_price.png")
plt.show()

