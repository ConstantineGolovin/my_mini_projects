import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

"""
Анализ маркетинговой кампании

Описание:
Есть данные: дата, показы рекламы, клики, заявки, продажи.

Сделай (NumPy):

- сгенерируй данные за 90 дней (показы ~ N(10000, 2000), CTR ~ 5–15%, конверсия из кликов в заявки ~ 10–20%, из заявок в продажи ~ 30–50%).

В Pandas:

- Рассчитай: CTR, конверсию в заявки, конверсию в продажи, ROI.

- Найди день с максимальным ROI.

В Matplotlib:

- Построй график CTR и конверсий по времени.

- Построй график выручки и затрат.

- Сделай столбчатую диаграмму по ROI.
"""

np.random.seed()

dates = pd.date_range(start='2025-03-01', periods=90, freq="D")
impressions = np.random.normal(10000, 2000, size=90)
ctr = np.random.uniform(0.05, 0.15, size=90)
clicks = impressions * ctr
conv_leads = np.random.uniform(0.1, 0.2, size=90)
leads = clicks * conv_leads
conv_sales = np.random.uniform(0.3, 0.5, size=90)
sales = leads * conv_sales

#допустим цена за клик 5 руб
cpc = 5
costs = clicks * cpc
revenue = sales * np.random.randint(2000, 4000, size=90)

df = pd.DataFrame({
    "Дата": dates,
    "Показы":impressions,
    "Клики":clicks,
    "Заявки":leads,
    "Продажи":sales,
    "Расходы":costs,
    "Выручка":revenue
})

print(f"CTR равен: {df['Клики'] / df['Показы']}")
print(f"Конверсия заявки равна: {df['Заявки'] / df['Клики']}")
print(f"Конверсия в продажи: {df['Продажи'] / df['Заявки']}")
print(f"ROI равен: {(df['Выручка'] - df['Расходы']) / df['Расходы']}")

df["CTR"] = df['Клики'] / df['Показы']
df["CR_заявки"] = df['Заявки'] / df['Клики']
df["CR_продажи"] = df['Продажи'] / df['Заявки']

plt.plot(df["Дата"], df["CTR"], label="CTR")
plt.plot(df["Дата"], df["CR_заявки"], label="CR (заявки)")
plt.plot(df["Дата"], df["CR_продажи"], label="CR (продаи)")
plt.title("CTR и конверсии по дням")
plt.legend()
plt.show()

plt.plot(df["Дата"], df["Выручка"], label="Выручка")
plt.plot(df["Дата"], df["Расходы"], label="Расходы")
plt.title("График выручки и затрат")
plt.legend()
plt.show()

df["ROI"] = (df['Выручка'] - df['Расходы']) / df['Расходы']
plt.bar(df["Дата"], df["ROI"], color="red")
plt.title("ROI по дням")
plt.show()