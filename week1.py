# week1.py
# 第1周任务：A股 vs 美股规则对比 + 股票收盘价绘图

import pandas as pd
import numpy as np
import zhplot
import matplotlib.pyplot as plt


# ========== A股 vs 美股规则对比 ==========
a_share_rules = {
    "交易时间": "9:30-11:30, 13:00-15:00 (北京时间)",
    "涨跌停": "±10%（大部分股票）",
    "交易制度": "T+1，当天买入次日才能卖出",
}

us_share_rules = {
    "交易时间": "美东时间 9:30-16:00（北京时间 21:30-4:00）",
    "涨跌停": "无涨跌停限制",
    "交易制度": "T+0，当天买入当天可卖出",
}

print("📌 A股主要规则：")
for k, v in a_share_rules.items():
    print(f"- {k}: {v}")

print("\n📌 美股主要规则：")
for k, v in us_share_rules.items():
    print(f"- {k}: {v}")

# ========== 股票收盘价绘图 ==========
# 这里我们先用模拟数据，后续会用真实接口（Tushare, yfinance）
data = {
    "date": pd.date_range(start="2024-01-01", periods=10, freq="D"),
    "close": [10, 10.5, 10.2, 10.8, 11, 10.9, 11.3, 11.5, 11.8, 12],
}

df = pd.DataFrame(data)

plt.figure(figsize=(8, 4), layout="constrained")
plt.plot(df["date"], df["close"], marker="o", label="收盘价")
plt.title("模拟股票收盘价")
plt.xlabel("日期")
plt.ylabel("价格")
plt.legend()
plt.grid(True)
plt.tight_layout()  # Important: add this to prevent cutoff
plt.savefig("stock_price_chart.png", dpi=300, bbox_inches="tight")
print("\n📊 股票价格图表已保存为 'stock_price_chart.png'")
plt.close()
