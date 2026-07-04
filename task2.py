import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =========================
# 1. 读取数据
# =========================
df = pd.read_csv("pingan_bank.csv")
df = df.sort_values("trade_date")

# =========================
# 2. 基础数据处理
# =========================
df["return"] = df["close"].pct_change()

# =========================
# 3. RSI指标
# =========================
window = 14
delta = df["close"].diff()

gain = (delta.where(delta > 0, 0)).rolling(window).mean()
loss = (-delta.where(delta < 0, 0)).rolling(window).mean()

rs = gain / loss
df["RSI"] = 100 - (100 / (1 + rs))

# =========================
# 4. MACD指标
# =========================
ema12 = df["close"].ewm(span=12).mean()
ema26 = df["close"].ewm(span=26).mean()

df["MACD"] = ema12 - ema26
df["Signal"] = df["MACD"].ewm(span=9).mean()

# =========================
# 5. Bollinger Bands
# =========================
df["MA20"] = df["close"].rolling(20).mean()
df["STD20"] = df["close"].rolling(20).std()

df["Upper"] = df["MA20"] + 2 * df["STD20"]
df["Lower"] = df["MA20"] - 2 * df["STD20"]

# =========================
# 6. ⭐ 扩展指标：波动率 Volatility（第4个任务）
# =========================
df["volatility"] = df["return"].rolling(20).std()

# =========================
# 7. Bollinger Bands 图
# =========================
plt.figure(figsize=(12,5))
plt.plot(df["close"], label="Close")
plt.plot(df["MA20"], label="MA20")
plt.plot(df["Upper"], label="Upper Band")
plt.plot(df["Lower"], label="Lower Band")
plt.title("Bollinger Bands")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("bollinger.png")
plt.show()

# =========================
# 8. MACD 图
# =========================
plt.figure(figsize=(12,4))
plt.plot(df["MACD"], label="MACD")
plt.plot(df["Signal"], label="Signal")
plt.title("MACD")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("macd.png")
plt.show()

# =========================
# 9. RSI 图
# =========================
plt.figure(figsize=(12,4))
plt.plot(df["RSI"], label="RSI")
plt.axhline(70, color="red", linestyle="--")
plt.axhline(30, color="green", linestyle="--")
plt.title("RSI")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("rsi.png")
plt.show()

# =========================
# 10. ⭐ 扩展指标图：波动率 Volatility
# =========================
plt.figure(figsize=(12,4))
plt.plot(df["volatility"], label="20-day Volatility")
plt.title("Volatility Analysis")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("volatility.png")
plt.show()

# =========================
# 11. 保存结果数据（可选但加分）
# =========================
df.to_csv("task2_result.csv", index=False)

print("TASK2 完成：所有指标已计算并生成图像")