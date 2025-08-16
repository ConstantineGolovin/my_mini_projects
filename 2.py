import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

"""Анализ HR-данных (зарплаты сотрудников)

Описание:
Смоделируй данные о сотрудниках (NumPy):

ID, возраст, отдел, зарплата.
Сохрани в DataFrame (Pandas).

Задачи:

- Средняя зарплата по отделам.

- Средний возраст сотрудников по отделам.

- Корреляция возраста и зарплаты.

Визуализация (Matplotlib):

- Boxplot (ящик с усами) зарплат по отделам.

- Гистограмма распределения зарплат.

- Линейный график зависимости "возраст → зарплата"."""

np.random.seed()
id = np.arange(1,101)
age = np.random.randint(18, 63, size=100)
department = np.random.choice(["Финансовый", "Аналитический", "Транспортный"], size=100)
salary = np.random.randint(100000, 200000, size=100)

df = pd.DataFrame({
    "ID":id,
    "Возраст":age,
    "Отдел":department,
    "Зарплата":salary
})

print(f"Средняя зарплата по всем отделам: {df.groupby('Отдел')['Зарплата'].mean()}")
print(f"Средний возраст сотрудников по отделам: {df.groupby('Отдел')['Возраст'].mean()}")
print(f"Корреляция возраста и зарплаты: {df[['Возраст', 'Зарплата']].corr()}")

df.boxplot(column="Зарплата", by="Отдел", grid=False)
plt.title("Зарплаты по отделам")
plt.suptitle("")
plt.ylabel("Зарплата")
plt.show()

plt.hist(df["Зарплата"], bins=20, color="skyblue", edgecolor="black")
plt.title("Распределение зарплат сотрудников")
plt.xlabel("Зарплата")
plt.ylabel("Количество сотрудников")
plt.show()

df.groupby("Возраст")["Зарплата"].mean().plot(kind="line", marker="o")
plt.xlabel("Возраст")
plt.ylabel("Зарплата")
plt.title("Динамика зарплат по возрасту")
plt.show()