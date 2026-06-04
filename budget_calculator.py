print("=== Калькулятор личного бюджета ===")

income = float(input("Введите доход за месяц: "))

food = float(input("Расходы на еду: "))
transport = float(input("Расходы на транспорт: "))
entertainment = float(input("Расходы на развлечения: "))
other = float(input("Прочие расходы: "))

total_expenses = food + transport + entertainment + other
balance = income - total_expenses

print("\n===== ОТЧЕТ =====")
print(f"Доход: {income:.2f} руб.")
print(f"Общие расходы: {total_expenses:.2f} руб.")
print(f"Остаток: {balance:.2f} руб.")

if income > 0:
    expense_percent = total_expenses / income * 100
    print(f"Процент расходов: {expense_percent:.1f}%")

if balance > 0:
    print("Бюджет положительный.")
elif balance == 0:
    print("Доходы равны расходам.")
else:
    print("Внимание! Расходы превышают доходы.")

with open("budget_report.txt", "w", encoding="utf-8") as file:
    file.write("ОТЧЕТ О БЮДЖЕТЕ\n")
    file.write(f"Доход: {income:.2f} руб.\n")
    file.write(f"Расходы: {total_expenses:.2f} руб.\n")
    file.write(f"Остаток: {balance:.2f} руб.\n")

print("\nОтчет сохранен в файл budget_report.txt")
