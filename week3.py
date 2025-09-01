import pandas as pd
import matplotlib.pyplot as plt
import zhplot
import yfinance as yf
import datetime as dt

# 获取苹果股票数据（更健壮）
start_dt = dt.date(2025, 1, 1)
end_dt = min(dt.date.today(), dt.date(2025, 8, 1))
df = yf.download(
    "AAPL",
    start=start_dt,
    end=end_dt,
    auto_adjust=True,
    progress=False,
    threads=False,
    timeout=30,
)
if df.empty:
    df = yf.Ticker("AAPL").history(start=start_dt, end=end_dt, auto_adjust=True)
    if df.empty:
        raise RuntimeError(
            "AAPL 数据下载失败（可能是 Yahoo 限流/网络问题）。稍后再试或升级 yfinance。"
        )


# 计算 20 日均线
df["MA20"] = df["Close"].rolling(window=20).mean()

# 保存数据到 JSON 文件
df.to_json("week3_data.json", orient="records", date_format="iso")

# 绘图
plt.figure(figsize=(12, 6))
plt.plot(df.index, df["Close"], label="收盘价")
plt.plot(df.index, df["MA20"], label="20日均线", linestyle="--")
plt.title("AAPL 收盘价 & 20日均线")
plt.xlabel("日期")
plt.xticks(rotation=45)  # Rotate labels 45 degrees
plt.ylabel("价格")
plt.legend()
plt.grid(True)
plt.tight_layout()  # Important: add this to prevent cutoff

plt.savefig("week3_1.png", dpi=300, bbox_inches="tight")
plt.close()
