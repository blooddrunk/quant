import pandas as pd
import numpy as np
import zhplot
import matplotlib.pyplot as plt

# 1️⃣ 读取 CSV 文件
df = pd.read_csv("week2.csv")

# 2️⃣ 基本查看
print("===== 数据前 5 行 =====")
print(df.head())

print("\n===== 数据描述 =====")
print(df.describe())

# 3️⃣ 计算基础统计
mean_close = np.mean(df["close"])
max_close = np.max(df["close"])
min_close = np.min(df["close"])

print(f"\n平均收盘价: {mean_close:.2f}")
print(f"最高收盘价: {max_close:.2f}")
print(f"最低收盘价: {min_close:.2f}")

# 4️⃣ 绘制收盘价曲线
plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["close"], label="收盘价", marker="o")
plt.title("股票收盘价曲线")
plt.xlabel("日期")
# plt.xticks(df["date"][::5], rotation=45)
plt.xticks(rotation=45)  # Rotate labels 45 degrees
plt.ylabel("价格")
plt.legend()
plt.grid(True)
plt.tight_layout()  # Important: add this to prevent cutoff
plt.savefig("week2_1.png", dpi=300, bbox_inches="tight")

# 5️⃣ 计算并绘制移动均线
df["MA3"] = df["close"].rolling(window=3).mean()  # 3日均线
df["MA5"] = df["close"].rolling(window=5).mean()  # 5日均线

plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["close"], label="收盘价")
plt.plot(df["date"], df["MA3"], label="3日均线", linestyle="--")
plt.plot(df["date"], df["MA5"], label="5日均线", linestyle="--")
plt.title("收盘价 & 移动均线")
plt.xlabel("日期")
# plt.xticks(df["date"][::5], rotation=45)
plt.xticks(rotation=45)  # Rotate labels 45 degrees
plt.ylabel("价格")
plt.legend()
plt.grid(True)
plt.tight_layout()  # Important: add this to prevent cutoff
plt.savefig("week2_2.png", dpi=300, bbox_inches="tight")

plt.close()
