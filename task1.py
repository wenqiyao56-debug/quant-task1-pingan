import tushare as ts
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 1. 初始化
# =========================
ts.set_token('9fd2276e93301d396f7d7cbb8306bbf61419399ae60a2910cdf1e368')
pro = ts.pro_api()

# =========================
# 2. 获取数据
# =========================
df = pro.daily(
    ts_code='000001.SZ',
    start_date='20250101',
    end_date='20251231'
)

# =========================
# 3. 数据处理
# =========================
df = df.sort_values("trade_date")
df["trade_date"] = pd.to_datetime(df["trade_date"])

# 均线
df["MA5"] = df["close"].rolling(5).mean()
df["MA20"] = df["close"].rolling(20).mean()

# 收益率
df["return"] = df["close"].pct_change()

# =========================
# 4. 保存CSV
# =========================
df.to_csv("pingan_bank.csv", index=False, encoding="utf-8-sig")

# =========================
# 5. 图1：价格 + 均线
# =========================
plt.figure(figsize=(12,5))
plt.plot(df["trade_date"], df["close"], label="Close Price")
plt.plot(df["trade_date"], df["MA5"], label="MA5")
plt.plot(df["trade_date"], df["MA20"], label="MA20")

plt.title("Ping An Bank Price & Moving Averages")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("price_ma.png")
plt.show()

# =========================
# 6. 图2：收益率
# =========================
plt.figure(figsize=(12,4))
plt.plot(df["trade_date"], df["return"], color="orange")

plt.title("Daily Return of Ping An Bank")
plt.xlabel("Date")
plt.ylabel("Return")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("return.png")
plt.show()